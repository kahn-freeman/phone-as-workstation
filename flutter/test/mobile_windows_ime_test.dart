import 'package:flutter/services.dart';
import 'package:flutter_hbb/mobile/windows_ime_keys.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Windows IME receives balanced physical keys for letters and symbols',
      () async {
    final events = <(PhysicalKeyboardKey, bool)>[];
    await sendWindowsImeStrokes(
      windowsImeEdit(windowsImeBufferStart, '${windowsImeBufferStart}ni!'),
      modifiers: [],
      shiftAlreadyDown: false,
      send: (key, down) async => events.add((key, down)),
    );
    expect(events, [
      (PhysicalKeyboardKey.keyN, true),
      (PhysicalKeyboardKey.keyN, false),
      (PhysicalKeyboardKey.keyI, true),
      (PhysicalKeyboardKey.keyI, false),
      (PhysicalKeyboardKey.shiftLeft, true),
      (PhysicalKeyboardKey.digit1, true),
      (PhysicalKeyboardKey.digit1, false),
      (PhysicalKeyboardKey.shiftLeft, false),
    ]);
  });

  test('ordinary Space with the Ctrl modifier sends the complete chord',
      () async {
    final events = <(PhysicalKeyboardKey, bool)>[];
    await sendWindowsImeStrokes(
      windowsImeEdit(windowsImeBufferStart, '$windowsImeBufferStart '),
      modifiers: [PhysicalKeyboardKey.controlLeft],
      shiftAlreadyDown: false,
      send: (key, down) async => events.add((key, down)),
    );
    expect(events, [
      (PhysicalKeyboardKey.controlLeft, true),
      (PhysicalKeyboardKey.space, true),
      (PhysicalKeyboardKey.space, false),
      (PhysicalKeyboardKey.controlLeft, false),
    ]);
  });

  test('deletion becomes Backspace and phone-composed text is not sent', () {
    expect(windowsImeEdit(windowsImeBufferStart, ''), [
      (key: PhysicalKeyboardKey.backspace, shift: false),
    ]);
    expect(
        windowsImeEdit(
            '${windowsImeBufferStart}ni', '${windowsImeBufferStart}n'),
        [
          (key: PhysicalKeyboardKey.backspace, shift: false),
        ]);
    expect(windowsImeEdit(windowsImeBufferStart, '${windowsImeBufferStart}你😀'),
        isEmpty);
  });
}
