---
layout: default
title: Context catalog
nav_order: 3
parent: Plugin basics
permalink: /plugin_basics/context_catalog
---

{% include analytics.html category="developer" %}

# Context catalog

Find an interface by purpose or plugin name. The catalog reads the descriptors and manifests from the bundled
plugin JARs. Lookup examples run in `initialize()` on the requesting plugin after it has a connection to the provider.
See [Plugin contexts]({{ site.baseurl }}/plugin_basics/context) for the lookup and registration rules.

Each entry names the interface, the JAR which defines it, the plugins which provide it, and the plugins which use it. An
ID other than `default` tells apart several contexts of one type.

<label for="context-search">Search by purpose, Java interface, or plugin</label>
<input id="context-search" class="form-control" type="search" placeholder="For example, serial or 88-floppy">
<p id="context-empty" role="status" hidden>No contexts match the search.</p>

<!-- vale off -->

{% for context in site.data.context_catalog %}
<section class="context-entry" aria-labelledby="{{ context.name }}">
  <h2 id="{{ context.name }}">{{ context.name }}</h2>
  <p>{{ context.purpose | escape }}</p>
  <p><code>{{ context.interface | escape }}</code> defined in <code>{{ context.jar | escape }}</code>.
  {% if context.reference contains 'https://' %}
    <a href="{{ context.reference }}">Java source</a>
  {% elsif context.reference != '' %}
    <a href="{{ context.reference | relative_url }}">Javadoc</a>
  {% endif %}</p>
  {% if context.dependency != '' %}
  <p>To compile a plugin with this interface, add
    <code>compileOnly project('{{ context.dependency | escape }}')</code> to its <code>build.gradle</code>.</p>
  {% endif %}
  <pre><code>{{ context.example | escape }}</code></pre>
  {% if context.provides.size > 0 %}
  <h3>Providers</h3>
  <ul>
    {% for plugin in context.provides %}
    <li>{{ plugin.plugin | escape }} (<code>{{ plugin.jar | escape }}</code>)
      · ID <code>{{ plugin.id | default: 'default' | escape }}</code>
      {% if plugin.cellType %}· cell <code>{{ plugin.cellType | escape }}</code>{% endif %}
      {% if plugin.label %}· {{ plugin.label | escape }}{% endif %}
      {% if plugin.dependency != '' %}· loads <code>{{ plugin.dependency | escape }}</code>{% endif %}</li>
    {% endfor %}
  </ul>
  {% endif %}
  {% if context.requires.size > 0 %}
  <h3>Consumers</h3>
  <ul>
    {% for plugin in context.requires %}
    <li>{{ plugin.plugin | escape }} (<code>{{ plugin.jar | escape }}</code>)
      · ID <code>{{ plugin.id | default: 'default' | escape }}</code>
      {% if plugin.cellType %}· cell <code>{{ plugin.cellType | escape }}</code>{% endif %}
      {% if plugin.label %}· {{ plugin.label | escape }}{% endif %}
      {% if plugin.optional %}· optional{% endif %}
      {% if plugin.dependency != '' %}· loads <code>{{ plugin.dependency | escape }}</code>{% endif %}</li>
    {% endfor %}
  </ul>
  {% endif %}
</section>
{% endfor %}

<!-- vale on -->

<script defer src="{{ site.baseurl }}/assets/js/context-catalog.js"></script>
