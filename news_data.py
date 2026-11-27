# News pool for news-image-20261127 — every item verified as Friday
# 27 November 2026 news at its named source (wire/reputable outlet,
# first-hand date evidence), then passed by an independent audit that
# killed 2 cards, 13 briefs and 4 timeline slots as Thursday-or-older
# news. 12 lead cards + 34 briefs = 46 items.

CARDS = [
    # (region, headline, sub, pin lon, pin lat, source)
    ("EUROPE",
     "EU budget summit collapses; €1.78tn plan rejected",
     "Costa's €204bn-cut compromise was refused by the Frugals and the cohesion camp alike. Macron sets a 31 December deadline.",
     4.35, 50.85, "Euronews, 27 Nov"),
    ("ASIA",
     "Tokyo core inflation hits 2.9%, a 16-month high",
     "November's 2.9% print, released Friday, strengthens expectations the Bank of Japan could raise rates as early as next month.",
     139.69, 35.69, "Reuters, 27 Nov"),
    ("MIDEAST",
     "Israeli strikes kill 10 in Gaza, incl. Hamas official",
     "A third night of strikes under the ceasefire: deputy minister Khaled Abu Nada killed in Deir al-Balah, seven more elsewhere.",
     34.3, 31.4, "Dawn (Reuters), 27 Nov"),
    ("EUROPE",
     "UK vehicle production rises 4.8% in October",
     "Car output +6.2% to 61,746, a third straight monthly rise after the JLR cyber shutdown. Exports were 82.6% of output.",
     -0.12, 51.5, "Reuters, 27 Nov"),
    ("OCEANIA",
     "Australia to reserve 20% of LNG for the home market",
     "Exporters must set aside up to a fifth of output for home supply from 2028. Japan takes some 40% of its LNG from Australia.",
     149.13, -35.28, "Reuters, 27 Nov"),
    ("OCEANIA",
     "NZ final count leaves no bloc with a majority",
     "National drops to 40 seats; the coalition's 65 and Labour's 58 both fall short of 66. Opportunity's 7 seats hold the balance.",
     174.78, -41.29, "NZ Herald, 27 Nov"),
    ("CHINA",
     "China industrial profits jump 20.1% in October",
     "Major industrial firms' profits rose 16% year on year in January-October, quickening from 15.5%, official data showed Friday.",
     116.4, 39.9, "Reuters; Xinhua, 27 Nov"),
    ("ASIA",
     "Japan eyes ¥56.3tn five-year defence plan from FY2027",
     "The $353bn figure is below what defence officials sought, Asahi reports. Minister Katayama: size is not set on scale alone.",
     139.69, 35.69, "Reuters, 27 Nov"),
    ("OCEANIA",
     "Flinders Island fire burns a tenth of the island",
     "The blaze has burned some 14,700 hectares and at least six homes. AFAC's Friday outlook flags five states and the NT.",
     147.9, -40.02, "AAP, 27 Nov"),
    ("AMERICAS",
     "Black Friday: cautious shoppers, $1tn sales forecast",
     "Sales are forecast to top $1tn, but 82% of consumers say they are cutting costs; 3.8% inflation drives most of the gain.",
     -74.0, 40.7, "Reuters, 27 Nov"),
    ("EUROPE",
     "IAEA seeks ceasefire to fix Zaporizhzhia power lines",
     "Both lines to the Russian-held plant are down, the 28th outage since 2022; it runs on diesel. Grossi: 'extremely precarious'.",
     34.65, 47.5, "Reuters, 27 Nov"),
    ("SPORT",
     "NZ 77-1 at lunch on day one of the Christchurch Test",
     "Latham 42 not out at Hagley Oval after India chose to field; Conway fell lbw for 31 off the session's last ball.",
     172.62, -43.53, "Reuters, 27 Nov"),
]

BRIEFS = [
    ("ASIA", "Japan's Senate votes Friday on censuring education minister Seki"),
    ("ASIA", "Heavy rain lashes Okinawa, over 70mm in an hour in Higashi"),
    ("ASIA", "BOJ urges safeguards against digital-money and AI risks"),
    ("ASIA", "Two South Korean attack submarines under repair after accidents"),
    ("ASIA", "South Korea to co-chair ASEAN+3 finance deputies' meeting in 2027"),
    ("ASIA", "Singapore: ASEAN must answer economic nationalism with integration"),
    ("ASIA", "India's opposition attacks special Parliament sitting from Nov 30"),
    ("ASIA", "Indian markets open cautiously; GIFT Nifty signals a soft start"),
    ("ASIA", "Auckland Council approves a 32-metre Ferris wheel for the waterfront"),
    ("ASIA", "Philippines posts a record $6.95bn trade deficit for October"),
    ("ASIA", "Korean small firms' output falls; new business starts drop 15.9%"),
    ("ASIA", "Banned Awami League's two-day nationwide shutdown begins in Bangladesh"),
    ("ASIA", "Islamabad observes a Friday local holiday; essential services exempt"),
    ("ASIA", "Korean listed firms warn governance rules risk shrinking the market"),
    ("OCEANIA", "Rocket Lab's Electron puts Synspective's 14th StriX satellite in orbit"),
    ("OCEANIA", "Sandpapergate forum will make no findings against anyone, CA says"),
    ("OCEANIA", "Cam Smith fires a 64 to surge into Australian PGA contention"),
    ("EUROPE", "Zelensky tells the BBC the US is too focused on the Middle East"),
    ("EUROPE", "Spain's election campaign closes at midnight ahead of Sunday's vote"),
    ("EUROPE", "Japan Tobacco shares rise 2% on Imperial Brands takeover talk"),
    ("MIDEAST", "Israel destroys five residential buildings in eastern Gaza City"),
    ("AFRICA", "Nigeria's election chief warns sponsors of violence ahead of 2027"),
    ("AFRICA", "Nigerian opposition leaders to meet Monday to forge a common front"),
    ("AFRICA", "Costly loans squeeze Nigerian manufacturers, credit down ₦2.88tn"),
    ("AMERICAS", "Wall Street reopens for a shortened Black Friday session, 1 p.m. close"),
    ("AMERICAS", "Musk pledges two SpaceX shares to every child in the US, some $18bn"),
    ("SPORT", "NFL Black Friday game: Broncos at Steelers, 3 p.m. ET on Prime Video"),
    ("SPORT", "Texas at Texas A&M headlines Black Friday rivalry night"),
    ("SPORT", "Egg Bowl kicks off the day: Mississippi State at No. 22 Ole Miss"),
    ("SPORT", "NBA Cup group play ends tonight: Heat at Knicks at the Garden"),
    ("SPORT", "Lakers at Spurs closes NBA Cup group play in San Antonio"),
    ("SPORT", "Formula 1's Qatar weekend opens with Friday practice at Lusail"),
    ("SPORT", "Minnesota Wild host the Colorado Avalanche in NHL Friday action"),
    ("SPORT", "Davis Cup semi-final: Italy face Czechia in Bologna on Friday"),
]

# Reuters, Friday 27 Nov 2026 (global-markets wrap + the same morning's
# dollar and oil files). Gold omitted: no figure verified at source.
MARKETS = [
    ("BRENT", "$96.14", "-0.4%"),
    ("WTI", "$85.41", "+2.1%"),
    ("DOLLAR IDX", "103.8", "+1.8% MO"),
    ("EUR/USD", "1.0964", "FLAT"),
    ("USD/JPY", "159.36", "—"),
    ("US 10Y", "4.892%", "+4BP"),
    ("NIKKEI", "+0.7%", "FRI"),
    ("KOSPI", "+2.0%", "FRI"),
    ("S&P FUT", "+0.8%", "—"),
    ("NASDAQ FUT", "+1.0%", "—"),
]

TIMELINE = [
    ("00:06", "UK vehicle production rises 4.8% in October (Reuters)"),
    ("00:15", "Rocket Lab's Electron lifts off from Mahia, NZ (GlobeNewswire)"),
    ("00:20", "New Zealand 77-1 at lunch in the Christchurch Test (Reuters)"),
    ("00:22", "Flinders Island fire burns a tenth of the island (AAP)"),
    ("00:29", "EU budget summit ends without a deal (Euronews)"),
    ("01:00", "NZ final count leaves no bloc with a majority (NZ Herald)"),
    ("01:40", "Brent holds near $96.19 as Hormuz attacks bite (Reuters)"),
    ("01:51", "Philippines posts a record $6.95bn trade deficit (Reuters)"),
]

LEFT_OUT = ("Europa League matchday 5 results (Thu) · Shenzhou-24 launch with the first "
            "Pakistani astronaut (Wed) · US tariffs proposed on 14 trading partners (Wed) · "
            "Bank of Korea raises rates to 3.25% (Thu) · Eagles' Thanksgiving comeback over "
            "the Cowboys (Thu) · Sarkozy ordered to stand trial (Tue)")

SOURCES_LINE = ("Sources: Reuters · BBC · Euronews · Al Jazeera · Kyodo · Yonhap · Xinhua · "
                "AAP · NZ Herald · Punch · TRT World · NASA · Dawn · ESPN — all dated Fri 27 Nov 2026.")
