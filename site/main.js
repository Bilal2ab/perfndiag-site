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

  /* sélecteur de véhicule : Marque > Modèle > Version > Motorisation (données : data/vehicules.json) */
  const mk = $('#v-marque');
  if (mk && $('#v-version') && $('#v-moteur') && $('#v-res')) {
    const md = $('#v-modele'), vs = $('#v-version'), mo = $('#v-moteur'), go = $('#v-go'), res = $('#v-res'), msg = $('#v-msg');
    const opt = (v, t = v) => { const o = document.createElement('option'); o.value = v; o.textContent = t; return o; };
    const reset = (sel, txt) => { sel.replaceChildren(opt('', txt)); sel.disabled = true; };
    const el = (tag, cls, txt) => { const e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; };
    let DB = {};
    const keys = o => Object.keys(o || {}).filter(k => k[0] !== '_').sort((x, y) => x.localeCompare(y, 'fr'));
    const engine = () => ((DB[mk.value] || {})[md.value] || {})[vs.value]?.[Number(mo.value)];
    const show = () => {
      const e = mo.value !== '' ? engine() : null;
      go.setAttribute('aria-disabled', String(!e));
      if (!e) { res.hidden = true; go.href = 'contact.html#devis'; return; }
      const [nom, nrj, ch, nm, gch, gnm, prix] = e;
      const label = [mk.value, md.value, vs.value, nom].join(' ');
      const q = new URLSearchParams({ vehicule: label, service: 'Reprogrammation moteur' });
      go.href = 'contact.html?' + q + '#devis';
      res.replaceChildren();
      const head = el('div', 'vr-h');
      head.append(el('span', 'vr-k', mk.value + ' ' + md.value), el('span', 'vr-t', vs.value + ' · ' + nom + ' · ' + nrj));
      const row = (t, a, g, u) => {
        const r = el('div', 'vr-c'); r.append(el('span', 'vr-l', t));
        const v = el('b', null, a != null ? a + ' ' + u : '–'); r.append(v);
        r.append(el('span', 'vr-g', g != null && a != null ? '+' + g + ' ' + u + ' → ' + (a + g) + ' ' + u : 'Gain : sur devis'));
        return r;
      };
      const grid = el('div', 'vr-g3');
      grid.append(row('Puissance d’origine', ch, gch, 'ch'), row('Couple d’origine', nm, gnm, 'Nm'));
      const pr = el('div', 'vr-c'); pr.append(el('span', 'vr-l', 'Stage 1'), el('b', null, prix ? prix + ' € TTC' : 'Sur devis'), el('span', 'vr-g', 'Fichier d’origine sauvegardé'));
      grid.append(pr);
      const bt = el('div', 'btns');
      const a1 = el('a', 'btn p', 'Demander mon devis'); a1.href = go.href;
      const a2 = el('a', 'btn wa', 'WhatsApp'); a2.rel = 'noopener';
      a2.href = 'https://wa.me/' + cfg.wa + '?text=' + encodeURIComponent('Bonjour Perf&Diag, je souhaite un devis pour : ' + label);
      bt.append(a1, a2);
      res.append(head, grid, el('p', 'vr-n', 'Valeurs d’origine indicatives. Gains confirmés après lecture du calculateur.'), bt);
      res.hidden = false; msg.textContent = '';
    };
    const fill = (sel, list, txt) => { reset(sel, txt); list.forEach(([v, t]) => sel.append(opt(v, t))); sel.disabled = !list.length; };
    mk.addEventListener('change', () => {
      fill(md, keys(DB[mk.value]).map(k => [k, k]), 'Choisir le modèle…');
      reset(vs, 'En attente du modèle…'); reset(mo, 'En attente de la version…'); show();
    });
    md.addEventListener('change', () => {
      fill(vs, keys((DB[mk.value] || {})[md.value]).reverse().map(k => [k, k]), 'Choisir la version…');
      reset(mo, 'En attente de la version…'); show();
    });
    vs.addEventListener('change', () => {
      const l = (((DB[mk.value] || {})[md.value] || {})[vs.value] || []).map((e, i) => [String(i), e[0] + ' · ' + e[1]]);
      fill(mo, l, 'Choisir la motorisation…'); show();
    });
    mo.addEventListener('change', show);
    go.addEventListener('click', e => {
      if (go.getAttribute('aria-disabled') === 'true') {
        e.preventDefault();
        msg.textContent = 'Complétez les 4 champs, ou demandez directement un devis si votre véhicule n’est pas listé.';
        const first = [mk, md, vs, mo].find(s => !s.value && !s.disabled); if (first) first.focus();
      }
    });
    fetch('data/vehicules.json').then(r => r.json()).then(d => {
      DB = d; keys(DB).forEach(b => mk.append(opt(b)));
      mk.append(opt('Autre', 'Autre marque / non listé'));
    }).catch(() => { msg.textContent = 'Liste indisponible : demandez votre devis directement.'; });
    mk.addEventListener('change', () => { if (mk.value === 'Autre') { location.href = 'contact.html?service=Reprogrammation%20moteur#devis'; } });
    show();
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
