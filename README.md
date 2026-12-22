# хы for Android

Independent Android fork based on [WG Tunnel](https://github.com/wgtunnel/android), an open-source WireGuard and AmneziaWG client. This project is not affiliated with or endorsed by the upstream authors.

The original project is distributed under the MIT License; its copyright and license notices are retained in [LICENSE](LICENSE). The upstream trademark restrictions are documented in [TRADEMARKS.md](TRADEMARKS.md).

## Download

Install the APK from [Releases](https://github.com/Nikita-ui28/MOVAVI_CHETVERG/releases). It is a standalone debug-signed build; Android may require allowing installation from your browser or file manager.

## Build

Requires JDK 21 and Android SDK platform 37.

```sh
./gradlew :app:assembleStandaloneDebug
```

The universal APK is written to `app/build/outputs/apk/standalone/debug/`.

The app does not provide VPN servers. Import a WireGuard or AmneziaWG configuration from your provider or your own server.
