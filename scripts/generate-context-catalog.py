#!/usr/bin/env python3
"""Generate the developer context catalog from an installed emuStudio distribution."""

import argparse
from collections import defaultdict
import json
from pathlib import Path
import posixpath
from zipfile import ZipFile

import yaml


DESCRIPTOR = "META-INF/emustudio/plugin.yaml"
PLUGIN_TYPES = ("compiler", "cpu", "memory", "device")
PURPOSES = {
    "AbstractTapeContext": "Store and move symbols on the RAM and RASP tapes.",
    "ByteMemoryContext": "Read, write, and configure banked byte-addressable memory.",
    "CPUContext": "Decode instructions and observe passed CPU cycles.",
    "CompilerContext": "Offer compiled programs to memories and disks which can load them.",
    "Context8080": "Attach devices to 8080-compatible CPU I/O ports and signal interrupts.",
    "Context8086": "Signal interrupts to the Intel 8086 or 8088 CPU and use its services.",
    "Context8086.Bus": "Connect ports, interrupts, and wait states of a system board to the 8086 or 8088 CPU.",
    "ContextZ80": "Attach Z80 I/O devices and deliver interrupts.",
    "Coprocessor8087": "Dispatch 8087 numeric instructions from the PC/XT bus.",
    "DeviceContext": "Exchange typed data between devices, such as bytes over a serial channel.",
    "DmaContext": "Transfer bytes between an ISA device and memory using a DMA channel.",
    "FloppyContext": "Operate PC diskette drives through the floppy controller.",
    "FrontPanelBus": "Watch the bus of the 8080 CPU and examine or deposit memory from a front panel.",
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
    "XtExpansionContext": "Attach a device to I/O ports of the PC/XT expansion bus.",
    "XtKeyboardContext": "Send key presses to the PC/XT keyboard.",
    "ZxSpectrumBus": "Route ZX Spectrum memory accesses, port I/O, and timing signals.",
}


def class_path(jar, kind):
    """Return artifacts listed in the manifest Class-Path, which is relative to the JAR."""
    manifest = (
        jar.read("META-INF/MANIFEST.MF")
        .decode("utf-8")
        .replace("\r\n", "\n")
        .replace("\n ", "")
    )
    for line in manifest.split("\n\n", 1)[0].splitlines():
        if line.startswith("Class-Path: "):
            entries = line.split(": ", 1)[1].split()
            return [posixpath.normpath(f"{kind}/{entry}") for entry in entries]
    return []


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
                descriptor = yaml.safe_load(jar.read(DESCRIPTOR))
                jars[artifact] = (descriptor, class_path(jar, kind))
    return jars, definitions


def source_type_name(binary_name):
    return binary_name.rsplit(".", 1)[-1].replace("$", ".")


def lookup_example(name, cell_type, required):
    mandatory = [row for row in required if not row.get("optional")]
    requirement = (mandatory or required or [{}])[0]
    variable = f"{name}<{source_type_name(cell_type)}>" if cell_type else name
    arguments = f"{name}.class"
    if requirement.get("id"):
        arguments += ', "' + requirement["id"] + '"'
    pool = "applicationApi.getContextPool()"
    if required and not mandatory:
        return f"Optional<{variable}> context = {pool}.get({arguments});"
    return f"{variable} context = {pool}.getOrThrow({arguments});"


def catalog(distribution, guide):
    jars, definitions = describe_jars(distribution)
    contracts = defaultdict(lambda: {"provides": [], "requires": []})
    for artifact, (descriptor, dependencies) in jars.items():
        plugin = {
            "plugin": descriptor["title"],
            "jar": artifact,
            "dependencies": dependencies,
        }
        for direction in ("provides", "requires"):
            for entry in descriptor.get(direction) or []:
                contracts[entry["context"]][direction].append(dict(plugin, **entry))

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
            dependency = f":plugins:{kind}:{filename.removesuffix('.jar')}"

        for direction in ("provides", "requires"):
            entries[direction].sort(
                key=lambda row: (row["plugin"].casefold(), row.get("id", ""))
            )
            for row in entries[direction]:
                loads = artifact in row.pop("dependencies")
                row["dependency"] = artifact if loads else ""
                row.pop("context")
        rows = entries["requires"] + entries["provides"]
        cell_types = {row["cellType"] for row in rows if "cellType" in row}
        # Interfaces of plugins fix their cell type, only those of emuLib are generic.
        generic = interface.startswith("net.emustudio.emulib.") and len(cell_types) == 1
        yield {
            "name": name,
            "interface": interface,
            "purpose": PURPOSES.get(
                name, "See the interface reference for its contract."
            ),
            "jar": artifact,
            "reference": link,
            "dependency": dependency,
            "example": lookup_example(
                name, cell_types.pop() if generic else None, entries["requires"]
            ),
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
