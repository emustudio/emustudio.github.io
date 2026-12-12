#!/usr/bin/env python3
"""Generate the developer context catalog from an installed emuStudio distribution."""

import argparse
from collections import defaultdict
import json
from pathlib import Path
import tomllib
from zipfile import ZipFile


DESCRIPTOR = "META-INF/emustudio/plugin.toml"
PLUGIN_TYPES = ("compiler", "cpu", "memory", "device")
PURPOSES = {
    "AbstractTapeContext": "Store and move symbols on the RAM and RASP tapes.",
    "BrainCPUContext": "Attach a terminal to the BrainDuck CPU.",
    "Bus8080": "Read Altair front panel bus signals and attach port devices.",
    "ByteMemoryContext": "Read, write, and configure banked byte-addressable memory.",
    "CPUContext": "Control CPU timing and observe elapsed cycles.",
    "Context8080": "Attach devices to 8080-compatible CPU I/O ports and signal interrupts.",
    "Context8086": "Attach the PC/XT bus and access Intel 8086 or 8088 CPU services.",
    "ContextZ80": "Attach Z80 I/O devices and deliver interrupts.",
    "Coprocessor8087": "Dispatch 8087 numeric instructions from the PC/XT bus.",
    "DeviceContext": "Exchange typed data between devices, such as bytes over a serial channel.",
    "DmaContext": "Transfer bytes between an ISA device and memory using a DMA channel.",
    "FloppyContext": "Operate PC diskette drives through the floppy controller.",
    "MemoryContext": "Read and write memory cells and observe changes in memory.",
    "PaperTapeContext": "Operate the Altair paper tape reader and punch.",
    "PcDiskContext": "Operate PC fixed disks and expose the controller's option ROM.",
    "PicContext": "Raise, acknowledge, and prioritize PC hardware interrupts.",
    "PioContext": "Send commands and data through the Altair 88-4PIO parallel board.",
    "PitContext": "Drive PC interval timers from the system clock.",
    "RamMemoryContext": "Store Random Access Machine instructions and labels.",
    "RaspMemoryContext": "Store Random-Access Stored Program words and labels.",
    "SpeakerContext": "Deliver PC speaker gate and timer signals.",
    "VideoContext": "Access CGA or MDA video memory, ports, and keyboard attachment.",
    "XtCheckContext": "Observe the IBM PC/XT motherboard's parity and channel-check signals.",
    "ZxSpectrumBus": "Route ZX Spectrum memory accesses, port I/O, and timing signals.",
}


def describe_jars(distribution):
    jars = {}
    definitions = defaultdict(list)
    if not all(
        (distribution / directory).is_dir() for directory in (*PLUGIN_TYPES, "lib")
    ):
        raise ValueError(
            f"{distribution} does not look like an installed emuStudio distribution"
        )
    for kind in (*PLUGIN_TYPES, "lib"):
        for path in sorted((distribution / kind).glob("*.jar")):
            artifact = f"{kind}/{path.name}"
            with ZipFile(path) as jar:
                files = set(jar.namelist())
                for entry in files:
                    if entry.endswith(".class") and not entry.startswith("META-INF/"):
                        definitions[entry[:-6].replace("/", ".")].append(artifact)
                if DESCRIPTOR not in files:
                    continue
                manifest = (
                    jar.read("META-INF/MANIFEST.MF")
                    .decode("utf-8")
                    .replace("\r\n", "\n")
                    .replace("\n ", "")
                )
                section = manifest.split("\n\n", 1)[0].splitlines()
                declared = next(
                    (
                        line.split(": ", 1)[1]
                        for line in section
                        if line.startswith("Plugin-Dependencies: ")
                    ),
                    "",
                )
                jars[artifact] = (
                    tomllib.loads(jar.read(DESCRIPTOR).decode("utf-8")),
                    declared.split(),
                )
    return jars, definitions


def source_type_name(binary_name):
    return binary_name.rsplit(".", 1)[-1].replace("$", ".")


def lookup_example(name, required):
    requirement = required[0] if required else {}
    port = requirement.get("port")
    pool = "applicationApi.getContextPool()"
    if port is not None:
        return f'{name} context = {pool}.get(pluginID, {name}.class, "{port}");'
    if name == "MemoryContext" and requirement.get("cellType"):
        cell = source_type_name(requirement["cellType"])
        return (
            f"MemoryContext<{cell}> context = {pool}.getMemory(pluginID, {cell}.class);"
        )
    if (
        name == "DeviceContext"
        and requirement.get("readType")
        and requirement.get("writeType")
    ):
        read = source_type_name(requirement["readType"])
        write = source_type_name(requirement["writeType"])
        return f"DeviceContext<{read}, {write}> context = {pool}.getDevice(pluginID, {read}.class, {write}.class);"
    return f"{name} context = {pool}.get(pluginID, {name}.class);"


def catalog(distribution, guide):
    jars, definitions = describe_jars(distribution)
    contracts = defaultdict(lambda: {"provides": [], "requires": [], "notes": []})
    for artifact, (descriptor, dependencies) in jars.items():
        plugin = {
            "plugin": descriptor["title"],
            "jar": artifact,
            "guide": descriptor.get("documentationUrl", ""),
            "dependencies": dependencies,
        }
        for direction in ("provides", "requires"):
            for entry in descriptor.get(direction, []):
                contracts[entry["interface"]][direction].append(dict(plugin, **entry))
        for note in descriptor.get("contextNotes", []):
            contracts[note["interface"]]["notes"].append(dict(plugin, **note))

    for interface, entries in sorted(
        contracts.items(), key=lambda item: item[0].rsplit(".", 1)[-1].lower()
    ):
        (artifact,) = definitions[interface]
        kind, filename = artifact.split("/", 1)
        name = source_type_name(interface)
        source_path = interface.replace(".", "/").split("$")[0] + ".java"
        api_path = (
            "emulib_javadoc/" + interface.replace(".", "/").replace("$", ".") + ".html"
        )
        link = ""
        dependency = ""
        if (guide / api_path).is_file():
            link = "/" + api_path
        elif kind in PLUGIN_TYPES:
            link = (
                "https://github.com/emustudio/emuStudio/blob/develop/plugins/"
                f"{kind}/{filename.removesuffix('.jar')}/src/main/java/{source_path}"
            )
        elif filename.startswith("emulib-"):
            link = (
                "https://github.com/emustudio/emuLib/blob/develop/src/main/java/"
                + source_path
            )
        if kind in PLUGIN_TYPES:
            dependency = f"{kind}:{filename.removesuffix('.jar')}"

        for direction in ("provides", "requires", "notes"):
            entries[direction].sort(
                key=lambda row: (row["plugin"].casefold(), row.get("port", ""))
            )
            for row in entries[direction]:
                row["dependency"] = (
                    dependency if dependency in row.pop("dependencies") else ""
                )
                row.pop("interface")
        for dependency_row in entries["notes"]:
            if not dependency_row["guide"]:
                raise ValueError(
                    f"Mode-dependent context {interface} requires a plugin guide"
                )
        required = entries["requires"] or [
            row for row in entries["notes"] if row["direction"] == "requires"
        ]
        yield {
            "name": name,
            "interface": interface,
            "purpose": PURPOSES.get(
                name, "See the interface reference for its contract."
            ),
            "jar": artifact,
            "reference": link,
            "dependency": dependency,
            "example": lookup_example(name, required),
            **entries,
        }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("distribution", type=Path)
    args = parser.parse_args()
    developer_guide = (
        Path(__file__).resolve().parent.parent / "_documentation" / "developer"
    )
    print(
        json.dumps(
            list(catalog(args.distribution, developer_guide)),
            ensure_ascii=False,
            indent=2,
        )
    )
