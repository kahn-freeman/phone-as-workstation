#!/usr/bin/env python3
import argparse
import filecmp
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory, gettempdir
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parent
FLUTTER_PROJECT = ROOT / "flutter"
ABI = "arm64-v8a"
NATIVE_DIR = FLUTTER_PROJECT / "android/app/src/main/jniLibs" / ABI
BRIDGE_FILES = ("generated_bridge.dart", "generated_bridge.freezed.dart")
NATIVE_FILES = ("librustdesk.so", "libc++_shared.so")


def find_flutter(sdk, android_sdk):
    name = "flutter.bat" if os.name == "nt" else "flutter"
    if sdk is not None:
        executable = sdk / "bin" / name
        return str(executable.resolve()) if executable.is_file() else None

    executable = shutil.which("flutter")
    if executable:
        return executable
    if android_sdk:
        executable = android_sdk.parent / "flutter" / "bin" / name
        if executable.is_file():
            return str(executable)
    executable = Path(gettempdir()) / "rustdesk-flutter-3.24.5/flutter/bin" / name
    return str(executable) if executable.is_file() else None


def run(command, cwd, env):
    print(f"+ {subprocess.list2cmdline(command)}", flush=True)
    return subprocess.run(command, cwd=cwd, env=env).returncode


def build_local_release(command, env):
    print("未配置正式签名：本次 Release 使用本机 Android 调试证书。", flush=True)
    result = run([*command, "--config-only"], FLUTTER_PROJECT, env)
    if result:
        return result
    android = FLUTTER_PROJECT / "android"
    gradlew = android / ("gradlew.bat" if os.name == "nt" else "gradlew")
    with TemporaryDirectory(prefix="rustdesk-android-release-") as directory:
        init = Path(directory) / "signing.gradle"
        init.write_text(
            """gradle.beforeProject { project ->
    if (project.path == ':app') {
        project.plugins.withId('com.android.application') {
            project.extensions.getByName('androidComponents').finalizeDsl { android ->
                android.buildTypes.getByName('release').signingConfig =
                    android.signingConfigs.getByName('debug')
            }
        }
    }
}
""",
            encoding="utf-8",
        )
        return run(
            [str(gradlew), "--init-script", str(init), ":app:assembleRelease",
             "-Ptarget-platform=android-arm64", "-Ptarget=lib/main.dart",
             "-Ptree-shake-icons=true", "-Ptrack-widget-creation=false"],
            android,
            env,
        )


def main():
    parser = argparse.ArgumentParser(
        description="Build the RustDesk Android ARM64 APK (debug by default).",
        epilog="Use matching CI bridge and native artifacts. This script does not "
        "generate bridges, build Rust libraries, or install SDK components.",
    )
    parser.add_argument("--android-sdk", type=Path, help="Android SDK root (API 36)")
    parser.add_argument("--flutter-sdk", type=Path, help="Flutter 3.24.5 SDK root")
    parser.add_argument(
        "--bridge-dir",
        type=Path,
        help="Root of the extracted CI bridge-artifact (contains flutter/lib)",
    )
    parser.add_argument(
        "--native-dir", type=Path, help="Directory holding both ARM64 .so files"
    )
    parser.add_argument(
        "-release", "--release", action="store_true",
        help="Build a release APK (use the local debug certificate if key.properties is absent)",
    )
    args = parser.parse_args()
    sdk = args.android_sdk or os.getenv("ANDROID_HOME") or os.getenv("ANDROID_SDK_ROOT")
    if not sdk and os.name == "nt" and Path("D:/Apps/Android/SDK").is_dir():
        sdk = "D:/Apps/Android/SDK"
    sdk = Path(sdk).resolve() if sdk else None
    flutter = find_flutter(args.flutter_sdk, sdk)
    errors = []
    copies = []

    if not flutter:
        errors.append("找不到 Flutter 3.24.5；可用 --flutter-sdk 指定目录。")
    if sdk and not (sdk / "platforms/android-36/android.jar").is_file():
        errors.append(f"{sdk} 缺少 Android SDK Platform 36。")
    if not shutil.which("cargo"):
        errors.append("PATH 中缺少 Cargo（Android Gradle 需要）。")
    if not (ROOT / "libs/hbb_common/Cargo.toml").is_file():
        errors.append("缺少 libs/hbb_common。请在完整 Git 检出中初始化子模块。")

    def require_files(names, destination, source):
        missing = []
        for name in names:
            target = destination / name
            supplied = source / name if source is not None else target
            if not supplied.is_file():
                missing.append(name)
            elif target.is_file():
                if not filecmp.cmp(supplied, target, shallow=False):
                    errors.append(f"文件内容不同，请手动确认：{target.relative_to(ROOT)}")
            else:
                copies.append((supplied, target))
        if missing:
            location = source or destination.relative_to(ROOT)
            errors.append(f"{location} 缺少：{', '.join(missing)}")

    bridge_source = args.bridge_dir / "flutter/lib" if args.bridge_dir else None
    require_files(BRIDGE_FILES, FLUTTER_PROJECT / "lib", bridge_source)
    require_files(NATIVE_FILES, NATIVE_DIR, args.native_dir)
    if errors:
        parser.exit(2, "Android 构建未开始：\n  - " + "\n  - ".join(errors) + "\n")

    for source, target in copies:
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)

    env = os.environ.copy()
    if sdk:
        env["ANDROID_HOME"] = env["ANDROID_SDK_ROOT"] = str(sdk)
    if os.name == "nt" and env.get("JAVA_HOME"):
        jdk = Path(env["JAVA_HOME"])
        gradle_opts = env.get("GRADLE_OPTS", "")
        # Flutter may launch Gradle with Android Studio's newer JDK, ignoring JAVA_HOME.
        if "-Dorg.gradle.java.home=" not in gradle_opts and (jdk / "bin/javac.exe").is_file():
            env["GRADLE_OPTS"] = (
                f'{gradle_opts} "-Dorg.gradle.java.home={jdk.resolve().as_posix()}"'.strip()
            )
    mode = "release" if args.release else "debug"
    result = run([flutter, "pub", "get", "--enforce-lockfile"], FLUTTER_PROJECT, env)
    if result:
        return result
    command = [flutter, "build", "apk", f"--{mode}", "--target-platform", "android-arm64", "--no-pub"]
    if args.release and not (FLUTTER_PROJECT / "android/key.properties").is_file():
        result = build_local_release(command, env)
    else:
        result = run(command, FLUTTER_PROJECT, env)
    if result:
        return result

    apk = FLUTTER_PROJECT / "build/app/outputs/flutter-apk" / f"app-{mode}.apk"
    if not apk.is_file():
        parser.exit(1, f"Build did not create the expected APK: {apk}\n")
    with ZipFile(apk) as archive:
        if not all(f"lib/{ABI}/{name}" in archive.namelist() for name in NATIVE_FILES):
            parser.exit(1, f"APK does not contain both RustDesk ARM64 libraries: {apk}\n")

    metadata = FLUTTER_PROJECT / "build/app/outputs/apk" / mode / "output-metadata.json"
    try:
        outputs = json.loads(metadata.read_text(encoding="utf-8"))["elements"]
        version = next(output["versionName"] for output in outputs
                       if output["outputFile"] == apk.name)
    except (OSError, ValueError, KeyError, TypeError, StopIteration):
        parser.exit(1, f"无法从 Gradle 构建结果读取 APK 版本号：{metadata}\n")
    if not isinstance(version, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._+\-]*", version):
        parser.exit(1, f"APK 版本号不能用于文件名：{version!r}\n")

    output_dir = ROOT / "dist/android"
    output = output_dir / f"rustdesk-{version}-arm64-{mode}.apk"
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=output_dir) as directory:
            staged = Path(directory) / output.name
            shutil.copy2(apk, staged)
            staged.replace(output)
    except OSError as error:
        parser.exit(1, f"APK 复制失败：{error}\n")
    print(f"APK_DIR: {output_dir}")
    print(f"APK: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
