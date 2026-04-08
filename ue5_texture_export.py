import unreal
import sys
import os

if len(sys.argv) < 3:
    print("使い方: [UE仮想パス] [書き出し先パス]")
    print("例:     /Game/DeepWaterStation/Textures C:/Exports/Textures")
    sys.exit(1)

UE_PATH    = sys.argv[1]
OUTPUT_DIR = sys.argv[2]

os.makedirs(OUTPUT_DIR, exist_ok=True)

registry = unreal.AssetRegistryHelpers.get_asset_registry()
assets = registry.get_assets_by_path(UE_PATH, recursive=True)

task_list = []
for asset_data in assets:
    asset = asset_data.get_asset()  # ← ここを修正
    if not isinstance(asset, unreal.Texture2D):
        continue
    task = unreal.AssetExportTask()
    task.object   = asset
    task.filename = os.path.join(OUTPUT_DIR, asset.get_name() + ".png")
    task.automated = True
    task.replace_identical = True
    task_list.append(task)

unreal.Exporter.run_asset_export_tasks(task_list)
print(f"完了：{len(task_list)} 枚のテクスチャを書き出しました")