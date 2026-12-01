#!/usr/bin/env python3
"""A tiny libretro frontend: loads the p'lisp core, runs it with no content and with a .plapp, and
prints what it saw. Usage: python3 check.py <core file> <slipstream.plapp>"""
import ctypes as C, sys, time, zlib

core, pkg = sys.argv[1], sys.argv[2]
lib = C.CDLL(core)
seen = dict(fmt=None, no_game=False, msgs=[], frames=[], samples=0, loud=0, pressed=set())

ENV = C.CFUNCTYPE(C.c_bool, C.c_uint, C.c_void_p)
VID = C.CFUNCTYPE(None, C.c_void_p, C.c_uint, C.c_uint, C.c_size_t)
AUD = C.CFUNCTYPE(None, C.c_int16, C.c_int16)
BAT = C.CFUNCTYPE(C.c_size_t, C.POINTER(C.c_int16), C.c_size_t)
POL = C.CFUNCTYPE(None)
INP = C.CFUNCTYPE(C.c_int16, C.c_uint, C.c_uint, C.c_uint, C.c_uint)

def env(cmd, data):
    if cmd == 10: seen['fmt'] = C.cast(data, C.POINTER(C.c_uint))[0]; return True
    if cmd == 18: seen['no_game'] = C.cast(data, C.POINTER(C.c_bool))[0]; return True
    if cmd == 6:
        seen['msgs'].append(C.cast(C.cast(data, C.POINTER(C.c_void_p))[0], C.c_char_p).value.decode()); return True
    return cmd in (11, 37)
def vid(data, w, h, pitch):
    if data: seen['frames'].append((w, h, zlib.crc32(C.string_at(data, pitch * h))))
def aud(l, r): pass
def bat(data, n):
    seen['samples'] += n
    seen['loud'] += sum(1 for i in range(n * 2) if data[i] != 0)
    return n
def pol(): pass
def inp(port, dev, idx, id): return int(port == 0 and dev == 1 and id in seen['pressed'])

cbs = [ENV(env), VID(vid), AUD(aud), BAT(bat), POL(pol), INP(inp)]
for name, cb in zip(['environment', 'video_refresh', 'audio_sample', 'audio_sample_batch', 'input_poll', 'input_state'], cbs):
    getattr(lib, 'retro_set_' + name)(cb)

class GameInfo(C.Structure):
    _fields_ = [('path', C.c_char_p), ('data', C.c_void_p), ('size', C.c_size_t), ('meta', C.c_char_p)]
class AvInfo(C.Structure):
    _fields_ = [('bw', C.c_uint), ('bh', C.c_uint), ('mw', C.c_uint), ('mh', C.c_uint), ('aspect', C.c_float),
                ('fps', C.c_double), ('rate', C.c_double)]
lib.retro_load_game.argtypes = [C.POINTER(GameInfo)]
lib.retro_load_game.restype = C.c_bool

print('api version', lib.retro_api_version())
lib.retro_init()

def run(n, presses=()):
    t = time.time()
    for f in range(n):
        seen['pressed'] = {b for (b, a, z) in presses if a <= f <= z}
        lib.retro_run()
    return (time.time() - t) * 1000 / n

# 1. No content: the whole calculator.
ok = lib.retro_load_game(None)
av = AvInfo(); lib.retro_get_system_av_info(C.byref(av))
ms = run(240)
before = seen['frames'][-1][2]
run(40, [(4, 0, 2), (8, 10, 12)])
print(f"no content: loaded={ok} no_game={seen['no_game']} rgb565={seen['fmt'] == 2} fps={av.fps} rate={av.rate} "
      f"frames={len(seen['frames'])} samples={seen['samples']} (want {44100 * 280 // 60}) "
      f"keys change screen={before != seen['frames'][-1][2]} {ms:.2f} ms/frame")
lib.retro_unload_game()

# 2. Slipstream from its .plapp.
seen.update(frames=[], samples=0, loud=0, msgs=[])
ok = lib.retro_load_game(C.byref(GameInfo(pkg.encode(), None, 0, None)))
run(240)
ms = run(300, [(8, 10, 12), (0, 40, 42), (6, 60, 120), (7, 150, 220)])
distinct = len({h for (_, _, h) in seen['frames'][240:]})
w, h, _ = seen['frames'][-1]
print(f"slipstream: loaded={ok} errors={seen['msgs']} screen={w}x{h} distinct frames={distinct}/300 "
      f"non-silent samples={seen['loud']} {ms:.2f} ms/frame")
lib.retro_unload_game()
lib.retro_deinit()
good = ok and not seen['msgs'] and distinct > 30 and seen['loud'] > 10000
print('PASS' if good else 'FAIL')
sys.exit(0 if good else 1)
