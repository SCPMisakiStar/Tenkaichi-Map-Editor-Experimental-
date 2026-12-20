plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
    id("com.chaquo.python")
}

android {
    namespace = "com.scpmisakistar.tenkaichimapeditor"
    compileSdk = 36

    defaultConfig {
        applicationId = "com.scpmisakistar.tenkaichimapeditor"
        minSdk = 24
        targetSdk = 35
        versionCode = 1
        versionName = "0.1.0"

        ndk {
            abiFilters += listOf("arm64-v8a", "x86_64")
        }
    }

    sourceSets.getByName("main") {
        assets.srcDir("../app/assets")
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions {
        jvmTarget = "17"
    }
}

chaquopy {
    defaultConfig {
        version = "3.13"
        pip {
            install("numpy==1.26.2")
            install("Pillow==11.0.0")
        }
    }
    sourceSets {
        getByName("main") {
            // Keep the repository root as the import root so app.* imports
            // remain valid, but package only Python modules. This prevents
            // Gradle outputs, tests, docs, and other repository files from
            // being recursively copied into Chaquopy's own source directory.
            srcDir("..")
            include("app/**/*.py")
        }
    }
}


// Chaquopy 17.2.0 / Gradle 8.13 task validation workaround.
// Ensure Python source merging runs after the generated native metadata
// and installed Python requirements it consumes.
tasks.configureEach {
    if (name == "mergeDebugPythonSources") {
        dependsOn(
            "mergeDebugNativeDebugMetadata",
            "installDebugPythonRequirements"
        )
    }
}

dependencies {
    implementation("androidx.core:core-ktx:1.17.0")
}
