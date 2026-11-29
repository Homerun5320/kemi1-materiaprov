# Kunskapsbas för Joels AI-hjälp i Matte 5: begrepp och metoder, plus vilka metoder varje steg i facit använder.
# Kör: python3 hjalp_data.py (efter gen_q.py) -> glossary.json och q.json får fältet tg (taggar per steg).
import json, re

G = []
def g(i, keys, title, text):
    G.append(dict(id=i, k=keys, t=title, a=text))

g('mult', ['multiplikationsprincip', 'multiplicera', 'gånger', 'och-regel'], 'Multiplikationsprincipen',
  r'Om man gör flera val efter varandra multiplicerar man antalen: $a$ sätt och sedan $b$ sätt ger $a \cdot b$ sätt. Signalord: "och", "i steg".')
g('add', ['additionsprincip', 'addera', 'adderar', 'plus', 'dela upp i fall', 'fallen'], 'Additionsprincipen',
  r'Om man väljer mellan alternativ som utesluter varandra adderar man antalen. Delar man upp i fall räknar man varje fall för sig och adderar. Signalord: "eller".')
g('kompl', ['komplementmetod', 'minst en', 'minst ett', 'dra ifrån', 'drar ifrån', 'subtrahera', 'minus'], 'Komplementmetoden',
  r'Räkna alla möjligheter och dra ifrån dem som inte uppfyller villkoret. Bra vid "minst en": antalet med minst en = alla minus antalet med ingen.')
g('fak', ['fakultet', 'utropstecken', 'n!'], 'Fakultet',
  r'$n! = n \cdot (n-1) \cdots 2 \cdot 1$ är antalet sätt att ordna $n$ olika objekt i en rad. Per definition är $0! = 1$.')
g('perm', ['permutation', 'ordningen spelar roll', 'ordnat urval', 'p(n'], 'Permutation',
  r'Ett urval där ordningen spelar roll. Att välja $k$ av $n$ i ordning kan göras på $P(n,k) = \dfrac{n!}{(n-k)!} = n(n-1)\cdots(n-k+1)$ sätt.')
g('komb', ['kombination', 'ordningen spelar ingen roll', 'oordnat', 'grupp'], 'Kombination',
  r'Ett urval där ordningen inte spelar roll. Att välja $k$ av $n$ kan göras på $\binom{n}{k} = \dfrac{n!}{k!(n-k)!}$ sätt. Varje grupp om $k$ kan ordnas på $k!$ sätt, därför är $\binom{n}{k} = \dfrac{P(n,k)}{k!}$.')
g('binom', ['binomialkoefficient', 'över k', 'n över', 'binom'], 'Binomialkoefficient',
  r'$\binom{n}{k}$ läses "n över k" och är antalet sätt att välja $k$ av $n$ utan ordning. Exempel: $\binom{5}{2} = \dfrac{5 \cdot 4}{2 \cdot 1} = 10$.')
g('lika', ['lika objekt', 'likadana', 'samma bokstav', 'bokstäverna', 'dividera med fakultet'], 'Lika objekt',
  r'Om några objekt är lika går de inte att skilja åt. Därför dividerar man med fakulteten av antalet lika av varje sort: $\dfrac{n!}{a! \cdot b!}$.')
g('block', ['block', 'bredvid', 'tillsammans', 'intill'], 'Block',
  r'Objekt som ska stå bredvid varandra slås ihop till ett block. Ordna blocket som en enhet bland de andra, och multiplicera med antalet ordningar inne i blocket.')
g('rund', ['runt bord', 'runt ett bord', 'rotation', 'fixera', 'runda'], 'Runt ett bord',
  r'Rotationer räknas som samma placering. Fixera en person och ordna resten: $(n-1)!$ sätt för $n$ personer.')
g('urval', ['återläggning', 'upprepning', 'upprepas', 'får upprepas'], 'Med och utan återläggning',
  r'Med återläggning och ordning: $n^k$. Utan återläggning och med ordning: $P(n,k)$. Utan återläggning och utan ordning: $\binom{n}{k}$.')
g('villkor', ['villkor', 'första siffran', 'inte vara 0', 'krav'], 'Börja med villkoret',
  r'Fyll i den position som har ett krav först, till exempel att första siffran inte får vara 0. Om kraven påverkar varandra delar man upp i fall och adderar.')
g('sym', ['symmetri', 'symmetrin'], 'Symmetri',
  r'$\binom{n}{k} = \binom{n}{n-k}$: att välja vilka $k$ som är med är samma sak som att välja vilka $n-k$ som inte är med.')
g('pascal', ['pascal', 'triangel', 'pascals regel'], 'Pascals triangel',
  r'Varje tal är summan av de två talen snett ovanför: $\binom{n}{k} + \binom{n}{k+1} = \binom{n+1}{k+1}$. Rad $n$ består av $\binom{n}{0}, \binom{n}{1}, \dots, \binom{n}{n}$.')
g('binsats', ['binomialsats', 'utveckl', '(x+y)', '(a+b)'], 'Binomialsatsen',
  r'$(a+b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^k$. Koefficienterna är rad $n$ i Pascals triangel.')
g('allm', ['allmän term', 'allmänna termen', 'koefficient', 'koefficienten'], 'Allmänna termen',
  r'Termen med index $k$ i $(a+b)^n$ är $\binom{n}{k} a^{n-k} b^k$. Sätt in $a$ och $b$ med tecken och koefficienter, och välj $k$ så att exponenten blir den som efterfrågas.')
g('konst', ['konstantterm', 'konstant term', 'konstanta'], 'Konstantterm',
  r'Den term där $x$ inte finns kvar, alltså där exponenten för $x$ är 0. Skriv exponenten i den allmänna termen som ett uttryck i $k$ och sätt det lika med 0.')
g('lada', ['lådprincip', 'låda', 'lådor', 'föremål'], 'Lådprincipen',
  r'Om fler än $n$ föremål läggs i $n$ lådor finns det en låda med minst två föremål. Bestäm vad som är lådor och föremål, kontrollera att föremålen är fler och dra slutsatsen.')
g('ladgen', ['generella lådprincip', 'avrundat uppåt', 'ceil', 'takfunktion'], 'Generella lådprincipen',
  r'$N$ föremål i $k$ lådor ger en låda med minst $\lceil N/k \rceil$ föremål, där $\lceil \, \rceil$ betyder avrundat uppåt.')
g('varst', ['värsta fall', 'minst dra', 'minst ta', 'säkert', 'garantera'], 'Värsta fallet',
  r'Vid "hur många måste man minst ta för att säkert ..." tänker man sig så mycket otur som möjligt. Ta så många som går utan att lyckas, och lägg sedan till ett.')
g('union', ['union', 'unionen'], 'Union',
  r'$A \cup B$ är alla element som finns i $A$ eller $B$ (eller båda).')
g('snitt', ['snitt', 'snittet'], 'Snitt',
  r'$A \cap B$ är de element som finns i både $A$ och $B$.')
g('diff', ['differens', 'men inte i'], 'Differens',
  r'$A \setminus B$ är de element i $A$ som inte finns i $B$.')
g('kmang', ['komplementmängd', 'komplementet till', 'komplement till', 'a^c', 'universalmängd'], 'Komplement till en mängd',
  r'$A^c$ är de element i universalmängden $U$ som inte finns i $A$.')
g('delm', ['delmängd', 'tomma mängd'], 'Delmängder',
  r'Varje element är med eller inte, så en mängd med $n$ element har $2^n$ delmängder. Delmängder med exakt $k$ element: $\binom{n}{k}$.')
g('inkl', ['inklusion', 'exklusion', 'dubbelräkn', 'räknas två gånger', 'räknas dubbelt'], 'Inklusion-exklusion',
  r'$|A \cup B| = |A| + |B| - |A \cap B|$. Snittet dras ifrån eftersom det annars räknas två gånger. För tre mängder lägger man till de tre mängderna, drar ifrån de tre snitten två och två och lägger till snittet av alla tre.')
g('demorgan', ['de morgan', 'morgans'], 'De Morgans lagar',
  r'$(A \cup B)^c = A^c \cap B^c$ och $(A \cap B)^c = A^c \cup B^c$.')
g('golv', ['delbara med', 'delbar med', 'delbara tal', 'avrundat nedåt', 'heltalsdel'], 'Antal delbara tal',
  r'Antalet heltal från 1 till $N$ som är delbara med $d$ är $\lfloor N/d \rfloor$, alltså $N/d$ avrundat nedåt. Delbara med både 2 och 3 är samma sak som delbara med 6.')
g('ekv', ['ekvation', 'andragrad', 'pq-formel', 'lös ut'], 'Ekvationer med n',
  r'Förkorta fakulteterna eller skriv $\binom{n}{2} = \dfrac{n(n-1)}{2}$. Lös andragradsekvationen och välj den positiva lösningen, eftersom $n$ är ett antal.')
g('rest', ['rest', 'resten', 'division med'], 'Rester',
  r'Två tal med samma rest vid division med $m$ har en differens som är delbar med $m$. Resterna fungerar ofta som lådor i lådprincipen.')
g('poker', ['poker', 'kortlek', 'valör', 'kåk', 'fyrtal', 'stege', 'ess'], 'Pokerhänder',
  r'En hand är 5 av 52 kort: $\binom{52}{5}$. Kortleken har 13 valörer och 4 färger. Välj först valörerna, sedan färgerna, och multiplicera.')
g('diag', ['diagonal', 'hörn', 'polygon', 'n-hörning'], 'Diagonaler',
  r'En $n$-hörning har $\binom{n}{2}$ sträckor mellan hörnen. $n$ av dem är sidor, så antalet diagonaler är $\dfrac{n(n-3)}{2}$.')
g('rutnat', ['rutnät', 'vägar', 'steg åt höger'], 'Vägar i rutnät',
  r'En väg med $a$ steg åt höger och $b$ uppåt bestäms av vilka $b$ steg som går uppåt: $\binom{a+b}{b}$ vägar. Genom en viss punkt: vägar dit gånger vägar därifrån.')
g('grupper', ['grupper', 'dela in', 'inga namn', 'namnlösa'], 'Grupper utan namn',
  r'Räkna som om grupperna hade namn och dividera med antalet sätt att ordna de lika stora grupperna, till exempel $3!$ för tre grupper.')
g('hand', ['handskakning', 'skakar hand'], 'Handskakningar',
  r'Varje handskakning är ett par av personer, så $n$ personer ger $\binom{n}{2} = \dfrac{n(n-1)}{2}$ handskakningar.')

RULES = [  # (tagg, regex på stegets LaTeX-text i gemener)
    ('mult', r'multiplikationsprincip|\d \\cdot \d'),
    ('add', r'additionsprincip|addera|fallen|dela upp i|\d \+ \d'),
    ('kompl', r'komplement|minus|ta bort'),
    ('fak', r'\d!|n!|k!|fakultet'),
    ('perm', r'ordningen spelar roll|p\(\d|p\(n|i ordning'),
    ('komb', r'ordningen spelar ingen roll|välj \d+ av|kombination'),
    ('binom', r'\\binom'),
    ('lika', r'(?<!som )lika|två gånger var|förekommer två'),
    ('block', r'block'),
    ('rund', r'fixera|rotation|runt bordet'),
    ('villkor', r'villkor|inte är 0|inte vara 0|första siffran'),
    ('sym', r'symmetri'),
    ('pascal', r'pascal'),
    ('allm', r'allmän term'),
    ('konst', r'konstant term'),
    ('lada', r'lådor|låda'),
    ('ladgen', r'\\lceil'),
    ('varst', r'värsta fallet'),
    ('union', r'\\cup'),
    ('snitt', r'\\cap'),
    ('inkl', r'inklusion|- 8 - 6|snitten|snittet ska bort'),
    ('delm', r'delmängd'),
    ('golv', r'\\lfloor|delbara med'),
    ('ekv', r'n\^2'),
    ('rest', r'rest'),
    ('rutnat', r'höger|uppåt'),
    ('grupper', r'namn'),
    ('diag', r'diagonal|sidor'),
]

def tags(text):
    s = text.lower()
    return [t for t, rx in RULES if re.search(rx, s)]

if __name__ == '__main__':
    Q = json.load(open('q.json'))
    ids = {e['id'] for e in G}
    for q in Q:
        q['tg'] = [tags(st) for st in q['steps']]
        for tl in q['tg']:
            for t in tl: assert t in ids, t
    json.dump(Q, open('q.json', 'w'), ensure_ascii=False, indent=0)
    json.dump(G, open('glossary.json', 'w'), ensure_ascii=False, indent=0)
    untagged = sum(1 for q in Q for tl in q['tg'] if not tl)
    print('begrepp', len(G), 'steg utan metod:', untagged, 'av', sum(len(q['steps']) for q in Q))
