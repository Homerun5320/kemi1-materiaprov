/* ---------- Kunskapsbas: Organisk kemi (genomgång 10–11) och fler förklaringar (tillagt 2026-11-30) ---------- */
K('org-kolvate', 'ORG', 'Kolväten',
  'kolvate|kolvaten|vad ar ett kolvate|mattad|omattad|mattade|omattade|mattat kolvate|omattat kolvate',
  'Kolväten är föreningar som bara består av <b>kol och väte</b>. <b>Mättade</b> kolväten har bara enkelbindningar mellan kolatomerna (alkaner). <b>Omättade</b> har minst en dubbel- eller trippelbindning (alkener, alkyner), och de bindningarna är reaktiva. Kolväten är opolära, så mellan molekylerna finns bara van der Waals-krafter.',
  'org-alkan|org-alken|org-kol');
K('org-kol', 'ORG', 'Varför kol är speciellt',
  'varfor ar kol speciellt|kol speciellt|kolatomens bindningar|kol fyra bindningar|kolkedja|kolkedjor|varfor finns sa manga kolforeningar',
  'Kol har <b>4 valenselektroner</b> och bildar därför <b>fyra kovalenta bindningar</b>. Kolatomer kan binda till varandra i långa <b>kedjor</b>, grenar och <b>ringar</b>, med enkel-, dubbel- eller trippelbindningar, och dessutom till väte, syre, kväve och halogener. Därför finns det miljontals kolföreningar, och de studeras i den <b>organiska kemin</b>.',
  'org-kolvate|org-isomeri|organiska-oorganiska');
K('org-alkan', 'ORG', 'Alkaner',
  'alkan|alkaner|alkanerna|cnh2n 2',
  '<b>Alkaner</b> är mättade kolväten med bara <b>enkelbindningar</b>. Summaformeln är <b>C~n~H~2n+2~</b> och namnen slutar på <b>-an</b>: metan CH~4~, etan C~2~H~6~, propan C~3~H~8~, butan C~4~H~10~. De är opolära, så mellan molekylerna finns bara van der Waals-krafter. Kokpunkten ökar med kedjans längd, eftersom större molekyler har starkare van der Waals-krafter.',
  'org-prefix|org-alken|org-alk-skillnad');
K('org-alken', 'ORG', 'Alkener',
  'alken|alkener|alkenerna|dubbelbindning|dubbelbindningar|cnh2n',
  '<b>Alkener</b> är omättade kolväten med en <b>dubbelbindning</b> mellan två kolatomer. Summaformeln är <b>C~n~H~2n~</b> och namnen slutar på <b>-en</b>: eten C~2~H~4~, propen C~3~H~6~. Ett nummer visar var dubbelbindningen sitter, till exempel 1-buten och 2-buten. Dubbelbindningen gör alkener mer reaktiva än alkaner.',
  'org-alkan|org-alkyn|org-alk-skillnad');
K('org-alkyn', 'ORG', 'Alkyner',
  'alkyn|alkyner|trippelbindning|trippelbindningar',
  '<b>Alkyner</b> är omättade kolväten med en <b>trippelbindning</b>. Summaformeln är <b>C~n~H~2n−2~</b> och namnen slutar på <b>-yn</b>, till exempel etyn C~2~H~2~ (acetylen). <b>Alkadiener</b> har två dubbelbindningar och samma summaformel C~n~H~2n−2~, med ändelsen <b>-dien</b> (pentadien).',
  'org-alken|org-alkan');
K('org-cyklo', 'ORG', 'Cykloalkaner och arener',
  'cykloalkan|cykloalkaner|cyklo|ringformad|aren|arener|bensen|bensenring|aromatisk|toluen',
  '<b>Cykloalkaner</b> är ringformade kolväten med summaformeln C~n~H~2n~ och förledet <b>cyklo-</b>, till exempel cyklopropan och cyklohexan. <b>Arener</b> (aromatiska kolväten) har en ring med <b>delokaliserade elektroner</b> och egna namn, till exempel bensen C~6~H~6~ och toluen.',
  'org-alkan|org-kolvate');
K('org-alk-skillnad', 'ORG', 'Skillnad mellan alkan, alken och alkyn',
  'skillnad alkan alken|skillnaden mellan alkan och alken|alkan och alken|alkaner och alkener|alkan alken alkyn',
  '<b>Alkan</b>: bara enkelbindningar (mättad), C~n~H~2n+2~, ändelse -an (etan). <b>Alken</b>: en dubbelbindning (omättad), C~n~H~2n~, ändelse -en (eten). <b>Alkyn</b>: en trippelbindning (omättad), C~n~H~2n−2~, ändelse -yn (etyn). Varje dubbelbindning gör att molekylen har två väteatomer färre, och omättade kolväten är mer reaktiva.',
  'org-alkan|org-alken|org-alkyn');
K('org-prefix', 'ORG', 'Stamnamnen: hur många kol',
  'prefix|stamnamn|stamkolvate|met et prop but|hur manga kolatomer|antal kolatomer|kedjans langd',
  'Stamnamnet visar hur många kolatomer den längsta kedjan har: <b>met</b> 1, <b>et</b> 2, <b>prop</b> 3, <b>but</b> 4, <b>pent</b> 5, <b>hex</b> 6, <b>hept</b> 7, <b>okt</b> 8, <b>non</b> 9 och <b>dek</b> 10. Ändelsen visar ämnesklassen: -an (alkan), -en (alken), -yn (alkyn), -ol (alkohol) och -syra (karboxylsyra).',
  'org-namngivning|org-alkan');
K('org-namngivning', 'ORG', 'Namngivning av organiska ämnen',
  'namngivning|namnge|namnger man|organiska namn|hur namnger|iupac|namngivningsregler',
  'Så namnger du: 1) Hitta den <b>längsta kolkedjan</b> (stamkolvätet). En funktionell grupp ska alltid ingå i kedjan. 2) <b>Numrera</b> från den ände som ger funktionella gruppen, dubbelbindningen eller substituenterna <b>lägst nummer</b>. 3) <b>Ändelsen</b> visar funktionell grupp eller bindning, med nummer: 2-hexanol, 1-buten. 4) <b>Substituenterna</b> skrivs först, med nummer och i bokstavsordning: 2-metylbutan, 7-etyl-3,5-dimetyldekan, 3-kloropropansyra. Skriv till exempel "Namnge CH3CH2OH" eller "Vad är 2-metylbutan?" så räknar jag ut det.',
  'org-prefix|org-substituent|org-isomeri');
K('org-isomeri', 'ORG', 'Isomeri',
  'isomer|isomerer|isomeri|strukturisomer|strukturisomeri|strukturisomerer',
  '<b>Isomerer</b> har samma summaformel men olika struktur. <b>Strukturisomeri</b> betyder att samma atomer sitter ihop på olika sätt. Exempel: C~5~H~12~ kan vara pentan (rak kedja) eller 2-metylbutan (grenad kedja). Isomererna har olika egenskaper, till exempel olika kokpunkt: den grenade har lägre kokpunkt, eftersom molekylerna inte kan packas lika tätt och van der Waals-krafterna blir svagare.',
  'org-skelett|org-namngivning');
K('org-skelett', 'ORG', 'Skelettformel',
  'skelettformel|skelettformler|rita skelettformel|kolskelett',
  'I en <b>skelettformel</b> ritas bara bindningarna som streck i sicksack. Kolatomerna sitter i <b>hörnen och ändarna</b>, väteatomerna på kolen skrivs inte ut och en dubbelbindning ritas som två streck. Andra atomer och <b>funktionella grupper</b>, till exempel –OH, skrivs ut.',
  'org-isomeri|strukturformel');
K('org-substituent', 'ORG', 'Substituenter',
  'substituent|substituenter|metyl|etyl|metylgrupp|etylgrupp|kloro|fluoro|bromo|halogenerat',
  'En <b>substituent</b> ersätter en väteatom på kolkedjan, till exempel <b>metyl</b> (–CH~3~), <b>etyl</b> (–C~2~H~5~) eller halogenerna <b>fluoro, kloro, bromo</b> och <b>jodo</b>. CH~4~ kan till exempel bli CH~3~Cl (klorometan). I namnet står substituenterna först, med nummer för kolet de sitter på: 2-metylbutan. Två eller tre likadana skrivs di- och tri-: 3,5-dimetyl.',
  'org-namngivning|org-funktionell');
K('org-funktionell', 'ORG', 'Funktionella grupper',
  'funktionell grupp|funktionella grupper|funktionella gruppen',
  'En <b>funktionell grupp</b> är en atomgrupp som ändrar molekylens egenskaper helt. Kursens två är <b>hydroxylgruppen</b> –OH, som ger en <b>alkohol</b> (ändelse -ol), och <b>karboxylgruppen</b> –COOH, som ger en <b>karboxylsyra</b> (ändelse -syra). Kolväten är opolära, men en funktionell grupp gör molekylen polär, så att den kan bilda vätebindningar, får högre kokpunkt och löser sig bättre i vatten.',
  'org-alkohol|org-karboxylsyra|org-polaritet');
K('org-alkohol', 'ORG', 'Alkoholer',
  'alkohol|alkoholer|hydroxylgrupp|hydroxigrupp|hydroxylgruppen|oh grupp|ol andelse|diol|triol',
  '<b>Alkoholer</b> har en <b>hydroxylgrupp</b> (–OH) på kolkedjan och namnen slutar på <b>-ol</b>: metanol CH~3~OH, etanol C~2~H~5~OH, 2-hexanol. Med två eller tre OH-grupper heter de <b>-diol</b> och <b>-triol</b> (2,3-pentandiol). OH-gruppen är polär och bildar <b>vätebindningar</b>, så alkoholer har högre kokpunkt än kolväten av samma storlek, och de korta löser sig i vatten.',
  'org-etanol|org-funktionell|vatebindning');
K('org-etanol', 'ORG', 'Etanol',
  'etanol|sprit|c2h5oh|ch3ch2oh',
  '<b>Etanol</b>, C~2~H~5~OH (CH~3~CH~2~OH), är en alkohol med två kolatomer och en OH-grupp. Den är polär och bildar vätebindningar, så den kokar vid 78 °C, mycket högre än etan (−89 °C). Den blandas med vatten i alla proportioner, men den opolära kolkedjan gör att den också kan lösa vissa opolära ämnen.',
  'org-alkohol|org-polaritet');
K('org-karboxylsyra', 'ORG', 'Karboxylsyror',
  'karboxylsyra|karboxylsyror|karboxylgrupp|karboxylgruppen|cooh|syra andelse|disyra|attiksyra|etansyra|myrsyra|metansyra',
  '<b>Karboxylsyror</b> har en <b>karboxylgrupp</b> (–COOH) och namnen slutar på <b>-syra</b>. Kolet i COOH räknas med i kedjan: metansyra HCOOH (myrsyra), etansyra CH~3~COOH (ättiksyra), propansyra C~2~H~5~COOH. Två grupper ger <b>-disyra</b>. COOH-gruppen är polär och bildar vätebindningar, och den kan lämna ifrån sig en vätejon, så ämnena är sura.',
  'org-funktionell|org-alkohol');
K('org-ester', 'ORG', 'Estrar',
  'ester|estrar|esterbildning',
  '<b>Estrar</b> bildas när en karboxylsyra reagerar med en alkohol, och de luktar ofta frukt. De finns inte med i genomgång 10–11, som tar upp kolväten, alkoholer och karboxylsyror. Fråga läraren om de ingår i provet.',
  'org-karboxylsyra|org-alkohol');
K('org-polaritet', 'ORG', 'Polaritet hos organiska ämnen',
  'organiska amnen polara|ar kolvaten polara|polaritet organisk|kolvaten opolara|varfor ar kolvaten opolara',
  'Kolväten är <b>opolära</b>: skillnaden i elektronegativitet mellan C och H är liten (2,6 − 2,2 = 0,4) och molekylerna är symmetriska. Mellan molekylerna finns bara <b>van der Waals-krafter</b>. En <b>funktionell grupp</b> som –OH eller –COOH, eller en halogen, gör molekylen till en <b>dipol</b>. Etanol har till exempel en polär OH-del och en opolär kolkedja.',
  'org-funktionell|van-der-waals');
K('org-kokpunkt', 'ORG', 'Kokpunkt hos organiska ämnen',
  'kokpunkt kolvaten|kokpunkt alkaner|kokpunkt alkohol|varfor okar kokpunkten|kokpunkt kedjelangd|langre kedja kokpunkt',
  'Hos kolväten <b>ökar kokpunkten med kedjans längd</b>: större molekyler har fler elektroner och större yta, så van der Waals-krafterna blir starkare (metan −162 °C, butan −1 °C, hexan 69 °C). En <b>alkohol</b> har mycket högre kokpunkt än ett kolväte av samma storlek, eftersom OH-grupperna bildar vätebindningar (etan −89 °C, etanol 78 °C). En <b>grenad</b> isomer har lägre kokpunkt än den raka.',
  'org-alkohol|kokpunkt-bindning');

K('mat-kemfys', 'MAT', 'Kemisk och fysikalisk förändring',
  'kemisk forandring|fysikalisk forandring|skillnad kemisk fysikalisk|kemisk och fysikalisk|fysikaliska forandringar|kemiska forandringar|kemisk reaktion eller fasovergang',
  'Vid en <b>fysikalisk förändring</b> ändras bara formen eller fasen, men ämnet är detsamma, till exempel när is smälter eller socker löses i vatten. Det går oftast att gå tillbaka. Vid en <b>kemisk förändring</b> (kemisk reaktion) bildas <b>nya ämnen</b> med nya egenskaper, eftersom bindningar bryts och nya bildas, till exempel när något brinner eller järn rostar.',
  'aggregationstillstand|materia');
K('mat-susp', 'MAT', 'Suspension och emulsion',
  'suspension|suspensioner|emulsion|emulsioner|slamma',
  'En <b>suspension</b> är en heterogen blandning av <b>fasta partiklar i en vätska</b>, till exempel lera i vatten. Partiklarna sjunker till botten om blandningen får stå, och de kan filtreras bort. En <b>emulsion</b> är små droppar av en vätska i en annan som inte blandas, till exempel olja i vatten eller mjölk. En <b>lösning</b> är däremot homogen: det lösta ämnet syns inte och går inte att filtrera bort.',
  'losning|heterogen');
K('bind-intra-inter', 'BIND', 'Intramolekylära och intermolekylära bindningar',
  'intramolekylar|intermolekylar|intramolekylara|intermolekylara|skillnad intramolekylar intermolekylar|inom molekylen|mellan molekylerna',
  '<b>Intramolekylära</b> bindningar finns <b>inom</b> molekylen eller kristallen och håller ihop atomerna: kovalent bindning, jonbindning och metallbindning. De är starka. <b>Intermolekylära</b> bindningar finns <b>mellan</b> molekylerna: jon-dipolbindning, vätebindning, dipol-dipolbindning och van der Waals-krafter. De är mycket svagare. När ett molekylämne kokar bryts bara de intermolekylära bindningarna, och molekylerna är hela.',
  'vatebindning|van-der-waals|kovalent-bindning');
K('bind-jon-kov', 'BIND', 'Jonbindning och kovalent bindning',
  'skillnad mellan jonbindning och kovalent bindning|jonbindning och kovalent bindning|jonbindning kovalent bindning skillnad|jonbindning eller kovalent',
  '<b>Jonbindning</b>: en metall <b>avger</b> elektroner och en ickemetall <b>tar upp</b> dem, så att det bildas positiva och negativa joner som attraherar varandra (NaCl). Skillnaden i elektronegativitet är <b>större än 1,9</b>. <b>Kovalent bindning</b>: två ickemetaller <b>delar</b> elektronpar och bildar molekyler (H~2~O). Skillnaden är <b>under 1,9</b>: under 0,5 är bindningen opolär och 0,5–1,9 polär. Jonföreningar har höga smältpunkter och leder ström som smälta eller lösning. Molekylämnen har oftast låga smältpunkter och leder inte ström.',
  'jonbindning|kovalent-bindning|elektronegativitet');
K('bind-vatten-kp', 'BIND', 'Varför vatten har hög kokpunkt',
  'varfor har vatten hog kokpunkt|vatten hog kokpunkt|vattens kokpunkt|varfor kokar vatten vid 100',
  'Vatten är en liten molekyl, men den kokar vid 100 °C, mycket högre än till exempel metan (−162 °C), som är ungefär lika stor. Orsaken är <b>vätebindningar</b>: O–H-bindningen är starkt polär (skillnad i elektronegativitet 1,2) och molekylen är vinklad, så den är en dipol. Väteatomerna dras till de fria elektronparen på syret i andra molekyler. Varje vattenmolekyl kan bilda flera vätebindningar, och de måste brytas innan vattnet kokar, vilket kräver mycket energi.',
  'vatebindning|kokpunkt-bindning|bind-intra-inter');
K('bind-salt-los', 'BIND', 'Varför salt löser sig i vatten men inte olja',
  'varfor loser sig salt i vatten|salt loser sig i vatten|salt i vatten|olja i vatten|varfor loser sig inte olja|olja och vatten',
  'Vattenmolekylerna är <b>dipoler</b>. När salt (NaCl) läggs i vatten vänder sig syresidan (δ−) mot Na^+^ och vätesidan (δ+) mot Cl^−^. Det bildas <b>jon-dipolbindningar</b> som drar loss jonerna ur kristallen, så att saltet löses. <b>Olja</b> är opolär och kan bara bilda svaga van der Waals-krafter. Vattenmolekylerna håller hellre ihop med varandra med vätebindningar, så oljan löser sig inte. Det är <b>"lika löser lika"</b>.',
  'lika-loser-lika|dipol|vatebindning');
