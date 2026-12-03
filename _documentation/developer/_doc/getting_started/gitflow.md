---
layout: default
title: Git workflow
nav_order: 2
parent: Getting started
permalink: /getting_started/gitflow
---

{% include analytics.html category="developer" %}

# Git workflow

emuStudio uses Git and GitHub for version control and review.

The application repository follows a simplified [Git Flow model][gitflow]{:target="_blank"}:

- Development targets the current version on `develop`.
- The application is released from `main`.

Sibling repositories have their own publishing workflows. Follow the owning repository's instructions and the
[contribution guidance]({{ site.baseurl }}/getting_started/contributing).

## Releases

Release the application as follows:

1. Build the application and check its documentation.
2. Merge `develop` into `main`.
3. Tag the release commit on `main` as `RELEASE-XXX`, where `XXX` is the release version.
4. Publish the GitHub release with release notes and binary artifacts.

[gitflow]: https://nvie.com/posts/a-successful-git-branching-model/
