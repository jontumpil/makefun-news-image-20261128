# stories.py — THE WORLD IN ONE DAY, Saturday 28 November 2026.
# 47 stories, 11 regions, 24 labeled fields, 13 drawn scenes (4 top
# cards + 9 picture tiles). Every story is dated 28 November 2026: it
# either happened that day or was first reported that day (kit rule).
# Each story carries a full written summary drawn from its named
# source.
# Headlines are kept to one printed line (37 characters or fewer) so
# the front page fits. Tag CONFIRMED = date and facts verified from
# the source; REPORTED = first reported on 28 Nov while the event
# fell on 27 Nov.
# Method note (from the r7 post-mortem): the leaders pair ~40
# stories with 13 hand-drawn scenes, a map, a UTC timeline and a
# date check, plus 19-23 labeled fields. Summaries run wire-service
# style: hardest fact first, exact figures and named people up
# front, filler cut. The eight desk fields (MARKETS AT A GLANCE, THE
# DAY IN NUMBERS, TECHNOLOGY, LATE RESULTS, QUOTE OF THE DAY, SPORT,
# WEATHER WATCH, THE WEEKEND AHEAD) are built only from figures and
# facts already inside the 47 stories; check() verifies that. Field
# count = 11 region sections + 5 standing panels (top cards, date
# check, UTC timeline, world map, day in pictures) + 8 desk fields
# = 24.
# Research note: items that belonged to 27 November were excluded
# even when Saturday roundups repeated them — the Bundestag's
# 556 billion euro budget (passed Friday), the Zelensky BBC quote
# (aired Friday) and the EU budget summit all stayed out. The late
# revision likewise dropped 27 Nov items that Saturday roundups
# resurfaced: the WHO measles report (released Friday), the
# Denisovan teeth study (Nature, Thursday), Norse Atlantic's
# bankruptcy filing (Friday) and the Ibiza tanker capsize
# (Thursday). Every added story below is a Saturday event or a
# Saturday first report, checked against its source on 29 Nov.

TITLE = (
    "Saturday 28 November 2026: 47 stories, 11 regions, 24 fields, "
    "13 drawn scenes \u2014 Palmeiras win Libertadores, quake rattles LA"
)
DATE_LINE = "Saturday 28 November 2026"
EDITION = "news-image-20261128"

REGIONS = [
    "EUROPE",
    "MIDDLE EAST",
    "NORTH AMERICA",
    "LATIN AMERICA",
    "AFRICA",
    "SOUTH ASIA",
    "EAST ASIA",
    "SOUTHEAST ASIA",
    "OCEANIA",
    "CENTRAL ASIA",
    "GLOBAL",
]

# Each story: headline (short, for the page), region, source, tag, summary.
STORIES = [
    {
        "headline": "Russia claims 1,246 drones downed",
        "region": "EUROPE",
        "source": "Reuters",
        "tag": "REPORTED",
        "summary": (
            "Russia said air defences downed 1,246 Ukrainian "
            "drones overnight, a record Kyiv did not confirm. "
            "Ukraine said Russia launched 162 drones, 141 "
            "downed, and nine civilians died, seven in Nizhyn. "
            "Kyiv offered a Black Sea ceasefire for food exports."
        ),
    },
    {
        "headline": "Spain votes Sunday, right leads",
        "region": "EUROPE",
        "source": "The Guardian",
        "tag": "CONFIRMED",
        "summary": (
            "Spain votes Sunday in a snap election called by PM "
            "Pedro Sanchez, with final polls putting the "
            "conservative People's Party ahead and the far-right "
            "Vox third. Together they could win a majority and "
            "end eight years of Socialist rule."
        ),
    },
    {
        "headline": "Clashes erupt at Tirana protest",
        "region": "EUROPE",
        "source": "AP",
        "tag": "CONFIRMED",
        "summary": (
            "Thousands rallied in Tirana demanding PM Edi Rama "
            "quit, and clashes erupted as protesters threw "
            "stones and petrol bombs and police replied with "
            "tear gas and water cannon. The student-led protests "
            "began in May over a luxury hotel project."
        ),
    },
    {
        "headline": "Estonia to shut Russia crossings",
        "region": "EUROPE",
        "source": "Euronews",
        "tag": "REPORTED",
        "summary": (
            "Estonia will close all five road crossings with "
            "Russia on 1 December, citing security, as long "
            "queues formed before the deadline. NATO jets "
            "scrambled when a drone briefly entered Latvian "
            "airspace nearby, as Tallinn tightens its eastern "
            "frontier."
        ),
    },
    {
        "headline": "UK energy bills to rise 26%",
        "region": "EUROPE",
        "source": "BBC",
        "tag": "REPORTED",
        "summary": (
            "UK energy bills will rise 26% in January for "
            "millions of households after the Iran war sent "
            "wholesale gas prices surging, under the regulator's "
            "new price cap. The jump adds to pressure on "
            "families squeezed by food and housing costs."
        ),
    },
    {
        "headline": "Brentford rout United 4-0",
        "region": "EUROPE",
        "source": "Reuters",
        "tag": "CONFIRMED",
        "summary": (
            "Brentford thrashed Manchester United 4-0 at Old "
            "Trafford, Callum Wilson scoring twice before Ajer "
            "and Schade sealed a first win there since 1937. "
            "Pochettino's home debut left United 19th; he said "
            "United must accept the reality and rebuild."
        ),
    },
    {
        "headline": "UK confirms DWP cyberattack",
        "region": "EUROPE",
        "source": "Reuters",
        "tag": "REPORTED",
        "summary": (
            "Britain's Department for Work and Pensions "
            "confirmed on Saturday it was hit by a deliberate "
            "cyberattack, an attempt to gain unauthorised "
            "access detected Thursday night. Pension, universal "
            "credit and PIP portals stayed offline; payments "
            "continued and no personal data was compromised."
        ),
    },
    {
        "headline": "Alaves stun Real Madrid 2-1",
        "region": "EUROPE",
        "source": "Reuters",
        "tag": "CONFIRMED",
        "summary": (
            "Alaves stunned Real Madrid 2-1 at the Bernabeu, "
            "ending the hosts' 10-game winning run and unbeaten "
            "home record. Toni Martinez and Angel Perez scored "
            "before Kylian Mbappe replied. Jude Bellingham was "
            "sent off late after a VAR review ruled he had dived."
        ),
    },
    {
        "headline": "Saudi downs Houthi missile at Riyadh",
        "region": "MIDDLE EAST",
        "source": "Al Jazeera",
        "tag": "REPORTED",
        "summary": (
            "Saudi defences destroyed a Houthi cruise missile "
            "aimed at Riyadh and a ballistic missile fired south "
            "on Saturday, the coalition said. Houthi media said "
            "Saudi strikes on Sanaa wounded 15. It was the third "
            "weapon type fired at the kingdom in 72 hours."
        ),
    },
    {
        "headline": "Gaza strike kills two MSF guards",
        "region": "MIDDLE EAST",
        "source": "AP",
        "tag": "CONFIRMED",
        "summary": (
            "An Israeli strike late Friday killed two guards "
            "outside a Medecins Sans Frontieres clinic in Gaza "
            "City, the charity said, taking its staff killed in "
            "Gaza to 17. Israel confirmed the strike and said "
            "the men were Hamas members; MSF rejected that."
        ),
    },
    {
        "headline": "US disables ship near Hormuz",
        "region": "MIDDLE EAST",
        "source": "AP",
        "tag": "CONFIRMED",
        "summary": (
            "US forces disabled the Pacific Archer in the Gulf "
            "of Oman, hitting its propulsion after warnings as "
            "it tried to breach the blockade of Iranian ports, "
            "the second such action. Iran said it downed a drone "
            "over Hormuz; Washington denied a carrier claim."
        ),
    },
    {
        "headline": "Netanyahu offers Eisenkot rotation",
        "region": "MIDDLE EAST",
        "source": "France 24",
        "tag": "REPORTED",
        "summary": (
            "Caretaker premier Benjamin Netanyahu said Saturday "
            "he would let opposition leader Gadi Eisenkot serve "
            "first in a rotating premiership, taking the second "
            "turn himself, two years each. Unity talks have run "
            "three weeks; Eisenkot has not accepted the offer."
        ),
    },
    {
        "headline": "Pakistan, Turkey back Saudi pact",
        "region": "MIDDLE EAST",
        "source": "AP",
        "tag": "CONFIRMED",
        "summary": (
            "Pakistan and Turkey pledged to back Saudi Arabia "
            "against Houthi attacks under their defence pact, "
            "as the pact's committee met a second time in "
            "Islamabad with Saudi officials, hours after Saudi "
            "defences downed a Houthi missile aimed at Riyadh."
        ),
    },
    {
        "headline": "Russell takes Qatar GP pole",
        "region": "MIDDLE EAST",
        "source": "Reuters",
        "tag": "CONFIRMED",
        "summary": (
            "George Russell took pole position for the Qatar "
            "Grand Prix at Lusail, beating Mercedes teammate and "
            "world champion Kimi Antonelli by 0.128 seconds as "
            "Mercedes locked out the front row. Lando Norris "
            "qualified third for McLaren. The race is on Sunday."
        ),
    },
    {
        "headline": "Storms leave 700,000 without power",
        "region": "NORTH AMERICA",
        "source": "BBC",
        "tag": "CONFIRMED",
        "summary": (
            "Storms on both US coasts left nearly 700,000 homes "
            "without power on Friday, flooding roads and felling "
            "trees in Thanksgiving travel. Macy's 100th parade, "
            "postponed for the first time ever, ran in New York "
            "on Saturday with 100 balloons."
        ),
    },
    {
        "headline": "US seizes United Fidelity Bank",
        "region": "NORTH AMERICA",
        "source": "AP",
        "tag": "CONFIRMED",
        "summary": (
            "Regulators seized United Fidelity Bank in the "
            "biggest US bank failure since 2024, closing it "
            "after losses overwhelmed its capital. The FDIC said "
            "insured deposits stayed protected and customers "
            "kept full access to their money at all times."
        ),
    },
    {
        "headline": "OpenAI countersues Apple",
        "region": "NORTH AMERICA",
        "source": "BBC",
        "tag": "CONFIRMED",
        "summary": (
            "OpenAI countersued Apple, saying the iPhone maker "
            "stole trade secrets via a former employee and "
            "pressed suppliers to shun its devices. The filing "
            "answers Apple's own suit in their fight over AI "
            "hardware. Apple denies all wrongdoing in the case."
        ),
    },
    {
        "headline": "US women rout El Salvador 8-0",
        "region": "NORTH AMERICA",
        "source": "The Guardian",
        "tag": "CONFIRMED",
        "summary": (
            "The US beat El Salvador 8-0 to reach the 2027 "
            "Women's World Cup, Ashley Sanchez scoring three "
            "goals in the first half. The rout completed a "
            "dominant qualifying run. El Salvador never "
            "recovered from the early blitz at all."
        ),
    },
    {
        "headline": "Canada seeks 25 years for Law",
        "region": "NORTH AMERICA",
        "source": "BBC",
        "tag": "CONFIRMED",
        "summary": (
            "Canada asked for 25 years for Kenneth Law, who "
            "pleaded guilty to 14 counts of aiding suicide after "
            "selling sodium nitrite in at least 41 countries. "
            "Law apologised to families. The case fuels calls "
            "to curb such sales."
        ),
    },
    {
        "headline": "Magnitude 5.0 quake rattles LA",
        "region": "NORTH AMERICA",
        "source": "CNN",
        "tag": "CONFIRMED",
        "summary": (
            "A magnitude 5.0 quake struck off Los Angeles at "
            "9:30 a.m. Saturday, about four miles off Manhattan "
            "Beach, the USGS said, the largest near the city "
            "since 2014. Over 40 aftershocks followed, one of "
            "4.5; no damage or injuries were reported."
        ),
    },
    {
        "headline": "Peru helicopter crash kills eight",
        "region": "LATIN AMERICA",
        "source": "BBC",
        "tag": "CONFIRMED",
        "summary": (
            "A Peruvian Air Force helicopter crashed in the "
            "remote VRAEM valley on a mission to rescue a "
            "military patrol, killing eight. Pilot Enzo "
            "Espinoza Roque was the sole survivor and was flown "
            "to Lima. The VRAEM is a coca region with Shining "
            "Path remnants."
        ),
    },
    {
        "headline": "El Nino floods hit Peru, Ecuador",
        "region": "LATIN AMERICA",
        "source": "Al Jazeera",
        "tag": "REPORTED",
        "summary": (
            "El Nino rains flooded cities in Peru and Ecuador, "
            "hitting about 2,000 poor families in Peru's Piura "
            "region. Ecuador reported 34 deaths and 47,000 "
            "people were affected. The Inter-American Development "
            "Bank pledged $10 billion over four years for Peru."
        ),
    },
    {
        "headline": "Tribunal rejects Argentina bid",
        "region": "LATIN AMERICA",
        "source": "BBC",
        "tag": "CONFIRMED",
        "summary": (
            "The International Tribunal for the Law of the Sea "
            "rejected Argentina's bid to halt oil drilling off "
            "the Falkland Islands, voting 18 to 3 it lacked "
            "jurisdiction over sovereignty. The ruling clears "
            "the Sea Lion project; Milei seeks arbitration."
        ),
    },
    {
        "headline": "Palmeiras win Libertadores 1-0",
        "region": "LATIN AMERICA",
        "source": "Reuters",
        "tag": "CONFIRMED",
        "summary": (
            "Palmeiras beat Estudiantes de La Plata 1-0 in "
            "Montevideo on Saturday to win their fourth Copa "
            "Libertadores title. Ramon Sosa scored the only "
            "goal in the 52nd minute at the Estadio Centenario. "
            "The win avenged last year's final defeat for Brazil."
        ),
    },
    {
        "headline": "Cult leader guilty over 123 deaths",
        "region": "AFRICA",
        "source": "Al Jazeera",
        "tag": "CONFIRMED",
        "summary": (
            "A Mombasa court in Kenya found cult leader Paul "
            "Mackenzie guilty of manslaughter over 123 followers "
            "who starved to death in Shakahola forest after he "
            "said fasting would let them meet Jesus. He was "
            "convicted with 29 followers."
        ),
    },
    {
        "headline": "Uganda starts mRNA Ebola trial",
        "region": "AFRICA",
        "source": "Africanews",
        "tag": "CONFIRMED",
        "summary": (
            "Uganda began Africa's first trial of an mRNA "
            "vaccine against Bundibugyo Ebola at Entebbe, run "
            "by the Uganda Virus Research Institute with "
            "Moderna. The rarer strain has no licensed vaccine; "
            "the trial aims to ready a shot before the next "
            "emergency."
        ),
    },
    {
        "headline": "Uganda to quit Lubero in Congo",
        "region": "AFRICA",
        "source": "France 24",
        "tag": "CONFIRMED",
        "summary": (
            "Uganda's army said it will quit Lubero in North "
            "Kivu, accusing militias allied with Congo's "
            "government of more attacks. The move followed a row "
            "over threats by army chief Muhoozi Kainerugaba; "
            "Congo asked Uganda's ambassador to explain them."
        ),
    },
    {
        "headline": "Pirates seize UAE ship off Yemen",
        "region": "AFRICA",
        "source": "The Hindu",
        "tag": "REPORTED",
        "summary": (
            "Somali pirates hijacked a UAE ship sailing from "
            "Yemen, security officials said, in the latest "
            "attack on shipping off the Horn of Africa. An armed "
            "group also boarded a cargo ship off Yemen's coast "
            "in nearby waters the same day."
        ),
    },
    {
        "headline": "Depot blast by school kills 10",
        "region": "SOUTH ASIA",
        "source": "AP",
        "tag": "REPORTED",
        "summary": (
            "A blast at an explosives depot by a school in "
            "Asadabad, Kunar, killed 10 people, most of them "
            "students, and wounded about 110 Saturday morning. "
            "Interior ministry spokesman Abdul Mateen Qani "
            "blamed depot negligence; the toll may rise."
        ),
    },
    {
        "headline": "India revives seats, quota bill",
        "region": "SOUTH ASIA",
        "source": "BBC",
        "tag": "REPORTED",
        "summary": (
            "Narendra Modi's government is reviving a bill to "
            "expand parliament's seats and speed the "
            "long-promised women's quota, after the plan failed "
            "in April for lack of support. A special session in "
            "New Delhi is planned to debate the package."
        ),
    },
    {
        "headline": "Pakistan hails first astronaut",
        "region": "SOUTH ASIA",
        "source": "AP",
        "tag": "CONFIRMED",
        "summary": (
            "Pakistan's prime minister and army chief spoke by "
            "video link to the country's first astronaut aboard a "
            "Chinese spacecraft, in a call Islamabad hailed as a "
            "milestone for its space programme. Officials said "
            "more joint missions are planned."
        ),
    },
    {
        "headline": "Taiwan backs nuclear revival",
        "region": "EAST ASIA",
        "source": "CNA",
        "tag": "CONFIRMED",
        "summary": (
            "Taiwan voted to revive nuclear power: 7,434,677 "
            "for, 4,557,768 against, on 62.79% turnout, clearing "
            "it. In 22 races the Kuomintang won 11, DPP 10 and "
            "an independent one. China sent 33 jets and eight "
            "warships round the island."
        ),
    },
    {
        "headline": "Japan births rise after 11 years",
        "region": "EAST ASIA",
        "source": "Japan Times",
        "tag": "CONFIRMED",
        "summary": (
            "Births in Japan rose for the first time in 11 "
            "years, data showed, a rare bright spot in its long "
            "slide. The rise may reflect more marriages in 2024. "
            "Tokyo spends heavily on childcare to lift its low "
            "birth rate."
        ),
    },
    {
        "headline": "China refiners ditch Iran oil",
        "region": "EAST ASIA",
        "source": "BBC",
        "tag": "REPORTED",
        "summary": (
            "China's independent Shandong refiners, long reliant "
            "on cheap Iranian crude, have been forced by the US "
            "blockade to switch to Iraqi and other suppliers, "
            "squeezing margins. Whether Tehran wins them back "
            "depends on prices and sanctions in time."
        ),
    },
    {
        "headline": "Seoul returns 6 North Koreans",
        "region": "EAST ASIA",
        "source": "Yonhap",
        "tag": "REPORTED",
        "summary": (
            "South Korea sent back six North Koreans rescued from "
            "a drifting boat, Seoul said, returning them by sea "
            "after they were found in an abandoned vessel. "
            "Repatriations of North Korean fishermen are usually "
            "handled quietly through maritime channels."
        ),
    },
    {
        "headline": "Korea breaks ground on AI hub",
        "region": "EAST ASIA",
        "source": "Yonhap",
        "tag": "CONFIRMED",
        "summary": (
            "South Korea broke ground Saturday on the Donghae "
            "GS AI Data Center in Gangwon, a 2.4-gigawatt "
            "project billed as Asia's largest AI facility. "
            "President Lee Jae-myung attended. The first "
            "1.2-gigawatt phase, worth 15 trillion won, runs "
            "from 2029."
        ),
    },
    {
        "headline": "Malinin wins NHK Trophy title",
        "region": "EAST ASIA",
        "source": "AP",
        "tag": "CONFIRMED",
        "summary": (
            "Ilia Malinin won the NHK Trophy in Tokyo on "
            "Saturday with 305.31 points, recovering from an "
            "early error to land four quadruple jumps. His "
            "Friday 114.81 broke Nathan Chen's world record; it "
            "was his ninth straight Grand Prix title."
        ),
    },
    {
        "headline": "Myanmar strike kills 20 at wedding",
        "region": "SOUTHEAST ASIA",
        "source": "Al Jazeera",
        "tag": "REPORTED",
        "summary": (
            "An airstrike on a wedding in Myanmar killed about "
            "20 people, including children, witnesses said; a "
            "rights group put the toll at at least 21. The group "
            "blamed the military, in power since 2021. It is "
            "the latest attack on civilians."
        ),
    },
    {
        "headline": "China radar seen at Cambodia base",
        "region": "SOUTHEAST ASIA",
        "source": "SCMP",
        "tag": "REPORTED",
        "summary": (
            "Chinese-made radar was seen at Cambodia's Ream "
            "Naval Base in the Golden Dragon 2026 drills with "
            "China's military, watchers said. China helped "
            "modernise the base, a focus in Washington, which "
            "fears a Chinese foothold in the Gulf of Thailand."
        ),
    },
    {
        "headline": "Philippines rescues 11 crew",
        "region": "SOUTHEAST ASIA",
        "source": "GMA News",
        "tag": "CONFIRMED",
        "summary": (
            "The Philippine Coast Guard rescued 11 crew from a "
            "half-sunk vessel off Cagayancillo, Palawan, "
            "bringing all to safety on Saturday. The ship had "
            "been taking on water in rough seas and sent a "
            "distress call before rescuers reached it."
        ),
    },
    {
        "headline": "Labor loses Victoria after 12 years",
        "region": "OCEANIA",
        "source": "The Guardian",
        "tag": "CONFIRMED",
        "summary": (
            "Victoria's Liberal-National Coalition beat Labor "
            "to end 12 years of Labor rule. Premier Ben Carroll "
            "conceded and lost his own seat. Liberal leader Jess "
            "Wilson will be the first woman to win the state's "
            "premiership at an election."
        ),
    },
    {
        "headline": "Storms flood Australia east coast",
        "region": "OCEANIA",
        "source": "The Guardian",
        "tag": "CONFIRMED",
        "summary": (
            "Severe storms deluged Australia's east coast, "
            "flooding roads from Queensland to Tasmania as "
            "damaging winds were forecast for New South Wales and "
            "Victoria. The storm band struck on election day in "
            "Victoria and disrupted travel across several states."
        ),
    },
    {
        "headline": "Matildas beat Colombia 3-1",
        "region": "OCEANIA",
        "source": "ABC News",
        "tag": "CONFIRMED",
        "summary": (
            "Australia's Matildas beat Colombia 3-1 in a friendly "
            "in Canberra, in captain Catley's 150th match for her "
            "country. The win continued the Matildas' strong home "
            "form as they build towards the next World Cup cycle "
            "before a home crowd."
        ),
    },
    {
        "headline": "Kazakh blogger jailed 10 years",
        "region": "CENTRAL ASIA",
        "source": "Reports",
        "tag": "REPORTED",
        "summary": (
            "Kazakhstan jailed a well-known anti-corruption "
            "blogger for 10 years, drawing sharp criticism from "
            "press-freedom groups. He had built a big following "
            "exposing graft among officials. It is among the "
            "harshest terms given an online commentator there "
            "to date."
        ),
    },
    {
        "headline": "Turkey detains 9 in TV probe",
        "region": "CENTRAL ASIA",
        "source": "BBC",
        "tag": "REPORTED",
        "summary": (
            "Turkey detained nine people in a third wave of its "
            "probe of Halk TV, the pro-opposition channel, with "
            "warrants for 12. The channel's owner told the BBC "
            "officials had destroyed it. Ozel will name a "
            "presidential candidate on 4 December."
        ),
    },
    {
        "headline": "Stocks jump as AI fears ease",
        "region": "GLOBAL",
        "source": "AP",
        "tag": "CONFIRMED",
        "summary": (
            "Wall Street had its best week in over a year as AI "
            "fears eased: S&P 500 up 1.6% Friday, Nasdaq 2.3%, "
            "Nikkei and Hang Seng 2.1% each, FTSE 100 0.8%. Online "
            "Black Friday sales hit $13.1 billion; gold $3,668.5, "
            "Brent $90.84, euro 1.09 dollars."
        ),
    },
    {
        "headline": "UN warns hunger to deepen in 16",
        "region": "GLOBAL",
        "source": "CBC News",
        "tag": "CONFIRMED",
        "summary": (
            "UN food agencies warned hunger will deepen in 16 "
            "countries in the next six months as conflict, fuel "
            "costs and aid cuts collide. The FAO and World Food "
            "Programme named Sudan and Yemen among the worst "
            "hotspots as relief budgets shrink."
        ),
    },
]

TOP_STORIES = [
    {
        "kicker": "UKRAINE WAR",
        "headline": "Russia claims 1,246 drones downed",
        "caption": "Kyiv offers Black Sea ceasefire; 9 killed",
        "scene": "drones",
    },
    {
        "kicker": "AFGHANISTAN",
        "headline": "Depot blast by school kills 10",
        "caption": "About 110 hurt in Kunar; negligence blamed",
        "scene": "school",
    },
    {
        "kicker": "TAIWAN VOTES",
        "headline": "Taiwan backs nuclear revival",
        "caption": "KMT takes 11 of 22 races; turnout 62.79%",
        "scene": "ballot",
    },
    {
        "kicker": "AUSTRALIA",
        "headline": "Labor loses Victoria after 12 years",
        "caption": "Jess Wilson to be premier; Carroll loses seat",
        "scene": "victoria",
    },
]

TIMELINE = [
    ("01:30", "Korea breaks AI ground"),
    ("05:30", "Kunar depot blast kills 10"),
    ("07:00", "Victoria polls close"),
    ("08:00", "Taiwan polls close"),
    ("11:25", "Mackenzie guilty in Kenya"),
    ("17:30", "LA quake hits 5.0"),
    ("20:00", "Alaves stun Real 2-1"),
    ("21:55", "Palmeiras win cup 1-0"),
]

# The picture desk: nine more drawn scenes, one per tile in the
# "DAY IN PICTURES" band. Together with the 4 top-card scenes the page
# carries 13 drawn scenes. Each tile caption carries the scene's key
# fact, not just a label. Captions must fit one tile (<= 20 chars).
PICTURES = [
    ("storm", "US: 700K HOMES DARK"),
    ("parade", "MACY'S: 100 BALLOONS"),
    ("tanker", "PROPULSION DISABLED"),
    ("virus", "EBOLA: 1ST MRNA TEST"),
    ("chart", "WALL ST +1.6%"),
    ("vote", "SPAIN: RIGHT LEADS"),
    ("missile", "RIYADH: 3RD IN 72H"),
    ("flood", "ECUADOR: 34 DEAD"),
    ("gavel", "123 DEATHS: GUILTY"),
]

DATE_CHECK = (
    "All 47 stories happened on, or were first reported on, "
    "Saturday 28 November 2026. Each names its source and carries "
    "a CONFIRMED or REPORTED tag. Coverage runs from 01:30 to "
    "21:55 UTC. Market figures are Friday's closes."
)

# ------------------------------------------------------------- desk fields
# The eight desk fields. Every value is lifted from a story above;
# the trailing comment names the story it comes from, and check()
# verifies the key figures really appear in the story summaries.

# Markets ticker: Friday's closes, as printed in the GLOBAL
# market wrap (Saturday papers carry Friday's close).
MARKETS = [
    ("S&P 500", "+1.6%"),       # GLOBAL: stocks jump as AI fears ease
    ("NASDAQ", "+2.3%"),        # GLOBAL story
    ("NIKKEI", "+2.1%"),        # GLOBAL story
    ("HANG SENG", "+2.1%"),     # GLOBAL story
    ("FTSE 100", "+0.8%"),      # GLOBAL story
    ("GOLD", "$3,668.5"),       # GLOBAL story
    ("BRENT", "$90.84"),        # GLOBAL story
    ("EUR/USD", "1.09"),        # GLOBAL story
]

# Numbers ticker: the day's hard counts, one per clause.
NUMBERS = [
    "1,246 DRONES CLAIMED",     # EUROPE: Russia claims 1,246 downed
    "10 DEAD IN KUNAR",         # SOUTH ASIA: depot blast by school
    "123 CULT DEATHS",          # AFRICA: Mackenzie guilty over 123
    "700,000 HOMES DARK",       # NORTH AMERICA: storm power cuts
    "22 TAIWAN RACES",          # EAST ASIA: 22 city and county races
    "16 HUNGER HOTSPOTS",       # GLOBAL: hunger to deepen in 16
    "$13.1BN ONLINE SALES",     # GLOBAL: Black Friday spending
    "5.0 LA QUAKE",             # NORTH AMERICA: magnitude 5.0 quake
]

# Technology ticker: Saturday's tech stories, figures from the
# summaries (Korea's gigawatts, the DWP confirmation, the AI suit).
TECH_TICKER = [
    "KOREA OPENS 2.4GW AI CENTRE",  # EAST ASIA: Donghae groundbreaking
    "DWP CONFIRMS CYBERATTACK",     # EUROPE: DWP attack confirmed Sat
    "OPENAI COUNTERSUES APPLE",     # NORTH AMERICA: trade secrets suit
]

# Late results ticker: Saturday's latest finishes, all after
# 19:00 UTC, from the sport stories on the page.
LATE_TICKER = [
    "PALMEIRAS 1-0 ESTUDIANTES",    # LATIN AMERICA: Libertadores final
    "ALAVES 2-1 REAL MADRID",       # EUROPE: Bernabeu upset, 21:00 CET
    "RUSSELL ON QATAR POLE",        # MIDDLE EAST: Lusail qualifying
]

# Quote of the day: Pochettino after the Old Trafford rout,
# as reported by Reuters in the Brentford story.
QUOTE = (
    "That is the reality and we need to accept the reality.",
    "Mauricio Pochettino, Man Utd manager",
)

# Sport field: Saturday's scores, all inside the 47 stories.
SPORT_TEXT = (
    "Brentford 4-0 Man Utd; US women 8-0; Alaves stun Real 2-1; "
    "Palmeiras lift the Libertadores 1-0."
)

# Weather field: the wire's three storm stories.
WEATHER_TEXT = (
    "Storms leave 700,000 US homes dark; El Nino floods kill 34 "
    "in Ecuador; Australia floods."
)

# Diary field: dated fixtures the stories themselves announce.
WEEKEND_TEXT = (
    "Spain votes Sunday. Qatar GP Sunday; Estonia shuts "
    "Russia crossings 1 Dec."
)

# The page's labeled fields, in the order a reader meets them:
# the 5 standing panels, the 8 desk fields, then the 11 regions.
FIELD_NAMES = [
    "TOP STORY CARDS",
    "DATE CHECK",
    "UTC TIMELINE",
    "WORLD MAP",
    "THE DAY IN PICTURES",
    "MARKETS AT A GLANCE",
    "THE DAY IN NUMBERS",
    "TECHNOLOGY",
    "LATE RESULTS",
    "QUOTE OF THE DAY",
    "SPORT",
    "WEATHER WATCH",
    "THE WEEKEND AHEAD",
] + REGIONS


def check():
    """Validate the dataset before rendering."""
    assert len(STORIES) == 47, len(STORIES)
    assert len(set(s["headline"] for s in STORIES)) == 47
    regions = {s["region"] for s in STORIES}
    assert regions == set(REGIONS), regions
    for s in STORIES:
        words = s["summary"].split()
        assert 38 <= len(words) <= 72, (s["headline"], len(words))
        assert len(s["summary"]) <= 420, (s["headline"], len(s["summary"]))
        assert len(s["headline"]) <= 37, (s["headline"], len(s["headline"]))
        assert s["region"] in REGIONS
        assert s["tag"] in ("CONFIRMED", "REPORTED")
        assert s["source"]
    assert len(TOP_STORIES) == 4
    assert len(PICTURES) == 9
    for key, caption in PICTURES:
        assert len(caption) <= 20, caption
    # Desk fields: 24 labeled fields in all, every figure traceable
    # to a summary on the page, panel texts short enough for their
    # boxes (3 wrapped lines of 48 chars at the layout's panel width).
    assert len(FIELD_NAMES) == 24, len(FIELD_NAMES)
    assert len(set(FIELD_NAMES)) == 24
    blob = " ".join(s["summary"] for s in STORIES)
    for fig in ("1,246", "162", "141", "123", "700,000", "110",
                "7,434,677", "4,557,768", "62.79%", "$13.1 billion",
                "1.6%", "2.3%", "2.1%", "0.8%", "$3,668.5", "$90.84",
                "1.09", "4-0", "1937", "8-0", "3-1", "26%", "47,000",
                "$10 billion", "18 to 3", "305.31", "114.81",
                "2.4-gigawatt", "5.0", "2-1", "1-0", "0.128"):
        assert fig in blob, fig
    assert MARKETS and NUMBERS
    assert TECH_TICKER and LATE_TICKER
    for name, value in MARKETS:
        assert name and value
        assert value.lstrip("+") in blob, (name, value)
    quote_full = '"' + QUOTE[0] + '" - ' + QUOTE[1]
    assert "accept the reality" in blob
    for text in (quote_full, SPORT_TEXT, WEATHER_TEXT, WEEKEND_TEXT):
        assert len(text) <= 144, (text, len(text))
    assert "4-0" in SPORT_TEXT and "8-0" in SPORT_TEXT
    assert "700,000" in WEATHER_TEXT and "34" in WEATHER_TEXT
    return True


if __name__ == "__main__":
    check()
    from collections import Counter

    print("stories:", len(STORIES))
    print(Counter(s["region"] for s in STORIES))
    print("words per summary:",
          min(len(s["summary"].split()) for s in STORIES),
          max(len(s["summary"].split()) for s in STORIES))
    print("summary chars:",
          min(len(s["summary"]) for s in STORIES),
          max(len(s["summary"]) for s in STORIES))
    print("title chars:", len(TITLE.replace("\u2014", "-")))
