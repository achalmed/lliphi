"""Núcleo común de Lliphi: lo que comparten los módulos y las dos órdenes (`generar.py`, `instalar.py`).

Aquí viven las utilidades de lectura de los tokens (`cargar`, `aplanar`, `semanticos`, `rgb`…) que usan los
`construir.py` de cada módulo; el resto del núcleo está en `registro.py` (qué módulos hay y en qué orden),
`construccion.py`, `validacion.py`, `instalacion.py` y `sitio.py`. Solo biblioteca estándar.

Cada módulo de clase `paquete` expone `generar(tokens, marca, destino: Path) -> list[Path]` y escribe bajo `destino`
(`generado/<id>/`); la interfaz completa está en `docs/arquitectura.md` §4."""
from __future__ import annotations

import json
import os
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
TOKENS = RAIZ / "tokens" / "tokens.json"
MARCA = RAIZ / "tokens" / "marca.json"
VERSION = (RAIZ / "VERSION").read_text(encoding="utf-8").strip() if (RAIZ / "VERSION").exists() else "0.1.0"
CABECERA_INI = "# GENERADO por herramientas/generar.py desde tokens/; no editar\n"


def respaldos_propios(id_: str = "lliphi") -> Path | None:
    """La carpeta de respaldos que eligió el usuario (decisiones 4.40), o None: `$LLIPHI_RESPALDOS` o la clave
    `respaldos` de `$XDG_CONFIG_HOME/<id>/instalar.json` (un disco externo, para no respaldar en el de la máquina)."""
    elegida = os.environ.get(f"{id_.upper()}_RESPALDOS")
    if not elegida:
        conf = Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config") / id_ / "instalar.json"
        try:
            elegida = json.loads(conf.read_text(encoding="utf-8")).get("respaldos")
        except (OSError, ValueError, AttributeError):
            elegida = None
    return Path(elegida).expanduser() if elegida else None


def carpeta_respaldos(id_: str = "lliphi", exigir: bool = True) -> Path:
    """Dónde van los respaldos y los UNDO.sh del instalador: la carpeta elegida (`respaldos_propios`) o, sin elección,
    `$XDG_STATE_HOME/<id>/respaldos`. Si se eligió una y no existe (el disco no está montado), con `exigir` se detiene
    (sale 3) en lugar de respaldar en la máquina; sin `exigir` (simular, listar) solo la devuelve."""
    propia = respaldos_propios(id_)
    if propia is None:
        return Path(os.environ.get("XDG_STATE_HOME") or Path.home() / ".local" / "state") / id_ / "respaldos"
    if exigir and not propia.is_dir():
        print(f"la carpeta de respaldos elegida no está: {propia}\n"
              "conecta el disco y vuelve a intentarlo (no se respalda en la máquina en su lugar); se elige en "
              f"$XDG_CONFIG_HOME/{id_}/instalar.json o con {id_.upper()}_RESPALDOS")
        raise SystemExit(3)
    return propia


def cargar() -> tuple[dict, dict]:
    return (json.loads(TOKENS.read_text(encoding="utf-8")), json.loads(MARCA.read_text(encoding="utf-8")))


def aplanar(grupo: dict, prefijo: str = "") -> dict[str, dict]:
    """{'fondo.ventana': token, …} desde el árbol de grupos DTCG."""
    plano = {}
    for k, v in grupo.items():
        if isinstance(v, dict) and "$value" in v:
            plano[prefijo + k] = v
        elif isinstance(v, dict):
            plano.update(aplanar(v, prefijo + k + "."))
    return plano


def hexa(token: dict) -> str:
    return token["$value"]["hex"]


def rgb(token: dict) -> str:
    h = hexa(token).lstrip("#")
    return ",".join(str(int(h[i:i + 2], 16)) for i in (0, 2, 4))


def semanticos(tokens: dict, variante: str) -> dict[str, str]:
    """token semántico → hex, para una variante."""
    return {k: hexa(v) for k, v in aplanar(tokens["semanticos"][variante]).items()}


def escribir(ruta: Path, texto: str, hechos: list[Path]) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(texto, encoding="utf-8")
    hechos.append(ruta)


def autores(marca: dict) -> list[dict]:
    return [{"Name": marca["autor"], "Email": marca.get("correo", "")}]
