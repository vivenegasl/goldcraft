#!/usr/bin/env python3
"""Fetch pinned Goldcraft staging artifacts and verify their hashes."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STAGING = ROOT / "deploy" / "oci" / "staging"
MANIFEST = STAGING / "plugins.manifest.json"
PROFILES = {"rpgskills", "betonquest-eval"}


def fail(message: str) -> None:
    raise ValueError(message)


def load_and_validate() -> dict:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if manifest.get("schema_version") != 1:
        fail("schema_version debe ser 1")
    paper = manifest.get("paper", {})
    if not re.fullmatch(r"[0-9a-f]{64}", paper.get("sha256", "")):
        fail("Paper requiere un SHA-256 de 64 caracteres hexadecimales")
    if not paper.get("url", "").startswith("https://"):
        fail("Paper requiere una URL HTTPS")
    plugins = manifest.get("plugins")
    if not isinstance(plugins, list) or not plugins:
        fail("plugins debe ser una lista no vacía")
    seen: set[str] = set()
    for plugin in plugins:
        filename = plugin.get("file", "")
        if not filename.endswith(".jar") or Path(filename).name != filename:
            fail(f"nombre de JAR inválido: {filename!r}")
        if filename in seen:
            fail(f"JAR repetido en manifiesto: {filename}")
        seen.add(filename)
        algo = plugin.get("hash_algorithm")
        length = {"sha256": 64, "sha512": 128}.get(algo)
        if not length or not re.fullmatch(rf"[0-9a-f]{{{length}}}", plugin.get("hash", "")):
            fail(f"hash {algo!r} inválido para {filename}")
        if not plugin.get("version") or not plugin.get("license") or not plugin.get("source"):
            fail(f"faltan versión/licencia/fuente en {filename}")
        if not plugin.get("url", "").startswith("https://"):
            fail(f"URL HTTPS faltante en {filename}")
        assigned = set(plugin.get("profiles", []))
        if not assigned or not assigned <= PROFILES:
            fail(f"perfiles inválidos para {filename}: {sorted(assigned)}")
    image = manifest.get("container_image", {}).get("reference", "")
    if "@sha256:" not in image:
        fail("la imagen del contenedor debe fijarse por digest")
    return manifest


def sha(path: Path, algorithm: str) -> str:
    digest = hashlib.new(algorithm)
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def download(url: str, destination: Path, algorithm: str, expected: str) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        actual = sha(destination, algorithm)
        if actual == expected:
            print(f"OK existente: {destination.relative_to(ROOT)}")
            return

    temporary = destination.with_suffix(destination.suffix + ".part")
    request = urllib.request.Request(url, headers={"User-Agent": "Goldcraft-staging/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=120) as response, temporary.open("wb") as out:
            while chunk := response.read(1024 * 1024):
                out.write(chunk)
        actual = sha(temporary, algorithm)
        if actual != expected:
            temporary.unlink(missing_ok=True)
            fail(f"hash incorrecto para {destination.name}: esperado {expected}, recibido {actual}")
        temporary.replace(destination)
        print(f"OK verificado: {destination.relative_to(ROOT)}")
    except Exception:
        temporary.unlink(missing_ok=True)
        raise


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", choices=["all", *sorted(PROFILES)], default="all")
    parser.add_argument("--check-only", action="store_true", help="validar metadatos sin descargar archivos")
    args = parser.parse_args()

    try:
        manifest = load_and_validate()
        print(f"Manifiesto válido: {len(manifest['plugins'])} plugins fijados")
        if args.check_only:
            return 0

        profiles = PROFILES if args.profile == "all" else {args.profile}
        paper = manifest["paper"]
        download(paper["url"], STAGING / paper["destination"], "sha256", paper["sha256"])
        for plugin in manifest["plugins"]:
            targets = profiles.intersection(plugin["profiles"])
            for profile in sorted(targets):
                directory = STAGING / "plugins" / profile
                download(plugin["url"], directory / plugin["file"], plugin["hash_algorithm"], plugin["hash"])
        return 0
    except Exception as error:  # report expected I/O and metadata failures cleanly
        print(f"ERROR: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
