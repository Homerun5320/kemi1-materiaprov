# Matte 5, delprov 2 (kap 2.1-2.3): frågebanken. Kör: python3 gen_q.py -> q.json (LaTeX, renderas av build.js).
# Varje uppgift: nivå (E/C/A), område, calc (True = miniräknare tillåten), steg för steg-facit.
# Räknefacit kontrolleras med uppräkning i verify.py.
import json
Q = []

def N(i, l, t, calc, q, ans, unit, steps, tol=0, show=None):
    d = dict(id=i, l=l, t=t, ty='num', calc=calc, q=q, ans=ans, tol=tol, unit=unit, steps=steps)
    if show: d['show'] = show
    Q.append(d)

def O(i, l, t, calc, q, steps, p):
    Q.append(dict(id=i, l=l, t=t, ty='open', calc=calc, q=q, steps=steps, p=p))

# ================= MUL: multiplikations- och additionsprincipen
N('mu1', 'E', 'MUL', False, r'En restaurang har 3 förrätter, 4 varmrätter och 2 efterrätter. Hur många olika middagar med en rätt av varje sort kan man välja?', 24, 'middagar',
  [r'Ett val i varje steg: förrätt, varmrätt och efterrätt.', r'Multiplikationsprincipen: $3 \cdot 4 \cdot 2 = 24$.'])
N('mu2', 'E', 'MUL', False, r'En kod består av fyra siffror (0 till 9), och siffror får upprepas. Hur många olika koder finns det?', 10000, 'koder',
  [r'Fyra positioner med 10 möjliga siffror på varje.', r'$10 \cdot 10 \cdot 10 \cdot 10 = 10^4 = 10\,000$.'])
N('mu3', 'E', 'MUL', False, r'Klass A har 28 elever och klass B har 24 elever. På hur många sätt kan man välja en representant som går i A eller B?', 52, 'sätt',
  [r'Representanten kommer från A eller från B, inte båda.', r'Additionsprincipen: $28 + 24 = 52$.'])
N('mu4', 'C', 'MUL', True, r'En registreringsskylt har tre bokstäver följda av tre siffror. Det finns 23 bokstäver och 10 siffror att välja bland, och tecken får upprepas. Hur många skyltar finns det?', 12167000, 'skyltar',
  [r'Bokstäverna: $23^3$ sätt. Siffrorna: $10^3$ sätt.', r'$23^3 \cdot 10^3 = 12\,167 \cdot 1\,000 = 12\,167\,000$.'])
N('mu5', 'C', 'MUL', False, r'Hur många tresiffriga tal (100 till 999) är jämna?', 450, 'tal',
  [r'Första siffran: 1 till 9, alltså 9 sätt.', r'Mittsiffran: 0 till 9, alltså 10 sätt.', r'Sista siffran: 0, 2, 4, 6 eller 8, alltså 5 sätt.', r'$9 \cdot 10 \cdot 5 = 450$.'])
N('mu6', 'C', 'MUL', False, r'Hur många positiva delare har talet 360? Ledtråd: $360 = 2^3 \cdot 3^2 \cdot 5$.', 24, 'delare',
  [r'En delare har formen $2^a \cdot 3^b \cdot 5^c$.', r'$a$: 0 till 3 (4 val), $b$: 0 till 2 (3 val), $c$: 0 till 1 (2 val).', r'$4 \cdot 3 \cdot 2 = 24$.'])
N('mu7', 'C', 'MUL', False, r'Man kastar två vanliga tärningar. Hur många av de 36 utfallen ger summan 7 eller summan 11?', 8, 'utfall',
  [r'Summan 7: (1,6), (2,5), (3,4), (4,3), (5,2), (6,1), alltså 6 utfall.', r'Summan 11: (5,6) och (6,5), alltså 2 utfall.', r'Additionsprincipen: $6 + 2 = 8$.'])
N('mu8', 'C', 'MUL', False, r'Hur många fyrsiffriga tal (1000 till 9999) är delbara med 5?', 1800, 'tal',
  [r'Delbart med 5: sista siffran är 0 eller 5, alltså 2 sätt.', r'Första siffran: 9 sätt. De två mittersta: 10 sätt var.', r'$9 \cdot 10 \cdot 10 \cdot 2 = 1\,800$.'])
N('mu9', 'C', 'MUL', False, r'Ett lag har 12 spelare. På hur många sätt kan man välja en kapten och en vicekapten (olika personer)?', 132, 'sätt',
  [r'Kapten: 12 sätt. Vicekapten: 11 sätt, eftersom det är en annan person.', r'$12 \cdot 11 = 132$.'])
N('mu10', 'C', 'MUL', False, r'Hur många av heltalen 1 till 999 innehåller minst en siffra 7?', 271, 'tal',
  [r'Räkna med komplementet: tal utan någon 7:a.', r'Skriv talen som 000 till 999. Varje siffra kan väljas på 9 sätt (inte 7): $9^3 = 729$.', r'Ta bort 000, som inte är med: $729 - 1 = 728$ tal utan 7:a.', r'Med minst en 7:a: $999 - 728 = 271$.'])
N('mu11', 'C', 'MUL', False, r'Hur många av de positiva delarna till 720 är jämna? Ledtråd: $720 = 2^4 \cdot 3^2 \cdot 5$.', 24, 'delare',
  [r'En delare har formen $2^a \cdot 3^b \cdot 5^c$.', r'Jämn delare: $a \geq 1$, alltså $a$ = 1 till 4 (4 val).', r'$b$: 3 val och $c$: 2 val.', r'$4 \cdot 3 \cdot 2 = 24$.'])
N('mu12', 'C', 'MUL', False, r'Hur många fyrsiffriga tal (1000 till 9999) har minst två likadana siffror?', 4464, 'tal',
  [r'Räkna med komplementet: tal med fyra olika siffror.', r'Fyra olika siffror: $9 \cdot 9 \cdot 8 \cdot 7 = 4\,536$ (första siffran är inte 0).', r'Alla fyrsiffriga tal: $9\,000$.', r'$9\,000 - 4\,536 = 4\,464$.'])
N('mu13', 'A', 'MUL', False, r'Hur många av heltalen 1 till 10 000 innehåller siffran 1 exakt en gång?', 2917, 'tal',
  [r'Skriv talen 0 till 9999 med fyra siffror, 0000 till 9999.', r'Välj positionen för 1:an: 4 sätt.', r'De tre andra positionerna: vilken siffra som helst utom 1, $9^3 = 729$ sätt.', r'$4 \cdot 729 = 2\,916$. Talet 0000 har ingen 1:a och påverkar inte.', r'10 000 har också exakt en 1:a: $2\,916 + 1 = 2\,917$.'])
N('mu14', 'A', 'MUL', False, r'En trappa har 10 steg. Du tar ett eller två steg åt gången. På hur många sätt kan du gå upp för trappan?', 89, 'sätt',
  [r'Dela upp i fall efter antalet dubbelsteg $k$. Då tar man $10 - k$ kliv totalt.', r'Välj vilka av de $10 - k$ kliven som är dubbla: $\binom{10-k}{k}$ sätt.', r'$k = 0, 1, 2, 3, 4, 5$ ger $1 + 9 + 28 + 35 + 15 + 1$.', r'Additionsprincipen: $89$.'])
N('mu15', 'C', 'MUL', False, r'En kod består av fyra siffror (0 till 9), och siffror får upprepas. Hur många koder innehåller minst en nolla?', 3439, 'koder',
  [r'Räkna med komplementet: koder utan nolla.', r'Alla koder: $10^4 = 10\,000$. Utan nolla: $9^4 = 6\,561$.', r'$10\,000 - 6\,561 = 3\,439$.'])
O('re1', 'C', 'MUL', False, r'Förklara additionsprincipen och multiplikationsprincipen med var sitt eget exempel. Hur vet man vilken som ska användas?',
  [r'Additionsprincipen: ett val mellan alternativ som utesluter varandra ("eller"). Exempel: en av 5 böcker eller en av 3 filmer ger $5 + 3 = 8$ val.',
   r'Multiplikationsprincipen: flera val efter varandra ("och"). Exempel: en av 4 tröjor och en av 3 byxor ger $4 \cdot 3 = 12$ kombinationer.',
   r'Ett val av en sort eller en annan ger addition. Flera val i steg ger multiplikation.'],
  [r'Förklarar additionsprincipen (eller, alternativ som utesluter varandra) med exempel', r'Förklarar multiplikationsprincipen (och, val i steg) med exempel', r'Förklarar hur man avgör vilken som ska användas'])

# ================= PER: permutationer
N('pe1', 'E', 'PER', False, r'På hur många olika sätt kan 5 personer stå på rad?', 120, 'sätt',
  [r'5 olika personer ordnas: $5!$.', r'$5! = 5 \cdot 4 \cdot 3 \cdot 2 \cdot 1 = 120$.'])
N('pe2', 'E', 'PER', False, r'Åtta löpare springer ett lopp utan dött lopp. På hur många olika sätt kan guld, silver och brons delas ut?', 336, 'sätt',
  [r'Ordningen spelar roll: guld, sedan silver, sedan brons.', r'$8 \cdot 7 \cdot 6 = 336$.'])
N('pe3', 'E', 'PER', False, r'I en förening med 10 medlemmar ska man välja ordförande, sekreterare och kassör (olika personer). På hur många sätt kan det göras?', 720, 'sätt',
  [r'Posterna är olika, så ordningen spelar roll.', r'$10 \cdot 9 \cdot 8 = 720$.'])
N('pe4', 'C', 'PER', False, r'Hur många olika ord (även utan betydelse) kan man bilda av bokstäverna i ordet BANAN?', 30, 'ord',
  [r'5 bokstäver, varav två A och två N.', r'Dividera med ordningarna av de lika bokstäverna: $\dfrac{5!}{2! \cdot 2!} = \dfrac{120}{4} = 30$.'])
N('pe5', 'C', 'PER', False, r'Fem personer ska stå på rad, och två av dem, Alma och Bo, vill stå bredvid varandra. På hur många sätt kan de ställa sig?', 48, 'sätt',
  [r'Låt Alma och Bo bilda ett block. Då ordnas 4 enheter: $4! = 24$.', r'Inom blocket finns 2 ordningar.', r'$24 \cdot 2 = 48$.'])
N('pe6', 'C', 'PER', False, r'Hur många femsiffriga tal kan bildas av siffrorna 1, 2, 3, 4, 5 och 6 om ingen siffra används mer än en gång och talet ska vara udda?', 360, 'tal',
  [r'Udda tal: sista siffran är 1, 3 eller 5, alltså 3 sätt.', r'De fyra första platserna fylls med 4 av de 5 siffror som är kvar: $5 \cdot 4 \cdot 3 \cdot 2 = 120$.', r'$3 \cdot 120 = 360$.'])
N('pe7', 'C', 'PER', False, r'Sex personer ska sitta vid ett runt bord. Placeringar som bara skiljer sig genom en rotation räknas som lika. Hur många placeringar finns det?', 120, 'placeringar',
  [r'Rotationer räknas som lika, så fixera en person.', r'De andra 5 ordnas: $5! = 120$.'])
N('pe8', 'C', 'PER', True, r'Hur många olika ord kan man bilda av alla bokstäverna i MATEMATIK? Bokstäverna M, A och T finns två gånger var.', 45360, 'ord',
  [r'9 bokstäver där M, A och T finns två gånger var.', r'$\dfrac{9!}{2! \cdot 2! \cdot 2!} = \dfrac{362\,880}{8} = 45\,360$.'])
N('pe9', 'E', 'PER', False, r'Beräkna $\dfrac{10!}{8!}$.', 90, '',
  [r'Skriv $10! = 10 \cdot 9 \cdot 8!$.', r'Förkorta bort $8!$: $10 \cdot 9 = 90$.'])
N('pe10', 'E', 'PER', False, r'På hur många sätt kan man ställa 7 olika böcker i rad i en bokhylla?', 5040, 'sätt',
  [r'Alla 7 böcker ordnas: $7!$.', r'$7! = 5\,040$.'])
N('pe11', 'E', 'PER', True, r'Ett band har 12 låtar och ska spela 5 av dem på en konsert. Hur många låtlistor finns det, om ordningen spelar roll?', 95040, 'låtlistor',
  [r'Ordningen spelar roll och ingen låt spelas två gånger: $P(12,5)$.', r'$12 \cdot 11 \cdot 10 \cdot 9 \cdot 8 = 95\,040$.'])
N('pe12', 'C', 'PER', False, r'Bestäm det positiva heltalet $n$ som uppfyller $\dfrac{n!}{(n-2)!} = 56$.', 8, '',
  [r'Förkorta: $\dfrac{n!}{(n-2)!} = n(n-1)$.', r'$n(n-1) = 56$ ger $n^2 - n - 56 = 0$.', r'$n = 8$ eller $n = -7$. Positivt: $n = 8$.'])
N('pe13', 'C', 'PER', True, r'Hur många olika ord (även utan betydelse) kan man bilda av alla bokstäverna i ordet ABRAKADABRA?', 83160, 'ord',
  [r'11 bokstäver: fem A, två B, två R, ett K och ett D.', r'$\dfrac{11!}{5! \cdot 2! \cdot 2!} = \dfrac{39\,916\,800}{480} = 83\,160$.'])
N('pe14', 'C', 'PER', False, r'Sju personer, bland dem Anna och Ben, ska stå i en kö. På hur många sätt kan de ställa sig om Anna och Ben inte får stå bredvid varandra?', 3600, 'sätt',
  [r'Räkna med komplementet: alla köer minus köerna där de står bredvid varandra.', r'Alla köer: $7! = 5\,040$.', r'Bredvid varandra (block): $6! \cdot 2 = 1\,440$.', r'$5\,040 - 1\,440 = 3\,600$.'])
N('pe15', 'C', 'PER', False, r'Fem pojkar och tre flickor ska sitta på en bänkrad med åtta platser. På hur många sätt kan de sätta sig om de tre flickorna ska sitta bredvid varandra?', 4320, 'sätt',
  [r'Flickorna bildar ett block. 6 enheter ordnas: $6! = 720$.', r'Inom blocket: $3! = 6$ ordningar.', r'$720 \cdot 6 = 4\,320$.'])
N('pe16', 'C', 'PER', False, r'Hur många fyrsiffriga tal (1000 till 9999) har fyra olika siffror?', 4536, 'tal',
  [r'Börja med villkoret: första siffran är inte 0, alltså 9 sätt.', r'Andra siffran: 9 sätt (nu får 0 användas). Tredje: 8. Fjärde: 7.', r'$9 \cdot 9 \cdot 8 \cdot 7 = 4\,536$.'])
N('pe17', 'C', 'PER', False, r'Hur många fyrsiffriga tal med fyra olika siffror är större än 5000?', 2520, 'tal',
  [r'Första siffran är 5, 6, 7, 8 eller 9, alltså 5 sätt.', r'De tre andra väljs i ordning bland de 9 siffror som är kvar: $9 \cdot 8 \cdot 7$.', r'$5 \cdot 9 \cdot 8 \cdot 7 = 2\,520$.'])
N('pe18', 'C', 'PER', False, r'Sex personer, bland dem ett par, ska sitta vid ett runt bord. Placeringar som bara skiljer sig genom en rotation räknas som lika. På hur många sätt kan de sitta om paret ska sitta bredvid varandra?', 48, 'sätt',
  [r'Paret bildar ett block. 5 enheter runt bordet: $(5-1)! = 24$.', r'Inom blocket: 2 ordningar.', r'$24 \cdot 2 = 48$.'])
N('pe19', 'C', 'PER', False, r'Tio löpare tävlar om guld, silver och brons, och dött lopp förekommer inte. På hur många sätt kan medaljerna fördelas om Lisa, en av löparna, får en medalj?', 216, 'sätt',
  [r'Lisas medalj: 3 sätt.', r'De två andra medaljerna i ordning bland de 9 andra: $9 \cdot 8 = 72$.', r'$3 \cdot 72 = 216$.'])
N('pe20', 'C', 'PER', False, r'Man har 3 röda, 2 blå och 1 gul flagga, och flaggor med samma färg ser likadana ut. Hur många olika signaler kan man göra genom att hänga upp alla sex i en rad?', 60, 'signaler',
  [r'6 flaggor: 3 lika röda, 2 lika blå och 1 gul.', r'$\dfrac{6!}{3! \cdot 2! \cdot 1!} = \dfrac{720}{12} = 60$.'])
N('pe21', 'A', 'PER', False, r'Hur många olika ord kan man bilda av alla bokstäverna i MISSISSIPPI om de fyra S:en ska stå tillsammans?', 840, 'ord',
  [r'Bokstäverna: ett M, fyra I, fyra S och två P. Låt SSSS vara ett block.', r'Enheterna är M, fyra I, två P och blocket, totalt 8.', r'$\dfrac{8!}{4! \cdot 2!} = \dfrac{40\,320}{48} = 840$.'])
N('pe22', 'A', 'PER', False, r'Fyra par, alltså åtta personer, ska sitta på en rad. På hur många sätt kan de sitta om varje par ska sitta bredvid varandra?', 384, 'sätt',
  [r'Varje par blir ett block: 4 block ger $4! = 24$ ordningar.', r'Varje par kan sitta på 2 sätt: $2^4 = 16$.', r'$24 \cdot 16 = 384$.'])
N('pe23', 'A', 'PER', False, r'Siffrorna 1, 2, 3, 4 och 5 ordnas i en följd. I hur många följder står 1 någonstans före 2 (inte nödvändigtvis direkt före)?', 60, 'följder',
  [r'Alla följder: $5! = 120$.', r'Byt plats på 1 och 2: varje följd med 1 före 2 hör ihop med exakt en följd med 2 före 1.', r'Därför är det hälften: $120 / 2 = 60$.'])
N('pe24', 'A', 'PER', False, r'Hur många femsiffriga tal med fem olika siffror är delbara med 5?', 5712, 'tal',
  [r'Delbart med 5: sista siffran är 0 eller 5. Dela upp i två fall.', r'Sista siffran 0: de fyra första väljs bland 1 till 9: $9 \cdot 8 \cdot 7 \cdot 6 = 3\,024$.', r'Sista siffran 5: första siffran får inte vara 0 eller 5 (8 sätt), sedan $8 \cdot 7 \cdot 6$: $8 \cdot 8 \cdot 7 \cdot 6 = 2\,688$.', r'Addera fallen: $3\,024 + 2\,688 = 5\,712$.'])
O('pe25', 'A', 'PER', False, r'Förklara varför $n$ personer kan placeras på $(n-1)!$ sätt runt ett runt bord, om placeringar som bara skiljer sig genom en rotation räknas som lika. Förklara också varför man definierar $0! = 1$.',
  [r'I en rad kan $n$ personer ordnas på $n!$ sätt.', r'Varje bordsplacering motsvarar $n$ radordningar, en för varje rotation: $\dfrac{n!}{n} = (n-1)!$.',
   r'$P(n,n) = \dfrac{n!}{0!}$ ska vara $n!$ och $\binom{n}{0} = \dfrac{n!}{0! \cdot n!}$ ska vara 1. Båda kräver $0! = 1$.', r'Det stämmer också med $n! = n \cdot (n-1)!$ för $n = 1$: $1! = 1 \cdot 0!$.'],
  [r'Förklarar att varje bordsplacering motsvarar $n$ rotationer, så att $n!/n = (n-1)!$, eller fixerar en person', r'Visar att $0! = 1$ behövs för att formler som $P(n,n)$ eller $\binom{n}{0}$ ska stämma', r'Ger ett konkret exempel eller använder sambandet $n! = n \cdot (n-1)!$'])
N('pe26', 'A', 'PER', True, r'På hur många sätt kan bokstäverna i KOMBINATORIK ordnas så att de två K:na inte står bredvid varandra?', 49896000, 'sätt',
  [r'12 bokstäver där K, O och I finns två gånger var.', r'Alla ordningar: $\dfrac{12!}{2! \cdot 2! \cdot 2!} = 59\,875\,200$.', r'K:na bredvid varandra (block KK, 11 enheter): $\dfrac{11!}{2! \cdot 2!} = 9\,979\,200$.', r'$59\,875\,200 - 9\,979\,200 = 49\,896\,000$.'])
N('pe27', 'C', 'PER', False, r'Fem pojkar och fem flickor ska stå i en rad så att pojkar och flickor står varannan. På hur många sätt kan det göras?', 28800, 'sätt',
  [r'Raden kan börja med en pojke eller en flicka: 2 sätt.', r'Pojkarna på sina platser: $5! = 120$. Flickorna: $5! = 120$.', r'$2 \cdot 120 \cdot 120 = 28\,800$.'])
N('pe28', 'A', 'PER', False, r'Fyra pojkar och fyra flickor ska sitta runt ett runt bord så att pojkar och flickor sitter varannan. Placeringar som bara skiljer sig genom en rotation räknas som lika. Hur många placeringar finns det?', 144, 'placeringar',
  [r'Fixera en pojke. De tre andra pojkarna på varannan plats: $3! = 6$.', r'Flickorna på platserna emellan: $4! = 24$.', r'$6 \cdot 24 = 144$.'])

# ================= KOM: kombinationer och mer om kombinatorik
N('ko1', 'E', 'KOM', False, r'På hur många sätt kan man välja 3 elever av 10 till en grupp?', 120, 'sätt',
  [r'Ordningen spelar ingen roll: $\binom{10}{3}$.', r'$\binom{10}{3} = \dfrac{10 \cdot 9 \cdot 8}{3 \cdot 2 \cdot 1} = 120$.'])
N('ko2', 'E', 'KOM', True, r'I lotto väljer man 7 nummer av 35. Hur många olika rader kan man spela?', 6724520, 'rader',
  [r'Ordningen spelar ingen roll: $\binom{35}{7}$.', r'$\binom{35}{7} = 6\,724\,520$.'])
N('ko3', 'C', 'KOM', True, r'Hur många olika pokerhänder med 5 kort kan man få ur en vanlig kortlek med 52 kort?', 2598960, 'händer',
  [r'5 av 52 kort, och ordningen spelar ingen roll.', r'$\binom{52}{5} = 2\,598\,960$.'])
N('ko4', 'C', 'KOM', False, r'En kommitté med 4 personer ska väljas bland 6 män och 5 kvinnor. Hur många kommittéer har minst en kvinna?', 315, 'kommittéer',
  [r'Räkna med komplementet: alla kommittéer minus de utan kvinnor.', r'Alla: $\binom{11}{4} = 330$. Bara män: $\binom{6}{4} = 15$.', r'$330 - 15 = 315$.'])
N('ko5', 'C', 'KOM', False, r'Hur många pokerhänder med 5 kort innehåller exakt tre ess?', 4512, 'händer',
  [r'Tre av de fyra essen: $\binom{4}{3} = 4$.', r'Två kort bland de 48 som inte är ess: $\binom{48}{2} = 1\,128$.', r'$4 \cdot 1\,128 = 4\,512$.'])
N('ko6', 'C', 'KOM', False, r'Tolv personer träffas och alla skakar hand med alla andra exakt en gång. Hur många handskakningar blir det?', 66, 'handskakningar',
  [r'En handskakning är ett val av 2 personer av 12.', r'$\binom{12}{2} = \dfrac{12 \cdot 11}{2} = 66$.'])
N('ko7', 'C', 'KOM', False, r'Hur många diagonaler har en konvex tiohörning?', 35, 'diagonaler',
  [r'Sträckor mellan två hörn: $\binom{10}{2} = 45$.', r'10 av dem är sidor: $45 - 10 = 35$.'])
N('ko8', 'C', 'KOM', False, r'Beräkna $\binom{8}{3} + \binom{8}{4}$ med hjälp av Pascals triangel.', 126, '',
  [r'Pascals regel: $\binom{n}{k} + \binom{n}{k+1} = \binom{n+1}{k+1}$.', r'$\binom{8}{3} + \binom{8}{4} = \binom{9}{4} = 126$.'])
N('ko9', 'C', 'KOM', False, r'Hur många pokerhänder är färg, det vill säga 5 kort i samma färg? Räkna med alla sådana händer, även färgstegar.', 5148, 'händer',
  [r'Välj färg: 4 sätt.', r'Välj 5 av färgens 13 kort: $\binom{13}{5} = 1\,287$.', r'$4 \cdot 1\,287 = 5\,148$.'])
N('ko10', 'A', 'KOM', False, r'Tio personer ska delas in i två grupper med fem i varje. Grupperna har inga namn. På hur många sätt kan det göras?', 126, 'sätt',
  [r'Välj den ena gruppen: $\binom{10}{5} = 252$.', r'Grupperna saknar namn, så varje uppdelning räknas 2 gånger.', r'$252 / 2 = 126$.'])
N('ko11', 'A', 'KOM', True, r'Hur många pokerhänder innehåller exakt ett par (två kort med samma valör, och de tre andra korten har olika valörer som också skiljer sig från parets)?', 1098240, 'händer',
  [r'Parets valör: 13 sätt. Parets färger: $\binom{4}{2} = 6$.', r'Tre andra valörer: $\binom{12}{3} = 220$. En färg till var: $4^3 = 64$.', r'$13 \cdot 6 \cdot 220 \cdot 64 = 1\,098\,240$.'])
N('ko12', 'E', 'KOM', False, r'En glassbar har 7 smaker. På hur många sätt kan man välja 2 olika smaker till en strut, om ordningen inte spelar roll?', 21, 'sätt',
  [r'Ordningen spelar ingen roll: $\binom{7}{2}$.', r'$\binom{7}{2} = \dfrac{7 \cdot 6}{2} = 21$.'])
N('ko13', 'E', 'KOM', False, r'En klass har 25 elever. På hur många sätt kan man välja 2 elever till elevrådet?', 300, 'sätt',
  [r'De två har samma uppdrag, så ordningen spelar ingen roll.', r'$\binom{25}{2} = \dfrac{25 \cdot 24}{2} = 300$.'])
N('ko14', 'E', 'KOM', False, r'Beräkna $\binom{20}{18}$.', 190, '',
  [r'Symmetri: $\binom{20}{18} = \binom{20}{2}$.', r'$\binom{20}{2} = \dfrac{20 \cdot 19}{2} = 190$.'])
N('ko15', 'E', 'KOM', False, r'En pizzeria har 9 tillbehör. Hur många olika pizzor med exakt 3 tillbehör kan man beställa?', 84, 'pizzor',
  [r'Ordningen på tillbehören spelar ingen roll: $\binom{9}{3}$.', r'$\binom{9}{3} = \dfrac{9 \cdot 8 \cdot 7}{3 \cdot 2 \cdot 1} = 84$.'])
N('ko16', 'C', 'KOM', False, r'Ett lag med 5 spelare ska tas ut bland 8 tjejer och 6 killar. Laget ska ha 3 tjejer och 2 killar. Hur många lag finns det?', 840, 'lag',
  [r'Tjejerna: $\binom{8}{3} = 56$. Killarna: $\binom{6}{2} = 15$.', r'Multiplikationsprincipen: $56 \cdot 15 = 840$.'])
N('ko17', 'C', 'KOM', False, r'Ett lag med 5 spelare ska tas ut bland 8 tjejer och 6 killar. Hur många lag har högst en kille?', 476, 'lag',
  [r'Högst en kille betyder 0 eller 1 kille.', r'0 killar: $\binom{8}{5} = 56$.', r'1 kille: $\binom{8}{4} \cdot \binom{6}{1} = 70 \cdot 6 = 420$.', r'$56 + 420 = 476$.'])
N('ko18', 'C', 'KOM', False, r'På ett prov ska man svara på 8 av 10 frågor, och fråga 1 och 2 är obligatoriska. På hur många sätt kan man välja frågor?', 28, 'sätt',
  [r'Fråga 1 och 2 är redan valda.', r'Välj 6 av de 8 andra: $\binom{8}{6} = \binom{8}{2} = 28$.'])
N('ko19', 'C', 'KOM', False, r'Tolv punkter ligger på en cirkel. Hur många trianglar har sina hörn i tre av punkterna?', 220, 'trianglar',
  [r'Tre punkter på en cirkel ligger aldrig på en linje, så varje val ger en triangel.', r'$\binom{12}{3} = \dfrac{12 \cdot 11 \cdot 10}{6} = 220$.'])
N('ko20', 'C', 'KOM', False, r'I ett rutnät går man från $(0, 0)$ till $(5, 3)$. Varje steg går ett steg åt höger eller ett steg uppåt. Hur många vägar finns det?', 56, 'vägar',
  [r'Varje väg har 8 steg: 5 åt höger och 3 uppåt.', r'Välj vilka 3 steg som går uppåt: $\binom{8}{3} = 56$.'])
N('ko21', 'C', 'KOM', False, r'På en fest skakade alla gäster hand med alla andra exakt en gång. Det blev 78 handskakningar. Hur många gäster var det?', 13, 'gäster',
  [r'$n$ gäster ger $\binom{n}{2} = \dfrac{n(n-1)}{2}$ handskakningar.', r'$\dfrac{n(n-1)}{2} = 78$ ger $n^2 - n - 156 = 0$.', r'$n = 13$ eller $n = -12$. Positivt: $n = 13$.'])
N('ko22', 'C', 'KOM', True, r'Hur många pokerhänder med 5 kort innehåller minst ett ess?', 886656, 'händer',
  [r'Räkna med komplementet: alla händer minus händerna utan ess.', r'Alla: $\binom{52}{5} = 2\,598\,960$. Utan ess: $\binom{48}{5} = 1\,712\,304$.', r'$2\,598\,960 - 1\,712\,304 = 886\,656$.'])
N('ko23', 'C', 'KOM', False, r'Hur många pokerhänder är fyrtal, det vill säga innehåller fyra kort av samma valör?', 624, 'händer',
  [r'Fyrtalets valör: 13 sätt. Alla fyra korten är med.', r'Femte kortet: 48 sätt.', r'$13 \cdot 48 = 624$.'])
N('ko24', 'C', 'KOM', False, r'Hur många pokerhänder är kåk, det vill säga tre kort av en valör och två kort av en annan?', 3744, 'händer',
  [r'Tretalet: valör 13 sätt, färger $\binom{4}{3} = 4$.', r'Paret: valör 12 sätt, färger $\binom{4}{2} = 6$.', r'$13 \cdot 4 \cdot 12 \cdot 6 = 3\,744$.'])
N('ko25', 'C', 'KOM', False, r'I lotto väljer man 7 nummer av 35, och sedan dras 7 vinstnummer. Hur många av alla möjliga rader har exakt 5 rätt?', 7938, 'rader',
  [r'5 av de 7 vinstnumren: $\binom{7}{5} = 21$.', r'2 av de 28 andra numren: $\binom{28}{2} = 378$.', r'$21 \cdot 378 = 7\,938$.'])
N('ko26', 'C', 'KOM', False, r'En pizzeria har 9 tillbehör. Hur många pizzor med högst 2 tillbehör kan man beställa? Räkna med pizzan utan tillbehör.', 46, 'pizzor',
  [r'Högst 2 tillbehör: 0, 1 eller 2.', r'$\binom{9}{0} + \binom{9}{1} + \binom{9}{2} = 1 + 9 + 36 = 46$.'])
N('ko27', 'C', 'KOM', False, r'Bestäm heltalet $n \geq 5$ som uppfyller $\binom{n}{3} = \binom{n}{5}$.', 8, '',
  [r'Symmetri: $\binom{n}{k} = \binom{n}{n-k}$.', r'Då är $\binom{n}{3} = \binom{n}{5}$ när $5 = n - 3$.', r'$n = 8$. Kontroll: $\binom{8}{3} = \binom{8}{5} = 56$.'])
N('ko28', 'A', 'KOM', False, r'Tolv personer ska delas in i tre grupper med fyra personer i varje. Grupperna har inga namn. På hur många sätt kan det göras?', 5775, 'sätt',
  [r'Om grupperna hade namn: $\binom{12}{4} \cdot \binom{8}{4} \cdot \binom{4}{4}$,', r'alltså $495 \cdot 70 \cdot 1 = 34\,650$ sätt.', r'Utan namn räknas varje uppdelning $3! = 6$ gånger.', r'$34\,650 / 6 = 5\,775$.'])
N('ko29', 'A', 'KOM', True, r'Hur många pokerhänder innehåller två par, alltså två kort av en valör, två av en annan och ett femte kort av en tredje valör?', 123552, 'händer',
  [r'Parens två valörer: $\binom{13}{2} = 78$.', r'Färger till paren: $\binom{4}{2}^2 = 36$.', r'Femte kortet: en av 11 valörer och 4 färger, $11 \cdot 4 = 44$.', r'$78 \cdot 36 \cdot 44 = 123\,552$.'])
N('ko30', 'A', 'KOM', False, r'En konvex polygon har 54 diagonaler. Hur många hörn har den?', 12, 'hörn',
  [r'Antalet diagonaler är $\binom{n}{2} - n = \dfrac{n(n-3)}{2}$.', r'$\dfrac{n(n-3)}{2} = 54$ ger $n^2 - 3n - 108 = 0$.', r'$n = 12$ eller $n = -9$. Positivt: $n = 12$.'])
N('ko31', 'A', 'KOM', False, r'Åtta punkter ligger i ett plan. Fyra av dem ligger på samma linje, och i övrigt ligger inga tre på samma linje. Hur många olika linjer går genom minst två av punkterna?', 23, 'linjer',
  [r'Om inga tre låg på en linje: $\binom{8}{2} = 28$ linjer.', r'De fyra punkterna på samma linje bildar $\binom{4}{2} = 6$ par, men bara 1 linje.', r'$28 - 6 + 1 = 23$.'])
N('ko32', 'A', 'KOM', False, r'Hur många pokerhänder är stege, alltså fem valörer i följd (till exempel 5, 6, 7, 8, 9)? Ess får vara lågt (ess, 2, 3, 4, 5) och högt (10, knekt, dam, kung, ess), och stegar i samma färg räknas med.', 10240, 'händer',
  [r'Lägsta valören är ess, 2, ..., eller 10: 10 möjligheter.', r'Varje kort har 4 färger: $4^5 = 1\,024$.', r'$10 \cdot 1\,024 = 10\,240$.'])
O('ko33', 'A', 'KOM', False, r'Bevisa med ett kombinatoriskt resonemang att $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$, och förklara vad sambandet betyder i Pascals triangel.',
  [r'$\binom{n}{k}$ är antalet sätt att välja $k$ av $n$ personer.', r'Peka ut en person, Anna. Anna med: välj $k-1$ av de $n-1$ andra, $\binom{n-1}{k-1}$ sätt.', r'Anna inte med: välj $k$ av de $n-1$ andra, $\binom{n-1}{k}$ sätt.', r'Fallen utesluter varandra, så summan är $\binom{n}{k}$. I Pascals triangel: varje tal är summan av de två talen snett ovanför.'],
  [r'Tolkar $\binom{n}{k}$ som antalet sätt att välja $k$ av $n$', r'Delar upp i två fall efter om en viss person är med eller inte, med $\binom{n-1}{k-1}$ och $\binom{n-1}{k}$ sätt', r'Använder additionsprincipen och kopplar sambandet till Pascals triangel'])
O('ko34', 'C', 'KOM', False, r'En elev räknar antalet sätt att välja en grupp med 3 personer bland 10 som $10 \cdot 9 \cdot 8 = 720$. Förklara vad eleven har gjort fel och vad som är rätt svar.',
  [r'$10 \cdot 9 \cdot 8 = 720$ räknar ordnade val, alltså permutationer.', r'Varje grupp räknas då $3! = 6$ gånger, till exempel ABC, ACB, BAC, BCA, CAB och CBA.', r'Rätt svar: $\binom{10}{3} = \dfrac{720}{6} = 120$.'],
  [r'Förklarar att eleven har räknat med ordning, alltså permutationer', r'Förklarar att varje grupp då räknas $3! = 6$ gånger', r'Ger rätt svar: $\binom{10}{3} = 720/6 = 120$'])
N('ko35', 'A', 'KOM', False, r'Ett rutnät har 4 rader och 6 kolumner med rutor. Hur många rektanglar av alla storlekar finns det i rutnätet?', 210, 'rektanglar',
  [r'En rektangel bestäms av 2 vågräta och 2 lodräta linjer.', r'Det finns 5 vågräta linjer: $\binom{5}{2} = 10$.', r'Det finns 7 lodräta linjer: $\binom{7}{2} = 21$.', r'$10 \cdot 21 = 210$.'])
N('ko36', 'A', 'KOM', True, r'Hur många pokerhänder innehåller minst ett kort i varje färg?', 685464, 'händer',
  [r'5 kort i 4 färger: en färg har 2 kort och de andra 1 kort var.', r'Färgen med 2 kort: 4 sätt, och korten: $\binom{13}{2} = 78$.', r'Ett kort i var och en av de tre andra färgerna: $13^3 = 2\,197$.', r'$4 \cdot 78 \cdot 2\,197 = 685\,464$.'])
N('ko37', 'C', 'KOM', False, r'En kommitté med 5 personer väljs bland 7 kvinnor och 6 män. Hur många kommittéer har fler kvinnor än män?', 756, 'kommittéer',
  [r'Fler kvinnor betyder 3, 4 eller 5 kvinnor.', r'3 kvinnor: $\binom{7}{3}\binom{6}{2} = 35 \cdot 15 = 525$.', r'4 kvinnor: $\binom{7}{4}\binom{6}{1} = 35 \cdot 6 = 210$.', r'5 kvinnor: $\binom{7}{5} = 21$.', r'$525 + 210 + 21 = 756$.'])
N('ko38', 'A', 'KOM', False, r'I ett rutnät går man från $(0, 0)$ till $(6, 4)$ med steg åt höger eller uppåt. Hur många vägar går inte genom punkten $(2, 2)$?', 120, 'vägar',
  [r'Alla vägar: 10 steg varav 4 uppåt, $\binom{10}{4} = 210$.', r'Genom $(2, 2)$: dit $\binom{4}{2} = 6$ vägar, därifrån 4 höger och 2 upp, $\binom{6}{2} = 15$ vägar.', r'Genom punkten: $6 \cdot 15 = 90$.', r'Inte genom punkten: $210 - 90 = 120$.'])
O('re2', 'C', 'KOM', False, r'Vad är skillnaden mellan en permutation och en kombination? Ge ett exempel på vardera och förklara sambandet mellan $P(n,k)$ och $\binom{n}{k}$.',
  [r'Permutation: ordningen spelar roll. Kombination: ordningen spelar ingen roll.', r'Ordförande, sekreterare och kassör bland 10: $10 \cdot 9 \cdot 8 = 720$. En grupp om 3: $\binom{10}{3} = 120$.', r'Varje grupp om $k$ kan ordnas på $k!$ sätt: $\binom{n}{k} = \dfrac{P(n,k)}{k!}$. Kontroll: $720 / 6 = 120$.'],
  [r'Förklarar att ordningen spelar roll vid permutation men inte vid kombination', r'Ger ett exempel på vardera', r'Förklarar sambandet $\binom{n}{k} = \frac{P(n,k)}{k!}$ (varje grupp kan ordnas på $k!$ sätt)'])

# ================= BIN: binomialsatsen
N('bi1', 'E', 'BIN', False, r'Vilken koefficient har $x^3$ i utvecklingen av $(x+2)^5$?', 40, '',
  [r'Allmän term: $\binom{5}{k} x^{5-k} 2^k$.', r'$x^3$ ger $k = 2$: $\binom{5}{2} \cdot 2^2 = 10 \cdot 4 = 40$.'])
N('bi2', 'C', 'BIN', False, r'Vilken koefficient har $x^2$ i utvecklingen av $(2x - 1)^6$?', 60, '',
  [r'Allmän term: $\binom{6}{k}(2x)^{6-k}(-1)^k$.', r'$x^2$ kräver $6 - k = 2$, alltså $k = 4$.', r'$\binom{6}{4} \cdot 2^2 \cdot (-1)^4 = 15 \cdot 4 = 60$.'])
N('bi3', 'C', 'BIN', False, r'Vilken koefficient har $x^4$ i utvecklingen av $(x - 3)^7$?', -945, '',
  [r'Allmän term: $\binom{7}{k}x^{7-k}(-3)^k$.', r'$x^4$ kräver $k = 3$.', r'$\binom{7}{3} \cdot (-3)^3 = 35 \cdot (-27) = -945$.'])
N('bi4', 'C', 'BIN', False, r'Beräkna $\binom{8}{0} + \binom{8}{1} + \dots + \binom{8}{8}$.', 256, '',
  [r'Sätt $x = y = 1$ i binomialsatsen för $(x+y)^8$.', r'$\sum_{k=0}^{8} \binom{8}{k} = (1+1)^8 = 2^8 = 256$.'])
N('bi5', 'A', 'BIN', False, r'Bestäm konstanttermen i utvecklingen av $\left(x + \dfrac{1}{x}\right)^6$.', 20, '',
  [r'Allmän term: $\binom{6}{k} x^{6-k} \cdot x^{-k} = \binom{6}{k} x^{6-2k}$.', r'Konstant term: $6 - 2k = 0$, alltså $k = 3$.', r'$\binom{6}{3} = 20$.'])
O('bi6', 'A', 'BIN', False, r'Förklara med ett kombinatoriskt resonemang varför koefficienterna i $(x+y)^n$ är $\binom{n}{k}$, och varför $\binom{n}{k} = \binom{n}{n-k}$.',
  [r'I $(x+y)(x+y)\cdots(x+y)$ väljer man $x$ eller $y$ ur var och en av de $n$ parenteserna.', r'$x^{n-k}y^k$ fås när $y$ väljs i $k$ av parenteserna: $\binom{n}{k}$ sätt.', r'Att välja $k$ parenteser för $y$ är samma sak som att välja $n-k$ för $x$, så $\binom{n}{k} = \binom{n}{n-k}$.'],
  [r'Beskriver att man väljer $x$ eller $y$ ur varje parentes', r'Kopplar termen $x^{n-k}y^k$ till att välja $k$ av $n$ parenteser, vilket ger $\binom{n}{k}$', r'Förklarar att att välja $k$ parenteser för $y$ är samma som att välja $n-k$ för $x$'])
N('bi7', 'C', 'BIN', False, r'Bestäm konstanttermen i utvecklingen av $\left(2x - \dfrac{1}{x}\right)^6$.', -160, '',
  [r'Allmän term: $\binom{6}{k}(2x)^{6-k}\left(-\dfrac{1}{x}\right)^k$.', r'Förenkla: $\binom{6}{k} 2^{6-k} (-1)^k x^{6-2k}$.', r'Konstant term: $6 - 2k = 0$, alltså $k = 3$.', r'$\binom{6}{3} \cdot 2^3 \cdot (-1)^3 = 20 \cdot 8 \cdot (-1) = -160$.'])
N('bi8', 'C', 'BIN', False, r'Bestäm koefficienten för $x^3$ i utvecklingen av $(3 - 2x)^5$.', -720, '',
  [r'Allmän term: $\binom{5}{k} 3^{5-k}(-2x)^k$.', r'$x^3$ kräver $k = 3$.', r'$\binom{5}{3} \cdot 3^2 \cdot (-2)^3 = 10 \cdot 9 \cdot (-8) = -720$.'])
N('bi9', 'C', 'BIN', False, r'Beräkna $1{,}01^5$ med binomialsatsen. Svara med fyra decimaler.', 1.051, '',
  [r'$1{,}01^5 = (1 + 0{,}01)^5$.', r'Binomialsatsen: $\sum_{k=0}^{5} \binom{5}{k} \cdot 0{,}01^k$.', r'De första termerna: $1 + 5 \cdot 0{,}01 + 10 \cdot 0{,}0001 + 10 \cdot 0{,}000001$.', r'$= 1 + 0{,}05 + 0{,}001 + 0{,}00001 \approx 1{,}0510$. Resten är för små för att påverka.'],
  tol=0.00005, show='1,0510')
N('bi10', 'C', 'BIN', False, r'Bestäm koefficienten för $x^2y^3$ i utvecklingen av $(x + 2y)^5$.', 80, '',
  [r'Allmän term: $\binom{5}{k} x^{5-k}(2y)^k$.', r'$x^2y^3$ kräver $k = 3$.', r'$\binom{5}{3} \cdot 2^3 = 10 \cdot 8 = 80$.'])
N('bi11', 'C', 'BIN', False, r'I utvecklingen av $(1 + x)^n$ är koefficienten för $x^2$ lika med 45. Bestäm $n$.', 10, '',
  [r'Koefficienten för $x^2$ är $\binom{n}{2} = \dfrac{n(n-1)}{2}$.', r'$\dfrac{n(n-1)}{2} = 45$ ger $n^2 - n - 90 = 0$.', r'$n = 10$ eller $n = -9$. Positivt: $n = 10$.'])
N('bi12', 'A', 'BIN', False, r'Bestäm koefficienten för $x^3$ i utvecklingen av $(1 + x)^5(1 - x)^3$.', -6, '',
  [r'Eftersom $(1+x)(1-x) = 1 - x^2$ är $(1+x)^5(1-x)^3 = (1+x)^2(1 - x^2)^3$.', r'$(1 - x^2)^3 = 1 - 3x^2 + 3x^4 - x^6$ och $(1+x)^2 = 1 + 2x + x^2$.', r'$x^3$ fås bara som $2x \cdot (-3x^2) = -6x^3$.', r'Koefficienten är $-6$.'])
N('bi13', 'A', 'BIN', False, r'Beräkna $\binom{10}{0} + \binom{10}{2} + \dots + \binom{10}{10}$, alltså summan av $\binom{10}{k}$ för alla jämna $k$.', 512, '',
  [r'$(1+1)^{10}$: summan av alla $\binom{10}{k}$ är $2^{10} = 1\,024$.', r'$(1-1)^{10} = 0$: summan med jämna $k$ är lika med summan med udda $k$.', r'Jämna $k$ ger hälften: $1\,024 / 2 = 512$.'])
N('bi14', 'A', 'BIN', False, r'Bestäm konstanttermen i utvecklingen av $\left(x^2 + \dfrac{2}{x}\right)^9$.', 5376, '',
  [r'Allmän term: $\binom{9}{k}(x^2)^{9-k}\left(\dfrac{2}{x}\right)^k$.', r'Förenkla: $\binom{9}{k} 2^k x^{18-3k}$.', r'Konstant term: $18 - 3k = 0$, alltså $k = 6$.', r'$\binom{9}{6} \cdot 2^6 = 84 \cdot 64 = 5\,376$.'])
O('bi15', 'A', 'BIN', False, r'Visa att $\sum_{k=0}^{n} (-1)^k \binom{n}{k} = 0$ för $n \geq 1$. Vad säger det om delmängderna till en mängd med $n$ element?',
  [r'Sätt $x = 1$ och $y = -1$ i binomialsatsen: $(1 - 1)^n = \sum_{k=0}^{n} \binom{n}{k}(-1)^k$.', r'Vänster led är $0^n = 0$ när $n \geq 1$.', r'Termerna med jämnt $k$ är positiva och med udda $k$ negativa, så summorna är lika stora.', r'En mängd med $n \geq 1$ element har lika många delmängder med jämnt som med udda antal element.'],
  [r'Sätter in $x = 1$ och $y = -1$ i binomialsatsen', r'Konstaterar att $(1-1)^n = 0$ för $n \geq 1$', r'Tolkar resultatet: lika många delmängder med jämnt som med udda antal element'])
N('bi16', 'C', 'BIN', False, r'Vilket är det största talet i rad 12 i Pascals triangel, alltså bland $\binom{12}{0}, \binom{12}{1}, \dots, \binom{12}{12}$?', 924, '',
  [r'Talen växer mot mitten, så det största är $\binom{12}{6}$.', r'$\binom{12}{6} = \dfrac{12 \cdot 11 \cdot 10 \cdot 9 \cdot 8 \cdot 7}{6!} = 924$.'])

# ================= LAD: lådprincipen
N('la1', 'E', 'LAD', False, r'Hur många personer måste det minst vara i ett rum för att det säkert ska finnas två som fyller år samma månad?', 13, 'personer',
  [r'Lådor: 12 månader. Föremål: personerna.', r'12 personer kan fylla år i olika månader.', r'Med 13 personer måste två dela månad: 13.'])
N('la2', 'C', 'LAD', False, r'I en påse ligger 5 röda, 7 blå och 8 gröna strumpor. Du drar i mörker. Hur många måste du minst dra för att säkert få två av samma färg?', 4, 'strumpor',
  [r'Lådor: 3 färger.', r'Värsta fallet: 3 strumpor i olika färger.', r'Nästa strumpa ger ett par: $3 + 1 = 4$.'])
N('la3', 'C', 'LAD', False, r'50 personer är samlade. Hur många av dem kan man garantera fyller år samma månad? Ange det största antal som alltid gäller.', 5, 'personer',
  [r'Lådor: 12 månader. Föremål: 50 personer.', r'Om varje månad hade högst 4 personer räcker det bara till $12 \cdot 4 = 48 < 50$.', r'Någon månad har minst $\lceil 50/12 \rceil = 5$.'])
N('la4', 'C', 'LAD', False, r'En skola har 400 elever. Hur många av dem kan man garantera fyller år samma dag, om ett år har högst 366 dagar? Ange det största antal som alltid gäller.', 2, 'elever',
  [r'Lådor: 366 dagar. Föremål: 400 elever.', r'$400 > 366$, så någon dag har minst $\lceil 400/366 \rceil = 2$.', r'3 går inte att garantera, eftersom $2 \cdot 366 = 732 > 400$.'])
O('la5', 'C', 'LAD', False, r'Visa med lådprincipen att bland 11 heltal finns det alltid två vars differens är delbar med 10.',
  [r'Lådor: de 10 möjliga resterna 0 till 9 vid division med 10.', r'Föremål: 11 tal. Fler än lådorna, så två tal har samma rest.', r'Samma rest: $a = 10p + r$ och $b = 10q + r$ ger $a - b = 10(p - q)$.'],
  [r'Identifierar lådorna: de 10 möjliga resterna 0 till 9', r'Identifierar föremålen: 11 tal, fler än lådorna, så två hamnar i samma låda', r'Visar att samma rest ger en differens som är delbar med 10'])
O('la6', 'A', 'LAD', False, r'Fem punkter placeras i en kvadrat med sidan 2. Visa med lådprincipen att det alltid finns två punkter med avståndet högst $\sqrt{2}$.',
  [r'Dela kvadraten i 4 kvadrater med sidan 1 (lådor).', r'5 punkter i 4 lådor: två punkter hamnar i samma lilla kvadrat.', r'Största avståndet i en kvadrat med sidan 1 är diagonalen $\sqrt{1^2 + 1^2} = \sqrt{2}$.'],
  [r'Delar kvadraten i fyra kvadrater med sidan 1 (lådor)', r'Använder lådprincipen: 5 punkter i 4 lådor ger två punkter i samma låda', r'Visar att största avståndet i en kvadrat med sidan 1 är diagonalen $\sqrt{2}$'])
N('la7', 'C', 'LAD', False, r'I en låda ligger 10 svarta och 10 vita strumpor. Du tar i mörker. Hur många måste du minst ta för att säkert få två svarta?', 12, 'strumpor',
  [r'Värsta fallet: du tar alla 10 vita först.', r'Sedan behövs 2 svarta: $10 + 2 = 12$.'])
N('la8', 'C', 'LAD', False, r'Hur många personer måste minst finnas i ett rum för att man säkert ska veta att minst tre av dem fyller år samma månad?', 25, 'personer',
  [r'Lådor: 12 månader.', r'Med $12 \cdot 2 = 24$ personer kan varje månad ha exakt 2.', r'Person nummer 25 ger tre i någon månad: 25.'])
N('la9', 'C', 'LAD', False, r'Hur många tal måste man minst välja bland 1, 2, ..., 20 för att säkert få två tal med summan 21?', 11, 'tal',
  [r'Para ihop talen med summan 21: (1, 20), (2, 19), ..., (10, 11). Det är 10 par (lådor).', r'Med 10 tal kan man ta ett tal ur varje par utan att få summan 21.', r'Det 11:e talet hamnar i ett par där det andra redan är valt: 11.'])
O('la10', 'A', 'LAD', False, r'Visa att om man väljer 11 olika tal bland 1, 2, ..., 20, så finns det två av dem där det ena delar det andra.',
  [r'Skriv varje tal som $2^a \cdot u$, där $u$ är udda.', r'Den udda delen $u$ är ett av talen 1, 3, 5, ..., 19: 10 möjligheter (lådor).', r'11 tal i 10 lådor: två tal har samma udda del, $2^a u$ och $2^b u$ med $a < b$.', r'Då delar $2^a u$ talet $2^b u$, eftersom kvoten är $2^{b-a}$.'],
  [r'Skriver talen som $2^a \cdot u$ med $u$ udda', r'Använder de 10 udda delarna som lådor och de 11 talen som föremål', r'Visar att två tal med samma udda del delar varandra'])
O('la11', 'A', 'LAD', False, r'Visa att bland sju heltal finns det alltid två vars summa eller differens är delbar med 10.',
  [r'Dela in resterna vid division med 10 i grupper: {0}, {5}, {1, 9}, {2, 8}, {3, 7}, {4, 6}. Det är 6 lådor.', r'7 tal i 6 lådor: två tal hamnar i samma låda.', r'Samma rest: differensen är delbar med 10.', r'Resterna $r$ och $10 - r$: summan är delbar med 10.'],
  [r'Bildar 6 lådor av resterna, där $r$ och $10-r$ hör ihop', r'Använder lådprincipen: 7 tal i 6 lådor', r'Visar att samma rest ger delbar differens och att $r$ och $10-r$ ger delbar summa'])
N('la12', 'A', 'LAD', False, r'Punkter placeras i en liksidig triangel med sidan 2. Hur många punkter behövs minst för att det säkert ska finnas två punkter med avståndet högst 1?', 5, 'punkter',
  [r'Dra linjerna mellan sidornas mittpunkter. Då delas triangeln i 4 liksidiga trianglar med sidan 1 (lådor).', r'Två punkter i samma lilla triangel har avståndet högst 1.', r'5 punkter i 4 lådor ger två i samma, så 5 räcker.', r'4 räcker inte: hörnen och mittpunkten har inbördes avstånd större än 1 (mittpunkten ligger $\tfrac{2}{\sqrt{3}} \approx 1{,}15$ från hörnen).'])
N('la13', 'C', 'LAD', False, r'Hur många kort måste man minst dra ur en vanlig kortlek med 52 kort för att säkert få fyra kort i samma färg?', 13, 'kort',
  [r'Lådor: 4 färger.', r'Värsta fallet: 3 kort i varje färg, $4 \cdot 3 = 12$ kort.', r'Kort nummer 13 ger fyra i någon färg: 13.'])

# ================= MAN: mängdlära
N('ma1', 'E', 'MAN', False, r'Mängderna $A$ och $B$ har $|A| = 12$, $|B| = 9$ och $|A \cap B| = 4$. Hur många element har $A \cup B$?', 17, 'element',
  [r'$|A \cup B| = |A| + |B| - |A \cap B|$.', r'$12 + 9 - 4 = 17$.'])
N('ma2', 'E', 'MAN', False, r'Hur många delmängder har en mängd med 6 element? Räkna med den tomma mängden och mängden själv.', 64, 'delmängder',
  [r'Varje element är med eller inte: 2 val per element.', r'$2^6 = 64$.'])
N('ma3', 'C', 'MAN', False, r'I en klass med 30 elever läser 18 spanska och 15 franska, och 7 läser båda. Hur många läser varken spanska eller franska?', 4, 'elever',
  [r'Minst ett språk: $18 + 15 - 7 = 26$.', r'Inget av dem: $30 - 26 = 4$.'])
N('ma4', 'C', 'MAN', False, r'Hur många av heltalen 1 till 100 är delbara med 2 eller 3?', 67, 'tal',
  [r'Delbara med 2: 50. Delbara med 3: 33.', r'Delbara med båda, alltså med 6: 16.', r'$50 + 33 - 16 = 67$.'])
N('ma5', 'C', 'MAN', False, r'Hur många delmängder med exakt 3 element har en mängd med 8 element?', 56, 'delmängder',
  [r'Välj 3 av de 8 elementen.', r'$\binom{8}{3} = \dfrac{8 \cdot 7 \cdot 6}{3 \cdot 2 \cdot 1} = 56$.'])
N('ma6', 'C', 'MAN', False, r'Hur många delmängder av $\{1, 2, 3, 4, 5, 6\}$ innehåller 1 men inte 6?', 16, 'delmängder',
  [r'1 är med och 6 är inte med.', r'2, 3, 4 och 5 kan vara med eller inte: $2^4 = 16$.'])
N('ma7', 'C', 'MAN', False, r'För tre mängder gäller $|A| = 20$, $|B| = 18$, $|C| = 15$, $|A \cap B| = 8$, $|A \cap C| = 6$, $|B \cap C| = 5$ och $|A \cap B \cap C| = 3$. Hur många element har $A \cup B \cup C$?', 37, 'element',
  [r'Inklusion-exklusion: lägg till de enskilda, dra ifrån snitten två och två, lägg till snittet av alla tre.', r'$20 + 18 + 15 - 8 - 6 - 5 + 3 = 37$.'])
N('ma8', 'A', 'MAN', False, r'Hur många av heltalen 1 till 100 är inte delbara med något av talen 2, 3 och 5?', 26, 'tal',
  [r'Delbara med 2, 3 och 5: 50, 33 och 20.', r'Delbara med 6, 10 och 15: 16, 10 och 6. Med 30: 3.', r'Minst ett av talen: $50 + 33 + 20 - 16 - 10 - 6 + 3 = 74$.', r'Inget av dem: $100 - 74 = 26$.'])
O('ma9', 'E', 'MAN', False, r'Låt $A = \{1, 2, 3, 4\}$ och $B = \{3, 4, 5\}$ med universalmängden $U = \{1, 2, 3, 4, 5, 6\}$. Ange $A \cup B$, $A \cap B$, $A \setminus B$ och $A^c$, och förklara vad symbolerna betyder.',
  [r'$A \cup B = \{1, 2, 3, 4, 5\}$: element i $A$ eller $B$.', r'$A \cap B = \{3, 4\}$: element i både $A$ och $B$.', r'$A \setminus B = \{1, 2\}$: element i $A$ men inte i $B$.', r'$A^c = \{5, 6\}$: element i $U$ men inte i $A$.'],
  [r'$A \cup B = \{1,2,3,4,5\}$ och förklaring (eller)', r'$A \cap B = \{3,4\}$ och förklaring (både och)', r'$A \setminus B = \{1,2\}$ och förklaring (i $A$ men inte i $B$)', r'$A^c = \{5,6\}$ och förklaring (i $U$ men inte i $A$)'])
O('ma10', 'A', 'MAN', False, r'Förklara De Morgans lagar, $(A \cup B)^c = A^c \cap B^c$ och $(A \cap B)^c = A^c \cup B^c$, med ett Venndiagram eller ett exempel, och förklara varför de gäller.',
  [r'Utanför $A \cup B$ betyder varken i $A$ eller i $B$, alltså i $A^c$ och i $B^c$: $(A \cup B)^c = A^c \cap B^c$.', r'Utanför $A \cap B$ betyder att elementet saknas i $A$ eller i $B$: $(A \cap B)^c = A^c \cup B^c$.', r'Exempel: $U = \{1, \dots, 6\}$, $A = \{1, 2, 3\}$ och $B = \{3, 4\}$ ger $(A \cup B)^c = \{5, 6\} = A^c \cap B^c$.'],
  [r'Förklarar första lagen: utanför unionen betyder utanför både $A$ och $B$', r'Förklarar andra lagen: utanför snittet betyder utanför $A$ eller utanför $B$', r'Använder Venndiagram eller ett konkret exempel som visar att lagarna stämmer'])
N('ma11', 'C', 'MAN', False, r'I en klass med 32 elever spelar 15 fotboll, 12 innebandy och 10 basket. 5 spelar fotboll och innebandy, 4 fotboll och basket, 3 innebandy och basket, och 2 spelar alla tre. Hur många spelar ingen av sporterna?', 5, 'elever',
  [r'Minst en sport: $15 + 12 + 10 - 5 - 4 - 3 + 2 = 27$.', r'Ingen sport: $32 - 27 = 5$.'])
N('ma12', 'C', 'MAN', False, r'Hur många av heltalen 1 till 1 000 är delbara med 3 eller 7, men inte med båda?', 381, 'tal',
  [r'Delbara med 3: $\lfloor 1000/3 \rfloor = 333$. Med 7: $\lfloor 1000/7 \rfloor = 142$.', r'Med båda, alltså med 21: $\lfloor 1000/21 \rfloor = 47$.', r'Snittet ska bort ur båda mängderna: $333 + 142 - 2 \cdot 47 = 381$.'])
N('ma13', 'A', 'MAN', True, r'Hur många av heltalen 1 till 1 000 är inte delbara med något av talen 2, 3, 5 och 7?', 228, 'tal',
  [r'Ett tal i taget: $500 + 333 + 200 + 142 = 1\,175$.', r'Två i taget (6, 10, 14, 15, 21, 35): $166 + 100 + 71 + 66 + 47 + 28 = 478$.', r'Tre i taget (30, 42, 70, 105): $33 + 23 + 14 + 9 = 79$. Alla fyra (210): 4.', r'Minst ett: $1\,175 - 478 + 79 - 4 = 772$.', r'Inget: $1\,000 - 772 = 228$.'])
N('ma14', 'C', 'MAN', False, r'Hur många delmängder av $\{1, 2, \dots, 10\}$ innehåller minst ett jämnt tal?', 992, 'delmängder',
  [r'Räkna med komplementet: delmängder utan jämna tal, alltså delmängder av $\{1, 3, 5, 7, 9\}$: $2^5 = 32$.', r'Alla delmängder: $2^{10} = 1\,024$.', r'$1\,024 - 32 = 992$.'])
N('ma15', 'A', 'MAN', False, r'Hur många delmängder av $\{1, 2, \dots, 8\}$ har jämn elementsumma? Den tomma mängden har summan 0.', 128, 'delmängder',
  [r'Para ihop varje delmängd utan 1 med samma delmängd plus 1.', r'Summorna i ett par skiljer sig med 1, så exakt en av dem är jämn.', r'Det finns $2^8 / 2 = 128$ par, alltså 128 delmängder med jämn summa.'])
N('ma16', 'C', 'MAN', False, r'Universalmängden $U$ har 50 element, $|A| = 30$ och $|B| = 25$. Vilket är det minsta möjliga antalet element i $A \cap B$?', 5, 'element',
  [r'$|A \cup B| = |A| + |B| - |A \cap B|$ och $|A \cup B| \leq 50$.', r'$30 + 25 - |A \cap B| \leq 50$ ger $|A \cap B| \geq 5$.', r'5 går att få när $A \cup B = U$.'])
O('ma17', 'A', 'MAN', False, r'Bevisa att $(A \cap B)^c = A^c \cup B^c$ genom att visa att varje element i vänster led finns i höger led och tvärtom.',
  [r'Ta $x \in (A \cap B)^c$. Då ligger $x$ inte i både $A$ och $B$, så $x \notin A$ eller $x \notin B$.', r'Alltså $x \in A^c$ eller $x \in B^c$, det vill säga $x \in A^c \cup B^c$.', r'Omvänt: om $x \in A^c \cup B^c$ saknas $x$ i $A$ eller i $B$, så $x \notin A \cap B$ och $x \in (A \cap B)^c$.', r'Båda riktningarna gäller, så mängderna är lika.'],
  [r'Visar att ett element i $(A \cap B)^c$ finns i $A^c \cup B^c$', r'Visar den omvända riktningen', r'Drar slutsatsen att mängderna är lika'])
O('re3', 'A', 'MAN', False, r'Visa med multiplikationsprincipen att en mängd med $n$ element har $2^n$ delmängder, och förklara varför det stämmer med $\binom{n}{0} + \binom{n}{1} + \dots + \binom{n}{n}$.',
  [r'Varje element är med eller inte: 2 val per element ger $2^n$ delmängder.', r'Räknat efter storlek: $\binom{n}{k}$ delmängder med $k$ element. Summera över $k = 0, \dots, n$.', r'Båda räknar samma delmängder, så $\sum_{k=0}^{n}\binom{n}{k} = 2^n$. Det följer också av binomialsatsen för $(1+1)^n$.'],
  [r'Använder multiplikationsprincipen: två val för varje element ger $2^n$', r'Räknar delmängderna efter storlek med $\binom{n}{k}$ och summerar', r'Kopplar ihop de två metoderna (till exempel med binomialsatsen för $(1+1)^n$)'])

# ================= PRB: problemlösning (blandat, frågan säger inte vilken metod som gäller)
N('pr1', 'E', 'PRB', False, r'Fyra vänner ska ta ett foto där alla står på en rad. Hur många olika foton kan de ta?', 24, 'foton',
  [r'Alla fyra ställs i en ordning, och ordningen ger olika foton: $4!$.', r'$4! = 4 \cdot 3 \cdot 2 \cdot 1 = 24$.'])
N('pr2', 'E', 'PRB', False, r'Av 9 kompisar får 3 följa med på en resa. Hur många olika resesällskap kan det bli?', 84, 'sällskap',
  [r'Ett sällskap är bara en grupp, ordningen spelar ingen roll: $\binom{9}{3}$.', r'$\binom{9}{3} = \dfrac{9 \cdot 8 \cdot 7}{3 \cdot 2 \cdot 1} = 84$.'])
N('pr3', 'E', 'PRB', False, r'Ett cykellås har tre rattar med siffrorna 0 till 9. Hur många inställningar finns det?', 1000, 'inställningar',
  [r'Varje ratt ställs in för sig, och samma siffra får förekomma flera gånger.', r'Multiplikationsprincipen: $10 \cdot 10 \cdot 10 = 1\,000$.'])
N('pr4', 'E', 'PRB', False, r'Sex elever tävlar i en frågesport. Det finns ett förstapris och ett andrapris. På hur många sätt kan priserna delas ut?', 30, 'sätt',
  [r'Priserna är olika, så det spelar roll vem som får vilket.', r'Förstapris: 6 sätt. Andrapris: 5 sätt.', r'$6 \cdot 5 = 30$.'])
N('pr5', 'C', 'PRB', False, r'En hylla ska ha 4 olika mattebokar och 3 olika fysikböcker. Mattebokarna ska stå tillsammans. På hur många sätt kan böckerna ställas?', 576, 'sätt',
  [r'Se mattebokarna som ett block. Då ordnas blocket och de 3 fysikböckerna: $4! = 24$ sätt.', r'Inne i blocket ordnas mattebokarna: $4! = 24$ sätt.', r'$24 \cdot 24 = 576$.'])
N('pr6', 'C', 'PRB', False, r'I en schackturnering med 10 spelare möter alla varandra exakt en gång. Hur många partier spelas?', 45, 'partier',
  [r'Ett parti bestäms av vilka 2 spelare som möts, ordningen spelar ingen roll.', r'$\binom{10}{2} = \dfrac{10 \cdot 9}{2} = 45$.'])
N('pr7', 'C', 'PRB', False, r'En påse innehåller 5 vita och 4 svarta kulor, alla numrerade. Man tar 3 kulor. På hur många sätt kan man få exakt 2 vita?', 40, 'sätt',
  [r'Två vita av fem: $\binom{5}{2} = 10$.', r'En svart av fyra: $\binom{4}{1} = 4$.', r'Multiplikationsprincipen: $10 \cdot 4 = 40$.'])
N('pr8', 'C', 'PRB', False, r'Hur många ord (även utan betydelse) kan man bilda av bokstäverna i KLASS om de två S:en inte får stå bredvid varandra?', 36, 'ord',
  [r'Alla ord: 5 bokstäver med två S, $\dfrac{5!}{2!} = 60$.', r'S:en bredvid varandra: se SS som en bokstav, då ordnas 4 enheter: $4! = 24$.', r'Komplementet: $60 - 24 = 36$.'])
N('pr9', 'C', 'PRB', False, r'En fyrsiffrig kod har fyra olika siffror (0 till 9) som står i stigande ordning, till exempel 0479. Hur många sådana koder finns det?', 210, 'koder',
  [r'När fyra siffror är valda finns bara ett sätt att skriva dem i stigande ordning.', r'Det räcker alltså att välja vilka 4 siffror: $\binom{10}{4}$.', r'$\binom{10}{4} = \dfrac{10 \cdot 9 \cdot 8 \cdot 7}{4 \cdot 3 \cdot 2 \cdot 1} = 210$.'])
N('pr10', 'C', 'PRB', True, r'Ett fotbollslag har 11 spelare. Tränaren väljer en målvakt och sedan fyra straffskyttar bland de andra, som ska skjuta i en bestämd turordning. På hur många sätt kan det göras?', 55440, 'sätt',
  [r'Målvakten: 11 sätt.', r'Fyra skyttar i ordning bland de 10 andra: $10 \cdot 9 \cdot 8 \cdot 7 = 5\,040$.', r'$11 \cdot 5\,040 = 55\,440$.'])
N('pr11', 'C', 'PRB', False, r'En kommitté med 5 personer ska väljas bland 7 elever från klass 2A och 5 elever från klass 2B. Varje klass ska ha minst 2 i kommittén. Hur många kommittéer finns det?', 560, 'kommittéer',
  [r'Möjliga fall: 2 från 2A och 3 från 2B, eller 3 från 2A och 2 från 2B.', r'Fall 1: $\binom{7}{2} \cdot \binom{5}{3} = 21 \cdot 10 = 210$.', r'Fall 2: $\binom{7}{3} \cdot \binom{5}{2} = 35 \cdot 10 = 350$.', r'Additionsprincipen: $210 + 350 = 560$.'])
N('pr12', 'C', 'PRB', False, r'Tre olika priser lottas ut bland 10 elever, och samma elev kan vinna flera priser. På hur många sätt kan priserna fördelas?', 1000, 'sätt',
  [r'Varje pris kan gå till vilken elev som helst, oberoende av de andra.', r'$10 \cdot 10 \cdot 10 = 1\,000$.'])
N('pr13', 'C', 'PRB', False, r'På hur många sätt kan man välja tre olika tal bland 1, 2, …, 20 så att summan blir jämn?', 570, 'sätt',
  [r'Det finns 10 jämna och 10 udda tal. Summan är jämn om antalet udda tal är 0 eller 2.', r'Tre jämna: $\binom{10}{3} = 120$.', r'Ett jämnt och två udda: $10 \cdot \binom{10}{2} = 10 \cdot 45 = 450$.', r'$120 + 450 = 570$.'])
N('pr14', 'C', 'PRB', False, r'En signal består av tre flaggor som hissas ovanför varandra på en stång. Det finns sju flaggor i olika färger. Hur många signaler finns det?', 210, 'signaler',
  [r'Placeringen uppifrån och ned ger olika signaler, och varje flagga finns bara en gång.', r'$7 \cdot 6 \cdot 5 = 210$.'])
N('pr15', 'A', 'PRB', False, r'Fyra par (åtta personer) ska sitta på en rad med åtta stolar så att varje par sitter bredvid varandra. På hur många sätt kan det göras?', 384, 'sätt',
  [r'Se varje par som ett block. De fyra blocken ordnas: $4! = 24$.', r'Inne i varje block finns 2 ordningar: $2^4 = 16$.', r'$24 \cdot 16 = 384$.'])
N('pr16', 'A', 'PRB', False, r'Tre likadana torn ska ställas på ett schackbräde med $8 \times 8$ rutor så att inga två står i samma rad eller samma kolumn. På hur många sätt kan det göras?', 18816, 'sätt',
  [r'Välj vilka 3 rader som används: $\binom{8}{3} = 56$.', r'Raderna tas uppifrån och ned och får var sin kolumn, alla olika: $8 \cdot 7 \cdot 6 = 336$.', r'Tornen är likadana, så inget mer att dividera bort: $56 \cdot 336 = 18\,816$.'])
N('pr17', 'A', 'PRB', False, r'Nio olika böcker ska delas ut så att Ali får 4, Bea får 3 och Cleo får 2. På hur många sätt kan det göras?', 1260, 'sätt',
  [r'Ali väljer först: $\binom{9}{4} = 126$.', r'Bea av de 5 som är kvar: $\binom{5}{3} = 10$. Cleo får resten: $\binom{2}{2} = 1$.', r'$126 \cdot 10 \cdot 1 = 1\,260$, vilket är samma sak som $\dfrac{9!}{4! \cdot 3! \cdot 2!}$.'])
N('pr18', 'A', 'PRB', False, r'Hur många positiva heltal mindre än 10 000 har siffersumman 3?', 20, 'tal',
  [r'Skriv talen med fyra siffror, 0000 till 9999. Siffrorna ska ha summan 3, och ingen siffra kan bli större än 3.', r'Fall: en siffra är 3 (4 tal), en 2 och en 1 ($4 \cdot 3 = 12$ tal), eller tre ettor ($\binom{4}{3} = 4$ tal).', r'$4 + 12 + 4 = 20$. Talet 0000 har summan 0 och räknas inte.'])
N('pr19', 'A', 'PRB', False, r'Sex personer ska sitta runt ett runt bord. Två av dem, Sam och Tea, vill inte sitta bredvid varandra. Placeringar som bara skiljer sig genom en rotation räknas som lika. Hur många placeringar finns det?', 72, 'placeringar',
  [r'Alla placeringar: fixera en person, de andra 5 ordnas: $5! = 120$.', r'Sam och Tea bredvid varandra: se dem som ett block, 5 enheter runt bordet ger $4! = 24$, gånger 2 ordningar inne i blocket: $48$.', r'Komplementet: $120 - 48 = 72$.'])
N('pr20', 'A', 'PRB', False, r'En kod består av sex tecken: exakt tre A och tre B, till exempel ABBABA. Hur många koder finns det där inga tre A står i följd?', 16, 'koder',
  [r'Alla koder: välj platserna för de tre A:na, $\binom{6}{3} = 20$.', r'Tre A i följd: blocket AAA kan börja på plats 1, 2, 3 eller 4, alltså 4 koder.', r'$20 - 4 = 16$.'])

if __name__ == '__main__':
    ids = [q['id'] for q in Q]
    assert len(ids) == len(set(ids)), 'dubblett-id'
    for q in Q:
        assert q['l'] in 'ECA' and q['t'] in ('MUL', 'PER', 'KOM', 'BIN', 'LAD', 'MAN', 'PRB') and q['steps']
    json.dump(Q, open('q.json', 'w'), ensure_ascii=False, indent=0)
    from collections import Counter
    print(len(Q), dict(Counter(q['t'] for q in Q)), dict(Counter(q['l'] for q in Q)), 'miniräknare:', sum(q['calc'] for q in Q))
