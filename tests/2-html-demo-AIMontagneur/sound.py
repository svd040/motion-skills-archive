import sys; sys.path.insert(0, '/home/claude/toolkit')
from audio_synth import *
D = 32.5; m = Mix(D)
m.music(100, [(0, D, 'outro')])  # soft pad bed only
S = [0, 6.5, 13.0, 19.0, 25.5]
for s in S[1:]: m.place(whoosh(0.4, 400, 2200), s, 0.18)
for k in range(42): m.place(key(), 0.5 + k * 0.05, 0.10)          # typing
m.place(pop(700, 300, 0.08), 3.25, 0.35); m.place(pop(1200, 700, 0.08), 3.7, 0.3)
for i in range(4): m.place(pop(1500, 900, 0.06), 4.2 + i * 0.25, 0.22)
for i in range(8): m.place(tick(3600, 0.02), 6.5 + 0.4 + i * 0.22, 0.25)   # stills
for i in range(3): m.place(pop(500, 250, 0.1), 6.5 + 2.6 + i * 0.2, 0.3)   # flags
for i in range(3): m.place(chime(1320, 0.8), 6.5 + 4.5 + i * 0.25, 0.12)  # fixed
m.place(pop(700, 300, 0.08), 13.9, 0.35)
for k in range(38): m.place(tick(2600, 0.015), 14.1 + k * 0.1, 0.08)       # render
m.place(chime(880, 1.2), 18.05, 0.25)
for i in range(7): m.place(tick(3000, 0.02), 19.4 + i * 0.55, 0.2)         # check lines
m.place(chime(1100, 1.2), 19.4 + 5 * 0.55, 0.22)
m.place(pop(700, 300, 0.08), 26.4, 0.35); m.place(whoosh(0.5, 300, 3000), 26.6, 0.2)
m.write('mix_raw.wav'); loudnorm('mix_raw.wav', 'mix.wav')
