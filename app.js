const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
$('#menu').onclick=()=>$('nav').classList.toggle('open');
$$('.stores').forEach(box=>{const l=Object.entries((window.LINKS||{})[box.dataset.id]||{}).filter(x=>x[1].startsWith('https://'));
if(!l.length){box.innerHTML='<button class="off" disabled>Oferta em breve</button>';return}
l.forEach(([n,u])=>{const a=document.createElement('a');a.className='btn g';a.href=u;a.target='_blank';a.rel='sponsored nofollow noopener';a.textContent='Ver preço na '+n;box.append(a)})});
const norm=s=>s.toLowerCase().normalize('NFD').replace(/\p{M}/gu,'');
function filter(f,q){let n=0;$$('[data-tags]').forEach(c=>{const ok=(!f||c.dataset.tags.split(' ').includes(f))&&norm(c.textContent).includes(norm(q||''));c.hidden=!ok;n+=ok});if($('#empty'))$('#empty').hidden=n>0}
const Q=new URLSearchParams(location.search);if($('[data-tags]')){filter(Q.get('c'),Q.get('q'));$$('[data-f]').forEach(b=>b.onclick=()=>filter(b.dataset.f,''));}
$$('.news').forEach(f=>f.onsubmit=async ev=>{ev.preventDefault();const m=f.querySelector('p');if(!window.NEWSLETTER_URL){m.textContent='As inscrições ainda não estão abertas. Nenhum dado foi enviado.';return}
m.textContent='Enviando…';try{const r=await fetch(window.NEWSLETTER_URL,{method:'POST',headers:{Accept:'application/json'},body:new FormData(f)});if(!r.ok)throw 0;m.textContent='Inscrição enviada. Confira seu e-mail.';f.reset()}catch{m.textContent='Não foi possível inscrever. Tente novamente.'}});
$$('[data-copy]').forEach(b=>b.onclick=()=>navigator.clipboard.writeText(location.href).then(()=>b.textContent='Link copiado'));