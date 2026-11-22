// GENERADO por herramientas/generar.py desde tokens/; no editar.
// Disposición de Lliphi: los paneles y sus widgets salen de modulos/disposicion/ajustes.json (por omisión, barra
// superior fina y dock inferior flotante que se aparta de las ventanas). Se aplica solo si el usuario marca
// «Disposición del escritorio» al aplicar el tema (o con plasma-apply-lookandfeel --resetLayout).

var paneles = [
    {
        "ubicacion": "top",
        "alto": 2,
        "ocultar": "none",
        "flotante": false,
        "widgets": [
            {
                "tipo": "org.kde.plasma.kickoff",
                "config": {
                    "General": {
                        "icon": "plasma-symbolic"
                    }
                }
            },
            {
                "tipo": "org.kde.plasma.appmenu"
            },
            {
                "tipo": "org.kde.plasma.panelspacer"
            },
            {
                "tipo": "org.kde.plasma.digitalclock"
            },
            {
                "tipo": "org.kde.plasma.panelspacer"
            },
            {
                "tipo": "org.kde.plasma.calculator"
            },
            {
                "tipo": "org.kde.plasma.systemmonitor.memory",
                "config": {
                    "Appearance": {
                        "chartFace": "org.kde.ksysguard.piechart",
                        "title": "Memory Usage"
                    },
                    "SensorColors": {
                        "memory/physical/used": "226,37,41"
                    },
                    "Sensors": {
                        "highPrioritySensorIds": "[\"memory/physical/used\"]",
                        "lowPrioritySensorIds": "[\"memory/physical/total\"]",
                        "totalSensors": "[\"memory/physical/usedPercent\"]"
                    }
                }
            },
            {
                "tipo": "org.kde.plasma.colorpicker"
            },
            {
                "tipo": "org.kde.plasma.notes"
            },
            {
                "tipo": "org.kde.plasma.systemtray"
            }
        ]
    },
    {
        "ubicacion": "bottom",
        "alto": 3,
        "ocultar": "dodgewindows",
        "flotante": true,
        "longitud": "fit",
        "alineacion": "center",
        "widgets": [
            {
                "tipo": "org.kde.plasma.icontasks",
                "config": {
                    "General": {
                        "launchers": "applications:org.kde.dolphin.desktop,applications:org.kde.konsole.desktop,applications:systemsettings.desktop"
                    }
                }
            },
            {
                "tipo": "org.kde.plasma.marginsseparator"
            },
            {
                "tipo": "org.kde.plasma.pager",
                "config": {
                    "General": {
                        "displayedText": "0",
                        "showWindowOutlines": "false",
                        "showWindowIcons": "false",
                        "showOnlyCurrentScreen": "true"
                    }
                }
            }
        ]
    }
];

for (var i = 0; i < paneles.length; i++) {
    var d = paneles[i];
    var panel = new Panel;
    panel.location = d.ubicacion;
    panel.height = Math.round(gridUnit * d.alto);      // gridUnit ≈ 18 px
    panel.hiding = d.ocultar;                          // none · autohide · dodgewindows · windowsgobelow
    panel.floating = d.flotante;
    if (d.longitud) panel.lengthMode = d.longitud;
    if (d.alineacion) panel.alignment = d.alineacion;
    for (var j = 0; j < d.widgets.length; j++) {
        var w = d.widgets[j];
        var widget = panel.addWidget(w.tipo);
        for (var grupo in (w.config || {})) {
            widget.currentConfigGroup = grupo.split("/");
            for (var clave in w.config[grupo]) widget.writeConfig(clave, w.config[grupo][clave]);
        }
    }
}

var escritorios = desktopsForActivity(currentActivity());
for (var k = 0; k < escritorios.length; k++) {
    escritorios[k].wallpaperPlugin = "org.kde.image";
    escritorios[k].currentConfigGroup = ["Wallpaper", "org.kde.image", "General"];
    // por ruta del paquete: en Plasma 6.6 el nombre de un paquete de usuario no se resolvía (docs/validacion.md §3);
    // con un solo argumento, userDataPath devuelve la carpeta de datos y no la de fondos: el tipo va primero (validacion.md §9)
    escritorios[k].writeConfig("Image", "file://" + userDataPath("data", "wallpapers") + "/org.lliphi.relampago.firmado/contents/images_dark/3840x2160.jpg");
}
