/* Perf&Diag — scripts du site (aucune dépendance externe) */
(() => {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const cfg = document.body.dataset; // data-wa, data-mail
  document.documentElement.classList.add('js');

  /* menu mobile */
  const mb = $('#menu'), nav = $('#nav');
  if (mb && nav) mb.addEventListener('click', () => {
    const o = nav.classList.toggle('open');
    mb.setAttribute('aria-expanded', String(o));
  });

  /* apparition au défilement */
  const els = $$('.rv');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
    }), { rootMargin: '0px 0px -8% 0px' });
    els.forEach(e => io.observe(e));
  } else els.forEach(e => e.classList.add('in'));

  /* devis rapide : véhicule (+ immatriculation) -> message WhatsApp prérempli */
  const vm = $('#v-modele'), vp = $('#v-plaque'), vgo = $('#v-go');
  if (vm && vp && vgo && cfg.wa) {
    const clean = s => String(s || '').replace(/[\u0000-\u001f\u007f]/g, ' ').trim().slice(0, 120);
    const sync = () => {
      const v = clean(vm.value), pl = clean(vp.value);
      const t = ['Bonjour Perf&Diag, je souhaite un devis.'];
      if (v) t.push('Véhicule : ' + v);
      if (pl) t.push('Immatriculation : ' + pl);
      vgo.href = 'https://wa.me/' + cfg.wa + '?text=' + encodeURIComponent(t.join('\n'));
    };
    vp.addEventListener('input', () => { vp.value = vp.value.toUpperCase().replace(/[^A-Z0-9 -]/g, ''); sync(); });
    vm.addEventListener('input', sync);
    [vm, vp].forEach(i => i.addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); vgo.click(); } }));
    vgo.addEventListener('click', e => {
      if (!clean(vm.value) && !clean(vp.value)) {
        e.preventDefault();
        $('#v-msg').textContent = 'Indiquez votre véhicule (modèle ou immatriculation).';
        vm.focus();
      }
    });
    sync();
  }

  /* filtres réalisations */
  const fb = $$('.filters button'), jobs = $$('.job');
  fb.forEach(b => b.addEventListener('click', () => {
    fb.forEach(x => x.setAttribute('aria-pressed', String(x === b)));
    jobs.forEach(j => { j.hidden = !(b.dataset.f === 'all' || j.dataset.c === b.dataset.f); });
  }));

  /* formulaire de devis : prépare un message WhatsApp ou e-mail (aucune donnée stockée sur un serveur) */
  const f = $('#f');
  if (f) {
    const p = new URLSearchParams(location.search);
    const v = p.get('vehicule') || ['marque', 'modele', 'annee', 'energie'].map(k => p.get(k)).filter(Boolean).join(' ');
    if (v) $('#modele').value = v.slice(0, 120);
    if (p.get('pro')) { $('#tpro').checked = true; $('#besoin').value = 'Partenariat garage / pro'; }
    const svc = p.get('service'); if (svc) { const o = $$('#besoin option').find(o => o.value === svc); if (o) $('#besoin').value = svc; }
    $('#plaque').addEventListener('input', e => { e.target.value = e.target.value.toUpperCase().replace(/[^A-Z0-9 -]/g, ''); });
    const clean = s => String(s || '').replace(/[\u0000-\u001f\u007f]/g, ' ').trim().slice(0, 600);
    f.addEventListener('submit', ev => {
      ev.preventDefault();
      const d = new FormData(f), err = $('#err');
      if (d.get('site')) return; // champ piège anti-robots
      const nom = clean(d.get('nom')), tel = clean(d.get('tel'));
      if (!nom || !/^[+0-9 .()-]{8,20}$/.test(tel)) { err.textContent = 'Merci d’indiquer votre nom et un numéro de téléphone valide.'; return; }
      if (!clean(d.get('plaque')) && !clean(d.get('modele'))) { err.textContent = 'Indiquez la plaque ou le modèle du véhicule.'; return; }
      err.textContent = '';
      const t = ['Demande de devis Perf&Diag', 'Type : ' + clean(d.get('type')), 'Nom : ' + nom, 'Tél : ' + tel,
        'Plaque : ' + (clean(d.get('plaque')) || '-'), 'Véhicule : ' + (clean(d.get('modele')) || '-'),
        'Prestation : ' + clean(d.get('besoin')), 'Commune : ' + (clean(d.get('lieu')) || '-'),
        'Message : ' + (clean(d.get('msg')) || '-')].join('\n');
      $('#sw').href = 'https://wa.me/' + cfg.wa + '?text=' + encodeURIComponent(t);
      $('#sm').href = 'mailto:' + cfg.mail + '?subject=' + encodeURIComponent('Demande de devis - ' + clean(d.get('besoin'))) + '&body=' + encodeURIComponent(t);
      const s = $('#sent'); s.classList.add('on'); s.scrollIntoView({ block: 'center', behavior: 'smooth' }); $('#sw').focus({ preventScroll: true });
    });
  }
})();
