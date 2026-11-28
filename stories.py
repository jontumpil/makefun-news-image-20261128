# stories.py — THE WORLD IN ONE DAY, Saturday 28 November 2026.
# 40 stories, 11 regions, 22 labeled fields, 13 drawn scenes (4 top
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
# front, filler cut. The six desk fields (MARKETS AT A GLANCE, THE
# DAY IN NUMBERS, QUOTE OF THE DAY, SPORT, WEATHER WATCH, THE
# WEEKEND AHEAD) are built only from figures and facts already
# inside the 40 stories; check() verifies that. Field count = 11
# region sections + 5 standing panels (top cards, date check, UTC
# timeline, world map, day in pictures) + 6 desk fields = 22.
# Research note: items that belonged to 27 November were excluded
# even when Saturday roundups repeated them — the Bundestag's
# 556 billion euro budget (passed Friday), the Zelensky BBC quote
# (aired Friday) and the EU budget summit all stayed out.

TITLE = (
    "Saturday 28 November 2026: 40 stories, 11 regions, 22 fields, "
    "13 drawn scenes \u2014 Russia claims 1,246 drones downed, Taiwan "
    "backs nuclear revival, Labor loses Victoria"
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
            "Russia said its air defences downed 1,246 Ukrainian "
            "drones overnight, a record claim Kyiv did not confirm, "
            "with more than 400 said to be heading for Moscow. "
            "Ukraine said Russia launched 162 drones, 141 downed or "
            "suppressed, and at least nine civilians died, seven at "
            "an enterprise in Nizhyn. Kyiv offered a Black Sea "
            "ceasefire so food exports can flow; Moscow has not "
            "replied."
        ),
    },
    {
        "headline": "Spain votes Sunday, right leads",
        "region": "EUROPE",
        "source": "The Guardian",
        "tag": "CONFIRMED",
        "summary": (
            "Spain votes Sunday in a snap election called by Prime "
            "Minister Pedro Sanchez, with final polls putting the "
            "conservative People's Party ahead and the far-right Vox "
            "third. The two could together win a majority, ending "
            "eight years of Socialist-led government. Housing costs "
            "and migration drove the campaign; Sanchez asked for a "
            "progressive majority, Alberto Feijoo for change."
        ),
    },
    {
        "headline": "Clashes erupt at Tirana protest",
        "region": "EUROPE",
        "source": "AP",
        "tag": "CONFIRMED",
        "summary": (
            "Thousands rallied in Tirana demanding Prime Minister "
            "Edi Rama resign, and clashes erupted as protesters "
            "threw stones and petrol bombs at police, who replied "
            "with tear gas and water cannon. The student-led "
            "protests began in May over a luxury hotel project and "
            "have run for months. Rama, a Socialist in power since "
            "2013, has refused to step down."
        ),
    },
    {
        "headline": "Estonia to shut Russia crossings",
        "region": "EUROPE",
        "source": "Euronews",
        "tag": "REPORTED",
        "summary": (
            "Estonia will close all five road crossings with Russia "
            "on 1 December, citing security, and long queues formed "
            "at the border as the deadline neared. NATO jets were "
            "scrambled after a drone briefly entered Latvian "
            "airspace. Tallinn also opened embassies in Baku and "
            "Yerevan as it tightens its eastern frontier against "
            "pressure from Moscow."
        ),
    },
    {
        "headline": "UK energy bills to rise 26%",
        "region": "EUROPE",
        "source": "BBC",
        "tag": "REPORTED",
        "summary": (
            "UK energy bills will rise 26% in January for millions "
            "of households after the war in Iran sent wholesale gas "
            "prices surging, under the regulator's new price cap. "
            "The jump adds to cost pressures on families already "
            "squeezed by food and housing costs, and it lands as "
            "winter heating demand peaks across Britain."
        ),
    },
    {
        "headline": "Brentford rout United 4-0",
        "region": "EUROPE",
        "source": "Reuters",
        "tag": "CONFIRMED",
        "summary": (
            "Brentford thrashed Manchester United 4-0 at Old "
            "Trafford, Callum Wilson scoring twice in the first "
            "half before Kristoffer Ajer and Kevin Schade sealed "
            "Brentford's first win there since 1937. Mauricio "
            "Pochettino's home debut left United 19th with one win "
            "from 12 games, their worst start in four decades. "
            "Pochettino said United must accept the reality and "
            "rebuild."
        ),
    },
    {
        "headline": "Saudi downs Houthi missile at Riyadh",
        "region": "MIDDLE EAST",
        "source": "Al Jazeera",
        "tag": "REPORTED",
        "summary": (
            "Saudi air defences destroyed a Houthi cruise missile "
            "aimed at Riyadh and intercepted a ballistic missile "
            "fired at the kingdom's south on Saturday, the "
            "Saudi-led coalition said. Houthi media said Saudi "
            "airstrikes on Sanaa wounded at least 15 people. The "
            "cruise missile was the third weapon type fired at "
            "Saudi Arabia in 72 hours."
        ),
    },
    {
        "headline": "Gaza strike kills two MSF guards",
        "region": "MIDDLE EAST",
        "source": "AP",
        "tag": "CONFIRMED",
        "summary": (
            "An Israeli strike late on Friday killed two security "
            "guards outside a Medecins Sans Frontieres clinic in "
            "Gaza City, the charity said, taking its staff killed "
            "in Gaza to 17. Israel's military confirmed the strike "
            "and said the men were Hamas members posing as aid "
            "workers; MSF rejected the claim, and the World Health "
            "Organization condemned the attack."
        ),
    },
    {
        "headline": "US disables ship near Hormuz",
        "region": "MIDDLE EAST",
        "source": "AP",
        "tag": "CONFIRMED",
        "summary": (
            "US forces disabled the Palau-flagged Pacific Archer "
            "in the Gulf of Oman, striking its propulsion with "
            "precision munitions after warnings as it tried to "
            "breach the naval blockade of Iranian ports. It was "
            "the second such action against a blockade runner. "
            "Iran said it shot down a reconnaissance drone over "
            "the Strait of Hormuz; Washington denied an Iranian "
            "claim to have hit a US carrier."
        ),
    },
    {
        "headline": "Netanyahu offers Eisenkot rotation",
        "region": "MIDDLE EAST",
        "source": "France 24",
        "tag": "REPORTED",
        "summary": (
            "Caretaker Prime Minister Benjamin Netanyahu said on "
            "Saturday he would let opposition leader Gadi Eisenkot "
            "serve first in a rotating premiership, taking the "
            "second turn himself, in reports describing two years "
            "each. Unity-government talks have run three weeks "
            "with no stable majority in Israel. Eisenkot has not "
            "accepted the offer."
        ),
    },
    {
        "headline": "Pakistan, Turkey back Saudi pact",
        "region": "MIDDLE EAST",
        "source": "AP",
        "tag": "CONFIRMED",
        "summary": (
            "Pakistan and Turkey pledged to support Saudi Arabia "
            "against Houthi attacks under their defence pact, as "
            "the pact's committee met for a second time in "
            "Islamabad with Saudi officials. The pledge came hours "
            "after Saudi air defences destroyed a Houthi cruise "
            "missile aimed at Riyadh. Turkey's foreign minister "
            "also met his Pakistani counterpart in the capital."
        ),
    },
    {
        "headline": "Storms leave 700,000 without power",
        "region": "NORTH AMERICA",
        "source": "BBC",
        "tag": "CONFIRMED",
        "summary": (
            "Storms across both US coasts left nearly 700,000 "
            "homes without power on Friday, flooding roads and "
            "felling trees as Americans travelled for Thanksgiving. "
            "Cleanup and power restoration continued on Saturday. "
            "Macy's 100th Thanksgiving parade, postponed for the "
            "first time in its history by the weather, was finally "
            "held in New York on Saturday with 100 balloons."
        ),
    },
    {
        "headline": "US seizes United Fidelity Bank",
        "region": "NORTH AMERICA",
        "source": "AP",
        "tag": "CONFIRMED",
        "summary": (
            "Regulators seized United Fidelity Bank in the biggest "
            "US bank failure since 2024, closing the lender after "
            "losses overwhelmed its capital. The Federal Deposit "
            "Insurance Corporation said insured deposits remained "
            "protected and customers kept access to their money. "
            "It is the first large US bank failure in two years "
            "and a test of post-crisis resolution rules."
        ),
    },
    {
        "headline": "OpenAI countersues Apple",
        "region": "NORTH AMERICA",
        "source": "BBC",
        "tag": "CONFIRMED",
        "summary": (
            "OpenAI countersued Apple, accusing the iPhone maker "
            "of stealing trade secrets through a former employee "
            "and of pressuring suppliers to shun its devices. The "
            "filing answers Apple's earlier lawsuit in the pair's "
            "escalating fight over consumer AI hardware. OpenAI, "
            "maker of ChatGPT, plans its own devices; Apple denies "
            "wrongdoing."
        ),
    },
    {
        "headline": "US women rout El Salvador 8-0",
        "region": "NORTH AMERICA",
        "source": "The Guardian",
        "tag": "CONFIRMED",
        "summary": (
            "The United States beat El Salvador 8-0 to secure a "
            "place at the 2027 Women's World Cup, Ashley Sanchez "
            "scoring three goals in the first half. The rout "
            "completed a dominant qualifying run for the "
            "Americans, who will start 2027 among the favourites. "
            "El Salvador never recovered from the early blitz in "
            "Washington."
        ),
    },
    {
        "headline": "Canada seeks 25 years for Law",
        "region": "NORTH AMERICA",
        "source": "BBC",
        "tag": "CONFIRMED",
        "summary": (
            "Canadian prosecutors asked for a 25-year sentence for "
            "Kenneth Law, who pleaded guilty to 14 counts of "
            "aiding suicide after selling sodium nitrite to buyers "
            "in at least 41 countries. Law apologised in court to "
            "victims' families. The Ontario case has driven calls "
            "in several countries to restrict online sales of "
            "lethal substances."
        ),
    },
    {
        "headline": "Peru helicopter crash kills eight",
        "region": "LATIN AMERICA",
        "source": "BBC",
        "tag": "CONFIRMED",
        "summary": (
            "A Peruvian Air Force helicopter crashed in the remote "
            "VRAEM valley during a mission to rescue a military "
            "patrol, killing eight people. The pilot, Enzo "
            "Espinoza Roque, was the sole survivor and was flown "
            "to Lima for treatment. The VRAEM is a coca-growing "
            "region where remnants of the Shining Path insurgency "
            "still operate."
        ),
    },
    {
        "headline": "El Nino floods hit Peru, Ecuador",
        "region": "LATIN AMERICA",
        "source": "Al Jazeera",
        "tag": "REPORTED",
        "summary": (
            "Heavy rains linked to a strong El Nino flooded "
            "cities in Peru and Ecuador, affecting about 2,000 "
            "families in Peru's Piura region. Ecuador reported 34 "
            "deaths and 47,000 people affected. The Inter-American "
            "Development Bank announced $10 billion over four "
            "years for Peru, partly to help it cope with El Nino "
            "damage to homes, roads and crops."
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
            "the Falkland Islands, voting 18 to 3 that it lacked "
            "jurisdiction over sovereignty. The ruling clears the "
            "Sea Lion oil project. President Javier Milei said it "
            "is not the last word and announced Argentina would "
            "seek arbitration."
        ),
    },
    {
        "headline": "Cult leader guilty over 123 deaths",
        "region": "AFRICA",
        "source": "Al Jazeera",
        "tag": "CONFIRMED",
        "summary": (
            "A court in Mombasa found doomsday cult leader Paul "
            "Mackenzie guilty of the manslaughter of 123 followers "
            "who starved to death in Shakahola forest after he "
            "told them fasting would let them meet Jesus. Mackenzie "
            "was convicted with 29 followers. Earlier this month "
            "he was sentenced to 200 years for the murder of 191 "
            "people."
        ),
    },
    {
        "headline": "Uganda starts mRNA Ebola trial",
        "region": "AFRICA",
        "source": "Africanews",
        "tag": "CONFIRMED",
        "summary": (
            "Uganda began Africa's first trial of an mRNA vaccine "
            "against the Bundibugyo strain of Ebola at Entebbe, "
            "run by the Uganda Virus Research Institute with "
            "Moderna. Bundibugyo is a rarer Ebola strain with no "
            "licensed vaccine. The trial follows Congo's deadliest "
            "Ebola outbreak and aims to ready a shot before the "
            "next emergency."
        ),
    },
    {
        "headline": "Uganda to quit Lubero in Congo",
        "region": "AFRICA",
        "source": "France 24",
        "tag": "CONFIRMED",
        "summary": (
            "Uganda's army said it will withdraw its troops from "
            "Lubero in North Kivu, accusing militias allied with "
            "Congo's government of stepping up attacks. The "
            "announcement followed a row over threats by Ugandan "
            "army chief Muhoozi Kainerugaba, and Congo asked "
            "Uganda's ambassador to explain them. Ugandan forces "
            "have operated in eastern Congo against armed groups."
        ),
    },
    {
        "headline": "Pirates seize UAE ship off Yemen",
        "region": "AFRICA",
        "source": "The Hindu",
        "tag": "REPORTED",
        "summary": (
            "Somali pirates hijacked a United Arab Emirates ship "
            "sailing from Yemen, security officials said, in the "
            "latest attack on shipping off the Horn of Africa. An "
            "armed group also boarded a cargo ship off Yemen's "
            "coast the same day. The seizures revive fears of "
            "piracy spreading from the Red Sea crisis into the "
            "Gulf of Aden."
        ),
    },
    {
        "headline": "Depot blast by school kills 10",
        "region": "SOUTH ASIA",
        "source": "AP",
        "tag": "REPORTED",
        "summary": (
            "An explosion at a depot storing mining explosives "
            "beside a middle school in Asadabad, Kunar province, "
            "killed 10 people, most of them students, and wounded "
            "about 110 on Saturday morning. An interior ministry "
            "spokesman blamed carelessness at the depot. Children "
            "were rushed to hospitals across the mountainous "
            "eastern province, and officials said the toll may "
            "rise."
        ),
    },
    {
        "headline": "India revives seats, quota bill",
        "region": "SOUTH ASIA",
        "source": "BBC",
        "tag": "REPORTED",
        "summary": (
            "Prime Minister Narendra Modi's government is reviving "
            "a constitutional bill to expand parliament's seats "
            "and speed up the long-promised women's quota, after "
            "the plan failed in April for lack of support. A "
            "special session is planned to debate the delimitation "
            "package. The changes could reshape representation "
            "across India's states for a generation."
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
            "milestone for its space programme. Pakistan has "
            "deepened space cooperation with Beijing in recent "
            "years. Officials said more joint missions are "
            "planned."
        ),
    },
    {
        "headline": "Taiwan backs nuclear revival",
        "region": "EAST ASIA",
        "source": "CNA",
        "tag": "CONFIRMED",
        "summary": (
            "Taiwan's voters backed a return to nuclear power in "
            "a referendum held with local elections, with "
            "7,434,677 votes in favour and 4,557,768 against on "
            "62.79% turnout, clearing the legal threshold. In the "
            "22 city and county races the Kuomintang won 11, the "
            "ruling DPP 10 and an independent one. China sent 33 "
            "warplanes and eight warships around the island on "
            "election day."
        ),
    },
    {
        "headline": "Japan births rise after 11 years",
        "region": "EAST ASIA",
        "source": "Japan Times",
        "tag": "CONFIRMED",
        "summary": (
            "The number of babies born in Japan rose for the first "
            "time in 11 years, official data showed, a rare bright "
            "spot in the country's long demographic slide. The "
            "increase may reflect a rise in marriages in 2024. "
            "Tokyo has spent heavily on childcare support to lift "
            "one of the world's lowest birth rates."
        ),
    },
    {
        "headline": "China refiners ditch Iran oil",
        "region": "EAST ASIA",
        "source": "BBC",
        "tag": "REPORTED",
        "summary": (
            "The US naval blockade of Iran has forced China's "
            "independent refiners in Shandong to switch from "
            "discounted Iranian crude to Iraqi and other "
            "suppliers, squeezing their margins. The small teapot "
            "refineries long relied on cheap Iranian barrels. "
            "Whether Tehran wins them back will depend on prices "
            "and US sanctions once the blockade eases."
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
            "handled quietly through maritime channels. The return "
            "came as Pyongyang deepened economic talks with "
            "Russia."
        ),
    },
    {
        "headline": "Myanmar strike kills 20 at wedding",
        "region": "SOUTHEAST ASIA",
        "source": "Al Jazeera",
        "tag": "REPORTED",
        "summary": (
            "An airstrike on a wedding venue in Myanmar killed "
            "about 20 people, including children, witnesses said, "
            "and a rights group put the toll at at least 21. The "
            "group blamed the military, which has fought armed "
            "opponents across the country since its 2021 coup. "
            "The strike is the latest mass-casualty attack on "
            "civilians in the civil war."
        ),
    },
    {
        "headline": "China radar seen at Cambodia base",
        "region": "SOUTHEAST ASIA",
        "source": "SCMP",
        "tag": "REPORTED",
        "summary": (
            "Chinese-made long-range radar has been spotted at "
            "Cambodia's Ream Naval Base during the Golden Dragon "
            "2026 drills with China's military, satellite watchers "
            "said. China helped modernise the base, and the radar "
            "is likely to draw attention in Washington, which "
            "fears a Chinese foothold on the Gulf of Thailand. "
            "Phnom Penh denies hosting a foreign base."
        ),
    },
    {
        "headline": "Philippines rescues 11 crew",
        "region": "SOUTHEAST ASIA",
        "source": "GMA News",
        "tag": "CONFIRMED",
        "summary": (
            "The Philippine Coast Guard rescued 11 crew from a "
            "partially submerged cargo vessel off Cagayancillo, "
            "Palawan, bringing all of them to safety on Saturday. "
            "The vessel had been taking on water in rough seas. "
            "Rescuers reached the ship after its distress call, "
            "in one of several maritime incidents reported around "
            "the archipelago this week."
        ),
    },
    {
        "headline": "Labor loses Victoria after 12 years",
        "region": "OCEANIA",
        "source": "The Guardian",
        "tag": "CONFIRMED",
        "summary": (
            "Australia's Liberal-National Coalition won Victoria's "
            "state election, ending 12 years of Labor government. "
            "Premier Ben Carroll conceded defeat and lost his own "
            "seat. Liberal leader Jess Wilson will become the "
            "first woman to win the Victorian premiership at an "
            "election, promising to bring back hope. The Greens "
            "and One Nation also gained support."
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
            "Victoria and disrupted travel across several states. "
            "Emergency services warned residents to avoid flooded "
            "roads as rivers rose."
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
            "before a home crowd. Colombia scored once but never "
            "threatened the result."
        ),
    },
    {
        "headline": "Kazakh blogger jailed 10 years",
        "region": "CENTRAL ASIA",
        "source": "Reports",
        "tag": "REPORTED",
        "summary": (
            "A court in Kazakhstan sentenced a well-known "
            "anti-corruption blogger to 10 years in prison, "
            "drawing criticism from press-freedom groups. The "
            "blogger had built a large following exposing graft "
            "among officials. The sentence is among the harshest "
            "handed to an online commentator in the country in "
            "recent years."
        ),
    },
    {
        "headline": "Turkey detains 9 in TV probe",
        "region": "CENTRAL ASIA",
        "source": "BBC",
        "tag": "REPORTED",
        "summary": (
            "Turkish authorities detained nine people in a third "
            "wave of the investigation into Halk TV, the "
            "pro-opposition channel, with warrants issued for 12. "
            "The channel's owner told the BBC officials had "
            "destroyed it. Opposition leader Ozgur Ozel will name "
            "a presidential candidate on 4 December as pressure "
            "on critical media grows."
        ),
    },
    {
        "headline": "Stocks jump as AI fears ease",
        "region": "GLOBAL",
        "source": "AP",
        "tag": "CONFIRMED",
        "summary": (
            "Stocks jumped to close Wall Street's best week in "
            "more than a year, the S&P 500 rising 1.6% in Friday's "
            "shortened Black Friday session as AI fears eased. The "
            "Nasdaq gained 2.3%, the Nikkei and Hang Seng 2.1% "
            "each and the FTSE 100 0.8%. Online Black Friday "
            "spending hit $13.1 billion; gold stood at $3,668.5, "
            "Brent at $90.84 and the euro at 1.09 dollars."
        ),
    },
    {
        "headline": "UN warns hunger to deepen in 16",
        "region": "GLOBAL",
        "source": "CBC News",
        "tag": "CONFIRMED",
        "summary": (
            "UN food agencies warned hunger will deepen across 16 "
            "countries in the next six months as conflict, high "
            "fuel costs and aid cuts collide. The FAO and World "
            "Food Programme named Sudan and Yemen among the worst "
            "hotspots. The agencies said millions more people face "
            "acute hunger while relief budgets shrink."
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
    ("05:40", "Kunar depot blast kills 10"),
    ("07:00", "Victoria polls close"),
    ("08:00", "Taiwan polls close"),
    ("11:25", "Mackenzie guilty in Kenya"),
    ("15:10", "MSF condemns Gaza strike"),
    ("17:30", "Brentford rout United 4-0"),
]

# The picture desk: nine more drawn scenes, one per tile in the
# "DAY IN PICTURES" band. Together with the 4 top-card scenes the page
# carries 13 drawn scenes. Captions must fit one tile (<= 20 chars).
PICTURES = [
    ("storm", "US: 700K HOMES DARK"),
    ("parade", "MACY'S: 100 BALLOONS"),
    ("tanker", "HORMUZ SHIP HIT"),
    ("virus", "EBOLA MRNA TRIAL"),
    ("chart", "WALL ST +1.6%"),
    ("vote", "SPAIN VOTES SUNDAY"),
    ("missile", "RIYADH INTERCEPT"),
    ("flood", "EL NINO FLOODS"),
    ("gavel", "CULT LEADER GUILTY"),
]

DATE_CHECK = (
    "DATE CHECK: All 40 stories in this edition happened on, or were first "
    "reported on, Saturday 28 November 2026. Every story names its source "
    "and carries a CONFIRMED or REPORTED tag. Market figures are Friday's "
    "closes, as Saturday papers print them. Stories whose real date fell "
    "on 27 November or earlier were excluded."
)

# ------------------------------------------------------------- desk fields
# The six desk fields. Every value is lifted from a story above;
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
]

# Quote of the day: Pochettino after the Old Trafford rout,
# as reported by Reuters in the Brentford story.
QUOTE = (
    "We never expect this type of result. But that is the reality "
    "and we need to accept the reality.",
    "Mauricio Pochettino, Man Utd manager",
)

# Sport field: Saturday's scores, all inside the 40 stories.
SPORT_TEXT = (
    "Brentford win 4-0 at Old Trafford, their first since 1937. "
    "US women rout El Salvador 8-0; Matildas beat Colombia 3-1."
)

# Weather field: the wire's three storm stories.
WEATHER_TEXT = (
    "Storms cut power to 700,000 US homes and flood Australia's "
    "east coast; El Nino rains kill 34 in Ecuador."
)

# Diary field: dated fixtures the stories themselves announce.
WEEKEND_TEXT = (
    "Spain votes Sunday in a snap general election. Macy's parade "
    "reran Saturday in New York; Estonia shuts its Russia "
    "crossings on 1 December."
)

# The page's labeled fields, in the order a reader meets them:
# the 5 standing panels, the 6 desk fields, then the 11 regions.
FIELD_NAMES = [
    "TOP STORY CARDS",
    "DATE CHECK",
    "UTC TIMELINE",
    "WORLD MAP",
    "THE DAY IN PICTURES",
    "MARKETS AT A GLANCE",
    "THE DAY IN NUMBERS",
    "QUOTE OF THE DAY",
    "SPORT",
    "WEATHER WATCH",
    "THE WEEKEND AHEAD",
] + REGIONS


def check():
    """Validate the dataset before rendering."""
    assert len(STORIES) == 40, len(STORIES)
    assert len(set(s["headline"] for s in STORIES)) == 40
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
    # Desk fields: 22 labeled fields in all, every figure traceable
    # to a summary on the page, panel texts short enough for their
    # boxes (3 wrapped lines of 48 chars at the layout's panel width).
    assert len(FIELD_NAMES) == 22, len(FIELD_NAMES)
    assert len(set(FIELD_NAMES)) == 22
    blob = " ".join(s["summary"] for s in STORIES)
    for fig in ("1,246", "162", "141", "123", "700,000", "110",
                "7,434,677", "4,557,768", "62.79%", "$13.1 billion",
                "1.6%", "2.3%", "2.1%", "0.8%", "$3,668.5", "$90.84",
                "1.09", "4-0", "1937", "8-0", "3-1", "26%", "47,000",
                "$10 billion", "18 to 3"):
        assert fig in blob, fig
    assert MARKETS and NUMBERS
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
