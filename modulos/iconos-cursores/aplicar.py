"""Aplicación de los iconos (decisiones 4.22 y 4.35): el superpuesto de la bandeja del tema de la variante
(`Colloid-Grey-Light-Lliphi` en el claro, `Colloid-Grey-Dark-Lliphi` en el oscuro), que se construye aquí desde el tema
instalado; si no se puede, el tema tal cual; si no está instalado, su reserva (Papirus en el claro, el superpuesto rojo Papirus-Dark-Lliphi o
Papirus-Dark en el oscuro) y, si tampoco, Breeze. Los cursores los aplica el tema global por `[kcminputrc][Mouse]`.

El superpuesto lleva también un icono por tipo de documento y la X de cerrar legible, y `externas.mime()` devuelve a PDF
y Markdown su icono de tipo (decisiones 4.38). `tras_instalar()` reconstruye el superpuesto y escribe el paquete MIME
con `instalar.py --aplicar` y devuelve la línea de `UNDO.sh` que lo retira; `al_desinstalar()` lo retira."""
from __future__ import annotations

from pathlib import Path


def _hay(ctx, tema: str) -> bool:
    return any((d / tema / "index.theme").exists() for d in (ctx.DATA / "icons", Path.home() / ".icons", Path("/usr/share/icons")))


def aplicar(ctx) -> int:
    mod = ctx.codigo("iconos-cursores")
    try:
        ext = ctx.codigo("iconos-cursores", "externas")
        ext.bandeja(True, silencio=True)   # el superpuesto de la bandeja (4.35), tipos de archivo y cierre (4.38)
        ext.mime(True, silencio=True)
    except OSError as e:
        ctx.decir(f"no se pudo construir el superpuesto de la bandeja ({e}); se usa el tema tal cual")
    candidatos = [mod.tema(ctx.variante), mod.ICONOS[ctx.variante], mod.RESERVA.get(ctx.variante)]
    candidatos += ["Papirus-Dark" if ctx.variante == "oscuro" else "Papirus", "breeze-dark" if ctx.variante == "oscuro" else "breeze"]
    iconos = next((t for t in candidatos if t and _hay(ctx, t)), None)
    if iconos is None:
        ctx.decir("no hay ningún tema de iconos de la lista; se deja el actual")
        return 0
    if iconos not in (mod.tema(ctx.variante), mod.ICONOS[ctx.variante]):
        ctx.decir(f"{mod.ICONOS[ctx.variante]} no está instalado (instalar.py dependencias dice cómo); se usa {iconos}")
    if ctx.hay("plasma-changeicons"):
        ctx.ejecutar(["plasma-changeicons", iconos])
    elif ctx.kwrite("kdeglobals", ["Icons"], "Theme", iconos):
        ctx.ejecutar(["dbus-send", "--session", "--type=signal", "/KIconLoader", "org.kde.KIconLoader.iconChanged", "int32:0"])
    ctx.decir(f"iconos aplicados: {iconos}")
    return 0


def tras_instalar(ctx, aplicar: bool) -> list[str]:
    """Con `instalar.py [--aplicar]`: el superpuesto `<tema>-Lliphi` (bandeja, tipos de archivo, cierre) y el paquete
    MIME de los iconos de tipo (decisiones 4.38); devuelve lo que `UNDO.sh` ejecuta para retirar el paquete."""
    if "iconos-cursores" not in ctx.modulos:
        return []
    ext = ctx.codigo("iconos-cursores", "externas")
    try:
        ext.bandeja(aplicar)
    except OSError as e:
        ctx.decir(f"no se pudo construir el superpuesto de iconos ({e})")
    return ext.mime(aplicar)


def al_desinstalar(ctx, aplicar: bool) -> None:
    ctx.codigo("iconos-cursores", "externas").quitar_mime(aplicar)
