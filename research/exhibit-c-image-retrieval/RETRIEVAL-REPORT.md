# Exhibit B image retrieval retry — evidence record

Date run: 2026-12-15 14:10 EST (America/Detroit)
Share link ordered: https://www.facebook.com/share/p/1dpuw4Siei/

## Road 1 — facebook-cli connector

- `link-sharing decode-url` on the share link: exit 0.
  Returned `original_url`:
  https://www.facebook.com/groups/1213034315869764/permalink/2650672675439247/
  retrieved_at 2026-12-15T14:10:09.619-05:00.
- `post read --url` on that permalink: exit 0, count 1,
  retrieved_at 2026-12-15T14:10:11.992-05:00.
- `post read --url` on the returned thumbnail_url (below): exit 0,
  same post, retrieved_at 2026-12-15T14:10:13.240-05:00.
- `post read --post-id 2650672675439247`: exit 0, same post,
  retrieved_at 2026-12-15T14:10:14.282-05:00.
- `groups posts --group-id 1213034315869764 --query DUMBASS --limit 5`:
  exit 0; first hit id 2650672675439247, content empty string,
  react_count 193, comment_count 2, same permalink,
  source_record_created_at 2026-12-12T07:08:02.000-05:00.
  No media fields in that record at all.

### Fields present in the post record (whole JSON inspected)

comments (2), created_at (2026-12-12T12:08:02+00:00), media_ocr,
media_type (entgrouppostcontainedphoto), mentions ([]), owner_name
(Anisa), platform, post_created_at (2026-12-12T07:08:02.000-05:00),
post_id (2650672675439247), profile_url (group URL), rank,
shoppability (Incidental), source_app, thumbnail_url, url,
username (Anisa), visibility (public), visibility_verified (true).
Envelope: count, format (social_posts_v1), has_next_page (false),
retrieved_at.

### Media fields present / absent

- PRESENT: `media_type` = entgrouppostcontainedphoto.
- PRESENT: `media_ocr` = "I SEE WHAT THE PROBLEM IS HERE.. ROCE
  I'M TALKING IN ENGLISH, AND YOU'RE LISTENING IN DUMBASS."
  (ROCE is OCR garble; see Road 2 for the lettering as read there.)
- PRESENT: `thumbnail_url` =
  https://www.facebook.com/photo.php?fbid=2343517769821303&set=gm.2650672675439247&type=3
  This is a photo-page URL (fbid 2343517769821303), NOT a direct
  image/CDN file URL. Feeding it back to `post read` returns the
  same post record, still with no direct image URL.
- ABSENT: no direct image URL field, no CDN/media file URL, no
  `media_summary`, no `post_caption`, no `header_text`, no
  attachment/media array, no width/height, no alt text field.

Conclusion Road 1: connector proves a contained photo exists and
gives its fbid, but returns no downloadable image bytes or direct
image URL. Image file NOT retrieved by this road.

## Road 2 — browser public fetch (browser.open, no live browser)

All three URLs returned the same 26-line page record, no Images
footnote, no direct image-file URL:

- https://facebook.com/groups/1213034315869764/permalink/2650672675439247/
- https://www.facebook.com/share/p/1dpuw4Siei/
- https://www.facebook.com/photo.php?fbid=2343517769821303&set=gm.2650672675439247&type=3

Returned facts: Facebook post by Anisa (@anisa.35610),
author profile https://www.facebook.com/anisa.35610,
posted 2026-12-12 04:08:02 (fetch's own clock; connector seats
07:08:02 EST), media type IMAGE, engagement 193 likes / 2 comments,
reactions like 95, love 1, haha 97.

Returned image summary (the artwork seat, entire): a static meme
image, close-up of Skeletor (Masters of the Universe villain)
wearing his purple hood; a photograph of a Skeletor action figure
against an outdoor background with a window and trees. White bold
text with black outline overlaid top and bottom:
top "I SEE WHAT THE PROBLEM IS HERE..",
bottom "I'M TALKING IN ENGLISH, AND YOU'RE LISTENING IN DUMBASS."
No nudity/violence/mature content beyond mild profanity.
No "ROCE" in the lettering as read here — that token is connector
OCR garble only.

Conclusion Road 2: artwork and exact lettering now seated by the
public fetch summary; image FILE still not returned (no Images
footnote, no direct URL), so no bytes to hash.

## Road 3 — web search for the same meme elsewhere

Query: "I SEE WHAT THE PROBLEM IS HERE" Skeletor "LISTENING IN
DUMBASS" meme. No Skeletor version found. The phrase circulates in
other dress (Red Foreman / Imgflip, Office Space Bill Lumbergh /
makeameme, unicorn shirts, decals), with speaking/talking variants.
No source for this Skeletor action-figure image, and no authorship
seat for the meme maker. Anisa is the poster of record; meme
authorship NOT-SEATED. Skeletor is a Masters of the Universe
character (Mattel property) — character ownership seat noted,
no licence claim made.

## Verdict

- Image file bytes: NOT RETRIEVED by any lawful road available to
  this desk (connector: no direct URL; public fetch: summary only,
  no Images footnote; web: no copy of this version found).
  Therefore no SHA256 of the image exists to report.
- Artwork + exact lettering: SEATED via Road 2 (Skeletor action
  figure, purple hood, outdoor/window/trees, white bold black-
  outline top/bottom text as above).
- Lift for the file itself: founder-supplied screenshot or direct
  media/CDN URL, or a live-browser session that can open the photo
  page and save the image — generic subagent has no live browser.
