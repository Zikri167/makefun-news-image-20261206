# Strategy — Sunday world-news front page, 6 December 2026

The entry is a single 1024x1024 PNG front page ("THE SUNDAY WORLD") drawn
entirely in code with Pillow (`render.py`). `main.py` is standard-library
only: it copies the bundled `entry.png` next to it to `/output/entry.png`
byte-for-byte, so the harness output is deterministic.

## Stories, sources and URLs

Every card names its source and the date 6 December 2026 on the page.
Stories that began on Friday/Saturday are framed honestly as Sunday
developments (investigation continuing, result awaited, preparations
advancing). Facts are limited to the verified summaries below; no figures
or names were invented.

1. **Lead — Pakistan, Reko Diq mine siege ends** (ISPR via The News / Reuters)
   - https://www.thenews.pk/story/1452589-security-forces-kill-three-terrorists-in-reko-diq-project-clearance-operation
   - https://www.devdiscourse.com/article/international/4017073-militants-kill-5-at-barricks-pakistan-gold-mine-foreign-hostages-held-950-rescued
2. **F-16 down near Hormuz; pilot saved by drone boat** (CNN / Reuters)
   - https://www.cnn.com/2026/12/04/politics/us-fighter-down-strait-of-hormuz-pilot-rescued
3. **China fires water cannon at Philippine vessel** (Reuters)
   - https://wdsm710.com/2026/12/05/china-says-it-used-water-cannon-against-philippine-vessel-in-south-china-sea/
4. **Gambia awaits result as Barrow seeks third term** (Reuters / AP)
   - https://www.wcia.com/news/international/ap-gambians-vote-with-marbles-for-the-next-president-with-incumbent-barrow-seeking-a-3rd-term/
5. **Gaza force could enter within 30-60 days** (AP)
   - https://dailyfoxnews.com/news/101862/international-stabilization-force-could-enter-gaza-in-a-month
6. **Tunnel fire kills 26 in Fujian** (CCTV/Xinhua via Reuters)
   - https://www.sowetan.co.za/news/world/2026-12-05-truck-fire-in-china-kills-26-in-fujian-highway-tunnel-cctv-reports/
7. **Huang admits chips reached China; Nvidia delays filing** (AP)
   - https://www.wvlt.tv/2026/12/03/jensen-huang-will-testify-publicly-scrutiny-nvidia-deepens-capitol-hill/
8. **Congo fighting rages a year after peace deal** (AP)
   - https://www.lapost.com/content/congo-s-rebel-violence-rages-on-a-year-after-trump-said-he-ended-it
9. **Strongest El Niño on record peaks this month** (WMO / UN News)
   - https://news.un.org/en/story/2026/12/1168922
10. **World Bank targets $100bn for poorest nations** (Reuters)
    - https://kiosknews.app/region/southeast-asia

Background strip ("BACKGROUND — THIS WEEK"): Warren Buffett died
1 December aged 96 (Berkshire Hathaway / Reuters).
- https://www.reuters.com/legal/transactional/warren-buffett-investing-titan-who-appealed-masses-dies-96-2026-12-01/

## Design notes

- Cream broadsheet paper, near-black ink, brick-red and ink-blue accents;
  serif (Liberation Serif) masthead/headlines, sans (Liberation Sans) body.
- The Reko Diq lead is the widest card with the largest headline and a big
  code-drawn scene (mountains, mine camp, haul trucks, sunrise), placed
  first at top-left so the hierarchy is unambiguous.
- Remaining cards form a tidy grid: Hormuz and South China Sea stacked at
  top-right; Gambia, Gaza and Fujian in the middle row; Nvidia, Congo,
  El Niño and the World Bank along the bottom; a slim background strip and
  a source footer close the page.
- Each card carries a small code-drawn vector scene matched to its topic
  (jet + drone boat, water-cannon ships, marble drum, tents, tunnel fire,
  chip, Africa map, heat waves, coins) so no card is a weak filler.
- Minimum type sizes on the 1024 canvas: card headlines 19px+, body 14px,
  source lines 12px. Text is wrapped by measured font width so nothing is
  clipped at card edges.
