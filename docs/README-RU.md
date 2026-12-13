# Phone as a Workstation

**Скачать предварительную версию · 1.5.5 Preview 1**

[Windows MSI (x64)](https://github.com/kahn-freeman/phone-as-workstation/releases/download/phone-as-workstation-1.5.5-preview.1/phone-as-workstation-1.5.5-windows-x64.msi) · [Windows EXE (x64)](https://github.com/kahn-freeman/phone-as-workstation/releases/download/phone-as-workstation-1.5.5-preview.1/phone-as-workstation-1.5.5-windows-x64.exe) · [Android APK (ARM64)](https://github.com/kahn-freeman/phone-as-workstation/releases/download/phone-as-workstation-1.5.5-preview.1/phone-as-workstation-1.5.5-android-arm64-release.apk)

Работайте удалённо со смартфона и Bluetooth-клавиатуры без ноутбука. Независимый форк RustDesk 1.5.5.

## Что улучшено в этом форке

- Android передаёт события клавиш, а не готовый текст, чтобы их обрабатывал метод ввода на удалённом ПК с Windows.
- Улучшена передача клавиш через промежуточный ПК с Windows: Ctrl и Shift при щелчке мышью, нажатие и отпускание пробела.
- Полоса увеличения на всю ширину следует за курсором. По умолчанию выключена; масштаб 1–10×, регулируемая высота (по умолчанию 50% экрана) и плавные переходы по краям.

## Демонстрация: увеличение вслед за курсором

![Демонстрация: увеличение вслед за курсором](mobile-cursor-zoom-demo.gif)

[Выпуски форка](https://github.com/kahn-freeman/phone-as-workstation/releases) · [Оригинальная документация](https://github.com/rustdesk/rustdesk/blob/1.5.5/docs/README-RU.md) · [AGPL-3.0](../LICENCE) · [Все языки](../README.md#languages) · [Загрузки и сборка](../README.md#downloads-and-source-builds)
