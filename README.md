# Welcome to emuStudio website!

[![Website version](https://img.shields.io/github/v/release/emustudio/emustudio.github.io?label=website%20version)](https://github.com/emustudio/emustudio.github.io/releases/latest)
[![](https://img.shields.io/static/v1?label=Sponsor&message=%E2%9D%A4&logo=GitHub&color=%23fe8e86)](https://github.com/sponsors/vbmacher)
[![License: Apache 2.0](https://img.shields.io/badge/license-Apache%20License%202.0-blue)](https://www.apache.org/licenses/LICENSE-2.0)

The website is built using GitHub Pages with the [Jekyll](https://jekyllrb.com/) static-site generator.
The project is organized as **three separate Jekyll sites** that are combined at build time:

| Site | Source | Theme |
|---|---|---|
| Root website | Repository root | Custom (scotch-io) |
| User documentation | `_documentation/user/` | [just-the-docs](https://github.com/pmarsceill/just-the-docs) |
| Developer documentation | `_documentation/developer/` | [just-the-docs](https://github.com/pmarsceill/just-the-docs) |

The build generates both documentation sites under `documentation/` and copies them into `_site/` with the root website.

## Branches and publishing

- `develop` is the default branch and holds unreleased website and documentation changes. Open feature and documentation pull requests against `develop`.
- `main` holds the published website. GitHub Pages builds the root site from `main` and serves the generated guides committed under `documentation/`. [Live site](https://www.emustudio.net/)

Both branches are protected from deletion.

## License

The website is released under [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). The website uses Jekyll
templates which might be released under different licenses:

- [just-the-docs](https://github.com/pmarsceill/just-the-docs) ([MIT License][mit-license])
- [scotch-io](https://github.com/scotch-io/scotch-io.github.io)

[mit-license]: https://opensource.org/licenses/MIT

## Prerequisites

Install Ruby and Bundler (`gem install bundler`). From the repository root, install the site's dependencies.

```bash
bundle install
```

The documentation build installs each guide's dependencies from its own `Gemfile`.

## Rake tasks

The project uses a `Rakefile` as the single entry-point for all build and quality-assurance tasks.
List every available task with:

```bash
bundle exec rake -T
```

| Task | Description |
|---|---|
| `rake build` | **Full production build** — lint → clean → build docs → build site → post-build lint |
| `rake build:api` | Regenerate the bundled emuLib Javadoc from the sibling checkout; requires its build JDK |
| `rake build:context_catalog` | Regenerate the developer context catalog from an installed emuStudio distribution |
| `rake build:docs` | Build the user & developer documentation sub-sites |
| `rake build:site` | Build the root Jekyll site |
| `rake lint` | Run all **pre-build** lint checks |
| `rake lint:post_build` | Run all **post-build** lint checks |
| `rake lint:target_blank` | Verify reference-style links have `{:target="_blank"}` |
| `rake lint:link_spaces` | Detect accidental spaces before `{:target="_blank"}` |
| `rake lint:baseurl_slash` | Ensure `site.baseurl` usage is followed by `/` |
| `rake lint:imagepath` | Detect unreplaced `{imagepath}` in generated HTML |
| `rake lint:rendered_fragments` | Check internal fragment links in the built site, including template links |
| `rake lint:broken_links` | Detect broken internal markdown links (files that don't exist) |
| `rake lint:prose` | Check user and developer documentation prose with Vale |
| `rake clean` | Delete generated sites and Jekyll caches |
| `rake serve` | Build both guides, then serve the website with live reload at http://localhost:4000/ |

### Quick start

```bash
# Full production build (lint + build + validate)
bundle exec rake build

# Development: build the guides and start the local server
bundle exec rake serve

# Run just the lint checks (no build)
bundle exec rake lint
```

While the server runs, rebuild the guides with `bundle exec rake build:docs` after editing files under
`_documentation/`. The root server watches the rendered copies under `documentation/`.

When bundled plugin context descriptors change, run `:application:installDist` in the emuStudio checkout, then
regenerate the tracked catalog data with Python 3.11 or later. Pass the distribution directory when it differs from
the default sibling Gradle installation.

```bash
bundle exec rake 'build:context_catalog[../emuStudio/application/build/install/emuStudio]'
bundle exec rake build:docs
```

### Lint documentation prose

[Install Vale](https://docs.vale.sh/topics/installation) and make sure `vale` is on your `PATH`.
The prose task loads the rules and vocabulary from `.vale/` and reports all findings.
Run it from the repository root.

```bash
bundle exec rake lint:prose
bundle exec rake 'lint:prose[user]'
bundle exec rake 'lint:prose[developer]'
```

GitHub Actions runs `bundle exec rake lint` and Vale when a pull request opens and whenever commits are pushed to it.
The Vale job reports all findings and fails on errors except for computer guide structure violations already present in the base revision.

## Tools

- Logo: MetaPost
- Screenshot editing (markup): [Shutter][shutter]
- Animated gif:
    - [peek][peek]: for bitmap gifs
    - [asciinema][asciinema], [agg][agg]: for terminal gifs
      - `./agg --theme asciinema reverse.cast reverse.gif`
- Thumbnails: imagemagick

[peek]: https://github.com/phw/peek 
[asciinema]: https://github.com/asciinema/asciinema
[agg]: https://github.com/asciinema/agg
[shutter]: https://shutter-project.org/
