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

  /* sélecteur de véhicule */
  const CARS = {
    'Alfa Romeo': ['Giulietta', 'Giulia', 'Stelvio', 'Mito', 'Tonale'],
    'Audi': ['A1', 'A3', 'A4', 'A5', 'A6', 'Q2', 'Q3', 'Q5', 'Q7'],
    'BMW': ['Série 1', 'Série 2', 'Série 3', 'Série 4', 'Série 5', 'X1', 'X3', 'X5'],
    'Citroën': ['C1', 'C3', 'C3 Aircross', 'C4', 'C4 Picasso / SpaceTourer', 'C5 Aircross', 'Berlingo', 'Jumpy', 'Jumper'],
    'Dacia': ['Sandero', 'Duster', 'Logan', 'Jogger', 'Spring'],
    'DS': ['DS3', 'DS4', 'DS5', 'DS7'],
    'Fiat': ['500', '500X', 'Panda', 'Tipo', 'Punto', 'Doblo', 'Ducato'],
    'Ford': ['Fiesta', 'Focus', 'Kuga', 'Puma', 'Transit', 'Ranger'],
    'Hyundai': ['i10', 'i20', 'i30', 'Kona', 'Tucson'],
    'Jeep': ['Renegade', 'Compass', 'Cherokee', 'Wrangler'],
    'Kia': ['Picanto', 'Rio', 'Ceed', 'Sportage', 'Niro'],
    'Land Rover': ['Range Rover Evoque', 'Discovery Sport', 'Range Rover Sport', 'Defender'],
    'Mercedes': ['Classe A', 'Classe B', 'Classe C', 'Classe E', 'CLA', 'GLA', 'GLC', 'Vito', 'Sprinter'],
    'Mini': ['Cooper', 'Countryman', 'Clubman'],
    'Nissan': ['Micra', 'Juke', 'Qashqai', 'X-Trail', 'Navara'],
    'Opel': ['Corsa', 'Astra', 'Mokka', 'Crossland', 'Grandland', 'Vivaro'],
    'Peugeot': ['108', '208', '2008', '308', '3008', '508', '5008', 'Partner / Rifter', 'Expert', 'Boxer'],
    'Renault': ['Twingo', 'Clio', 'Captur', 'Mégane', 'Kadjar', 'Scénic', 'Austral', 'Kangoo', 'Trafic', 'Master'],
    'Seat': ['Ibiza', 'Leon', 'Arona', 'Ateca'],
    'Skoda': ['Fabia', 'Octavia', 'Superb', 'Kamiq', 'Karoq', 'Kodiaq'],
    'Suzuki': ['Swift', 'Vitara', 'Jimny', 'Ignis'],
    'Toyota': ['Aygo', 'Yaris', 'Corolla', 'C-HR', 'RAV4', 'Hilux'],
    'Volkswagen': ['Polo', 'Golf', 'T-Roc', 'Tiguan', 'Passat', 'Touran', 'Caddy', 'Transporter', 'Amarok'],
    'Volvo': ['XC40', 'XC60', 'XC90', 'V40', 'V60'],
    'Autre marque': ['Autre modèle']
  };
  const mk = $('#v-marque');
  if (mk) {
    const md = $('#v-modele'), yr = $('#v-annee'), en = $('#v-energie'), go = $('#v-go');
    const opt = (v, t = v) => { const o = document.createElement('option'); o.value = v; o.textContent = t; return o; };
    const reset = (sel, txt) => { sel.replaceChildren(opt('', txt)); sel.disabled = true; };
    Object.keys(CARS).forEach(b => mk.append(opt(b)));
    const now = new Date().getFullYear();
    const fillYears = () => { yr.replaceChildren(opt('', 'Choisir l’année…')); for (let y = now; y >= 1995; y--) yr.append(opt(String(y))); yr.disabled = false; };
    const update = () => {
      const ok = mk.value && md.value && yr.value && en.value;
      go.setAttribute('aria-disabled', String(!ok));
      const q = new URLSearchParams({ marque: mk.value, modele: md.value, annee: yr.value, energie: en.value });
      go.href = 'contact.html?' + q.toString() + '#devis';
    };
    mk.addEventListener('change', () => {
      reset(md, 'Choisir le modèle…'); reset(yr, 'En attente du modèle…'); en.disabled = true; en.value = '';
      if (mk.value) { (CARS[mk.value] || []).forEach(m => md.append(opt(m))); md.disabled = false; }
      update();
    });
    md.addEventListener('change', () => { if (md.value) fillYears(); else reset(yr, 'En attente du modèle…'); update(); });
    yr.addEventListener('change', () => { en.disabled = !yr.value; update(); });
    en.addEventListener('change', update);
    go.addEventListener('click', e => {
      if (go.getAttribute('aria-disabled') === 'true') {
        e.preventDefault();
        const first = [mk, md, yr, en].find(s => !s.value);
        $('#v-msg').textContent = 'Complétez les 4 champs pour continuer.';
        if (first && !first.disabled) first.focus();
      }
    });
    update();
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
    const v = ['marque', 'modele', 'annee', 'energie'].map(k => p.get(k)).filter(Boolean).join(' ');
    if (v) $('#modele').value = v.slice(0, 80);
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
