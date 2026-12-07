# AngkorLens tools — how to add a new temple

The owner is Samnang Loy (AngkorLens books, www.angkorlens.com). Reply to him in simple Khmer.
Change ONLY what he asks. Don't invent facts. Mark anything uncertain. Cite sources (helloangkor.com, apsaraauthority.gov.kh, news).

## Files here
- `make.py` builds every `temple-*.html`, plus `temples.html` and `sitemap.xml`, in the repo root.
- `make_groups.py` builds temple groups from `groups.json` (e.g. the Koh Ker Linga Group): one `group-{slug}.html` page with a small card per temple, and a "← group / next →" bar on each member page. Run it after `make.py`. A temple joins a group with `"group": "<group slug>"` in `new_temples.json`.
- `update_home.py` rebuilds the homepage "New Temples · ប្រាសាទថ្មី" row in `index.html` (between `<!--NEWCARDS-->` and `<!--/NEWCARDS-->`) and updates the temple count.
- `new_temples.json` lists the new temples, oldest first. Each entry has `slug`, `name`, `km` (Khmer name), `sub`, `h` (history HTML in English then Khmer) and `i` (image file names; the first is the cover).
- `temples.json` and `extra.json` hold the original 79 temples plus Bakong and Banteay Srei. Don't edit them unless asked.
- `angkorlens-book3-new-temples.md` is the Book 3 list: a table row and a notes section for each new temple.
- 50 new temples = one book (owner decided 2026-12-01). New temples 1–50 are Book 3; 51–100 go in `angkorlens-book4-new-temples.md` (Book 4). Book 5 starts at new temple 101 and has no limit: every later temple also goes in Book 5 (owner decided 2026-12-05). `update_home.py` makes one homepage row per book, newest book on top.


## Photos are served from Cloudflare R2 (since 2026-12-06)
- Every page loads its images from `https://angkorlens-photos.samnangloy01.workers.dev/<file>` (photos.angkorlens.com is the same Worker, but some image-resizer servers could not resolve it yet in Dec 2026, so pages keep the workers.dev address) (bucket `angkorlens-photos`, Worker `angkorlens-photos`, also reachable at https://angkorlens-photos.samnangloy01.workers.dev, owner's Cloudflare account). The generators (`make.py`, `make_groups.py`, `update_home.py`, `promo.html`) already write this address.
- Download links add `?dl=1`; the Worker then sends the file as `AngkorLens-<file>`.
- New photos must be in R2 too. After they are on www.angkorlens.com, copy them from the workers.dev page with:
  `fetch('/_copy',{method:'POST',headers:{'x-key':'<key>','content-type':'application/json'},body:JSON.stringify([...file names])})`
  (the key is in the Worker code). It answers each file's size; compare it with the local file.
- The photos are still also in the GitHub repo. Do not delete them from GitHub unless the owner asks. `make.py` uses the -t.jpg thumbnail only if it is in the repo.

## Steps for each new temple
1. Clone the repo: `git clone https://github.com/samnangloy01-ai/angkorlen`.
2. Prepare the photos with Python PIL: apply `ImageOps.exif_transpose`, then save
   `sf-{key}-{n}.jpg` (longest side 1600–2000 px, quality 90) and `sf-{key}-{n}-t.jpg` (600 px, quality 85) in the repo root.
   - If photos look the same, crop one to a closer zoom.
   - NEVER change the colours (no colour, saturation, contrast or "green" edits). The owner sells these photos: they must look exactly like his originals. Only resize, rotate (exif) and crop.
   - Pick a good main view of the temple as the cover, image 1.
   - HEIC files can't be opened here, so ask him for JPG.
3. Research the history. Write `h` in English and then Khmer, using `<br><br>` between paragraphs and `<strong>` for the heading line.
4. Append the entry to `tools/new_temples.json`.
5. Run `python3 tools/make.py`, then `python3 tools/make_groups.py`, then `python3 tools/update_home.py`. On the homepage a group shows as ONE card (with a "4 temples" badge); the counts still count every temple.
6. Add a row and a notes section to `tools/angkorlens-book3-new-temples.md`.
7. Upload the changed files to GitHub. The site is GitHub Pages and updates about 15 minutes after the commit.
   - Upload page: github.com/samnangloy01-ai/angkorlen/upload/main (use `/upload/main/tools` for the tools files).
   - Keep each batch under 10 MB.
   - The files are: index.html, sitemap.xml, temples.html, temple-{slug}.html, group-{slug}.html (if a group changed), every other changed temple-*.html (their "More temples" links change), the sf-{key}-* images, and tools/new_temples.json plus the Book 3 file.
8. Send him the Book 3 file and reply in Khmer with the sources.

## Rules
- Booking contacts are WhatsApp +85593496561 and Telegram @samnang676. Leave them as they are.
- Stripe payments wait for his work permit.
- Clicking a photo on a temple page opens the payment popup. Keep this as it is.
- Don't change the SF strip style or any section he didn't ask about.
