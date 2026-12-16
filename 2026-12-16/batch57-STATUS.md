Batch 57 (16 Dec 2026 IST) - STAGED, NOT PUSHED (blocked on cover image; no image-generation tool in the executor run)
Post: "Resistance band training for women over 60: the evidence" slug resistance-band-training-for-women-over-60, 7 langs, 8 sources (PubMed/PMC-verified abstracts; WHO wording reused from verified walking post).
Base: origin/grokbot/blog-on-latest e6e8753. Design check: newest zip commit on any live branch = ba352fb (27 Oct 2026); template unchanged.
Local verify with throwaway placeholder cover: OK 449 pages, 492 sitemap URLs. Placeholder removed. ebooks map: null.
To finish:
 1. Generate a 16:9 photoreal marketing image (no text/logos), style like /workspace/blog-covers/walking-for-women-over-50.jpg:
    "Photorealistic marketing photo: a smiling woman in her sixties with short grey hair sitting on an exercise mat in a bright,
     airy living room, doing a seated row with a long elastic resistance band looped around her feet, wearing comfortable
     athletic clothes with a logo-blue (#1f4fd8-ish) top, soft natural window light, shallow depth of field, no text, no logos."
    (covers.json alt text already describes exactly this scene.)
 2. bash /workspace/batch57/finish-cover.sh <image>   (writes /workspace/blog-covers originals + tools/blog/covers/*.b64, rebuilds, verifies)
 3. Push the 22 files in /workspace/batch57/files.txt (<=4 per call, 6 calls) to grokbot/blog-on-latest via user-GitHub-xai push_files,
    message pattern "Blog batch 57 (n/6): Resistance band training for women over 60: the evidence — <part>".
PUSHED 16 Dec 2026 IST: e6e8753..8cbfa84 (6 commits, 22 files) on grokbot/blog-on-latest; remote files byte-identical to local; cover b64 decode to valid JPEGs (1200x630, 600x315). main untouched (ba352fb).
