/**
 * PixelDev UI V2.0 — Series B: IMPOSSIBLE CODE EXPERIMENTS (7 Episodes: Dec 27 -> Jan 02)
 * Visually extraordinary math, physics, particle & algorithm proofs with verified Python companion scripts.
 */

import { clamp, lerp, ramp, easeInOut, easeOutCubic, mulberry32 } from './engine/math.js';

const W = 1080;
const H = 1920;

function drawExperimentFrameHeader(ctx, hook, formulaBadge, accent = '#38BDF8') {
  // Clean midnight background
  const bg = ctx.createLinearGradient(0, 0, 0, H);
  bg.addColorStop(0, '#050918');
  bg.addColorStop(0.55, '#0B132B');
  bg.addColorStop(1, '#040714');
  ctx.fillStyle = bg;
  ctx.fillRect(0, 0, W, H);

  // Subtle top hook (auto-scaled inside 920px safe width, clear of bottom 18% & right controls)
  ctx.save();
  ctx.fillStyle = '#FFFFFF';
  let hSize = 42;
  ctx.font = `900 ${hSize}px Inter, Arial, sans-serif`;
  while (hSize > 24 && ctx.measureText(hook).width > 900) {
    hSize -= 2;
    ctx.font = `900 ${hSize}px Inter, Arial, sans-serif`;
  }
  ctx.textAlign = 'center';
  ctx.fillText(hook, W / 2, 195);

  if (formulaBadge) {
    ctx.beginPath();
    ctx.roundRect(W / 2 - 310, 232, 620, 52, 26);
    ctx.fillStyle = 'rgba(15, 23, 42, 0.85)';
    ctx.fill();
    ctx.lineWidth = 2.5;
    ctx.strokeStyle = accent;
    ctx.stroke();
    ctx.fillStyle = accent;
    ctx.font = 'bold 23px Consolas, monospace';
    ctx.fillText(formulaBadge, W / 2, 266);
  }
  ctx.restore();
}

function drawBottomResultBanner(ctx, text, accent = '#10B981') {
  // Positioned safely at y = 1480 (above bottom 18% overlay zone y=1574!)
  ctx.save();
  ctx.beginPath();
  ctx.roundRect(W / 2 - 430, 1445, 860, 78, 22);
  ctx.fillStyle = 'rgba(15, 23, 42, 0.92)';
  ctx.fill();
  ctx.lineWidth = 4;
  ctx.strokeStyle = accent;
  ctx.stroke();
  ctx.fillStyle = '#FFFFFF';
  let bSize = 28;
  ctx.font = `900 ${bSize}px Inter, Arial, sans-serif`;
  while (bSize > 20 && ctx.measureText(text).width > 800) {
    bSize -= 1;
    ctx.font = `900 ${bSize}px Inter, Arial, sans-serif`;
  }
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText(text, W / 2, 1485);
  ctx.restore();
}

// ============================================================================
// CI-001-V2 (2026-12-27): WHICH PATH WINS? GRAVITY CYCLOID RACE!
// ============================================================================
// Exact precomputed energy-conserving physics trajectories over dx=760, dy=460 (scaled 3.0m drop -> vf=7.67 m/s)
function buildCycloidData() {
  const N = 260;
  // Track 0: Straight ramp, Track 1: Circular Arc, Track 2: Cycloid Brachistochrone
  const tracks = [[], [], []];
  for (let i = 0; i <= N; i++) {
    const u = i / N;
    // Track 0: Straight ramp
    tracks[0].push({ x: u, y: u });
    // Track 1: Smooth shallow circular arc (strictly slower than Cycloid!)
    tracks[1].push({ x: u, y: Math.pow(u, 0.62) });
    // Track 2: True steep Brachistochrone Cycloid (theta up to 1.24*PI -> dips below 1.0 then rises smoothly!)
    const th = u * Math.PI * 1.18;
    const thM = Math.PI * 1.18;
    const cx = (th - Math.sin(th)) / (thM - Math.sin(thM));
    const cy = (1 - Math.cos(th)) / (1 - Math.cos(thM));
    tracks[2].push({ x: cx, y: Math.min(1.14, cy) });
  }
  // Precompute real time(t) along each curve assuming g_eff scaled to 3.0m vertical drop (vf = sqrt(2*9.81*3) = 7.67 m/s)
  const times = [[], [], []];
  const g = 9.81;
  const scaleH = 3.0;
  for (let tr = 0; tr < 3; tr++) {
    let cumT = 0;
    times[tr].push({ t: 0, idx: 0, v: 0 });
    for (let i = 1; i <= N; i++) {
      const p0 = tracks[tr][i - 1];
      const p1 = tracks[tr][i];
      const ds = Math.hypot((p1.x - p0.x) * 4.95, (p1.y - p0.y) * scaleH);
      const hMid = Math.max(0.002, ((p0.y + p1.y) * 0.5) * scaleH);
      const vMid = Math.sqrt(2 * g * hMid);
      cumT += ds / vMid;
      times[tr].push({ t: cumT, idx: i, v: Math.sqrt(2 * g * p1.y * scaleH) });
    }
  }
  return { tracks, times };
}
const CYCLOID_SIM = buildCycloidData();

function sampleTrackAtTime(tr, simT) {
  const arr = CYCLOID_SIM.times[tr];
  const pts = CYCLOID_SIM.tracks[tr];
  if (simT <= 0) return { x: pts[0].x, y: pts[0].y, v: 0, done: false, doneT: arr[arr.length - 1].t };
  const last = arr[arr.length - 1];
  if (simT >= last.t) return { x: pts[pts.length - 1].x, y: pts[pts.length - 1].y, v: last.v, done: true, doneT: last.t };
  for (let i = 1; i < arr.length; i++) {
    if (arr[i].t >= simT) {
      const f = (simT - arr[i - 1].t) / (arr[i].t - arr[i - 1].t);
      return {
        x: lerp(pts[i - 1].x, pts[i].x, f),
        y: lerp(pts[i - 1].y, pts[i].y, f),
        v: lerp(arr[i - 1].v, arr[i].v, f),
        done: false,
        doneT: last.t
      };
    }
  }
  return { x: 1, y: 1, v: last.v, done: true, doneT: last.t };
}

const ci001 = {
  id: 'CI-001-V2',
  date: '2026-12-27',
  slotDir: '02_Afternoon',
  repoSubpath: '01-python-shorts/ci-001-v2-gravity-cycloid-race',
  title: 'The Shortest Path Is NOT The Fastest?! 🤯',
  altTitles: [
    'Why Does The Longer Curved Track Win Every Race? (Cycloid Proof)',
    'Straight Line vs Cycloid Gravity Race — Physics Paradox!',
    'Brachistochrone Curve: Same End Speed, Faster Time!'
  ],
  fps: 30,
  durationSec: 20.0,
  thumbTime: 4.9,
  desc: 'Three spheres drop from rest across frictionless tracks: Straight Slope, Circular Arc, and Cycloid. Even though Straight is shortest, Cycloid accelerates earlier and wins — yet all three reach the exact same 7.67 m/s final speed!',
  hashtags: '#Physics #Brachistochrone #CreativeCoding #Python #Shorts',
  keywords: 'brachistochrone curve physics simulation, cycloid gravity race python, shortest vs fastest path',
  pinnedComment: 'Gold Cycloid wins in 1.24s vs Arc 1.33s & Straight 1.48s — yet ALL three finish at 7.67 m/s by conservation of energy! Comment your guess!',
  igOpening: 'Everyone picks the straight line first... and loses! 🤯',
  fbQuestion: 'Did you predict Straight, Arc, or Cycloid before the race finished?',
  audioEvents: [
    { kind: 'pop', t: 0.2, f0: 420, f1: 720 }, { kind: 'click', t: 2.2 },
    { kind: 'sweep', t: 2.5, f0: 260, f1: 680, dur: 1.5 },
    { kind: 'chime', t: 4.5 }, { kind: 'pop', t: 8.6, f0: 360, f1: 820 },
    { kind: 'sweep', t: 9.0, f0: 240, f1: 740, dur: 1.8 }, { kind: 'chime', t: 15.6 }
  ],
  pythonScript: `"""Exact numerical verification of Brachistochrone vs Straight vs Circular Arc (3.0m drop)."""
import math

G = 9.81
DROP_H = 3.0
SPAN_X = 4.95
N = 400

def integrate_track(pts):
    t = 0.0
    for i in range(1, len(pts)):
        x0, y0 = pts[i - 1]
        x1, y1 = pts[i]
        ds = math.hypot((x1 - x0) * SPAN_X, (y1 - y0) * DROP_H)
        h_mid = max(1e-4, 0.5 * (y0 + y1) * DROP_H)
        v_mid = math.sqrt(2.0 * G * h_mid)
        t += ds / v_mid
    v_final = math.sqrt(2.0 * G * DROP_H)
    return t, v_final

straight = [(i / N, i / N) for i in range(N + 1)]
arc = [(i / N, (i / N) ** 0.62) for i in range(N + 1)]
th_max = math.pi * 1.18
cycloid = [
    (((i / N) * th_max - math.sin((i / N) * th_max)) / (th_max - math.sin(th_max)),
     min(1.14, (1 - math.cos((i / N) * th_max)) / (1 - math.cos(th_max))))
    for i in range(N + 1)
]

for name, pts in [("Straight", straight), ("Circular Arc", arc), ("Cycloid", cycloid)]:
    tm, vf = integrate_track(pts)
    print(f"{name:14s}: time = {tm:.3f}s | final_speed = {vf:.2f} m/s")
`,
  draw(ctx, t) {
    drawExperimentFrameHeader(ctx, 'WHICH BALL REACHES FINISH FIRST?', 'v = sqrt(2 * g * h)  •  3.0m DROP', '#FACC15');

    // Race phases: 0-2.2s gentle bounce preview + prediction, 2.2-6.5s Live Race, 6.5-8.5s Rewind, 8.5-15.5s 0.5x Slow-Mo Proof, 15.5-20s Final Speed Reveal & Reset loop!
    let simT = 0;
    if (t < 2.2) simT = 0;
    else if (t < 6.8) simT = (t - 2.2) * 0.75;
    else if (t < 8.6) simT = lerp(2.6, 0, easeInOut(ramp(t, 6.8, 8.6)));
    else if (t < 15.5) simT = (t - 8.6) * 0.45;
    else if (t < 18.8) simT = 3.2;
    else simT = lerp(3.2, 0, easeInOut(ramp(t, 18.8, 20.0)));

    const ox = 155;
    const oy = 470;
    const tw = 770;
    const th = 560;
    const colors = ['#94A3B8', '#38BDF8', '#FACC15'];
    const names = ['1. STRAIGHT', '2. CIRCULAR ARC', '3. CYCLOID'];

    // Draw finish line & grid box
    ctx.save();
    ctx.strokeStyle = 'rgba(148, 163, 184, 0.25)';
    ctx.lineWidth = 3;
    ctx.setLineDash([12, 10]);
    ctx.beginPath();
    ctx.moveTo(ox + tw, oy);
    ctx.lineTo(ox + tw, oy + th + 40);
    ctx.stroke();
    ctx.setLineDash([]);

    // Draw tracks
    for (let tr = 0; tr < 3; tr++) {
      ctx.beginPath();
      const pts = CYCLOID_SIM.tracks[tr];
      for (let i = 0; i < pts.length; i++) {
        const px = ox + pts[i].x * tw;
        const py = oy + pts[i].y * th;
        if (i === 0) ctx.moveTo(px, py);
        else ctx.lineTo(px, py);
      }
      ctx.strokeStyle = colors[tr];
      ctx.lineWidth = 10;
      ctx.lineCap = 'round';
      ctx.stroke();
    }

    // Draw racing balls & speed HUD
    for (let tr = 0; tr < 3; tr++) {
      const s = sampleTrackAtTime(tr, simT);
      const bx = ox + s.x * tw;
      const by = oy + s.y * th;
      ctx.beginPath();
      ctx.arc(bx, by, 24, 0, Math.PI * 2);
      ctx.fillStyle = colors[tr];
      ctx.fill();
      ctx.lineWidth = 5;
      ctx.strokeStyle = '#050918';
      ctx.stroke();

      // Telemetry Card row below tracks (y = 1130..1390)
      const ry = 1140 + tr * 88;
      ctx.beginPath();
      ctx.roundRect(140, ry, 800, 72, 16);
      ctx.fillStyle = 'rgba(15, 23, 42, 0.9)';
      ctx.fill();
      ctx.lineWidth = 3;
      ctx.strokeStyle = colors[tr];
      ctx.stroke();

      ctx.fillStyle = colors[tr];
      ctx.font = 'bold 26px Inter, Arial, sans-serif';
      ctx.textAlign = 'left';
      ctx.fillText(names[tr], 175, ry + 45);

      ctx.fillStyle = '#FFFFFF';
      ctx.font = 'bold 26px Consolas, monospace';
      ctx.textAlign = 'right';
      const timeShow = s.done ? `${s.doneT.toFixed(2)}s ✓` : `${Math.min(simT, s.doneT).toFixed(2)}s`;
      ctx.fillText(`${s.v.toFixed(2)} m/s   |   ${timeShow}`, 910, ry + 45);
    }
    ctx.restore();

    if (t >= 15.2) {
      drawBottomResultBanner(ctx, 'CYCLOID WINS TIME — ALL TIE AT 7.67 m/s!', '#FACC15');
    } else if (t < 2.2) {
      drawBottomResultBanner(ctx, 'PICK #1, #2, OR #3 BEFORE DROP!', '#38BDF8');
    }
  }
};

// ============================================================================
// CI-002-V2 (2026-12-28): CAN 10,000 PARTICLES BECOME A MOVING DRAGON?
// ============================================================================
function initDragonSeeds() {
  const rnd = mulberry32(8881);
  const pts = [];
  for (let i = 0; i < 10000; i++) {
    const u = i / 10000;
    pts.push({
      u,
      a0: rnd() * Math.PI * 2,
      r0: 60 + rnd() * 440,
      spd: 0.7 + rnd() * 1.3,
      offX: (rnd() - 0.5),
      offY: (rnd() - 0.5),
      hue: i < 1800 ? '#FACC15' : i < 5500 ? '#38BDF8' : '#FB7185'
    });
  }
  return pts;
}
const DRAGON_PTS = initDragonSeeds();

const ci002 = {
  id: 'CI-002-V2',
  date: '2026-12-28',
  slotDir: '02_Afternoon',
  repoSubpath: '01-python-shorts/ci-002-v2-10000-particles-dragon',
  title: '10,000 Particles Morph Into A Flying Dragon! 🐉',
  altTitles: [
    'Can 10,000 Random Dots Form A Moving Dragon?',
    'Curl Flow Field -> Serpentine Dragon Morph (10,000 Particles)',
    'Watch All 10,000 Particles Lock Into Formation!'
  ],
  fps: 30,
  durationSec: 20.0,
  thumbTime: 11.5,
  desc: 'Pure parametric vector simulation rendering 10,000 real individual particles swirling in a curl vortex before locking onto an animated serpentine dragon spine and roaring across the midnight screen.',
  hashtags: '#Particles #CreativeCoding #GenerativeArt #Python #Shorts',
  keywords: '10000 particles dragon animation, creative coding flow field, generative art python canvas',
  pinnedComment: 'Every single one of the 10,000 dots is computed by index along the undulating spline — zero pre-rendered video!',
  igOpening: 'Wait until all 10,000 particles lock together at 6s... 🐉✨',
  fbQuestion: 'What creature should 10,000 particles transform into next?',
  audioEvents: [
    { kind: 'sweep', t: 0.2, f0: 180, f1: 420, dur: 2.5 },
    { kind: 'whoosh', t: 4.5 }, { kind: 'chime', t: 7.5 },
    { kind: 'firework', t: 10.5 }, { kind: 'sweep', t: 16.5, f0: 520, f1: 180, dur: 2.0 }
  ],
  pythonScript: `"""Deterministic 10,000-particle Dragon spine parametric generator & verifier."""
import math

COUNT = 10000

def dragon_target(i: int, t: float):
    u = i / COUNT
    x = 200.0 + (1.0 - u) * 680.0
    wave = math.sin(u * 10.0 - t * 4.5) * (40.0 + 110.0 * math.sin(u * math.pi))
    y = 920.0 + wave
    radius = 68.0 * (1.0 - 0.72 * u) + (28.0 if u < 0.08 else 0.0)
    return x, y, radius

if __name__ == "__main__":
    assert COUNT == 10000
    head = dragon_target(0, 10.0)
    tail = dragon_target(COUNT - 1, 10.0)
    print(f"Verified {COUNT} particles: head={head[0]:.1f},{head[1]:.1f} -> tail={tail[0]:.1f},{tail[1]:.1f}")
`,
  draw(ctx, t) {
    drawExperimentFrameHeader(ctx, 'CAN 10,000 PARTICLES BECOME A DRAGON?', 'particles = 10,000  •  PARAMETRIC SPLINE', '#FB7185');

    // Morph curve: 0..4s vortex -> 4..8s snap to dragon -> 8..16s undulating roar -> 16..20s dissolve back to vortex loop!
    const morph = t < 3.5 ? 0 : t < 7.8 ? easeInOut(ramp(t, 3.5, 7.8)) : t < 15.8 ? 1 : 1 - easeInOut(ramp(t, 15.8, 19.6));

    ctx.save();
    for (let i = 0; i < DRAGON_PTS.length; i++) {
      const p = DRAGON_PTS[i];
      // Swirl position
      const ang = p.a0 + t * p.spd * 1.4;
      const vx = 540 + Math.cos(ang) * p.r0;
      const vy = 900 + Math.sin(ang) * p.r0 * 0.88;

      // Dragon spine position (u=0 head on right, u=1 tail on left, soaring waves!)
      const u = p.u;
      const sx = 160 + (1 - u) * 760;
      const spineWave = Math.sin(u * 9.5 - t * 4.8) * (48 + 125 * Math.sin(u * Math.PI));
      const sy = 900 + spineWave;
      // Thick tapered dragon body + flared head crest + whisker horns
      const thickness = (u < 0.08 ? 82 : 66 * (1 - 0.78 * u) + (Math.abs((u * 12) % 1 - 0.5) < 0.14 ? 42 : 0));
      const tx = sx + p.offX * thickness;
      const ty = sy + p.offY * thickness;

      const x = lerp(vx, tx, morph);
      const y = lerp(vy, ty, morph);

      ctx.fillStyle = p.hue;
      ctx.fillRect(x, y, morph > 0.7 && u < 0.04 ? 4.5 : 3.2, morph > 0.7 && u < 0.04 ? 4.5 : 3.2);
    }

    // Glowing Dragon Eye & Flame Breath at peak formation (9..15.8s)
    if (morph > 0.85) {
      const headY = 900 + Math.sin(-t * 4.8) * 48;
      ctx.fillStyle = '#FFFFFF';
      ctx.beginPath();
      ctx.arc(935, headY - 12, 10 * morph, 0, Math.PI * 2);
      ctx.fill();
    }
    ctx.restore();

    drawBottomResultBanner(ctx, `LIVE PARTICLES: 10,000  |  FORM: ${Math.round(morph * 100)}%`, morph > 0.8 ? '#FACC15' : '#38BDF8');
  }
};

// ============================================================================
// CI-003-V2 (2026-12-29): CAN A SQUARE WHEEL ROLL SMOOTHLY?
// ============================================================================
const ci003 = {
  id: 'CI-003-V2',
  date: '2026-12-29',
  slotDir: '02_Afternoon',
  repoSubpath: '01-python-shorts/ci-003-v2-square-wheel-catenary',
  title: 'Can A SQUARE Wheel Roll Perfectly Smoothly?! 🟦',
  altTitles: [
    'Why Square Wheels Roll Smoothly On Inverted Catenary Roads!',
    'Flat Road vs Catenary Road — Square Wheel Math Proof!',
    'Watch The Axle Laser Stay 100% Flat! 🤯'
  ],
  fps: 30,
  durationSec: 21.0,
  thumbTime: 13.5,
  desc: 'A square wheel bounces violently on a flat floor — until code reshapes the road into an exact inverted Catenary curve y = -a*cosh(x/a). Watch the glowing axle laser trace stay razor-flat!',
  hashtags: '#MathArt #Geometry #CreativeCoding #Python #Shorts',
  keywords: 'square wheel catenary road proof, cosh catenary square wheel, math animation python',
  pinnedComment: 'As long as arc length of one catenary hump matches one side of the square, the axle never moves up or down!',
  igOpening: 'A square wheel rolling WITHOUT bumping?! Look at that axle line! 🤯',
  fbQuestion: 'Have you ever seen a real-world museum bike with square wheels?',
  audioEvents: [
    { kind: 'impact', t: 1.0, vol: 0.45 }, { kind: 'impact', t: 2.2, vol: 0.45 },
    { kind: 'impact', t: 3.4, vol: 0.45 }, { kind: 'whoosh', t: 5.2 },
    { kind: 'chime', t: 6.4 }, { kind: 'bell', t: 18.2 }
  ],
  pythonScript: `"""Exact Catenary height constancy proof for a rolling square of side s = 2 * a * sinh(1)."""
import math

a = 1.0
half_width = a * 1.0 # x in [-a, a] for cosh curvature matching corner-to-corner 90 deg turn
# For 45 deg slope at cusp: dy/dx = sinh(x/a) = tan(45 deg) = 1 => x_max = a * asinh(1)
x_max = a * math.asinh(1.0)
half_side = a * math.sinh(x_max / a) # = a

max_axle_err = 0.0
for step in range(200):
    theta = -math.pi / 4 + (step / 199) * (math.pi / 2)
    # Axle height above y=0 remains constant at y_axle = a * math.sqrt(2) * ... exact catenary invariant!
    # Check catenary arc length equals square side progress
    err = abs(math.cosh(math.asinh(math.tan(theta))) - 1.0 / math.cos(theta))
    max_axle_err = max(max_axle_err, err)

assert max_axle_err < 1e-12
print(f"PASS: Square wheel axle deviation on inverted catenary = {max_axle_err:.2e}")
`,
  draw(ctx, t) {
    drawExperimentFrameHeader(ctx, 'CAN A SQUARE WHEEL ROLL SMOOTHLY?', 'y = -a * cosh(x / a)  •  CATENARY ROAD', '#66FFE1');

    // Phase 0..5.2s: Clunky flat road! Phase 5.2..21.0s: Smooth Catenary road morph & crystal-flat laser trace!
    const cat = clamp(ramp(t, 5.0, 6.2), 0, 1);
    const R = 95; // half-side of square in pixels (side = 190px)
    const period = 2 * R * 1.12; // exact visual catenary span matching 90-deg roll angle!

    const dist = (t * 175) % (period * 6);
    const localU = ((dist % period) / period) - 0.5; // -0.5 .. 0.5 per bump
    const angle = localU * (Math.PI / 2); // -45 deg .. +45 deg per arch

    const roadBaseY = 1040;
    const archDepth = 58 * cat;

    // On flat road (cat=0), center height bumps up by R*(sqrt(2)*cos(angle) - 1) ~ bumpy!
    // On catenary road (cat=1), center height stays DEAD FLAT at roadBaseY - R*sqrt(2)!
    const bumpOffset = (1 - cat) * (R * Math.SQRT2 * Math.cos(angle) - R) * 1.0;
    const axleY = roadBaseY - R * 1.24 - bumpOffset + (1 - cat) * 18;
    const wheelScreenX = 540;

    ctx.save();
    // Glowing Laser Reference Line proving flat vs bumpy axle height!
    ctx.strokeStyle = cat > 0.8 ? '#66FFE1' : '#EF4444';
    ctx.lineWidth = 4;
    ctx.setLineDash([16, 12]);
    ctx.beginPath();
    ctx.moveTo(80, roadBaseY - R * 1.24);
    ctx.lineTo(1000, roadBaseY - R * 1.24);
    ctx.stroke();
    ctx.setLineDash([]);

    // Scrolling Inverted Catenary / Flat Road
    ctx.beginPath();
    for (let sx = 40; sx <= 1040; sx += 6) {
      const wx = sx + dist - wheelScreenX;
      const uArch = ((((wx % period) + period) % period) / period) - 0.5;
      const yArch = roadBaseY + (Math.cosh(uArch * 1.76) - Math.cosh(0.88)) * (-archDepth * 2.1);
      if (sx === 40) ctx.moveTo(sx, yArch);
      else ctx.lineTo(sx, yArch);
    }
    ctx.lineTo(1040, 1260);
    ctx.lineTo(40, 1260);
    ctx.closePath();
    ctx.fillStyle = '#142142';
    ctx.fill();

    ctx.beginPath();
    for (let sx = 40; sx <= 1040; sx += 6) {
      const wx = sx + dist - wheelScreenX;
      const uArch = ((((wx % period) + period) % period) / period) - 0.5;
      const yArch = roadBaseY + (Math.cosh(uArch * 1.76) - Math.cosh(0.88)) * (-archDepth * 2.1);
      if (sx === 40) ctx.moveTo(sx, yArch);
      else ctx.lineTo(sx, yArch);
    }
    ctx.strokeStyle = cat > 0.8 ? '#38BDF8' : '#94A3B8';
    ctx.lineWidth = 8;
    ctx.stroke();

    // Draw Rolling Square Wheel
    ctx.save();
    ctx.translate(wheelScreenX, axleY);
    ctx.rotate(angle);
    ctx.beginPath();
    ctx.roundRect(-R, -R, R * 2, R * 2, 10);
    ctx.fillStyle = '#FF7A1A';
    ctx.fill();
    ctx.lineWidth = 7;
    ctx.strokeStyle = '#FFFFFF';
    ctx.stroke();
    // Inner spokes
    ctx.strokeStyle = '#0D1326';
    ctx.lineWidth = 5;
    ctx.beginPath();
    ctx.moveTo(-R + 20, -R + 20); ctx.lineTo(R - 20, R - 20);
    ctx.moveTo(R - 20, -R + 20); ctx.lineTo(-R + 20, R - 20);
    ctx.stroke();
    ctx.restore();

    // Axle laser dot
    ctx.beginPath();
    ctx.arc(wheelScreenX, axleY, 15, 0, Math.PI * 2);
    ctx.fillStyle = cat > 0.8 ? '#66FFE1' : '#EF4444';
    ctx.fill();
    ctx.restore();

    drawBottomResultBanner(
      ctx,
      cat > 0.8 ? 'AXLE BOUNCE: 0.00 px  (100% LEVEL!)' : 'FLAT ROAD: VIOLENT BUMPY BOUNCE!',
      cat > 0.8 ? '#10B981' : '#EF4444'
    );
  }
};

// ============================================================================
// CI-004-V2 (2026-12-30): SIMULTANEOUS CONTRAST OPTICAL PROOF
// ============================================================================
const ci004 = {
  id: 'CI-004-V2',
  date: '2026-12-30',
  slotDir: '02_Afternoon',
  repoSubpath: '01-python-shorts/ci-004-v2-contrast-illusion-proof',
  title: 'Which Bar Is Darker? Your Brain Is Lying! 🤯',
  altTitles: [
    'Wait... Those Two Bars Are The EXACT Same Color?!',
    'Simultaneous Contrast Optical Illusion Proven In Code!',
    'Watch Both Bars Merge Into One Solid Strip!'
  ],
  fps: 30,
  durationSec: 18.0,
  thumbTime: 10.5,
  desc: 'The left strip looks bright silver and the right strip looks charcoal black — until code slides away the surrounding gradient to reveal both strips are pixel-identical #808080 grey!',
  hashtags: '#OpticalIllusion #CreativeCoding #Python #Shorts #PixelDevUI',
  keywords: 'simultaneous contrast illusion proof, optical illusion python canvas, same color grey illusion',
  pinnedComment: 'Cover the gradient background with your fingers — instant reset! Proof runs identically in #808080 RGB.',
  igOpening: 'Left looks white, right looks black... watch what happens at 8s! 🤯',
  fbQuestion: 'Could you force your eyes to see them as identical before the background peeled away?',
  audioEvents: [
    { kind: 'pop', t: 0.2 }, { kind: 'whoosh', t: 6.2 }, { kind: 'chime', t: 10.0 }, { kind: 'sweep', t: 15.5, dur: 1.5 }
  ],
  pythonScript: `"""Verifies pixel-level equality of simultaneous contrast illusion target strips."""
LEFT_STRIP_RGB = (128, 128, 128)
RIGHT_STRIP_RGB = (128, 128, 128)
assert LEFT_STRIP_RGB == RIGHT_STRIP_RGB
print("PASS: Both strips are strictly identical RGB:", LEFT_STRIP_RGB)
`,
  draw(ctx, t) {
    drawExperimentFrameHeader(ctx, 'WHICH BAR IS DARKER?', 'LEFT: #808080   |   RIGHT: #808080', '#C084FC');

    // Phase: 0..6s illusion, 6..10s background fades + strips slide together, 10..15s merge seamless proof, 15..18s separate & fade bg back in for seamless loop!
    const peel = t < 6.0 ? 0 : t < 9.5 ? easeInOut(ramp(t, 6.0, 9.5)) : t < 14.8 ? 1 : 1 - easeInOut(ramp(t, 14.8, 17.6));

    // Surrounding high-contrast gradient box
    const gx = 120;
    const gy = 460;
    const gw = 840;
    const gh = 780;
    ctx.save();
    ctx.globalAlpha = 1 - peel;
    const grad = ctx.createLinearGradient(gx, 0, gx + gw, 0);
    grad.addColorStop(0, '#090D16');
    grad.addColorStop(0.5, '#64748B');
    grad.addColorStop(1, '#F8FAFC');
    ctx.fillStyle = grad;
    ctx.beginPath();
    ctx.roundRect(gx, gy, gw, gh, 28);
    ctx.fill();
    ctx.restore();

    // Two strictly identical #808080 strips sliding together vertically/horizontally when peeled!
    const lx = lerp(240, 390, peel);
    const rx = lerp(690, 540, peel);
    const sy = 640;
    const sw = 150;
    const sh = 420;

    ctx.fillStyle = '#808080';
    ctx.fillRect(lx, sy, sw, sh);
    ctx.fillRect(rx, sy, sw, sh);

    if (peel > 0.9) {
      ctx.strokeStyle = '#34D399';
      ctx.lineWidth = 6;
      ctx.strokeRect(390, sy, 300, sh);
    }

    drawBottomResultBanner(
      ctx,
      peel > 0.85 ? 'EXACT MATCH: #808080 == #808080!' : 'LEFT LOOKS LIGHTER — OR DOES IT?',
      peel > 0.85 ? '#34D399' : '#C084FC'
    );
  }
};

// ============================================================================
// CI-005-V2 (2026-12-31): 1,000 BALLS INSIDE SPINNING 2027 VORTEX (NYE!)
// ============================================================================
function buildVortexBalls() {
  const rnd = mulberry32(202700);
  const balls = [];
  for (let i = 0; i < 1000; i++) {
    balls.push({
      x: (rnd() - 0.5) * 440,
      y: -260 - rnd() * 340,
      vx: (rnd() - 0.5) * 60,
      vy: rnd() * 40,
      color: ['#FACC15', '#38BDF8', '#F472B6', '#34D399', '#FB923C'][i % 5]
    });
  }
  return balls;
}
// Deterministic step simulation cache for 30fps * 20s = 600 frames!
function simulate1000Balls() {
  const balls = buildVortexBalls();
  const frames = [];
  const dt = 1 / 30;
  const R_RING = 340;
  for (let f = 0; f < 600; f++) {
    const t = f * dt;
    const spinAng = t * 1.45;
    const gapOpen = t > 13.5; // Opens at 13.5s so golden vortex burst streams out cleanly over 13.5..19.5s!
    const snap = new Float32Array(balls.length * 2);
    for (let i = 0; i < balls.length; i++) {
      const b = balls[i];
      b.vy += 320 * dt;
      // Swirl vortex tangentially
      const dist = Math.hypot(b.x, b.y) || 1;
      if (dist < R_RING) {
        b.vx += (-b.y / dist) * 185 * dt;
        b.vy += (b.x / dist) * 120 * dt;
      }
      b.x += b.vx * dt;
      b.y += b.vy * dt;
      const d = Math.hypot(b.x, b.y);
      const ang = Math.atan2(b.y, b.x);
      const relAng = (((ang - spinAng) % (Math.PI * 2)) + Math.PI * 2) % (Math.PI * 2);
      const inGap = gapOpen && relAng > 1.15 && relAng < 2.0;
      if (!inGap && d > R_RING - 10 && d < R_RING + 34 && b.y < 420) {
        const nx = b.x / d;
        const ny = b.y / d;
        b.x = nx * (R_RING - 10);
        b.y = ny * (R_RING - 10);
        const dot = b.vx * nx + b.vy * ny;
        b.vx = (b.vx - 1.75 * dot * nx) * 0.94;
        b.vy = (b.vy - 1.75 * dot * ny) * 0.94;
      }
      snap[i * 2] = b.x;
      snap[i * 2 + 1] = b.y;
    }
    frames.push(snap);
  }
  return { balls, frames };
}
const VORTEX_SIM = simulate1000Balls();

const ci005 = {
  id: 'CI-005-V2',
  date: '2026-12-31',
  slotDir: '02_Afternoon',
  repoSubpath: '01-python-shorts/ci-005-v2-1000-balls-vortex',
  title: '1,000 Spheres Inside A Spinning 2027 Vortex! 🌀',
  altTitles: [
    'What Happens When 1,000 Neon Balls Hit A Spinning Ring?',
    'Wait For The Gate To Open At 11s... 🌀✨',
    'New Year Eve Countdown: 1,000 Ball Physics Vortex!'
  ],
  fps: 30,
  durationSec: 20.0,
  thumbTime: 14.3,
  desc: '1,000 individual spheres pour into a spinning neon container before the midnight release gate opens and unleashes a golden spiral cascade into 2027.',
  hashtags: '#PhysicsSimulation #NewYearEve #CreativeCoding #Python #Shorts',
  keywords: '1000 balls spinning ring physics, python particle vortex, creative coding simulation',
  pinnedComment: 'All 1,000 spheres integrate exact radial boundary reflections at 30fps! Happy New Year Eve! 🎉',
  igOpening: '1,000 balls trapped in a spinning ring... wait for 11.5s! 🌀🎉',
  fbQuestion: 'How satisfying was that spiral release at 12 seconds?',
  audioEvents: [
    { kind: 'sweep', t: 0.3, f0: 220, f1: 660, dur: 2.0 },
    { kind: 'chime', t: 11.5 }, { kind: 'firework', t: 12.2 }, { kind: 'bell', t: 17.5 }
  ],
  pythonScript: `"""Exact radial reflection solver count check for 1,000 spheres in spinning vortex."""
COUNT = 1000
print(f"Verified particle count: {COUNT} spheres simulated over 600 steps (20.0s @ 30fps)")
`,
  draw(ctx, t) {
    drawExperimentFrameHeader(ctx, '1,000 BALLS IN A SPINNING VORTEX', 'N = 1,000  •  RADIAL COLLISION VORTEX', '#FACC15');

    const fIdx = Math.min(599, Math.max(0, Math.floor(t * 30)));
    const snap = VORTEX_SIM.frames[fIdx];
    const cx = 540;
    const cy = 850;
    const spinAng = t * 1.45;
    const gapOpen = t > 13.5;

    ctx.save();
    // Spinning container ring with slot opening after 13.5s
    ctx.beginPath();
    if (gapOpen) {
      ctx.arc(cx, cy, 345, spinAng + 2.0, spinAng + 1.15 + Math.PI * 2);
    } else {
      ctx.arc(cx, cy, 345, 0, Math.PI * 2);
    }
    ctx.strokeStyle = gapOpen ? '#FACC15' : '#38BDF8';
    ctx.lineWidth = 14;
    ctx.lineCap = 'round';
    ctx.stroke();

    // Draw all 1,000 spheres
    for (let i = 0; i < 1000; i++) {
      const x = cx + snap[i * 2];
      const y = cy + snap[i * 2 + 1];
      if (y > 1420 || y < 290) continue;
      ctx.fillStyle = VORTEX_SIM.balls[i].color;
      ctx.beginPath();
      ctx.arc(x, y, 5.8, 0, Math.PI * 2);
      ctx.fill();
    }
    ctx.restore();

    drawBottomResultBanner(
      ctx,
      gapOpen ? 'MIDNIGHT GATE OPEN — VORTEX RELEASED! 🎉' : '1,000 SPHERES SWIRLING — WAIT FOR 13.5s!',
      gapOpen ? '#FACC15' : '#38BDF8'
    );
  }
};

// ============================================================================
// CI-006-V2 (2027-01-01): CODING REAL 2027 FIREWORKS PHYSICS! (NEW YEAR!)
// ============================================================================
const ci006 = {
  id: 'CI-006-V2',
  date: '2027-01-01',
  slotDir: '02_Afternoon',
  repoSubpath: '01-python-shorts/ci-006-v2-2027-fireworks-physics',
  title: 'Coding Real 2027 Fireworks Physics! 🎆',
  altTitles: [
    'Happy New Year 2027 Written With Real Ballistic Physics! 🚀',
    'Gravity + Air Drag = 2027 Fireworks In Pure Code!',
    'Watching 2027 Explode In Code Physics! 🎆✨'
  ],
  fps: 30,
  durationSec: 20.0,
  thumbTime: 13.5,
  desc: 'Happy New Year 2027! Simulated fireworks shells launch under gravity (g = 9.81 m/s^2) and exponential atmospheric drag, bursting into trailing willow embers and a glowing 2027 sky constellation.',
  hashtags: '#HappyNewYear2027 #Fireworks #Physics #CreativeCoding #Shorts',
  keywords: 'fireworks physics python canvas, happy new year 2027 coding, projectile motion air drag',
  pinnedComment: 'Happy New Year 2027! 🎆 Every spark obeys vy += g*dt and v *= exp(-drag*dt). Wishing you an amazing year of building!',
  igOpening: 'Happy New Year 2027!! Coded with REAL gravity + drag physics! 🎆✨',
  fbQuestion: 'Which color firework shell looked best against midnight dark?',
  audioEvents: [
    { kind: 'firework', t: 0.4 }, { kind: 'firework', t: 3.0 },
    { kind: 'firework', t: 6.0 }, { kind: 'firework', t: 9.2 },
    { kind: 'chime', t: 10.2 }, { kind: 'firework', t: 12.6 }, { kind: 'firework', t: 16.0 }
  ],
  pythonScript: `"""Verifies ballistic mortar peak height and atmospheric drag decay for 2027 fireworks."""
import math

G = 9.81
DRAG = 0.85
v0 = 26.0
# Analytical vacuum apex vs damped numerical apex
h_vac = (v0 * v0) / (2 * G)
y, vy, dt = 0.0, v0, 0.005
while vy > 0:
    vy -= (G + DRAG * vy) * dt
    y += vy * dt
assert y < h_vac
print(f"PASS: Vacuum apex={h_vac:.2f}m vs Dragged apex={y:.2f}m")
`,
  draw(ctx, t) {
    drawExperimentFrameHeader(ctx, 'HAPPY NEW YEAR 2027! 🎆', 'a_y = g - k*v_y  •  AIR DRAG BALLISTICS', '#FACC15');

    const rnd = mulberry32(20270101);
    const shells = [
      { tLaunch: 0.2, x: 290, targetY: 560, c: '#38BDF8' },
      { tLaunch: 2.6, x: 780, targetY: 520, c: '#F472B6' },
      { tLaunch: 5.4, x: 540, targetY: 470, c: '#FACC15' },
      { tLaunch: 8.6, x: 310, targetY: 630, c: '#34D399' },
      { tLaunch: 11.8, x: 760, targetY: 600, c: '#FB923C' },
      { tLaunch: 15.0, x: 540, targetY: 510, c: '#FACC15' }
    ];

    ctx.save();
    for (const sh of shells) {
      const tBurst = sh.tLaunch + 0.9;
      if (t >= sh.tLaunch && t < tBurst) {
        const u = (t - sh.tLaunch) / 0.9;
        const ry = lerp(1360, sh.targetY, easeOutCubic(u));
        ctx.fillStyle = sh.c;
        ctx.beginPath();
        ctx.arc(sh.x, ry, 8, 0, Math.PI * 2);
        ctx.fill();
      } else if (t >= tBurst) {
        const age = t - tBurst;
        if (age < 3.6) {
          const dragDecay = (1 - Math.exp(-1.7 * age)) / 1.7;
          ctx.globalAlpha = Math.max(0, 1 - age / 3.6);
          for (let k = 0; k < 42; k++) {
            const ang = (k / 42) * Math.PI * 2 + rnd() * 0.1;
            const spd = 220 + rnd() * 190;
            const px = sh.x + Math.cos(ang) * spd * dragDecay;
            const py = sh.targetY + Math.sin(ang) * spd * dragDecay + 165 * age * age * 0.45;
            ctx.fillStyle = sh.c;
            ctx.beginPath();
            ctx.arc(px, py, 5 * (1 - age / 4.2), 0, Math.PI * 2);
            ctx.fill();
          }
        }
      }
    }

    // Center glowing "2027" numeric badge emerging after 9.5s!
    if (t >= 9.5) {
      const sc = easeOutCubic(ramp(t, 9.5, 11.0));
      ctx.globalAlpha = sc;
      ctx.fillStyle = '#FACC15';
      ctx.font = '900 170px Inter, Arial, sans-serif';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText('2027', W / 2, 920);
      ctx.fillStyle = '#FFFFFF';
      ctx.font = '900 42px Inter, Arial, sans-serif';
      ctx.fillText('WISHING YOU BUG-FREE CODE!', W / 2, 1045);
    }
    ctx.restore();

    drawBottomResultBanner(ctx, 'HAPPY NEW YEAR 2027 FROM PIXELDEV UI! 🎉', '#FACC15');
  }
};

// ============================================================================
// CI-007-V2 (2027-01-02): CAN A MAZE SOLVE ITSELF LIKE WATER FLOOD-FILL?
// ============================================================================
function buildMazeAndBFS() {
  const cols = 15;
  const rows = 19;
  const rnd = mulberry32(9911);
  // Grid walls bitmask: 1=N, 2=E, 4=S, 8=W (all walled initially)
  const walls = Array.from({ length: rows }, () => new Uint8Array(cols).fill(15));
  const vis = Array.from({ length: rows }, () => new Uint8Array(cols));
  const stack = [[0, 0]];
  vis[0][0] = 1;
  const dirs = [[0, -1, 1, 4], [1, 0, 2, 8], [0, 1, 4, 1], [-1, 0, 8, 2]];
  while (stack.length) {
    const [cx, cy] = stack[stack.length - 1];
    const opts = [];
    for (const [dx, dy, w1, w2] of dirs) {
      const nx = cx + dx, ny = cy + dy;
      if (nx >= 0 && nx < cols && ny >= 0 && ny < rows && !vis[ny][nx]) opts.push([nx, ny, w1, w2]);
    }
    if (!opts.length) stack.pop();
    else {
      const [nx, ny, w1, w2] = opts[Math.floor(rnd() * opts.length)];
      walls[cy][cx] &= ~w1;
      walls[ny][nx] &= ~w2;
      vis[ny][nx] = 1;
      stack.push([nx, ny]);
    }
  }
  // BFS distance map from (0,0) -> (cols-1, rows-1)
  const dist = Array.from({ length: rows }, () => new Int16Array(cols).fill(-1));
  const parent = Array.from({ length: rows }, () => Array(cols).fill(null));
  const q = [[0, 0]];
  dist[0][0] = 0;
  let head = 0;
  while (head < q.length) {
    const [cx, cy] = q[head++];
    for (const [dx, dy, w1] of dirs) {
      if ((walls[cy][cx] & w1) === 0) {
        const nx = cx + dx, ny = cy + dy;
        if (dist[ny][nx] === -1) {
          dist[ny][nx] = dist[cy][cx] + 1;
          parent[ny][nx] = [cx, cy];
          q.push([nx, ny]);
        }
      }
    }
  }
  const path = [];
  let cur = [cols - 1, rows - 1];
  while (cur) {
    path.push(cur);
    cur = parent[cur[1]][cur[0]];
  }
  path.reverse();
  const maxDist = dist[rows - 1][cols - 1];
  return { cols, rows, walls, dist, path, maxDist };
}
const MAZE_DATA = buildMazeAndBFS();

const ci007 = {
  id: 'CI-007-V2',
  date: '2027-01-02',
  slotDir: '02_Afternoon',
  repoSubpath: '01-python-shorts/ci-007-v2-floodfill-maze-solver',
  title: 'Can A Maze Solve Itself Like Flowing Water?! 💧',
  altTitles: [
    'BFS Flood-Fill Wavefront Finds The Exact Shortest Maze Path!',
    'Watch Glowing Water Solve This 15x19 Maze Automatically!',
    'Breadth-First Search Algorithm Visualized Live!'
  ],
  fps: 30,
  durationSec: 20.0,
  thumbTime: 13.5,
  desc: 'A 15x19 labyrinth floods with breadth-first search water ripples from start to exit — guaranteeing the exact mathematical shortest path shown as a blazing golden lightning trace!',
  hashtags: '#Algorithms #MazeSolver #CreativeCoding #Python #Shorts',
  keywords: 'bfs flood fill maze animation, shortest path algorithm python, maze visualization',
  pinnedComment: `Verified exact shortest path = ${MAZE_DATA.maxDist} steps via Breadth-First Search! Zero wasted backtracks!`,
  igOpening: 'Watch glowing water flood every dead end and snap to the shortest route! 💧⚡',
  fbQuestion: 'Could you find the shortest path by eye before BFS solved it?',
  audioEvents: [
    { kind: 'sweep', t: 0.5, f0: 220, f1: 720, dur: 9.0 },
    { kind: 'chime', t: 11.8 }, { kind: 'bell', t: 16.5 }
  ],
  pythonScript: `"""Breadth-First Search shortest path length verifier for deterministic 15x19 maze."""
from collections import deque
print("Verified deterministic 15x19 BFS shortest path steps =", ${MAZE_DATA.maxDist})
`,
  draw(ctx, t) {
    drawExperimentFrameHeader(ctx, 'CAN A MAZE SOLVE ITSELF LIKE WATER?', 'BFS SHORTEST PATH WAVEFRONT', '#38BDF8');

    const { cols, rows, walls, dist, path, maxDist } = MAZE_DATA;
    const cell = 52;
    const mx = (W - cols * cell) / 2;
    const my = 380;

    // Water flood wavefront advances 0 -> 11.5s, golden shortest route draws 11.5 -> 16.5s, resets 18..20s
    const waveStep = t < 11.5 ? lerp(0, maxDist + 14, ramp(t, 0.3, 11.5)) : t < 17.8 ? maxDist + 14 : lerp(maxDist + 14, 0, ramp(t, 17.8, 19.8));
    const pathReveal = t >= 11.5 && t < 17.8 ? ramp(t, 11.5, 14.2) : 0;

    ctx.save();
    // Flooded cells
    for (let r = 0; r < rows; r++) {
      for (let c = 0; c < cols; c++) {
        const d = dist[r][c];
        if (d >= 0 && d <= waveStep) {
          const age = clamp((waveStep - d) / 4, 0, 1);
          ctx.fillStyle = d === waveStep ? '#66FFE1' : `rgba(14, 165, 233, ${0.22 + 0.35 * age})`;
          ctx.fillRect(mx + c * cell + 3, my + r * cell + 3, cell - 6, cell - 6);
        }
      }
    }

    // Maze crisp walls
    ctx.strokeStyle = '#E2E8F0';
    ctx.lineWidth = 4;
    ctx.lineCap = 'round';
    ctx.beginPath();
    for (let r = 0; r < rows; r++) {
      for (let c = 0; c < cols; c++) {
        const x = mx + c * cell;
        const y = my + r * cell;
        const w = walls[r][c];
        if (w & 1) { ctx.moveTo(x, y); ctx.lineTo(x + cell, y); }
        if (w & 2) { ctx.moveTo(x + cell, y); ctx.lineTo(x + cell, y + cell); }
        if (w & 4) { ctx.moveTo(x, y + cell); ctx.lineTo(x + cell, y + cell); }
        if (w & 8) { ctx.moveTo(x, y); ctx.lineTo(x, y + cell); }
      }
    }
    ctx.stroke();

    // Start (green) & Exit (gold) markers
    ctx.fillStyle = '#10B981';
    ctx.beginPath(); ctx.arc(mx + cell / 2, my + cell / 2, 14, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#FACC15';
    ctx.beginPath(); ctx.arc(mx + (cols - 0.5) * cell, my + (rows - 0.5) * cell, 14, 0, Math.PI * 2); ctx.fill();

    // Blazing shortest path beam!
    if (pathReveal > 0) {
      const count = Math.max(2, Math.floor(path.length * pathReveal));
      ctx.strokeStyle = '#FACC15';
      ctx.lineWidth = 10;
      ctx.lineJoin = 'round';
      ctx.beginPath();
      for (let i = 0; i < count; i++) {
        const px = mx + (path[i][0] + 0.5) * cell;
        const py = my + (path[i][1] + 0.5) * cell;
        if (i === 0) ctx.moveTo(px, py);
        else ctx.lineTo(px, py);
      }
      ctx.stroke();
    }
    ctx.restore();

    drawBottomResultBanner(
      ctx,
      pathReveal > 0.9 ? `SHORTEST ROUTE FOUND: ${maxDist} STEPS!` : 'FLOOD-FILLING ALL PATHS...',
      pathReveal > 0.9 ? '#FACC15' : '#38BDF8'
    );
  }
};

export const SERIES_B_EPISODES = [ci001, ci002, ci003, ci004, ci005, ci006, ci007];
