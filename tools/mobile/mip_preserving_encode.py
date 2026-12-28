#!/usr/bin/env python3
"""Convert an original UE4 DDS (all mips) into an ASTC DDS, preserving every original mip.

The old pipeline exported only the top mip to TGA and regenerated the mip chain with texconv.
For alpha-cutout Model textures that produced very different lower mips (alpha-weighted colour bleed),
which showed up as blocky skin/cloth artifacts on Android/iOS.  This worker decodes each original
mip and encodes it to ASTC separately, so the ASTC mip chain matches the official mips.

Note: runs under UE4-DDS-Tools' bundled Python 3.10, whose stdlib lacks urllib/pathlib; use os.path.
"""
import argparse
import os
import struct
import subprocess
import sys
import tempfile


def read_astc(path):
    with open(path, 'rb') as f:
        data = f.read()
    if struct.unpack_from('<I', data, 0)[0] != 0x5CA1AB13:
        raise ValueError('bad astc')
    bx, by = data[4], data[5]
    w = data[7] | (data[8] << 8) | (data[9] << 16)
    h = data[10] | (data[11] << 8) | (data[12] << 16)
    return bx, by, w, h, data[16:]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src_dds')
    ap.add_argument('out_dds')
    ap.add_argument('--astcenc', required=True)
    ap.add_argument('--block-size', default='4x4')
    ap.add_argument('--quality', default='medium')
    ap.add_argument('--threads', type=int, default=1)
    args = ap.parse_args()

    tool_src = os.environ.get('UE4_DDS_TOOL_SRC')
    if tool_src and tool_src not in sys.path:
        sys.path.insert(0, tool_src)
    from directx.dds import DDS, DDSHeader
    from directx.texconv import Texconv
    from build_astc_mip_dds import write_astc_dds, parse_block_size

    block = parse_block_size(args.block_size)
    block_str = '%dx%d' % block
    quality = args.quality if args.quality.startswith('-') else '-' + args.quality

    orig = DDS.load(args.src_dds)
    sizes = orig.mipmap_size_list
    raw = orig.slice_bin_list[0]
    fmt_name = str(orig.header.dxgi_format.name)
    block_bytes = 8 if fmt_name.startswith('BC1_') else 16
    bx = by = 4

    tc = Texconv()
    payloads = []
    off = 0
    with tempfile.TemporaryDirectory() as td:
        for idx, (w, h) in enumerate(sizes):
            sz = ((w + bx - 1) // bx) * ((h + by - 1) // by) * block_bytes
            payload = raw[off:off + sz]
            off += sz
            hdr = DDSHeader()
            hdr.update(w, h, 1, 1, orig.header.dxgi_format, False, 1)
            dds1 = os.path.join(td, 'm%d.dds' % idx)
            DDS(hdr, [payload], [[w, h]]).save(dds1)
            tga = tc.convert_dds_to(dds1, out=td, fmt='tga', verbose=False)
            astc = os.path.join(td, 'm%d.astc' % idx)
            r = subprocess.run([args.astcenc, '-cl', tga, astc, block_str, quality, '-j', str(args.threads)],
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8', errors='replace')
            if r.returncode != 0:
                raise RuntimeError('astcenc mip%d failed: %s' % (idx, r.stdout[-1000:]))
            _, _, aw, ah, a = read_astc(astc)
            if (aw, ah) != (w, h):
                raise RuntimeError('mip%d size mismatch %dx%d != %dx%d' % (idx, aw, ah, w, h))
            payloads.append((w, h, a))

    out_dir = os.path.dirname(args.out_dds)
    if out_dir and not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
    write_astc_dds(args.out_dds, block, sizes[0][0], sizes[0][1], payloads)
    print('OK %s: %d mips preserved' % (os.path.basename(args.out_dds), len(payloads)), flush=True)


if __name__ == '__main__':
    main()
