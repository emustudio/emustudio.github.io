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

<label for="context-search">Search by purpose, Java interface, or plugin</label>
<input id="context-search" class="form-control" type="search" placeholder="For example, serial or 88-DCDD">
<p id="context-empty" role="status" hidden>No contexts match the search.</p>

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
  <p>To use the interface from another plugin, include <code>{{ context.dependency | escape }}</code>
    in <code>Plugin-Dependencies</code>.</p>
  {% endif %}
  {% if context.name == 'MemoryContext' %}
  <p>This example selects a <code>Byte</code> cell registration. Choose a provider and use its declared cell type.</p>
  {% elsif context.name == 'DeviceContext' %}
  <p>This example selects byte-wide read and write operations. Use the types declared for the device you need.</p>
  {% endif %}
  <pre><code>{{ context.example | escape }}</code></pre>
  {% if context.provides.size > 0 %}
  <h3>Providers</h3>
  <ul>
    {% for plugin in context.provides %}
    <li>{{ plugin.plugin | escape }} (<code>{{ plugin.jar | escape }}</code>)
      · port <code>{{ plugin.port | default: 'default' | escape }}</code>
      {% include context_endpoint_types.html endpoint=plugin %}
      {% if plugin.dependency != '' %}· <code>{{ plugin.dependency | escape }}</code>{% endif %}</li>
    {% endfor %}
  </ul>
  {% endif %}
  {% if context.requires.size > 0 %}
  <h3>Consumers</h3>
  <ul>
    {% for plugin in context.requires %}
    <li>{{ plugin.plugin | escape }} (<code>{{ plugin.jar | escape }}</code>)
      {% if plugin.port %}· port <code>{{ plugin.port | escape }}</code>{% else %}· first accessible{% endif %}
      {% include context_endpoint_types.html endpoint=plugin %}
      {% if plugin.optional %}· optional{% endif %}
      {% if plugin.dependency != '' %}· <code>{{ plugin.dependency | escape }}</code>{% endif %}</li>
    {% endfor %}
  </ul>
  {% endif %}
  {% if context.notes.size > 0 %}
  <h3>Mode-dependent or conditional use</h3>
  <ul>
    {% for note in context.notes %}
    <li><a href="{{ note.guide | escape }}">{{ note.plugin | escape }}</a> {{ note.direction | escape }} this context
      in {{ note.mode | escape }}{% if note.port %} on port <code>{{ note.port | escape }}</code>{% endif %}.
      {{ note.purpose | escape }}</li>
    {% endfor %}
  </ul>
  {% endif %}
</section>
{% endfor %}

<script defer src="{{ site.baseurl }}/assets/js/context-catalog.js"></script>
