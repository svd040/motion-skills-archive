from engine import *

# CAFEA — un film despre cafea, desenat în cod. 96 BPM, 72 beats ≈ 45 s.
# Cerneluri: hârtie, noapte (boabă prăjită), cireașă de cafea, cupru (ibric), cardamom, cremă.
PAPER, NIGHT, ROAST = hx("F2E8D5"), hx("140D09"), hx("2B1A12")
CHERRY, COPPER, CARDAMOM, CREMA = hx("C8241E"), hx("C9712E"), hx("6F8F3A"), hx("E8C9A0")

get_font("anton", "ofl/anton/Anton-Regular.ttf")
get_font("mono", "ofl/spacemono/SpaceMono-Regular.ttf")
get_font("monob", "ofl/spacemono/SpaceMono-Bold.ttf")
get_font("fri", "ofl/fraunces/Fraunces-Italic[SOFT,WONK,opsz,wght].ttf", [144, 380, 100, 1])
get_font("arabic", "ofl/notonaskharabic/NotoNaskhArabic[wght].ttf", [700])

CAPS = {
    1: "Păstorul Kaldi și caprele lui agitate · legenda e scrisă abia în 1671",
    2: "Sec. XV · sufiții din Yemen beau cafea ca să stea treji la rugăciune",
    3: "arabă → turcă → limbile Europei · 1554: prima cafenea din Istanbul",
    4: "1884 · Angelo Moriondo, Torino · primul brevet de mașină espresso",
    5: "un drum de secole · până în ceașca ta",
}
WORDS = [("قهوة", "arabic", "qahwa · arabă"), ("kahve", "anton", "turcă"), ("caffè", "anton", "italiană"),
         ("café", "anton", "franceză"), ("coffee", "anton", "engleză"), ("kawa", "anton", "poloneză")]
for n, s in [("anton", "CAFEA LEGENDĂ c. 850 SEC. XV kahve caffè café coffee kawa 1,5 BAR 9 BAR KAFFA MOCHA ISTANBUL TORINO CHIȘINĂU AZI"),
             ("mono", "".join(CAPS.values()) + "schematic, nu la scară treji ETIOPIA YEMEN"),
             ("monob", "PLANȘA 0123456789/ · ISTANBUL PRIMA CAFENEA"),
             ("fri", "cafea (s.f.) 1. băutură 2. ritual 3. ce ne ține treji toată noaptea espresso azi: ~9 bar · ~30 ml un cuvânt"),
             ("arabic", "قهوة")]:
    assert not missing_glyphs(n, s), (n, missing_glyphs(n, s))

def chaikin_open(P, it=3):
    # engine.chaikin(closed=False) still wraps the last point to the first; open version:
    for _ in range(it):
        A, B = P[:-1], P[1:]
        Q = np.empty((len(A) * 2, 2)); Q[0::2] = 0.75 * A + 0.25 * B; Q[1::2] = 0.25 * A + 0.75 * B
        P = np.vstack([P[:1], Q, P[-1:]])
    return P


rng = np.random.default_rng(7)
STARS = [(rng.uniform(60, 820), rng.uniform(0, 2 * PI), rng.uniform(1, 2.6)) for _ in range(140)]


def caption(ctx, b, key, t0, col):
    typewriter(ctx, CAPS[key], "mono", 21, col, 560, 985, b, t0, beats=2.4)


def drip(ctx, x, y, s, col):
    """A coffee drop: round bottom, pointed top."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, -30); ctx.curve_to(6, -14, 16, -2, 16, 8); ctx.curve_to(16, 18, 8, 25, 0, 25)
    ctx.curve_to(-8, 25, -16, 18, -16, 8); ctx.curve_to(-16, -2, -6, -14, 0, -30); ctx.close_path()
    rgba(ctx, col); ctx.fill(); ctx.restore()


def ripples(ctx, cx, cy, b, b0, col, n=4):
    if b < b0:
        return
    ctx.set_line_width(3)
    for k in range(n):
        age = (b - b0) - k * 0.9
        if age < 0:
            continue
        p = (age % 3.6) / 3.6
        rgba(ctx, col, (1 - p) * 0.9)
        ctx.save(); ctx.translate(cx, cy); ctx.scale(1, 0.28)
        ctx.arc(0, 0, 40 + 380 * eo(p), 0, 2 * PI); ctx.restore(); ctx.stroke()


# ------------------------------------------------------------------ 0 · intro (night)
def s_intro(ctx, b, f):
    bg(ctx, NIGHT)
    if b < 1:
        drip(ctx, W / 2, lerp(-60, 710, eio(b) ** 1.6), 1.3, CREMA)
    ripples(ctx, W / 2, 730, b, 1, COPPER)
    x0 = W / 2 - tw("CAFEA", "anton", 330) / 2
    for i, ch in enumerate("CAFEA"):
        x = x0 + tw("CAFEA"[:i], "anton", 330)
        riso(ctx, lambda c, ch=ch, x=x: text(ctx, ch, "anton", 330, c, x + tw(ch, "anton", 330) / 2, 600, ax=.5,
                                             sc=back(ph(b, 3 + i, .45))), PAPER, CHERRY, dark=True, k=1.6)
    text(ctx, "cafea (s.f.) 1. băutură  2. ritual  3. ce ne ține treji", "fri", 42, CREMA, W / 2, 905, ax=.5,
         alpha=ph(b, 6, 1.2))
    return PAPER


# ------------------------------------------------------------------ 1 · Etiopia (paper): a goat line that gets livelier
GOAT = []
BERRIES = [420, 720, 1020, 1320, 1620]
for i in range(900):
    x = 160 + i * (1600 / 899)
    k = sum(1 for bx in BERRIES if x > bx)
    amp = 6 + 34 * k
    fr = 0.02 + 0.012 * k
    GOAT.append((x, 640 - amp * abs(math.sin((x - 160) * fr))))
GOAT = np.array(GOAT); GOAT_C = cumlen(GOAT)


def s_ch1(ctx, b, f):
    bg(ctx, PAPER)
    ctx.set_source(halftone(CREMA, 12, 2.6)); ctx.rectangle(110, 660, W - 220, 230); ctx.fill()
    riso(ctx, lambda c: text(ctx, "LEGENDĂ", "anton", 190, c, 110, 330, sc=back(ph(b, 8.3, .5))), CHERRY, COPPER, k=1.4)
    text(ctx, "c. 850", "anton", 150, ROAST, W - 110, 330, ax=1, sc=back(ph(b, 9, .5)))
    text(ctx, "ETIOPIA · KAFFA", "monob", 20, ROAST, 114, 390, alpha=ph(b, 9, 1))
    fr = eio(ph(b, 9, 8))
    rgba(ctx, ROAST); ctx.set_line_width(5); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    tip = path_partial(ctx, GOAT, GOAT_C, fr); ctx.stroke()
    for i, bx in enumerate(BERRIES):
        idx = int((bx - 160) / 1600 * 899)
        seen = GOAT_C[idx] / GOAT_C[-1] <= fr + 0.04
        s = back(ph(b, 9.5 + i * 1.4, .5)) * (0.4 if seen and fr * GOAT_C[-1] > GOAT_C[idx] + 30 else 1)
        rgba(ctx, CHERRY); ctx.arc(bx, 610, 16 * s, 0, 2 * PI); ctx.fill()
    if tip is not None:
        drip(ctx, tip[0], tip[1] - 26, 0.9 + 0.25 * pulse(b), COPPER)
    caption(ctx, b, 1, 10.5, ROAST)
    return ROAST


# ------------------------------------------------------------------ 2 · Yemen (night): awake all night — star trails
def s_ch2(ctx, b, f):
    bg(ctx, NIGHT)
    cx, cy = 1340, 300
    span = 0.25 + 1.6 * eo(ph(b, 18, 10))
    ctx.set_line_width(1.6)
    for r, a0, w in STARS:
        rgba(ctx, CREMA, 0.25 + 0.15 * w)
        ctx.arc(cx, cy, r, a0, a0 + span * (0.6 + 0.2 * w)); ctx.stroke()
    drip(ctx, cx, cy, 1.0 + 0.15 * pulse(b, 3), CREMA)
    riso(ctx, lambda c: text(ctx, "SEC. XV", "anton", 260, c, 110, 520, sc=back(ph(b, 18.3, .5))), PAPER, COPPER, dark=True, k=1.6)
    text(ctx, "toată noaptea treji", "fri", 64, CREMA, 116, 630, alpha=ph(b, 19.5, 1.2))
    # schematic: Etiopia → Marea Roșie → Mocha
    p = eio(ph(b, 21, 4))
    A, B = (1180, 860), (1640, 700)
    rgba(ctx, COPPER); ctx.set_line_width(4); ctx.set_dash([14, 10])
    ctx.move_to(*A); ctx.line_to(lerp(A[0], B[0], p), lerp(A[1], B[1], p)); ctx.stroke(); ctx.set_dash([])
    for (x, y), name, t0 in ((A, "ETIOPIA", 20.6), (B, "YEMEN · MOCHA", 24.6)):
        rgba(ctx, CHERRY); ctx.arc(x, y, 12 * back(ph(b, t0, .5)), 0, 2 * PI); ctx.fill()
        text(ctx, name, "monob", 22, CREMA, x, y - 26, ax=.5, alpha=ph(b, t0, .8))
    text(ctx, "schematic, nu la scară", "mono", 16, CREMA, 1640, 900, ax=1, alpha=0.6 * ph(b, 22, 1))
    caption(ctx, b, 2, 19.5, CREMA)
    return PAPER


# ------------------------------------------------------------------ 3 · cuvântul (paper): one word, many languages
WPOS = [(300, 360), (720, 360), (1140, 360), (1560, 360), (1560, 660), (1140, 660)]
FINAL = (560, 700)
THREAD = chaikin_open(np.array(WPOS + [(760, 660)], float))
THREAD_C = cumlen(THREAD)


def s_ch3(ctx, b, f):
    bg(ctx, PAPER)
    n_on = sum(1 for i in range(7) if b >= 29 + i * 1.25)
    frac = 0 if n_on == 0 else eio(ph(b, 29, 1.25 * 6.2)) if n_on < 7 else 1
    rgba(ctx, CHERRY); ctx.set_line_width(4)
    tip = path_partial(ctx, THREAD, THREAD_C, frac); ctx.stroke()
    for i, (w, fn, lab) in enumerate(WORDS):
        x, y = WPOS[i]; s = back(ph(b, 29 + i * 1.25, .45))
        if s <= 0:
            continue
        rgba(ctx, PAPER); ctx.arc(x, y - 40, 130 * s, 0, 2 * PI); ctx.fill()
        text(ctx, w, fn, 110 if fn == "anton" else 96, ROAST, x, y, ax=.5, sc=s)
        text(ctx, lab, "mono", 18, ROAST, x, y + 44, ax=.5, alpha=ph(b, 29.3 + i * 1.25, .6))
    s = back(ph(b, 36.5, .5))
    riso(ctx, lambda c: text(ctx, "CAFEA", "anton", 240, c, FINAL[0], FINAL[1] + 60, ax=.5, sc=s), CHERRY, COPPER, k=1.6)
    text(ctx, "română", "monob", 20, CHERRY, FINAL[0], FINAL[1] + 110, ax=.5, alpha=ph(b, 37, .6))
    if tip is not None and frac < 1:
        drip(ctx, tip[0], tip[1] - 22, 0.8, COPPER)
    if b >= 28.3:
        text_circle(ctx, "ISTANBUL · 1554 · PRIMA CAFENEA · ", "monob", 17, ROAST, 1600, 860 - 30, 82, b * 0.35,
                    alpha=ph(b, 28.3, .8))
        rgba(ctx, CHERRY); ctx.arc(1600, 830, 26 * back(ph(b, 28.5, .5)), 0, 2 * PI); ctx.fill()
    text(ctx, "un cuvânt", "fri", 64, ROAST, 110, 200, alpha=ph(b, 28.3, .8))
    caption(ctx, b, 3, 28.4, ROAST)
    return ROAST


# ------------------------------------------------------------------ 4 · DROP (palette per bar): pressure 1.5 → 9 bar
PALS = [(CHERRY, PAPER, ROAST), (ROAST, CREMA, CHERRY), (COPPER, ROAST, PAPER), (NIGHT, PAPER, COPPER)]


def s_drop(ctx, b, f):
    bgc, fg, acc = PALS[int((b - 40) // 4) % 4]
    bg(ctx, bgc)
    # drops falling on every beat (the through-line, multiplied)
    for k in range(12):
        x = 140 + (k * 157) % (W - 280)
        t = (b - 40 + k * 0.37) % 2
        drip(ctx, x, lerp(-60, H + 60, t / 2), 0.55, acc)
    gx, gy, R = 560, 520, 300
    bar = 1.5 if b < 44 else lerp(1.5, 9.0, eio(ph(b, 44, 3))) + 0.12 * math.sin(b * 9) * pulse(b, 4) * (b > 47)
    rgba(ctx, bgc); ctx.arc(gx, gy, R + 10, 0, 2 * PI); ctx.fill()
    rgba(ctx, fg); ctx.set_line_width(8); ctx.arc(gx, gy, R, 0, 2 * PI); ctx.stroke()
    a0, a1 = math.radians(135), math.radians(405)
    for v in range(11):
        a = lerp(a0, a1, v / 10)
        ctx.set_line_width(6 if v % 5 == 0 else 3)
        ctx.move_to(gx + math.cos(a) * (R - 18), gy + math.sin(a) * (R - 18))
        ctx.line_to(gx + math.cos(a) * (R - (60 if v % 5 == 0 else 40)), gy + math.sin(a) * (R - (60 if v % 5 == 0 else 40)))
        ctx.stroke()
        text(ctx, str(v), "monob", 24, fg, gx + math.cos(a) * (R - 92), gy + math.sin(a) * (R - 92) + 9, ax=.5)
    text(ctx, "BAR", "monob", 22, fg, gx, gy + 140, ax=.5)
    a = lerp(a0, a1, bar / 10)
    rgba(ctx, acc); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(gx, gy); ctx.line_to(gx + math.cos(a) * (R - 70), gy + math.sin(a) * (R - 70)); ctx.stroke()
    ctx.arc(gx, gy, 22, 0, 2 * PI); ctx.fill()
    late = b >= 47
    v = round(bar * 2) / 2 if b < 47 else 9
    word = ("%g BAR" % v).replace(".", ",")
    sz = fit_size("1,5 BAR", "anton", 860, 330)
    t0 = 40.2
    riso(ctx, lambda c: text(ctx, word, "anton", sz, c, 1400, 560, ax=.5, ay=.5, sc=back(ph(b, t0, .45)) * (1 + .04 * pulse(b, 8))),
         fg, acc, dark=bgc in (NIGHT, ROAST, CHERRY), k=2)
    sub = "espresso azi: ~9 bar · ~30 ml" if late else "1884 · Torino"
    text(ctx, sub, "fri", 54, fg, 1400, 790, ax=.5, alpha=ph(b, 47.5 if late else t0 + .5, 1) * (1 if late or b < 44 else 1 - ph(b, 44, .5)))
    caption(ctx, b, 4, 41, fg)
    return fg


# ------------------------------------------------------------------ 5 · drumul (night): beads on one thread
def geo(lon, lat):
    return (200 + (lon - 5) * 38, 1000 - lat * 18)


STOPS = [(geo(36, 7), "KAFFA", "legendă"), (geo(43, 13), "MOCHA", "sec. XV"), (geo(29, 41), "ISTANBUL", "1554"),
         (geo(7.7, 45), "TORINO", "1884"), (geo(28.9, 47), "CHIȘINĂU", "azi")]
ROUTE = chaikin_open(np.array([s[0] for s in STOPS], float))
ROUTE_C = cumlen(ROUTE)


def s_ch5(ctx, b, f):
    bg(ctx, NIGHT)
    frac = eio(ph(b, 56.5, 7))
    rgba(ctx, COPPER); ctx.set_line_width(4)
    tip = path_partial(ctx, ROUTE, ROUTE_C, frac); ctx.stroke()
    for i, ((x, y), name, yr) in enumerate(STOPS):
        t0 = 56.5 + i * 1.6
        last = i == len(STOPS) - 1
        r = (22 if last else 14) * back(ph(b, t0, .5)) * (1 + (.25 * pulse(b) if last else 0))
        rgba(ctx, CHERRY if last else CREMA); ctx.arc(x, y, r, 0, 2 * PI); ctx.fill()
        dx = -30 if name in ("TORINO",) else 30
        text(ctx, name, "anton", 64 if last else 48, CREMA, x + (dx if name != "CHIȘINĂU" else 40), y + 18,
             ax=1 if dx < 0 else 0, alpha=ph(b, t0, .6))
        text(ctx, yr, "monob", 20, COPPER, x + (dx if name != "CHIȘINĂU" else 40), y + 48, ax=1 if dx < 0 else 0, alpha=ph(b, t0 + .2, .6))
    if tip is not None and frac < 1:
        drip(ctx, tip[0], tip[1] - 22, 0.8, CREMA)
    text(ctx, "schematic, nu la scară", "mono", 16, CREMA, 114, 930, alpha=0.6 * ph(b, 57, 1))
    caption(ctx, b, 5, 58, CREMA)
    return PAPER


# ------------------------------------------------------------------ outro (paper): the drip returns
def s_outro(ctx, b, f):
    bg(ctx, PAPER)
    if b < 68:
        drip(ctx, W / 2, lerp(-60, 700, eio(ph(b, 66.5, 1.5)) ** 1.6), 1.3, ROAST)
    ripples(ctx, W / 2, 720, b, 68, COPPER, 3)
    riso(ctx, lambda c: text(ctx, "CAFEA", "anton", 220, c, W / 2, 560, ax=.5, sc=back(ph(b, 68, .5))), ROAST, CHERRY, k=1.4)
    text(ctx, "desenat în cod · sunet sintetizat", "mono", 20, ROAST, W / 2, 860, ax=.5, alpha=ph(b, 68.6, 1))
    return ROAST


NAMES = {0: ("00", "CAFEA", "—"), 8: ("01", "ETIOPIA", "c. 850"), 18: ("02", "YEMEN", "SEC. XV"), 28: ("03", "CUVÂNTUL", "1554"),
         40: ("04", "PRESIUNE", "1884"), 56: ("05", "DRUMUL", "AZI"), 66: ("06", "CAFEA", "—")}


def hud(ctx, b, fg):
    reg_marks(ctx, fg, (CHERRY, COPPER, CARDAMOM, CREMA, ROAST))
    k = max(s for s in NAMES if b >= s)
    num, name, yr = NAMES[k]
    text(ctx, "PLANȘA %s / 06 · %s" % (num, name), "monob", 15, fg, W - 70, 86, ax=1, alpha=0.85)
    text(ctx, yr, "monob", 15, fg, 70, 86, alpha=0.85)
    # progress thread with chapter beads
    rgba(ctx, fg, 0.35); ctx.set_line_width(2); ctx.move_to(110, 1040); ctx.line_to(W - 110, 1040); ctx.stroke()
    px = lerp(110, W - 110, cl(b / 72))
    rgba(ctx, fg, 0.9); ctx.move_to(110, 1040); ctx.line_to(px, 1040); ctx.stroke()
    for s in NAMES:
        x = lerp(110, W - 110, s / 72)
        rgba(ctx, CHERRY if b >= s else fg, 0.9 if b >= s else 0.35); ctx.arc(x, 1040, 5, 0, 2 * PI); ctx.fill()


SCENES = [(0, s_intro), (8, s_ch1), (18, s_ch2), (28, s_ch3), (40, s_drop), (56, s_ch5), (66, s_outro)]
run(SCENES, 72, bpm=96, name="cafea", hud=hud,
    wipes=[(8, CHERRY, COPPER), (18, ROAST, COPPER), (28, CREMA, CHERRY), (40, CHERRY, ROAST, iris_wipe),
           (56, COPPER, NIGHT), (66, CREMA, COPPER)],
    glitches=[(17.5, 18.1)], flashes=[(40, WHITE, .5)], fade_out=70)
