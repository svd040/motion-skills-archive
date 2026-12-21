from audio_kit import *

# CAFEA — 96 BPM, 72 beats (45 s). Hijaz: Yemen / Ottoman colour.
T = Track(bpm=96, beats=72, root=146.83, scale="hijaz")
T.drone_bed(0, 70, level=lambda b: 0.3 if b < 8 else (0.12 if 40 <= b < 56 else 0.18))
# intro: drip + a bell for every letter of CAFEA (beats 3..7)
T.at("fx", bell(T.deg(7, 1), 1.6), 1.0, 0.22)                 # the drip hits
for i in range(5):
    T.at("fx", bell(T.deg(i + 2, 1)), 3 + i, 0.18, -0.4 + 0.2 * i)
T.riser_into(8, 4, 0.3)
# ch1 — Ethiopia: hand drum gets busier as the goat line gets livelier
T.hand_drum(8, 18, pattern=("b", "-", "s", "t", "b", "b", "s", "-"))
T.melody(8, [(0, 4, 1), (1, 5, 1, 4), (2, 3, 1.5), (4, 2, .5), (4.5, 1, .5), (5, 0, 1.5), (7, 4, .5), (7.5, 5, .5), (8, 7, 1.5)], buzz=0.8)
T.stutter(17.5)
# ch2 — Yemen night: sparse, voice + bells
T.at("pad", voice(T.hz(0), T.tb(10)), 18, 0.22)
for k in range(0, 10, 2):
    T.at("fx", bell(T.deg([0, 4, 2, 5, 7][k // 2], 1), 2.4), 18 + k, 0.14, 0.3 - 0.15 * (k // 2))
# ch3 — word chain: pluck per word, frame drum back
T.hand_drum(28, 40, gain=0.8)
for i in range(8):
    T.at("mel", pluck(T.deg([0, 2, 4, 5, 4, 2, 1, 0][i], 1), buzz=0.8), 29 + i * 1.25, 0.4, -0.3 + 0.08 * i)
T.riser_into(40, 4, 0.4)
# DROP — 1884 → 9 bar
T.at("fx", boom(), 40, 0.55)
T.groove(40, 56)
T.hand_drum(40, 56, gain=0.6)
T.melody(40, [(0, 7, .5), (.5, 6, .5), (1, 7, .7), (1.75, 4, .8), (3, 5, 1.2, 7), (4, 4, .5), (4.5, 3, .5), (5, 2, .5), (6, 0, 1.5),
              (8, 7, .5), (8.5, 6, .5), (9, 7, .7), (9.75, 4, .8), (11, 5, 1.2, 7), (12, 4, .5), (12.5, 3, .5), (13, 2, .5), (14, 0, 1.5)], buzz=0.8)
T.tihai(56)
# ch5 — the route: half-time, plucks
T.hand_drum(56, 66, pattern=("b", "-", "-", "t", "-", "-", "s", "-"), gain=0.7)
T.melody(56, [(0, 0, 2), (2, 2, 2), (4, 4, 2), (6, 5, 2, 7)], buzz=0.8)
# outro: drip returns
T.at("pad", voice(T.hz(0), T.tb(6)), 66, 0.2)
T.at("fx", bell(T.deg(7, 1), 2.2), 68, 0.22)
T.mixdown("music.wav", fade_beats=(69, 72))
