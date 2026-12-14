/* shared site header (2026-12-03): same as artist page. back + logo pill left, hamburger right, 18px edges (12px mobile), 37px glass pills. */
(function(){
var S=document.currentScript,NOTH=S&&S.getAttribute('data-notheme')==='1',D=document;
var css='.ssh{position:fixed;top:18px;left:18px;right:18px;z-index:50;display:flex;justify-content:space-between;align-items:center;pointer-events:none;'
+'--hb:linear-gradient(180deg,rgba(255,255,255,.08),rgba(255,255,255,.02));--hd:rgba(255,255,255,.14);--hs:inset 0 1px 1px rgba(255,255,255,.12),0 6px 18px rgba(0,0,0,.4);--hh:linear-gradient(180deg,rgba(255,255,255,.22),rgba(255,255,255,0));--hf:#ededed}'
+'[data-theme=light] .ssh{--hb:linear-gradient(180deg,rgba(255,255,255,.95),rgba(255,255,255,.7));--hd:rgba(0,0,0,.14);--hs:inset 0 1px 1px #fff,0 6px 18px rgba(0,0,0,.08);--hh:linear-gradient(180deg,rgba(255,255,255,.9),rgba(255,255,255,0));--hf:#111}'
+'.ssh>div{display:flex;gap:8px;align-items:center;pointer-events:auto;position:relative}'
+'.ssh .hp{position:relative;display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box;height:37px;min-width:37px;padding:0 15px;margin:0;border-radius:999px;border:.5px solid var(--hd);background:var(--hb);box-shadow:var(--hs);color:var(--hf);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);overflow:hidden;cursor:pointer;text-decoration:none;font:700 15px "JetBrains Mono",ui-monospace,monospace;letter-spacing:-.02em}'
+'.ssh .hp::before{content:"";position:absolute;left:12%;right:12%;top:1.5px;height:42%;border-radius:999px;background:var(--hh);opacity:.7;pointer-events:none}'
+'.ssh .hp.i{padding:0;width:37px}.ssh .hp svg{width:15px;height:15px;position:relative}.ssh .hp b{color:#e0242b;font-weight:700}.ssh .hp.on{color:#e0242b}'
+'.ssh .mn{position:absolute;right:0;top:calc(100% + 10px);width:220px;box-sizing:border-box;padding:6px;border-radius:18px;border:.5px solid var(--hd);background:rgba(14,14,16,.94);-webkit-backdrop-filter:blur(18px);backdrop-filter:blur(18px);box-shadow:0 20px 50px rgba(0,0,0,.45);display:flex;flex-direction:column}'
+'.ssh .mn[hidden]{display:none}.ssh .mn a,.ssh .mn button{display:flex;align-items:center;gap:10px;height:40px;padding:0 12px;border:0;border-radius:12px;background:none;color:#f2f2f2;font:400 13px "JetBrains Mono",monospace;letter-spacing:.02em;text-decoration:none;text-align:left;cursor:pointer}'
+'.ssh .mn a:hover,.ssh .mn button:hover{background:rgba(255,255,255,.1)}'
+'[data-theme=light] .ssh .mn{background:rgba(255,255,255,.97);box-shadow:0 20px 50px rgba(0,0,0,.15)}[data-theme=light] .ssh .mn a,[data-theme=light] .ssh .mn button{color:#111}[data-theme=light] .ssh .mn a:hover,[data-theme=light] .ssh .mn button:hover{background:rgba(0,0,0,.06)}'
+'.ssh .hp.tp{font:500 12px "JetBrains Mono",ui-monospace,monospace;letter-spacing:.04em;box-shadow:0 0 0 1.5px rgba(34,197,94,.65),var(--hs)}.ssh .hp.tp:hover{color:#fff;background:linear-gradient(180deg,#22c55e,#15803d)}'+'@media (max-width:820px){.ssh{top:12px;left:12px;right:12px}.ssh .hp.tp{padding:0 12px;font-size:11px}}';
var st=D.createElement('style');st.textContent=css;D.head.appendChild(st);
var h=D.createElement('div');h.className='ssh';
h.innerHTML='<div><button class="hp i" type="button" aria-label="back"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M13 8H3.5M7.5 3.5 3 8l4.5 4.5"/></svg></button><a class="hp" href="/">shill<b>scope</b></a></div>'
+'<div>'+'<a class="hp tp" href="/#tip" aria-label="tip the builder">tip</a>'+(NOTH?'':'<button class="hp i th" type="button" aria-label="light / dark"><svg viewBox="0 0 16 16" fill="currentColor"><path d="M10.5 1.5A6.5 6.5 0 1 0 14.5 11 5.5 5.5 0 0 1 10.5 1.5z"/></svg></button>')+'<button class="hp i mb" type="button" aria-label="menu"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M3 4.5h10M3 8h10M3 11.5h10"/></svg></button>'
+'<div class="mn" hidden><a href="/">home</a><a href="/artists">artists</a><a href="/gen/">cm gen</a><a href="/about/">about</a><a href="/privacy/">privacy</a><a href="/terms/">terms</a>'+'</div></div>';
D.body.appendChild(h);
h.querySelector('[aria-label=back]').onclick=function(){try{if(history.length>1&&D.referrer&&new URL(D.referrer).origin===location.origin){history.back();return}}catch(e){}location.href='/'};
var mb=h.querySelector('.mb'),mn=h.querySelector('.mn');
mb.onclick=function(e){e.stopPropagation();mn.hidden=!mn.hidden;mb.classList.toggle('on',!mn.hidden)};
D.addEventListener('click',function(e){if(!mn.hidden&&!mn.contains(e.target)){mn.hidden=true;mb.classList.remove('on')}});
var tt=h.querySelector('.th');if(tt)tt.onclick=function(){var d=D.documentElement,n=d.dataset.theme==='light'?'dark':'light';d.dataset.theme=n;try{localStorage.setItem('ss:theme',n)}catch(e){}};
})();
