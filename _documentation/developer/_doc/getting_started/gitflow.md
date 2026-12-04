---
layout: default
title: Git workflow
nav_order: 2
parent: Getting started
permalink: /getting_started/gitflow
---

{% include analytics.html category="developer" %}

# Git workflow

Develop the emuStudio application on `develop` and release it from `main`.

Sibling repositories have their own publishing workflows. Follow the owning repository's instructions and the
[contribution guidance]({{ site.baseurl }}/getting_started/contributing).

## Releases

Release the application as follows:

1. Build the application and check its documentation.
2. Merge `develop` into `main`.
3. Tag the release commit on `main` as `RELEASE-XXX`, where `XXX` is the release version.
4. Publish the GitHub release with release notes and binary artifacts.
