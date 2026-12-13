# ultrasounder.github.io

Source for **https://ultrasounder.github.io**: Ananth Vankipuram's engineering portfolio, plus the essays on modernity. GitHub Pages builds it with Jekyll every time `main` changes.

The site is organized around two areas: hardware validation, signal integrity and memory reliability (`/hardware/`), and AI for hardware (`/ai/`). Case studies, projects and notes are Markdown files; your name, links and work history live in `_data/`.

---

## Site map

| URL | Source file | What it is |
| --- | --- | --- |
| `/` | `index.html` | Home: hero, the two tracks, selected work, projects, now, experience |
| `/hardware/` | `hardware/index.html` | Hardware validation, SI/PI and RAS: what I do, by the numbers, case studies |
| `/ai/` | `ai/index.html` | AI for hardware: how I build agents, projects, case studies |
| `/work/` | `work/index.html` | All case studies |
| `/work/<name>/` | `_work/<name>.md` | One case study |
| `/projects/` | `projects/index.html` | All open-source projects |
| `/projects/<name>/` | `_projects/<name>.md` | One project page |
| `/notes/` | `notes/index.html` | Published notes (`_posts/`) and note series (`_data/series.yml`) |
| `/resume/` | `resume/index.html` | HTML resume built from `_data/`, printable, with PDF buttons |
| `/about/` | `about/index.html` | Bio, photo, outside engineering, contact |
| `/modernity/` | `modernity/index.html` | Modernity landing page; lists every essay in `_essays/` automatically |
| `/modernity/<slug>/` | `_essays/YYYY-MM-DD-<slug>.md` | One essay |
| `/blog/2026-09-19-rationality-and-the-machine.html` | `_essays/2026-09-19-rationality-and-the-machine.md` | The first essay (original URL kept with `permalink:`) |
| `/engineering/` | `engineering/index.html` | Redirect to `/notes/` (old URL kept alive) |
| `/blog/` | `blog/index.html` | Redirect to `/modernity/` |
| `/feed.xml`, `/modernity/feed.xml`, `/sitemap.xml` | generated | Feeds for notes and essays, and the sitemap (Jekyll plugins) |

## Where to change things

| To change | Edit this file |
| --- | --- |
| Name, headline, location, LinkedIn, email, resume PDF, "Now" list | `_data/profile.yml` |
| Work history (home timeline and `/resume/`) | `_data/experience.yml` |
| Skills (`/resume/` and track pages) | `_data/skills.yml` |
| The two area cards on the home page | `_data/tracks.yml` |
| Top navigation | `_data/nav.yml` |
| A case study | `_work/<name>.md` |
| A project | `_projects/<name>.md` |
| A note | `_posts/YYYY-MM-DD-<name>.md` (published) or `_drafts/<name>.md` (not published) |
| A Modernity essay | `_essays/YYYY-MM-DD-<name>.md` |
| The Modernity look | `_layouts/modernity-essay.html` (essays) and `modernity/index.html` (landing page) |
| The HLS series list on `/notes/` | `_data/series.yml` |
| Colors, fonts, spacing | `assets/css/site.css` (tokens at the top) |
| The eye diagram in the hero | `scripts/make_eye_svg.py`, then run it (it rewrites `_includes/eye.svg`) |
| Page templates | `_layouts/` and `_includes/` |

---

## 1. One-time: check the GitHub Pages setting

1. Open https://github.com/ultrasounder/ultrasounder.github.io/settings/pages
2. Under **Build and deployment**, confirm **Source** is **Deploy from a branch**, **Branch** is `main`, folder `/ (root)`.
3. Make sure there is no file named `.nojekyll` in the repository root (it would switch Jekyll off).

## 2. One-time: set up local preview

VS Code's Live Server can't render Jekyll templates, so preview with Jekyll itself. Use Ruby 3.3.

**macOS** (Terminal):

```bash
brew install chruby ruby-install
ruby-install ruby 3.3
echo 'source $(brew --prefix)/opt/chruby/share/chruby/chruby.sh' >> ~/.zshrc
echo 'source $(brew --prefix)/opt/chruby/share/chruby/auto.sh' >> ~/.zshrc
echo 'chruby ruby-3.3' >> ~/.zshrc
source ~/.zshrc
gem install bundler
```

**Ubuntu**:

```bash
sudo apt update && sudo apt install -y ruby-full build-essential zlib1g-dev
echo 'export GEM_HOME="$HOME/gems"' >> ~/.bashrc
echo 'export PATH="$HOME/gems/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
gem install bundler
```

Then, in both cases, from the folder where you cloned this repository:

```bash
bundle install          # first time only; installs the same gems GitHub Pages uses
```

## 3. Preview

From the repository folder:

```bash
bundle exec jekyll serve --livereload
```

Open http://127.0.0.1:4000. Pages reload when you save. Stop with Ctrl+C.

- Add `--drafts` to include notes from `_drafts/`.
- Amber **TODO** boxes appear only in this preview. The live site never shows them.
- `_config.yml` is not live-reloaded: stop and restart after editing it.

## 4. Add a case study

1. Copy `extras/templates/case-study.md` to `_work/<short-name>.md`. Use lowercase and hyphens; the file name becomes the URL (`/work/<short-name>/`).
2. Fill in the front matter (the block between the `---` lines). Set `order` for its position, `featured: true` to show it on the home page (keep about four featured), and `tracks: [hardware]`, `[ai]` or `[hardware, ai]` for the area pages it appears on.
3. Write the body in Markdown under the `##` headings.
4. To link it from its job on `/resume/`, add `<short-name>` to that job's `work:` list in `_data/experience.yml`.
5. Preview (step 3), then go through `PUBLISHING-CHECKLIST.md`.

## 5. Add a project

1. Copy `extras/templates/project.md` to `_projects/<repo-name>.md`.
2. Fill in `status` (`Stable`, `In progress`, `Lab notebook` or `Draft`), `repo`, `order`, `tracks` and `summary`. `metric` is the one highlighted result.
3. Every file in `_projects/` shows up on `/projects/` and the home page. `margindump` is left out until it has code.

## 6. Publish a note

1. Write it in `_drafts/<name>.md` (eleven outlines are already there, including the HLS series).
2. When it's ready, move it to `_posts/` and add the publish date to the file name:
   `git mv _drafts/<name>.md _posts/2027-01-15-<name>.md`
3. It appears at `/notes/<name>/` and in the RSS feed.
4. For an HLS-series note, also set its `url:` (for example `/notes/hls-01-starter-design-energy/`) and `status: published` in `_data/series.yml`.

## 7. Publish a Modernity essay

1. Copy `extras/templates/essay.md` to `_essays/YYYY-MM-DD-<short-title>.md`, using today's date (future-dated files may not publish).
2. Fill in the front matter: `title`, `summary` (for the list), `dek` (under the title), `thinkers` and `themes`; delete `reading` if you don't need it.
3. Write the essay below the second `---` in Markdown: `##` for section headings, `>` for pull quotes, `*italics*`.
4. Commit to `main`. About a minute later it is at `/modernity/<short-title>/`, at the top of `/modernity/`, and in `/modernity/feed.xml`. It never appears on `/notes/`.
5. From your phone: on github.com open the `_essays` folder, tap **Add file → Create new file**, name it, paste, and **Commit changes**.

## 8. Add your resume PDFs

1. Export one general version **without your phone number**. Keep role-specific versions off the public site and send them directly.
2. Save it as `assets/pdf/Ananth_Vankipuram_Resume.pdf` (the path in `_data/profile.yml` under `resumes:`).
3. The download button appears by itself on `/resume/` once the file exists.
4. `/resume/` also prints cleanly (browser Print → Save as PDF) if you want a PDF built from the site.

## 9. Fill in the TODOs

List them:

```bash
grep -rn "TODO" _data/profile.yml; grep -rn "todo.html" _work _projects about index.html
```

Start with `_data/profile.yml` (LinkedIn, email), then the three Cisco case studies featured on the home page: the Gen4 link, the DDR5 gate, the TX-preset DoE.

## 10. Publish

```bash
git add -A
git commit -m "Describe the change"
git push origin main
```

GitHub Pages rebuilds in about a minute. Watch it at https://github.com/ultrasounder/ultrasounder.github.io/actions, then check the live page on your phone.

For larger changes, push a branch and open a pull request instead: the **Check site build** workflow (`.github/workflows/check-build.yml`) builds the site with GitHub's Pages image and fails the check if a template is broken. Merge when it passes.

## 11. Undo a bad publish

```bash
git log --oneline -5          # find the commit to undo
git revert <commit-sha>       # creates a new commit that reverses it
git push origin main
```

---

## Notes on this setup

- **Jekyll 3.10 via the `github-pages` gem.** Only GitHub's whitelisted plugins work on Pages; this site uses `jekyll-feed`, `jekyll-seo-tag` and `jekyll-sitemap`.
- **Fonts are self-hosted** in `assets/fonts/` (Newsreader and IBM Plex Mono, SIL Open Font License; license files are next to the fonts). No requests to Google Fonts.
- **Light and dark mode** follow the visitor's system setting.
- **The Modernity pages keep their own look.** Essays are Markdown in `_essays/`, rendered by `_layouts/modernity-essay.html`; the landing page `modernity/index.html` has its own styles and lists the essays automatically. `blog/index.html` only redirects to `/modernity/`.
- **`node_modules/` is no longer committed** (see `.gitignore`). Run `yarn install` if you want the Prettier/ESLint tooling back locally.
- `PUBLISHING-CHECKLIST.md` is the confidentiality and quality pass to run before every push.
- **Hide a case study without deleting it:** add `published: false` to its front matter.
- `extras/github-profile-README.md` is a draft profile README for github.com/ultrasounder, with setup steps at the bottom.
