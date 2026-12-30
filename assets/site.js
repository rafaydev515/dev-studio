(()=>{
/* accessible mobile menu */
(()=>{const btn=document.getElementById('menubtn'),nav=document.getElementById('mainnav');if(!btn||!nav)return;
const close=(focus)=>{nav.classList.remove('open');btn.setAttribute('aria-expanded','false');btn.setAttribute('aria-label','Open menu');if(focus)btn.focus()};
const open=()=>{nav.classList.add('open');btn.setAttribute('aria-expanded','true');btn.setAttribute('aria-label','Close menu');const f=nav.querySelector('a');if(f)f.focus()};
btn.addEventListener('click',()=>nav.classList.contains('open')?close(true):open());
nav.addEventListener('click',e=>{if(e.target.closest('a'))close(false)});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('open'))close(true)});
document.addEventListener('click',e=>{if(nav.classList.contains('open')&&!e.target.closest('header'))close(false)});
addEventListener('resize',()=>{if(innerWidth>900)close(false)},{passive:true});})();


const hdr=document.querySelector('header'),tb=document.getElementById('topbtn');
addEventListener('scroll',()=>{hdr.classList.toggle('scrolled',scrollY>40);tb&&tb.classList.toggle('show',scrollY>700)},{passive:true});
if(tb)tb.onclick=()=>scrollTo({top:0,behavior:'smooth'});
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.08});
document.querySelectorAll('.reveal').forEach((el,i)=>{el.style.setProperty('--d',(i%4)*.08+'s');io.observe(el)});
document.querySelectorAll('.row>button').forEach(b=>b.onclick=()=>{const r=b.parentElement,o=r.classList.contains('open');r.closest('.acc').querySelectorAll('.row').forEach(x=>{x.classList.remove('open');x.querySelector('button').setAttribute('aria-expanded','false')});if(!o){r.classList.add('open');b.setAttribute('aria-expanded','true')}});
if(matchMedia('(hover:hover)').matches)document.querySelectorAll('.acc .row').forEach(r=>r.addEventListener('mouseenter',()=>{if(!r.classList.contains('open'))r.querySelector('button').click()}));
(()=>{const secs=[...document.querySelectorAll('section,footer')];const dark=el=>el.classList.contains('dark')||el.classList.contains('phero')||el.tagName==='FOOTER';
secs.forEach(el=>new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)document.body.classList.toggle('on-light',!dark(e.target))}),{rootMargin:'-45% 0px -50% 0px'}).observe(el))})();
document.querySelectorAll('.wcard').forEach(c=>{c.addEventListener('mousemove',e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.transform=`perspective(900px) rotateY(${x*8}deg) rotateX(${-y*6}deg) translateY(-6px)`});c.addEventListener('mouseleave',()=>c.style.transform='')});

/* RDS-DESIGN-2026-12-30 motion: WebGL hero, scroll-linked, parallax, stagger, magnetic */
(()=>{const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;
/* stagger delays per parent group */
document.querySelectorAll('.reveal').forEach(el=>{const sib=[...el.parentElement.children].filter(c=>c.classList&&c.classList.contains('reveal'));el.style.setProperty('--d',(Math.max(0,sib.indexOf(el))%6)*0.09+'s')});
/* scroll progress + parallax + hero scroll-linked */
const bar=document.createElement('div');bar.id='scrollprogress';bar.setAttribute('aria-hidden','true');document.body.appendChild(bar);
const px=[...document.querySelectorAll('.hero .bg,.polaroids figure,.mock,.quote,.steps,.track figure')];
px.forEach((el,i)=>el.dataset.px=(i%3+1)*0.035);
let ticking=false;
function onScroll(){if(ticking)return;ticking=true;requestAnimationFrame(()=>{ticking=false;
const h=document.documentElement,max=h.scrollHeight-innerHeight;
bar.style.width=(max>0?Math.min(100,scrollY/max*100):0)+'%';
if(reduced)return;
const vh=innerHeight;
px.forEach(el=>{const r=el.getBoundingClientRect();if(r.bottom<0||r.top>vh)return;
const off=(r.top+r.height/2-vh/2)*parseFloat(el.dataset.px||0.04);
el.style.translate='0 '+Math.max(-46,Math.min(46,-off)).toFixed(1)+'px'});})}
addEventListener('scroll',onScroll,{passive:true});addEventListener('resize',onScroll,{passive:true});onScroll();
/* magnetic buttons (fine pointer only, press still works everywhere) */
if(matchMedia('(hover:hover) and (pointer:fine)').matches&&!reduced){
document.querySelectorAll('.btn').forEach(b=>{b.addEventListener('pointermove',e=>{const r=b.getBoundingClientRect();
b.style.translate=((e.clientX-r.left-r.width/2)*.14).toFixed(1)+'px '+((e.clientY-r.top-r.height/2)*.22).toFixed(1)+'px'});
b.addEventListener('pointerleave',()=>b.style.translate='')});}
/* WebGL cinematic hero shader (vanilla, no deps) */
const host=document.querySelector('.hero')||document.querySelector('.phero');if(!host)return;
const cv=document.createElement('canvas');cv.id='glhero';cv.setAttribute('aria-hidden','true');
host.insertBefore(cv,host.firstChild.nextSibling);
const gl=cv.getContext('webgl',{alpha:true,antialias:false,powerPreference:'low-power'});
if(!gl){cv.remove();return}
const vs='attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}';
const fs=`precision mediump float;uniform vec2 u_res;uniform float u_t;uniform float u_light;uniform vec2 u_ptr;
float wave(vec2 uv,float t){return sin(uv.x*3.1+t*.35)*.5+sin(uv.y*4.3-t*.28)*.35+sin((uv.x+uv.y)*2.2+t*.18)*.45;}
void main(){vec2 uv=gl_FragCoord.xy/u_res;vec2 c=uv-vec2(.72,.78);
float w=wave(uv*2.2,u_t)*.5+.5;
float sweep=smoothstep(.55,.0,abs(uv.x+uv.y*.55-fract(u_t*.045)*1.9+.25));
float glow=exp(-dot(c,c)*3.2);
vec3 gold=vec3(1.,.82,.12);vec3 deep=vec3(.02,.11,.22);vec3 cream=vec3(.97,.95,.92);
vec3 col=mix(deep,gold,w*.55+glow*.8+sweep*.55);
col=mix(col,mix(cream,gold,.45),u_light*(.35+w*.3));
float vig=smoothstep(1.25,.35,length(uv-vec2(.5,.45)));
float a=(.16+w*.22+glow*.34+sweep*.3)*vig;
a=mix(a,a*.75,u_light);
gl_FragColor=vec4(col,a);}`;
function sh(type,src){const s=gl.createShader(type);gl.shaderSource(s,src);gl.compileShader(s);
return gl.getShaderParameter(s,gl.COMPILE_STATUS)?s:null}
const v=sh(gl.VERTEX_SHADER,vs),f=sh(gl.FRAGMENT_SHADER,fs);
if(!v||!f){cv.remove();return}
const pr=gl.createProgram();gl.attachShader(pr,v);gl.attachShader(pr,f);gl.linkProgram(pr);
if(!gl.getProgramParameter(pr,gl.LINK_STATUS)){cv.remove();return}
gl.useProgram(pr);
const buf=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buf);
gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);
const loc=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(loc);gl.vertexAttribPointer(loc,2,gl.FLOAT,false,0,0);
const uRes=gl.getUniformLocation(pr,'u_res'),uT=gl.getUniformLocation(pr,'u_t'),uL=gl.getUniformLocation(pr,'u_light');
gl.enable(gl.BLEND);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);
function resize(){const dpr=Math.min(devicePixelRatio||1,innerWidth<700?1:1.5);
const w=Math.max(2,Math.round(cv.clientWidth*dpr*.42)),h=Math.max(2,Math.round(cv.clientHeight*dpr*.42));
if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h;gl.viewport(0,0,w,h)}}
let visible=true,raf=0,lastF=0;const t0=performance.now();
function frame(now){raf=0;if(!visible||document.hidden)return;if(!reduced&&now-lastF<33){raf=requestAnimationFrame(frame);return}lastF=now;resize();
gl.uniform2f(uRes,cv.width,cv.height);
gl.uniform1f(uT,reduced?2.4:(now-t0)/1000);
gl.uniform1f(uL,document.documentElement.dataset.theme==='light'?1:0);
gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
if(!reduced)raf=requestAnimationFrame(frame)}
function kick(){if(!raf)raf=requestAnimationFrame(frame)}
new IntersectionObserver(es=>es.forEach(e=>{visible=e.isIntersecting;if(visible)kick()}),{threshold:0}).observe(host);
document.addEventListener('visibilitychange',()=>{if(!document.hidden)kick()});
new MutationObserver(kick).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']});
addEventListener('resize',kick,{passive:true});if('requestIdleCallback'in window)requestIdleCallback(kick,{timeout:2500});else setTimeout(kick,350);
})();

(()=>{const root=document.documentElement,tog=document.getElementById('themetoggle'),cord=document.getElementById('cord');
let wipe=document.getElementById('themewipe');if(!wipe){wipe=document.createElement('div');wipe.id='themewipe';document.body.appendChild(wipe)}
const cur=()=>root.dataset.theme==='light'?'light':'dark';
function sync(){const l=cur()==='light';if(tog){tog.textContent=l?'☾':'☀';tog.setAttribute('aria-pressed',l);tog.title=l?'Switch to dark':'Switch to light'}if(cord)cord.setAttribute('aria-pressed',l)}
function setTheme(t,x,y){const apply=()=>{root.dataset.theme=t;try{localStorage.setItem('rds-theme',t)}catch(e){}sync()};
 if(matchMedia('(prefers-reduced-motion: reduce)').matches){apply();return}
 wipe.style.background=t==='light'?'#f7f3ea':'#041e38';wipe.style.transition='none';wipe.style.clipPath=`circle(0 at ${x}px ${y}px)`;
 requestAnimationFrame(()=>{wipe.style.transition='clip-path .55s cubic-bezier(.22,1,.36,1)';wipe.style.clipPath=`circle(150vmax at ${x}px ${y}px)`;setTimeout(apply,180);setTimeout(()=>{wipe.style.transition='opacity .3s';wipe.style.opacity='0';setTimeout(()=>{wipe.style.clipPath='circle(0 at 50% 0)';wipe.style.opacity='1'},320)},580)})}
const flip=e=>setTheme(cur()==='light'?'dark':'light',e&&e.clientX||innerWidth-80,e&&e.clientY||60);
if(tog)tog.addEventListener('click',flip);
if(cord){let y0=null,dy=0,dragged=false;
 cord.addEventListener('pointerdown',e=>{y0=e.clientY;dy=0;dragged=false;cord.setPointerCapture(e.pointerId);cord.classList.add('dragging')});
 cord.addEventListener('pointermove',e=>{if(y0===null)return;dy=Math.max(0,Math.min(96,e.clientY-y0));if(dy>6)dragged=true;cord.style.transform=`translateY(${dy}px)`});
 const end=e=>{if(y0===null)return;const pass=dy>=40;y0=null;cord.classList.remove('dragging');cord.style.transition='transform .35s cubic-bezier(.34,1.56,.64,1)';cord.style.transform='';setTimeout(()=>cord.style.transition='',380);if(pass)flip(e);else if(!dragged&&e.type==='pointerup')flip(e);dragged=false};
 cord.addEventListener('pointerup',end);cord.addEventListener('pointercancel',end);
 cord.addEventListener('click',e=>{if(e.detail===0)flip(e)});}
sync()})();

})();
