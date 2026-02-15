# PC Screen Control - Antigravity MCP 統合

AntigravityのAIがPCの画面を操作できるようにするための機能。  
`mcp-pyautogui-server` を使用して、マウス操作、キーボード入力、スクリーンショット、画面認識を実現。

## できること

| 機能 | 説明 |
|------|------|
| 📸 スクリーンショット | 画面全体/指定領域のキャプチャ |
| 🖱️ マウス操作 | クリック、ドラッグ、移動、位置取得 |
| ⌨️ キーボード入力 | 文字入力、キー押下、ホットキー |
| 👁️ 画面認識 | ピクセル色取得、画像パターン検索 |

## セットアップ

```bash
python setup_screen_control.py
```

## テスト

```bash
python test_screen_control.py
```

## 安全機能

- **FAILSAFE**: マウスを画面左上(0,0)に移動すると全操作が即時停止
- **PAUSE**: 操作間に自動待機（0.1秒）

## MCP設定

`mcp_config.json` に以下が追加済み:

```json
{
  "pyautogui": {
    "command": "python",
    "args": ["-m", "mcp_pyautogui_server"]
  }
}
```

Antigravityを再起動すると有効化されます。
