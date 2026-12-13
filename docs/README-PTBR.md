# Phone as a Workstation

**Baixar a versão de pré-lançamento · 1.5.5 Preview 1**

[Windows MSI (x64)](https://github.com/kahn-freeman/phone-as-workstation/releases/download/phone-as-workstation-1.5.5-preview.1/phone-as-workstation-1.5.5-windows-x64.msi) · [Windows EXE (x64)](https://github.com/kahn-freeman/phone-as-workstation/releases/download/phone-as-workstation-1.5.5-preview.1/phone-as-workstation-1.5.5-windows-x64.exe) · [Android APK (ARM64)](https://github.com/kahn-freeman/phone-as-workstation/releases/download/phone-as-workstation-1.5.5-preview.1/phone-as-workstation-1.5.5-android-arm64-release.apk)

Trabalhe remotamente com um celular e um teclado Bluetooth, sem notebook. Fork independente do RustDesk 1.5.5.

## O que este fork melhora

- O Android envia eventos de teclado em vez de texto já composto, para que o método de entrada do PC Windows remoto possa processá-los.
- Melhor encaminhamento de teclas por um PC Windows intermediário: Ctrl ou Shift ao clicar com o mouse, além de pressionar e soltar a barra de espaço.
- Uma faixa de ampliação de largura total acompanha o cursor. Vem desativada; o zoom vai de 1× a 10×, a altura é ajustável (50% da tela por padrão) e a transição nas bordas é suave.

## Demonstração: ampliação que segue o cursor

![Demonstração: ampliação que segue o cursor](mobile-cursor-zoom-demo.gif)

[Versões deste fork](https://github.com/kahn-freeman/phone-as-workstation/releases) · [Documentação original](https://github.com/rustdesk/rustdesk/blob/1.5.5/docs/README-PTBR.md) · [AGPL-3.0](../LICENCE) · [Todos os idiomas](../README.md#languages) · [Downloads e compilação](../README.md#downloads-and-source-builds)
