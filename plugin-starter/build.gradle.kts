plugins {
    id("com.android.application")
    id("kotlin-android")
}
android {
    compileSdk = 35
    defaultConfig {
        minSdk = 23
        targetSdk = 35
    }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    namespace = "io.github.johnvondrashek.gameinfo"
    defaultConfig {
        applicationId = "io.github.johnvondrashek.gameinfo"
        versionCode = 2
        versionName = "1.1"
    }
    kotlinOptions { jvmTarget = "17" }
}
dependencies { implementation(project(":plugin-api")) }
