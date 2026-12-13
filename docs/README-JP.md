# Phone as a Workstation

**プレビュー版のダウンロード · 1.5.5 Preview 1**

[Windows MSI (x64)](https://github.com/kahn-freeman/phone-as-workstation/releases/download/phone-as-workstation-1.5.5-preview.1/phone-as-workstation-1.5.5-windows-x64.msi) · [Windows EXE (x64)](https://github.com/kahn-freeman/phone-as-workstation/releases/download/phone-as-workstation-1.5.5-preview.1/phone-as-workstation-1.5.5-windows-x64.exe) · [Android APK (ARM64)](https://github.com/kahn-freeman/phone-as-workstation/releases/download/phone-as-workstation-1.5.5-preview.1/phone-as-workstation-1.5.5-android-arm64-release.apk)

スマートフォンと Bluetooth キーボードだけで、ノート PC を持ち歩かずにリモート作業。RustDesk 1.5.5 をベースにした非公式フォークです。

## このフォークでの改善点

- Android は確定済みの文字列ではなくキーイベントを送信し、接続先の Windows の入力方式（IME）で処理できるようにします。
- Windows PC を中継する二段接続でのキー転送を改善。Ctrl や Shift を押しながらのクリックや、スペースキーの押下・解放に対応します。
- 画面幅いっぱいの拡大帯がカーソルに追従します。既定では無効で、倍率は 1～10 倍、高さは調整可能（既定は画面の 50%）。上下の境界は滑らかに切り替わります。

## デモ：カーソルに追従する拡大

![デモ：カーソルに追従する拡大](mobile-cursor-zoom-demo.gif)

[このフォークのリリース](https://github.com/kahn-freeman/phone-as-workstation/releases) · [オリジナルのドキュメント](https://github.com/rustdesk/rustdesk/blob/1.5.5/docs/README-JP.md) · [AGPL-3.0](../LICENCE) · [すべての言語](../README.md#languages) · [ダウンロードとビルド](../README.md#downloads-and-source-builds)
