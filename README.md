# ue5_asset_exporter

Unreal Engine 5 のプロジェクト内にあるテクスチャアセットを一括でエクスポートする Python スクリプトです。

## 概要

指定した UE 仮想パス以下の `Texture2D` アセットをすべて検索し、PNG ファイルとしてローカルディスクに書き出します。

## 使い方

UE5 エディタの Python コンソール、または `-ExecutePythonScript` オプションで実行します。

```
python ue5_texture_export.py [UE仮想パス] [書き出し先パス]
```

### 引数

| 引数 | 説明 | 例 |
|------|------|----|
| `UE仮想パス` | エクスポート対象フォルダの UE 内パス | `/Game/DeepWaterStation/Textures` |
| `書き出し先パス` | PNG を保存するローカルディレクトリ | `C:/Exports/Textures` |

### 実行例

```
python ue5_texture_export.py /Game/DeepWaterStation/Textures C:/Exports/Textures
```

書き出し先ディレクトリが存在しない場合は自動的に作成されます。

## 動作環境

- Unreal Engine 5
- UE の組み込み Python 環境（`unreal` モジュールが必要）

## 出力

対象パス以下のすべての `Texture2D` アセットが `{アセット名}.png` として書き出し先フォルダに保存されます。
