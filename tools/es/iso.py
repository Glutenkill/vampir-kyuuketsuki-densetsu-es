import sys, struct, os
BIN = sys.argv[1]; OUT = sys.argv[2]
RAW = 2352; OFF = 24
f = open(BIN, 'rb')
def sector(lba):
    f.seek(lba*RAW + OFF); return f.read(2048)
pvd = sector(16)
assert pvd[1:6] == b'CD001', pvd[:8]
root = pvd[156:190]
def dirrec(rec):
    ext_lba = struct.unpack('<I', rec[2:6])[0]; ext_len = struct.unpack('<I', rec[10:14])[0]
    flags = rec[25]
    nlen = rec[32]
    name = rec[33:33+nlen]
    return ext_lba, ext_len, flags, name
def walk(lba, length, path):
    data = b''.join(sector(lba+i) for i in range((length+2047)//2048))[:length]
    i = 0
    while i < len(data):
        l = data[i]
        if l == 0:
            i = (i//2048+1)*2048; continue
        rec = data[i:i+l]
        e_lba, e_len, flags, name = dirrec(rec)
        if name not in (b'\x00', b'\x01'):
            n = name.decode('ascii', 'replace').split(';')[0]
            p = os.path.join(path, n)
            if flags & 2:
                os.makedirs(p, exist_ok=True); walk(e_lba, e_len, p)
            elif e_len > 8*1024*1024:
                print('SKIP-BIG', p, e_len)
            else:
                os.makedirs(path, exist_ok=True)
                with open(p, 'wb') as o:
                    rem = e_len; s = 0
                    while rem > 0:
                        o.write(sector(e_lba+s)[:min(2048, rem)]); rem -= 2048; s += 1
                print(p, e_len)
        i += l
r_lba, r_len, _, _ = dirrec(root)
walk(r_lba, r_len, OUT)
