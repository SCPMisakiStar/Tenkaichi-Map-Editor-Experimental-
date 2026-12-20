pluginManagement {
    repositories {
        google()
        mavenCentral()
        // Chaquopy publishes its Gradle plugin in its own Maven repository.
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
