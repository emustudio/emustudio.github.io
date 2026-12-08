---
layout: roadmap
title: Roadmap
description: "emuStudio development roadmap — planned features, upcoming emulators, and future improvements."
permalink: /roadmap/
---

{% include analytics.html category="root" %}
{% assign release = site.data.downloads.downloads | first %}
{% assign snapshot = site.data.downloads.snapshot %}

<div class="jumbotron">
<h1>Roadmap</h1>
<p>The latest release is <a href="{{ release.release.href }}">emuStudio {{ release.version }}</a>.</p>
<p>Follow the <a href="{{ snapshot.milestone }}">0.52 milestone</a> for work planned for the next release,
or try the <a href="{{ '/download/#development-build' | relative_url }}">{{ snapshot.version }} development build</a>.</p>
</div>

Follow [open milestones]({{ site.data.roadmap.github_url }}/milestones) and [issues]({{ site.data.roadmap.github_url }}/issues)
on GitHub for planned work.

## Latest activity

The following list shows 5 latest activities in emuStudio overall.

<div id="feed"></div>

<script>
  GitHubActivity.feed({
    username: "{{ site.data.roadmap.github_username }}",
    repo: "{{ site.data.roadmap.github_repository }}",
    selector: "#feed",
    limit: 5
  });
</script>
