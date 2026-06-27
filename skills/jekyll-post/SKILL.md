---
name: jekyll-post
description: Jekyll posts with front matter, drafts/posts workflow, build checks, and reproducible publication.
---

# Jekyll Post

## Activate When

- A task requires a blog post, draft, front matter, categories, tags, or site
  build.
- A draft must move from `_drafts` to `_posts`.

## Do Not Use For

- Institutional memos, academic papers, or unrelated code work.

## Protocol

- Prepare minimal front matter: `layout`, `title`, `date`, `categories`,
  `tags`, `description`, `author`, `lang`, `ref`, `permalink`, and comments or
  table-of-contents settings if the site uses them.
- Keep claims dated and traceable.
- Build the site before publishing.
- Commit only the files that belong to the post.
