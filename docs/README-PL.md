# Phone as a Workstation

**Pobierz wersję przedpremierową · 1.5.5 Preview 1**

[Windows MSI (x64)](https://github.com/kahn-freeman/phone-as-workstation/releases/download/phone-as-workstation-1.5.5-preview.1/phone-as-workstation-1.5.5-windows-x64.msi) · [Windows EXE (x64)](https://github.com/kahn-freeman/phone-as-workstation/releases/download/phone-as-workstation-1.5.5-preview.1/phone-as-workstation-1.5.5-windows-x64.exe) · [Android APK (ARM64)](https://github.com/kahn-freeman/phone-as-workstation/releases/download/phone-as-workstation-1.5.5-preview.1/phone-as-workstation-1.5.5-android-arm64-release.apk)

Pracuj zdalnie z telefonu i klawiatury Bluetooth, bez laptopa. Niezależny fork RustDesk 1.5.5.

## Co poprawia ten fork

- Android wysyła zdarzenia klawiszy zamiast gotowego tekstu, aby mogła je obsłużyć metoda wprowadzania na zdalnym komputerze z Windows.
- Usprawnione przekazywanie klawiszy przez pośredni komputer z Windows: Ctrl i Shift przy klikaniu myszą oraz naciśnięcie i zwolnienie spacji.
- Pas powiększenia na całą szerokość podąża za kursorem. Domyślnie wyłączony; zoom 1–10×, regulowana wysokość (domyślnie 50% ekranu) i płynne przejścia przy krawędziach.

## Demo: powiększenie podążające za kursorem

![Demo: powiększenie podążające za kursorem](mobile-cursor-zoom-demo.gif)

[Wydania forka](https://github.com/kahn-freeman/phone-as-workstation/releases) · [Oryginalna dokumentacja](https://github.com/rustdesk/rustdesk/blob/1.5.5/docs/README-PL.md) · [AGPL-3.0](../LICENCE) · [Wszystkie języki](../README.md#languages) · [Pobieranie i kompilacja](../README.md#downloads-and-source-builds)
