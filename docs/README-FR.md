# Phone as a Workstation

**Téléchargements de la préversion · 1.5.5 Preview 1**

[Windows MSI (x64)](https://github.com/kahn-freeman/phone-as-workstation/releases/download/phone-as-workstation-1.5.5-preview.1/phone-as-workstation-1.5.5-windows-x64.msi) · [Windows EXE (x64)](https://github.com/kahn-freeman/phone-as-workstation/releases/download/phone-as-workstation-1.5.5-preview.1/phone-as-workstation-1.5.5-windows-x64.exe) · [Android APK (ARM64)](https://github.com/kahn-freeman/phone-as-workstation/releases/download/phone-as-workstation-1.5.5-preview.1/phone-as-workstation-1.5.5-android-arm64-release.apk)

Travaillez à distance avec un téléphone et un clavier Bluetooth, sans ordinateur portable. Fork indépendant de RustDesk 1.5.5.

## Les améliorations de ce fork

- Android transmet les événements clavier plutôt que du texte déjà composé, pour que la méthode de saisie du PC Windows distant les traite.
- Meilleure transmission des touches via un PC Windows intermédiaire : Ctrl ou Maj avec un clic de souris, ainsi que l’appui et le relâchement de la barre d’espace.
- Une bande de zoom sur toute la largeur suit le curseur. Désactivée par défaut, elle offre un zoom de 1× à 10×, une hauteur réglable (50 % de l’écran par défaut) et des transitions douces aux bords.

## Démo : zoom qui suit le curseur

![Démo : zoom qui suit le curseur](mobile-cursor-zoom-demo.gif)

[Versions de ce fork](https://github.com/kahn-freeman/phone-as-workstation/releases) · [Documentation d’origine](https://github.com/rustdesk/rustdesk/blob/1.5.5/docs/README-FR.md) · [AGPL-3.0](../LICENCE) · [Toutes les langues](../README.md#languages) · [Téléchargements et compilation](../README.md#downloads-and-source-builds)
