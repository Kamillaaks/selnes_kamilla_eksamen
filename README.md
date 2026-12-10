# Dyrepensjonatet

Navn: Kamilla Selnes

## 1. Kjøreinstruksjoner
Applikasjonen er utviklet med Python, Flask og MySQL. Under utviklingen har jeg brukt PyCharm, DataGrip og Docker Desktop.

### 1.1 Oppsett av Python-miljø
Åpne prosjektmappen i ønsket utviklingsmiljø og opprett et virtuelt miljø ved å kjøre følgende kommando i terminalen:

```python -m venv .venv```

Aktiver deretter det virtuelle miljøet (Windows PowerShell):

```.\.venv\Scripts\Activate.ps1```

Installer nødvendige Python-pakker:

```python -m pip install -r requirements.txt```

### 1.2 Oppsett av database
- Start MySQL-serveren.
- Koble til MySQL-serveren i DataGrip eller en annen SQL-klient.
- Kjør filen ```database.sql``` for å opprette databasen, tabellene og tilhørende eksempeldata.

Merk: dersom ```database.sql``` kjøres på nytt, vil eksisterende tabeller slettes og opprettes på nytt
med de opprinnelige eksempeldataene.

### 1.3 Konfigurering av miljøvariabler
Opprett en fil med navnet ```.env``` i prosjektets rotmappe. Denne skal inneholde følgende miljøvariabler:
- DB_HOST - adressen til MySQL-serveren
- DB_PORT - portnummer
- DB_USER - brukernavn
- DB_PASWORD - passord
- DB_NAME - dyrepensjonat

Verdiene må tilpasses brukerens eget databaseoppsett.

Filen ```.env``` er ikke inkludert i innleveringen av sikkerhetsmessige årsaker.

### 1.4 Starte applikasjonen
Start Flask-applikasjonen ved å kjøre følgende kommando i terminalen fra prosjektets rotmappe:

```python -m flask run```

Åpne så følgende adresse i nettleseren: 

http://127.0.0.1:5000/

Dersom du ønsker å stoppe applikasjonen, trykker du Ctrl + C i terminalen.

## Løsningsbeskrivelse
Jeg har utviklet en webapplikasjon for et dyrepensjonat. Jeg har brukt Python, Flask, Jinja2 og MySQL.
Applikasjonen gjør det mulig å se en oversikt over registrerte opphold, registrere nye oppholdm, redigere eksisterende opphold
og slette opphold (CRUD). 

### Prosjektstruktur
Jeg har valgt å dele opp prosjektet for å skille mellom de ulike ansvarsområdene i applikasjonen:
- ```app.py``` håndterer routes, validering av brukerinput og kommunikasjon mellom databasen og HTML-sidene
- ```database.py``` inneholder en Database-klasse med metoder for datatilkobling og SQL-spørringer
- ```templates/``` inneholder HTML-filer som bruker Jinja2 til å vise dynamisk innhold fra databasen
- ```static/``` inneholder CSS for applikasjonens utseende

### Tekniske valg
Jeg har forsøkt å følge DRY-prinsippet ved å gjenbruke blant annet tilkoblingsteknikken til databasen og valideringsfunksjonen
for registrering og redigering av opphold.

Jeg har brukt parameteriserte SQL-spørringer og miljøvariabler for å håndtere tilkoblingsopplysninger.

Applikasjonen validerer brukerinput både i frontend og backend. Den kontrollerer også om et rom allerede er opptatt
i den valgte perioden, sånn at overlappende bestillinger kan forhindres ved registrering og redigering.

Applikasjonen er avgrenset til administrasjon av opphold. Det er derfor ikke mulig å registrere, rediger eller slette eiere, kjæledyr
eller rom gjennom brukergrensesnittet. 

For utformingen av brukergrensesnittet har jeg gjenbrukt og tilpasset deler av CSS fra min egen protefølje.

## 3. Implementasjon av ER-diagrammet
Jeg har tatt utgangspunkt i det utdelte ER-diagrammet ved opprettelsen av databasen ```dyrepensjonat```. Databasen består av fire
tabeller: ```owners```, ```pets````, ```rooms``` og ```stays```. 

### Relasjoner
Jeg har implementert relasjonene fra ER-diagrammet ved hjelp av fremmednøkler (FOREIGN KEY).
- ```owners``` og ```pets``` har en-til-mange-relasjon (one-to-many). En eier kan ha flere kjæledyr, men hvert kjæledyr
kan kun ha en eier.
- ```pets``` og ```stays```har en-til-mange-relasjon. Et kjæledyr kan ha flere opphold, men hvert opphold er knyttet til bare
et kjæledyr.
- ```rooms``` og ```stays``` har en-til-mange-relasjon. Et rom kan benyttes til flere opphold over tid, men kan ikke være
opptatt av flere kjæledyr samtidig. 

Kontroll av overlappende opphold er implementert i Flask-ap+plikasjonen ved hjelp av en SQL-spørring.

### Datatyper
Jeg valgte datatype basert på hvilken informasjon de ulike kolonnene skulle inneholde:
- INT for primærnøkler og fremmednøkler
- VARCHAR for blant annet navn, telefonnummer, e-postadresse og romnummer
- DATE for innsjekkings- og utsjekkingsdato
- DECIMAL(8,2) for pris per døgn, sånn at prisen lagres med to desimaler

### Dataintegritet
Alle tabellene har en primærnøkkel med AUTO_INCREMENT. Jeg har brukt NOT NULL på obligatoriske felt og UNIQUE på telefonnummer, e-postadresse
og rumnummer, for å unngå duplikater i disse kolonnene.

Fremmednøklene sikrer at det ikke kan opprettes referanser til eiere, kjæledyr eller rom som ikke eksisterer i databasen.

### Eksempeldata
Databasen inneholder totalt 38 rader med eksempeldata. Disse er fordelt på fire tabeller:
- 5 eiere
- 8 kjæledyr
- 10 rom
- 15 opphold

Tabellene opprettes i en rekkefølge som tar hensyn til avhengighetene mellom dem. SQL-filen kan kjøres flere ganger uten 
manuell opprydding, ved at eksisterende tabeller slettes før de opprettes på nytt. 

## 4. Testtilfeller
Jeg har gjennomført manuell testing av applikasjonen fortløpende under utviklingen. Jeg har testet både gyldige og ugyldige
verdier, og brukt DataGrip til å kontrollere at endringene i applikasjonen også gjenspeiles i databasen. 

| Testtilfelle | Forventet resultat | Faktisk resultat |
|--------------|--------------------|------------------|
| Vise oversikt over opphold | Registrerte opphold vises med tilhørende kjæledyr, eier, rom og datoer | Alle registrerte opphold ble vist med tilhørende informasjon |
| Registrere et gyldig opphold | Oppholdet lagres i databasen og vises i oversikten | Oppholdet ble lagret og vist i oversikten. Lagringen ble bekreftet i DataGrip |
| Registrere et opphold med ugyldige datoer | Brukeren får en feilmelding, og oppholdet lagres ikke | Feilmeldingen ble vist, og oppholdet ble ikke lagret |
| Registrere et opphold i et opptatt rom | Brukeren får beskjed om at rommet er opptatt i den valgte perioden | Feilmelding om at rommet var opptatt ble vist, og registreringen ble avvist |
| Lagre et opphold uten endringer | Oppholdet lagres uten at det oppstår en konflikt med seg selv | Oppholdet kunne lagres uten konflikt med seg selv |
| Redigere et eksisterende opphold | Endringene lagres i databasen og vises i oversikten | Ved første test nøe datoene lagret i motsatt rekkefølge. Etter korrigering av argumentrekkefølgen ble testen gjennomført på nytt med forventet resultat |
| Lagre et opphold uten endringer | Oppholdet lagres uten at det oppstår en konflikt med selv | Oppholdet kunne lagres uten konflikt med seg selv |
| Redigere et opphold sånn at det overlapper med et annet opphold i samme rom | Brukeren får en feilmelding og endringene lagres ikke | Feilmeldingen ble vist, og endringene ble ikke lagret |
| Avbryte sletting av et opphold | Oppholdet beholdes i databasen | Oppholdet ble ikke slettet |
| Bekrefte sletting av et opphold | Oppholdet taes bort fra databasen | Oppholdet ble fjernet fra både oversikten og databasen |
| Sende inn skjema med manipulert ID | Backend-valideringen avviser den ugyldige verdien | Backend-valideringen avviste ugyldig ID, selv om frontend-valideringen ble omgått |
| Kjøre ```database.sql``` flere ganger | Databasen tilbakestilles til de opprinnelige eksempeldataene uten manuell opprydding | SQL-scriptet kunne kjøres gjentatte ganger. Databasen ble tilbakestilt til de 38 opprinnelige radene med eksempeldata |
| Sortering av romnummer | Romnummer vises i numerisk rekkefølge | Romnummer ble først sortert alfabetisk fordi datatypen er VARCHAR. Dette ble løst ved hjelp av CAST i SQL-spørringen |
| Utilgjengelig databaseserver | Applikasjonen håndterer manglende databasetilkobling på en forståelig måte | Applikasjonen viste en teknisk feilmelding (OperationalError). Dette er fortsatt en kjent begrensning |

## 5. Kjente feil og begrensninger
Etter gjenomført testing kjenner jeg ikke til noen gjenværende feil i den grunnleggende CRUD-funksjonaliteten. Applikasjonen
har likevel enkelte begrensinger. 

### Administrasjon av eiere, kjæledyr og rom
Applikasjonen er avgrenset til administrasjon av opphold. Det er derfor ikke mulig å registrere, redigere eller slette eiere, kjæledyr
eller rom gjennom brukergrensesnittet. Ved registrering av et nytt opphold må brukeren velge blant kjæledyr og rom som allerede finnes
i databasen.

### Feilhåndtering av overlappende opphold
Applikasjonen har noe feilhåndtering knyttet til databasetilkoblingen, men mangler en brukervennlig feilmelding i nettleseren
dersom databaseserveren er utilgjengelig.

### Kontroll av overlappende opphold
Applikasjonen kontrollerer om det valgte rommet er tilgjengelig i den aktuelle perioden. Men det kontrolleres ikke om kjæledyret allerede
gar et registrert opphold i et annet rom i samme periode. 

Kontroll av romtilgjengelighet og lagring av opphold skjer også gjennom separate databaseoperasjoner. Dette kan være en 
begrensning dersom flere brukere forsøker å reservere rom samtidig.

### Testing
Testingen er gjenomført manuelt. Ved videreutvikling av applikasjonen kunne det nok vært hensiktsmessig å implementere automatiserte
tester.

### Videreutvikling
Ved videreutvikling av denne applikasjonen, så ville jeg blant annet ha implementert CRUD-funksjonalitet for eiere,
kjæledyr og rom. Jeg ville også forbedret feilhåndteringen og utvidet valideringen. Dette hadde gjort applikasjonen mer
anvendelig for et ekte dyrepensjonat.

## 6. KI-dokumentasjon
Jeg har valgt å bruke ChatGPT som et hjelpemiddel under denne eksamen. Jeg har brukt den både som faglig støtte, og som
et verktøy for å strukturere arbeidsprosessen min.

### Strukturering og planlegging
Jeg har ofte mange tanker og ideer samtidig, og har derfor hatt stor nytte av å bruke KI til å sortere disse. Jeg har brukt
KI til å holde oversikt over hva jeg har gjennomført, hva som gjenstår, og om jeg hadde fått med meg alle krav. Jeg prøvde
først å gjøre dette ved å skrive ned for hand hva jeg hadde gjennomført, hva som gjensod og om jeg fikk med meg alle krav. 
Dette var veldig tidskrevende, og jeg fant ut at det var lettere å dele disse tankene med ChatGPT.

Jeg brukte den også som en sparringspartner for å diskutere egne ideer, løsningsforslag og refleksjoner underveis i utviklingen.
Den funket også som en rubber duck når jeg ikke helt klarte å se hva som manglet og var feil i egen kode.

### Faglig og teknisk støtte
Under utviklingen har jeg blant annet brukt KI til:
- Å finne relevant dokumentasjon og faglige kilder
- Forklaring av faglige konsepter og syntaks når jeg ikke helt har forstått hva folk på internett faktisk mener med forklaringene sine
- Å få hjelp når jeg har brukt lang tid til å feilsøke, og ikke finner feilen
- Eksempler på kode og syntaks (Dette gja meg mer jobb, for jeg ville ikke bruke kode skrevet av ChatGPT, så da måtte jeg finne andre måter å gjøre det på)

Jeg har forsøkt å løse oppgavene selv flr jeg har bedt om hjelp. Det har vært viktig for meg å forstå hvordan og hvorfor koden
fungerer, fremfor å bare få en ferdigskrevet løsning. Jeg har selv vurdert forslagene fra KI, arbeidet med implementasjonen
og gjennomført testingen av applikasjonen.

### Refleksjon rundt egen KI-bruk
For meg har KI vært nyttig som et hjelpemiddel for å holde oversikt over prosjektet som helhet. Det ble lettere å konsentrere
seg om en ting av gangen, i stedet for å hoppe fram og tilbake fordi jeg kommer på ting jeg har glemt/trenger i en annen del
av oppgaven.

Jeg har også hatt nytte av å diskutere egne løsninger og utfordringer underveis. Jeg opplever at det å sette ord på tankene
mine og diskutere egne løsningsforslag hjelper meg med å forstå problemstillinger bedre. Oftest kommer jeg fram til en løsning
ved bare å formulere hva jeg tenker.

Når jeg jobber selvstendig med et større prosjekt, setter jeg pris på å ha et verktøy jeg kan bruke til å diskutere faglige
spørsmål, reflektere ovewr egne valg og kontrollere at jeg ikke har glemt noe.

Selv om jeg ser flere fordeler med å bruke KI som et hjelpemiddel, så kjenner jeg at jeg savner å kunne diskutere faglige
problemstillinger med andre mennesker. Som nettstudent blir det jo veldig mye selvstendig jobbing, og jeg savner muligheten
til å diskutere ulike løsningsforslaag med medstudenter og lære av deres erfaringer og perspektiver.

KI gir meg muligheten til å diskutere tanker og ideer underveis i arbeidsprosessen, men jeg mener likevel at det absolutt ikke kan 
erstatte den faglige og ikke minst sosiale verdien av å samarbeide med andre mennesker.

Jeg ser derfor på KI som et verdifullt tilskudd til læringen min, men det er virkelig ikke en erstatting for menneskelig
samarbeid, faglige diskusjoner eller undervisning.
