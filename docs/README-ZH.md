# Phone as a Workstation · 手机工作站

**预发布版下载 · 1.5.5 Preview 1**

[Windows MSI (x64)](https://github.com/kahn-freeman/phone-as-workstation/releases/download/phone-as-workstation-1.5.5-preview.1/phone-as-workstation-1.5.5-windows-x64.msi) · [Windows EXE (x64)](https://github.com/kahn-freeman/phone-as-workstation/releases/download/phone-as-workstation-1.5.5-preview.1/phone-as-workstation-1.5.5-windows-x64.exe) · [Android APK (ARM64)](https://github.com/kahn-freeman/phone-as-workstation/releases/download/phone-as-workstation-1.5.5-preview.1/phone-as-workstation-1.5.5-android-arm64-release.apk)

手机 + 蓝牙键盘，不带电脑也能远程办公。这是基于 RustDesk 1.5.5 的非官方分叉。

## 这个分叉改进了什么

- Android 将蓝牙键盘输入作为按键发送，而不是直接提交文本，让远端 Windows 输入法处理输入。
- 改善经中间 Windows 电脑转发的两跳输入，包括 Ctrl / Shift 配合鼠标点击，以及空格的按下和松开。
- 全宽横向放大带跟随光标，默认关闭。倍数可调 1×–10×，高度可调、默认占屏幕的 50%，上下边缘平滑过渡。

## 演示：光标跟随放大

![演示：光标跟随放大](mobile-cursor-zoom-demo.gif)

[本分叉的安装包（Releases）](https://github.com/kahn-freeman/phone-as-workstation/releases) · [RustDesk 上游文档](https://github.com/rustdesk/rustdesk/blob/1.5.5/docs/README-ZH.md) · [AGPL-3.0](../LICENCE) · [全部语言](../README.md#languages) · [下载与源码构建](../README.md#downloads-and-source-builds)
