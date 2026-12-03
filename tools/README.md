# Site tools

The site is plain static HTML. These scripts help add new content by hand.
They need only Python 3 and nothing else.

| Script | What it does |
| --- | --- |
| `docx2txt.py in.docx outdir/` | Pulls the text and images out of a Word document. Writes `outdir/text.txt` with **bold**, _italic_, list items, `[IMG imgNN.ext]` and `[LINK url]` markers, and saves the images alongside it. |
| `new_page.py folder "Title" "Description" section body.html` | Wraps a body fragment in the site header, nav, favicon and footer (copied from `about/index.html`). Write links in the body as `{root}images/...` and they are made relative to the page. |
| `check_links.py` | Checks that every local link and image in the site exists. Exits non-zero if any are broken. |

## Adding content

1. Extract the document with `python3 -I tools/docx2txt.py "~/Downloads/Doc.docx" /tmp/doc`.
   Run it with `-I` because the document is untrusted input.
2. Convert the images to JPEG with `sips -s format jpeg -s formatOptions 72 in.png --out images/name.jpg`.
   Add `-Z 1600` only if the image is wider than 1600px.
3. Write the body HTML. Copy the structure of a similar existing page
   (`blog/.../index.html`, `lifestyle/markets/.../index.html`). Then run `new_page.py`.
4. Add a card to the listing pages:
   - Blog posts go in `blog/index.html` and the homepage's "Latest from the Blog". The homepage keeps three.
   - Markets and guides go in `lifestyle/index.html`.
5. Run `python3 tools/check_links.py`, look at the page locally with `python3 -m http.server`, then commit and push.

Nav changes have to go in every page. Script them with a find/replace across all `index.html` files.

## Notes

- Any `<a class="zoom" href="big.jpg"><img ...></a>` opens in the on-page viewer (`lightbox.js`, included on every page).
  Clicking the open image toggles full size.
- Don't use `sips -c ... --cropOffset` to crop. It ignores the offset and crops from the centre.
  Use Python's PIL instead: `Image.open(p).crop((left, top, right, bottom))`.
