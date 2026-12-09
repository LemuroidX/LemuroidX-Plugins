# GameLink for Android

This module is where we maintain [GameLink](src/main/java/io/github/lemuroid/plugins/GameLink.kt) and the [package visibility declaration](src/main/AndroidManifest.xml). [Game Details](../plugin-starter) builds against this module directly. LemuroidX, Gen 1 Walker and other Android apps can use a tagged build from [GitHub Releases](https://github.com/JohnVonDrashek/LemuroidX-Plugins/releases).

## Use GameLink in another project

Add this block inside `dependencyResolutionManagement.repositories` in `settings.gradle.kts`. If your build declares repositories in a project build file, put the block in that repository list instead.

```kotlin
exclusiveContent {
    forRepository {
        ivy {
            name = "LemuroidXPlugins"
            url = uri("https://github.com/JohnVonDrashek/LemuroidX-Plugins/releases/download")
            patternLayout { artifact("[artifact]-[revision]/[artifact]-[revision](-[classifier]).[ext]") }
            metadataSources { artifact() }
        }
    }
    filter { includeModule("io.github.johnvondrashek.lemuroidx", "plugin-api") }
}
```

In the Android app module, add the dependency below. Gradle downloads the Android library on the first build. You can build without checking out this repository or signing in to GitHub.

```kotlin
dependencies {
    implementation("io.github.johnvondrashek.lemuroidx:plugin-api:1.0.0@aar")
}
```

The library requires Android API 23 or later and a Kotlin Android project. It supplies the package query for LemuroidX. Your plugin supplies the activity that handles OPEN_GAME. See the [example manifest](../plugin-starter/src/main/AndroidManifest.xml) and [activity](../plugin-starter/src/main/java/io/github/lemuroid/sample/DetailsActivity.kt).

## Change the API

Edit the source in this module and test it with Game Details. The library release number, such as 1.0.0, identifies a specific build. `GameLink.VERSION` identifies the protocol the emulator and plugins speak. Version 1.0.0 uses protocol 1. A library release by itself does not change the protocol, catalog or installed apps.

```sh
./gradlew :plugin-api:assembleRelease :plugin-starter:assembleDebug :plugin-starter:assembleRelease
```

## Publish a library release

Commit and push the tested source. From a clean checkout at that commit, run the commands below with JDK 17, Android SDK 35, Git and the GitHub CLI. Choose an unused version and leave previous releases in place so existing builds can still fetch their pinned versions.

```sh
set -e
test -z "$(git status --porcelain)"
printf "New library version (for example 1.0.1): "
read -r version
test -n "$version"
./gradlew :plugin-api:assembleRelease :plugin-starter:assembleRelease
tag="plugin-api-$version"
out="plugin-api/build/releases/$tag"
mkdir -p "$out"
cp plugin-api/build/outputs/aar/plugin-api-release.aar "$out/$tag.aar"
git archive --format=zip -o "$out/$tag-sources.jar" HEAD:plugin-api/src/main/java
(cd "$out" && shasum -a 256 "$tag.aar" "$tag-sources.jar" > SHA256SUMS.txt)
gh release create "$tag" "$out/$tag.aar" "$out/$tag-sources.jar" "$out/SHA256SUMS.txt" \
  --repo JohnVonDrashek/LemuroidX-Plugins --target "$(git rev-parse HEAD)" \
  --title "GameLink $version" --latest=false --generate-notes
```

To adopt a release, change the version in the consuming app’s Gradle dependency and rebuild that app. The library uses the repository’s [GPL v3 license](../COPYING).
