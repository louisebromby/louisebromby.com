import sys, pathlib
OUT = pathlib.Path(sys.argv[1])
LINKEDIN = "https://www.linkedin.com/in/louise-bromby-49b1b026/"

SQUIGGLE = '''<svg class="squiggle" style="{style}" viewBox="0 0 600 300" fill="none" aria-hidden="true"><path d="M10 220 C 110 40, 220 40, 300 150 S 470 280, 560 90" stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>{arrow}</svg>'''
ARROW = '<path d="M520 92 L562 86 L556 128" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def squiggle(style, color="var(--blue)", w=10, arrow=True):
    return SQUIGGLE.format(style=style, color=color, w=w, arrow=ARROW.format(color=color, w=w) if arrow else "")
def circle(style, color="#23b87a"):
    return f'<svg class="marker" style="{style}" width="44" height="44" viewBox="0 0 44 44" aria-hidden="true"><circle cx="22" cy="22" r="15" fill="none" stroke="{color}" stroke-width="7"/></svg>'
def cross(style, color="var(--orange)"):
    return f'<svg class="marker" style="{style}" width="40" height="40" viewBox="0 0 40 40" aria-hidden="true"><path d="M8 8 L32 32 M32 8 L8 32" stroke="{color}" stroke-width="7" stroke-linecap="round"/></svg>'
CHEVRON = '<svg class="chevron" viewBox="0 0 80 80" fill="none" aria-hidden="true"><path d="M28 14 L52 38 L28 62" stroke="var(--blue)" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg>'

NAV = [("index.html", "Home"), ("services.html", "Services"), ("work.html", "Work"), ("about.html", "About")]

def page(fname, title, desc, body):
    nav = "".join(f'<a href="/{"" if f=="index.html" else f.replace(".html","")}"{" aria-current=\"page\"" if f==fname else ""}>{n}</a>' for f, n in NAV)
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://louisebromby.com/images/louise-portrait.webp">
<meta property="og:type" content="website">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,700;1,9..40,400&family=Josefin+Sans:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="logo" href="/" aria-label="Louise Bromby, home"><span>Louise</span><span>Bromby</span></a>
    <nav class="nav" aria-label="Main">{nav}<a class="btn btn-primary" href="/contact">Let's talk</a></nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <span>&copy; 2026 Louise Bromby. Learning Experience Designer and Strategist.</span>
    <span><a href="{LINKEDIN}" rel="noopener" target="_blank">LinkedIn</a> &middot; <a href="/contact">Contact</a></span>
  </div>
</footer>
</body>
</html>
'''

CTA = f'''<section class="cta band-orchid">
  {circle("left:8%;top:22%")}{cross("right:10%;bottom:20%", "var(--ink)")}
  <div class="wrap">
    <h2>Got a team that needs to grow through change? Let's talk.</h2>
    <p class="lead">Don't let uncertainties hang in the balance. Let's create, innovate and move your people in the right direction.</p>
    <div class="actions">
      <a class="btn btn-primary" href="/contact">Send me a message</a>
      <a class="btn btn-ghost" href="{LINKEDIN}" rel="noopener" target="_blank">Connect on LinkedIn</a>
    </div>
  </div>
</section>'''

home = f'''<section class="hero">
  {squiggle("left:-6%;bottom:-2rem;width:60%;opacity:.25", "var(--orchid)", 26, False)}
  {circle("right:4%;top:6%")}{cross("left:48%;top:2%")}
  <div class="wrap">
    <div>
      <span class="kicker">Learning Experience Designer and Strategist</span>
      <h1>Learning that doesn't make people stop work to grow.</h1>
      <p class="lead">I'm Louise Bromby. I partner with organisations to build the human skills their people need through change, from leadership and AI fluency to innovation and wellbeing.</p>
      <p class="taglines">Coaching Daring Optimists. Developing Progressive Partners. Empowering Playful Changemakers.</p>
      <div class="actions">
        <a class="btn btn-primary" href="/contact">Let's talk</a>
        <a class="btn btn-ghost" href="/work">See my work</a>
      </div>
    </div>
    <div class="portrait">{CHEVRON}<img src="/images/louise-portrait.webp" alt="Louise Bromby smiling" width="900" height="960"></div>
  </div>
</section>

<section class="band band-white">
  <div class="wrap">
    <span class="kicker">Proof, not promises</span>
    <h2>High-impact learning, at global scale.</h2>
    <div class="proof">
      <div><strong>4,000</strong><p>senior employees trained in AI across APAC, EMEA and North America, launched in two months.</p></div>
      <div><strong>11</strong><p>languages for a Gen Z mental health learning campaign for a global beauty brand.</p></div>
      <div><strong>300%+</strong><p>rise in apprenticeship applications from a one-night recruitment event for an ad agency.</p></div>
      <div><strong>12 yrs</strong><p>in professional learning, with projects that have won BAFTAs and Guinness World Records.</p></div>
    </div>
  </div>
</section>

<section class="band">
  {squiggle("right:-6%;bottom:-3rem;width:30%", "var(--blue)", 9)}
  <div class="wrap">
    <span class="kicker">What I do</span>
    <h2>We're not in school.</h2>
    <p class="lead">I create experiences that don't expect you to stop everything you're doing to learn. Andragogy is about unblocking obstacles, helping you find the path forward, and leaving a legacy of chronic curiosity.</p>
    <div class="tags">
      <span class="tag">Solution Hackathons</span><span class="tag">In-Person Workshops</span><span class="tag">Virtual Training</span>
      <span class="tag">eLearning Design</span><span class="tag">1:1 Coaching</span><span class="tag">On-the-Job Aids</span>
    </div>
    <div class="actions"><a class="btn btn-ghost" href="/services">Explore services</a></div>
  </div>
</section>
{CTA}'''

SPECS = [
  ("Leadership during change", "High C-suite turnover, weak succession planning, and leaders who must drive digital transformation while managing risk.",
   ["Leading with AI fluency, turning AI adoption into commercial strategy", "The adaptive executive mindset for decisions under disruption", "Driving a hybrid performance culture across teams and generations", "Stakeholder influence and narrative for boards and investors"]),
  ("Innovation", "Stagnant processes and no repeatable way to turn new ideas into results.",
   ["Cross-functional ideation sprints that break down silos", "Design thinking for business model reinvention", "A failing-forward culture built on psychological safety", "Lean and sustainable innovation aligned with ESG goals"]),
  ("Essential professional skills", "Skills shortages in the human abilities AI can't replace, and weak collaboration in hybrid teams.",
   ["Navigating change and unlearning", "Critical thinking and judgement in the AI era", "Ethical and inclusive communication", "Influence without authority"]),
  ("Change management and intrapreneurialism", "Low initiative, slow processes, and high-potential people not driving change.",
   ["An ownership and P&amp;L mindset for every function", "Autonomy and accountability without top-down bottlenecks", "Grit, resilience and opportunity spotting"]),
  ("Wellbeing and nurture", "Burnout, low engagement and too little resilience under constant change.",
   ["Stress management for high-impact roles", "Resilience and managing cognitive load", "The manager as wellbeing coach", "Building psychological safety"]),
  ("Digital skills", "A growing digital skills gap and slow adoption of new technology.",
   ["AI literacy and prompt engineering for every role", "Data-driven storytelling", "The human side of digital transformation", "Automation with low-code and no-code tools"]),
]
cards = "".join(f'''<article class="card"><span class="label">{i+1:02d}</span><h3>{t}</h3><p class="problem"><b>Problem solved:</b> {p}</p><ul>{"".join(f"<li>{x}</li>" for x in xs)}</ul></article>''' for i, (t, p, xs) in enumerate(SPECS))
services = f'''<section class="page-head">
  {squiggle("right:-6%;bottom:-3rem;width:30%", "var(--blue)", 9)}{circle("left:52%;bottom:10%")}
  <div class="wrap">
    <span class="kicker">Services</span>
    <h1>Six areas where I make the biggest difference.</h1>
    <p class="lead">Every programme is built around your business problem, then delivered in the formats that fit how your people actually work.</p>
  </div>
</section>
<section class="band band-orchid">
  <div class="wrap">
    <span class="kicker">Topic specialisms</span>
    <h2>What I can help with</h2>
    <div class="cards">{cards}</div>
  </div>
</section>
<section class="band">
  <div class="wrap">
    <span class="kicker">Formats</span>
    <h2>How it's delivered</h2>
    <p class="lead">From a two-day hackathon to a global virtual training series, I mix formats so learning fits into the working day.</p>
    <div class="tags">
      <span class="tag">Solution Hackathons</span><span class="tag">In-Person Workshops</span><span class="tag">Virtual Training</span>
      <span class="tag">eLearning Design</span><span class="tag">1:1 Coaching</span><span class="tag">On-the-Job Aids</span><span class="tag">Learning Needs Analysis</span><span class="tag">Programme Strategy</span>
    </div>
  </div>
</section>
{CTA}'''

CASES = [
  ("Global tech giant", "Your L&amp;D Companion",
   "Global roll-out of the client's internal review system, through structured communication, training and support so it landed smoothly and consistently worldwide.",
   "Roll out the process, explain each stage across all global markets, and empower managers and individual contributors to do their part at key review milestones. The content had to be inspiring, clear and actionable.",
   ["<b>Global internal comms assets</b>, including the client's own quick-read internal comms format", "<b>A global virtual training series</b> on giving effective feedback, localised for EMEA, APAC, North America and LatAm", "<b>Short-form videos</b> on best practice and watch-outs for difficult performance conversations", "<b>A point-of-need toolkit</b> of job aids for managers"], None),
  ("Fashion e-retailer", "Your AI Strategic Facilitator",
   "After major structural change, a strategic review to build AI into data, marketing and brand practice.",
   "A newly appointed CMO needed quick efficiency gains and deeper, actionable insight for the 12-month marketing cycle, including choosing and adopting the right AI tools.",
   ["<b>A three-day combined consultancy and training experience</b>", "<b>A cross-functional ideation sprint</b> around the central challenge", "<b>Skills gap analysis, stakeholder mapping and priority scenario planning</b>", "<b>AI fluency training across the business</b> to build manager advocacy for new tools and workflows"], None),
  ("High street drug store", "Your Innovation Practitioner",
   "After a large process change, reconnecting teams, aligning departments, and planning smarter digital approaches.",
   "Large-scale change in frontline staffing, challenges in the digital offer to customers, and disconnect across the business after returning to office-based working.",
   ["<b>A two-day combined consultancy and training experience</b>", "<b>A cross-functional ideation sprint</b> to break down silos", "<b>Skills gap analysis, stakeholder mapping and priority scenario planning</b>", "<b>AI fluency training</b> for managers and the workflows to embed"], None),
  ("Ad agency", "Your Emerging Talent Engager",
   "Employer branding wasn't reaching fresh talent, so we created an exclusive event to champion advertising as a career for prospective apprentices.",
   "The apprenticeship programme had very low engagement, applications were slow, and employer branding was failing to attract diverse talent.",
   ["<b>User insight analysis</b> through three sessions with the target audience", "<b>YOUnite</b>, an exclusive one-night recruitment event that lifted employer branding and reconnected departments to their purpose"], "Apprenticeship applications up more than 300%"),
]
case_html = "".join(f'''<article class="case">
  <div><span class="client">{c}</span><h2>{t}</h2><p>{s}</p>{f'<span class="result">{r}</span>' if r else ''}</div>
  <div><h3>The challenge</h3><p>{ch}</p><h3>What I delivered</h3><ul>{"".join(f"<li>{x}</li>" for x in xs)}</ul></div>
</article>''' for c, t, s, ch, xs, r in CASES)
work = f'''<section class="page-head">
  {squiggle("right:-6%;bottom:-3rem;width:30%", "var(--orchid)", 12)}{cross("left:55%;bottom:14%")}
  <div class="wrap">
    <span class="kicker">Work</span>
    <h1>Some of my previous work.</h1>
    <p class="lead">Client names are kept confidential. Each project started with a real business problem and ended with people working differently.</p>
  </div>
</section>
<section class="band band-white"><div class="wrap">{case_html}</div></section>
{CTA}'''

BEAMS = [("B", "Behaviour", "Personal, observable actions and new habits in daily work."),
         ("E", "Execution", "Implementing systems and processes, with real follow-through."),
         ("A", "Attitude", "A new outward orientation and emotional response to work and colleagues."),
         ("M", "Mindset", "Challenging assumptions, thinking critically, and expanding perspectives."),
         ("S", "Skillset", "Proficiency in new technical, conceptual and interpersonal abilities.")]
beams = "".join(f"<div><b>{l}</b><h3>{t}</h3><p>{d}</p></div>" for l, t, d in BEAMS)
about = f'''<section class="page-head">
  {squiggle("left:-4%;bottom:-1rem;width:50%;opacity:.3", "var(--orchid)", 24, False)}
  <div class="wrap split">
    <div>
      <span class="kicker">About</span>
      <h1>I have a squiggly career, and it's my superpower.</h1>
      <p class="lead">I don't just train. I architect human-centred solutions that unlock your adaptable future workforce.</p>
      <p>I've worked in theatre, marketing agencies, live events including VR space design, and TV production, and I've run my own business. That mix sits behind 12 years in professional learning, specialising in lifelong, multidisciplinary adult learning.</p>
      <p>My projects have won BAFTAs and Guinness World Records, and taken my training to the House of Commons, prisons, and the C-suites of global banks.</p>
    </div>
    <div class="portrait">{CHEVRON}<img src="/images/louise-about.webp" alt="Louise Bromby laughing outdoors" width="900" height="960" loading="lazy"></div>
  </div>
</section>
<section class="band band-white">
  <div class="wrap">
    <span class="kicker">How I work</span>
    <h2>The BEAMS learning framework</h2>
    <p class="lead">Drawing on proven learning design principles such as Bloom's Taxonomy and Kolb's Learning Cycle, every experience I design builds in these five outcomes.</p>
    <div class="beams">{beams}</div>
  </div>
</section>
<section class="band">
  {circle("right:6%;top:12%")}
  <div class="wrap">
    <span class="kicker">Recent roles</span>
    <h2>Where I've been lately</h2>
    <ul class="timeline">
      <li><b>Global Learning and Development Lead, Too Good To Go</b>Global leadership programmes, sales and early careers development, and an LMS migration.</li>
      <li><b>Director, Learning Strategy, Jellyfish Training</b>AI training for 4,000 senior employees worldwide, Manager Academy programmes across four regions, and a Gen Z mental health campaign in 11 languages.</li>
    </ul>
  </div>
</section>
{CTA}'''

contact = f'''<section class="page-head">
  {squiggle("right:-6%;bottom:-3rem;width:30%", "var(--blue)", 9)}{circle("left:60%;bottom:8%")}
  <div class="wrap">
    <span class="kicker">Contact</span>
    <h1>Let's build something your people will actually want to learn from.</h1>
    <p class="lead">Tell me a little about your team and what's changing. I'll get back to you within two working days.</p>
  </div>
</section>
<section class="band band-white">
  <div class="wrap split" style="align-items:start">
    <form id="contact-form" action="https://api.web3forms.com/submit" method="POST">
      <input type="hidden" name="access_key" value="56883b3b-dbaf-4838-998a-ce8b69a1c2d1">
      <input type="hidden" name="subject" value="New enquiry from louisebromby.com">
      <input type="hidden" name="from_name" value="louisebromby.com">
      <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off">
      <div><label for="name">Your name</label><input id="name" name="name" required autocomplete="name"></div>
      <div><label for="email">Email</label><input id="email" name="email" type="email" required autocomplete="email"></div>
      <div><label for="organisation">Organisation</label><input id="organisation" name="organisation" autocomplete="organization"></div>
      <div><label for="message">How can I help?</label><textarea id="message" name="message" required></textarea></div>
      <div><button class="btn btn-primary" type="submit">Send message</button></div>
      <p id="form-status" role="status" aria-live="polite"></p>
    </form>
    <div>
      <h2>Prefer LinkedIn?</h2>
      <p class="lead">Connect with me and send a message there instead.</p>
      <div class="actions"><a class="btn btn-ghost" href="{LINKEDIN}" rel="noopener" target="_blank">Connect on LinkedIn</a></div>
    </div>
  </div>
</section>
<script>
document.getElementById('contact-form').addEventListener('submit', async (e) => {{
  e.preventDefault();
  const form = e.target, status = document.getElementById('form-status');
  status.textContent = 'Sending...';
  try {{
    const res = await fetch(form.action, {{ method: 'POST', headers: {{ 'Accept': 'application/json' }}, body: new FormData(form) }});
    const data = await res.json();
    if (data.success) {{ form.reset(); status.textContent = "Thanks! Your message is on its way, and I'll be in touch soon."; }}
    else {{ status.textContent = 'Sorry, something went wrong. Please try again or reach me on LinkedIn.'; }}
  }} catch (err) {{ status.textContent = 'Sorry, something went wrong. Please try again or reach me on LinkedIn.'; }}
}});
</script>'''

PAGES = [
  ("index.html", "Louise Bromby | Learning Experience Designer and Strategist", "Louise Bromby designs human-centred learning experiences and leadership programmes that help organisations grow their people through change.", home),
  ("services.html", "Services | Louise Bromby", "Leadership, innovation, professional skills, change, wellbeing and digital skills programmes, delivered as hackathons, workshops, virtual training, eLearning and coaching.", services),
  ("work.html", "Work | Louise Bromby", "Case studies from learning programmes for a global tech giant, a fashion e-retailer, a high street drug store and an ad agency.", work),
  ("about.html", "About | Louise Bromby", "From theatre and TV to global L&amp;D leadership: Louise Bromby's squiggly career and the BEAMS learning framework.", about),
  ("contact.html", "Contact | Louise Bromby", "Get in touch with Louise Bromby about learning and development consulting or freelance projects.", contact),
]
for f, t, d, b in PAGES:
    (OUT / f).write_text(page(f, t, d, b))
(OUT / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#d36bcb"/><path d="M24 16 L40 32 L24 48" stroke="#1a1a1a" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')
(OUT / "robots.txt").write_text("User-agent: *\nAllow: /\n")
print("ok")
