# Kemi 1 – Materiaprov

Övningsprov för Kemi 1, materia (delprov 1, nivå E–C). Svara med egna ord eller ett tal, jämför med facit och rätta själv.

Hela sidan ligger i `index.html` och behöver ingen server eller inloggning.

## Välj vad du vill öva på

På startsidan kryssar du i vilka områden du vill öva på (atomen, elektroner och atommodeller, periodiska systemet, materia och blandningar, kemisk bindning, laboration och arbetssätt) och väljer läge och antal frågor. Frågorna dras bara från de områden du har valt. Har de valda områdena färre frågor än 10 eller 20 tonas de alternativen ned, och då tas alla frågor i områdena med. Valen sparas i webbläsaren på din egen enhet och går inte att nå av någon annan. Provet innehåller både uppgifter och begreppsfrågor, till exempel "Vad menas med sublimering?". Frågorna följer planeringen fram till E/C-provet. Bindningar mellan molekyler (vätebindning, dipol-dipolbindning, van der Waals-krafter) och löslighet kommer efter det provet och finns därför inte med bland frågorna, men Joels AI-hjälp kan förklara dem.

## Begreppskort

Fliken Begreppskort har kort för alla begrepp i arbetspaketet, grupperna i periodiska systemet, de 20 första grundämnena och sammansatta joner. Varje kort visar vilket område det hör till och vad du ska svara. Varje begreppskort har en förklaring för E och ofta en fördjupning för C. Man kan vända kort, se förklaringen först, skriva svaret (det rättas direkt och små stavfel godkänns) eller para ihop. Kort man inte kan kommer tillbaka i omgången, och vad man kan sparas i webbläsaren.

## Periodiska systemet

Fliken Periodiska systemet visar alla 118 grundämnen på sin plats i tabellen. Rutans färg visar typen av grundämne och beteckningens färg visar fasen vid 20 °C, ungefär som på ptable.com. Tryck på ett grundämne (eller flytta med piltangenterna) för att se typ, grupp, period, atommassa och fas, och för de 20 första också elektronskal, valenselektroner och elektronkonfiguration. Rutan "Framhäv de 20 första grundämnena" tonar ned resten.

## Formler

Formlerna i frågor, kort och Läs är skrivna i LaTeX och görs om till MathML när sidan byggs. Webbläsaren ritar dem själv, så sidan behöver varken externa filer eller skript för dem.

## Typsnitt

Texten står i PT Serif och rubriker, knappar och rutor i PT Sans (ParaType, SIL Open Font License 1.1, se `OFL.txt`). Typsnitten ligger inbyggda i sidan med bara de tecken som behövs, så sidan hämtar inget från någon annan sida.

## Läs

Fliken Läs har en sammanfattning med egna ord av genomgång 2–5 och arbetspaketet, i samma ordning som lektionerna. Varje avsnitt har knappar som startar korten för det avsnittet (och knappar som visar grundämnena i periodiska systemet), och sist finns en checklista. Lärarens egna bilder och texter ligger inte på sidan.

## Joels AI-hjälp och feedback

Knappen "Joels AI-hjälp och feedback" ligger kvar nere till höger på alla skärmar (och finns också längst ned på sidan). Den öppnar en ruta med två flikar.

**Fråga.** Joels AI-hjälp svarar på frågor om kemin direkt i webbläsaren, med en inbyggd sökning över färdiga förklaringar och några räknare (till exempel molekylmassa, antal neutroner och valenselektroner). Den är ingen AI-chatt och ingen språkmodell som skriver egna svar: det finns ingen server, ingen API-nyckel och inga kostnader, och det som skrivs i frågefältet lämnar aldrig sidan. Bara frågor om Kemi 1 – materia besvaras. Allt annat får svaret att det ligger utanför.

**Feedback.** Meddelanden sparas i tabellen `feedback` i Supabase (gratisplanen). Besökare kan bara lägga till rader, med typ, meddelande och eventuellt id på den fråga det gäller. De kan inte läsa, ändra eller ta bort något, varken feedback eller sidan. Läs meddelandena i Supabase under projektet `kemi1-feedback`, Table Editor, `feedback`.

## Se om någon har varit inne

Sidan räknar bara besök: en rad med tidpunkten varje gång någon öppnar den. Inget sparas om vem besökaren är (inga kakor och inget id), och robotar och automatiska tester räknas inte. Längst ned på sidan står att den räknar besök.

Se siffrorna i Supabase under projektet `kemi1-feedback`, Table Editor, vyn `besok_per_dag` (en rad per dag med kolumnerna `besok`, `mina_besok` och `andras_besok`). Varje enskilt besök finns i tabellen `besok`.

Dina egna besök märks som dina om du öppnar sidan en gång med `?mina-besok` sist i adressen, i varje webbläsare du använder: https://homerun5320.github.io/kemi1-materiaprov/kemi/?mina-besok. Med `?inte-mina-besok` tas märkningen bort.

Nycklarna i `index.html` är de publika nycklarna, som är gjorda för att ligga i en webbsida. De ger bara rätt att lägga till feedback och besöksrader, inte att läsa eller ändra något.

## Historia 1a1

Under `historia/` ligger Historia 1a1 med tre flikar (Övningsprov, Begreppskort, Läs): https://homerun5320.github.io/kemi1-materiaprov/historia/. Innehållet bygger på infobladet inför prov 1 och lärobokens sidor 44–45 och 58–71, och har åtta områden: medeltiden, upptäcktsresorna och globaliseringen, världsdelarna binds samman (triangelhandeln, slavhandeln och Asien), reformationen, den vetenskapliga revolutionen, upplysningen, den amerikanska och den franska revolutionen. Det finns 126 frågor på nivå E, C och A (58 på E, 50 på C och 18 på A) och 142 begreppskort. Bokinnehållet läggs in med `python3 kalla/historia/apply.py` (data i `bok_data.py` och `bok_kb.js`), som kan köras flera gånger.

**Bilder i Historia:** Läs har tio historiska bilder (målningar och gravyrer) som alla är public domain, hämtade från Wikimedia Commons. Varje bild har en bildtext med upphovsperson och källa, och listan finns i `bilder/README.md`. Inga bilder från läroboken används.

**Joels AI-hjälp** är ingen AI-chatt utan en egen sökmotor som körs i webbläsaren, med 101 färdiga förklaringar. Om ingen passar söker den även i hela Läs-texten, begreppskorten och facit och visar det som står närmast. Inget du skriver skickas någonstans, den kostar inget och den hämtar inget från någon annan sida. Historia har ingen besöksräkning och ingen feedbackruta.

## Startsida och adresser

Startsidan på https://homerun5320.github.io/kemi1-materiaprov/ låter dig välja ämne. Kemi ligger på `/kemi/`, Historia på `/historia/`, Religion på `/religion/` och Matte 5 på `/matte/`. Startsidan är en enda liten sida utan egen kod som sparar eller räknar något, så besöksräkningen gäller bara Kemi-sidan.

## Religion

Under `religion/` ligger en tredje del med samma tre flikar (Övningsprov, Begreppskort, Läs): https://homerun5320.github.io/kemi1-materiaprov/religion/. Innehållet är byggt efter lektionsmaterialet om judendom, kristendom och islam: 18 skrivfrågor på nivå E, C och A med fokus på jämförelser, 68 begreppskort och en sammanfattning. Den har ingen AI-hjälp och ingen besöksräkning ännu.

## Matte 5

Under `matte/` ligger Matte 5, delprov 2 (kapitel 2.1–2.3): https://homerun5320.github.io/kemi1-materiaprov/matte/. Det finns 150 uppgifter på nivå E, C och A i sju områden. Området Problemlösning har 20 blandade uppgifter där det inte står vilken metod som gäller. Varje uppgift visar om miniräknare är tillåten, och facit visas steg för steg. I träningsläget kan man visa ett steg i taget som ledtråd. Uppgifter man har löst med full poäng hoppas över (sparas bara i webbläsaren), och Joels AI-hjälp förklarar stegen, metoderna och begreppen och räknar ut uttryck som 10 över 3. AI-hjälpen körs helt i webbläsaren och skickar ingenting. Alla räknefacit är kontrollerade genom uppräkning i datorn. Källorna ligger i `kalla/matte/`.

## Joels rättnings-AI (Religion)

På öppna frågor i Religion kan man trycka på **Kolla vad som saknas** innan facit visas. När facit visas fyller AI:n i kryssen för de bedömningspunkter den hittar, visar vad som saknas eller bara finns med delvis, och ger tips (för kort svar, saknade jämförelseord, ingen slutsats på A-nivå). Den letar efter begrepp och resonemang med regler i `kalla/religion/ratt.js`, körs helt i webbläsaren och skickar ingenting. Läggs in med `python3 kalla/religion/ratt_apply.py`.

## Besöksräknaren

Alla fem sidor räknar besök i Supabase-tabellen `besok` (tid, sida och om besöket är ägarens eget). Inga kakor och inget om vem besökaren är. Koden ligger i `kalla/besok/` och läggs in med `python3 kalla/besok/apply.py`.

## Rättnings-AI i Kemi

Kemihjälpen säger nu rätt eller fel. Med en provfråga öppen rättar ”har jag rätt?” (eller ”jag svarade 18”) svaret mot facit eller bedömningspunkterna och visar vad som saknas. Utan provfråga kontrolleras påståenden om grundämnen (protoner, neutroner, valenselektroner, grupp, period, metall/ickemetall, ädelgas, halogen), polaritet, bindningstyp, krafter mellan molekyler och kokpunkter. Öppna frågor i provet har också knappen **Kolla vad som saknas**, och kryssen fylls i när facit visas. Nyckelorden tas automatiskt ur bedömningspunkterna; facit får full poäng på 103 av 106 frågor. Koden ligger i `kalla/kemi/ratt.js` och läggs in med `python3 kalla/kemi/ratt_apply.py`.

## Levande Kemihjälp

Ett samtalslager (`kalla/kemi/levande.js`, läggs in med `python3 kalla/kemi/levande_apply.py` efter `ratt_apply.py`) gör svaren korta och riktade mot frågan (vad, varför, hur, skillnad, exempel), minns vad samtalet handlar om, förstår följdfrågor (”varför då?”, ”ge ett exempel”, ”förklara enklare”, ”berätta mer”, ”hur många protoner har den?”), svarar på två frågor i samma meddelande, ställer två begrepp bredvid varandra vid ”skillnaden mellan …” och kan förhöra (”testa mig”). Alla meningar kommer från sidans eget material, så inget hittas på.

## AI-hjälpen på alla sidor

- **Religion** har nu en egen AI-hjälp, byggd av Historias hjälpmotor och Religion-sidans begreppskort, Läs och facit: `python3 kalla/religion/hjalp_build.py`.
- **Historia och Religion** har samma levande lager som Kemi (korta riktade svar, minne, följdfrågor, två frågor i ett, skillnader, förhör) och rätt/fel-rättning: `python3 kalla/ai/apply.py` (kör efter `kalla/historia/apply.py` och `kalla/religion/hjalp_build.py`). Historia kontrollerar också påståenden om årtal, t.ex. ”Bastiljen stormades 1792, stämmer det?”.
- **Matte** (`kalla/matte/hjalp.js`) säger rätt eller fel på ”jag fick 84” / ”har jag rätt?”, ger en ledtråd när svaret är fel, går vidare med ”nästa steg”, förklarar ”varför?” och ”enklare”, och kan förhöra med ”testa mig”.

## Provlikt i Historia

`python3 kalla/historia/mc_apply.py` (kör efter `apply.py`, före `kalla/ai/apply.py`) bygger 142 flervalsfrågor om begrepp och årtal ur begreppskorten, lägger in 7 långa frågor om orsak och konsekvens (`ok_data.py`) och läget **Som provet**: 10 flerval, 4 korta och 3 långa skrivfrågor, varav minst två om orsak och konsekvens.
