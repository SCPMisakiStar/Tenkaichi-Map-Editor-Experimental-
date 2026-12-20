# Compilador Android independiente

Esta carpeta contiene un proyecto Gradle aislado para comprobar y ejecutar la compilación Android desde GitHub Actions.

## Componentes

- Android Gradle Plugin 8.13.2
- Kotlin Android 2.2.20
- Gradle 8.13 (instalado en el runner)
- JDK 17
- Android SDK Platform 36 y Build Tools 36.0.0
- AndroidX Core KTX 1.17.0

## Compilar localmente

Desde esta carpeta, con JDK 17, Android SDK y Gradle 8.13 instalados:

```bash
gradle :app:assembleDebug
```

El APK de prueba se genera en:

`app/build/outputs/apk/debug/app-debug.apk`

## Alcance

Este proyecto solo valida la cadena de compilación. No incorpora ni modifica el editor de escritorio, el port Android experimental, sus módulos Python ni sus recursos. La integración del editor se realizará después, manteniendo esta infraestructura separada.
