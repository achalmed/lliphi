// TarjetaDestino — un destino del área (un módulo o un complemento): su nombre y lo que entrega, lo generado (al día,
// desfasado, sin comprobar) con la fecha de su última construcción, la instalación, la compatibilidad (el estado del
// modulo.json, «desde», lo que falta) y, si se elige, la marca de elegido. Generar e instalar se preparan desde la
// página (seis pasos): la tarjeta solo elige.
import QtQuick
import QtQuick.Layouts
import QtQuick.Controls as QQC2
import org.kde.kirigami as Kirigami
import GuiComun

QQC2.ItemDelegate {
    id: raiz
    property var datos: ({})
    property bool elegida: false
    readonly property var compat: datos.compatibilidad || ({})
    // el texto sobre la elegida: con «Lliphi Dark» (el bloque lleno de gui-comun 4.4), el resaltado; si no, el de siempre
    readonly property color tinta: elegida ? EstiloSeleccion.texto(Kirigami.Theme.textColor, Kirigami.Theme.highlightedTextColor) : Kirigami.Theme.textColor
    readonly property color tenue: elegida ? EstiloSeleccion.texto(Kirigami.Theme.disabledTextColor, Qt.alpha(Kirigami.Theme.highlightedTextColor, 0.75))
                                           : Kirigami.Theme.disabledTextColor

    highlighted: elegida
    padding: Kirigami.Units.largeSpacing
    Accessible.name: (datos.nombre || "") + ": generado " + (datos.generado || "") + ", " + (datos.instalacion || "")

    background: Rectangle {
        radius: Kirigami.Units.cornerRadius * 2
        // la elegida como el esquema de color de la ventana (EstiloSeleccion): teñida con el predeterminado, el bloque
        // lleno con «Lliphi Dark»
        color: raiz.elegida ? EstiloSeleccion.fondo(Kirigami.Theme.backgroundColor, Kirigami.Theme.highlightColor, 0.10)
             : raiz.hovered ? Kirigami.ColorUtils.tintWithAlpha(Kirigami.Theme.backgroundColor, Kirigami.Theme.hoverColor, 0.1) : Kirigami.Theme.backgroundColor
        border.width: 1
        border.color: raiz.elegida ? Kirigami.Theme.highlightColor : Kirigami.ColorUtils.linearInterpolation(Kirigami.Theme.backgroundColor, Kirigami.Theme.textColor, Kirigami.Theme.frameContrast)
    }

    contentItem: ColumnLayout {
        spacing: Kirigami.Units.smallSpacing / 2
        RowLayout {
            Kirigami.Heading { level: 3; text: raiz.datos.nombre || ""; color: raiz.tinta; Layout.fillWidth: true; elide: Text.ElideRight }
            QQC2.Label { text: raiz.datos.formato || ""; color: raiz.tenue; font: Kirigami.Theme.smallFont }
        }
        QQC2.Label {
            text: raiz.datos.resumenCorto || ""
            wrapMode: Text.WordWrap
            maximumLineCount: 2
            elide: Text.ElideRight
            color: raiz.tenue
            Layout.fillWidth: true
        }
        Flow {
            Layout.fillWidth: true
            spacing: Kirigami.Units.smallSpacing
            EtiquetaNivel { visible: text !== ""; text: "generado: " + (raiz.datos.generado || "").toLowerCase(); nivel: raiz.datos.nivel_generado === "inactivo" ? "" : raiz.datos.nivel_generado || ""; icono: "run-build" }
            EtiquetaNivel {
                visible: text !== ""; text: (raiz.datos.instalacion || "").toLowerCase()
                nivel: raiz.datos.nivel_instalacion === "inactivo" ? "" : raiz.datos.nivel_instalacion || ""
                icono: "install"
            }
            EtiquetaNivel { visible: text !== ""; text: raiz.datos.privilegiado ? "pide pkexec: en la terminal" : ""; nivel: "neutro"; icono: "dialog-password" }
        }
        // 2026-11-19: la compatibilidad y la fecha, en una línea tenue (antes, dos etiquetas más con iconos a todo color:
        // cinco por tarjeta)
        QQC2.Label {
            readonly property string fecha: raiz.datos.construccion && raiz.datos.construccion !== "—" ? "construido " + raiz.datos.construccion : ""
            visible: text !== ""
            text: [raiz.compat.texto || "", fecha].filter(t => t).join(" · ")
            color: raiz.compat.nivel === "negativo" ? Kirigami.Theme.negativeTextColor : raiz.tenue
            font: Kirigami.Theme.smallFont
            elide: Text.ElideRight
            Layout.fillWidth: true
        }
    }
}
