# NSDF Website

The website for the [National Science Data Fabric (NSDF)](https://nationalsciencedatafabric.org), built with Jekyll and hosted on GitHub Pages.

## Prerequisites

- [Ruby](https://www.ruby-lang.org/)

## Run locally

```bash
gem install bundler
bundle
bundle exec jekyll serve
```

And open `http://127.0.0.1:4000` or `http://localhost:4000`.

## Project Structure

- `index.html`, `about/`, `news/`, `technology/`, `community/`, etc. — site pages
- `assets/` — images, logos, and static assets
- `astro/` — compiled CSS
- `Gemfile` — Jekyll dependencies

## Social previews (LinkedIn, Slack, etc.)

A shared link shows the page's `title`, `description` and the picture in `og_image:`.

- **Use your own picture:** add `og_image: /assets/...` to the post (best size: 1200×627).
- **Or let the script make one:** leave `og_image:` out and run

  ```bash
  python3 scripts/social_previews.py
  ```

  It adds a generated picture to every post without `og_image:`, then shows all previews at
  `http://localhost:4001`. Commit the changed files.

After deploying, use a card's *Post Inspector* link to refresh LinkedIn's copy.
