---
name: daily-tech-blogs-digest
description: Research the latest official NVIDIA, Google, OpenAI, Meta, Apple, and Anthropic posts, write a resilient Traditional Chinese daily digest with reverse-date naming, then commit and push it. Use for the migrated tech-blog cron, manual reruns, or missing digest repair.
---

# Daily Tech Blogs Digest

## Workflow

1. Read `STATE.md`; for a new execution, reset it from
   `references/template/STATE.template.md`. Read `references/cron.md` for
   scheduled-task metadata.
2. Resolve today's `Asia/Taipei` date and calculate
   `SORTKEY = 99999999 - YYYYMMDD`.
3. List the candidates for all seven sources:

   ```bash
   python3 references/scripts/list_recent_posts.py --date YYYY-MM-DD
   ```

   Resolve the script path from this skill's directory. It reads the official
   feeds and listing pages directly, returns every post from the last 7 days,
   and sets `covered` when an earlier digest already links the post. Treat its
   output as the source of truth for what was published. Do not decide that a
   source has no update from a browsed or cached listing page.
   - If a source has `error`, open its official page yourself:
     `https://developer.nvidia.com/blog`, `https://research.google/blog/`,
     `https://developers.googleblog.com/`, `https://openai.com/news/`,
     `https://about.fb.com/news/`,
     `https://machinelearning.apple.com/research`, or
     `https://www.anthropic.com/engineering`. Only if that also fails, mark the
     source `抓取失敗` with a short reason.
   - If a source has `truncated: true`, check its official page for older posts
     that still fall inside the 7-day window.
4. Write each source independently:
   - Select 1-3 noteworthy posts with `covered: false`. Any post in the 7-day
     window qualifies, not only posts from the last day, so posts that an
     earlier run missed are picked up. Prefer technical, research, and product
     posts over customer stories and promotional posts.
   - Open each selected article. Record the title, date, a two- or
     three-sentence Traditional Chinese summary, the direct article URL, and
     one sentence on impact.
   - If every post in the window is already covered, do not summarize them
     again. Write `本週已收錄` and list up to 3 of them as title links with dates.
   - If a source has no post in the window, do not give it a section. Name all
     such sources in one line near the end: `近 7 天無新文章：<sources>`.
5. Add three `今日整體趨勢` bullets and write
   `~/Desktop/daily/tech/SORTKEY-YYYY-MM-DD-Tech-Blogs.md`, creating the parent
   directory if needed.
6. In `~/Desktop/daily`, inspect the diff, run `git add -A`, commit with
   `chore: add tech blogs YYYY-MM-DD` when changes exist, and push. Do not
   create an empty commit.
7. Verify the output path, `git rev-parse --short HEAD`, and
   `git status --short`; update `STATE.md` with per-source status and git
   evidence.

## Rules

- Use canonical article URLs. A homepage may appear only in a source overview,
  never as the link for an individual post.
- If an NVIDIA article URL is unavailable from the listing, search its exact
  title within `developer.nvidia.com/blog`; otherwise mark the URL unconfirmed.
- Do not wrap all sources in one fail-fast script.
- Do not fabricate posts or links.
- Do not report completion before push succeeds. If commit succeeds but push
  fails, report `已 commit、未 push` and the reason.

## Output

Report the output path, commit message and hash or `no changes`, push result,
and any failed sources.
