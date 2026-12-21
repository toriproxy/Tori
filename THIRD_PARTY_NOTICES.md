# Third-party notices

Third-party software retains its original copyright and license terms. The Tori desktop license does not restrict rights granted by those licenses. This overview covers selected components. The exact list varies by platform and version.

Open **Settings → About Tori → Third-party licenses…** to read the installed notices offline. See the legal folder for the inventory (SBOM.json), license texts and source information (SOURCES.txt). On [Tori releases](https://github.com/TelaproluKeerthana/Tori/releases), expand **Assets** and match ThirdPartyNotices and ThirdPartySources to your version and platform.

## Traffic capture

- [mitmproxy](https://github.com/mitmproxy/mitmproxy) 12.3.1 — Copyright © 2013 Aldo Cortesi. [MIT license and copyright notice](licenses/mitmproxy.txt).
- [mitmproxy-windows](https://github.com/mitmproxy/mitmproxy-rs) 0.12.16 — Windows redirector, licensed under LGPL 3.0 or later. The package includes WinDivert 2.2.2.
- [WinDivert](https://github.com/basil00/WinDivert) — Windows packet diversion library and driver. The package offers LGPL 3.0 or GPL 2.0. See the [bundled LGPL 3.0, GPL 3.0 and GPL 2.0 texts](licenses/windivert.txt).
- [PyDivert](https://github.com/ffalcinelli/pydivert) 3.1.3 — [dual-license notice](licenses/pydivert.txt). The authors offer LGPL 3.0 or later or GPL 2.0 or later. The corresponding license texts are included in the [WinDivert license collection](licenses/windivert.txt).
- [mitmproxy_rs and macOS helper](https://github.com/mitmproxy/mitmproxy_rs) — [MIT notice](licenses/mitmproxy-rs.txt).
- [ldap3](https://github.com/cannatag/ldap3) — [copyright and LGPL 3.0 or later notice](licenses/ldap3.txt). See the [LGPL and GPL texts](licenses/windivert.txt).

## Certificates and data

- [certifi](https://github.com/certifi/python-certifi) — [certificate bundle notice](licenses/certifi.txt) and [Mozilla Public License 2.0](licenses/mpl-2.0.txt).
- Where included, [publicsuffix2](https://github.com/aboutcode-org/python-publicsuffix2) uses the [MIT license for its code](licenses/publicsuffix2.txt) and [MPL 2.0 for the Public Suffix List](licenses/mpl-2.0.txt).

## Desktop interface

- [React](licenses/react.txt) and [Monaco Editor](licenses/monaco-editor.txt) use the MIT license. The installed notices also include the editor’s third-party attributions.
- [MapLibre GL JS](licenses/maplibre-gl.txt) uses the BSD 3-Clause license.
- Windows builds use [WebView2 Rust bindings](licenses/webview2-rs.txt) under the MIT license.

## Geometry and plugins

- [Shapely](https://github.com/shapely/shapely) 2.2.0 — [BSD 3-Clause license and copyright notice](licenses/shapely.txt). Its Windows package also includes a [Microsoft runtime notice](licenses/shapely-win32.txt).
- [GEOS](https://libgeos.org/) — Shapely includes this geometry library under the [GNU Lesser General Public License 2.1](licenses/geos.txt).

## Library rights

Where the LGPL applies, you may exercise the rights it grants, including modifying the covered library and debugging modifications. Tori uses the LGPL option for WinDivert and PyDivert. The links to upstream projects identify the developers. The exact corresponding sources and any required relinking materials depend on the distributed build.
