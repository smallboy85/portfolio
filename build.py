#!/usr/bin/env python3
"""RM Que Online Business — corporate portfolio site.

Static, zero-JS, zero-form. Clean corporate look (off-white / slate / navy),
distinct from the cosmic agents storefront. Run: python3 build.py
"""
from pathlib import Path

PUBLIC = Path(__file__).parent / "public"
PUBLIC.mkdir(exist_ok=True)

CSS = """
:root{--dark:#1a1408;--ink:#2a2416;--muted:#6b6046;--line:#e8e0cc;--bg:#faf6ec;
--accent:#b8860b;--accent2:#c9a227;--card:#ffffff;--cream:#f3ecd9}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif;
color:var(--ink);background:var(--bg);line-height:1.65;font-size:16.5px}
.wrap{max-width:1020px;margin:0 auto;padding:0 24px}
a{color:var(--accent);text-decoration:none}
a:hover{text-decoration:underline}
h1,h2,h3{font-weight:700;letter-spacing:-.015em}
h2.sec{font-size:30px;margin-bottom:10px}
.sec-sub{color:var(--muted);max-width:640px;margin-bottom:36px}
header.top{background:var(--dark);color:#fff}
.top .wrap{display:flex;align-items:center;justify-content:space-between;height:72px}
.brand{display:flex;align-items:center;gap:12px;font-weight:700;font-size:16px;color:#e9d9a8}
.brand img{height:44px;width:auto;display:block}
.topnav{display:flex;gap:22px;font-size:14px}
.topnav a{color:#cbbf9d}
.topnav a:hover{color:#fff;text-decoration:none}
details{background:var(--panel,#161006);border:1px solid rgba(201,162,39,.25);border-radius:10px;
margin-bottom:12px;max-width:820px}
summary{cursor:pointer;padding:16px 20px;font-weight:600;font-size:15.5px;color:#e9d9a8;list-style:none;
position:relative;padding-right:40px}
summary::-webkit-details-marker{display:none}
summary:after{content:'+';position:absolute;right:18px;top:50%;transform:translateY(-50%);
font-size:20px;color:var(--accent2)}
details[open] summary:after{content:'−'}
details[open] summary{border-bottom:1px solid rgba(201,162,39,.2)}
details p{padding:14px 20px 18px;color:#d8cfae;font-size:14.5px;line-height:1.65}
.hero{background:var(--dark);color:#fff;padding:84px 0 90px;
background-image:radial-gradient(900px 420px at 85% -10%,rgba(201,162,39,.28),transparent),
radial-gradient(700px 380px at -5% 110%,rgba(184,134,11,.18),transparent)}
.hero .kicker{display:inline-block;font-size:12.5px;letter-spacing:.14em;text-transform:uppercase;
color:#e9d9a8;border:1px solid rgba(233,217,168,.4);padding:5px 12px;border-radius:99px;margin-bottom:22px}
.hero h1{font-size:44px;line-height:1.15;max-width:720px;margin-bottom:18px}
.hero h1 em{font-style:normal;color:var(--accent2)}
.hero p.lead{color:#d8cfae;max-width:640px;font-size:18px;margin-bottom:30px}
.cta-row{display:flex;gap:14px;flex-wrap:wrap}
.btn{display:inline-block;padding:12px 24px;border-radius:8px;font-weight:600;font-size:15px}
.btn:hover{text-decoration:none}
.btn.p{background:var(--accent);color:#fff}
.btn.p:hover{background:#9a7109}
.btn.g{border:1px solid rgba(233,217,168,.45);color:#e9d9a8}
.btn.g:hover{border-color:#fff}
section{padding:72px 0}
section.alt{background:var(--cream);border-block:1px solid var(--line)}
.grid{display:grid;gap:18px}
.g2{grid-template-columns:repeat(auto-fit,minmax(280px,1fr))}
.g3{grid-template-columns:repeat(auto-fit,minmax(250px,1fr))}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:26px}
.card h3{font-size:17.5px;margin-bottom:8px}
.card p{color:var(--muted);font-size:14.5px}
.card .tag{display:inline-block;font-size:11px;letter-spacing:.1em;text-transform:uppercase;
color:var(--accent);font-weight:700;margin-bottom:10px}
.agent-card{border-top:3px solid var(--accent)}
.agent-card .head{display:flex;align-items:center;gap:12px;margin-bottom:8px}
.agent-card .av{width:44px;height:44px;border-radius:50%;background:#fff;flex:0 0 44px;
padding:3px;border:2.5px solid var(--ring,#b8860b);
box-shadow:0 0 10px 1px var(--ring-soft,rgba(184,134,11,.45))}
.agent-card .av img{width:100%;height:100%;border-radius:50%;display:block}
.agent-card h3{font-size:16.5px}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:16px;margin-top:8px}
.fact{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:18px 20px}
.fact b{display:block;font-size:24px;color:var(--dark)}
.fact span{color:var(--muted);font-size:13.5px}
.about-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:36px;align-items:start}
.about-grid p{color:var(--muted);margin-bottom:14px}
.about-grid h3{margin-bottom:12px;font-size:19px}
ul.checks{list-style:none;margin-top:6px}
ul.checks li{padding-left:26px;position:relative;margin-bottom:10px;color:var(--ink);font-size:15px}
ul.checks li::before{content:"";position:absolute;left:0;top:7px;width:12px;height:12px;
border-radius:3px;background:linear-gradient(135deg,var(--accent),var(--accent2))}
.proj{border-left:3px solid var(--accent2);padding-left:20px;margin-bottom:28px}
.proj .when{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);font-weight:700}
.proj h3{font-size:18px;margin:4px 0 6px}
.proj p{color:var(--muted);font-size:15px}
.proj .pl{margin:6px 0}
.proj .pl b{color:var(--ink)}
.proj a{font-weight:600}
section.contact{background:var(--dark);color:#fff;text-align:center}
.contact h2{color:#e9d9a8}
.contact p.sub{color:#cfc39d;max-width:560px;margin:10px auto 30px}
.contact .row{display:flex;gap:14px;justify-content:center;flex-wrap:wrap}
footer{background:#0f0b04;color:#8d8265;padding:26px 0;font-size:13.5px}
footer .wrap{display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px}
footer a{color:#cbbf9d}
@media(max-width:640px){.hero h1{font-size:32px}h2.sec{font-size:25px}
.top .wrap{flex-wrap:wrap;height:auto;padding-top:12px;padding-bottom:12px}
.topnav{display:flex;flex-basis:100%;order:3;gap:16px;flex-wrap:wrap;padding-top:8px;justify-content:center}
.proj{padding-left:14px}.card{padding:20px}}
a:focus-visible,summary:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
"""

PAGE = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI Agents &amp; Digital Solutions in Cebu | RM Que</title>
<meta name="description" content="Explore RM Que's AI, solar, and web projects for Philippine businesses. Agree scope, approval rules, human handoffs, and support directly with Rogelio.">
<meta property="og:title" content="AI Agents &amp; Digital Solutions in Cebu | RM Que">
<meta property="og:description" content="Explore RM Que's AI, solar, and web projects for Philippine businesses. Agree scope, approval rules, human handoffs, and support directly with Rogelio.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://portfolio.rmqueonlinebusiness.com/">
<meta property="og:site_name" content="RM Que Online Business">
<meta property="og:image" content="https://portfolio.rmqueonlinebusiness.com/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://portfolio.rmqueonlinebusiness.com/og.jpg">
<meta name="twitter:title" content="AI Agents &amp; Digital Solutions in Cebu | RM Que">
<meta name="twitter:description" content="Explore RM Que's AI, solar, and web projects for Philippine businesses. Agree scope, approval rules, human handoffs, and support directly with Rogelio.">
<link rel="canonical" href="https://portfolio.rmqueonlinebusiness.com/">
<style>{CSS}</style>
</head>
<body>

<header class="top"><div class="wrap">
  <span class="brand"><img src="rmque-logo.png" alt="RM Que Online Business logo">RM Que Online Business</span>
  <nav class="topnav">
    <a href="#about">About</a>
    <a href="#work">What we build</a>
    <a href="#agents">AI Agents</a>
    <a href="#projects">Track record</a>
    <a href="#how">How we work</a>
    <a href="#faq">FAQ</a>
    <a href="#contact">Contact</a>
  </nav>
</div></header>

<section class="hero"><div class="wrap">
  <span class="kicker">Digital Solutions · Cebu, Philippines</span>
  <h1>Real systems that work while you sleep — <em>built in Cebu, for Philippine business.</em></h1>
  <p class="lead">RM Que Online Business designs and operates AI agent teams, solar energy solutions
  and web platforms. Not concepts — running systems with real customers, dashboards and human
  oversight behind every one.</p>
  <div class="cta-row">
    <a class="btn p" href="https://t.me/johnny_outbot" rel="noopener">Get an agent recommendation</a>
    <a class="btn g" href="#work">See what we build</a>
  </div>
</div></section>

<section id="about" class="alt"><div class="wrap">
  <h2 class="sec">About the founder</h2>
  <div class="about-grid">
    <div>
      <h3>Rogelio Quevedo — Founder</h3>
      <p>Rogelio runs RM Que Online Business from Liloan, Cebu — a one-person company
      that operates like a full team, because the team includes AI.</p>
      <p>His work spans three lanes: a registered solar energy shop serving Cebu homes and
      businesses, a family of AI agents that answer calls, sell, grade listings and publish
      content around the clock, and the web platforms that tie them together. He also works
      in funnels and affiliate marketing — the kind of builder who makes the pipeline first,
      then fills it.</p>
      <p>Every system he ships follows one rule: <strong>the human stays in charge.</strong>
      AI drafts, humans approve. That principle is built into every dashboard, every bot and
      every workflow.</p>
    </div>
    <div>
      <h3>How we work</h3>
      <ul class="checks">
        <li>Registered business — DTI-registered operation, Cebu-based</li>
        <li>Plain talk — straight pricing, no mystery retainers</li>
        <li>Approval-gated AI — nothing is sent, posted or sold without a human OK</li>
        <li>Local first — Taglish-ready, built for how Philippine business actually runs</li>
        <li>Owner-operated — you deal with the builder, not a ticket queue</li>
      </ul>
      <h3 style="margin-top:22px">Founder-led, start to finish</h3>
      <p>Whoever builds the system owns it — the founder, personally, with no outsourced
      ownership layer. The AI does the drafting and the first pass; the founder is the
      decision-maker and the final approver. Anything that matters — a customer exception,
      a change to a live system, a decision beyond what the AI is allowed to handle on its
      own — reaches a human. That human is the founder.</p>
    </div>
  </div>
  <div class="facts">
    <div class="fact"><b>11</b><span>AI agents built &amp; live</span></div>
    <div class="fact"><b>4</b><span>Public web platforms operated</span></div>
    <div class="fact"><b>24/7</b><span>Agent coverage, human-supervised</span></div>
    <div class="fact"><b>3</b><span>Business lanes: AI · Solar · Web</span></div>
  </div>
</div></section>

<section id="work"><div class="wrap">
  <h2 class="sec">What we build</h2>
  <p class="sec-sub">Three lanes, one builder. Each one is a running system with real users —
  not a case study.</p>
  <div class="grid g3">
    <div class="card"><span class="tag">Lane 01</span>
      <h3>AI Agent Teams</h3>
      <p>A family of trained AI workers — receptionist, salesman, seller copilot, content team —
      each with a job, a memory and a clear handoff to a human. Deployed on Messenger, Telegram,
      WhatsApp and Instagram.</p></div>
    <div class="card"><span class="tag">Lane 02</span>
      <h3>Solar Energy Shop</h3>
      <p>Rico Solar Energy Shop — grid-tie and hybrid solar packages from 3kW to 12kW, with an
      AI quoting agent that sizes systems from a customer's electric bill in one conversation.</p></div>
    <div class="card"><span class="tag">Lane 03</span>
      <h3>Web Platforms &amp; Funnels</h3>
      <p>Static, fast, zero-junk marketing sites, lead-magnet funnels with email capture, and
      internal dashboards — CRM, analytics, approvals — that run the whole operation.</p></div>
  </div>
</div></section>

<section id="agents" class="alt"><div class="wrap">
  <h2 class="sec">The AI agent family</h2>
  <p class="sec-sub">Eleven agents in production. Every one is approval-gated: a human approves
  anything that reaches a customer.</p>
  <div class="grid g3">
    <div class="card agent-card" style="--ring:#f472b6;--ring-soft:rgba(244,114,182,.5)"><div class="head"><span class="av"><img src="agent-avatar.png" alt="Sofia avatar"></span><h3>Sofia — AI Receptionist</h3></div>
      <p>Answers the shop's real phone number 24/7, books appointments, speaks Taglish. Never
      leaves a call unheard.</p></div>
    <div class="card agent-card" style="--ring:#ffd166;--ring-soft:rgba(255,209,102,.5)"><div class="head"><span class="av"><img src="agent-avatar.png" alt="Johnny avatar"></span><h3>Johnny — AI Salesman</h3></div>
      <p>Chats with leads, quotes packages, follows up, feeds the CRM. The closer with a quota.</p></div>
    <div class="card agent-card" style="--ring:#34d399;--ring-soft:rgba(52,211,153,.5)"><div class="head"><span class="av"><img src="agent-avatar.png" alt="Anna avatar"></span><h3>Anna — Seller Copilot</h3></div>
      <p>Grades listings 0–100, catches risky claims, drafts buyer replies for one-tap approval.</p></div>
    <div class="card agent-card" style="--ring:#a78bfa;--ring-soft:rgba(167,139,250,.5)"><div class="head"><span class="av"><img src="agent-avatar.png" alt="Tala avatar"></span><h3>Tala — Content Lead</h3></div>
      <p>Plans and drafts social creatives for Facebook, Instagram and LinkedIn, queued for
      human approval.</p></div>
    <div class="card agent-card" style="--ring:#38bdf8;--ring-soft:rgba(56,189,248,.5)"><div class="head"><span class="av"><img src="agent-avatar.png" alt="Leo avatar"></span><h3>Leo — Reels Studio &amp; IT</h3></div>
      <p>Turns storyboards into rendered video previews with local rendering — no per-video fees.</p></div>
    <div class="card agent-card" style="--ring:#fb923c;--ring-soft:rgba(251,146,60,.5)"><div class="head"><span class="av"><img src="agent-avatar.png" alt="Rico avatar"></span><h3>Rico — Solar Quoting Agent</h3></div>
      <p>Reads a customer's bill, detects their utility, sizes the system and quotes a package —
      with live market knowledge.</p></div>
    <div class="card agent-card" style="--ring:#e9d9a8;--ring-soft:rgba(233,217,168,.55)"><div class="head"><span class="av"><img src="agent-avatar.png" alt="Quebot avatar"></span><h3>Quebot — Chief IT Director</h3></div>
      <p>Runs the hub itself: fleet health, self-healing sites and tunnels, approval-gated IT
      operations and troubleshooting.</p></div>
    <div class="card agent-card" style="--ring:#4ade80;--ring-soft:rgba(74,222,128,.5)"><div class="head"><span class="av"><img src="agent-avatar.png" alt="Mila avatar"></span><h3>Mila — AI Bookkeeper</h3></div>
      <p>Logs sales and expenses in plain Taglish, keeps the books tidy, ready for tax time.</p></div>
    <div class="card agent-card" style="--ring:#60a5fa;--ring-soft:rgba(96,165,250,.5)"><div class="head"><span class="av"><img src="agent-avatar.png" alt="Kargo avatar"></span><h3>Kargo — Logistics &amp; Inventory</h3></div>
      <p>Tracks stocks, deliveries and low-stock warnings so nothing runs out quietly.</p></div>
    <div class="card agent-card" style="--ring:#f87171;--ring-soft:rgba(248,113,113,.5)"><div class="head"><span class="av"><img src="agent-avatar.png" alt="GuroGabay avatar"></span><h3>GuroGabay — Lesson-Prep Partner</h3></div>
      <p>Give a grade, subject and topic, and get a full lesson-plan draft — built for
      Philippine teachers.</p></div>
    <div class="card agent-card" style="--ring:#eab300;--ring-soft:rgba(234,179,0,.5)"><div class="head"><span class="av"><img src="agent-avatar.png" alt="Inday avatar"></span><h3>Inday — Food Concierge</h3></div>
      <p>Finds the best local eats within budget, shares deep links to GrabFood or foodpanda —
      and learns your preferences to suggest new spots you’ll love.</p></div>
  </div>
</div></section>

<section id="projects"><div class="wrap">
  <h2 class="sec">Track record</h2>
  <p class="sec-sub">Selected builds, all currently in production. Each card reads the same
  way: the job, what was built, and what it does today.</p>
  <div class="proj"><span class="when">Production · 2026</span>
    <h3>AI Agent Platform — "the family"</h3>
    <p class="pl"><b>The job:</b> run several AI workers as one supervised operation, not loose bots.</p>
    <p class="pl"><b>What was built:</b> a shared brain with long-term memory, per-agent market knowledge with live web capture, approval-gated sending, autopilot modes with Telegram + email alerts, and a business-intelligence dashboard over the whole operation.</p>
    <p class="pl"><b>What it does now:</b> eleven agents working 24/7 with every outbound message passing a human approval gate.</p>
    <p class="pl"><b>See it:</b> <a href="https://agents.rmqueonlinebusiness.com">the agents site</a> — every agent listed there is a live card.</p></div>
  <div class="proj"><span class="when">Production · 2026</span>
    <h3>Rico Solar Energy Shop — online + AI-quoted</h3>
    <p class="pl"><b>The job:</b> turn solar inquiries into real quotes without a sales rep on duty.</p>
    <p class="pl"><b>What was built:</b> a static marketing site with six solar packages and an AI quoting agent that sizes systems from a customer's electric bill, using current VECO and Meralco rates plus net-metering knowledge for Cebu.</p>
    <p class="pl"><b>What it does now:</b> a customer pastes a bill and gets a sized recommendation in one chat.</p>
    <p class="pl"><b>See it:</b> <a href="https://solar.rmqueonlinebusiness.com">the solar shop site</a>.</p></div>
  <div class="proj"><span class="when">Production · 2026</span>
    <h3>Front Office Tandem — Sofia + Johnny</h3>
    <p class="pl"><b>The job:</b> missed calls and unworked leads quietly cost small businesses their customers.</p>
    <p class="pl"><b>What was built:</b> an AI receptionist that answers the shop's real number 24/7 and hands buyer-intent straight to the AI salesman, into a deal room with pipeline, quotes and follow-ups.</p>
    <p class="pl"><b>What it does now:</b> launched and selling — customers call the number they already know; a human keeps the final word.</p>
    <p class="pl"><b>See it:</b> <a href="https://agents.rmqueonlinebusiness.com/tandem/">the Tandem page</a>.</p></div>
  <div class="proj"><span class="when">Production · 2026</span>
    <h3>Lead Magnet Funnel — free ebook, email capture</h3>
    <p class="pl"><b>The job:</b> turn interested visitors into a list the agents can actually talk to later.</p>
    <p class="pl"><b>What was built:</b> a self-contained funnel serving a branded 10-page PDF ebook that captures emails through a public tunnel, feeding one list shared by the website and the AI salesman.</p>
    <p class="pl"><b>What it does now:</b> every captured email can be worked by Johnny in chat, with the owner's approval.</p>
    <p class="pl"><b>See it:</b> <a href="https://free.rmqueonlinebusiness.com">the free ebook funnel</a>.</p></div>
  <div class="proj"><span class="when">Production · 2026</span>
    <h3>Internal Business Intelligence Center</h3>
    <p class="pl"><b>The job:</b> the owner needed one answer source instead of hunting through every dashboard.</p>
    <p class="pl"><b>What was built:</b> a dashboard covering the sales pipeline, funnel trends, content queue and agent status, with a chat tool that answers questions in plain language.</p>
    <p class="pl"><b>What it does now:</b> the owner asks, "how is the pipeline?" and gets section-by-section numbers, not a guess.</p>
    <p class="pl"><b>Access:</b> internal tool — not public by design. Happy to walk through it live.</p></div>
</div></section>

<section id="how" class="alt"><div class="wrap">
  <h2 class="sec">How we work together</h2>
  <p class="sec-sub">Every project starts with the work you want to improve. We agree what the
  agent may handle, which actions need your approval, and what should happen when a request
  needs a person.</p>
  <div class="grid g3">
    <div class="card"><span class="tag">Step 1</span>
      <h3>Tell us what keeps repeating</h3>
      <p>Describe the task that takes too much time: missed enquiries, slow follow-ups, solar
      quotes, product listings, content, or another routine process. One message is enough to
      start the conversation.</p></div>
    <div class="card"><span class="tag">Step 2</span>
      <h3>Set the workflow and its boundaries</h3>
      <p>We map how the task works today, then define what the agent may do automatically,
      which actions must wait for human approval, and when a request should be handed to a
      person. These rules can differ by action, channel, and agent.</p></div>
    <div class="card"><span class="tag">Step 3</span>
      <h3>Agree on scope before work begins</h3>
      <p>We confirm the features, integrations, approval points, escalation route, support
      arrangements, price, and timeline for the project. The agent follows the agreed
      configuration; changes to that configuration are discussed with you.</p></div>
  </div>
</div></section>

<section id="faq"><div class="wrap">
  <h2 class="sec">FAQ — approvals, scope and support</h2>
  <p class="sec-sub">Straight answers about how agents are configured, who approves what, and
  what support looks like after launch.</p>
  <details>
    <summary>Do I have to approve every message the agent sends?</summary>
    <p>Not by default. Approval rules are set for each workflow. Routine tasks may run
    automatically, while selected customer-facing messages or sensitive actions can be
    configured to wait for your approval. We agree on those boundaries before the agent
    goes live.</p>
  </details>
  <details>
    <summary>What happens when an action needs my approval?</summary>
    <p>The agent prepares the draft or proposed action and waits for an authorized person to
    review it through the agreed workflow. It does not send or complete that gated action
    until it receives approval.</p>
  </details>
  <details>
    <summary>Who can approve an action?</summary>
    <p>You identify the people who may approve actions as part of the project setup. The
    approval process and access rules depend on the systems and channels used for that
    workflow.</p>
  </details>
  <details>
    <summary>What happens when the agent is unsure or a request is outside its scope?</summary>
    <p>The response depends on the workflow we agree. The agent may ask for clarification,
    pause the action, or route the request to a human. It should not guess or take an action
    that falls outside its configured permissions.</p>
  </details>
  <details>
    <summary>Can I choose what the agent handles automatically?</summary>
    <p>Yes. During setup, we define which routine tasks can run automatically and which
    actions require review or a human handoff. The available controls depend on the agent,
    connected systems, and the action involved.</p>
  </details>
  <details>
    <summary>Does every agent use the same approval process?</summary>
    <p>No. Approval and escalation rules can differ by agent, channel, and action. We
    document the rules for your workflow before launch.</p>
  </details>
  <details>
    <summary>What support do I get after launch?</summary>
    <p>The support scope, contact method, and escalation arrangements are agreed for each
    project. Human escalation for an agent workflow is separate from a promise of 24/7
    human support.</p>
  </details>
</div></section>

<section id="contact" class="contact"><div class="wrap">
  <h2 class="sec">Let's build yours</h2>
  <p class="sub">Whether it's an AI agent for your shop, a solar quote, or a web platform that
  runs your business — the conversation starts with a message.</p>
  <div class="row">
    <a class="btn p" href="https://t.me/johnny_outbot" rel="noopener">Get an agent recommendation</a>
    <a class="btn g" href="https://m.me/RMQueOurBusiness" rel="noopener">💬 Messenger — chat with us</a>
    <a class="btn g" href="https://wa.me/639090801236" rel="noopener">WhatsApp — chat with the team</a>
    <a class="btn g" href="https://www.linkedin.com/in/rogelioquevedom/" rel="noopener">LinkedIn — Rogelio Quevedo</a>
  </div>
  <p style="margin-top:26px;color:#cfc39d;font-size:14.5px">📍 Villa Lara Subdivision, Jubay, Liloan, Cebu</p>
  <p style="margin-top:22px"><a href="https://agents.rmqueonlinebusiness.com">See the AI agents →</a></p>
</div></section>

<footer><div class="wrap">
  <span>© 2026 RM Que Online Business · Villa Lara Subdivision, Jubay, Liloan, Cebu</span>
  <span><a href="https://solar.rmqueonlinebusiness.com">Solar</a> ·
  <a href="https://agents.rmqueonlinebusiness.com">AI Agents</a> ·
  <a href="https://agents.rmqueonlinebusiness.com/privacy/">Privacy</a></span>
</div></footer>

</body>
</html>
"""

(PUBLIC / "index.html").write_text(PAGE)
print(f"wrote {PUBLIC/'index.html'} ({len(PAGE):,} bytes)")
