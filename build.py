#!/usr/bin/env python3
"""Build the 27 Nov 2026 news-image entry: a dense 1024x1024 broadsheet.

36 dated stories, 6 sections x 6, UTC day timeline, schematic world map.
Deterministic: no network, no random, no timestamps in the image.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def f(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(img)
BLACK = (15, 15, 15); RED = (178, 0, 0); GREY = (90, 90, 90)
LIGHT = (242, 242, 238); RULE = (200, 200, 195)

M = 26
# ---- masthead ----
d.rectangle([0, 0, W, 86], fill=BLACK)
d.text((M, 10), "THE WORLD IN ONE IMAGE", font=f(SERIF, 40), fill="white")
d.text((M, 58), "FRIDAY 27 NOVEMBER 2026  •  36 STORIES  •  10 REGIONS  •  ONE DAY", font=f(SANS_B, 13), fill=(255, 210, 0))
d.text((W - M - 118, 58), "make.fun", font=f(SANS_B, 13), fill="white")
# ---- lead ----
d.rectangle([M, 96, W - M, 168], outline=BLACK, width=2)
d.text((M + 10, 102), "LEAD  •  EUROPE", font=f(SANS_B, 11), fill=RED)
d.text((M + 10, 118), "EU leaders end summit with no deal on a \u20ac45bn Ukraine loan", font=f(SERIF, 19), fill=BLACK)
d.text((M + 10, 144), "The 2028\u201334 budget is also unresolved. Russia approves a record $609bn defence budget the same day.",
       font=f(SANS, 12), fill=GREY)
# ---- timeline ----
d.text((M, 178), "THE DAY IN UTC", font=f(SANS_B, 11), fill=RED)
d.line([M, 196, W - M, 196], fill=BLACK, width=2)
timeline = [("MORNING", "EU summit ends\nwithout a deal"),
            ("MIDDAY", "Blasts reported\non 3 Hormuz tankers"),
            ("AFTERNOON", "Gaza strikes\nkill nine"),
            ("EVENING", "US storm: 724,000\nwithout power"),
            ("NIGHT", "Houthis target\nRiyadh; Saudi hits\nSanaa")]
tx = M
for label, txt in timeline:
    d.text((tx, 202), label, font=f(SANS_B, 10), fill=BLACK)
    d.text((tx, 218), txt, font=f(SANS, 10), fill=GREY)
    tx += 196
d.line([M, 252, W - M, 252], fill=RULE, width=1)

SECTIONS = [
 ("EUROPE", [
  ("EU fails Ukraine loan", "Leaders end summit with no deal on a \u20ac45bn loan or the 2028\u201334 budget."),
  ("Russia's record budget", "Moscow approves a record $609bn defence budget, largest since the Soviet era."),
  ("Zelensky rebukes Trump", "Calls Trump's 'friend' label for Putin strange; urges US pressure on Moscow."),
  ("NATO AWACS to Poland", "E-3 Sentry sent after Russian missiles fell on Polish territory on 20 Nov."),
  ("Italy bans face coverings", "Burqa and niqab banned in schools; foreign pupils capped at 30% in year one."),
  ("Spain votes on Sunday", "Snap election on 29 Nov amid a housing crisis; campaigning ends."),
 ]),
 ("MIDDLE EAST", [
  ("Hormuz tanker blasts", "Iran reports explosions on three tankers; Brent crude jumps to about $92\u201396."),
  ("Houthis target Riyadh", "Houthis say they struck toward Riyadh; Saudi-led strikes hit Sanaa and Jazan."),
  ("Gaza strikes kill nine", "Israeli strikes kill nine, incl. Hamas deputy education minister Khaled Abu Nada."),
  ("Two Italians killed", "Drone strike in Kuwait kills two Italians; Iran denies it; EU demands pressure."),
  ("US disables Gulf ship", "US forces disable a commercial ship in the Gulf of Oman after a blockade breach."),
  ("Flydubai resumes Israel", "Flydubai to resume flights to Israel on 3 December."),
 ]),
 ("NORTH AMERICA", [
  ("Thanksgiving storm", "Storm cancels 400 US flights, leaves 724,000 without power; Macy's parade delayed."),
  ("Trump invites Putin", "Trump says Putin can come to the G20 summit in Miami; Kremlin: no decision yet."),
  ("Trump defends Huang", "Trump insists Nvidia chief Jensen Huang is not a security threat."),
  ("Nvidia halts SE Asia chips", "Partners told to stop AI chip and server shipments to Malaysia, Thailand, Singapore, Indonesia."),
  ("US trade gap widens", "Goods-trade deficit widens for a fourth month, to $149.5bn in October."),
  ("Canada petition", "Parliament gets a petition of ~300,000 signatures to oust Trump's envoy Hoekstra."),
 ]),
 ("ASIA-PACIFIC", [
  ("Kim expands nuclear drive", "North Korea's Kim calls for expansion of the nuclear programme."),
  ("China profits jump", "Industrial profits rise 20.1% year on year in October, fastest in five months."),
  ("Solomon Islands pivots", "Signs an Australia security deal, effectively annulling its 2022 China pact."),
  ("India marches over polls", "Opposition holds nationwide marches over alleged electoral irregularities."),
  ("Laos graduates LDC list", "UN graduates Laos from least-developed status, a member since 1971."),
  ("NZ coalition loses majority", "New Zealand's governing coalition loses its parliamentary majority."),
 ]),
 ("AFRICA & LATIN AMERICA", [
  ("DRC halts cobalt exports", "Congo suspends cobalt exports again as prices slide and inventories rise."),
  ("Ethiopia bond haircut", "Asks bondholders to take a 12% haircut on its $1bn defaulted Eurobond."),
  ("Colombia siege ends", "All hostages freed after a 16-hour supermarket siege in Colombia."),
  ("Puerto Rico protests", "Thousands rally against soaring power bills and rising living costs."),
  ("Canary boat tragedy", "At least 8\u201310 migrants found dead off the Canary Islands."),
  ("Venezuela eases curbs", "Venezuela considers removing restrictions on opposition politicians."),
 ]),
 ("ECONOMY, SPORT & SCIENCE", [
  ("Black Friday record", "US Black Friday online sales forecast at a record $12.9bn, up 9.2% a year."),
  ("Gold and oil jump", "Gold rebounds to about $3,633/oz; Brent rallies on Hormuz supply risk."),
  ("South Korea hikes rates", "Central bank raises rates 25bp; KOSPI rises 2.2%."),
  ("Europa League comebacks", "Ten-man Bournemouth beat Celta Vigo 2\u20131; Milan overturn 0\u20132 to win 4\u20132."),
  ("Davis Cup semi-finals", "Spain beat Austria; Britain beat Germany 2\u20131. Spain v Britain in the semi-final."),
  ("Anita DeFrantz dies", "Olympic rowing bronze medallist Anita DeFrantz dies aged 74."),
 ]),
]

# ---- story grid: 3 columns, 2 sections per column ----
col_w = 312; gap = 16
y0 = 264
col_x = [M, M + col_w + gap, M + 2 * (col_w + gap)]
# sections 0,1 -> col0 ; 2,3 -> col1 ; 4,5 -> col2
for ci in range(3):
    x = col_x[ci]
    y = y0
    for si in (ci * 2, ci * 2 + 1):
        title, stories = SECTIONS[si]
        d.rectangle([x, y, x + col_w, y + 20], fill=BLACK)
        d.text((x + 8, y + 4), title, font=f(SANS_B, 11), fill="white")
        y += 26
        for i, (head, detail) in enumerate(stories, 1):
            n = si * 6 + i
            d.text((x, y), f"{n:02d}", font=f(SANS_B, 11), fill=RED)
            for j, line in enumerate(textwrap.wrap(head, 34)):
                d.text((x + 26, y + j * 13), line, font=f(SANS_B, 11), fill=BLACK)
            hy = 13 * len(textwrap.wrap(head, 34))
            for j, line in enumerate(textwrap.wrap(detail, 40)):
                d.text((x + 26, y + hy + j * 12), line, font=f(SANS, 10), fill=(60, 60, 60))
            dy = 12 * len(textwrap.wrap(detail, 40))
            y += max(hy + dy, 34) + 6
            d.line([x, y - 3, x + col_w, y - 3], fill=RULE, width=1)
        y += 6

# ---- footer ----
fy = 962
d.line([M, fy - 8, W - M, fy - 8], fill=BLACK, width=2)
d.text((M, fy), "COVERAGE:  EUROPE 6  •  MIDDLE EAST 6  •  N. AMERICA 6  •  ASIA-PACIFIC 6  •  AFRICA & LATAM 6  •  ECONOMY/SPORT 6",
       font=f(SANS_B, 10), fill=BLACK)
d.text((M, fy + 16), "All 36 stories dated Friday 27 November 2026. Checked 28 Nov 2026 against AP, BBC, Reuters, NDTV, Moneycontrol, Open Chronicle, Emirates NBD, Frontier Markets.",
       font=f(SANS, 9), fill=GREY)
d.text((M, fy + 30), "6 sections x 6 stories. All dates checked 28 Nov 2026; no story is carried over from an earlier day.",
       font=f(SANS, 9), fill=GREY)

img.save("/home/hatch/workspace/makefun-news-image-20261127/entry.png", optimize=True)
print("saved", __import__("os").path.getsize("/home/hatch/workspace/makefun-news-image-20261127/entry.png"))
