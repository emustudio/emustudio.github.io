---
layout: default
title: About
description: "emuStudio is a free desktop app for writing, running, and debugging programs on vintage and teaching computers. Read how it started, who it is for, and who makes it."
permalink: /about/
reading_page: true
---

{% include analytics.html category="root" %}

# Why another emulator?

{:.lead}
emuStudio is a free desktop application for writing, running, and debugging programs on vintage and teaching computers,
from the MITS Altair 8800 to the ZX Spectrum. It started because my classmates and I had to write assembly programs on
paper.

<div class="about-then-now">
    <figure>
        <a href="{{ '/files/images/emu8-2007.png' | relative_url }}"><img
            src="{{ '/files/images/emu8-2007.png' | relative_url }}" width="2000" height="1400"
            alt="emu8 with a Slovak interface: instruction list, memory table, and Intel 8080 registers, where A is 9 and B is 3"/></a>
        <figcaption><strong>2007:</strong> emu8, the very first version. It speaks Slovak.</figcaption>
    </figure>
    <figure>
        <a href="{{ '/files/images/emustudio-2026.png' | relative_url }}"><img
            src="{{ '/files/images/emustudio-2026.png' | relative_url }}" width="2000" height="1400"
            alt="emuStudio with the same program: instruction list with an arrow for the taken jump, and registers, where A is 9 and B is 3"/></a>
        <figcaption><strong>2026:</strong> emuStudio with the same program, at the same instruction.</figcaption>
    </figure>
</div>

Both versions add up the numbers from 5 down to 1. After seven steps they still agree: A is 9 and B is 3.

## How it started

A long time ago at the [Technical University of Košice][tuke]{:target="_blank"} ([Slovakia][tukesk]{:target="_blank"})
far, far away...

In our first assembly language lessons, we met vintage computers. We had to write simple programs for the Intel 8080, by
hand, on paper! There weren't good emulators with a simple "compile, load, emulate" workflow, so I began to write one.

It started in 2006 as a school project and later became my master's thesis. My supervisor,
[Slavomír Šimoňák][slavos]{:target="_blank"}, was in effect the first "product owner". Many good ideas came from our
discussions, and I remember those times with nostalgia. The oldest source file is from Tuesday, 6 March 2007, 21:02, and
its header says "KEEP IT SIMPLY STUPID". Plugins, a schema editor, and more computers followed anyway.

After school, emuStudio became a hobby, which means it also napped for a few years. In 2026 it woke up, because I got a
tireless new classmate: AI. That year brought more commits than the previous eight combined.

## Milestones

The version links lead to the release notes.

<dl class="about-milestones">
    <dt>2006</dt>
    <dd>The school project starts.</dd>
    <dt>2007</dt>
    <dd><a href="{{ '/files/emu8-very-first.zip' | relative_url }}">emu8</a> compiles, runs, and steps through programs
        for the Intel 8080. The university starts using it.</dd>
    <dt>2008</dt>
    <dd><a href="https://github.com/emustudio/emuStudio/releases/tag/0.1b">Version 0.1b</a> builds computers from
        plugins: a compiler, a CPU, a memory, and devices. In July,
        <a href="https://github.com/emustudio/emuStudio/releases/tag/0.30b1">0.30b1</a> gets the name emuStudio.</dd>
    <dt>2010</dt>
    <dd><a href="https://github.com/emustudio/emuStudio/releases/tag/RELEASE-0.36.0">Version 0.36</a> runs programs
        automatically from the command line.</dd>
    <dt>2017</dt>
    <dd><a href="https://github.com/emustudio/emuStudio/releases/tag/RELEASE-0.39">Version 0.39</a> adds the RASP machine
        and SSEM, the &ldquo;Manchester Baby&rdquo; from 1948. The debugger is rewritten, and users and
        developers get new guides.</dd>
    <dt>2020</dt>
    <dd><a href="https://github.com/emustudio/emuStudio/releases/tag/RELEASE-0.40">Version 0.40</a> moves to Java 11 and
        gets a new source code editor. This website is rewritten too.</dd>
    <dt>2023</dt>
    <dd><a href="https://github.com/emustudio/emuStudio/releases/tag/RELEASE-0.41">Version 0.41</a> has rewritten
        compilers and a rewritten Z80 processor, checked against the zexall and z80test suites.</dd>
    <dt>2026</dt>
    <dd><a href="https://github.com/emustudio/emuStudio/releases/tag/RELEASE-0.50">Version 0.50</a> adds the ZX Spectrum
        48K and Space Invaders. The debugger can record executed instructions, and every computer can run without a
        window.</dd>
</dl>

emuStudio also appeared in several papers. See the
[list of publications]({{ '/documentation/developer/getting_started/#publications' | relative_url }}).

## Who it is for

emuStudio is made for three groups of people: teachers, students, and enthusiasts.

<div class="about-audience" markdown="1">
<section markdown="1">

### Teachers

Show how a vintage computer works, and step through a program in front of the class. For programming assignments,
[automation]({{ '/documentation/user/application/automation' | relative_url }}) can run the students' programs and save
their output.

</section>
<section markdown="1">

### Students

Write a program, run it, and watch what each instruction does to registers and memory. If that is not enough,
[write your own plugin]({{ '/documentation/developer/plugin_basics/' | relative_url }}) or a whole computer as a school
project. That's how this one started.

</section>
<section markdown="1">

### Enthusiasts

I know some guys who can program the Z80, and they miss it! emuStudio lets them enjoy their guilty pleasure on a modern
computer. Write a new game for an old machine, or [try existing software][software].

</section>
</div>

## People

I'm [Peter Jakubčo][peterj]{:target="_blank"}, and I write emuStudio in my free time. These people helped:

- **Slavomír Šimoňák** supervised the project at the university.
- **Michal Šipoš** wrote the RASP machine.
- **Paolo Amoroso** wrote an example program for the Altair 8800.
- **Marcin Wieczorek** fixed the cursor of the ADM-3A terminal.

GitHub has the [full list of contributors][contributors]{:target="_blank"}. There is room for your name.

## Contribute or get help

You don't have to write code to help:

- **Something is broken, or missing?** [Open an issue][issues]{:target="_blank"}.
- **Do you have a question or an opinion?** Write to the [developer group](mailto:emustudio@googlegroups.com) or
  [to me](mailto:pjakubco@gmail.com).
- **Do you want to change the code?** Read [how to contribute][contributing].
- **Do you want to support the project?** [Become a sponsor][sponsor]{:target="_blank"}.

Replies can be slow. This is a hobby, and still mostly a one-person show. Thank you for understanding.

## License

emuStudio is free software under the [GNU General Public License][gpl3]{:target="_blank"}, version 3 or later, and comes
without any warranty.


[peterj]: https://github.com/vbmacher
[slavos]: https://kpi.fei.tuke.sk/sk/person/slavomir-simonak
[tuke]: https://www.tuke.sk
[tukesk]: https://goo.gl/maps/9hoGFpr5q17GxF9M6
[software]: {{ '/download/#software-for-emulated-computers' | relative_url }}
[contributors]: https://github.com/emustudio/emuStudio/graphs/contributors
[contributing]: {{ '/documentation/developer/getting_started/contributing' | relative_url }}
[issues]: https://github.com/emustudio/emuStudio/issues/new/choose
[sponsor]: https://github.com/sponsors/vbmacher
[gpl3]: https://www.gnu.org/licenses/gpl-3.0.html
