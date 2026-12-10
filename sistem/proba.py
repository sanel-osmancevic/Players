# Probna lista u senci (od 6.11.2026): pravilo iz bt_formula.py, prati se pored prave liste, bez uloga i bez uticaja na preporuke.
# Pravilo: glavna Maxbet linija (obe kvote), model 3-15 procentnih poena iznad tržišta (ostale kladionice bez marže), bez filtera istorije.
#   Model je sadašnji: šansa oko medijane (pomocno.MEDIJANA). Na kolima 9-10 ta grupa je prolazila 5.7 poena češće od tržišta
#   [+0.3, +11.4], a razlika preko 15 je bez prednosti (bt_pravila.py). Do 6.11.2026. 11:30 pravilo je bilo 3-10 na modelu oko proseka
#   (stara lista: prikupljeno/2026-11-06/proba_lista_stari_model.json). Granice su izabrane gledajući ta dva kola, pa lista služi
#   da se pravilo potvrdi ili odbaci na kolima koja tek dolaze.
# Igrač: jedna opklada (najveća razlika u opsegu); bez igrača koji ne igraju, upitnih i onih sa manje od 3 utakmice.
# Upis: proba_lista.json. Red se pamti kad prvi put uđe u opseg; do početka utakmice osvežava kvotu i razliku, a ako izađe iz opsega
# dobija ispala=True (ostaje zbog analize). Posle početka se ne menja, a rezultat se upisuje iz zapisnika (prikupljeno/rezultati/).
# Pravilo B (od 7.11.2026, korisnik): samo strana „manje“, Maxbet kvota bar 1.95 (sve linije sa obe kvote, i sporedne), model 3-15
#   poena iznad tržišta. Na kolima 9-10 (bt analiza 7.11.): 142 linije, prošlo 58.5% naspram tržišta 42.7%, profit +29% (oba kola
#   +28/+30). Pravilo je izvedeno iz tih kola, pa unazad (10. kolo) nije dokaz; prati se od 11. kola. Redovi imaju pravilo='B',
#   redovi bez polja su pravilo A. Od 7.11. B uključuje i „manje“ na povišenim linijama (kvota ispod 1.60): na kolima 9-10
#   „manje“ po kvoti ispod 1.60 prošlo 74% naspram 67% (+10%, oba kola), sporedne „manje“ uz model 3-15 iznad +27.5% (bt_sistem.py).
# Za praćenje (bez uticaja na pravila) redovi pamte poziciju (poz) i odstupanje minuta (minuti_sd): „manje“ kod centara (−12%)
#   i kod nestalnih minuta (sd 6+, −9%) bili su slabiji na kolima 9-10, uzorak mali.
# Pravilo C (od 7.11.2026, kontrola bez modela): „manje“ na svakoj sporednoj Maxbet liniji sa obe kvote (van 1.65-2.20), bez obzira
#   na model; po igraču sporedna linija najbliža glavnoj. Na kolima 9-10: 273 linije, +9.9%. Pokazuje da li prednost B dolazi od
#   modela ili samo od Maxbet cena sporednih linija. Redovi imaju pravilo='C'. Unazad: py -X utf8 proba.py --unazad-C=10
# Pravilo E (od 13.11.2026, Claude, „najsigurnije“): samo „manje“ na povišenim Maxbet linijama (kvota za „manje“ ispod 1.60),
#   samo poeni i asistencije (skokovi na kolima 9-11: 60%, -9%), model daje bar 60% za „manje“, bez centara (65%, -4%),
#   jedna opklada po igraču (najveća šansa modela). Na kolima 9-11 (bt_e.py, 13.11.): 95 opklada, prošlo 75%, +10% po kvoti,
#   u plusu u svakom kolu (+9%, +8%, +31%). Granice su izabrane gledajući ta kola, pa prava provera počinje od petka 13.11.
#   Kvota oko 1.50 traži bar 67% pogodaka da bi bilo u plusu. Redovi imaju pravilo='E'.
# Pravilo F (od 18.11.2026, Claude, „minutaža“): samo poeni „manje“ na glavnoj Maxbet liniji (po igraču kvota za „manje“ najbliža
#   1.85, u opsegu 1.40-2.30), igrač sa projekcijom bar 22 minuta; bez modela i bez tržišta. Na kolima 9-12 (bt_f.py, 18.11.):
#   214 opklada, prošlo 63%, +20% po kvoti, u plusu u svakom kolu (+8.8, +1.8, +17.2, +15.4); ispod 22 minuta „manje“ na poenima
#   gubi (18-20 min −18%, 20-22 min −9%). Granica 22 izabrana gledajući ta kola, pa prava provera počinje od 18.11. Redovi: pravilo='F'.
# Pravilo G (od 24.11.2026, Claude, „F očišćen“): opklada liste F, ali bez onih gde je Maxbet linija bar 0.3 poena IZNAD medijane
#   ostalih kladionica (kola 9-13: 53%, −3%; obrnuto, Maxbet ispod tržišta 66%, +29%, u plusu u svakom kolu: Maxbet je brži od
#   ostalih), bekovi samo uz model 60%+ za „manje“ (bekovi 55%, +5%; krila i centri 65%, +23%), i bez igrača kojima raste uloga
#   (veca_uloga; kad igrač odigra 5+ min više od projekcije „manje“ prolazi 30%). Na kolima 9-13 (bt_prolaz.py, 24.11.): 101 opklada
#   bez filtera uloge, 66%, +28%, plus u 4 od 5 kola. Izvedeno iz tih kola, prava provera od 24.11. Redovi: pravilo='G'.
# Pravilo H (od 10.12.2026, korisnik: „dodaj H“): isto što i F, ali skokovi „manje“ (glavna Maxbet linija, kvota za „manje“ najbliža
#   1.85 u opsegu 1.40-2.30, projekcija bar 22 minuta). Unazad na kolima 9-15 (10.12., proba.py --unazad-H): 148/267 (55%), +8.4 j.
#   (+3% po kvoti), plus u 3 od 7 kola; asistencije po istom pravilu −4%, pa nisu uzete. Prednost je mala, prava provera počinje od 16. kola. Redovi: pravilo='H'.
# Upotreba: py -X utf8 proba.py   (poziva ga osvezi.py posle preporuka)
#           py -X utf8 proba.py --unazad-B=10   (jednom: rekonstrukcija pravila B za kolo iz evidencija.json)
import math, os, re, glob, datetime, unicodedata
from pomocno import citaj, pisi, beograd
os.chdir(os.path.dirname(os.path.abspath(__file__)))
OD, DO = 0.03, 0.15
FAJL = 'proba_lista.json'
Phi = lambda z: .5 * (1 + math.erf(z / math.sqrt(2)))
K = {'Poeni': 'pts', 'Skokovi': 'reb', 'Asistencije': 'ast'}
def kljuc(n):
    n = unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower().replace("'", '')
    n = re.sub(r'\b(iv|iii|jr)\b', '', n); n = re.sub(r'\b[a-z]\b', '', n); return re.sub(r'[^a-z]', '', n)

KV_B, KV_B_NISKA = 1.95, 1.60   # B: kvota za „manje“ bar 1.95 (snižene linije) ili ispod 1.60 (povišene linije); od 7.11. i povišene
glavna = lambda kvv, kvm: 1.65 <= kvv <= 2.2 and 1.65 <= kvm <= 2.2
KV_E, MODEL_E = 1.60, 0.60
KV_F, MIN_F = (1.40, 2.30), 22
# 19.11.2026: lista D ugašena (stari model; „više“ na kolima 10-12 41%, −22.5%), stari redovi ostaju za pregled; ostale se prate
# 04.12.2026: liste A, B i C ugašene po želji korisnika (prate se samo E, F i G); stari redovi ostaju u proba_lista.json
AKTIVNE = 'EFGH'   # 10.12.2026: dodata H
MB_IZNAD_G, MODEL_BEK_G = 0.3, 0.60
def prolazi_F(smer, kv, kat, minuti):
    return smer == 'manje' and kat == 'Poeni' and KV_F[0] <= kv <= KV_F[1] and (minuti or 0) >= MIN_F
def prolazi_H(smer, kv, kat, minuti):
    return smer == 'manje' and kat == 'Skokovi' and KV_F[0] <= kv <= KV_F[1] and (minuti or 0) >= MIN_F
def prolazi_G(smer, kv, kat, minuti, poz, m, L, trz_med, veca=False):
    if not prolazi_F(smer, kv, kat, minuti) or veca: return False
    if trz_med is not None and L - trz_med > MB_IZNAD_G: return False
    return poz != 'G' or m >= MODEL_BEK_G
def samo_G(redovi):   # G: prvo glavna linija kao u F (kvota za „manje“ najbliža 1.85), pa filteri; ako glavna ne prođe, igrač ne ulazi
    return [{k: v for k, v in r.items() if k != '_g'} for r in redovi if r.get('_g')]
def prolazi_E(smer, m, kv, kat, poz):
    return smer == 'manje' and kv < KV_E and m >= MODEL_E and kat != 'Skokovi' and poz != 'C'
def prolazi(pravilo, smer, d, kv, kvv=None, kvm=None):
    if pravilo == 'C': return smer == 'manje' and not glavna(kvv, kvm)   # C: bez modela, svaka sporedna linija sa obe kvote
    if not (OD <= d < DO): return False
    return pravilo in ('A', 'D') or (smer == 'manje' and (kv >= KV_B or kv < KV_B_NISKA))
# D (od 7.11.2026): isto pravilo kao A, ali na starom modelu (medijana bez povlačenja ka tržištu, polje {k}_med_model);
#   dosadašnji redovi liste A za 10. kolo su prebačeni u D, a A za 10. kolo je izračunat unazad novim modelom.
# izbor jedne opklade po igraču: A, B i D najveća razlika model − tržište; C sporedna linija najbliža glavnoj (kvota za „manje“ najbliža 1.90)
ocena = lambda pravilo, d, kv, m=None: -abs(kv - 1.9) if pravilo == 'C' else m if pravilo == 'E' else -abs(kv - 1.85) if pravilo in 'FGH' else d
BEZ_TRZ = 'FGH'   # pravila kojima tržište nije uslov (F i H ga ne koriste, G samo kad postoji)

def kandidati(kvote, igraci, pravilo='A'):
    ig = {r['igrac']: r for r in igraci}; najb = {}; oc = {}
    for x in kvote:
        r = ig.get(x['igrac'])
        if not r or not x.get('kvota_vise') or not x.get('kvota_manje') or (x.get('trz_vise') is None and pravilo not in BEZ_TRZ): continue
        if r['status'] != 'Igra' or r.get('utakmice', 9) < 3: continue
        k = K[x['kategorija']]; L = float(x['linija'])
        med = r.get(f'{k}_med_model', r.get(f'{k}_med')) if pravilo == 'D' else r.get(f'{k}_med')
        pm = 1 - Phi((math.floor(L) + .5 - (med if med is not None else r[f'{k}_proj'])) / r[f'{k}_sd'])   # oko medijane, kao u preporukama
        tv = x.get('trz_vise')
        for smer, m, t, kv in (('više', pm, tv, x['kvota_vise']), ('manje', 1 - pm, None if tv is None else 1 - tv, x['kvota_manje'])):
            d = None if t is None else m - t
            o = ocena(pravilo, d, kv, m)
            ok = (prolazi_H(smer, kv, x['kategorija'], r.get('minuti_proj')) if pravilo == 'H' else prolazi_F(smer, kv, x['kategorija'], r.get('minuti_proj')) if pravilo in 'FG' else prolazi_E(smer, m, kv, x['kategorija'], r.get('poz')) if pravilo == 'E'
                  else prolazi(pravilo, smer, d, kv, x['kvota_vise'], x['kvota_manje']))
            if ok and (x['igrac'] not in najb or o > oc[x['igrac']]):
                oc[x['igrac']] = o
                najb[x['igrac']] = dict(**({'pravilo': pravilo} if pravilo != 'A' else {}), kolo=x['kolo'], termin=r['termin'], utakmica=r['utakmica'], igrac=x['igrac'], tim=r['tim'], kategorija=x['kategorija'],
                    linija=L, smer=smer, opklada=f"{x['kategorija'].lower()} {smer} {L:g}", kvota=kv, model=round(m, 3), trziste=None if t is None else round(t, 3), razlika=None if d is None else round(d, 3),
                    knjige=x.get('trz_knjige'), rizik=r.get('iskljuci'), poz=r.get('poz'), minuti_sd=r.get('minuti_sd'), minuti=r.get('minuti_proj'),
                    **({'_g': prolazi_G(smer, kv, x['kategorija'], r.get('minuti_proj'), r.get('poz'), m, L, x.get('trz_medijana'), bool(r.get('veca_uloga')))} if pravilo == 'G' else {}))
    return samo_G(najb.values()) if pravilo == 'G' else list(najb.values())

def azuriraj(sada=None):
    sada = sada or beograd()
    lista = citaj(FAJL) if os.path.exists(FAJL) else []
    kolo = citaj('kolo.json'); IME = {}
    start = {}
    for h, a, t, u in kolo['games']: start[t] = datetime.datetime.fromisoformat(u.replace('Z', '+00:00'))
    pocela = lambda r: (s := start.get(r['termin'])) is not None and s <= sada
    kv, ig = citaj('kvote_pet.json'), citaj('igraci2.json')
    sad = {(p, c['igrac'], c['kategorija'], c['linija'], c['smer']): c for p in AKTIVNE for c in kandidati(kv, ig, p)}
    vreme = sada.strftime('%d.%m. %H:%M'); po_kljucu = {(r.get('pravilo', 'A'), r['kolo'], r['igrac'], r['kategorija'], r['linija'], r['smer']): r for r in lista}
    for r in lista:   # postojeći, nepočeti: osveži ili označi da su ispali
        if r.get('unazad') or pocela(r) or r['kolo'] != kolo['kolo'] or r.get('pravilo', 'A') not in AKTIVNE: continue
        c = sad.get((r.get('pravilo', 'A'), r['igrac'], r['kategorija'], r['linija'], r['smer']))
        if c: r.update(kvota=c['kvota'], model=c['model'], trziste=c['trziste'], razlika=c['razlika'], rizik=c['rizik'], poz=c['poz'], minuti_sd=c['minuti_sd'], minuti=c['minuti'], ispala=False, poslednje=vreme)
        else: r['ispala'] = True
    for c in sad.values():
        if (c.get('pravilo', 'A'), c['kolo'], c['igrac'], c['kategorija'], c['linija'], c['smer']) in po_kljucu or pocela(c): continue
        lista.append(dict(c, kvota_prva=c['kvota'], zapamceno=vreme, poslednje=vreme, ispala=False, rezultat=None, ishod=None))
    oceni(lista)
    pisi(lista, FAJL, ensure_ascii=False)
    return lista

def oceni(lista):
    R = {}
    for f in glob.glob(os.path.join('prikupljeno', 'rezultati', 'kolo*_*.json')):
        k = int(os.path.basename(f)[4:].split('_')[0])
        for n, mn, p, rb, a in citaj(f):
            l, fn = (n.split(', ', 1) + [''])[:2]; R[(k, kljuc(fn + ' ' + l))] = dict(min=mn, Poeni=p, Skokovi=rb, Asistencije=a)
    # utakmica je gotova ako je bar jedna opklada sa nje ocenjena iz zapisnika; igrač kog tada nema u zapisniku nije bio u sastavu
    # (od 11.11.2026: D. Washington 5.11. je ostajao „otvoren“ jer nije bio ni u zapisniku)
    gotove = {(r['kolo'], r['utakmica']) for r in lista if (r['kolo'], kljuc(r['igrac'])) in R}
    for r in lista:
        if r.get('ishod'): continue
        x = R.get((r['kolo'], kljuc(r['igrac'])))
        if not x:
            if (r['kolo'], r['utakmica']) in gotove: r.update(rezultat=None, ishod='nije igrao')
            continue
        if not x['min']: r.update(rezultat=None, ishod='nije igrao'); continue
        v = x[r['kategorija']]; r['rezultat'] = v
        r['ishod'] = 'prošlo' if (v > r['linija'] if r['smer'] == 'više' else v < r['linija']) else 'palo'

def unazad(kolo, P='B'):
    # iz evidencija.json (poslednje stanje linija pred utakmicu), šansa oko medijane kao u bt analizi; samo igrači sa statusom Igra
    from pomocno import MEDIJANA, medijana_modela
    C = citaj('tezine.json')['c']; lista = citaj(FAJL)
    # B i C: prethodna rekonstrukcija se briše i računa ponovo; A i D: samo dani za koje lista još nema redova (živi redovi ostaju)
    if P in 'BCEFGH': lista = [r for r in lista if not (r.get('pravilo') == P and r['kolo'] == kolo and r.get('unazad'))]
    ima_dan = {r['termin'].split()[0] for r in lista if r.get('pravilo', 'A') == P and r['kolo'] == kolo}
    ter = {}
    for r in citaj('zapamceno.json'):
        if r.get('kolo') == kolo and r.get('utakmica'): ter[r['utakmica']] = r['termin']
    for r in citaj('igraci2.json'):
        if r.get('kolo') == kolo: ter.setdefault(r['utakmica'], r['termin'])
    najb = {}; oc = {}
    for e in citaj('evidencija.json'):
        if e['kolo'] != kolo or e.get('status') != 'Igra' or not e.get('kvota_manje') or (e.get('trz_vise') is None and P not in BEZ_TRZ): continue
        if e['dan'] in ima_dan: continue
        L = e['linija']; kk = K[e['kategorija']]
        mu = e['proj'] + MEDIJANA[kk] if P == 'D' else medijana_modela(e['proj'], kk, e.get('trz_medijana'))
        pm = 1 - Phi((math.floor(L) + .5 - mu) / (e['sd'] * C)); k = (e['dan'], e['igrac'])
        tv = e.get('trz_vise')
        for smer, m, t, kv in (('više', pm, tv, e['kvota_vise']), ('manje', 1 - pm, None if tv is None else 1 - tv, e['kvota_manje'])):
          if not kv: continue
          d = None if t is None else m - t; o = ocena(P, d, kv, m)
          ok = (prolazi_H(smer, kv, e['kategorija'], e.get('minuti_proj')) if P == 'H' else prolazi_F(smer, kv, e['kategorija'], e.get('minuti_proj')) if P in 'FG' else prolazi_E(smer, m, kv, e['kategorija'], e.get('poz')) if P == 'E'
                else prolazi(P, smer, d, kv, e['kvota_vise'], e['kvota_manje']))
          if ok and (k not in najb or o > oc[k]):
            oc[k] = o
            najb[k] = dict(**({'pravilo': P} if P != 'A' else {}), kolo=kolo, termin=ter.get(e['utakmica'], e['dan']), utakmica=e['utakmica'], igrac=e['igrac'], tim=e['tim'], kategorija=e['kategorija'],
                linija=L, smer=smer, opklada=f"{e['kategorija'].lower()} {smer} {L:g}", kvota=kv, model=round(m, 3), trziste=None if t is None else round(t, 3), razlika=None if d is None else round(d, 3),
                knjige=None, rizik=None, poz=e.get('poz'), minuti_sd=e.get('minuti_sd'), minuti=e.get('minuti_proj'), kvota_prva=kv, zapamceno='unazad', poslednje='unazad', ispala=False, rezultat=None, ishod=None, unazad=True,
                **({'_g': prolazi_G(smer, kv, e['kategorija'], e.get('minuti_proj'), e.get('poz'), m, L, e.get('trz_medijana'))} if P == 'G' else {}))
    if P == 'G': najb = dict(enumerate(samo_G(najb.values())))
    lista += najb.values(); oceni(lista); pisi(lista, FAJL, ensure_ascii=False)
    print(f'Pravilo {P} unazad za {kolo}. kolo: {len(najb)} opklada')

if __name__ == '__main__':
    import sys
    a = [x for x in sys.argv if x.startswith('--unazad-')]
    for x in a: unazad(int(x.split('=')[1]), x[len('--unazad-')])
    L = citaj(FAJL) if a else azuriraj()
    for p in 'ABCDEFGH':
        M = [r for r in L if r.get('pravilo', 'A') == p and not r.get('ispala')]
        otv = [r for r in M if not r.get('ishod')]; gotove = [r for r in M if r.get('ishod') in ('prošlo', 'palo')]
        pr = sum(r['kvota'] - 1 if r['ishod'] == 'prošlo' else -1 for r in gotove)
        print(f"Probna lista {p}: otvoreno {len(otv)}, završeno {len(gotove)}, prošlo {sum(r['ishod'] == 'prošlo' for r in gotove)}, profit uz 1 po opkladi {pr:+.2f}")
