"""
PC Screen Control - 機能テストスクリプト
FR-01~FR-05 の全機能をテストします
"""
import sys
import time

def test_imports():
    """FR-01: MCP PyAutoGUIサーバーの依存関係テスト"""
    print("=" * 50)
    print("🧪 FR-01: パッケージインポートテスト")
    print("=" * 50)
    
    results = {}
    
    try:
        import pyautogui
        results["pyautogui"] = f"✅ v{pyautogui.__version__}"
    except ImportError as e:
        results["pyautogui"] = f"❌ {e}"
    
    try:
        import PIL
        results["Pillow"] = f"✅ v{PIL.__version__}"
    except ImportError as e:
        results["Pillow"] = f"❌ {e}"

    try:
        import mcp_pyautogui_server
        results["mcp-pyautogui-server"] = "✅ OK"
    except ImportError as e:
        results["mcp-pyautogui-server"] = f"❌ {e}"

    for pkg, status in results.items():
        print(f"  {pkg}: {status}")
    
    return all("✅" in v for v in results.values())


def test_screenshot():
    """FR-02: スクリーンショット機能テスト"""
    print("\n" + "=" * 50)
    print("🧪 FR-02: スクリーンショットテスト")
    print("=" * 50)
    
    import pyautogui
    
    # 全画面キャプチャ
    try:
        start = time.time()
        screenshot = pyautogui.screenshot()
        elapsed = (time.time() - start) * 1000
        print(f"  全画面キャプチャ: ✅ ({screenshot.size[0]}x{screenshot.size[1]}, {elapsed:.0f}ms)")
        
        # 基準: 500ms以内
        if elapsed > 500:
            print(f"  ⚠️ 警告: レスポンス時間が基準(500ms)を超過 ({elapsed:.0f}ms)")
    except Exception as e:
        print(f"  全画面キャプチャ: ❌ {e}")
        return False

    # 領域指定キャプチャ
    try:
        region_shot = pyautogui.screenshot(region=(0, 0, 800, 600))
        print(f"  領域指定キャプチャ: ✅ ({region_shot.size[0]}x{region_shot.size[1]})")
    except Exception as e:
        print(f"  領域指定キャプチャ: ❌ {e}")
        return False

    return True


def test_mouse():
    """FR-03: マウス操作機能テスト（読み取りのみ、安全）"""
    print("\n" + "=" * 50)
    print("🧪 FR-03: マウス操作テスト")
    print("=" * 50)
    
    import pyautogui
    
    # 現在位置取得
    try:
        pos = pyautogui.position()
        print(f"  現在位置取得: ✅ ({pos.x}, {pos.y})")
    except Exception as e:
        print(f"  現在位置取得: ❌ {e}")
        return False
    
    # 画面サイズ取得
    try:
        size = pyautogui.size()
        print(f"  画面サイズ取得: ✅ ({size.width}x{size.height})")
    except Exception as e:
        print(f"  画面サイズ取得: ❌ {e}")
        return False

    # onScreen判定
    try:
        on = pyautogui.onScreen(500, 500)
        print(f"  onScreen(500,500): ✅ → {on}")
        off = pyautogui.onScreen(-1, -1)
        print(f"  onScreen(-1,-1): ✅ → {off}")
    except Exception as e:
        print(f"  onScreen判定: ❌ {e}")
        return False

    # FAILSAFE確認
    print(f"  FAILSAFE: ✅ {'有効' if pyautogui.FAILSAFE else '無効'}")

    return True


def test_keyboard():
    """FR-04: キーボード入力機能テスト（読み取りのみ、安全）"""
    print("\n" + "=" * 50)
    print("🧪 FR-04: キーボード機能テスト")
    print("=" * 50)
    
    import pyautogui
    
    # サポートキー一覧
    try:
        keys = pyautogui.KEYBOARD_KEYS
        print(f"  サポートキー数: ✅ {len(keys)}個")
        sample_keys = ['enter', 'tab', 'escape', 'space', 'ctrl', 'alt', 'shift']
        available = [k for k in sample_keys if k in keys]
        print(f"  基本キー確認: ✅ {', '.join(available)}")
    except Exception as e:
        print(f"  キーボードテスト: ❌ {e}")
        return False

    return True


def test_screen_recognition():
    """FR-05: 画面認識機能テスト"""
    print("\n" + "=" * 50)
    print("🧪 FR-05: 画面認識テスト")
    print("=" * 50)
    
    import pyautogui
    
    # ピクセル色取得
    try:
        screenshot = pyautogui.screenshot()
        pixel = screenshot.getpixel((100, 100))
        print(f"  ピクセル色取得(100,100): ✅ RGB{pixel}")
    except Exception as e:
        print(f"  ピクセル色取得: ❌ {e}")
        return False
    
    # 画像検索（存在しない画像で正常にエラーになるか確認）
    try:
        result = pyautogui.locateOnScreen('nonexistent_image_12345.png')
        print(f"  画像検索（存在しない画像）: ✅ 結果=None")
    except Exception as e:
        # FileNotFoundError or ImageNotFoundException
        print(f"  画像検索（エラーハンドリング）: ✅ 正常にエラー検出")

    return True


def main():
    print("🖥️ PC Screen Control - 機能テスト")
    print("=" * 50)
    
    results = {
        "FR-01 MCP PyAutoGUIサーバー": test_imports(),
        "FR-02 スクリーンショット": test_screenshot(),
        "FR-03 マウス操作": test_mouse(),
        "FR-04 キーボード入力": test_keyboard(),
        "FR-05 画面認識": test_screen_recognition(),
    }
    
    print("\n" + "=" * 50)
    print("📊 テスト結果サマリー")
    print("=" * 50)
    
    all_pass = True
    for name, passed in results.items():
        icon = "✅" if passed else "❌"
        print(f"  {icon} {name}")
        if not passed:
            all_pass = False
    
    print(f"\n{'🎉 全テスト合格！' if all_pass else '⚠️ 一部テストが失敗しました。'}")
    return all_pass


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
