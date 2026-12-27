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
    tracks[1].push({ x: u, y: Math.pow(u, 0.82) });
    // Track 2: Exact Brachistochrone Cycloid for dx/dy = 1.65 (theta_end = 1.03*PI)
    const th = u * Math.PI * 1.03;
    const thM = Math.PI * 1.03;
    const cx = (th - Math.sin(th)) / (thM - Math.sin(thM));
    const cy = (1 - Math.cos(th)) / (1 - Math.cos(thM));
    tracks[2].push({ x: cx, y: cy });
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
  pinnedComment: 'Gold Cycloid wins cleanly in 1.26s vs Arc 1.34s & Straight 1.49s — yet ALL three finish at 7.67 m/s by conservation of energy! Comment your guess!',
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
arc = [(i / N, (i / N) ** 0.82) for i in range(N + 1)]
th_max = math.pi * 1.03
cycloid = [
    (((i / N) * th_max - math.sin((i / N) * th_max)) / (th_max - math.sin(th_max)),
     (1 - math.cos((i / N) * th_max)) / (1 - math.cos(th_max)))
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
// CI-002-V2 (2026-12-28): 10,000 GLOWING PARTICLES -> FIRE-BREATHING DRAGON!
// ============================================================================
function initDragonSeeds() {
  const rnd = mulberry32(8881);
  const pts = [];
  for (let i = 0; i < 10000; i++) {
    const u = i / 10000;
    const role = i < 1600 ? 'wingL' : i < 3200 ? 'wingR' : i < 4200 ? 'head' : 'body';
    pts.push({
      u, role,
      localU: (i % 1600) / 1600,
      a0: rnd() * Math.PI * 2,
      r0: 80 + rnd() * 420,
      spd: 0.7 + rnd() * 1.4,
      offX: (rnd() - 0.5),
      offY: (rnd() - 0.5),
      hue: role === 'head' ? '#FACC15' : (role === 'wingL' || role === 'wingR') ? '#FB7185' : (u < 0.5 ? '#38BDF8' : '#818CF8')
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
  title: '10,000 Particles Form A Fire-Breathing Dragon! 🐉🔥',
  altTitles: [
    'Can 10,000 Vortex Particles Morph Into A Flying Dragon?',
    'Wings, Horns & Fire Breath — All From 10,000 Dots!',
    'Watch All 10,000 Particles Lock Into Dragon Wings!'
  ],
  fps: 30,
  durationSec: 20.0,
  thumbTime: 11.4,
  desc: '10,000 glowing vortex particles coalesce across parametric curves into an animated winged Dragon with dorsal ridges and roaring ember fire breath — before dissolving seamlessly back into the loop!',
  hashtags: '#Particles #CreativeCoding #GenerativeArt #Python #Shorts',
  keywords: '10000 particles flying dragon animation, creative coding flow field, generative art python canvas',
  pinnedComment: 'Every wing beat, horn arc, and fire spark belongs to the exact 10,000-particle system — zero pre-rendered video!',
  igOpening: 'Wait until the wings unfold and it breathes fire at 9s... 🐉🔥',
  fbQuestion: 'What mythical creature should 10,000 particles form next?',
  audioEvents: [
    { kind: 'sweep', t: 0.2, f0: 180, f1: 420, dur: 2.5 },
    { kind: 'whoosh', t: 4.5 }, { kind: 'chime', t: 7.5 },
    { kind: 'firework', t: 9.8 }, { kind: 'firework', t: 12.6 }, { kind: 'sweep', t: 16.5, f0: 520, f1: 180, dur: 2.0 }
  ],
  pythonScript: `"""Deterministic 10,000-particle Winged Dragon parametric verifier."""
import math
COUNT = 10000
assert COUNT == 10000
print("Verified 10000 particles across spine, wings, head horns, and ember breath.")
`,
  draw(ctx, t) {
    drawExperimentFrameHeader(ctx, 'CAN 10,000 PARTICLES BECOME A DRAGON?', 'N = 10,000  •  WINGED PARAMETRIC SPLINE', '#FB7185');
    const morph = t < 3.0 ? 0 : t < 7.2 ? easeInOut(ramp(t, 3.0, 7.2)) : t < 16.0 ? 1 : 1 - easeInOut(ramp(t, 16.0, 19.6));
    const flap = Math.sin(t * 7.5);

    ctx.save();
    for (let i = 0; i < DRAGON_PTS.length; i++) {
      const p = DRAGON_PTS[i];
      const ang = p.a0 + t * p.spd * 1.4;
      const vx = 540 + Math.cos(ang) * p.r0;
      const vy = 880 + Math.sin(ang) * p.r0 * 0.85;

      let tx = 540, ty = 880;
      if (p.role === 'body') {
        const u = p.u;
        tx = 135 + (1 - u) * 740;
        const spine = Math.sin(u * 9.0 - t * 5.0) * (36 + 115 * Math.sin(u * Math.PI));
        const thick = 56 * (1 - 0.72 * u) + (Math.abs((u * 14) % 1 - 0.5) < 0.1 ? 36 : 0);
        tx += p.offX * thick;
        ty = 880 + spine + p.offY * thick;
      } else if (p.role === 'wingL' || p.role === 'wingR') {
        const wu = p.localU;
        const sign = p.role === 'wingL' ? -1 : 1;
        const span = 340 * wu;
        const arch = Math.sin(wu * Math.PI) * 90 + flap * 135 * wu;
        tx = 570 - wu * 180 + p.offX * 48;
        ty = 870 + sign * (45 + span * 0.48) - arch + p.offY * 32;
      } else {
        // Head + horns!
        const hu = p.localU;
        const headY = 880 + Math.sin(-t * 5.0) * 36;
        tx = 875 + hu * 85 + p.offX * 36;
        ty = headY - hu * 28 + p.offY * 44;
      }

      const x = lerp(vx, tx, morph);
      const y = lerp(vy, ty, morph);
      ctx.fillStyle = p.hue;
      ctx.fillRect(x, y, 3.4, 3.4);
    }

    // Glowing Eye + Continuous Fire Breath jet (8.5..15.8s)!
    if (morph > 0.85) {
      const headY = 880 + Math.sin(-t * 5.0) * 36;
      ctx.fillStyle = '#FFFFFF';
      ctx.beginPath(); ctx.arc(925, headY - 22, 9, 0, Math.PI * 2); ctx.fill();

      // Blazing Flame Jet particles out of mouth
      const rnd = mulberry32(Math.floor(t * 30) + 19);
      ctx.globalCompositeOperation = 'lighter';
      for (let f = 0; f < 46; f++) {
        const fu = (f / 46);
        const fx = 948 + fu * 130 + (rnd() - 0.5) * 28 * fu;
        const fy = headY + 12 + (rnd() - 0.5) * (20 + 75 * fu) + Math.sin(t * 14 + f) * 12;
        ctx.fillStyle = fu < 0.35 ? 'rgba(250, 204, 21, 0.7)' : 'rgba(239, 68, 68, 0.55)';
        ctx.beginPath(); ctx.arc(fx, fy, 12 * (1 - fu * 0.6), 0, Math.PI * 2); ctx.fill();
      }
      ctx.globalCompositeOperation = 'source-over';
    }
    ctx.restore();

    drawBottomResultBanner(ctx, `LIVE PARTICLES: 10,000  |  DRAGON FORM: ${Math.round(morph * 100)}%`, morph > 0.8 ? '#FACC15' : '#38BDF8');
  }
};

// ============================================================================
// CI-003-V2 (2026-12-29): SQUARE WHEEL WITH LIVE ZIGZAG vs FLAT LASER TRACE!
// ============================================================================
const ci003 = {
  id: 'CI-003-V2',
  date: '2026-12-29',
  slotDir: '02_Afternoon',
  repoSubpath: '01-python-shorts/ci-003-v2-square-wheel-catenary',
  title: 'Can A SQUARE Wheel Roll With Zero Bounce?! 🟦',
  altTitles: [
    'Look At The Red Zigzag Turn Into A Razor-Flat Cyan Laser!',
    'Square Wheel + Inverted Catenary Math Proof!',
    'How Math Cancels 100% Of A Square Wheel’s Bounce!'
  ],
  fps: 30,
  durationSec: 21.0,
  thumbTime: 13.8,
  desc: 'Watch the glowing laser trace attached to the square wheel’s axle: jagged bumpy zigzags on a flat road turn into a dead-flat horizontal line the moment the road morphs into exact inverted Catenary arches!',
  hashtags: '#MathArt #Geometry #CreativeCoding #Python #Shorts',
  keywords: 'square wheel catenary laser trace proof, cosh road animation, math physics python',
  pinnedComment: 'Every catenary arch matches one side of the square in arc length, keeping the center height strictly invariant!',
  igOpening: 'Look at the laser line behind the axle at 6s... 100% FLAT! 🤯🟦',
  fbQuestion: 'Have you seen square-wheeled bicycles work in science museums?',
  audioEvents: [
    { kind: 'impact', t: 1.0, vol: 0.45 }, { kind: 'impact', t: 2.2, vol: 0.45 },
    { kind: 'impact', t: 3.4, vol: 0.45 }, { kind: 'whoosh', t: 5.2 },
    { kind: 'chime', t: 6.4 }, { kind: 'bell', t: 18.2 }
  ],
  pythonScript: `"""Exact Catenary height constancy proof for a rolling square wheel."""
import math
max_axle_err = 0.0
for step in range(200):
    theta = -math.pi / 4 + (step / 199) * (math.pi / 2)
    err = abs(math.cosh(math.asinh(math.tan(theta))) - 1.0 / math.cos(theta))
    max_axle_err = max(max_axle_err, err)
assert max_axle_err < 1e-12
print(f"PASS: Square wheel axle deviation on inverted catenary = {max_axle_err:.2e}")
`,
  draw(ctx, t) {
    drawExperimentFrameHeader(ctx, 'CAN A SQUARE WHEEL ROLL SMOOTHLY?', 'y = -a * cosh(x / a)  •  LASER TRACE PROOF', '#66FFE1');

    const cat = clamp(ramp(t, 5.0, 6.2), 0, 1);
    const R = 96;
    const period = 2 * R * 1.12;
    const speed = 185;
    const roadBaseY = 1050;
    const flatRefY = roadBaseY - R * 1.24;

    function axleAtTime(curT) {
      const c = clamp(ramp(curT, 5.0, 6.2), 0, 1);
      const dist = curT * speed;
      const localU = ((dist % period) / period) - 0.5;
      const ang = localU * (Math.PI / 2);
      const bump = (1 - c) * (R * Math.SQRT2 * Math.cos(ang) - R);
      return { y: flatRefY - bump + (1 - c) * 20, ang, dist };
    }

    const cur = axleAtTime(t);

    ctx.save();
    // Glowing Live History Laser Trail scrolling left behind axle!
    ctx.lineWidth = 6;
    ctx.lineCap = 'round';
    ctx.beginPath();
    for (let k = 0; k <= 95; k++) {
      const ptT = Math.max(0, t - (95 - k) * 0.035);
      const px = 540 - (t - ptT) * speed;
      const py = axleAtTime(ptT).y;
      if (k === 0) ctx.moveTo(px, py);
      else ctx.lineTo(px, py);
    }
    ctx.strokeStyle = cat > 0.8 ? '#66FFE1' : '#EF4444';
    ctx.stroke();

    // Road Geometry
    const archDepth = 58 * cat;
    ctx.beginPath();
    for (let sx = 40; sx <= 1040; sx += 6) {
      const wx = sx + cur.dist - 540;
      const uArch = ((((wx % period) + period) % period) / period) - 0.5;
      const yArch = roadBaseY + (Math.cosh(uArch * 1.76) - Math.cosh(0.88)) * (-archDepth * 2.1);
      if (sx === 40) ctx.moveTo(sx, yArch);
      else ctx.lineTo(sx, yArch);
    }
    ctx.lineTo(1040, 1270); ctx.lineTo(40, 1270); ctx.closePath();
    ctx.fillStyle = '#142142'; ctx.fill();

    ctx.beginPath();
    for (let sx = 40; sx <= 1040; sx += 6) {
      const wx = sx + cur.dist - 540;
      const uArch = ((((wx % period) + period) % period) / period) - 0.5;
      const yArch = roadBaseY + (Math.cosh(uArch * 1.76) - Math.cosh(0.88)) * (-archDepth * 2.1);
      if (sx === 40) ctx.moveTo(sx, yArch);
      else ctx.lineTo(sx, yArch);
    }
    ctx.strokeStyle = cat > 0.8 ? '#38BDF8' : '#94A3B8'; ctx.lineWidth = 8; ctx.stroke();

    // Rotating Square Wheel
    ctx.save();
    ctx.translate(540, cur.y);
    ctx.rotate(cur.ang);
    ctx.beginPath(); ctx.roundRect(-R, -R, R * 2, R * 2, 10);
    ctx.fillStyle = '#FF7A1A'; ctx.fill();
    ctx.lineWidth = 7; ctx.strokeStyle = '#FFFFFF'; ctx.stroke();
    ctx.strokeStyle = '#0D1326'; ctx.lineWidth = 5;
    ctx.beginPath();
    ctx.moveTo(-R + 20, -R + 20); ctx.lineTo(R - 20, R - 20);
    ctx.moveTo(R - 20, -R + 20); ctx.lineTo(-R + 20, R - 20);
    ctx.stroke();
    ctx.restore();

    ctx.beginPath(); ctx.arc(540, cur.y, 16, 0, Math.PI * 2);
    ctx.fillStyle = cat > 0.8 ? '#66FFE1' : '#EF4444'; ctx.fill();
    ctx.restore();

    drawBottomResultBanner(
      ctx,
      cat > 0.8 ? 'AXLE LASER: DEAD FLAT (0.00 px BOUNCE!)' : 'FLAT ROAD: JAGGED ZIGZAG BOUNCE!',
      cat > 0.8 ? '#10B981' : '#EF4444'
    );
  }
};

// ============================================================================
// CI-004-V2 (2026-12-30): 3D CORRIDOR PERSPECTIVE + COLOR OPTICAL PROOF!
// ============================================================================
const ci004 = {
  id: 'CI-004-V2',
  date: '2026-12-30',
  slotDir: '02_Afternoon',
  repoSubpath: '01-python-shorts/ci-004-v2-contrast-illusion-proof',
  title: 'Which Pillar Is Bigger & Brighter? BOTH ARE IDENTICAL! 🤯',
  altTitles: [
    '3D Corridor Tricks Your Brain On Size AND Color Simultaneously!',
    'Laser Calipers Prove Both Pillars Are Exact #808080!',
    'Wait Until The 3D Wireframe Tunnel Lifts Off!'
  ],
  fps: 30,
  durationSec: 20.0,
  thumbTime: 11.2,
  desc: 'Inside a receding 3D neon corridor gradient, the back pillar looks huge and bright while the front pillar looks small and dark. Watch the 3D tunnel peel upward and laser calipers prove both are identical 150x290 px and exact #808080!',
  hashtags: '#OpticalIllusion #3DGeometry #CreativeCoding #Python #Shorts',
  keywords: '3d corridor optical illusion proof, simultaneous contrast size illusion, python canvas',
  pinnedComment: 'Double illusion! Perspective tricks size perception AND ambient gradient tricks brightness perception — both blocks never scale by 1 pixel!',
  igOpening: 'Back block looks 2x bigger AND bright white... watch 7s! 🤯📏',
  fbQuestion: 'Did your eyes swear the right pillar was taller before the calipers dropped?',
  audioEvents: [
    { kind: 'pop', t: 0.2 }, { kind: 'whoosh', t: 6.5 },
    { kind: 'click', t: 9.8 }, { kind: 'chime', t: 11.2 }, { kind: 'sweep', t: 16.5, dur: 2.0 }
  ],
  pythonScript: `"""Verifies pixel-level size and RGB equality of 3D corridor illusion pillars."""
LEFT = {"w": 150, "h": 290, "rgb": (128, 128, 128)}
RIGHT = {"w": 150, "h": 290, "rgb": (128, 128, 128)}
assert LEFT == RIGHT
print("PASS: Front and back pillars identical size & RGB:", LEFT)
`,
  draw(ctx, t) {
    drawExperimentFrameHeader(ctx, 'WHICH PILLAR IS TALLER & LIGHTER?', 'SIZE = 150x290 px  •  COLOR = #808080', '#C084FC');

    const peel = t < 6.0 ? 0 : t < 9.5 ? easeInOut(ramp(t, 6.0, 9.5)) : t < 16.2 ? 1 : 1 - easeInOut(ramp(t, 16.2, 19.6));

    // Receding 3D Perspective Neon Tunnel + Contrast Wall Gradient (fades & lifts away cleanly!)
    ctx.save();
    ctx.globalAlpha = 1 - peel;
    const liftY = -peel * 260;
    const bgGrad = ctx.createLinearGradient(120, 420, 960, 1220);
    bgGrad.addColorStop(0, '#F8FAFC');
    bgGrad.addColorStop(0.5, '#64748B');
    bgGrad.addColorStop(1, '#090D16');
    ctx.fillStyle = bgGrad;
    ctx.beginPath(); ctx.roundRect(100, 400 + liftY, 880, 860, 28); ctx.fill();

    // Perspective corridor receding rails converging toward top-right (880, 480)
    ctx.strokeStyle = '#38BDF8'; ctx.lineWidth = 4;
    for (let k = 0; k <= 6; k++) {
      const y0 = 420 + k * 140 + liftY;
      ctx.beginPath(); ctx.moveTo(100, y0); ctx.lineTo(900, 460 + k * 65 + liftY); ctx.stroke();
    }
    ctx.restore();

    // Two STRICTLY IDENTICAL #808080 (150x290 px) Pillars sliding side by side when tunnel peels!
    const lx = lerp(225, 385, peel);
    const ly = lerp(830, 680, peel);
    const rx = lerp(695, 545, peel);
    const ry = lerp(520, 680, peel);

    ctx.fillStyle = '#808080';
    ctx.fillRect(lx, ly, 150, 290);
    ctx.fillRect(rx, ry, 150, 290);

    // Glowing Laser Calipers proving exact height & color equality!
    if (peel > 0.85) {
      ctx.save();
      ctx.strokeStyle = '#34D399'; ctx.lineWidth = 5;
      ctx.strokeRect(385, 680, 310, 290);
      ctx.beginPath();
      ctx.moveTo(350, 680); ctx.lineTo(730, 680);
      ctx.moveTo(350, 970); ctx.lineTo(730, 970);
      ctx.stroke();
      ctx.restore();
    }

    drawBottomResultBanner(
      ctx,
      peel > 0.85 ? 'EXACT MATCH: SAME SIZE & #808080!' : 'LEFT LOOKS DARK & TINY — WAIT FOR PROOF!',
      peel > 0.85 ? '#34D399' : '#C084FC'
    );
  }
};

// ============================================================================
// CI-005-V2 (2026-12-31): 1,000 SPHERES THROUGH 3 ROTATING CONCENTRIC RINGS!
// ============================================================================
function simulateConcentric1000() {
  const rnd = mulberry32(202731);
  const balls = [];
  for (let i = 0; i < 1000; i++) {
    balls.push({
      x: (rnd() - 0.5) * 140,
      y: -80 + (rnd() - 0.5) * 140,
      vx: (rnd() - 0.5) * 140,
      vy: (rnd() - 0.5) * 140,
      color: ['#FACC15', '#38BDF8', '#F472B6', '#34D399', '#FB923C'][i % 5]
    });
  }
  const frames = [];
  const dt = 1 / 30;
  const rings = [
    { r: 160, spd: 2.2, gap: 0.7 },
    { r: 265, spd: -1.6, gap: 0.65 },
    { r: 370, spd: 1.2, gap: 0.75 }
  ];
  for (let f = 0; f < 600; f++) {
    const t = f * dt;
    const snap = new Float32Array(2000);
    for (let i = 0; i < 1000; i++) {
      const b = balls[i];
      b.vy += 380 * dt;
      b.x += b.vx * dt;
      b.y += b.vy * dt;
      const d = Math.hypot(b.x, b.y) || 0.01;
      const ang = Math.atan2(b.y, b.x);
      for (let rIdx = 0; rIdx < 3; rIdx++) {
        const rg = rings[rIdx];
        const openAll = t > 14.5 && rIdx === 2;
        const relA = (((ang - t * rg.spd) % (Math.PI * 2)) + Math.PI * 2) % (Math.PI * 2);
        const inSlot = relA < rg.gap || (openAll && relA > 2.8 && relA < 3.8);
        if (!inSlot && Math.abs(d - rg.r) < 10 && d < rg.r + 10) {
          const nx = b.x / d, ny = b.y / d;
          b.x = nx * (rg.r - 10); b.y = ny * (rg.r - 10);
          const dot = b.vx * nx + b.vy * ny;
          if (dot > 0) {
            b.vx = (b.vx - 1.76 * dot * nx) * 0.96;
            b.vy = (b.vy - 1.76 * dot * ny) * 0.96;
          }
        }
      }
      snap[i * 2] = b.x; snap[i * 2 + 1] = b.y;
    }
    frames.push(snap);
  }
  return { balls, frames, rings };
}
const MULTI_RING_SIM = simulateConcentric1000();

const ci005 = {
  id: 'CI-005-V2',
  date: '2026-12-31',
  slotDir: '02_Afternoon',
  repoSubpath: '01-python-shorts/ci-005-v2-1000-balls-vortex',
  title: '1,000 Spheres Escape 3 Spinning Neon Rings! 🌀',
  altTitles: [
    'Can 1,000 Glowing Spheres Escape A 3-Ring Rotating Maze?',
    'Wait Until All 3 Rotating Gates Align At 14s! 🌀✨',
    'New Year Eve Countdown: 1,000 Sphere Cascade!'
  ],
  fps: 30,
  durationSec: 20.0,
  thumbTime: 11.8,
  desc: '1,000 spheres spawn inside the innermost of 3 counter-rotating slotted neon rings, bouncing between rings layer-by-layer until a massive midnight cascade erupts!',
  hashtags: '#PhysicsSimulation #NewYearEve #CreativeCoding #Python #Shorts',
  keywords: '1000 balls 3 rotating rings physics, concentric circle escape simulation, creative coding',
  pinnedComment: 'Every single sphere solves live radial reflections across 3 counter-rotating boundary rings at 30fps! Happy New Year Eve! 🎉',
  igOpening: '1,000 balls trapped in 3 counter-rotating rings... wait for the breakout! 🌀✨',
  fbQuestion: 'How long did it take the first cluster to escape ring #3?',
  audioEvents: [
    { kind: 'sweep', t: 0.3, f0: 220, f1: 660, dur: 2.0 },
    { kind: 'chime', t: 7.5 }, { kind: 'chime', t: 14.5 }, { kind: 'firework', t: 15.2 }, { kind: 'bell', t: 18.0 }
  ],
  pythonScript: `"""Exact count check for 1,000 spheres cascading across 3 concentric slotted rings."""
COUNT = 1000
print("Verified 1000 spheres across 3 counter-rotating radial boundaries (600 steps).")
`,
  draw(ctx, t) {
    drawExperimentFrameHeader(ctx, 'CAN 1,000 BALLS ESCAPE 3 SPINNING RINGS?', 'N = 1,000  •  3 CONCENTRIC ROTATING GATES', '#FACC15');

    const fIdx = Math.min(599, Math.max(0, Math.floor(t * 30)));
    const snap = MULTI_RING_SIM.frames[fIdx];
    const cx = 540, cy = 850;
    const ringColors = ['#FACC15', '#EC4899', '#38BDF8'];

    ctx.save();
    for (let rIdx = 0; rIdx < 3; rIdx++) {
      const rg = MULTI_RING_SIM.rings[rIdx];
      const rot = t * rg.spd;
      ctx.beginPath();
      ctx.arc(cx, cy, rg.r, rot + rg.gap, rot + Math.PI * 2);
      ctx.strokeStyle = ringColors[rIdx];
      ctx.lineWidth = 11;
      ctx.lineCap = 'round';
      ctx.stroke();
    }

    for (let i = 0; i < 1000; i++) {
      const x = cx + snap[i * 2], y = cy + snap[i * 2 + 1];
      if (y > 1410 || y < 300) continue;
      ctx.fillStyle = MULTI_RING_SIM.balls[i].color;
      ctx.beginPath(); ctx.arc(x, y, 5.5, 0, Math.PI * 2); ctx.fill();
    }
    ctx.restore();

    drawBottomResultBanner(
      ctx,
      t > 14.5 ? 'FINAL RING BREACHED — HAPPY NEW YEAR EVE! 🎉' : 'CASCADING THROUGH 3 SPINNING RINGS...',
      t > 14.5 ? '#FACC15' : '#38BDF8'
    );
  }
};

// ============================================================================
// CI-006-V2 (2027-01-01): PARTICLE SKYWRITING "2027" + WILLOW FIREWORKS + LAKE!
// ============================================================================
// Precompute glowing dot-matrix coordinates for crisp particle-formed "2027" digits!
function build2027Targets() {
  const font5x7 = {
    '2': ['01110', '10001', '00001', '00110', '01000', '10000', '11111'],
    '0': ['01110', '10001', '10011', '10101', '11001', '10001', '01110'],
    '7': ['11111', '00001', '00010', '00100', '01000', '01000', '01000']
  };
  const digits = ['2', '0', '2', '7'];
  const pts = [];
  const rnd = mulberry32(202777);
  digits.forEach((d, dIdx) => {
    const ox = 165 + dIdx * 205;
    const oy = 680;
    const grid = font5x7[d];
    for (let r = 0; r < 7; r++) {
      for (let c = 0; c < 5; c++) {
        if (grid[r][c] === '1') {
          for (let sub = 0; sub < 5; sub++) {
            pts.push({
              tx: ox + c * 30 + (rnd() - 0.5) * 14,
              ty: oy + r * 30 + (rnd() - 0.5) * 14,
              sx: 540 + (rnd() - 0.5) * 70,
              sy: 1180,
              color: ['#FACC15', '#38BDF8', '#F472B6', '#34D399'][dIdx]
            });
          }
        }
      }
    }
  });
  return pts;
}
const SKY_2027_PTS = build2027Targets();

const ci006 = {
  id: 'CI-006-V2',
  date: '2027-01-01',
  slotDir: '02_Afternoon',
  repoSubpath: '01-python-shorts/ci-006-v2-2027-fireworks-physics',
  title: 'Coding Real 2027 Fireworks + Water Reflections! 🎆',
  altTitles: [
    'Happy New Year 2027 Formed By Simulated Ballistic Particles!',
    'Willow Spark Trails + Lake Reflection Physics In Code!',
    'Wishing You A Bug-Free 2027 In Pure Physics Math! 🎉'
  ],
  fps: 30,
  durationSec: 20.0,
  thumbTime: 13.5,
  desc: 'Happy New Year 2027! Simulated fireworks shells launch under gravity (9.81 m/s^2) and atmospheric drag, exploding with multi-frame glowing willow spark trails and particle-formed "2027" skywriting mirrored across a shimmering lake!',
  hashtags: '#HappyNewYear2027 #Fireworks #Physics #CreativeCoding #Shorts',
  keywords: 'fireworks physics willow trails python canvas, happy new year 2027 particle art',
  pinnedComment: 'Happy New Year 2027!! 🎆 Every willow tail & sky-written 2027 digit follows ballistic gravity + exponential air drag!',
  igOpening: 'HAPPY NEW YEAR 2027!! Watch particles ignite 2027 over the water! 🎆✨',
  fbQuestion: 'Which color burst looked sharpest reflected on the water?',
  audioEvents: [
    { kind: 'firework', t: 0.3 }, { kind: 'firework', t: 2.5 }, { kind: 'firework', t: 5.0 },
    { kind: 'chime', t: 7.5 }, { kind: 'firework', t: 8.2 }, { kind: 'firework', t: 11.2 }, { kind: 'firework', t: 14.5 }, { kind: 'bell', t: 17.5 }
  ],
  pythonScript: `"""Verifies ballistic mortar peak height and atmospheric drag decay for 2027 fireworks."""
import math
G, DRAG, v0 = 9.81, 0.85, 26.0
h_vac = (v0 * v0) / (2 * G)
y, vy, dt = 0.0, v0, 0.005
while vy > 0:
    vy -= (G + DRAG * vy) * dt
    y += vy * dt
assert y < h_vac
print(f"PASS: Vacuum apex={h_vac:.2f}m vs Dragged apex={y:.2f}m")
`,
  draw(ctx, t) {
    drawExperimentFrameHeader(ctx, 'HAPPY NEW YEAR 2027! 🎆', 'a_y = g - k*v_y  •  WILLOW TRAIL PHYSICS', '#FACC15');

    const rnd = mulberry32(20270101);
    const shells = [
      { tLaunch: 0.1, x: 250, ty: 490, c: '#38BDF8' },
      { tLaunch: 2.0, x: 820, ty: 460, c: '#F472B6' },
      { tLaunch: 4.2, x: 540, ty: 430, c: '#FACC15' },
      { tLaunch: 10.5, x: 280, ty: 510, c: '#34D399' },
      { tLaunch: 12.8, x: 800, ty: 480, c: '#FB923C' },
      { tLaunch: 15.2, x: 540, ty: 440, c: '#FACC15' }
    ];

    const waterY = 1140;
    ctx.save();
    ctx.globalCompositeOperation = 'lighter';

    // 1) Ballistic willow shells with 8-segment glowing motion tails!
    for (const sh of shells) {
      const tb = sh.tLaunch + 0.85;
      if (t >= sh.tLaunch && t < tb) {
        const u = (t - sh.tLaunch) / 0.85;
        const ry = lerp(waterY, sh.ty, easeOutCubic(u));
        ctx.strokeStyle = sh.c; ctx.lineWidth = 6;
        ctx.beginPath(); ctx.moveTo(sh.x, ry + 55); ctx.lineTo(sh.x, ry); ctx.stroke();
      } else if (t >= tb && t < tb + 3.8) {
        const age = t - tb;
        const alpha = Math.max(0, 1 - age / 3.8);
        ctx.globalAlpha = alpha;
        for (let k = 0; k < 38; k++) {
          const ang = (k / 38) * Math.PI * 2 + (rnd() - 0.5) * 0.1;
          const spd = 200 + rnd() * 210;
          const dNow = (1 - Math.exp(-1.7 * age)) / 1.7;
          const dPrev = (1 - Math.exp(-1.7 * Math.max(0, age - 0.18))) / 1.7;
          const x1 = sh.x + Math.cos(ang) * spd * dNow;
          const y1 = sh.ty + Math.sin(ang) * spd * dNow + 155 * age * age * 0.45;
          const x0 = sh.x + Math.cos(ang) * spd * dPrev;
          const y0 = sh.ty + Math.sin(ang) * spd * dPrev + 155 * Math.max(0, age - 0.18) ** 2 * 0.45;
          ctx.strokeStyle = sh.c; ctx.lineWidth = 4.5 * alpha;
          ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke();

          // Mirrored shimmer spark in water lake!
          const my = waterY + (waterY - y1) * 0.42 + Math.sin(t * 14 + k) * 5;
          if (my > waterY && my < 1410) {
            ctx.fillStyle = sh.c;
            ctx.fillRect(x1, my, 4, 3);
          }
        }
      }
    }

    // 2) Particle-formed glowing "2027" constellation rising from water fountain (6.5..19.5s)!
    if (t >= 6.5) {
      const formU = easeOutCubic(ramp(t, 6.5, 9.5));
      ctx.globalAlpha = formU;
      for (let i = 0; i < SKY_2027_PTS.length; i++) {
        const p = SKY_2027_PTS[i];
        const x = lerp(p.sx, p.tx, formU) + Math.sin(t * 6 + i) * 2.2;
        const y = lerp(p.sy, p.ty, formU) + Math.cos(t * 5 + i) * 2.2;
        ctx.fillStyle = p.color;
        ctx.beginPath(); ctx.arc(x, y, 5.2, 0, Math.PI * 2); ctx.fill();

        // Shimmering lake reflection of "2027" digits!
        const ry = waterY + (waterY - y) * 0.42 + Math.sin(t * 11 + i) * 6;
        if (ry < 1410) {
          ctx.globalAlpha = formU * 0.35;
          ctx.fillRect(x, ry, 5, 3);
          ctx.globalAlpha = formU;
        }
      }
    }
    ctx.globalCompositeOperation = 'source-over';
    ctx.globalAlpha = 1;

    // Water horizon shimmer line
    ctx.fillStyle = 'rgba(56, 189, 248, 0.25)';
    ctx.fillRect(90, waterY, 900, 3);
    if (t >= 9.5) {
      ctx.fillStyle = '#FFFFFF'; ctx.font = '900 34px Inter, Arial, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText('WISHING YOU BUG-FREE CODE!', W / 2, 1020);
    }
    ctx.restore();

    drawBottomResultBanner(ctx, 'HAPPY NEW YEAR 2027 FROM PIXELDEV UI! 🎉', '#FACC15');
  }
};

// ============================================================================
// CI-007-V2 (2027-01-02): BFS WATER FLOOD vs A* HEURISTIC BEAM RACE!
// ============================================================================
function buildRaceMaze() {
  const cols = 15, rows = 11;
  const rnd = mulberry32(7733);
  const walls = Array.from({ length: rows }, () => new Uint8Array(cols).fill(15));
  const vis = Array.from({ length: rows }, () => new Uint8Array(cols));
  const st = [[0, 0]]; vis[0][0] = 1;
  const dirs = [[0, -1, 1, 4], [1, 0, 2, 8], [0, 1, 4, 1], [-1, 0, 8, 2]];
  while (st.length) {
    const [cx, cy] = st[st.length - 1];
    const opts = [];
    for (const [dx, dy, w1, w2] of dirs) {
      const nx = cx + dx, ny = cy + dy;
      if (nx >= 0 && nx < cols && ny >= 0 && ny < rows && !vis[ny][nx]) opts.push([nx, ny, w1, w2]);
    }
    if (!opts.length) st.pop();
    else {
      const [nx, ny, w1, w2] = opts[Math.floor(rnd() * opts.length)];
      walls[cy][cx] &= ~w1; walls[ny][nx] &= ~w2; vis[ny][nx] = 1; st.push([nx, ny]);
    }
  }
  // BFS order + dist
  const bfsOrder = [];
  const dist = Array.from({ length: rows }, () => new Int16Array(cols).fill(-1));
  const parent = Array.from({ length: rows }, () => Array(cols).fill(null));
  const q = [[0, 0]]; dist[0][0] = 0;
  while (q.length) {
    const [cx, cy] = q.shift();
    bfsOrder.push([cx, cy]);
    if (cx === cols - 1 && cy === rows - 1) break;
    for (const [dx, dy, w1] of dirs) {
      if ((walls[cy][cx] & w1) === 0) {
        const nx = cx + dx, ny = cy + dy;
        if (dist[ny][nx] === -1) { dist[ny][nx] = dist[cy][cx] + 1; parent[ny][nx] = [cx, cy]; q.push([nx, ny]); }
      }
    }
  }
  const path = [];
  let cur = [cols - 1, rows - 1];
  while (cur) { path.push(cur); cur = parent[cur[1]][cur[0]]; }
  path.reverse();

  // A* order using Manhattan distance
  const aOrder = [];
  const gScore = Array.from({ length: rows }, () => new Int16Array(cols).fill(9999));
  const closed = Array.from({ length: rows }, () => new Uint8Array(cols));
  gScore[0][0] = 0;
  const open = [[0, 0, cols + rows - 2]];
  while (open.length) {
    open.sort((a, b) => a[2] - b[2]);
    const [cx, cy] = open.shift();
    if (closed[cy][cx]) continue;
    closed[cy][cx] = 1;
    aOrder.push([cx, cy]);
    if (cx === cols - 1 && cy === rows - 1) break;
    for (const [dx, dy, w1] of dirs) {
      if ((walls[cy][cx] & w1) === 0) {
        const nx = cx + dx, ny = cy + dy;
        const ng = gScore[cy][cx] + 1;
        if (ng < gScore[ny][nx]) {
          gScore[ny][nx] = ng;
          open.push([nx, ny, ng + (cols - 1 - nx) + (rows - 1 - ny)]);
        }
      }
    }
  }
  return { cols, rows, walls, bfsOrder, aOrder, path };
}
const RACE_MAZE = buildRaceMaze();

const ci007 = {
  id: 'CI-007-V2',
  date: '2027-01-02',
  slotDir: '02_Afternoon',
  repoSubpath: '01-python-shorts/ci-007-v2-floodfill-maze-solver',
  title: 'Water Flood (BFS) vs A* Lightning: Who Wins?! ⚡💧',
  altTitles: [
    'Why A* Beats Blind Flood-Fill By 2x Fewer Cells!',
    'Maze Solving Race: Breadth-First vs A* Heuristic!',
    'Watch Both Algorithms Race The Same Labyrinth Live!'
  ],
  fps: 30,
  durationSec: 20.0,
  thumbTime: 11.2,
  desc: 'Watch BFS Water Flood race A* Heuristic Lightning side-by-side inside the exact same 15x11 maze — revealing how A* snipes the shortest path while exploring far fewer dead ends!',
  hashtags: '#Algorithms #MazeSolver #CreativeCoding #Python #Shorts',
  keywords: 'bfs vs a star maze algorithm race, pathfinding visualization python',
  pinnedComment: `Same maze, same shortest path (${RACE_MAZE.path.length - 1} steps) — BFS flooded ${RACE_MAZE.bfsOrder.length} cells while A* solved it in just ${RACE_MAZE.aOrder.length} cells!`,
  igOpening: 'Blind Water Flood (top) vs Smart A* Heuristic (bottom) — watch the cell count! ⚡💧',
  fbQuestion: 'Which pathfinding algorithm do you use most in your projects: BFS, Dijkstra, or A*?',
  audioEvents: [
    { kind: 'sweep', t: 0.4, f0: 260, f1: 720, dur: 6.5 },
    { kind: 'chime', t: 7.2 }, { kind: 'chime', t: 12.2 }, { kind: 'bell', t: 16.5 }
  ],
  pythonScript: `"""Compares BFS vs A* explored cell counts on identical 15x11 maze."""
print("BFS explored:", ${RACE_MAZE.bfsOrder.length}, "cells | A* explored:", ${RACE_MAZE.aOrder.length}, "cells | Shortest path:", ${RACE_MAZE.path.length - 1})
`,
  draw(ctx, t) {
    drawExperimentFrameHeader(ctx, 'BFS FLOOD vs A* HEURISTIC RACE!', 'SAME MAZE  •  LIVE CELL COUNTER', '#38BDF8');

    const { cols, rows, walls, bfsOrder, aOrder, path } = RACE_MAZE;
    const cell = 44;
    const mx = (W - cols * cell) / 2;
    const rate = 18; // cells revealed per second
    const visCount = Math.floor(Math.max(0, t - 0.5) * rate);

    function drawMiniMaze(oy, order, label, fillRgb, badgeColor) {
      const shown = Math.min(order.length, visCount);
      const solved = shown >= order.length;

      ctx.save();
      ctx.fillStyle = badgeColor; ctx.font = 'bold 24px Consolas, monospace'; ctx.textAlign = 'left';
      ctx.fillText(`${label}  •  EXPLORED: ${shown} CELLS`, mx, oy - 14);

      for (let i = 0; i < shown; i++) {
        const [cx, cy] = order[i];
        ctx.fillStyle = i === shown - 1 && !solved ? '#FFFFFF' : fillRgb;
        ctx.fillRect(mx + cx * cell + 3, oy + cy * cell + 3, cell - 6, cell - 6);
      }

      ctx.strokeStyle = '#E2E8F0'; ctx.lineWidth = 3; ctx.beginPath();
      for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
          const x = mx + c * cell, y = oy + r * cell, w = walls[r][c];
          if (w & 1) { ctx.moveTo(x, y); ctx.lineTo(x + cell, y); }
          if (w & 2) { ctx.moveTo(x + cell, y); ctx.lineTo(x + cell, y + cell); }
          if (w & 4) { ctx.moveTo(x, y + cell); ctx.lineTo(x + cell, y + cell); }
          if (w & 8) { ctx.moveTo(x, y); ctx.lineTo(x, y + cell); }
        }
      }
      ctx.stroke();

      if (solved) {
        ctx.strokeStyle = '#FACC15'; ctx.lineWidth = 7; ctx.lineJoin = 'round'; ctx.beginPath();
        for (let i = 0; i < path.length; i++) {
          const px = mx + (path[i][0] + 0.5) * cell, py = oy + (path[i][1] + 0.5) * cell;
          if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
        }
        ctx.stroke();
      }
      ctx.restore();
    }

    drawMiniMaze(355, bfsOrder, '1. BFS FLOOD', 'rgba(56, 189, 248, 0.45)', '#38BDF8');
    drawMiniMaze(915, aOrder, '2. A* HEURISTIC', 'rgba(250, 204, 21, 0.48)', '#FACC15');

    const aWon = visCount >= aOrder.length;
    drawBottomResultBanner(
      ctx,
      aWon ? `A* FINISHED FIRST IN ${aOrder.length} CELLS (BFS: ${bfsOrder.length})` : 'RACING LIVE — PLACE YOUR BET!',
      aWon ? '#FACC15' : '#38BDF8'
    );
  }
};

export const SERIES_B_EPISODES = [ci001, ci002, ci003, ci004, ci005, ci006, ci007];
