# Phone as a Workstation

**Descargas de la versión preliminar · 1.5.5 Preview 1**

[Windows MSI (x64)](https://github.com/kahn-freeman/phone-as-workstation/releases/download/phone-as-workstation-1.5.5-preview.1/phone-as-workstation-1.5.5-windows-x64.msi) · [Windows EXE (x64)](https://github.com/kahn-freeman/phone-as-workstation/releases/download/phone-as-workstation-1.5.5-preview.1/phone-as-workstation-1.5.5-windows-x64.exe) · [Android APK (ARM64)](https://github.com/kahn-freeman/phone-as-workstation/releases/download/phone-as-workstation-1.5.5-preview.1/phone-as-workstation-1.5.5-android-arm64-release.apk)

Trabaja en remoto con un móvil y un teclado Bluetooth, sin portátil. Bifurcación independiente de RustDesk 1.5.5.

## Qué mejora esta bifurcación

- Android envía eventos de teclado en vez de texto ya compuesto, para que el método de entrada del Windows remoto los procese.
- Mejora el reenvío de teclas a través de un PC intermedio con Windows: Ctrl o Shift al hacer clic y los eventos de pulsar y soltar la barra espaciadora.
- Una franja de ampliación de ancho completo sigue al cursor. Está desactivada de forma predeterminada; zoom de 1× a 10×, altura ajustable (50 % de pantalla por defecto) y bordes suaves.

## Demostración: ampliación que sigue al cursor

![Demostración: ampliación que sigue al cursor](mobile-cursor-zoom-demo.gif)

[Versiones de esta bifurcación](https://github.com/kahn-freeman/phone-as-workstation/releases) · [Documentación original](https://github.com/rustdesk/rustdesk/blob/1.5.5/docs/README-ES.md) · [AGPL-3.0](../LICENCE) · [Todos los idiomas](../README.md#languages) · [Descargas y compilación](../README.md#downloads-and-source-builds)
