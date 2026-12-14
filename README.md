# Juanga Ruiz

Personal cybersecurity blog for [juanga333.github.io](https://juanga333.github.io), built with Jekyll and the [Chirpy theme](https://github.com/cotes2020/jekyll-theme-chirpy). GitHub Actions builds and deploys the site to GitHub Pages whenever `main` is updated.

## Minimum publishing workflow

```console
python tools/new_post.py "Article Title"

# Write the article and add images

git add .
git commit -m "Publish article"
git push
```

## Repository structure

```text
_posts/                         Published Markdown articles
_drafts/                        Unpublished articles and the formatting example
_tabs/                          Sidebar pages, including About
assets/img/posts/<article>/     Article images
templates/post.md               Reusable article template
tools/new_post.py               Optional article generator
_config.yml                     Site identity and Chirpy configuration
.github/workflows/              GitHub Pages deployment
```

Categories, tags, archives, search, feeds, sitemap, table of contents, reading time, code-copy controls, syntax highlighting, Mermaid, and math rendering are supplied by Chirpy.

## Local development

The recommended Windows setup is VS Code, Docker Desktop, and the Dev Containers extension. Open this repository in its included development container, wait for setup to finish, then run:

```console
bundle exec jekyll serve --livereload
```

Open <http://127.0.0.1:4000>. To include drafts:

```console
bundle exec jekyll serve --livereload --drafts
```

For native development, install Ruby 3.4, Bundler, Git, and the platform prerequisites from the [Jekyll installation guide](https://jekyllrb.com/docs/installation/). Then run:

```console
bundle install
bundle exec jekyll serve --livereload
```

A production-equivalent build and link check can be run with:

```console
JEKYLL_ENV=production bundle exec jekyll build
bundle exec htmlproofer _site --disable-external
```

In PowerShell, set the environment variable separately:

```powershell
$env:JEKYLL_ENV = "production"
bundle exec jekyll build
Remove-Item Env:JEKYLL_ENV
```

Generated files in `_site/`, `.jekyll-cache/`, and local dependency directories are ignored by Git.

## Create an article

### With the helper

Python 3.9 or newer is recommended. The helper uses only the standard library.

```console
python tools/new_post.py "My Journey to OSCE3"
```

It creates:

```text
_posts/YYYY-MM-DD-my-journey-to-osce3.md
assets/img/posts/my-journey-to-osce3/
```

It uses the Europe/Madrid date and UTC offset when time-zone data is available, refuses to overwrite an existing article or image directory, and prints both created paths.

Create an unpublished draft instead:

```console
python tools/new_post.py --draft "Article Title"
```

### Manually

Copy `templates/post.md` to `_posts/YYYY-MM-DD-article-title.md`, replace its placeholders, and edit the front matter. The filename date controls ordering when publication dates are otherwise equal. A minimal article starts with:

```yaml
---
title: "Article Title"
date: 2026-12-14 12:00:00 +0100
categories: [Web Security]
tags: [authentication, testing]
description: "A concise summary for search results and social metadata."
toc: true
---
```

Use only categories and tags that describe the article; Chirpy generates their pages automatically. Suitable top-level categories include Web Security, Active Directory, Exploit Development, Vulnerability Research, Red Teaming, Tool Development, Digital Forensics, Certifications, and Miscellaneous.

## Drafts and publication

Files in `_drafts/` are excluded from normal and production builds. Preview them with:

```console
bundle exec jekyll serve --drafts
```

The unpublished `_drafts/example-article.md` demonstrates headings, links, tables, code, prompts, local images, Mermaid, math, descriptions, featured images, and a table of contents.

To publish a draft, add a date if needed and move it to the dated post path:

```console
git mv _drafts/article-title.md _posts/YYYY-MM-DD-article-title.md
```

Then commit and push it.

## Images and featured images

Store article media under `assets/img/posts/<article-slug>/` and use root-relative paths:

```markdown
![Request flow](/assets/img/posts/article-title/request-flow.png)
_Optional image caption._
```

Configure the social and article preview image in front matter:

```yaml
image:
  path: /assets/img/posts/article-title/featured.png
  alt: A concise description of the image
```

Remove the `image` block until the referenced file exists; broken asset paths fail validation.

## Technical content

Use fenced code blocks with a language identifier for highlighting and copy controls:

````markdown
```python
print("Hello")
```
````

Set `mermaid: true` or `math: true` in an article's front matter when using those features. Set `toc: false` only when an article does not benefit from a table of contents. Chirpy's [writing guide](https://chirpy.cotes.page/posts/write-a-new-post/) documents prompts, media, and other supported front matter.

## Personalization

Edit `_config.yml` to update the title, tagline, description, GitHub username, author name, theme preference, and site URL. Edit `_tabs/about.md` for the biography and `_data/contact.yml` for sidebar links. Do not add an email or social account unless it is intended to be public.

No avatar is currently configured. To add one, place a square image at `assets/img/avatar.webp` and set:

```yaml
avatar: /assets/img/avatar.webp
```

To replace the theme favicon, add the complete favicon set under `assets/img/favicons/`, following Chirpy's [favicon guide](https://chirpy.cotes.page/posts/customize-the-favicon/). Files at that path override the theme defaults.

## Updating Chirpy

The compatible theme series is declared in `Gemfile`. Review the [Chirpy releases](https://github.com/cotes2020/jekyll-theme-chirpy/releases) and starter changes before updating, then change the version constraint if necessary and run:

```console
bundle update jekyll-theme-chirpy
bundle exec jekyll build
bundle exec htmlproofer _site --disable-external
```

`Gemfile.lock` is intentionally ignored by the official starter. Commit any configuration or starter-file changes required by the release.

## Deployment

`.github/workflows/pages-deploy.yml` runs on pushes to `main`. It installs Ruby dependencies, creates a production build, runs HTMLProofer, uploads the Pages artifact, and deploys it. The repository must use **Settings > Pages > Build and deployment > Source: GitHub Actions**.

If deployment fails:

1. Open the repository's **Actions** tab and read the first failed step.
2. Reproduce build failures locally with `JEKYLL_ENV=production bundle exec jekyll build`.
3. Run HTMLProofer and fix the reported internal link or asset path.
4. Confirm `_config.yml` has `url: "https://juanga333.github.io"` and an empty `baseurl`.
5. Confirm GitHub Pages is sourced from GitHub Actions and workflow permissions allow Pages deployment.
6. Re-run the failed workflow after committing the fix.

The production URL is <https://juanga333.github.io>.
