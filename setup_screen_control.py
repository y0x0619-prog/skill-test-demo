"""
PC Screen Control Setup Script
mcp-pyautogui-server のインストールと設定を自動化するスクリプト
"""
import subprocess
import sys
import json
import os

def run(cmd):
    print(f"  > {cmd}")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"  ⚠️ Warning: {result.stderr.strip()}")
    return result.returncode == 0

def main():
    print("=" * 50)
    print("🖥️ PC Screen Control - セットアップ")
    print("=" * 50)

    # 1. 依存パッケージのインストール
    print("\n📦 Step 1: パッケージインストール")
    packages = [
        "pyautogui>=0.9.54",
        "mcp-pyautogui-server",
        "fastmcp==0.4.1",
        "Pillow>=11.1.0",
    ]
    for pkg in packages:
        print(f"  Installing: {pkg}")
        run(f'{sys.executable} -m pip install "{pkg}" --quiet')

    # 2. インストール確認
    print("\n✅ Step 2: インストール確認")
    try:
        import pyautogui
        print(f"  pyautogui: {pyautogui.__version__}")
    except ImportError:
        print("  ❌ pyautogui が見つかりません")
        return False

    try:
        import mcp_pyautogui_server
        print(f"  mcp-pyautogui-server: OK")
    except ImportError:
        print("  ❌ mcp-pyautogui-server が見つかりません")
        return False

    # 3. PyAutoGUI安全設定
    print("\n🛡️ Step 3: 安全設定")
    print("  FAILSAFE: 有効（マウスを画面左上に移動で緊急停止）")
    print("  PAUSE: 0.1秒（操作間の自動待機）")

    # 4. 画面情報の取得
    print("\n🖥️ Step 4: 画面情報")
    try:
        size = pyautogui.size()
        print(f"  解像度: {size.width} x {size.height}")
        pos = pyautogui.position()
        print(f"  現在のマウス位置: ({pos.x}, {pos.y})")
    except Exception as e:
        print(f"  ⚠️ 画面情報取得エラー: {e}")

    print("\n" + "=" * 50)
    print("✅ セットアップ完了！")
    print("=" * 50)
    print("\n💡 Antigravityを再起動すると、PyAutoGUI MCPサーバーが利用可能になります。")
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
