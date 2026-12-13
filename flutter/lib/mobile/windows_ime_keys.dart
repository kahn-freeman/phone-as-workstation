import 'package:flutter/services.dart';

// Keep one invisible character so software Backspace still edits the field.
const windowsImeBufferStart = '\u200B';

typedef WindowsImeStroke = ({PhysicalKeyboardKey key, bool shift});

List<WindowsImeStroke> windowsImeEdit(String previous, String current) {
  const backspace = (key: PhysicalKeyboardKey.backspace, shift: false);
  if (previous == windowsImeBufferStart && current.isEmpty) {
    return [backspace];
  }
  final before = _keyText(previous);
  final after = _keyText(current);
  var prefix = 0;
  while (prefix < before.length &&
      prefix < after.length &&
      before.codeUnitAt(prefix) == after.codeUnitAt(prefix)) {
    prefix++;
  }
  return [
    for (var i = prefix; i < before.length; i++) backspace,
    for (var i = prefix; i < after.length; i++) _stroke(after.codeUnitAt(i)),
  ];
}

String _keyText(String text) => String.fromCharCodes(text.codeUnits
    .where((unit) => unit == 9 || unit == 10 || (unit >= 32 && unit <= 126)));

WindowsImeStroke _stroke(int unit) {
  switch (unit) {
    case 9:
      return (key: PhysicalKeyboardKey.tab, shift: false);
    case 10:
      return (key: PhysicalKeyboardKey.enter, shift: false);
    case 32:
      return (key: PhysicalKeyboardKey.space, shift: false);
  }
  final lower = unit | 0x20;
  if (lower >= 97 && lower <= 122) {
    return (
      key: PhysicalKeyboardKey(0x70004 + lower - 97),
      shift: unit != lower
    );
  }
  final character = String.fromCharCode(unit);
  const digits = '1234567890';
  const shiftedDigits = '!@#\$%^&*()';
  const punctuation = '-=[]\\\x00;\'`,./';
  const shiftedPunctuation = '_+{}|\x00:"~<>?';
  final digit = digits.indexOf(character);
  if (digit >= 0)
    return (key: PhysicalKeyboardKey(0x7001e + digit), shift: false);
  final shiftedDigit = shiftedDigits.indexOf(character);
  if (shiftedDigit >= 0) {
    return (key: PhysicalKeyboardKey(0x7001e + shiftedDigit), shift: true);
  }
  final symbol = punctuation.indexOf(character);
  return symbol >= 0
      ? (key: PhysicalKeyboardKey(0x7002d + symbol), shift: false)
      : (
          key: PhysicalKeyboardKey(
              0x7002d + shiftedPunctuation.indexOf(character)),
          shift: true
        );
}

Future<void> sendWindowsImeStrokes(
  List<WindowsImeStroke> strokes, {
  required List<PhysicalKeyboardKey> modifiers,
  required bool shiftAlreadyDown,
  required Future<void> Function(PhysicalKeyboardKey key, bool down) send,
}) async {
  final held = <PhysicalKeyboardKey>[];
  try {
    for (final modifier in modifiers) {
      await send(modifier, true);
      held.add(modifier);
    }
    for (final stroke in strokes) {
      final shift = stroke.shift && !shiftAlreadyDown;
      if (shift) await send(PhysicalKeyboardKey.shiftLeft, true);
      try {
        await send(stroke.key, true);
        await send(stroke.key, false);
      } finally {
        if (shift) await send(PhysicalKeyboardKey.shiftLeft, false);
      }
    }
  } finally {
    for (final modifier in held.reversed) {
      await send(modifier, false);
    }
  }
}
