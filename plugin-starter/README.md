# Game Details

Game Details is the example plugin for [LemuroidX](https://github.com/JohnVonDrashek/LemuroidX). It shows the selected game’s title, system, save filename and SHA-256 fingerprint. The emulator passes those values to the plugin when you open it. Game Details never opens the ROM or save.

## Try it on your phone

Long-press a game in LemuroidX, choose **Plugins**, then **Refresh**. Install and enable **Game Details**. Open it from the same menu.

## Build the example

Use JDK 17 and Android SDK 35. Run these commands from the root of LemuroidX-Plugins.

```sh
./gradlew :plugin-starter:assembleDebug
```

Start with [DetailsActivity.kt](src/main/java/io/github/lemuroid/sample/DetailsActivity.kt) and the [manifest](src/main/AndroidManifest.xml). The activity reads the selected game through [GameLink](../plugin-api/src/main/java/io/github/lemuroid/plugins/GameLink.kt). It closes if you launch it without a valid game link.

For your own plugin, change the application ID and namespace in [build.gradle.kts](build.gradle.kts), then update the label and activity package. Keep the OPEN_GAME intent filter. Your own APK needs a matching entry in a [signed catalog](../README.md#publish-a-separate-catalog) before LemuroidX can install and launch it.

## Release Game Details

Increase versionCode and versionName in [build.gradle.kts](build.gradle.kts). Use the existing Game Details signing key and keep it outside the repo. Run the following commands from the repo root with Android Build Tools on PATH.

```sh
./gradlew :plugin-starter:assembleRelease
printf "Path to your Game Details keystore: "
read -r keystore
version=$(sed -n 's/.*versionName = "\([^"]*\)".*/\1/p' plugin-starter/build.gradle.kts)
apk="Game-Details-$version.apk"
apksigner sign --ks "$keystore" --out "$apk" plugin-starter/build/outputs/apk/release/plugin-starter-release-unsigned.apk
apksigner verify --verbose --print-certs "$apk"
shasum -a 256 "$apk"
```

Verify the signer against [index.json](../index.json), then attach the signed APK to a tagged release of this repo. Update the Game Details URL, version, code and checksum in the index. Increase the catalog revision and sign it with the existing catalog key. Commit index.json and catalog.json together. Refresh the catalog in LemuroidX to check the download.
