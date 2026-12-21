// NORD — vertical teaser (concept 6, "One sentence"): "Latte-ul tău … gata când ajungi".
// The sentence's noun (latte) becomes the product: a message on the phone, then the order card that brews it.
import React from 'react';
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from 'remotion';
import { accel, at, ease, fonts, Ground, lightUI, mix, springAt, springs, creep, softShadow } from '../../kit';
import { ActionMorph, PhoneDrop, Pointer, RiseLine, lookLight } from '../../kit';

// World: light ground, one accent from the product's object (copper of a cezve / roasted crema), Inter.
const GROUND = '#F4F5F7';
const INK = '#14110F';
const ACCENT = '#C2571A'; // candidates: crema #C9873E, copper #C2571A, roast #5A3420 -> copper reads at 4.6:1 on white
const L = lookLight(ACCENT, GROUND);
const UI = { ...lightUI, accent: ACCENT, shadow: `inset 0 1px 0 rgba(255,255,255,.9), ${softShadow(3, GROUND)}` };

export const T = {
  open: 0,
  hookOut: 26,
  phone: 28,
  card: 140,
  press: 166,
  cardOut: 274,
  line: 284,
  lineOut: 330,
  lockup: 336,
  end: 395,
} as const;

export const JOINS: ({ at: number; len: number } | number)[] = [
  { at: T.phone, len: 18 },
  { at: T.card - 6, len: 24 },
  { at: T.cardOut, len: 14 },
  { at: T.lockup, len: 14 },
];
export const LOCKUP = T.lockup;

const Hook: React.FC = () => (
  <RiseLine text="Latte-ul tău" at={-8} size={132} weight={540} color={INK} y={720} leaveAt={T.hookOut} />
);

const Phone: React.FC = () => (
  <PhoneDrop
    L={L}
    at={T.phone}
    n={{ title: 'NORD', body: 'Latte mare, ca de obicei?', time: 'acum', icon: 'Coffee', colors: ['#D9762F', '#9C3F0E'] } as any}
    older={[{ title: 'Calendar', body: 'Ședință la 9:30', time: '8:05', icon: 'Calendar', colors: ['#FF7A6B', '#E2392E'] } as any,
            { title: 'Meteo', body: '2° · ceață dimineața', time: '7:40', icon: 'Cloud', colors: ['#6E7787', '#2F3542'] } as any]}
    date="Luni, 21 decembrie"
    time="8:31"
    reply="Da, vin acum"
    screen="#2B1A12"
    w={540}
    y={980}
    backAt={90}
    leaveAt={104}
  />
);

const ROWS: [string, string][] = [['Espresso', '30 ml'], ['Lapte', '150 ml'], ['Spumă', '30 ml']];

const Order: React.FC = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const inn = springAt(f, fps, T.card, springs.card);
  const out = accel(f, T.cardOut, 14);
  const y = mix(inn, 900, 0) - out * 1400;
  const drift = 1 + 0.025 * creep(f, T.card, 140);
  if (f < T.card - 2 || f > T.cardOut + 16) return null;
  return (
    <AbsoluteFill style={{ transform: `translateY(${y}px) scale(${drift})` }}>
      <div style={{ position: 'absolute', left: 160, top: 620, width: 760, height: 660, borderRadius: 40, background: '#fff', boxShadow: UI.shadow, fontFamily: fonts.inter, color: INK, padding: 56, boxSizing: 'border-box' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 18 }}>
          <div style={{ width: 64, height: 64, borderRadius: 32, background: ACCENT, color: '#fff', display: 'grid', placeItems: 'center', fontWeight: 650, fontSize: 30 }}>N</div>
          <div>
            <div style={{ fontSize: 30, fontWeight: 560 }}>NORD · str. Pușkin</div>
            <div style={{ fontSize: 24, color: '#6B7280' }}>ridicare la tejghea</div>
          </div>
        </div>
        <div style={{ fontSize: 64, fontWeight: 560, letterSpacing: '-0.02em', marginTop: 44 }}>Latte mare</div>
        <div style={{ marginTop: 20 }}>
          {ROWS.map(([a, b], i) => {
            const p = at(f, T.card + 8 + i * 4, 14, ease.out);
            return (
              <div key={a} style={{ display: 'flex', justifyContent: 'space-between', fontSize: 32, padding: '14px 0', borderBottom: '1px solid rgba(15,23,42,0.08)', opacity: p, transform: `translateY(${(1 - p) * 18}px)` }}>
                <span>{a}</span><span style={{ color: '#6B7280', fontVariantNumeric: 'tabular-nums' }}>{b}</span>
              </div>
            );
          })}
        </div>
      </div>
      <ActionMorph L={L} label="Comandă · 45 lei" working="Se prepară" doneLabel="Gata la 8:37" at={T.card} pressAt={T.press - T.card} hoverAt={T.press - T.card - 7} dur={50} x={540} y={1190} w={560} trackW={640} size={38} />
    </AbsoluteFill>
  );
};

const Line: React.FC = () => <RiseLine text="gata când ajungi" at={T.line} size={120} weight={540} color={INK} y={900} leaveAt={T.lineOut} />;

const Lockup: React.FC = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (f < T.lockup - 2) return null;
  const dot = springAt(f, fps, T.lockup, springs.card);
  const word = at(f, T.lockup + 6, 16, ease.out);
  const cta = at(f, T.lockup + 14, 16, ease.out);
  const breath = 1 + 0.02 * creep(f, T.lockup, 60);
  return (
    <AbsoluteFill style={{ justifyContent: 'center', alignItems: 'center', transform: `scale(${breath})` }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: 28, marginTop: -80 }}>
        <div style={{ width: 92, height: 92, borderRadius: 46, background: ACCENT, transform: `scale(${dot})` }} />
        <div style={{ fontFamily: fonts.inter, fontSize: 150, fontWeight: 600, letterSpacing: '-0.035em', color: INK, clipPath: `inset(0 ${(1 - word) * 100}% 0 0)`, transform: `translateX(${(1 - word) * -24}px)` }}>NORD</div>
      </div>
      <div style={{ position: 'absolute', top: 1060, fontFamily: fonts.inter, fontSize: 46, fontWeight: 480, color: INK, opacity: cta, transform: `translateY(${(1 - cta) * 20}px)` }}>
        Comandă din aplicație
      </div>
    </AbsoluteFill>
  );
};

export const Film: React.FC = () => {
  const f = useCurrentFrame();
  // a slow camera that never stops (log-scale push + a soft vertical breath): no frame is dead still
  const cam = Math.exp(0.05 * f / T.end);
  const bob = 10 * Math.sin((f / T.end) * Math.PI * 3);
  return (
    <AbsoluteFill>
      <Ground color={GROUND} />
      <AbsoluteFill style={{ transform: `translateY(${bob}px) scale(${cam})` }}>
      {f < T.hookOut + 16 && <Hook />}
      {f >= T.phone - 2 && f < T.card + 20 && <Phone />}
      <Order />
      {f >= T.line - 2 && f < T.lineOut + 16 && <Line />}
      <Lockup />
      {f >= T.press - 26 && f < T.press + 24 && (
        <Pointer touch keys={[{ f: T.press - 22, x: 860, y: 1560 }, { f: T.press - 6, x: 560, y: 1192 }]} clicks={[T.press]} size={84} exitAt={T.press + 8} exitDur={10} />
      )}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

export const duration = T.end;
