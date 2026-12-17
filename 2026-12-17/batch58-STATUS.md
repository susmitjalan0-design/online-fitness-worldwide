Batch 58 (17 Dec 2026 IST) - STAGED, NOT PUSHED (blocked on cover image; no image-generation tool in the executor run)
Post: "Power training for women over 60: the evidence" slug power-training-for-women-over-60, 7 langs, 8 sources (PubMed abstracts verified, see abs.txt; WHO wording + WHO FAQ reused from verified walking / resistance-band posts).
Duplicate check: no existing post on power/high-velocity training (best-strength-exercises-for-over-60s cites Balachandran 2022 in one line only) -> primary topic used, caregiver fallback not needed.
Base: origin/grokbot/blog-on-latest 8cbfa84. Design check: live branches daily-backup, grokbot/blog-on-latest, grokbot/seo-theme-blog, main; newest zip commit on any = ba352fb (27 Oct 2026 23:46 IST); template unchanged.
Local verify with throwaway placeholder cover: OK 456 pages, 499 sitemap URLs. Placeholder removed (b64 + overlay jpgs). ebooks map: null (setdefault, same as batch 57).
To finish:
 1. Generate a 16:9 photoreal marketing image (no text/logos), style like /workspace/blog-covers/walking-for-women-over-50.jpg:
    "Photorealistic marketing photo: a smiling woman in her sixties with short grey hair rising quickly from a wooden chair in a bright,
     airy living room, mid-movement with arms swinging forward for momentum, wearing comfortable athletic clothes with a logo-blue
     (#1f4fd8-ish) top, soft natural window light, shallow depth of field, no text, no logos."
    (covers.json alt text already describes this scene.)
 2. bash /workspace/batch58/finish-cover.sh <image>   (writes /workspace/blog-covers originals + tools/blog/covers/*.b64, rebuilds, verifies; log /tmp/b58-build.log)
 3. Push the 22 files in /workspace/batch58/files.txt (<=4 per call, 6 calls) to grokbot/blog-on-latest via user-GitHub-xai push_files,
    message pattern "Blog batch 58 (n/6): Power training for women over 60: the evidence — <part>".
