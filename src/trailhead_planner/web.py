"""Trilingual page (EN default / PT / ES)."""
PAGE = r'''
<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1826 — Hiking Transport Planner</title><style>
*{box-sizing:border-box}body{margin:0;font-family:Inter,system-ui,-apple-system,'Segoe UI',sans-serif;background:radial-gradient(900px 520px at 12% -10%,#a3e63533,transparent 60%),radial-gradient(800px 500px at 95% 110%,#4ade8033,transparent 55%),#070d18;color:#eef6ff;min-height:100vh}
.wrap{max-width:1180px;margin:0 auto;padding:26px 20px 46px}
.top{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:8px;align-items:center;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:8px 14px;backdrop-filter:blur(10px)}
.lang button{border:0;cursor:pointer;border-radius:999px;padding:7px 16px;font-weight:800;background:transparent;color:#cfe6ff}
.lang button.on{background:#a3e635;color:#10131a}
h1{font-size:clamp(28px,4.6vw,46px);margin:20px 0 6px;letter-spacing:-.02em}
.sub{color:#b9d2ea;max-width:760px;line-height:1.55}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:22px}
.card{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:26px;padding:20px;backdrop-filter:blur(12px);box-shadow:0 24px 60px rgba(0,0,0,.35)}
.hero svg{width:100%;height:320px}
.tag{color:#a3e635;font-weight:800;text-transform:uppercase;letter-spacing:.14em;font-size:12px}
textarea{width:100%;min-height:230px;border-radius:16px;border:1px solid rgba(255,255,255,.18);background:rgba(3,8,16,.72);color:#e8f4ff;padding:14px;font-family:ui-monospace,Menlo,monospace;font-size:13px;line-height:1.5}
input[type=range]{width:100%;accent-color:#a3e635;height:34px}
.btns{display:flex;flex-wrap:wrap;gap:10px;margin-top:12px}
button.act{border:0;cursor:pointer;border-radius:999px;padding:12px 22px;font-weight:800;background:linear-gradient(120deg,#a3e635,#4ade80);color:#0c1210}
button.ghost{background:rgba(255,255,255,.09);color:#eaf5ff;border:1px solid rgba(255,255,255,.2)}
.metrics{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}
.metric{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:20px;padding:14px}
.metric b{display:block;font-size:30px;color:#a3e635;margin-top:4px}
.metric span{color:#b9d2ea;font-size:13px}
table{width:100%;border-collapse:collapse;font-size:14px}th,td{padding:9px 8px;text-align:left;border-bottom:1px solid rgba(255,255,255,.1);overflow-wrap:anywhere}
th{color:#a3e635}.warn{background:rgba(248,113,113,.13);border:1px solid rgba(248,113,113,.4);border-radius:16px;padding:12px 14px;margin:8px 0}
.okbox{background:rgba(74,222,128,.12);border:1px solid rgba(74,222,128,.35);border-radius:16px;padding:12px 14px}
.verdict{font-size:26px;font-weight:900;color:#a3e635}
.foot{color:#93aec9;font-size:13px;line-height:1.6;margin-top:20px}
@media(max-width:820px){.grid{grid-template-columns:1fr!important}.hero{min-height:0!important}}
.grid{grid-template-columns:1fr 1fr}.hero{border-radius:14px 44px 14px 44px}.hero svg{height:330px}
</style></head><body><div class="wrap">
<div class="top"><span class="pill">● ARA 1826 · 127.0.0.1:18260</span>
<span class="pill lang" role="group" aria-label="Language"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></span></div>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="desc"></p><p class="sub" data-i18n="subtitle"></p>
<div class="grid">
<section class="card hero"><div class="tag" data-i18n="hero"></div><svg viewBox="0 0 800 430" role="img"><rect x="385" y="70" width="26" height="310" rx="10" fill="#8a6b45"/><path d="M398 105 L640 105 L685 140 L640 175 L398 175 Z" fill="#a3e635"/><path d="M398 195 L170 195 L125 230 L170 265 L398 265 Z" fill="#4ade80"/><path d="M398 285 L590 285 L628 315 L590 345 L398 345 Z" fill="rgba(255,255,255,.85)"/><path d="M60 400 Q240 340 400 395 T760 380" fill="none" stroke="#a3e635" stroke-width="7" stroke-dasharray="30 18"/><circle cx="130" cy="110" r="34" fill="#4ade80"/><path d="M620 60 l70 90 h-140z M660 105 l55 72 h-110z" fill="rgba(255,255,255,.14)" stroke="#a3e635" stroke-width="4"/></svg><p class="sub" data-i18n="hero_label"></p></section>
<section class="card"><div class="tag" data-i18n="controls"></div><p class="sub" data-i18n="input"></p>
<label><span data-i18n="slider"></span>: <b id="sliderval"></b></label>
<input type="range" id="slider">
<textarea id="input" spellcheck="false"></textarea>
<div class="btns"><button class="act" id="analyze" data-i18n="analyze"></button><button class="act ghost" id="demo" data-i18n="demo"></button></div>
<p class="sub" id="msg"></p></section>
<section class="card"><div class="tag" data-i18n="results"></div>
<p><span data-i18n="verdict"></span>: <span class="verdict" id="verdict">—</span></p>
<div class="tag" data-i18n="metrics"></div><div class="metrics" id="metrics"></div>
<div class="tag" style="margin-top:16px" data-i18n="warnings"></div><div id="warnings"></div></section>
<section class="card"><div class="tag" data-i18n="rows"></div><div style="overflow-x:auto"><table id="rows"></table></div></section>
</div>
<p class="foot"><b data-i18n="limits"></b>: <span data-i18n="limits_text"></span><br><span data-i18n="privacy"></span></p>
</div><script>
const I18N={"en": {"subtitle": "Local planner — your data never leaves this machine.", "hero": "Route board", "controls": "Your plan (JSON)", "input": "Edit the JSON, move the slider, then analyze.", "analyze": "Analyze", "demo": "Load demo", "results": "Results", "metrics": "Key numbers", "warnings": "Warnings", "rows": "Details", "limits": "Honest limits", "privacy": "Private by design: 127.0.0.1 only, no cloud, no telemetry, no CDN.", "loading": "Analyzing…", "error": "Could not analyze: ", "verdict": "Verdict", "none": "No warnings. Nice and clear.", "language": "Language", "v_ready": "Ready", "v_caution": "Caution", "v_blocked": "Blocked", "v_go": "Go", "v_no_go": "No-go", "v_feasible": "Feasible", "v_none_feasible": "No feasible option", "s_ok": "OK", "s_blocked": "Blocked", "s_caution": "Caution", "s_feasible": "Feasible", "s_missed": "Missed", "s_too_small": "Too small", "s_above_skill": "Above skill", "s_tight": "Tight", "s_best": "Best", "title": "ARA 1826 — Hiking Transport Planner", "hero_label": "Trailhead signpost · ways in and out", "slider": "Hike duration (h)", "limits_text": "Schedules are the ones you type in; shuttles change with season and weather. Confirm the last return with the operator or park before you start hiking.", "desc": "Compares ways to reach a trailhead and get back: arrival time, hike finish, return margin against the last shuttle/bus, cost and a ranked best option.", "m_feasible": "Feasible options", "m_best_margin_min": "Best return margin (min)", "m_cheapest_feasible": "Cheapest feasible", "m_earliest_arrival_min": "Earliest arrival (min)", "w_no_feasible": "No option gets you back in time.", "w_tight_return": "A feasible return margin is under 30 minutes.", "w_late_start": "An option arrives at the trailhead after 10:00.", "r_name": "Option", "r_mode": "Mode", "r_arrival": "Arrival", "r_return_margin_min": "Return margin (min)", "r_cost": "Cost", "r_status": "Status"}, "pt": {"subtitle": "Planejador local — seus dados nunca saem desta máquina.", "hero": "Painel da rota", "controls": "Seu plano (JSON)", "input": "Edite o JSON, mova o controle e analise.", "analyze": "Analisar", "demo": "Carregar demo", "results": "Resultados", "metrics": "Números-chave", "warnings": "Alertas", "rows": "Detalhes", "limits": "Limites honestos", "privacy": "Privado por desenho: só 127.0.0.1, sem nuvem, sem telemetria, sem CDN.", "loading": "Analisando…", "error": "Não foi possível analisar: ", "verdict": "Veredito", "none": "Sem alertas. Tudo claro.", "language": "Idioma", "v_ready": "Pronto", "v_caution": "Cuidado", "v_blocked": "Bloqueado", "v_go": "Pode ir", "v_no_go": "Não vá", "v_feasible": "Viável", "v_none_feasible": "Nenhuma opção viável", "s_ok": "OK", "s_blocked": "Bloqueado", "s_caution": "Cuidado", "s_feasible": "Viável", "s_missed": "Perdido", "s_too_small": "Pequeno demais", "s_above_skill": "Acima do nível", "s_tight": "Apertado", "s_best": "Melhor", "title": "ARA 1826 — Planejador de Transporte para Trilha", "hero_label": "Placa da trilha · idas e voltas", "slider": "Duração da trilha (h)", "limits_text": "Horários são os que você digita; transfers mudam com estação e clima. Confirme a última volta com a operadora ou o parque antes de começar a trilha.", "desc": "Compara jeitos de chegar à trilha e voltar: hora de chegada, fim da caminhada, folga contra o último transfer/ônibus, custo e a melhor opção ranqueada.", "m_feasible": "Opções viáveis", "m_best_margin_min": "Melhor folga de volta (min)", "m_cheapest_feasible": "Viável mais barata", "m_earliest_arrival_min": "Chegada mais cedo (min)", "w_no_feasible": "Nenhuma opção traz você de volta a tempo.", "w_tight_return": "Uma folga de volta viável é menor que 30 minutos.", "w_late_start": "Uma opção chega à trilha depois das 10:00.", "r_name": "Opção", "r_mode": "Modo", "r_arrival": "Chegada", "r_return_margin_min": "Folga de volta (min)", "r_cost": "Custo", "r_status": "Estado"}, "es": {"subtitle": "Planificador local — tus datos nunca salen de esta máquina.", "hero": "Panel de la ruta", "controls": "Tu plan (JSON)", "input": "Edita el JSON, mueve el control y analiza.", "analyze": "Analizar", "demo": "Cargar demo", "results": "Resultados", "metrics": "Números clave", "warnings": "Avisos", "rows": "Detalles", "limits": "Límites honestos", "privacy": "Privado por diseño: solo 127.0.0.1, sin nube, sin telemetría, sin CDN.", "loading": "Analizando…", "error": "No se pudo analizar: ", "verdict": "Veredicto", "none": "Sin avisos. Todo claro.", "language": "Idioma", "v_ready": "Listo", "v_caution": "Precaución", "v_blocked": "Bloqueado", "v_go": "Adelante", "v_no_go": "No salir", "v_feasible": "Viable", "v_none_feasible": "Ninguna opción viable", "s_ok": "OK", "s_blocked": "Bloqueado", "s_caution": "Precaución", "s_feasible": "Viable", "s_missed": "Perdido", "s_too_small": "Demasiado pequeño", "s_above_skill": "Sobre el nivel", "s_tight": "Justo", "s_best": "Mejor", "title": "ARA 1826 — Planificador de Transporte para Senderos", "hero_label": "Señal del sendero · idas y vueltas", "slider": "Duración de la caminata (h)", "limits_text": "Los horarios son los que escribes; las lanzaderas cambian con la temporada y el clima. Confirma el último regreso con el operador o el parque antes de empezar.", "desc": "Compara formas de llegar al sendero y volver: hora de llegada, fin de la caminata, margen frente a la última lanzadera/autobús, coste y la mejor opción.", "m_feasible": "Opciones viables", "m_best_margin_min": "Mejor margen de regreso (min)", "m_cheapest_feasible": "Viable más barata", "m_earliest_arrival_min": "Llegada más temprana (min)", "w_no_feasible": "Ninguna opción te trae de vuelta a tiempo.", "w_tight_return": "Un margen de regreso viable es menor de 30 minutos.", "w_late_start": "Una opción llega al sendero después de las 10:00.", "r_name": "Opción", "r_mode": "Modo", "r_arrival": "Llegada", "r_return_margin_min": "Margen de regreso (min)", "r_cost": "Coste", "r_status": "Estado"}};const DEMO={"hike_hours": 5.5, "buffer_min": 45, "options": [{"name": "Shuttle do Parque", "mode": "shuttle", "distance_km": 38, "travel_min": 55, "depart_min": 390, "last_return_min": 1020, "cost": 40}, {"name": "Ônibus Rural", "mode": "bus", "distance_km": 44, "travel_min": 80, "depart_min": 420, "last_return_min": 960, "cost": 18}, {"name": "Carro Alugado", "mode": "car", "distance_km": 36, "travel_min": 45, "depart_min": 360, "last_return_min": 1200, "cost": 150}, {"name": "Táxi Local", "mode": "taxi", "distance_km": 36, "travel_min": 50, "depart_min": 480, "last_return_min": 900, "cost": 110}]};const SLIDER={"path": "hike_hours", "min": 2, "max": 10, "step": 0.5};const API="/api/plan";
let lang=localStorage.getItem("ara1826-lang")||"en";if(!I18N[lang])lang="en";
const $=id=>document.getElementById(id);
function t(k){return (I18N[lang]&&I18N[lang][k])||I18N.en[k]||k}
function applyLang(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;localStorage.setItem("ara1826-lang",lang);
document.querySelectorAll("[data-i18n]").forEach(el=>{el.textContent=t(el.getAttribute("data-i18n"))});
document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.getAttribute("data-lang")===lang));
if(window.__last)render(window.__last)}
document.querySelectorAll("[data-lang]").forEach(b=>b.addEventListener("click",()=>{lang=b.getAttribute("data-lang");applyLang()}));
function syncSlider(){try{const o=JSON.parse($("input").value);o[SLIDER.path]=Number($("slider").value);$("input").value=JSON.stringify(o,null,2);$("sliderval").textContent=$("slider").value}catch(e){}}
$("slider").min=SLIDER.min;$("slider").max=SLIDER.max;$("slider").step=SLIDER.step;$("slider").value=DEMO[SLIDER.path];
$("slider").addEventListener("input",syncSlider);
function loadDemo(){$("input").value=JSON.stringify(DEMO,null,2);$("slider").value=DEMO[SLIDER.path];$("sliderval").textContent=DEMO[SLIDER.path]}
$("demo").addEventListener("click",()=>{loadDemo();analyze()});
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;")}
function render(r){window.__last=r;$("verdict").textContent=t("v_"+r.verdict);
$("metrics").innerHTML=r.metrics.map(m=>'<div class="metric"><span>'+esc(t("m_"+m.key))+'</span><b>'+esc(m.value)+(m.unit?' <small>'+esc(m.unit)+'</small>':'')+'</b></div>').join("");
$("warnings").innerHTML=r.warnings.length?r.warnings.map(w=>'<div class="warn">'+esc(t(w))+'</div>').join(""):'<div class="okbox">'+esc(t("none"))+'</div>';
if(r.rows.length){const keys=Object.keys(r.rows[0]);
$("rows").innerHTML="<tr>"+keys.map(k=>"<th>"+esc(t("r_"+k))+"</th>").join("")+"</tr>"+r.rows.map(row=>"<tr>"+keys.map(k=>"<td>"+esc(k==="status"?t("s_"+row[k]):row[k])+"</td>").join("")+"</tr>").join("")}}
async function analyze(){$("msg").textContent=t("loading");
try{const body=$("input").value;JSON.parse(body);
const res=await fetch(API,{method:"POST",headers:{"Content-Type":"application/json"},body:body});
const data=await res.json();if(!res.ok)throw new Error(data.error||res.status);
$("msg").textContent="";render(data)}catch(e){$("msg").textContent=t("error")+e.message}}
$("analyze").addEventListener("click",analyze);
loadDemo();applyLang();analyze();
</script></body></html>
'''
