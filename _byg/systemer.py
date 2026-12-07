"""Systemkataloget på nordagent.dk.

SYSTEMER får hver deres side på /systemer/<slug>/.
OGSAA er systemer, vi også bygger. De står som korte linjer på katalogsiden uden egen side.

Trin: (hvem, overskrift, forklaring). Hvem er en af:
  "in"  = noget kommer ind    "ai" = AI-agenten
  "sys" = jeres system         "hum" = et menneske

Regler for teksterne:
  ingen tankestreger som tegnsætning, sig hvem der gør noget, hverdagsord,
  ingen opfundne tal, kunder eller resultater, og intet om pris.
  "kobler" må kun nævne systemer, vi kan stå inde for.
"""

SYSTEMER = [
    {
        "slug": "leadgenerering", "omraade": "Salg og kunder", "navn": "Leadgenerering", "om": "leadgenerering",
        "kort": "Finder virksomheder, der kunne blive jeres kunder, undersøger dem og lægger de bedste ind i jeres CRM.",
        "problem": "Det tager lang tid at finde de rigtige virksomheder at kontakte. Sælgerne søger, læser hjemmesider og taster navne ind i CRM'et, før de kan tage den første samtale.",
        "trin": [
            ("in", "I beskriver jeres kunder", "Fx branche, størrelse og område."),
            ("ai", "Agenten finder og undersøger virksomheder", "Den søger i offentlige registre, læser hjemmesiderne og noterer, hvad hver virksomhed laver."),
            ("sys", "Listen lander i jeres CRM", "Med en kort begrundelse for, hvorfor hver virksomhed passer."),
            ("hum", "En sælger tager kontakten", "Sælgeren vælger, hvem der skal kontaktes, og gør det selv."),
        ],
        "tilpas": [
            "Hvilke brancher, størrelser og områder agenten leder efter",
            "Hvor ofte I vil have nye virksomheder, fx hver uge",
            "Hvad der skal stå om hver virksomhed",
            "Hvem agenten skal springe over, fx jeres nuværende kunder",
        ],
        "ikke": [
            "Det sender ingen mails eller beskeder. Den første kontakt tager I selv.",
            "Det køber ingen lister. Agenten finder selv virksomhederne i åbne kilder.",
        ],
        "kobler": ["HubSpot", "jeres CRM", "Excel", "Google Sheets"],
        "ekstra": 'Vi bruger selv systemet til at finde nye kunder til Nordagent. <a href="/#selv">Se hvordan</a>',
    },
    {
        "slug": "fakturabehandling", "omraade": "Økonomi", "navn": "Fakturabehandling", "om": "fakturabehandling",
        "kort": "Læser fakturaer fra indbakken og lægger dem klar som udkast i økonomisystemet.",
        "problem": "Fakturaer kommer ind som PDF'er i en mail. Nogen skal åbne dem, finde beløb og leverandør og taste det hele ind i økonomisystemet.",
        "trin": [
            ("in", "En faktura lander i indbakken", "Den kommer ind, som den plejer."),
            ("ai", "Agenten læser fakturaen", "Den åbner den vedhæftede fil."),
            ("ai", "Den finder oplysningerne", "Leverandør, beløb, moms og fakturadato."),
            ("sys", "Et udkast lander i økonomisystemet", "Klar til bogføring. Intet er bogført endnu."),
            ("hum", "En medarbejder godkender", "Først derefter bliver fakturaen bogført."),
        ],
        "tilpas": [
            "Hvilke indbakker agenten holder øje med",
            "Hvordan fakturaerne skal konteres, fx efter leverandør",
            "Hvem der godkender hvilke fakturaer",
            "Hvad agenten skal gøre, når den er i tvivl",
        ],
        "ikke": [
            "Det bogfører ikke noget, før en medarbejder har godkendt.",
            "Det betaler ingen fakturaer.",
        ],
        "kobler": ["e-conomic", "Dinero", "Billy", "Outlook"],
    },
    {
        "slug": "kundeonboarding", "omraade": "Administration", "navn": "Kundeonboarding", "om": "kundeonboarding",
        "kort": "Samler de dokumenter og oplysninger, I skal bruge fra en ny kunde, og holder styr på, hvad der mangler.",
        "problem": "En ny kunde skal sende ID, oplysninger om virksomheden og underskrevne aftaler. Det kræver mange mails at få det hele og holde styr på, hvad der mangler.",
        "trin": [
            ("in", "En ny kunde siger ja", "Systemet får besked fra jeres CRM eller fra en medarbejder."),
            ("ai", "Agenten sender en liste", "Over det, I skal bruge fra kunden."),
            ("ai", "Den holder øje med, hvad der kommer", "Den sammenligner dokumenterne med listen og rykker venligt for resten."),
            ("hum", "En medarbejder vurderer kunden", "Medarbejderen ser materialet igennem og godkender kunden."),
        ],
        "tilpas": [
            "Hvilke dokumenter og oplysninger I skal bruge fra en ny kunde",
            "Hvor mange gange og hvor ofte agenten rykker",
            "Hvor dokumenterne skal gemmes",
            "Hvem der får besked, når alt er kommet",
        ],
        "ikke": [
            "Det godkender ingen kunder. Vurderingen foretager en medarbejder.",
            "Det gemmer ikke dokumenterne andre steder end der, hvor I har bestemt.",
        ],
        "kobler": ["Outlook", "Microsoft 365", "Google Workspace", "HubSpot"],
        "ekstra": "Til revisorer og andre, der skal kende deres kunder efter hvidvaskloven: systemet samler materialet, og en medarbejder foretager vurderingen.",
    },
    {
        "slug": "rekruttering", "omraade": "Rekruttering", "navn": "Rekrutteringsassistent", "om": "rekrutteringsassistenten",
        "kort": "Samler ansøgningerne, laver et ens overblik over hver enkelt og booker samtaler, så I kan bruge tiden på at vælge.",
        "problem": "Ansøgninger kommer ind fra flere steder. Nogen skal sende kvitteringer, samle dem og finde tider til samtaler, og det tager tid fra det vigtige: at finde den rigtige.",
        "trin": [
            ("in", "Ansøgninger kommer ind", "Fra mail, jobportaler eller jeres hjemmeside."),
            ("ai", "Agenten samler dem ét sted", "Og sender en kvittering til hver ansøger."),
            ("ai", "Den laver et ens overblik", "Uddannelse, erfaring og kontaktoplysninger, sat op på samme måde for alle."),
            ("hum", "I vælger, hvem I vil tale med", "Udvælgelsen er jeres."),
            ("ai", "Agenten booker samtalerne", "Den finder tider og sender invitationer."),
        ],
        "tilpas": [
            "Hvor ansøgningerne kommer fra",
            "Hvad overblikket over hver ansøger skal indeholde",
            "Hvad der står i kvitteringen til ansøgerne",
            "Hvor længe ansøgningerne bliver gemt",
        ],
        "ikke": [
            "Det giver ingen point og sorterer ingen ansøgere fra. Udvælgelsen er jeres.",
            "Det sender ingen afslag eller tilbud af sig selv.",
        ],
        "kobler": ["Outlook", "Microsoft 365", "Google Workspace"],
        "ekstra": 'Reglerne for AI i rekruttering bliver strammere fra december 2027. <a href="/tryghed/#regler">Læs om reglerne</a>',
    },
]

OGSAA = [
    ("CRM-opdatering", "Noterer nye oplysninger fra mails og møder på kundekortet, så ingen skal taste dem ind."),
    ("Mødebooking", "Finder ledige tider, skriver forslag og følger op, til mødet står i kalenderen."),
    ("Bilagsrykker", "Holder øje med posteringer uden bilag og skriver en venlig påmindelse til den, der mangler at aflevere."),
    ("Månedsrapportering", "Samler tallene fra jeres systemer og har rapporten klar hver måned."),
    ("Tilbud", "Skriver et udkast til tilbud ud fra jeres skabeloner, når en kunde spørger."),
]
