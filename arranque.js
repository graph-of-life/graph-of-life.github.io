{const e=document.documentElement;e.classList.add("js"),/^#(?!en$|es$|inicio$)./.test(location.hash)||e.classList.add("pro");try{history.scrollRestoration="manual"}catch{}let o=location.hash==="#en"?"en":null;try{o=o||localStorage.getItem("gol-idioma")}catch{}window.setLang=t=>{e.dataset.l=t,e.lang=t,document.getElementById("idioma").textContent=t==="es"?"EN":"ES";try{localStorage.setItem("gol-idioma",t)}catch{}window.dispatchEvent(new Event("idioma"))},setLang(o==="en"?"en":"es"),document.getElementById("idioma").onclick=()=>setLang(e.dataset.l==="es"?"en":"es");const a=()=>{const t=document.querySelector(".hero .say > :last-child"),n=document.getElementById("papel0");if(!t||!n||e.classList.contains("abierta"))return;const s=innerHeight,i=t.offsetTop+t.offsetHeight+34,c=s-34;n.style.setProperty("--py",(i+c)/2+"px"),n.style.setProperty("--ph",Math.min(.6,Math.max(.16,(c-i)/s))*s*1.408+"px")};a(),addEventListener("resize",a),document.fonts&&document.fonts.ready.then(a)}
// Reuse the colours of the complete mark for both parts of the opening logo.
{
  const mark = document.querySelector('.brand svg.iso');
  const intro = document.getElementById('pro-logo');
  const signature = document.querySelector('#firma svg.iso');
  const nodes = mark.querySelectorAll('circle');
  const stroke = mark.querySelector('line').getAttribute('stroke');
  intro.querySelector('rect').setAttribute('fill', mark.querySelector('rect').getAttribute('fill'));
  intro.querySelectorAll('line').forEach(line => line.setAttribute('stroke', stroke));
  signature.querySelector('g').setAttribute('stroke', stroke);
  signature.querySelectorAll('circle').forEach((node, i) => node.setAttribute('fill', nodes[i].getAttribute('fill')));
  intro.querySelectorAll('circle').forEach((node, i) => {
    if (!node.hasAttribute('fill')) node.setAttribute('fill', nodes[i].getAttribute('fill'));
  });
}
// The tab title and description follow the language selected by the reader.
{
  const summary = document.querySelector('meta[name="description"]');
  const titleES = document.title, summaryES = summary.content;
  const describe = () => {
    const english = document.documentElement.lang === 'en';
    document.title = english ? 'Graph of Life · The ecological architecture of business' : titleES;
    summary.content = english ? 'Graph of Life traces your operations back to the places that sustain them and helps you decide where to invest in conservation and restoration.' : summaryES;
  };
  if (location.hash === '#es' && document.documentElement.lang !== 'es') window.setLang('es');
  addEventListener('idioma', describe);
  describe();
}
