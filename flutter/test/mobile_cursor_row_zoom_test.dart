import 'dart:async';
import 'dart:typed_data';
import 'dart:ui' as ui;

import 'package:flutter/material.dart';
import 'package:flutter/rendering.dart';
import 'package:flutter_hbb/common.dart';
import 'package:flutter_hbb/generated_bridge.dart';
import 'package:flutter_hbb/mobile/pages/remote_page.dart';
import 'package:flutter_hbb/models/model.dart';
import 'package:flutter_hbb/models/platform_model.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:get/get.dart';
import 'package:provider/provider.dart';

class _Binding extends Fake implements RustdeskImpl {
  final options = {'cursor-row-zoom': 'Y'};

  @override
  String translate(
          {required String name, required String locale, dynamic hint}) =>
      name;

  @override
  String mainGetLocalOption({required String key, dynamic hint}) =>
      options[key] ?? '';

  @override
  Future<void> mainSetLocalOption(
      {required String key, required String value, dynamic hint}) async {
    options[key] = value;
  }
}

class _Frame extends ChangeNotifier implements ImageModel {
  _Frame(this.image);

  @override
  final ui.Image image;

  @override
  dynamic noSuchMethod(Invocation invocation) => super.noSuchMethod(invocation);
}

class _Canvas extends ChangeNotifier implements CanvasModel {
  @override
  double get x => 0;
  @override
  double get y => 0;
  @override
  double get scale => 1;
  @override
  double getAdjustY() => 0;

  @override
  dynamic noSuchMethod(Invocation invocation) => super.noSuchMethod(invocation);
}

class _Cursor extends ChangeNotifier implements CursorModel {
  @override
  double get x => 200;
  @override
  double get y => 210;

  @override
  dynamic noSuchMethod(Invocation invocation) => super.noSuchMethod(invocation);
}

class _Peer extends Fake implements FfiModel {
  @override
  bool get isPeerLinux => false;
}

void main() {
  testWidgets('cursor row zoom and height controls work in the overlay',
      (tester) async {
    final binding = _Binding();
    platformFFI.setBindingForTesting(binding);
    final dialog = OverlayDialogManager();
    addTearDown(dialog.dismissAll);
    final enabled = readCursorRowZoomEnabled().obs;
    final zoom = readCursorRowZoomFactor().obs;
    final heightPercent = readCursorRowZoomHeightPercent().obs;
    await tester.pumpWidget(
        MaterialApp(navigatorKey: globalKey, home: const Scaffold()));
    unawaited(dialog.show(
        (_, __, ___) => CustomAlertDialog(
            content: cursorRowZoomOptions(enabled, zoom, heightPercent)),
        clickMaskDismiss: true));
    await tester.pumpAndSettle();

    final toggle = find.byType(SwitchListTile);
    expect(tester.widget<SwitchListTile>(toggle).value, isFalse);
    await tester.tap(toggle);
    await tester.pumpAndSettle();
    expect(tester.widget<SwitchListTile>(toggle).value, isTrue);
    expect(readCursorRowZoomEnabled(), isTrue);

    expect(find.byType(Slider), findsNWidgets(2));

    final slider = find.byType(Slider).last;
    expect(tester.widget<Slider>(slider).value, 50);
    expect(find.text('50%'), findsOneWidget);
    final gesture = await tester.startGesture(tester.getCenter(slider));
    await gesture.moveBy(Offset(tester.getSize(slider).width / 4, 0));
    await tester.pumpAndSettle();
    final selectedHeight = heightPercent.value;
    expect(selectedHeight, greaterThan(50));
    expect(binding.options['cursor-row-zoom-height-percent'], isNull);
    await gesture.up();
    await tester.pumpAndSettle();
    expect(find.text('$selectedHeight%'), findsOneWidget);
    expect(readCursorRowZoomHeightPercent(), selectedHeight);

    final magnification = find.byType(Slider).first;
    final range = tester.widget<Slider>(magnification);
    expect(range.value, 5);
    expect(range.min, 1);
    expect(range.max, 10);
    expect(range.divisions, 9);
    final width = tester.getSize(magnification).width;
    final zoomGesture =
        await tester.startGesture(tester.getCenter(magnification));
    await zoomGesture.moveBy(Offset(width, 0));
    await tester.pumpAndSettle();
    expect(zoom.value, 10);
    expect(binding.options['cursor-row-zoom'], 'Y');
    await zoomGesture.up();
    await tester.pumpAndSettle();
    expect(readCursorRowZoomFactor(), 10);
    expect(find.text('Canvas Zoom: 10×'), findsOneWidget);

    await tester.tap(toggle);
    await tester.pumpAndSettle();
    expect(readCursorRowZoomEnabled(), isFalse);
    expect(readCursorRowZoomFactor(), 10);
    expect(readCursorRowZoomHeightPercent(), selectedHeight);
    await tester.tap(toggle);
    await tester.pumpAndSettle();
    expect(readCursorRowZoomEnabled(), isTrue);
    expect(tester.widget<Slider>(magnification).value, 10);

    await tester.drag(magnification, Offset(-width, 0));
    await tester.pumpAndSettle();
    expect(zoom.value, 1);
    expect(readCursorRowZoomFactor(), 1);
    expect(find.text('Canvas Zoom: 1×'), findsOneWidget);
    expect(heightPercent.value, selectedHeight);
    expect(find.byType(CustomAlertDialog), findsOneWidget);
  });

  testWidgets('cursor row paints a full-width band at half the screen height',
      (tester) async {
    const width = 400;
    const height = 420;
    final recorder = ui.PictureRecorder();
    final canvas = Canvas(recorder);
    canvas.drawColor(const Color(0xFFFFFFFF), BlendMode.src);
    for (final (left, right, color) in [
      (155.0, 166.0, const Color(0xFF0000FF)),
      (214.0, 226.0, const Color(0xFFFF0000)),
      (229.0, 237.0, const Color(0xFF00FF00)),
      (238.0, 246.0, const Color(0xFFFF00FF)),
    ]) {
      canvas.drawRect(Rect.fromLTRB(left, 0, right, height.toDouble()),
          Paint()..color = color);
    }
    final picture = recorder.endRecording();
    final source = picture.toImageSync(width, height);
    picture.dispose();
    addTearDown(source.dispose);
    final key = GlobalKey();

    Future<ByteData> paint(int zoom,
        {double screenHeight = 480,
        int zoomHeightPercent = 50,
        bool enabled = true}) async {
      await tester.pumpWidget(MultiProvider(
        providers: [
          ChangeNotifierProvider<ImageModel>(create: (_) => _Frame(source)),
          ChangeNotifierProvider<CanvasModel>(create: (_) => _Canvas()),
          ChangeNotifierProvider<CursorModel>(create: (_) => _Cursor()),
        ],
        child: MediaQuery(
          data: MediaQueryData(size: Size(width.toDouble(), screenHeight)),
          child: Center(
            child: RepaintBoundary(
              key: key,
              child: SizedBox(
                width: width.toDouble(),
                height: height.toDouble(),
                child: ImagePaint(
                  ffiModel: _Peer(),
                  cursorRowZoomEnabled: enabled,
                  cursorRowZoom: zoom,
                  cursorRowZoomHeightPercent: zoomHeightPercent,
                ),
              ),
            ),
          ),
        ),
      ));
      final boundary =
          tester.renderObject<RenderRepaintBoundary>(find.byKey(key));
      return (await tester.runAsync(() async {
        final output = boundary.toImageSync();
        try {
          return await output.toByteData(format: ui.ImageByteFormat.rawRgba);
        } finally {
          output.dispose();
        }
      }))!;
    }

    int pixel(ByteData data, int x, int y) =>
        data.getUint32(4 * (y * width + x));

    final five = await paint(5);
    expect(pixel(five, 300, 91), 0xFF0000FF, reason: 'top inner edge');
    expect(pixel(five, 300, 329), 0xFF0000FF, reason: 'bottom inner edge');
    expect(pixel(five, 1, 210), 0x0000FFFF, reason: 'left edge');
    expect(pixel(five, 398, 210), 0xFF00FFFF, reason: 'right edge');
    expect(pixel(five, 271, 78), 0xFF0000FF,
        reason: 'upper curved transition');
    expect(pixel(five, 271, 342), 0xFF0000FF,
        reason: 'lower curved transition');
    expect(pixel(five, 242, 60), 0x00FF00FF, reason: 'outer upper transition');
    expect(pixel(five, 242, 360), 0x00FF00FF, reason: 'outer lower transition');
    expect(pixel(five, 242, 38), 0xFF00FFFF, reason: 'unzoomed above');
    expect(pixel(five, 242, 382), 0xFF00FFFF, reason: 'unzoomed below');

    final three = await paint(3);
    expect(pixel(three, 300, 91), 0x00FF00FF);
    expect(pixel(three, 300, 329), 0x00FF00FF);
    expect(pixel(three, 250, 78), 0xFF0000FF);
    expect(pixel(three, 250, 342), 0xFF0000FF);

    final taller = await paint(5, screenHeight: 600);
    for (final y in [70, 350]) {
      expect(pixel(five, 300, y), isNot(0xFF0000FF));
      expect(pixel(taller, 300, y), 0xFF0000FF,
          reason: 'screen height changes the band even at the same canvas size');
    }
    final shorter = await paint(5, zoomHeightPercent: 25);
    for (final y in [110, 310]) {
      expect(pixel(five, 300, y), 0xFF0000FF);
      expect(pixel(shorter, 300, y), isNot(0xFF0000FF));
    }
    expect(pixel(shorter, 271, 138), 0xFF0000FF);
    expect(pixel(shorter, 271, 282), 0xFF0000FF);
    final ten = await paint(10);
    expect(pixel(ten, 380, 210), 0xFF0000FF);
    expect(pixel(ten, 300, 210), 0xFFFFFFFF);

    final unzoomed = await paint(1);
    expect(pixel(unzoomed, 300, 210), 0xFFFFFFFF);
    expect(pixel(unzoomed, 220, 210), 0xFF0000FF);
    final disabled = await paint(10, enabled: false);
    expect(pixel(disabled, 380, 210), pixel(unzoomed, 380, 210));
  });
}
