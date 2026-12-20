pluginManagement {
    repositories {
        google()
        // Chaquopy 17.2.0 plugin marker and implementation are published to Maven Central.
        mavenCentral()
        // Keep the official Chaquopy repository as a fallback for its artifacts.
        maven { url = uri("https://chaquo.com/maven") }
        gradlePluginPortal()
    }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
    }
}
rootProject.name = "TenkaichiMapEditorAndroid"
include(":androidApp")
