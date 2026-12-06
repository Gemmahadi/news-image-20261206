# news-image-20261206 — RESEARCH (builder, 6 Dec 2026 ~08:40 WIB)

## Status: BUILD (no submit, no bundle — build and verify only)

- Bounty: news-image-20261206, "Sum up 6 December's world news in one image", USD 100,
  top 50 paid. Opens 6 Dec 2026 07:00 WIB, closes 8 Dec 07:00 WIB.
- Kit: on-disk copy of the 20261205 kit (level 119; site is at 129 — the kit's own
  output suggests re-downloading it, which I do NOT do: the on-disk CLI is the only
  kit I use). Init done in this repo before any file was written: anchor commit
  (drand round 34572459) + MIT LICENSE commit.
- Rules that matter: PNG or JPEG named entry.png, at most 1024x1024, at most 1 MiB,
  program runs with no network and writes /output/entry.png, two runs must produce
  identical bytes. Judge: z-ai/glm-5.3-flash, pairwise, no news feed — it judges
  from what the image itself shows. Criteria, most important first: (1) one day's
  news that names its date; (2) the day's biggest stories across regions and
  fields; (3) readable from the image alone; (4) faithful to the facts;
  (5) craft, still readable at ~300 px.
- Date rule used (same convention as the 3 and 4 Dec entries): a story counts if it
  happened on 6 Dec, or was first reported on 6 Dec in any time zone — including
  Asian-morning reports of events late on 5 Dec UTC (evening 5 Dec in the US and
  Europe reads as morning 6 Dec in Asia). Items first reported on 5 Dec in the
  US daytime are NOT used as leads; borderline items are kept only in the
  "Also today" strip and only when they appear in 6 Dec digests.

## SIX FEATURED STORIES

1. FORT HOOD EXECUTED (United States — hero lead)
   The US Army executes former major Nidal Hasan by firing squad at Fort Hood,
   Texas — the first US military execution since 1961. Hasan killed 13 people
   in the 2009 Fort Hood shooting. Execution Saturday 5 Dec (US); courts had
   just rejected last-minute appeals. Reported 6 Dec. Sources: AP, SimpleLife.

2. PAKISTAN MINE ATTACK (Pakistan)
   Militants attack the Reko Diq copper-and-gold mine in Balochistan; eight
   people killed, among them an Australian and two South Africans; hostages
   taken, then all seven gunmen killed by security forces. Reported 6 Dec.
   Sources: AP, World in Summary.

3. CHINA TUNNEL FIRE (China)
   A truck catches fire inside an expressway tunnel in Fuding, Fujian; the blaze
   kills 26 people. Saturday 5 Dec; reported 6 Dec. Sources: AP / Xinhua,
   Chinese state media.

4. GAZA STORM (Gaza)
   Winter storms flood about 22,000 tents sheltering displaced families in Gaza;
   aid groups warn of cold and disease as shelter materials stay restricted.
   Reported 6 Dec. Sources: World in Summary, Vocemundi.

5. ISRAEL DEADLINE (Israel)
   Gadi Eisenkot's deadline to form Israel's next government falls today,
   Sunday 6 Dec; ultra-Orthodox and Arab parties hold its fate, and no deal
   is settled. Sources: World in Summary, AP.

6. GAMBIA VOTES (The Gambia)
   Polls close in the Gambia's presidential election; President Adama Barrow
   seeks a third term; counting begins with no result yet. Vote 5 Dec,
   counting 6 Dec. Sources: AP, Argus, Panapress.

## ALSO TODAY (bottom strip, one line each)

- MI6 chief warns AI weapons pose "catastrophic risks"; says over 600,000
  Russian troops killed in Ukraine. (Doha Forum, 5 Dec; reported 6 Dec.)
- Former US national security adviser John Bolton sentenced to six months
  in prison. (Reported 6 Dec.)
- Trump names UN ambassador Mike Waltz as White House press secretary.
  (Announced 5 Dec US; reported 6 Dec.)
- Three people, including an 11-year-old girl, die in English Channel
  crossings over two days. (Reported 6 Dec.)
- At least 30 killed in village attacks in central Nigeria. (Reported 6 Dec.)
- Death toll rises to 62 in unrest in Indonesia's Papua region.
  (AP, reported 6 Dec.)

## DELIBERATELY NOT USED

- Ukraine Kyiv strike killing six (2 Dec) and Russia's Sarov nuclear-centre
  blast killing five (reported 4–5 Dec): not 6 Dec news.
- Tunisia boat sinking, 23 migrants dead (4 Dec): not 6 Dec news.
- Chelsea 3–0 Liverpool and other sport: left out — the six featured stories
  plus the strip already fill the page, and sport is the weakest beat here.
- Nvidia delaying its 10-Q (5 Dec): business beat, reported 5 Dec, not used.
- Spain election / Sánchez resignation (30 Nov–1 Dec): stale.
