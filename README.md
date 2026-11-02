# St. John A.M.E. Church — Living Heritage & Official Film (Edition 7 — Video Playback Resilience)

This website preserves the approved St. John homepage, authentic church photograph, official A.M.E. crest, visitor information and faith doctrine pages. It adds a tasteful, play-in-page documentary section on the homepage and the What We Believe page.

## Files
- `index.html`: Homepage, now including **The courage to worship. The freedom to belong.** with an embedded YouTube documentary and separate Watch on YouTube option.
- `what-we-believe.html`: Doctrine, denomination history, St. John's distinct timeline and matching film feature.
- `assets/`: Locally bundled church imagery and AME crest. The documentary streams from YouTube when a visitor clicks Play. Internet access is required for film playback.

## Primary source and film
Official A.M.E. Church history: https://www.ame-church.com/our-church/our-history/#video
Embedded video: **Bishop Richard Allen: Apostle of Freedom**, YouTube ID `6SPuu7urlfM`. Its YouTube link was identified directly on the official denomination's history page. Embed: https://www.youtube-nocookie.com/embed/6SPuu7urlfM ; Watch on YouTube: https://www.youtube.com/watch?v=6SPuu7urlfM

## Behavior
- The poster doesn't contact YouTube until the visitor clicks Play. Then a same-page iframe loads the documentary.
- There is always a separate **Watch on YouTube** link that opens a new tab.
- Responsive player aspect ratio is 16:9; no autoplay until the visitor clicks Play. If a network or browser restricts the iframe, visitors can use the external YouTube link.
- The site's internal links to St. John remain distinct from denominational doctrine and history links, which point only to the official A.M.E. Church site. The YouTube link is exclusively for the documentary the user specifically requested.
- The portrait of the Morris family remains a digitally staged concept requiring approval prior to publication.

## Publication instructions
Keep `index.html`, `what-we-believe.html`, and the `assets/` folder together on the same host. The two standalone single-file previews in the enclosing download have their images embedded for ease of review; they still load the documentary from YouTube on click.

## Local-history accuracy and editorial note
- The **1898** timeline entry is intentionally limited to **“St. John A.M.E. Church begins in Indianapolis.”** It does not call Mrs. Carrie Hall or Mrs. Caroline Lee pastors, ministers, or founding leadership.
- The church's public history credits Mrs. Carrie Hall and Mrs. Caroline Lee with **organizing the congregation** in 1898; the homepage mentions them separately in its narrative. Source: https://www.stjohnameindy.org/about-our-pastor/about-our-church
- A Sunday-school-origin detail has been raised in congregation recollections but is not confirmed in the public church history. Confirm that detail against local archives before publishing it as settled fact.
- The denomination's history and film are sourced to https://www.ame-church.com/our-church/our-history/#video . The documentary plays in-page with a YouTube viewing alternative.


## Video preview fix (Edition 7)
The previous iframe was loaded from `youtube-nocookie.com` on click. A restricted HTML preview may block third-party frames (CSP `frame-src`) or suppress the HTTP referrer required by YouTube. This does not prove the video owner has prohibited embedding. The official AME Church site links the documentary and the YouTube watch URL remains valid.

The new implementation uses the standard YouTube embed origin (`https://www.youtube.com/embed/6SPuu7urlfM`) and preserves `referrerpolicy="strict-origin-when-cross-origin"`. It works on click (no autoplay on page load). It detects if the page is opened from `file://` or inside another frame. In these potentially restricted previews it shows a graceful, accessible explanation with an immediate YouTube viewing button and an optional **Try in-page playback** choice; it does not force a blocked iframe onto the page. On a top-level hosted HTTPS page it attempts the embedded player directly, with a clearly accessible YouTube fallback even if playback fails.

When publishing, use a normal HTTPS website origin. If the host defines a Content Security Policy, include `frame-src https://www.youtube.com https://www.youtube-nocookie.com;` (together with any existing frame-src hosts). Do not remove or weaken the site's other CSP policies. YouTube requires an HTTP referrer; the iframe is configured with `strict-origin-when-cross-origin` but a host's `Referrer-Policy: no-referrer` or privacy restrictions can still block it. A page embedded within a CMS editor's own preview may be subject to the editor's CSP, outside St. John's code. 

**Testing limitation:** local tests verify the HTML, buttons, preview-state fallback, and generated iframe URL. They cannot prove YouTube streams inside a third-party preview or on the eventual publishing host. Validate the published HTTPS page in an ordinary top-level browser tab.


## Edition 8: Test **embedded** YouTube playback locally (Mac or Windows)

**Why double-clicking fails:** An HTML document opened via `file://` generally sends no HTTP `Referer` with its embedded YouTube request. YouTube's IFrame Player reports this as **Error 153**. This is not evidence that the video owner disabled embedding. A blocked CMS preview can fail for a different reason: `Content-Security-Policy` or nested sandbox restrictions.

**Mac (recommended)**
1. Unzip the package and open the `st_john_ame_website` folder.
2. Double-click `Start Local Preview.command`. If macOS blocks an unsigned script, open Terminal in this folder and run `python3 preview_site.py` instead. Do not bypass macOS security prompts for an untrusted download.
3. Your browser opens a local address beginning with `http://127.0.0.1:.../index.html`. If it begins with `file://`, the browser is not using the local server.
4. Scroll to **The courage to worship. The freedom to belong.**, click Play, and the documentary player should attempt to load in the same section.
5. Return to Terminal and press **Control+C** to stop the local server.

**Windows**
Run `Start Local Preview.bat` inside `st_john_ame_website` (requires Python 3) or use a local server such as VS Code Live Server. The server binds to `127.0.0.1` only and does not publish the site.

**Alternative for either system**
Open a terminal inside `st_john_ame_website` and run:

```
python3 -m http.server 8000 --bind 127.0.0.1
```

Then open `http://127.0.0.1:8000/index.html`. On Windows use `py -3 -m http.server 8000 --bind 127.0.0.1`.

**Production:** Host normally at HTTPS; use the YouTube `https://www.youtube.com/embed/6SPuu7urlfM` iframe and `referrerpolicy="strict-origin-when-cross-origin"`. If the CMS sends `Referrer-Policy: no-referrer` or `same-origin`, update it on the hosting side to permit an HTTPS origin to be sent to YouTube. If CSP restricts frames, allow `https://www.youtube.com` in `frame-src`. Keep `Watch on YouTube` as an accessible fallback. A browser extension, regional restriction, or YouTube configuration can still prevent play. **Testing local HTML, its iframe URL, and header generation cannot certify third-party YouTube streaming; test on the actual HTTPS hosting domain before publishing.**
