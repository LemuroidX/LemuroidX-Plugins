plugins {
    id("com.android.library")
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
    namespace = "io.github.lemuroid.plugins"
    kotlinOptions { jvmTarget = "17" }
}
