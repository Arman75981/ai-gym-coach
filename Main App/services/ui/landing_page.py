import os
import streamlit as st
from services.ui.style_loader import inject_local_font


def _inject_landing_styles():
    averta_path = os.path.abspath(
        os.path.join(os.getcwd(), "..", "LandingPage", "fonts", "Averta.woff2")
    )
    inject_local_font(averta_path, "Averta")

    st.html(
        """<style>
@import url('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&display=swap');
/* Hide Streamlit chrome & sidebar on landing view */
[data-testid="stSidebar"],
[data-testid="stSidebarCollapsedControl"],
[data-testid="collapsedControl"],
header[data-testid="stHeader"] {
  display: none !important;
}
.stApp {
  background: #0a0a0a !important;
  color: #e8e8e8 !important;
}
.block-container {
  max-width: 1160px !important;
  padding: 0 2rem 3rem 2rem !important;
}
.block-container,
.block-container * {
  font-family: 'Averta', 'AdobeClean', sans-serif !important;
}
/* Grid overlay */
.lp-grid-bg {
  position: fixed;
  inset: 0;
  pointer-events: none;
  z-index: 0;
  background-image:
    linear-gradient(rgba(255,255,255,0.025) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255,255,255,0.025) 1px, transparent 1px);
  background-size: 64px 64px;
  mask-image: radial-gradient(ellipse 80% 70% at 50% 0%, black 35%, transparent 100%);
}
/* Top Nav */
.lp-nav {
  position: relative;
  z-index: 2;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 22px 4px;
  border-bottom: 1px solid rgba(255,255,255,0.07);
}
.lp-logo {
  font-weight: 700;
  font-size: 14px;
  letter-spacing: 0.16em;
  color: #e8e8e8;
}
.lp-bracket { color: #f5a623; }
.lp-nav-links {
  display: flex;
  gap: 28px;
}
.lp-nav-links a {
  font-size: 11px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: #777;
  text-decoration: none;
  transition: color 0.2s;
}
.lp-nav-links a:hover { color: #f5a623; }
/* Hero */
.lp-hero {
  position: relative;
  z-index: 1;
  text-align: center;
  padding: 72px 16px 32px;
}
.lp-hero::before {
  content: '';
  position: absolute;
  width: 520px;
  height: 360px;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(245,166,35,0.16) 0%, transparent 70%);
  top: 0;
  left: 50%;
  transform: translateX(-50%);
  pointer-events: none;
  z-index: -1;
}
.lp-hero::after {
  content: '';
  position: absolute;
  width: 360px;
  height: 280px;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(0,212,255,0.11) 0%, transparent 70%);
  bottom: 0;
  right: 8%;
  pointer-events: none;
  z-index: -1;
}
.lp-tag {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  font-size: 10px;
  letter-spacing: 0.18em;
  color: #f5a623;
  border: 1px solid rgba(245,166,35,0.32);
  padding: 6px 14px;
  margin-bottom: 32px;
}
.lp-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: #f5a623;
  animation: lp-blink 2s ease-in-out infinite;
}
@keyframes lp-blink {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.25; }
}
.lp-title-one {
  font-family: 'Instrument Serif', Georgia, serif !important;
  font-size: clamp(44px, 6vw, 76px);
  line-height: 0.95;
  color: #666;
  letter-spacing: 0.02em;
  margin: 0;
}
.lp-title-two {
  font-family: 'Instrument Serif', Georgia, serif !important;
  font-size: clamp(64px, 11vw, 148px);
  line-height: 0.92;
  letter-spacing: 0.02em;
  margin: 4px 0 0 0;
  background: linear-gradient(135deg, #ffffff 30%, #f5a623 70%, #00d4ff 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
.lp-sub {
  max-width: 560px;
  margin: 24px auto 0;
  font-size: 16px;
  line-height: 1.7;
  color: #8c8c8c;
}
/* Primary Streamlit Launch Button */
div.stButton > button {
  background: #f5a623 !important;
  color: #000000 !important;
  border: 1px solid #f5a623 !important;
  border-radius: 0 !important;
  font-size: 13px !important;
  font-weight: 700 !important;
  letter-spacing: 0.12em !important;
  text-transform: uppercase !important;
  padding: 0.85rem 1.8rem !important;
  transition: transform 0.2s, box-shadow 0.2s, background 0.2s !important;
}
div.stButton > button p {
  color: #000000 !important;
  font-weight: 700 !important;
  margin: 0 !important;
}
div.stButton > button:hover {
  background: #ffc04d !important;
  border-color: #ffc04d !important;
  transform: translateY(-2px);
  box-shadow: 0 8px 36px rgba(245,166,35,0.28) !important;
}
/* Ghost link button */
.lp-ghost-wrap {
  display: flex;
  justify-content: center;
  margin-top: 12px;
}
.lp-ghost {
  display: inline-block;
  font-size: 11px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: #888;
  border: 1px solid rgba(255,255,255,0.12);
  padding: 12px 24px;
  text-decoration: none;
  transition: color 0.2s, border-color 0.2s;
}
.lp-ghost:hover {
  color: #fff;
  border-color: rgba(255,255,255,0.3);
}
/* Metrics Strip */
.lp-metrics {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  max-width: 680px;
  margin: 44px auto 0;
  border: 1px solid rgba(255,255,255,0.08);
  background: rgba(255,255,255,0.02);
}
.lp-metric {
  padding: 20px 16px;
  text-align: center;
  border-right: 1px solid rgba(255,255,255,0.08);
}
.lp-metric:last-child { border-right: none; }
.lp-metric-val {
  font-family: 'Instrument Serif', Georgia, serif !important;
  font-size: 36px;
  line-height: 1;
  color: #f2f2f2;
}
.lp-metric-unit { color: #f5a623; font-size: 20px; }
.lp-metric-label {
  font-size: 10px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: #6f6f6f;
  margin-top: 6px;
}
/* Sections */
.lp-section {
  position: relative;
  z-index: 1;
  padding: 84px 0 16px;
}
.lp-section-header {
  text-align: center;
  margin-bottom: 44px;
}
.lp-section-tag {
  font-size: 11px;
  letter-spacing: 0.18em;
  color: #f5a623;
  display: block;
  margin-bottom: 12px;
}
.lp-section-title {
  font-family: 'Instrument Serif', Georgia, serif !important;
  font-size: clamp(40px, 5vw, 66px);
  line-height: 0.96;
  margin: 0;
  color: #f0f0f0;
}
.lp-section-title em {
  font-style: normal;
  background: linear-gradient(135deg, #f5a623, #00d4ff);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
.lp-section-desc {
  max-width: 520px;
  margin: 14px auto 0;
  color: #7c7c7c;
  font-size: 15px;
  line-height: 1.7;
}
/* Exercise Cards */
.lp-card-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 22px;
}
.lp-card {
  position: relative;
  background: #111111;
  border: 1px solid rgba(255,255,255,0.08);
  padding: 26px 22px 24px;
  overflow: hidden;
  transition: transform 0.25s ease, border-color 0.25s ease, box-shadow 0.25s ease;
}
.lp-card:hover {
  transform: translateY(-5px);
  border-color: rgba(245,166,35,0.42);
  box-shadow: 0 20px 50px rgba(0,0,0,0.55), 0 0 28px rgba(245,166,35,0.12);
}
.lp-scan {
  position: absolute;
  left: 0;
  right: 0;
  height: 1px;
  background: linear-gradient(90deg, transparent, rgba(245,166,35,0.7), transparent);
  animation: lp-scan-move 4s linear infinite;
  top: 0;
}
@keyframes lp-scan-move {
  from { top: 0; opacity: 0.65; }
  to { top: 100%; opacity: 0; }
}
.lp-corner {
  position: absolute;
  width: 10px;
  height: 10px;
  border-color: #f5a623;
  border-style: solid;
  opacity: 0.45;
}
.lp-tl { top: 8px; left: 8px; border-width: 1px 0 0 1px; }
.lp-tr { top: 8px; right: 8px; border-width: 1px 1px 0 0; }
.lp-bl { bottom: 8px; left: 8px; border-width: 0 0 1px 1px; }
.lp-br { bottom: 8px; right: 8px; border-width: 0 1px 1px 0; }
.lp-card-num {
  font-size: 10px;
  letter-spacing: 0.16em;
  color: #f5a623;
  margin-bottom: 10px;
}
.lp-card-title {
  font-family: 'Instrument Serif', Georgia, serif !important;
  font-size: 28px;
  color: #f3f3f3;
  margin: 0 0 8px 0;
  line-height: 1.05;
}
.lp-card-desc {
  font-size: 13px;
  color: #888;
  line-height: 1.55;
  margin: 0 0 14px 0;
}
.lp-chip-row {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}
.lp-chip {
  font-size: 10px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #00d4ff;
  border: 1px solid rgba(0,212,255,0.25);
  background: rgba(0,212,255,0.06);
  padding: 3px 8px;
}
/* How It Works Framed Box */
.lp-demo-box {
  position: relative;
  border: 1px solid rgba(245,166,35,0.3);
  background: linear-gradient(180deg, #101010 0%, #0b0b0b 100%);
  padding: 48px 32px 40px;
  box-shadow: 0 32px 90px rgba(0,0,0,0.6);
}
.lp-demo-status {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  font-size: 10px;
  letter-spacing: 0.16em;
  color: #f5a623;
  margin-bottom: 28px;
}
.lp-steps {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 28px;
  text-align: left;
}
.lp-step {
  border-left: 2px solid rgba(245,166,35,0.35);
  padding-left: 18px;
}
.lp-step-num {
  font-size: 11px;
  letter-spacing: 0.16em;
  color: #f5a623;
  margin-bottom: 6px;
}
.lp-step h4 {
  font-family: 'Instrument Serif', Georgia, serif !important;
  font-size: 26px;
  font-weight: 400;
  color: #fff;
  margin: 0 0 8px 0;
}
.lp-step p {
  font-size: 13px;
  color: #888;
  line-height: 1.6;
  margin: 0;
}
/* Feature row */
.lp-feature-row {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  margin-top: 28px;
  border: 1px solid rgba(255,255,255,0.08);
}
.lp-feature {
  padding: 22px 18px;
  border-right: 1px solid rgba(255,255,255,0.08);
  background: rgba(255,255,255,0.02);
}
.lp-feature:last-child { border-right: none; }
.lp-feature-icon {
  color: #f5a623;
  font-size: 20px;
  display: block;
  margin-bottom: 6px;
}
.lp-feature strong {
  font-family: 'Instrument Serif', Georgia, serif !important;
  font-size: 22px;
  font-weight: 400;
  color: #e8e8e8;
}
/* Contact & Footer */
.lp-contact {
  position: relative;
  z-index: 1;
  text-align: center;
  padding: 80px 16px 24px;
  margin-top: 56px;
  border-top: 1px solid rgba(255,255,255,0.08);
}
.lp-social-row {
  display: flex;
  justify-content: center;
  gap: 14px;
  flex-wrap: wrap;
  margin: 28px 0 40px;
}
.lp-social-btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 12px 22px;
  border: 1px solid rgba(255,255,255,0.12);
  background: rgba(255,255,255,0.02);
  color: #ccc;
  font-size: 11px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  text-decoration: none;
  transition: color 0.2s, border-color 0.2s, transform 0.2s;
}
.lp-social-btn:hover {
  color: #f5a623;
  border-color: rgba(245,166,35,0.45);
  transform: translateY(-2px);
}
.lp-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 20px;
  border-top: 1px solid rgba(255,255,255,0.06);
  font-size: 12px;
  color: #555;
}
@media (max-width: 900px) {
  .lp-card-grid { grid-template-columns: 1fr 1fr; }
  .lp-steps { grid-template-columns: 1fr; }
  .lp-feature-row { grid-template-columns: 1fr 1fr; }
}
@media (max-width: 600px) {
  .lp-card-grid { grid-template-columns: 1fr; }
  .lp-metrics { grid-template-columns: 1fr; }
  .lp-metric { border-right: none; border-bottom: 1px solid rgba(255,255,255,0.08); }
  .lp-feature-row { grid-template-columns: 1fr; }
  .lp-nav-links { display: none; }
  .lp-footer { flex-direction: column; gap: 6px; }
}
</style>"""
    )


def render_landing_page():
    _inject_landing_styles()

    st.html(
        """<div class="lp-grid-bg" aria-hidden="true"></div>
<nav class="lp-nav">
  <div class="lp-logo"><span class="lp-bracket">(</span>AI GYM COACH<span class="lp-bracket">)</span></div>
  <div class="lp-nav-links">
    <a href="#exercises">Exercises</a>
    <a href="#how-it-works">How It Works</a>
    <a href="#connect">Connect</a>
  </div>
</nav>
<section class="lp-hero" id="hero">
  <div class="lp-tag"><span class="lp-dot"></span><span>AI-POWERED · REAL-TIME · GYM COACH</span></div>
  <h1 class="lp-title-one">REAL-TIME</h1>
  <div class="lp-title-two">AI GYM<br />COACH</div>
  <p class="lp-sub">Your form. Analyzed. Corrected. In milliseconds.<br />Computer vision that watches every rep and speaks exactly what to fix.</p>
</section>"""
    )

    _, cta_col, _ = st.columns([1.4, 1.2, 1.4])
    with cta_col:
        if st.button("Try It Live →", key="landing_cta_top", width="stretch"):
            st.session_state["entered_app"] = True
            st.rerun()

    st.html(
        """<div class="lp-ghost-wrap"><a href="#how-it-works" class="lp-ghost">HOW IT WORKS ↓</a></div>
<div class="lp-metrics">
  <div class="lp-metric">
    <div class="lp-metric-val">~140<span class="lp-metric-unit">ms</span></div>
    <div class="lp-metric-label">AI Cue Latency</div>
  </div>
  <div class="lp-metric">
    <div class="lp-metric-val">5<span class="lp-metric-unit">+</span></div>
    <div class="lp-metric-label">Tracked Exercises</div>
  </div>
  <div class="lp-metric">
    <div class="lp-metric-val">LIVE<span class="lp-metric-unit">·</span></div>
    <div class="lp-metric-label">Webcam Voice Coach</div>
  </div>
</div>
<section class="lp-section" id="exercises">
  <div class="lp-section-header">
    <span class="lp-section-tag">// SUPPORTED EXERCISES</span>
    <h2 class="lp-section-title">Built for<br /><em>real athletes</em></h2>
    <p class="lp-section-desc">Live joint-angle geometry and MediaPipe Pose Landmarker tracking tailored to each movement.</p>
  </div>
  <div class="lp-card-grid">
    <div class="lp-card">
      <div class="lp-scan"></div>
      <div class="lp-corner lp-tl"></div><div class="lp-corner lp-tr"></div><div class="lp-corner lp-bl"></div><div class="lp-corner lp-br"></div>
      <div class="lp-card-num">01 / LOWER BODY</div>
      <h3 class="lp-card-title">Squats</h3>
      <p class="lp-card-desc">Tracks knee bend depth and torso lean to prevent shallow reps and lower-back rounding.</p>
      <div class="lp-chip-row"><span class="lp-chip">Knee Angle</span><span class="lp-chip">Back Angle</span><span class="lp-chip">Depth</span></div>
    </div>
    <div class="lp-card">
      <div class="lp-scan"></div>
      <div class="lp-corner lp-tl"></div><div class="lp-corner lp-tr"></div><div class="lp-corner lp-bl"></div><div class="lp-corner lp-br"></div>
      <div class="lp-card-num">02 / CHEST &amp; CORE</div>
      <h3 class="lp-card-title">Push-ups</h3>
      <p class="lp-card-desc">Monitors elbow flexion, body alignment, and flags sagging or piked hips in real time.</p>
      <div class="lp-chip-row"><span class="lp-chip">Elbow Angle</span><span class="lp-chip">Alignment</span><span class="lp-chip">Hips</span></div>
    </div>
    <div class="lp-card">
      <div class="lp-scan"></div>
      <div class="lp-corner lp-tl"></div><div class="lp-corner lp-tr"></div><div class="lp-corner lp-bl"></div><div class="lp-corner lp-br"></div>
      <div class="lp-card-num">03 / ARMS</div>
      <h3 class="lp-card-title">Biceps Curls</h3>
      <p class="lp-card-desc">Keeps elbows pinned and catches torso momentum swinging for stricter dumbbell reps.</p>
      <div class="lp-chip-row"><span class="lp-chip">Elbow Angle</span><span class="lp-chip">Stability</span><span class="lp-chip">Swing</span></div>
    </div>
    <div class="lp-card">
      <div class="lp-scan"></div>
      <div class="lp-corner lp-tl"></div><div class="lp-corner lp-tr"></div><div class="lp-corner lp-bl"></div><div class="lp-corner lp-br"></div>
      <div class="lp-card-num">04 / SHOULDERS</div>
      <h3 class="lp-card-title">Shoulder Press</h3>
      <p class="lp-card-desc">Checks full overhead extension while alerting you to excessive lower-back arch.</p>
      <div class="lp-chip-row"><span class="lp-chip">Extension</span><span class="lp-chip">Back Arch</span><span class="lp-chip">Reps</span></div>
    </div>
    <div class="lp-card">
      <div class="lp-scan"></div>
      <div class="lp-corner lp-tl"></div><div class="lp-corner lp-tr"></div><div class="lp-corner lp-bl"></div><div class="lp-corner lp-br"></div>
      <div class="lp-card-num">05 / BALANCE</div>
      <h3 class="lp-card-title">Lunges</h3>
      <p class="lp-card-desc">Evaluates front knee angle, upright torso posture, and lateral balance on every rep.</p>
      <div class="lp-chip-row"><span class="lp-chip">Front Knee</span><span class="lp-chip">Torso</span><span class="lp-chip">Balance</span></div>
    </div>
    <div class="lp-card">
      <div class="lp-scan"></div>
      <div class="lp-corner lp-tl"></div><div class="lp-corner lp-tr"></div><div class="lp-corner lp-bl"></div><div class="lp-corner lp-br"></div>
      <div class="lp-card-num">06 / VOICE AI</div>
      <h3 class="lp-card-title">Apna AI Coach</h3>
      <p class="lp-card-desc">Groq LLM + gTTS turns live posture diagnostics into crisp spoken cues with cooldown throttling.</p>
      <div class="lp-chip-row"><span class="lp-chip">Groq LLM</span><span class="lp-chip">gTTS Audio</span><span class="lp-chip">5s Cooldown</span></div>
    </div>
  </div>
</section>
<section class="lp-section" id="how-it-works">
  <div class="lp-section-header">
    <span class="lp-section-tag">// HOW IT WORKS</span>
    <h2 class="lp-section-title">See it in<br /><em>action</em></h2>
    <p class="lp-section-desc">No sensors, no wearables — just open your browser webcam and start lifting.</p>
  </div>
  <div class="lp-demo-box">
    <div class="lp-corner lp-tl"></div><div class="lp-corner lp-tr"></div><div class="lp-corner lp-bl"></div><div class="lp-corner lp-br"></div>
    <div class="lp-demo-status"><span class="lp-dot"></span><span>LIVE WEBRTC PIPELINE</span></div>
    <div class="lp-steps">
      <div class="lp-step">
        <div class="lp-step-num">STEP 01</div>
        <h4>Set Your Plan</h4>
        <p>Log in with a username, pick your exercise, target sets, and reps per set in the sidebar.</p>
      </div>
      <div class="lp-step">
        <div class="lp-step-num">STEP 02</div>
        <h4>Real-Time Tracking</h4>
        <p>MediaPipe overlays your skeleton live via WebRTC while joint-angle rules count reps and detect form errors.</p>
      </div>
      <div class="lp-step">
        <div class="lp-step-num">STEP 03</div>
        <h4>Voice Feedback &amp; Logs</h4>
        <p>Hear instant AI voice corrections during your set and automatically save completed workouts to SQLite history.</p>
      </div>
    </div>
  </div>
  <div class="lp-feature-row">
    <div class="lp-feature"><span class="lp-feature-icon">⬡</span><strong>Pose Detection</strong></div>
    <div class="lp-feature"><span class="lp-feature-icon">⬡</span><strong>Audio Feedback</strong></div>
    <div class="lp-feature"><span class="lp-feature-icon">⬡</span><strong>Rep Counter</strong></div>
    <div class="lp-feature"><span class="lp-feature-icon">⬡</span><strong>Workout History</strong></div>
  </div>
</section>"""
    )

    st.html("<div style='height: 36px;'></div>")
    _, bottom_cta_col, _ = st.columns([1.4, 1.2, 1.4])
    with bottom_cta_col:
        if st.button("Start Workout →", key="landing_cta_bottom", width="stretch"):
            st.session_state["entered_app"] = True
            st.rerun()

    st.html(
        """<section class="lp-contact" id="connect">
  <span class="lp-section-tag">// BUILT WITH AI &amp; COMPUTER VISION</span>
  <h2 class="lp-section-title">Train smarter.<br /><em>Move better.</em></h2>
  <div class="lp-social-row">
    <a href="https://github.com/Arman75981/ai-gym-coach" target="_blank" rel="noopener" class="lp-social-btn">GitHub Repo</a>
    <a href="mailto:armanidrisi75981@gmail.com" class="lp-social-btn">Email</a>
  </div>
  <footer class="lp-footer">
    <span>© 2026 AI Gym Coach — Real-time AI Gym Trainer</span>
    <span>Python · Streamlit · MediaPipe · Groq</span>
  </footer>
</section>"""
    )
