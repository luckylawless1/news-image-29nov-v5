"""The verified rundown for Sunday 29 November 2026 (UTC).

Facts only: the story set below is the reported record of the day,
carried over from the v4 research pass (56 numbered stories + 4
sport notes, with the late returns included — Spain's election
result and the Qatar GP race result). All drawing code lives in
main.py; this module is the sheet's parts list and survey data.
"""

# Coast outlines for Fig. 1: each landmass is a list of (lon, lat)
# vertices walked in coastline order. Coarse on purpose — a
# drafting sheet sketches the world, it does not survey it.
COASTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69),
     (-85, 66), (-80, 73), (-75, 62), (-65, 60), (-55, 52),
     (-65, 50), (-70, 44), (-74, 40), (-76, 35), (-80, 32),
     (-80, 26), (-84, 30), (-90, 21), (-97, 16), (-105, 20),
     (-110, 23), (-114, 29), (-120, 34), (-124, 40), (-124, 47),
     (-130, 55), (-150, 60), (-165, 60)],
    # Greenland
    [(-45, 60), (-30, 68), (-22, 70), (-20, 76), (-30, 82),
     (-50, 80), (-55, 70), (-53, 64)],
    # South America
    [(-78, 7), (-70, 11), (-62, 10), (-50, 0), (-44, -3),
     (-35, -8), (-40, -20), (-48, -26), (-55, -33), (-58, -39),
     (-62, -41), (-65, -45), (-67, -50), (-68, -54), (-71, -54),
     (-73, -46), (-73, -37), (-70, -30), (-70, -20), (-75, -15),
     (-79, -8), (-80, -4), (-78, 2)],
    # Africa
    [(-17, 15), (-10, 29), (-6, 35), (3, 37), (10, 37),
     (20, 32), (30, 31), (35, 28), (38, 22), (43, 12),
     (48, 11), (51, 12), (45, 5), (40, -5), (40, -15),
     (36, -22), (33, -26), (28, -33), (20, -35), (17, -32),
     (15, -27), (13, -18), (12, -6), (9, -1), (9, 4),
     (-8, 5), (-13, 8), (-17, 12)],
    # Eurasia
    [(-9, 37), (-9, 43), (-2, 44), (-1, 46), (-5, 48),
     (-2, 50), (1, 51), (5, 53), (8, 55), (7, 57),
     (10, 58), (18, 56), (20, 54), (24, 58), (28, 60),
     (24, 65), (22, 70), (32, 70), (45, 68), (60, 69),
     (75, 72), (90, 75), (105, 77), (120, 73), (135, 72),
     (150, 70), (165, 70), (178, 66), (178, 62), (170, 60),
     (162, 58), (156, 51), (150, 45), (143, 42), (141, 40),
     (137, 35), (129, 33), (126, 34), (122, 30), (121, 25),
     (114, 22), (108, 16), (107, 12), (103, 6), (100, 7),
     (98, 10), (97, 15), (93, 20), (88, 22), (80, 21),
     (72, 20), (69, 22), (66, 25), (61, 25), (57, 26),
     (52, 29), (48, 30), (44, 29), (40, 31), (36, 36),
     (33, 36), (30, 36), (27, 37), (22, 37), (19, 40),
     (15, 38), (12, 44), (10, 44), (5, 43), (0, 39), (-2, 37)],
    # Arabia
    [(35, 29), (38, 22), (43, 12), (45, 12), (52, 15),
     (56, 18), (59, 22), (57, 24), (54, 26), (51, 29),
     (48, 30), (44, 29), (39, 31), (36, 32)],
    # India
    [(71, 21), (88, 22), (80, 13), (78, 8), (75, 12), (71, 18)],
    # Britain
    [(-5, 50), (-3, 53), (-5, 55), (-3, 57), (-2, 58),
     (-5, 58), (-7, 55), (-8, 52), (-6, 50)],
    # Japan
    [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40),
     (142, 44), (140, 45), (138, 38), (135, 34), (131, 32)],
    # Sumatra / Malay peninsula tail
    [(95, 5), (100, 0), (105, -5), (106, -6), (102, 0), (97, 4)],
    # Borneo
    [(109, 1), (113, 3), (117, 5), (119, 2), (116, -2),
     (112, -3), (109, -1)],
    # Java
    [(106, -6), (110, -7), (114, -8), (114, -9), (107, -8)],
    # New Guinea
    [(131, -1), (136, -2), (141, -3), (146, -6), (150, -9),
     (147, -9), (141, -8), (136, -4), (132, -3)],
    # Australia
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33),
     (129, -32), (132, -32), (135, -35), (138, -36), (140, -38),
     (145, -38), (147, -38), (150, -37), (153, -31), (153, -27),
     (151, -24), (146, -19), (142, -11), (142, -14), (140, -18),
     (136, -15), (135, -12), (132, -11), (130, -13), (126, -14),
     (122, -17), (118, -20), (114, -22)],
    # New Zealand
    [(167, -45), (171, -42), (173, -39), (176, -38), (174, -41),
     (171, -44), (168, -46)],
    # Madagascar
    [(44, -16), (47, -15), (50, -16), (49, -20), (47, -24),
     (45, -25), (44, -22), (43, -18)],
    # Falklands (story 40 sits here)
    [(-59, -51), (-57, -51), (-57, -52), (-59, -52)],
]

# Story balloons on Fig. 1: (story number, lon, lat).
# 20 is the lead — Spain's result.
BALLOONS = [
    ("01", 58, 24.5), ("02", 46.7, 24.6), ("04", 48, 29.3),
    ("08", 67, 25), ("09", 71, 34.5), ("10", 97.5, 21),
    ("13", 36.8, 46.8), ("15", 20, 32.1), ("16", 34.3, 31.4),
    ("19", 37.5, 0.5), ("20", -3, 40), ("22", 121, 23.7),
    ("29", 145, -37.8), ("31", 4.3, 52.1), ("33", -79, -1),
    ("34", 44.8, 41.7), ("36", -118.2, 34), ("37", 158.7, 53),
    ("38", -88.5, 14.8), ("40", -58, -51.7), ("55", 32.5, 0.3),
]

# Region names lettered on open ground: (name, lon, lat).
REGIONS = [
    ("NORTH AMERICA", -102, 47), ("SOUTH AMERICA", -60, -22),
    ("AFRICA", 20, 6), ("EUROPE", 16, 49), ("ASIA", 92, 52),
    ("OCEANIA", 134, -27), ("ATLANTIC", -32, 22),
    ("PACIFIC", -152, 8), ("INDIAN OCEAN", 82, -18),
]

# Fig. 3 flags: (UTC hour, label) — the verified hours row.
HOURS = [
    (5, "KUNAR"), (8, "POLLS OPEN"), (19, "POLLS CLOSE"),
    (20, "FIRST RESULTS"), (23, "CONCEDES"),
]

# Fig. 2 seat bars: (party, seats) — Spain, 29 November 2026.
SPAIN = [("PP", 132), ("PSOE", 116), ("VOX", 52), ("REST", 50)]
SPAIN_TOTAL = 350
SPAIN_MAJORITY = 176

# The parts list: (thread, [(number, headline, figure tag), ...]).
# Headlines are the reported record, kept short enough for a
# parts-list row; the figure tag is the number a reader keeps.
THREADS = [
    ("GULF", [
        ("01", "US DISABLES A PALAU-FLAGGED BULK CARRIER IN THE GULF OF OMAN FOR RUNNING THE IRAN BLOCKADE", "CENTCOM"),
        ("02", "COALITION INTERCEPTS MORE HOUTHI BALLISTIC MISSILES AIMED AT RIYADH AND THE EASTERN PROVINCE", "RIYADH"),
        ("03", "TWO TANKERS STRIKE MINES NEAR KHASAB, ONE AFIRE; US DENIES IRAN CLAIM OF RECAPTURED TANKERS", "HORMUZ"),
        ("04", "TWO ITALIAN TECHNICIANS KILLED BY DEBRIS FROM INTERCEPTED DRONES OVER KUWAIT", "2 DEAD"),
        ("05", "TEHRAN VOWS TO BREAK THE US BLOCKADE; THE STRAIT OF HORMUZ STAYS SHUT", "HORMUZ SHUT"),
        ("06", "WASHINGTON POST: IRAN USED STARLINK IN ATTACKS ON US FORCES; MUSK REPORTEDLY ENRAGED", "STARLINK"),
        ("07", "SAUDI DANGER ALERTS ISSUED FOR JAZAN AND KHAMIS MUSHAIT AS MISSILE FIRE CONTINUES", "JAZAN"),
        ("08", "PAKISTAN DEPLOYS TROOPS TO SAUDI ARABIA UNDER THE MUTUAL DEFENCE PACT", "PACT"),
    ]),
    ("CONFLICT", [
        ("09", "AL JAZEERA: TOLL RISES TO 22 DEAD, 147 HURT IN THE KUNAR SCHOOL BLAST; OFFICIAL TOLL 10 DEAD", "22 DEAD*"),
        ("10", "MYANMAR: FOUR AIRSTRIKES IN THREE DAYS KILL 60+, INCLUDING A WEDDING PARTY AND A MARKET", "60+ DEAD"),
        ("11", "RUSSIAN STRIKES KILL AT LEAST 10 ACROSS UKRAINE; MOSCOW CLAIMS 1,246 DRONES DOWNED", "10 DEAD"),
        ("12", "ZELENSKYY: UKRAINE WOULD HALT ALONG THE FRONT LINE TO OPEN TALKS; REJECTS A US PAY-UP DEAL", "TALKS"),
        ("13", "UKRAINE STRIKES THE RUSSIAN DRONE TRAINING BASE IN OCCUPIED BERDIANSK", "BERDIANSK"),
        ("14", "UKRAINE PROPOSES A BLACK SEA CEASEFIRE AND AWAITS RUSSIA'S RESPONSE", "BLACK SEA"),
        ("15", "UKRAINIAN DRONES SINK A RUSSIAN WARSHIP AT BENGHAZI; THE FLOTILLA TURNS BACK; ITALY WARNS KYIV", "BENGHAZI"),
        ("16", "TWO MSF STAFF KILLED BY A STRIKE OUTSIDE A GAZA CITY CLINIC; GUTERRES CONDEMNS; CLINIC SHUT", "GAZA"),
        ("17", "SOLDIERS KILL A MAN IN A MADAMA RAID; SETTLERS BURN 30 CARS IN SURIF, ASSAULT A JOURNALIST", "WEST BANK"),
        ("18", "HAMAS SAYS ISRAEL TRIED TO KILL IZZ AL-DIN AL-HAYYA IN GAZA CITY; HE SURVIVED", "AL-HAYYA"),
        ("19", "KENYA CULT LEADER PAUL MACKENZIE CONVICTED OVER THE SHAKAHOLA STARVATION MASSACRE", "190 DEAD"),
    ]),
    ("VOTES", [
        ("20", "SPAIN RESULT: PP FIRST ON 132 SEATS, PSOE 116, VOX 52 - THE RIGHT PASSES 176 AND CAN GOVERN", "184 OF 350"),
        ("21", "SANCHEZ CONCEDES DEFEAT, ENDING EIGHT YEARS IN POWER; PRESSURE TO QUIT AS PSOE LEADER", "CONCEDES"),
        ("22", "TAIWAN: DPP NEARLY DOUBLES THE CONSTITUENCIES IT CONTROLS; CHIANG WAN-AN KEEPS TAIPEI", "DPP GAINS"),
        ("23", "REFERENDUM ENDS THE NUCLEAR PHASE-OUT: 62% VOTE YES ON 7,434,677 BALLOTS", "62% YES"),
        ("24", "TAIPEI'S MAINLAND AFFAIRS COUNCIL CALLS FOR DIALOGUE WITHOUT PRECONDITIONS", "TAIPEI"),
        ("25", "BEIJING: REUNIFICATION CANNOT BE STOPPED; URGES A PRAGMATIC APPROACH AFTER THE DPP GAINS", "BEIJING"),
        ("26", "NETANYAHU AND EISENKOT MEET ON THE ROTATION OFFER; GOVERNMENT DEADLINE ABOUT A WEEK AWAY", "ISRAEL"),
        ("27", "FRANCE, THE UK, CANADA AND FIVE OTHERS CALL ON THE PA TO HOLD ELECTIONS IN Q1 2027", "Q1 2027"),
        ("28", "DENMARK'S PARLIAMENT VOTES 109-0 TO GRANT THE US EXPANDED MILITARY ACCESS IN GREENLAND", "109-0"),
        ("29", "VICTORIA: COALITION WINS THE STATE ELECTION, ENDING 12 YEARS OF LABOR RULE", "VICTORIA"),
        ("30", "SWISS VOTERS DECIDE ON EASING ARMS EXPORTS TO 36 WESTERN COUNTRIES - A TEST OF NEUTRALITY", "SWISS VOTE"),
    ]),
    ("WORLD", [
        ("31", "DUTERTE, 81, FACES HIS ICC TRIAL AT THE HAGUE OVER DRUG-WAR CRIMES AGAINST HUMANITY", "THE HAGUE"),
        ("32", "COP31 ENDS AT ANTALYA: THE FINAL TEXT NEVER MENTIONS FOSSIL FUELS; EU AND 30+ REJECT IT", "COP31"),
        ("33", "EL NINO RIVERS OVERFLOW ACROSS NORTHERN PERU AND ECUADOR; AT LEAST 34 DEAD IN ECUADOR", "34 DEAD"),
        ("34", "TENS OF THOUSANDS MARCH IN TBILISI AGAINST THE GOVERNMENT'S TURN TOWARD RUSSIA", "TBILISI"),
        ("35", "STUDENT-LED PROTESTS IN TIRANA TURN VIOLENT: TEAR GAS, WATER CANNON, 30+ INJURED", "TIRANA"),
        ("36", "M5.0 QUAKE OFF THE LOS ANGELES COAST; 40+ AFTERSHOCKS; A LANDING ABORTED; NO SERIOUS HURT", "M5.0"),
        ("37", "M6.7 EARTHQUAKE STRIKES NEAR YELIZOVO ON THE KAMCHATKA PENINSULA", "M6.7"),
        ("38", "BUS CRASH IN COMAYAGUA, HONDURAS: 9 DEAD, 28 HURT", "9 DEAD"),
        ("39", "UN RAPPORTEUR ALBANESE, BARRED BY COSTA RICA AND HELD AT THE AIRPORT, ARRIVES IN MEXICO", "ALBANESE"),
        ("40", "SEA-LAW TRIBUNAL VOTES 18-3 AGAINST ARGENTINA'S BID TO HALT DRILLING NEAR THE FALKLANDS", "18-3"),
    ]),
    ("MONEY", [
        ("41", "BLACK FRIDAY: US ONLINE SPEND HITS A RECORD $13.1BN, UP 11% ON LAST YEAR", "$13.1BN"),
        ("42", "ABOUT $6.3BN TAKEN FROM BINANCE IN MINUTES; NORTH KOREA NAMED AS THE SUSPECT", "$6.3BN"),
        ("43", "THE TRUMP-BACKED WORLD LIBERTY TOKEN FALLS ABOUT 50%", "-50%"),
        ("44", "FRANCE: GDP -0.2% IN Q3; S&P CUTS THE A+ OUTLOOK TO NEGATIVE", "GDP -0.2%"),
        ("45", "EU BUDGET TALKS FAIL AGAIN WITH NO DEAL AMONG THE 27", "NO DEAL"),
        ("46", "GAZPROM AND BOTAS EXTEND THEIR GAS DEAL BY THREE YEARS", "GAS DEAL"),
        ("47", "AMAZON WORKERS STRIKE WORLDWIDE IN A COORDINATED ACTION", "STRIKE"),
        ("48", "UNITED FIDELITY BANK OF INDIANA CLOSED: $5.9BN ASSETS, LARGEST US FAILURE SINCE 2024", "$5.9BN"),
    ]),
    ("TECH", [
        ("49", "UK DWP CONFIRMS A DELIBERATE CYBER ATTACK; SYSTEMS OFFLINE; PAYMENTS CONTINUED", "DWP"),
        ("50", "HACKERS BREACH THE US AIR FORCE'S CLOUD ONE PLATFORM", "CLOUD ONE"),
        ("51", "BEIJING BUILDS A NATIONAL REAL-TIME MARKET FOR SOLAR AND WIND POWER", "ENERGY MKT"),
        ("52", "OPENAI COUNTERSUES APPLE, ACCUSING IT OF TAKING TRADE SECRETS VIA A FORMER EMPLOYEE", "OPENAI"),
        ("53", "ANTHROPIC DENIES CLAUDE IS TRAINED TO SABOTAGE WORK", "ANTHROPIC"),
        ("54", "SAMSUNG PLANS TO SHOW ITS FIRST HUMANOID ROBOT AT CES", "CES"),
    ]),
    ("HEALTH", [
        ("55", "UGANDA BEGINS AFRICA'S FIRST TRIAL OF AN MRNA VACCINE AGAINST BUNDIBUGYO EBOLA", "EBOLA TRIAL"),
        ("56", "MEASLES DEATHS AT A RECORD LOW; VACCINATION HAS SAVED 60M+ LIVES SINCE 2000, WHO WARNS", "RECORD LOW"),
    ]),
]

# Sport notes, lettered under their own subhead in the parts list.
SPORT = [
    ("QATAR GP: ANTONELLI WINS FOR MERCEDES - HIS 10TH WIN OF THE SEASON; RUSSELL 2ND, PIASTRI 3RD", "ANTONELLI"),
    ("DAVIS CUP: SPAIN BEAT BRITAIN 2-0 IN THE BOLOGNA SEMI-FINAL", "SPAIN 2-0"),
    ("LIBERTADORES: PALMEIRAS BEAT ESTUDIANTES 1-0 TO TAKE A FOURTH TITLE", "PALMEIRAS"),
    ("PREMIER LEAGUE: BRENTFORD BEAT MANCHESTER UNITED 4-0", "4-0"),
]
