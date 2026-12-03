---
layout: default
title: How to contribute
nav_order: 1
parent: Getting started
permalink: /getting_started/contributing
---

{% include analytics.html category="developer" %}

# How to contribute

You can contribute by testing, fixing, or extending the application or plugins. New virtual computers must be
[free and open-source software][foss]{:target="_blank"} to qualify as contributions. You can also support the project
by spreading the word or providing financial support.

Track each contribution in a separate ticket in the owning GitHub repository.

Fork the owning repository and check its contribution instructions before branching. emuStudio, Edigen, and the
Edigen Gradle plugin use `develop`. Confirm the pull-request base in the owning ticket if the repository does not specify it.

Name your feature or bugfix branch:

- `feature-XXX` when it's a feature, and `XXX` is a ticket number
- `bugfix-XXX` when it's a bugfix, and `XXX` is a ticket number

Commit your work with a subject in this form:

{:.code-example}
```
[#XXX] Description of commit
``` 

where `XXX` is the ticket number. Describe the change accurately and concisely.

Open a [pull request][pull-requests]{:target="_blank"} against the upstream repository's agreed development branch
(`develop` for the emuStudio application). Reviewers will check and test the change, request revisions when needed,
and merge it when ready. The ticket prefix links the commit to its issue.

## Code style

Use the repository's [.editorconfig][editorconfig]{:target="_blank"} settings in your IDE.

## Before opening a pull request

Run the checks for the code or docs you changed. See
[Building the application and plugins]({{ site.baseurl }}/getting_started/#building-the-application-and-plugins)
and [Documenting]({{ site.baseurl }}/getting_started/documenting). Add tests for changed behavior where applicable
and update any affected documentation.

[pull-requests]: https://help.github.com/articles/using-pull-requests/

[foss]: https://en.wikipedia.org/wiki/Free_and_open-source_software
[editorconfig]: https://editorconfig.org/
