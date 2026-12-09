# LemuroidX Plugins

This repository hosts a signed catalog and an Android starter project for the [LemuroidX Android emulator](https://github.com/JohnVonDrashek/LemuroidX). The example plugin, [Game Details](plugin-starter), shows the selected game's title, system, battery save filename and SHA-256 fingerprint. It requests no file, network or sensor permissions.

## Download for Android

**[Download LemuroidX for Android](https://github.com/JohnVonDrashek/LemuroidX/releases/download/lemuroidx-v3/LemuroidX-3.apk)** · [Emulator release](https://github.com/JohnVonDrashek/LemuroidX/releases/tag/lemuroidx-v3)

Install LemuroidX first, then open a game's **Plugins** menu to install [Gen 1 Walker](https://github.com/JohnVonDrashek/Gen1-Walker) or [Game Details](plugin-starter). You can also download [Game Details from this repo](https://github.com/JohnVonDrashek/LemuroidX-Plugins/releases/tag/game-details-v1.1) or [Walker from its own repo](https://github.com/JohnVonDrashek/Gen1-Walker/releases). The catalog signing key is unchanged. Existing installations can still refresh the catalog without adding a new source.

Walker reads your own game file on your device. Back up your in-game save and finish any current walk before updating. No ROMs, saves or cartridge artwork are included. The signed index can be fetched without an account or API key.

## Try the catalog

Long-press a game in the mobile library, choose **Plugins** and tap refresh. Tap **Install**, confirm the Android prompt, then **Enable** to share the selected game's details with the plugin. **Disable** revokes access for that game. The trash icon opens Android's uninstaller for the entire plugin.

The host loads the [signed catalog](https://raw.githubusercontent.com/JohnVonDrashek/LemuroidX-Plugins/main/catalog.json) and compares the ROM fingerprint on the device. The request contains no ROM, fingerprint or save. The [readable index](index.json) is the exact content signed by the publisher.

The catalog public key's SHA-256 fingerprint is `b2cb1be1a42a19ef6c9a1c3e0ab96454129b507f4079b16244ed97a37241c391`. Always verify new sources independently. Anyone controlling a trusted source can recommend Android apps. Review each app's permissions before allowing access.

## Plugin API

We maintain [GameLink](plugin-api) here. Game Details builds against the source so you can try API changes locally. If your plugin has its own repo, [add the published Android library](plugin-api/README.md#use-gamelink-in-another-project) and choose which release to use.

## Build your first plugin

Use JDK 17, Android SDK 35 and the included Gradle wrapper. From a terminal with the Android SDK configured, run

```sh
git clone https://github.com/JohnVonDrashek/LemuroidX-Plugins.git
cd LemuroidX-Plugins
./gradlew :plugin-starter:assembleDebug
```

The [Game Details guide](plugin-starter/README.md) covers building and signing the example.

Open [DetailsActivity](plugin-starter/src/main/java/io/github/lemuroid/sample/DetailsActivity.kt) and the [manifest](plugin-starter/src/main/AndroidManifest.xml). Change the application ID, label and package for your app. Keep the OPEN_GAME action and DEFAULT category. The emulator starts the activity for a result. The activity should finish if [GameLink.from](plugin-api/src/main/java/io/github/lemuroid/plugins/GameLink.kt) returns null.

Use the metadata in GameLink to render your own screen. File operations block, so run them off the UI thread. API 1 supports the following permissions.

| Permission | Scope |
| --- | --- |
| None | Selected game title, system, SHA-256 and save filename |
| rom.read | Read a snapshot of the selected ROM up to 32 MiB |
| save.read | Read that game's battery save up to 256 KiB |
| save.write | Reserve, compare and atomically replace the battery save |
| steps | Disclose step counting. Request Android activity recognition in the plugin |

For save access, list the exact supported ROM hashes and save size. Validate the game's internal checksum before writing. Pass the unmodified bytes returned by readSave as the expected value of replaceSave. The host checks the live file again while the emulator is closed. If a session spans multiple visits, reserve the save, persist your work and release it after completion or cancellation. Never overwrite a conflict. Make a recovery path for interrupted sessions.

## Publish a separate catalog

Sign your release APK with a stable Android key and host it over HTTPS. Copy the fields in [index.json](index.json), using your APK's package, signing certificate SHA-256, APK SHA-256 and positive version code. Empty roms matches all games for metadata. Increase revision whenever the index changes. Keep the catalog signing key and APK key separate and outside version control.

With OpenSSL and Python 3 installed, generate the catalog key once and sign your index.

```sh
umask 077
openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:3072 -out ../catalog-private.pem
python3 sign-index.py ../catalog-private.pem
```

Publish catalog.json over HTTPS. Share the printed key fingerprint separately. In Plugins, open Sources, enter the full URL, check the key and add the catalog. Uploaded APKs must match the signed listing. For updates keep the package and signing key and increase the version code. A different plugin build needs fresh game access approval.

The sample and SDK use the [GPL v3](COPYING). This project includes no game files.
