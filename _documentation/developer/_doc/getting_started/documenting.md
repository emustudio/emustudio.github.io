---
layout: default
title: Documenting
nav_order: 3
parent: Getting started
permalink: /getting_started/documenting
---

{% include analytics.html category="developer" %}

# Documenting

The website repository contains separate Jekyll sites for user and developer documentation. Both describe the current
application and plugin APIs. Their source pages are under:

{:.code-example}
```
_documentation
  |
  + developer
  |  + _doc/ ... developer pages ...
  + user
     + _doc/ ... user pages ...
```

Edit the site that matches your audience. Document the current workflow and API directly, with working examples and
exact configuration keys. Keep user instructions about controls and results; put implementation contracts in the
developer guide.

From the website repository root, run:

{:.code-example}
```
bundle exec rake lint
bundle exec rake build
```

The build renders both documentation sites into `documentation/`, builds the root website, and checks the generated
output. The directory `documentation/` is in `.gitignore`, but its files are tracked. To commit their changes, stage them
with `git add -u -- documentation`.

## Update generated content

Two parts of the developer documentation are generated from other repositories. Do not edit them by hand. A normal site
build uses the committed files and does not generate them again.

### emuLib API reference

The reference is in `_documentation/developer/emulib_javadoc/`. Generate it when the public API changes. Use the emuLib
version from `build.gradle` of emuStudio, and JDK 25 to keep the format of the committed files. If emuLib is beside this
repository, run:

{:.code-example}
```sh
bundle exec rake build:api
# Or select another emuLib checkout:
bundle exec rake 'build:api[/path/to/emuLib]'
```

The command runs `sh gradlew javadoc` in emuLib and replaces the directory with the result.

### Context catalog

The [context catalog]({{ site.baseurl }}/plugin_basics/context_catalog) lists contexts which bundled plugins provide and
require. Generate it when a plugin descriptor changes. It needs Python 3 with PyYAML, and an installed emuStudio:

1. In the emuStudio repository, run `./gradlew :application:installDist`.
2. In this repository, run:

   {:.code-example}
   ```sh
   bundle exec rake 'build:context_catalog[../emuStudio/application/build/install/emuStudio]'
   ```

The command writes `_documentation/developer/_data/context_catalog.json`. The page shows the new data after the next build.

## Write and review the guides

Use the [emuStudio glossary](https://github.com/emustudio/emuStudio/blob/develop/GLOSSARY.md) for shared terms.
Use **computer configuration** for the definition of a virtual computer and **computer config file** for the file that
stores it. Use **TOML** when discussing the format or syntax.
Use **application settings** for preferences that apply to emuStudio as a whole and **plugin settings** for one plugin.

Open longer sections with a brief overview. Introduce alternatives together, then cover the same points for each one
in separate paragraphs or sections. Use cross-references and summaries where they help readers follow the explanation.

For procedures, use an action-oriented heading and numbered steps. Explain what happens after an action and how
readers can tell it worked. Use callouts to draw attention to prerequisites, shortcuts, and cautions.

Install [Vale](https://docs.vale.sh/topics/installation) and run `bundle exec rake lint:prose` from the repository root.
Review its suggestions in context. Name what resets and preserve exact control labels such as **Clear I/O** on the
Altair front panel. Keep version labels that identify historical publications.

## User documentation

Organize user documentation by virtual computer, with a directory such as `_documentation/user/_doc/altair8800` and
separate plugin pages such as `byte-mem.md`. Cover supported configurations and plugins, and identify optional components.

Focus on user interactions and results. Explain prerequisites, exact controls, configuration keys, and practical limits;
put implementation details in the developer guide.

### Structure

Virtual computer documentation should start with a short introduction:

- Historical context
- Whether it is an abstract model or a real computer
- Its purpose
- Supported configurations
- Supported features and differences from the original computer

Order each virtual computer's pages as follows, omitting categories that do not apply:

- introduction (the virtual computer's parent page)
- software and examples
- automation
- assemblers and compilers
- CPU
- memory
- devices, alphabetically

Use `nav_order` in front matter to control this order. Keep troubleshooting guidance beside the workflow it explains.

## Developer's documentation

Write the developer pages as a guide to building and maintaining plugins. Explain what to do, when to do it,
and why it matters. Use a short example when it makes a step easier to follow. Link to the
[emuLib Javadoc]({{ site.baseurl }}/emulib_javadoc/) for full API details.

Add a developer page for an individual plugin when it needs implementation guidance. Explain how users configure
and use the plugin in its computer's user documentation.
