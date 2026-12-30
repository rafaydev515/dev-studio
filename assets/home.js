(()=>{
const diff=[["◐","Considered design","Hierarchy and typography built to earn trust in five seconds.",["Design system","Conversion UX"]],
["⚡","Fast on mobile","Light pages that load quickly on phone data, not just office Wi-Fi.",["Performance","Mobile-first"]],
["◈","Prices upfront","Customers see services and prices, then book on WhatsApp in one tap.",["WhatsApp","Booking"]],
["▦","Tested on phones","Checked at 360px and 412px widths before you ever see it.",["QA","Real widths"]],
["✓","Honest claims only","No invented reviews, licences or guarantees. Ever.",["Trust","No fake claims"]],
["♥","Direct care","You talk to the person who built it. Small changes, fast turnaround.",["Support","Updates"]]];
diffcards.innerHTML=diff.slice(0,3).map((d,i)=>`<article class="glass"><span class="num">0${i+1}</span><div class="icon">${d[0]}</div><h3>${d[1]}</h3><p>${d[2]}</p><div class="tags">${d[3].map(t=>`<span>${t}</span>`).join("")}</div></article>`).join("");
const svc=[["WhatsApp Booking Page","AED 199 · €99","Services, prices, photos and a booking form that opens WhatsApp with the order ready."],
["Portfolio Website","AED 199 · €99","Your work, packages and contact in one link for Instagram bio."],
["AI WhatsApp Chatbot","from AED 399 + 99/mo","Answers prices, sends work pictures and checks availability before confirming bookings. Details below."],
["Care Plan","AED 19/mo","Small changes, price updates and monitoring so your site stays current."]];
const faqs=[["How fast is the free preview?","Usually within 48 hours of getting your services, prices and photos."],
["What do you need from me?","Business name, services, prices, area, WhatsApp number and any photos or logo you have."],
["Can I change prices later?","Yes. Small changes are covered in the care plan, or quoted before we start."],
["How do I pay?","Bank transfer after you approve the preview. No payment before you see it."]];
function accordion(el,items,price){el.innerHTML=items.map((s,i)=>`<div class="row${i?'':' open'}"><button aria-expanded="${!i}"><span class="n">0${i+1}</span><h3>${s[0]}</h3>${price?`<span class="price">${s[1]}</span>`:''}<span class="pm">${i?'+':'−'}</span></button><div class="body">${price?s[2]:s[1]}</div></div>`).join("");
el.querySelectorAll(".row button").forEach(b=>b.onclick=()=>{const r=b.parentElement,o=r.classList.contains("open");el.querySelectorAll(".row").forEach(x=>{x.classList.remove("open");x.querySelector(".pm").textContent="+";x.querySelector("button").setAttribute("aria-expanded","false")});if(!o){r.classList.add("open");r.querySelector(".pm").textContent="−";b.setAttribute("aria-expanded","true")}})}
const ai=[["WhatsApp AI Chatbot","from AED 399 + 99/mo","Answers price and service questions from your fixed price list, sends work pictures, and hands over to you whenever a customer asks for a human."],
["Booking Automation","from AED 399 + 99/mo","Checks your live availability before confirming, holds the slot while the customer decides, and sends a reminder before the appointment."],
["Lead Follow-Up Automation","from AED 399 + 99/mo","Follows up once or twice with people who enquired but did not book, then stops. Only contacts who messaged you first — no cold spam."],
["Review Requests","Add-on · quoted","After a completed job, sends one polite message asking for a Google review with your review link. Added to an AI plan."],
["FAQ Auto-Reply","Add-on · quoted","Instant answers to your most-asked questions — opening hours, areas covered, payment methods — using answers you approve."]];
accordion(acc,svc,true);accordion(faqacc,faqs,false);
const imgs=[["assets/step.webp","Step & Style · Live"],["assets/proj-mariyoozz.webp","Mariyoozz · Demo"],["assets/proj-jts.webp","JTS Repair · Demo"],["assets/proj-photography.webp","Photography · Demo"]];
track.innerHTML=[...imgs,...imgs,...imgs].map(([s,label])=>`<figure><img src="${s}" width="800" height="500" loading="lazy" alt="${label} website screenshot"><figcaption>${label}</figcaption></figure>`).join("");
addEventListener("load",()=>setTimeout(()=>loader.classList.add("done"),450));
const io=new IntersectionObserver(e=>e.forEach(x=>x.isIntersecting&&x.target.classList.add("in")),{threshold:.05,rootMargin:"0px 0px -8% 0px"});
document.querySelectorAll(".reveal").forEach(el=>io.observe(el));


// sticky index active
const lis=[...document.querySelectorAll(".index li")],gcs=[...document.querySelectorAll(".glass")];
new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){lis.forEach(l=>l.classList.remove("on"));lis[gcs.indexOf(e.target)]?.classList.add("on")}}),{rootMargin:"-40% 0px -50%"}).observe&&gcs.forEach(g=>new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){lis.forEach(l=>l.classList.remove("on"));lis[gcs.indexOf(e.target)]?.classList.add("on")}}),{rootMargin:"-40% 0px -50%"}).observe(g));
// cursor preview on services
const pv=document.getElementById("preview"),pvi=pv.querySelector("img"),pvImgs=["assets/cafe.webp","assets/proj-photography.webp","assets/booking-phone.webp","assets/booking-phone.webp"];
document.querySelectorAll("#acc .row").forEach((r,i)=>{r.addEventListener("mouseenter",()=>{pvi.src=pvImgs[i];pv.classList.add("show")});r.addEventListener("mouseleave",()=>pv.classList.remove("show"))});
addEventListener("mousemove",e=>{pv.style.left=(e.clientX+24)+"px";pv.style.top=(e.clientY-90)+"px"});
// 3D tilt work cards
document.querySelectorAll(".wcard").forEach(c=>{c.addEventListener("mousemove",e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.transform=`perspective(900px) rotateY(${x*10}deg) rotateX(${-y*8}deg) translateY(-6px)`});c.addEventListener("mouseleave",()=>c.style.transform="")});
// score rings animate
new IntersectionObserver((es,o)=>es.forEach(e=>{if(e.isIntersecting){e.target.style.setProperty("--p",getComputedStyle(e.target).getPropertyValue("--v"));o.unobserve(e.target)}}),{threshold:.5}).observe(document.querySelector(".rings"));
document.querySelectorAll(".ring").forEach(r=>new IntersectionObserver((es,o)=>es.forEach(e=>{if(e.isIntersecting){r.style.setProperty("--p",r.style.getPropertyValue("--v"));o.unobserve(r)}}),{threshold:.5}).observe(r));

// --- comparison fixes: scrollspy, counters, header state, device tabs, reveals, hover accordion
const hdr=document.querySelector("header"),topbtn=document.getElementById("topbtn");
addEventListener("scroll",()=>{hdr.classList.toggle("scrolled",scrollY>40);topbtn.classList.toggle("show",scrollY>700)},{passive:true});
topbtn.onclick=()=>scrollTo({top:0,behavior:"smooth"});
const spy=[...document.querySelectorAll("nav a")];
const secs=["top","why","services","work","faq","start"].map(id=>document.getElementById(id)).filter(Boolean);
new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)spy.forEach(a=>a.classList.toggle("on",a.getAttribute("href")==="#"+e.target.id))}),{rootMargin:"-35% 0px -55%"}).observe&&secs.forEach(s2=>new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)spy.forEach(a=>a.classList.toggle("on",a.getAttribute("href")==="#"+e.target.id))}),{rootMargin:"-35% 0px -55%"}).observe(s2));
// animated counters (48h / 1 / 0 / 2)
document.querySelectorAll(".stats b").forEach(el=>{const raw=el.textContent,m=raw.match(/^(\d+)(.*)$/);if(!m)return;const end=+m[1],suf=m[2];
new IntersectionObserver((es,o)=>es.forEach(e=>{if(!e.isIntersecting)return;o.disconnect();const t0=performance.now();
(function tick(t){const k=Math.min(1,(t-t0)/1100);el.textContent=Math.round(end*(1-Math.pow(1-k,3)))+suf;if(k<1)requestAnimationFrame(tick)})(t0)}),{threshold:.6}).observe(el)});
// reveal everything, staggered
document.querySelectorAll(".glass, .wcard, .row, .polaroids figure, .grid4 > div, .steps li, .ring").forEach((el,i)=>{if(!el.classList.contains("reveal")){el.classList.add("reveal");el.style.setProperty("--d",(i%4)*0.08+"s");io.observe(el)}});
// device tabs
(()=>{const mock=document.getElementById("mock"),img=document.getElementById("mockimg"),label=document.getElementById("devlabel");if(!mock||!img)return;new Image().src=img.dataset.mobile;document.querySelectorAll(".devtabs button").forEach(b=>b.onclick=()=>{const mobile=b.dataset.dev==="mobile";document.querySelectorAll(".devtabs button").forEach(x=>{x.classList.toggle("on",x===b);x.setAttribute("aria-pressed",x===b)});mock.classList.add("switching");setTimeout(()=>{mock.classList.toggle("mobile",mobile);img.src=mobile?img.dataset.mobile:img.dataset.desktop;img.alt="Step and Style Cleaning live website — "+(mobile?"mobile":"desktop")+" view";if(label)label.textContent=mobile?"Mobile preview · phone layout":"Desktop preview · wide layout";requestAnimationFrame(()=>mock.classList.remove("switching"))},180)})})();
// desktop hover-expand services (reference pattern), click still works
if(matchMedia("(hover:hover)").matches)document.querySelectorAll("#acc .row").forEach(r=>r.addEventListener("mouseenter",()=>{if(!r.classList.contains("open"))r.querySelector("button").click()}));

// button colour follows section theme on scroll (IntersectionObserver, no hover needed)
(()=>{const secs=[...document.querySelectorAll('section,footer,.divider')];if(!secs.length)return;
const dark=el=>el.classList.contains('dark')||el.classList.contains('hero')||el.classList.contains('cta')||el.classList.contains('flag')||el.tagName==='FOOTER'||el.classList.contains('divider');
new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)document.body.classList.toggle('on-light',!dark(e.target))}),{rootMargin:'-45% 0px -50% 0px'}).observe&&secs.forEach(el=>new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)document.body.classList.toggle('on-light',!dark(e.target))}),{rootMargin:'-45% 0px -50% 0px'}).observe(el))})();

})();
