Batch 56 (15 Dec 2026 IST) - STAGED, NOT PUSHED (blocked on cover image; no image-generation tool in the executor run)
Post: "Walking for women over 50: the evidence" slug walking-for-women-over-50, 7 langs, 8 sources (PubMed-verified).
Base: origin/grokbot/blog-on-latest a5b787c. Design check: newest zip commit on any live branch = ba352fb (27 Oct 2026); template unchanged.
Local verify with a throwaway placeholder cover: OK 442 pages, 485 sitemap URLs. Placeholder removed. ebooks map: null.
To finish:
 1. Generate a 1200x630-ish (16:9 OK) photoreal image, same style as /workspace/blog-covers/nordic-walking-for-women-over-50.jpg (no text/logos):
    "Photorealistic marketing photo: two smiling women, one in her fifties and one in her sixties, walking briskly side by side
     on a sunlit tree-lined park path in the morning, wearing athletic walking clothes, one in a logo-blue (#1f4fd8-ish) jacket,
     natural light, shallow depth of field, no walking poles, no text."
 2. bash /workspace/batch56/finish-cover.sh <image>   (writes /workspace/blog-covers originals + tools/blog/covers/*.b64, rebuilds, verifies)
 3. Push these 21 files (<=4 per call) to grokbot/blog-on-latest via user-GitHub-xai push_files:
    tools/blog/data/posts/walking-for-women-over-50.json, tools/blog/data/order.json, tools/blog/data/ebooks.json, tools/blog/data/covers.json
    tools/blog/covers/walking-for-women-over-50.jpg.b64, tools/blog/covers/walking-for-women-over-50-sm.jpg.b64
    cpanel-overlay/{,ar/,hi/,es/,zh/,ja/,gu/}blog/walking-for-women-over-50/index.html
    cpanel-overlay/{,ar/,hi/,es/,zh/,ja/,gu/}blog/index.html
    cpanel-overlay/personal-trainer-for-fat-loss/index.html, cpanel-overlay/sitemap.xml
