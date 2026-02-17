import streamlit as st
import plotly.graph_objects as go
import pandas as pd

# -----------------------------
# Page setup
# -----------------------------
st.set_page_config(page_title="MACE Consulting | Executive AI Advisory Dashboard", layout="wide")

# -----------------------------
# FULL CSS (forces dark everywhere)
# -----------------------------
st.markdown("""
<style>
/* ===== HARD RESET: kill Streamlit white ===== */
html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"]{
  background: radial-gradient(circle at 18% 18%, #1b2a4a 0%, #0f1f3a 42%, #0a162b 72%, #07101f 100%) !important;
  color: #ffffff !important;
}
header, [data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"]{
  background: transparent !important;
}
.block-container{
  padding-top: 1.2rem;
  padding-bottom: 1.2rem;
}
section, div{
  background-color: transparent !important;
}

/* fonts */
*{ font-family: Inter, system-ui, -apple-system, Segoe UI, Roboto, Arial, sans-serif; }

/* remove Streamlit default margins around markdown */
.element-container { margin: 0 !important; }

/* ===== Top bar ===== */
.topbar{
  display:flex; align-items:center; justify-content:space-between;
  padding: 10px 8px 18px 8px;
}
.brand{
  display:flex; align-items:center; gap:10px;
  font-weight:700; letter-spacing:0.6px;
}
.logo-bars{
  width:24px; height:14px; display:flex; gap:3px; align-items:flex-end;
}
.logo-bars span{ display:block; width:4px; border-radius:2px; }
.logo-bars .b1{ height:10px; background:#ff5c7a;}
.logo-bars .b2{ height:14px; background:#ffb347;}
.logo-bars .b3{ height:12px; background:#65d6ff;}
.logo-bars .b4{ height:8px; background:#7cff9e;}
.brand span:last-child{ opacity:0.9; font-weight:600; }
.top-icons{
  display:flex; align-items:center; gap:10px;
}
.iconbtn{
  width:34px; height:34px; border-radius:10px;
  background: rgba(255,255,255,0.06);
  border:1px solid rgba(255,255,255,0.08);
  display:flex; align-items:center; justify-content:center;
  backdrop-filter: blur(10px);
  box-shadow: 0 14px 40px rgba(0,0,0,0.35);
  color:#dbe7ff;
  font-size:15px;
}
.avatar{
  width:34px; height:34px; border-radius:50%;
  background: linear-gradient(135deg, rgba(255,255,255,0.20), rgba(255,255,255,0.06));
  border:1px solid rgba(255,255,255,0.12);
  display:flex; align-items:center; justify-content:center;
  font-weight:700;
}

/* ===== Titles ===== */
.h1{ font-size: 34px; font-weight: 750; margin:0; }
.h2{ font-size: 22px; font-weight: 650; margin:10px 0 0 0; opacity:0.95; }

/* ===== Glass cards ===== */
.glass{
  background: rgba(255,255,255,0.06) !important;
  border:1px solid rgba(255,255,255,0.08);
  border-radius:18px;
  backdrop-filter: blur(12px);
  box-shadow: 0 20px 60px rgba(0,0,0,0.35);
}
.kpirow{ display:grid; grid-template-columns: repeat(5, 1fr); gap:14px; margin-top:14px; }
.kpi{
  padding:14px 16px;
}
.kpi .label{ font-size:13px; opacity:0.75; margin-bottom:6px; }
.kpi .value{ font-size:30px; font-weight:800; letter-spacing:0.2px; color:#fff; }
.kpi .delta{ font-size:12px; font-weight:700; color:#59e08a; margin-left:8px; opacity:0.95; }
.kpi .sub{ font-size:12px; opacity:0.85; margin-top:2px; }

.pill{
  display:inline-flex; align-items:center; gap:6px;
  padding: 5px 10px;
  border-radius:999px;
  border:1px solid rgba(255,255,255,0.14);
  background: rgba(255,255,255,0.06);
  font-size:12px; font-weight:800;
}
.pill-amber{ background: rgba(255,179,71,0.16); border-color: rgba(255,179,71,0.35); color:#ffb347; }
.pill-red{ background: rgba(255,92,122,0.16); border-color: rgba(255,92,122,0.35); color:#ff5c7a; }
.pill-blue{ background: rgba(101,214,255,0.14); border-color: rgba(101,214,255,0.30); color:#65d6ff; }

/* ===== Section headers ===== */
.section-title{
  font-size: 18px;
  font-weight: 750;
  margin: 18px 0 10px 0;
  opacity: 0.95;
}

/* ===== Layout grid below KPIs ===== */
.grid{
  display:grid;
  grid-template-columns: 1.55fr 1fr;
  gap:16px;
  margin-top:14px;
}

/* left stack */
.stack{ display:flex; flex-direction:column; gap:16px; }

/* card padding */
.cardpad{ padding:16px; }

/* ===== Cost trend container ===== */
.cardhead{
  display:flex; align-items:center; justify-content:space-between;
  margin-bottom: 8px;
}
.cardhead .ctitle{ font-weight:750; opacity:0.95; }
.smalltag{
  font-size:12px; opacity:0.85;
  padding: 4px 8px; border-radius:10px;
  border:1px solid rgba(255,255,255,0.12);
  background: rgba(255,255,255,0.05);
}

/* ===== Schedule health bar ===== */
.barwrap{
  margin-top:10px;
  background: rgba(255,255,255,0.06);
  border:1px solid rgba(255,255,255,0.10);
  border-radius:12px;
  overflow:hidden;
  height: 20px;
}
.barfill{
  height:100%;
  width:78%;
  background: linear-gradient(90deg, rgba(101,214,255,0.80), rgba(255,179,71,0.85));
}
.bartxt{
  display:flex; justify-content:space-between; margin-top:8px;
  font-size:12px; opacity:0.85;
}

/* ===== Risk heatmap colored grid ===== */
.heatwrap{ padding:16px; }
.heathead{ display:flex; justify-content:space-between; align-items:center; margin-bottom:10px; }
.heathead .title{ font-weight:800; }
.heatgrid{
  display:grid;
  grid-template-columns: repeat(3, 1fr);
  gap:0;
  border-radius:14px;
  overflow:hidden;
  border:1px solid rgba(255,255,255,0.10);
}
.cell{
  padding:18px 10px;
  text-align:center;
  font-weight:900;
  letter-spacing:0.4px;
  font-size:13px;
  border-right:1px solid rgba(255,255,255,0.10);
  border-bottom:1px solid rgba(255,255,255,0.10);
}
.cell:nth-child(3n){ border-right:none; }
.cell:nth-last-child(-n+3){ border-bottom:none; }

.c-low{ background: rgba(62,163,122,0.25); color:#d7fff0; }
.c-mod{ background: rgba(255,179,71,0.22); color:#fff2dc; }
.c-med{ background: rgba(255,145,82,0.26); color:#fff0e8; }
.c-high{ background: rgba(255,92,122,0.30); color:#ffe3ea; }
.c-m{ background: rgba(172,108,255,0.22); color:#f1e9ff; }
.heatlabels{
  display:flex; justify-content:space-between;
  font-size:12px; opacity:0.75; margin-top:8px;
}

/* ===== AI Insights ===== */
.insight{
  padding:14px 14px;
  border-radius:16px;
  border:1px solid rgba(255,255,255,0.08);
  background: rgba(255,255,255,0.05);
  display:flex;
  justify-content:space-between;
  align-items:flex-start;
  gap:12px;
}
.insight .left{
  display:flex; flex-direction:column; gap:6px;
}
.insight .title{
  font-weight:850;
  opacity:0.98;
}
.insight .sub{
  font-size:12px; opacity:0.75;
}
.insight .cta{
  display:flex; align-items:center; gap:10px;
}
.badge{
  padding:5px 10px;
  border-radius:12px;
  font-weight:900;
  font-size:12px;
  border:1px solid rgba(255,255,255,0.14);
}
.badge-amber{ background: rgba(255,179,71,0.16); color:#ffb347; border-color: rgba(255,179,71,0.35); }
.badge-red{ background: rgba(255,92,122,0.16); color:#ff5c7a; border-color: rgba(255,92,122,0.35); }

/* ===== Right column list cards ===== */
.listrow{
  display:flex; justify-content:space-between; align-items:center;
  padding:12px 12px;
  border-radius:14px;
  border:1px solid rgba(255,255,255,0.08);
  background: rgba(255,255,255,0.05);
  margin-top:10px;
}
.listrow .l{
  display:flex; flex-direction:column;
}
.listrow .t{ font-weight:850; }
.listrow .s{ font-size:12px; opacity:0.75; }
.listrow .v{ font-weight:900; }

/* ===== Clause monitor ===== */
.clauseitem{
  display:flex; justify-content:space-between; align-items:center;
  padding:10px 10px;
  border-radius:12px;
  background: rgba(255,255,255,0.04);
  border:1px solid rgba(255,255,255,0.08);
  margin-top:10px;
}
.warn{ color:#ffb347; font-weight:900; margin-right:8px; }
.count{ font-weight:900; opacity:0.95; }

/* ===== Tables mimic ===== */
.table{
  width:100%;
  border-collapse:separate;
  border-spacing:0 10px;
}
.tr{
  background: rgba(255,255,255,0.05);
  border:1px solid rgba(255,255,255,0.08);
  border-radius:14px;
}
.table td{
  padding:10px 12px;
  font-size:13px;
}
.td-muted{ opacity:0.75; font-size:12px; }
.arrow-up{ color:#59e08a; font-weight:900; }
.arrow-right{ color:#ffb347; font-weight:900; }

/* Executive action tracker */
.action{
  display:flex; justify-content:space-between; align-items:center;
  padding:12px 12px;
  border-radius:14px;
  border:1px solid rgba(255,255,255,0.08);
  background: rgba(255,255,255,0.05);
  margin-top:10px;
}
.statuspill{
  padding:5px 10px;
  border-radius:999px;
  font-weight:900;
  font-size:12px;
  border:1px solid rgba(255,255,255,0.14);
  background: rgba(255,255,255,0.06);
}
.open{ background: rgba(255,92,122,0.14); border-color: rgba(255,92,122,0.30); color:#ff5c7a; }
.progress{ background: rgba(101,214,255,0.12); border-color: rgba(101,214,255,0.28); color:#65d6ff; }

/* Make Streamlit buttons look like screenshot */
.stButton > button{
  background: linear-gradient(135deg, rgba(40,70,130,0.95), rgba(22,40,74,0.95)) !important;
  border:1px solid rgba(255,255,255,0.14) !important;
  color:white !important;
  border-radius:12px !important;
  padding: 8px 12px !important;
  font-weight:800 !important;
}
.stButton > button:hover{
  filter: brightness(1.08);
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Top bar
# -----------------------------
st.markdown("""
<div class="topbar">
  <div class="brand">
    <div class="logo-bars">
      <span class="b1"></span><span class="b2"></span><span class="b3"></span><span class="b4"></span>
    </div>
    <span>MACE</span><span>CONSULTING</span>
  </div>
  <div class="top-icons">
    <div class="iconbtn">🔔</div>
    <div class="iconbtn">⚙️</div>
    <div class="iconbtn">☰</div>
    <div class="avatar">👤</div>
  </div>
</div>
""", unsafe_allow_html=True)

# -----------------------------
# Titles
# -----------------------------
st.markdown('<div class="h1">Executive AI Advisory Dashboard</div>', unsafe_allow_html=True)
st.markdown('<div class="h2">£500M Urban Infrastructure Programme</div>', unsafe_allow_html=True)

# -----------------------------
# KPI Row (exact values)
# -----------------------------
st.markdown("""
<div class="kpirow">
  <div class="glass kpi">
    <div class="label">Budget</div>
    <div class="value">£500M</div>
  </div>

  <div class="glass kpi">
    <div class="label">Current Forecast</div>
    <div class="value">£512M<span class="delta">+2.4%</span></div>
  </div>

  <div class="glass kpi">
    <div class="label">Schedule Status</div>
    <div class="value" style="color:#ffb347;">−4 weeks</div>
  </div>

  <div class="glass kpi">
    <div class="label">Overall Risk Index</div>
    <div class="value" style="font-size:18px; display:flex; align-items:center; gap:10px;">
      <span style="color:#ffb347;">●</span> MODERATE
    </div>
    <div class="sub" style="opacity:0.75;">&nbsp;</div>
  </div>

  <div class="glass kpi">
    <div class="label">Commercial</div>
    <div class="value">£18M</div>
  </div>
</div>
""", unsafe_allow_html=True)

# -----------------------------
# Chart data (hard-coded)
# -----------------------------
quarters = ["Q1", "Q2", "Q3", "Q4"]
baseline = [500, 506, 510, 515]
current_forecast = [500, 507, 511, 512]
ai_predicted = [500, 508, 513, 520]

# -----------------------------
# Build cost trend Plotly (dark, transparent)
# -----------------------------
fig = go.Figure()
fig.add_trace(go.Scatter(x=quarters, y=baseline, mode="lines+markers", name="Baseline"))
fig.add_trace(go.Scatter(x=quarters, y=current_forecast, mode="lines+markers", name="Current Forecast"))
fig.add_trace(go.Scatter(x=quarters, y=ai_predicted, mode="lines+markers", name="AI-Predicted Forecast"))

fig.update_layout(
    template="plotly_dark",
    height=260,
    margin=dict(l=10, r=10, t=10, b=10),
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="white"),
    legend=dict(orientation="h", yanchor="bottom", y=-0.35, xanchor="left", x=0),
    xaxis=dict(showgrid=False),
    yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)", title="£M"),
)

# -----------------------------
# Main grid
# -----------------------------
st.markdown('<div class="grid">', unsafe_allow_html=True)

# LEFT column (stack)
st.markdown('<div class="stack">', unsafe_allow_html=True)

# Cost Trend Card
st.markdown("""
<div class="glass cardpad">
  <div class="cardhead">
    <div class="ctitle">Cost Trend</div>
    <div class="smalltag">Baseline &nbsp;&nbsp; £530M</div>
  </div>
</div>
""", unsafe_allow_html=True)

# Plotly chart under that card head (kept visually inside with same width)
st.plotly_chart(fig, use_container_width=True)

# Schedule Health Card
st.markdown("""
<div class="glass cardpad">
  <div class="cardhead">
    <div class="ctitle">Schedule Health</div>
    <div class="smalltag">AI Forecast &nbsp;&nbsp; −4 weeks behind</div>
  </div>

  <div class="barwrap"><div class="barfill"></div></div>
  <div class="bartxt">
    <div>Planned · Actual</div>
    <div>78%</div>
  </div>
  <div class="bartxt" style="margin-top:2px;">
    <div>AI Risk-Adjusted Forecast</div>
    <div>&gt; 4 weeks</div>
  </div>
</div>
""", unsafe_allow_html=True)

# AI Insights Card (3 insights)
st.markdown("""
<div class="glass cardpad">
  <div class="cardhead">
    <div class="ctitle">AI Insights</div>
    <div class="smalltag">⚡</div>
  </div>

  <div class="insight">
    <div class="left">
      <div class="title">Delay clause exposure detected in Package 3</div>
      <div class="sub">High probability</div>
      <div class="sub">○ Renegotiate clause 14.3</div>
    </div>
    <div class="cta">
      <div class="badge badge-amber">£4M</div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)
st.button("Renegotiate clause 14.3", key="cta1")

st.markdown("""
<div class="glass cardpad" style="margin-top:-6px;">
  <div class="insight">
    <div class="left">
      <div class="title">High probability of £12M overrun in Q4</div>
      <div class="sub">80% risk of overrun in Q4</div>
      <div class="sub">♡ Increase contingency buffer</div>
    </div>
    <div class="cta">
      <div class="badge badge-amber">£12M</div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)
st.button("Review Forecast", key="cta2")

st.markdown("""
<div class="glass cardpad" style="margin-top:-6px;">
  <div class="insight">
    <div class="left">
      <div class="title">Contractor A shows <span style="color:#ffb347; font-weight:900;">78%</span> likelihood of delay claim within 60 days</div>
      <div class="sub">♡ Escalate risk meeting</div>
    </div>
    <div class="cta">
      <div class="badge badge-red">63</div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)
st.button("Review Dashboard", key="cta3")

st.markdown("</div>", unsafe_allow_html=True)  # end left stack

# RIGHT column
st.markdown('<div class="stack">', unsafe_allow_html=True)

# Risk Heatmap Card (colored 3x3)
st.markdown("""
<div class="glass heatwrap">
  <div class="heathead">
    <div class="title">Risk Heatmap</div>
    <div class="pill pill-red">£18M</div>
  </div>
  <div style="font-weight:800; margin-bottom:8px;">Commercial Risk</div>

  <div class="heatgrid">
    <div class="cell c-low">LOW</div>
    <div class="cell c-m">M</div>
    <div class="cell c-high">HIGH</div>

    <div class="cell c-mod">MODERATE</div>
    <div class="cell c-m">M</div>
    <div class="cell c-med">MEDIUM</div>

    <div class="cell c-low">LOW</div>
    <div class="cell c-m">M</div>
    <div class="cell c-low">LOW</div>
  </div>

  <div class="heatlabels">
    <span>Low</span><span>Medium</span><span>High</span>
  </div>
</div>
""", unsafe_allow_html=True)

# Risk list summary (as per screenshot card)
st.markdown("""
<div class="glass cardpad">
  <div class="cardhead">
    <div class="ctitle">Risk Heatmap</div>
    <div class="smalltag">◔</div>
  </div>

  <div class="listrow">
    <div class="l">
      <div class="t">● Commercial Risk</div>
      <div class="s">Exposure</div>
    </div>
    <div class="v" style="color:#ffb347;">£18M</div>
  </div>

  <div class="listrow">
    <div class="l">
      <div class="t">● Contractor Risk</div>
      <div class="s">Claims Frequency</div>
    </div>
    <div class="v"><span class="arrow-right">+2</span></div>
  </div>

  <div class="listrow">
    <div class="l">
      <div class="t">● Governance Risk</div>
      <div class="s">Claims Frequency</div>
    </div>
    <div class="v"><span class="arrow-up">↑ 2</span> <span style="opacity:0.75; font-size:12px;">+22%</span></div>
  </div>
</div>
""", unsafe_allow_html=True)

# Commercial Clause Monitor (list with counts + dispute score)
st.markdown("""
<div class="glass cardpad">
  <div class="cardhead">
    <div class="ctitle">Commercial Clause Monitor</div>
    <div class="smalltag">🔍</div>
  </div>

  <div class="clauseitem">
    <div><span class="warn">⚠</span>Delay penalties flagged</div>
    <div class="count">2</div>
  </div>

  <div class="clauseitem">
    <div><span class="warn">⚠</span>Change order risks</div>
    <div class="count">4</div>
  </div>

  <div class="clauseitem">
    <div><span class="warn">⚠</span>Ambiguous payment clauses</div>
    <div class="count">2</div>
  </div>

  <div class="clauseitem" style="margin-top:12px;">
    <div style="opacity:0.85;">⦿ Dispute probability score</div>
    <div class="count">74</div>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)  # end right stack
st.markdown("</div>", unsafe_allow_html=True)  # end grid

# -----------------------------
# Bottom row: Contractor Intelligence + Executive Action Tracker
# -----------------------------
st.markdown('<div class="grid" style="grid-template-columns: 1.55fr 1fr; margin-top:16px;">', unsafe_allow_html=True)

# Contractor Intelligence
st.markdown("""
<div class="glass cardpad">
  <div class="cardhead">
    <div class="ctitle">Contractor Intelligence</div>
    <div class="smalltag">＋</div>
  </div>

  <table class="table">
    <tr class="tr">
      <td style="font-weight:900;">76</td>
      <td style="font-weight:900;">Performance score 76</td>
      <td class="td-muted">Claims Frequency</td>
      <td style="font-weight:900;">5</td>
      <td class="arrow-right">›</td>
    </tr>
    <tr class="tr">
      <td style="font-weight:900;">82</td>
      <td style="font-weight:900;">Contractor B</td>
      <td class="td-muted">Cost Variance Qs</td>
      <td style="font-weight:900;">+2</td>
      <td class="arrow-right">›</td>
    </tr>
    <tr class="tr">
      <td style="font-weight:900;">71</td>
      <td style="font-weight:900;">Contractor C</td>
      <td class="td-muted">Cost Variance Qs</td>
      <td style="font-weight:900;">+4</td>
      <td class="arrow-right">›</td>
    </tr>
  </table>
</div>
""", unsafe_allow_html=True)

# Executive Action Tracker
st.markdown("""
<div class="glass cardpad">
  <div class="cardhead">
    <div class="ctitle">Executive Action Tracker</div>
    <div class="smalltag">−</div>
  </div>

  <div class="action">
    <div>⚠ Escalate risk-review meeting</div>
    <div class="statuspill open">OPEN</div>
  </div>

  <div class="action">
    <div>⚠ Renegotiate delay clause 14.3</div>
    <div class="statuspill open">OPEN</div>
  </div>

  <div class="action">
    <div>● Introduce contingency buffer</div>
    <div class="statuspill progress">IN PROGRESS</div>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)
