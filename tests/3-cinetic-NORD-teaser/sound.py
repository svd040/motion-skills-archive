import sys; sys.path.insert(0, '/home/claude/toolkit')
from audio_synth import *
F = lambda fr: fr / 30
D = 395 / 30; m = Mix(D)
m.music(100, [(0, 4.8, 'light'), (4.8, 11.3, 'full'), (11.3, D, 'outro')])
m.place(tick(1800, 0.03), F(28 + 18), 0.25)               # phone lands
m.place(pop(900, 500, 0.05), F(48), 0.22)                  # notice settles
for k in range(12): m.place(key(), F(84 + k * 2.6), 0.10)  # typing the reply
m.place(pop(1100, 700, 0.05), F(126), 0.25)                # send
m.place(tick(2200, 0.03), F(166), 0.35)                    # tap "Comandă"
m.place(pop(800, 420, 0.06), F(243), 0.28)                 # check closes
m.write('mix_raw.wav'); loudnorm('mix_raw.wav', 'mix.wav')
