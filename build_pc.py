#!/usr/bin/env python3
import argparse
import filecmp
import importlib.util
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile
import tomllib


ROOT = Path(__file__).resolve().parent
INSTALL_DIR = ROOT / "dist/windows-x64"
TOOLS = ROOT / "target/pc-tools"
TRIPLET = "x64-windows-static"
BRIDGE_FILES = (
    "flutter/lib/generated_bridge.dart",
    "flutter/lib/generated_bridge.freezed.dart",
    "src/bridge_generated.rs",
    "src/bridge_generated.io.rs",
)


def find_flutter(sdk):
    if sdk:
        flutter = Path(sdk).resolve() / "bin/flutter.bat"
        return flutter if flutter.is_file() else None
    on_path = shutil.which("flutter")
    if on_path:
        return Path(on_path).resolve()
    flutter = (
        Path(tempfile.gettempdir())
        / "rustdesk-flutter-3.24.5/flutter/bin/flutter.bat"
    )
    return flutter if flutter.is_file() else None


def run(cmd, cwd, env):
    command = [str(arg) for arg in cmd]
    print(f"+ {subprocess.list2cmdline(command)}", flush=True)
    subprocess.run(command, cwd=cwd, env=env, check=True)


def has_visual_studio():
    program_files = os.getenv("ProgramFiles(x86)")
    if not program_files:
        return False
    vswhere = Path(program_files) / "Microsoft Visual Studio/Installer/vswhere.exe"
    if not vswhere.is_file():
        return False
    result = subprocess.run(
        [str(vswhere), "-latest", "-products", "*", "-version", "16.0",
         "-requires", "Microsoft.VisualStudio.Component.VC.Tools.x86.x64",
         "Microsoft.VisualStudio.Component.VC.CMake.Project",
         "-property", "installationPath"],
        capture_output=True,
    )
    return result.returncode == 0 and bool(result.stdout.strip())


def prepare_vcpkg(configured_root, env):
    executable = shutil.which("vcpkg") if not configured_root else None
    managed = not configured_root and not executable
    if managed:
        root = TOOLS / "vcpkg"
        if not root.exists():
            manifest = json.loads((ROOT / "vcpkg.json").read_text(encoding="utf-8"))
            baseline = manifest["vcpkg-configuration"]["default-registry"]["baseline"]
            with tempfile.TemporaryDirectory(dir=TOOLS) as temporary:
                checkout = Path(temporary) / "vcpkg"
                run(
                    ["git", "clone", "--filter=blob:none", "--no-checkout",
                     "https://github.com/microsoft/vcpkg.git", checkout],
                    ROOT, env,
                )
                run(["git", "checkout", "--detach", baseline], checkout, env)
                checkout.rename(root)
        if not (root / "vcpkg.exe").is_file():
            run([root / "bootstrap-vcpkg.bat", "-disableMetrics"], root, env)
    else:
        root = Path(configured_root).resolve() if configured_root else Path(executable).resolve().parent

    env["VCPKG_ROOT"] = str(root)
    # hwcodec reads VCPKG_ROOT/installed even when VCPKG_INSTALLED_ROOT is set.
    installed = (root / "installed").resolve()
    if not managed:
        existing = Path(env.get("VCPKG_INSTALLED_ROOT") or installed).resolve()
        if not (existing / TRIPLET / "lib").is_dir() or not all(
            (installed / TRIPLET / file).is_file()
            for file in ("include/libavcodec/avcodec.h", "lib/avcodec.lib")
        ):
            raise FileNotFoundError(f"指定的 vcpkg 缺少 {installed / TRIPLET} 中的构建依赖。")
        env["VCPKG_INSTALLED_ROOT"] = str(existing)
        return

    env["VCPKG_INSTALLED_ROOT"] = str(installed)
    run(
        [root / "vcpkg.exe", "install", "--triplet", TRIPLET,
         "--host-triplet", TRIPLET, f"--x-install-root={installed}"],
        ROOT, env,
    )


def prepare_brotli(env):
    if importlib.util.find_spec("brotli") is not None:
        return
    packages = TOOLS / f"python-{sys.version_info.major}.{sys.version_info.minor}"
    if not packages.is_dir():
        with tempfile.TemporaryDirectory(dir=TOOLS) as temporary:
            staged = Path(temporary) / "packages"
            run(
                [sys.executable, "-m", "pip", "install", "--target", staged,
                 "-r", ROOT / "libs/portable/requirements.txt"],
                ROOT, env,
            )
            staged.rename(packages)
    env["PYTHONPATH"] = os.pathsep.join(
        filter(None, (str(packages), env.get("PYTHONPATH")))
    )


def main():
    parser = argparse.ArgumentParser(
        description="编译 RustDesk Windows x64 Release 并输出 EXE 安装包。"
    )
    parser.add_argument("--flutter-sdk", type=Path, help="Flutter 3.24.5 SDK 目录")
    parser.add_argument("--vcpkg-root", type=Path, help="指定已有 vcpkg；省略时自动准备")
    parser.add_argument(
        "--bridge-dir",
        type=Path,
        help="解压后的 CI bridge-artifact 目录，默认用 libs/bridge-artifact",
    )
    args = parser.parse_args()
    if os.name != "nt" or platform.machine().lower() not in ("amd64", "x86_64"):
        parser.exit(2, "请在 Windows x64 上运行此脚本。\n")

    flutter = find_flutter(args.flutter_sdk or os.getenv("FLUTTER_ROOT"))
    vcpkg = args.vcpkg_root or os.getenv("VCPKG_ROOT")
    errors = []
    copies = []
    if not flutter:
        errors.append("找不到 Flutter 3.24.5；可用 --flutter-sdk 指定。")
    if not shutil.which("cargo"):
        errors.append("PATH 中缺少 Cargo。")
    if not shutil.which("git"):
        errors.append("PATH 中缺少 Git。")
    if vcpkg and not (Path(vcpkg) / "vcpkg.exe").is_file():
        errors.append(f"指定的 vcpkg 目录中没有 vcpkg.exe：{vcpkg}")
    if not has_visual_studio():
        errors.append(
            "请在 Visual Studio Installer 中补齐「使用 C++ 的桌面开发」工作负载，"
            "包括 MSVC x64/x86、C++ CMake 工具和 Windows SDK。"
        )
    if not (ROOT / "libs/hbb_common/Cargo.toml").is_file():
        errors.append("缺少 libs/hbb_common 子模块。")

    bridge = args.bridge_dir or ROOT / "libs/bridge-artifact"
    for filename in BRIDGE_FILES:
        target = ROOT / filename
        source = bridge / filename
        if target.is_file():
            if args.bridge_dir and source.is_file() and not filecmp.cmp(
                source, target, shallow=False
            ):
                errors.append(f"桥接文件内容冲突，未覆盖：{target}")
        elif source.is_file():
            copies.append((source, target))
        else:
            errors.append(f"缺少桥接文件：{filename}；可用 --bridge-dir 指定。")
    if errors:
        parser.exit(2, "Windows 构建未开始：\n  - " + "\n  - ".join(errors) + "\n")

    env = os.environ.copy()
    env["PATH"] = str(flutter.parent) + os.pathsep + env.get("PATH", "")
    env["CARGO_TARGET_DIR"] = str(ROOT / "target")
    env.pop("CARGO_BUILD_TARGET", None)
    for source, target in copies:
        with target.open("xb") as out, source.open("rb") as inp:
            shutil.copyfileobj(inp, out)

    runner = ROOT / "flutter/build/windows/x64/runner/Release"
    packer = ROOT / "libs/portable"
    with (ROOT / "Cargo.toml").open("rb") as manifest:
        version = tomllib.load(manifest)["package"]["version"]
    try:
        TOOLS.mkdir(parents=True, exist_ok=True)
        prepare_vcpkg(vcpkg, env)
        clang_bin = Path(env["VCPKG_ROOT"]) / "downloads/tools/clang/clang-15.0.6/bin"
        if not env.get("LIBCLANG_PATH") and (clang_bin / "libclang.dll").is_file():
            env["LIBCLANG_PATH"] = str(clang_bin)
        prepare_brotli(env)
        run([flutter, "pub", "get", "--enforce-lockfile"], ROOT / "flutter", env)
        run(
            [sys.executable, ROOT / "build.py", "--flutter", "--portable",
             "--skip-portable-pack", "--hwcodec", "--vram"],
            ROOT, env,
        )
        if not all((runner / f).is_file() for f in ("rustdesk.exe", "librustdesk.dll")):
            parser.exit(1, f"缺少 Windows Release 输出：{runner}\n")
        run(
            [sys.executable, packer / "generate.py", "-f", runner, "-o", packer,
             "-e", runner / "rustdesk.exe"],
            packer, env,
        )
    except subprocess.CalledProcessError as error:
        return error.returncode
    except OSError as error:
        parser.exit(1, f"Windows 构建失败：{error}\n")

    exe = ROOT / "target/release/rustdesk-portable-packer.exe"
    if not exe.is_file():
        parser.exit(1, f"打包器未生成安装文件：{exe}\n")
    INSTALL_DIR.mkdir(parents=True, exist_ok=True)
    installer = INSTALL_DIR / f"rustdesk-{version}-x64-install.exe"
    with tempfile.TemporaryDirectory(dir=INSTALL_DIR) as temporary:
        staged = Path(temporary) / installer.name
        shutil.copy2(exe, staged)
        staged.replace(installer)
    print(f"安装文件目录：{INSTALL_DIR}")
    print(f"安装文件：{installer}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
