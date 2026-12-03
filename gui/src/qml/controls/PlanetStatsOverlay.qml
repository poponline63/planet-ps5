import QtQuick
import QtQuick.Layouts

// Compact stream stats panel: fps, bitrate, packet loss and round-trip latency.
// Values are passed in so the panel can be rendered without a live session.
Rectangle {
    id: panel

    property real fps: 0
    property real bitrateMbps: 0
    property real packetLoss: 0
    property real rttMs: 0

    readonly property color labelColor: Qt.rgba(1, 1, 1, 0.45)
    readonly property string monoFamily: "Cascadia Mono"

    function finiteOr(value, fallback) {
        return isFinite(value) ? value : fallback;
    }

    implicitWidth: grid.implicitWidth + 24
    implicitHeight: grid.implicitHeight + 18
    color: Qt.rgba(0, 0, 0, 0.8)
    border.color: Qt.rgba(1, 1, 1, 0.12)
    border.width: 1
    radius: 4

    GridLayout {
        id: grid
        anchors.centerIn: parent
        columns: 2
        columnSpacing: 14
        rowSpacing: 3

        Text {
            text: "FPS"
            color: panel.labelColor
            font.family: panel.monoFamily
            font.pixelSize: 12
        }
        Text {
            Layout.alignment: Qt.AlignRight
            text: panel.finiteOr(panel.fps, 0).toFixed(0)
            color: "#FFFFFF"
            font.family: panel.monoFamily
            font.pixelSize: 14
        }

        Text {
            text: "BITRATE"
            color: panel.labelColor
            font.family: panel.monoFamily
            font.pixelSize: 12
        }
        Text {
            Layout.alignment: Qt.AlignRight
            text: panel.finiteOr(panel.bitrateMbps, 0).toFixed(1) + " Mbps"
            color: "#FFFFFF"
            font.family: panel.monoFamily
            font.pixelSize: 14
        }

        Text {
            text: "LOSS"
            color: panel.labelColor
            font.family: panel.monoFamily
            font.pixelSize: 12
        }
        Text {
            Layout.alignment: Qt.AlignRight
            text: (panel.finiteOr(panel.packetLoss, 0) * 100).toFixed(1) + " %"
            color: "#FFFFFF"
            font.family: panel.monoFamily
            font.pixelSize: 14
        }

        Text {
            text: "LATENCY"
            color: panel.labelColor
            font.family: panel.monoFamily
            font.pixelSize: 12
        }
        Text {
            Layout.alignment: Qt.AlignRight
            text: panel.rttMs > 0 ? panel.finiteOr(panel.rttMs, 0).toFixed(1) + " ms" : "--"
            color: "#FFFFFF"
            font.family: panel.monoFamily
            font.pixelSize: 14
        }
    }
}
