"""Systemkataloget på nordagent.dk.

Hvert system bliver til en side på /systemer/<slug>/.
Trin: (hvem, overskrift, forklaring). Hvem er en af:
  "in"  = noget kommer ind    "ai" = AI-agenten
  "sys" = jeres system         "hum" = et menneske

Regler for teksterne (fra sproggennemgangen november 2026):
  ingen tankestreger som tegnsætning, sig hvem der gør noget,
  hverdagsord, ingen opfundne tal, kunder eller resultater.
"""

OMRAADER = [
    {"id": "salg", "navn": "Salg og kunder",
     "tekst": "Systemer, der finder nye kunder og holder styr på dem, I allerede har."},
    {"id": "oekonomi", "navn": "Økonomi",
     "tekst": "Systemer, der tager sig af fakturaer, bilag og tal, så bogholderiet bruger mindre tid på at taste."},
    {"id": "administration", "navn": "Administration",
     "tekst": "Systemer til det papirarbejde, der følger med nye kunder, tilbud og aftaler."},
    {"id": "rekruttering", "navn": "Rekruttering",
     "tekst": "Systemer, der tager det praktiske arbejde, når I skal ansætte nye folk."},
]

SYSTEMER = [
    {
        "slug": "leadgenerering", "omraade": "salg", "navn": "Leadgenerering", "om": "leadgenerering",
        "kort": "Finder virksomheder, der kunne blive jeres kunder, undersøger dem og lægger de bedste ind i jeres CRM.",
        "problem": "Det tager lang tid at finde de rigtige virksomheder at kontakte. Sælgerne søger, læser hjemmesider og taster navne ind i CRM'et, før de kan tage den første samtale.",
        "trin": [
            ("in", "I beskriver jeres kunder", "Fx branche, størrelse og område."),
            ("ai", "Agenten finder virksomheder", "Den søger i offentlige registre og på nettet."),
            ("ai", "Den undersøger hver enkelt", "Den læser hjemmesiden og noterer, hvad virksomheden laver."),
            ("sys", "Listen lander i jeres CRM", "Med en kort begrundelse for, hvorfor hver virksomhed passer."),
            ("hum", "En sælger tager kontakten", "Sælgeren vælger, hvem der skal kontaktes, og ringer selv."),
        ],
        "kobler": ["HubSpot", "Pipedrive", "Microsoft Dynamics", "Excel", "Google Sheets", "CVR-registret"],
        "note": [
            "Vi bruger selv dette system til at finde nye kunder til Nordagent.",
            "Systemet finder og undersøger virksomhederne, og jeres sælger tager selv den første kontakt, fx over telefonen. Markedsføringsloven forbyder uopfordrede reklamemails til virksomheder, så systemet sender ingen mails af sig selv.",
        ],
    },
    {
        "slug": "crm-opdatering", "omraade": "salg", "navn": "CRM, der holder sig selv opdateret", "om": "et CRM, der holder sig selv opdateret",
        "kort": "Noterer nye oplysninger fra mails og møder på kundekortet, så ingen skal taste dem ind.",
        "problem": "Kundekortene i CRM'et halter bagefter. Nye kontaktpersoner, aftaler og opfølgninger står i mails og mødenoter, fordi ingen har tid til at taste dem ind.",
        "trin": [
            ("in", "En kunde skriver, eller I holder et møde", "Mailen eller mødenoterne er udgangspunktet."),
            ("ai", "Agenten læser med", "Den finder ud af, hvilken kunde det handler om."),
            ("ai", "Den finder det nye", "Fx en ny kontaktperson, en aftale eller en opfølgning."),
            ("sys", "Kundekortet får et forslag", "Ændringen står klar på kundekortet i jeres CRM."),
            ("hum", "Sælgeren ser det igennem", "Sælgeren godkender ændringen eller retter den."),
        ],
        "kobler": ["HubSpot", "Pipedrive", "Microsoft Dynamics", "Outlook", "Gmail", "Teams"],
    },
    {
        "slug": "moedebooking", "omraade": "salg", "navn": "Mødebooking", "om": "mødebooking",
        "kort": "Finder ledige tider, skriver forslag og følger op, til mødet står i kalenderen.",
        "problem": "Et enkelt møde kan koste en håndfuld mails frem og tilbage, før tidspunktet er på plads.",
        "trin": [
            ("in", "En kunde vil gerne mødes", "Forespørgslen kommer på mail eller via jeres hjemmeside."),
            ("ai", "Agenten finder ledige tider", "Den kigger i jeres kalender."),
            ("ai", "Den skriver et forslag", "Et svar med et par tidspunkter, der passer jer."),
            ("hum", "I sender forslaget", "I ser svaret igennem og sender det. Det kan senere ske automatisk, hvis I vil."),
            ("sys", "Mødet lander i kalenderen", "Når kunden har valgt en tid, bliver invitationen sendt."),
        ],
        "kobler": ["Outlook", "Google Kalender", "Teams", "Google Meet", "HubSpot"],
    },
    {
        "slug": "fakturabehandling", "omraade": "oekonomi", "navn": "Fakturabehandling", "om": "fakturabehandling",
        "kort": "Læser fakturaer fra indbakken og lægger dem klar som udkast i økonomisystemet.",
        "problem": "Fakturaer kommer ind som PDF'er i en mail. Nogen skal åbne dem, finde beløb og leverandør og taste det hele ind i økonomisystemet.",
        "trin": [
            ("in", "En faktura lander i indbakken", "Den kommer ind, som den plejer."),
            ("ai", "Agenten læser fakturaen", "Den åbner den vedhæftede fil."),
            ("ai", "Den finder oplysningerne", "Leverandør, beløb, moms og fakturadato."),
            ("sys", "Et udkast lander i økonomisystemet", "Klar til bogføring. Intet er bogført endnu."),
            ("hum", "En medarbejder godkender", "Først når en medarbejder godkender, bliver fakturaen bogført."),
        ],
        "kobler": ["e-conomic", "Dinero", "Billy", "Uniconta", "Outlook", "Gmail"],
    },
    {
        "slug": "bilagsrykker", "omraade": "oekonomi", "navn": "Bilagsrykker", "om": "bilagsrykkeren",
        "kort": "Holder øje med posteringer uden bilag og skriver en venlig påmindelse til den, der mangler at aflevere.",
        "problem": "Bilag mangler, og nogen skal huske at rykke for dem. Det er tidskrævende at finde ud af, hvem der skal have en påmindelse, og hvad der mangler.",
        "trin": [
            ("sys", "Økonomisystemet viser huller", "Posteringer, der mangler et bilag."),
            ("ai", "Agenten finder ud af, hvem der mangler", "En medarbejder, en kunde eller en leverandør."),
            ("ai", "Den skriver en påmindelse", "Kort og venlig, i jeres egen tone."),
            ("hum", "I godkender påmindelserne", "I ser dem igennem, før de bliver sendt."),
            ("ai", "Bilaget bliver lagt det rigtige sted", "Når bilaget kommer, bliver det koblet til posteringen."),
        ],
        "kobler": ["e-conomic", "Dinero", "Billy", "Uniconta", "Outlook", "Gmail"],
        "note": ["Til revisorer og bogholdere: systemet kan også rykke jeres kunder for bilag, så I ikke selv skal holde regnskab med, hvem der mangler hvad."],
    },
    {
        "slug": "rapportering", "omraade": "oekonomi", "navn": "Månedsrapportering", "om": "månedsrapportering",
        "kort": "Samler tallene fra jeres systemer og har rapporten klar til tiden hver måned.",
        "problem": "Hver måned skal tallene hentes fra flere systemer, sættes ind i et regneark og forklares, før nogen kan bruge dem.",
        "trin": [
            ("in", "Det bliver en ny måned", "Systemet går i gang på en fast dag."),
            ("ai", "Agenten henter tallene", "Fra økonomisystemet, CRM'et og de andre systemer, I bruger."),
            ("ai", "Den sammenligner", "Med sidste måned og med jeres budget."),
            ("ai", "Den skriver en kort forklaring", "På de største ændringer, med almindelige ord."),
            ("hum", "I læser rapporten", "I retter, hvis der er brug for det, og sender den videre."),
        ],
        "kobler": ["e-conomic", "Dinero", "Billy", "Excel", "Google Sheets", "HubSpot"],
    },
    {
        "slug": "kundeonboarding", "omraade": "administration", "navn": "Kundeonboarding", "om": "kundeonboarding",
        "kort": "Samler de dokumenter og oplysninger, I skal bruge fra en ny kunde, og holder styr på, hvad der mangler.",
        "problem": "En ny kunde skal sende ID, oplysninger om virksomheden og underskrevne aftaler. Det kræver mange mails at få det hele og holde styr på, hvad der mangler.",
        "trin": [
            ("in", "En ny kunde siger ja", "Systemet får besked fra jeres CRM eller fra en medarbejder."),
            ("ai", "Agenten sender en liste", "Over det, I skal bruge fra kunden."),
            ("ai", "Den tjekker, hvad der er kommet", "Den holder dokumenterne op mod listen."),
            ("ai", "Den rykker for resten", "En venlig påmindelse om det, der mangler."),
            ("hum", "En medarbejder vurderer kunden", "Medarbejderen ser materialet igennem og godkender kunden."),
        ],
        "kobler": ["Outlook", "Gmail", "SharePoint", "Google Drive", "CVR-registret", "HubSpot"],
        "note": ["Til revisorer og andre, der skal kende deres kunder efter hvidvaskloven: systemet samler materialet, og en medarbejder foretager vurderingen."],
    },
    {
        "slug": "tilbud", "omraade": "administration", "navn": "Tilbud og kontrakter", "om": "tilbud og kontrakter",
        "kort": "Skriver et udkast til tilbud ud fra jeres skabeloner og priser, når en kunde spørger.",
        "problem": "Hvert tilbud bliver skrevet fra bunden eller kopieret fra et gammelt, og så skal priser og vilkår tjekkes igen.",
        "trin": [
            ("in", "En kunde beder om et tilbud", "På mail eller via en formular."),
            ("ai", "Agenten læser forespørgslen", "Den finder ud af, hvad kunden har brug for."),
            ("ai", "Den finder priser og vilkår", "I jeres prisliste og jeres skabeloner."),
            ("sys", "Et udkast ligger klar", "I Word eller Google Docs, med jeres layout."),
            ("hum", "I retter og sender", "I bestemmer, hvad der står i det endelige tilbud."),
        ],
        "kobler": ["Word", "Google Docs", "SharePoint", "Outlook", "HubSpot", "Pipedrive"],
    },
    {
        "slug": "rekruttering", "omraade": "rekruttering", "navn": "Rekrutteringsassistent", "om": "rekrutteringsassistenten",
        "kort": "Samler ansøgningerne, laver et ens overblik over hver enkelt og booker samtaler, så I kan bruge tiden på at vælge.",
        "problem": "Ansøgninger kommer ind fra flere steder. Nogen skal sende kvitteringer, samle dem og finde tider til samtaler, og det tager tid fra det vigtige: at finde den rigtige.",
        "trin": [
            ("in", "Ansøgninger kommer ind", "Fra mail, jobportaler eller jeres hjemmeside."),
            ("ai", "Agenten samler dem ét sted", "Og sender en kvittering til hver ansøger."),
            ("ai", "Den laver et ens overblik", "Uddannelse, erfaring og kontaktoplysninger, sat op på samme måde. Den giver ingen point og sorterer ingen fra."),
            ("hum", "I vælger, hvem I vil tale med", "Udvælgelsen er jeres."),
            ("ai", "Agenten booker samtalerne", "Den finder tider og sender invitationer."),
        ],
        "kobler": ["Outlook", "Gmail", "Teams", "Google Kalender", "Jobindex", "Excel"],
        "note": [
            "Ansøgninger indeholder mange personoplysninger. Vi aftaler med jer, hvad systemet må gemme, og hvor længe.",
            "Efter EU's AI-forordning er AI, der vurderer eller sorterer kandidater, højrisiko fra december 2027. Derfor bygger vi assistenten til det praktiske arbejde, og vi gennemgår reglerne med jer, før vi går i gang.",
        ],
    },
]
