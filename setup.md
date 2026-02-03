# Python環境構築手順（uv版）

本プロジェクトでは、高速なPythonパッケージマネージャーである **uv** を使用して環境構築を行います。

---

## 1. uvのインストール

まず、公式サイトの案内に従い `uv` をシステムにインストールします。

- **公式サイト**: [uv Installation Guide](https://docs.astral.sh/uv/getting-started/installation/)
- **Windows (PowerShell)**:
  以下のコマンドをコピーしてPowerShellに貼り付け、実行してください。

  ```powershell
  powershell -ExecutionPolicy ByPass -c "irm [https://astral.sh/uv/install.ps1](https://astral.sh/uv/install.ps1) | iex"

# プロジェクトの初期化（新しいフォルダが作成されます）
uv init <プロジェクト名>

# プロジェクトディレクトリへ移動
cd <プロジェクト名>

# 仮想環境（.venv）の作成
uv venv

# プログラムの実行確認
uv run python main.py

# 外部ライブラリ（requests）の追加
uv add requests