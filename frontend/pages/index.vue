<script setup lang="ts">
const { user } = useAuth()
const steps = [
  ['01', 'Post a gig', 'Clients describe the work, skills needed, and budget.'],
  ['02', 'Find your match', 'Student freelancers send proposals and showcase their skills.'],
  ['03', 'Work with confidence', 'Payments are held securely while work is in progress.'],
  ['04', 'Approve & get paid', 'Review the delivery and complete the project.'],
]
const categories = [
  { icon: '✦', name: 'Creative & Design', detail: 'Graphic design, branding, layouts' },
  { icon: '⌘', name: 'Web & Technology', detail: 'Websites, development, data entry' },
  { icon: '✎', name: 'Writing & Content', detail: 'Articles, editing, social media' },
  { icon: '◎', name: 'Tutoring & Support', detail: 'Academic help, research, virtual assistance' },
]
</script>

<template>
  <div class="home-page">
    <section class="home-hero">
      <div class="hero-copy">
        <div class="hero-eyebrow"><span class="hero-eyebrow-dot" /> THE STUDENT TALENT MARKETPLACE</div>
        <h1>Find your next gig.<br />Or hire <em>top student talent.</em></h1>
        <p>Connect, collaborate, and grow. Turn your skills into opportunities or find the right student talent to bring your next idea to life.</p>
        <div class="hero-actions">
          <Button as-child class="hero-primary"><NuxtLink to="/gigs">Explore gigs <span>↗</span></NuxtLink></Button>
          <Button v-if="!user" variant="outline" as-child class="hero-secondary"><NuxtLink to="/login">Join GigSync</NuxtLink></Button>
          <Button v-else variant="outline" as-child class="hero-secondary"><NuxtLink to="/dashboard">Go to dashboard</NuxtLink></Button>
        </div>
        <div class="hero-trust"><div class="trust-avatars"><span>J</span><span>M</span><span>A</span><span>+</span></div><span>Made for ambitious student freelancers</span></div>
      </div>
      <div class="hero-art" aria-label="GigSync student talent illustration">
        <div class="hero-orbit orbit-one" /><div class="hero-orbit orbit-two" />
        <div class="hero-glow" />
        <div class="hero-abstract-card card-back"><span>CREATIVE MINDS</span><b>Ideas into impact.</b><i>✳</i></div>
        <div class="hero-abstract-card card-front"><div class="mini-window"><span /><span /><span /></div><div class="mini-avatar">✦</div><strong>Your next opportunity<br />starts here.</strong><small>GIGSYNC · STUDENT TALENT</small></div>
        <div class="floating-note note-top"><span>↗</span><div><b>New opportunity</b><small>Design project · ₱2,500</small></div></div>
        <div class="floating-note note-bottom"><span>★</span><div><b>Skills that stand out</b><small>Build your portfolio</small></div></div>
        <div class="hero-spark spark-one">✦</div><div class="hero-spark spark-two">✧</div>
      </div>
    </section>

    <section class="home-stats" aria-label="Marketplace highlights">
      <div><strong>Student-first</strong><span>Opportunities built around campus talent</span></div>
      <div><strong>Skill-powered</strong><span>Showcase what you do best</span></div>
      <div><strong>Secure workflow</strong><span>Clear steps from proposal to payout</span></div>
      <div><strong>One community</strong><span>Connect, collaborate, and grow</span></div>
    </section>

    <section class="home-section">
      <div class="section-heading"><div><span class="section-kicker">FIND YOUR SPACE</span><h2>Opportunities for every skill.</h2></div><NuxtLink to="/gigs" class="section-link">Browse all gigs <span>→</span></NuxtLink></div>
      <div class="category-grid">
        <NuxtLink v-for="(category, index) in categories" :key="category.name" to="/gigs" class="category-card">
          <span class="category-icon" :class="`category-${index + 1}`">{{ category.icon }}</span><strong>{{ category.name }}</strong><small>{{ category.detail }}</small><span class="category-arrow">↗</span>
        </NuxtLink>
      </div>
    </section>

    <section class="home-process">
      <div class="section-heading"><div><span class="section-kicker">HOW GIGSYNC WORKS</span><h2>From first hello to final delivery.</h2></div><p>A simple, transparent process that helps clients and student freelancers work better together.</p></div>
      <div class="process-grid"><article v-for="step in steps" :key="step[0]" class="process-card"><span>{{ step[0] }}</span><h3>{{ step[1] }}</h3><p>{{ step[2] }}</p></article></div>
    </section>
    <section class="home-cta"><div><span class="section-kicker">YOUR NEXT CHAPTER STARTS HERE</span><h2>Ready to make your skills count?</h2><p>Discover projects, meet talented students, and make great work happen.</p></div><Button as-child class="hero-primary"><NuxtLink to="/gigs">Explore opportunities <span>↗</span></NuxtLink></Button></section>
  </div>
</template>

<style scoped>
.home-page { display:grid; gap:34px; }
.home-hero { position:relative; display:grid; grid-template-columns:1.04fr .96fr; min-height:390px; overflow:hidden; border:1px solid color-mix(in srgb,var(--border) 70%,transparent); border-radius:22px; background:linear-gradient(115deg,#541328 0%,#741d37 54%,#31131f 100%); color:#fff8f1; box-shadow:0 18px 48px rgb(70 17 36 / 16%); }
.hero-copy { position:relative; z-index:2; align-self:center; padding:46px 10px 44px 46px; }
.hero-eyebrow,.section-kicker { display:flex; align-items:center; gap:9px; color:#e4c58e; font-size:9px; font-weight:800; letter-spacing:.17em; }
.hero-eyebrow-dot { width:7px;height:7px;border-radius:50%;background:#e5b84f;box-shadow:0 0 0 4px rgb(229 184 79 / 15%); }
.hero-copy h1 { margin:20px 0 13px; color:#fffaf4; font-size:clamp(32px,4.2vw,53px); font-weight:800; line-height:1.08; letter-spacing:-.055em; }
.hero-copy h1 em { color:#e7bd64; font-style:normal; }
.hero-copy p { max-width:440px; color:#ead7d8; font-size:13px; line-height:1.8; }
.hero-actions { display:flex; flex-wrap:wrap; gap:10px; margin-top:23px; }
.hero-primary { border:0!important; border-radius:9px!important; background:#e2b451!important; color:#321b1d!important; font-size:12px!important; font-weight:800!important; box-shadow:0 7px 20px rgb(0 0 0 / 15%); }
.hero-primary:hover { background:#f0c96e!important; }
.hero-primary a { display:flex;align-items:center;gap:16px;padding:1px 2px;color:inherit; }
.hero-secondary { border-color:rgb(255 255 255 / 30%)!important;background:rgb(255 255 255 / 7%)!important;color:#fff!important;font-size:12px!important; }
.hero-trust { display:flex;align-items:center;gap:11px;margin-top:30px;color:#dfc6c9;font-size:10px; }
.trust-avatars { display:flex;padding-left:4px; }.trust-avatars span { display:grid;width:24px;height:24px;place-items:center;margin-left:-4px;border:2px solid #641a32;border-radius:50%;background:#e8c9b9;color:#4c1a2a;font-size:9px;font-weight:800; }.trust-avatars span:nth-child(2){background:#d8b46e}.trust-avatars span:nth-child(3){background:#c88d8a}.trust-avatars span:nth-child(4){background:#f7e8d1}
.hero-art { position:relative;min-height:350px;overflow:hidden;background:radial-gradient(ellipse at 56% 48%,rgb(219 163 91 / 24%),transparent 53%); }
.hero-orbit { position:absolute;top:50%;left:52%;width:370px;height:250px;border:1px solid rgb(238 201 133 / 23%);border-radius:50%;transform:translate(-50%,-50%) rotate(-27deg); }.orbit-two{width:430px;height:310px;transform:translate(-50%,-50%) rotate(28deg);border-color:rgb(255 255 255 / 10%)}
.hero-glow { position:absolute;top:12%;left:30%;width:260px;height:260px;border-radius:50%;background:radial-gradient(circle,rgb(219 171 95 / 30%),transparent 70%);filter:blur(10px); }
.hero-abstract-card { position:absolute;display:flex;flex-direction:column;justify-content:space-between;width:210px;height:250px;padding:18px;border:1px solid rgb(255 255 255 / 22%);border-radius:15px;box-shadow:0 24px 55px rgb(0 0 0 / 25%); }
.card-back { top:62px;left:20%;background:linear-gradient(145deg,#d5a65c,#8c3d45);transform:rotate(-12deg);color:#381722; }.card-back span{font-size:8px;font-weight:900;letter-spacing:.16em}.card-back b{font-family:Georgia,serif;font-size:27px;line-height:1.1}.card-back i{align-self:flex-end;font-size:46px;font-style:normal}
.card-front { top:80px;left:43%;background:linear-gradient(155deg,#2b2023,#151314);transform:rotate(8deg);color:#fff5e9}.mini-window{display:flex;gap:4px}.mini-window span{width:6px;height:6px;border-radius:50%;background:#a55c64}.mini-window span:nth-child(2){background:#d9ac58}.mini-window span:nth-child(3){background:#d8c6b8}.mini-avatar{display:grid;width:66px;height:66px;place-items:center;border-radius:20px;background:linear-gradient(140deg,#e6bc6b,#85344a);color:#fff;font-size:33px}.card-front strong{font-size:19px;line-height:1.2}.card-front small{color:#c8a9a7;font-size:7px;letter-spacing:.2em}
.floating-note{position:absolute;z-index:3;display:flex;align-items:center;gap:10px;padding:11px 13px;border:1px solid rgb(255 255 255 / 25%);border-radius:11px;background:rgb(255 248 239 / 94%);color:#43202a;box-shadow:0 12px 30px rgb(0 0 0 / 20%)}.floating-note>span{display:grid;width:30px;height:30px;place-items:center;border-radius:8px;background:#f1e0c3;color:#7a273c;font-weight:900}.floating-note div{display:grid;gap:3px}.floating-note b{font-size:10px}.floating-note small{color:#856e6b;font-size:8px}.note-top{top:38px;right:8%}.note-bottom{right:9%;bottom:38px}.hero-spark{position:absolute;color:#e7bd64}.spark-one{top:16%;right:13%;font-size:23px}.spark-two{bottom:16%;left:12%;font-size:28px}
.home-stats { display:grid;grid-template-columns:repeat(4,1fr);overflow:hidden;border:1px solid var(--border);border-radius:14px;background:var(--card);box-shadow:var(--shadow); }.home-stats div{display:grid;gap:6px;padding:19px 20px;border-right:1px solid var(--border)}.home-stats div:last-child{border:0}.home-stats strong{color:var(--foreground);font-size:13px}.home-stats span{color:var(--muted-foreground);font-size:10px;line-height:1.5}
.home-section,.home-process{display:grid;gap:19px}.section-heading{display:flex;align-items:end;justify-content:space-between;gap:20px}.section-heading h2,.home-cta h2{margin:7px 0 0;color:var(--foreground);font-size:clamp(21px,2.5vw,28px);font-weight:800;letter-spacing:-.045em}.section-kicker{color:#a77c3c;font-size:8px}.section-link{color:var(--primary);font-size:11px;font-weight:800}.section-link span{padding-left:5px}.category-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:13px}.category-card{position:relative;display:grid;gap:8px;min-height:144px;padding:18px;border:1px solid var(--border);border-radius:13px;background:var(--card);color:var(--foreground);box-shadow:var(--shadow);transition:transform .18s,border-color .18s}.category-card:hover{transform:translateY(-3px);border-color:var(--gold)}.category-icon{display:grid;width:35px;height:35px;place-items:center;border-radius:10px;background:#f4e5d8;color:#7b243d;font-size:17px}.category-2{background:#eee5d0;color:#72511f}.category-3{background:#f1e0e5;color:#84344d}.category-4{background:#e8e8d9;color:#52613e}.category-card strong{font-size:12px}.category-card small{color:var(--muted-foreground);font-size:9px;line-height:1.5}.category-arrow{position:absolute;top:17px;right:17px;color:var(--muted-foreground);font-size:13px}
.home-process{padding:25px;border:1px solid var(--border);border-radius:17px;background:var(--surface-soft)}.home-process .section-heading>p{max-width:330px;margin:0;color:var(--muted-foreground);font-size:11px;line-height:1.7}.process-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}.process-card{padding:16px;border:1px solid var(--border);border-radius:11px;background:var(--card)}.process-card>span{color:#b78b44;font-size:10px;font-weight:900;letter-spacing:.1em}.process-card h3{margin:15px 0 6px;color:var(--foreground);font-size:13px}.process-card p{margin:0;color:var(--muted-foreground);font-size:10px;line-height:1.65}
.home-cta{display:flex;align-items:center;justify-content:space-between;gap:20px;padding:25px 28px;border-radius:16px;background:linear-gradient(110deg,#4d1025,#79203d);color:white}.home-cta h2{color:#fff7ef;font-size:22px}.home-cta p{margin:7px 0 0;color:#e5cbd0;font-size:11px}.home-cta .hero-primary{flex-shrink:0}
[data-theme="dark"] .home-stats,[data-theme="dark"] .category-card,[data-theme="dark"] .process-card{background:var(--card)}
[data-theme="dark"] .category-icon{background:#3a2930;color:#f0c76c}
[data-theme="dark"] .category-2{background:#3b3324;color:#f0cd80}
[data-theme="dark"] .category-3{background:#402832;color:#e9a9bb}
[data-theme="dark"] .category-4{background:#303629;color:#c4d19c}
@media(max-width:1000px){.home-hero{grid-template-columns:1fr .8fr}.hero-copy{padding-left:30px}.hero-art{transform:scale(.9);transform-origin:center}.category-grid{grid-template-columns:repeat(2,1fr)}}
@media(max-width:700px){.home-page{gap:23px}.home-hero{grid-template-columns:1fr;min-height:0}.hero-copy{padding:31px 23px 12px}.hero-copy h1{font-size:36px}.hero-art{min-height:270px;transform:none}.card-back{left:17%;top:24px;width:175px;height:210px}.card-front{left:43%;top:37px;width:170px;height:205px}.note-top{top:15px;right:4%}.note-bottom{right:4%;bottom:14px}.home-stats{grid-template-columns:repeat(2,1fr)}.home-stats div:nth-child(2){border-right:0}.home-stats div:nth-child(-n+2){border-bottom:1px solid var(--border)}.category-grid{grid-template-columns:repeat(2,1fr);gap:9px}.category-card{padding:14px;min-height:138px}.home-process{padding:17px}.section-heading{align-items:start}.home-process .section-heading{display:grid}.process-grid{grid-template-columns:repeat(2,1fr)}.home-cta{align-items:flex-start;flex-direction:column;padding:22px}.home-cta h2{font-size:21px}}
@media(max-width:390px){.category-grid,.process-grid{grid-template-columns:1fr}.hero-copy h1{font-size:31px}}
</style>
