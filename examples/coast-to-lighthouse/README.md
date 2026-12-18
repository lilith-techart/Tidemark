# 可复现样板：岩岸 → 栈桥 → 灯塔

![Blender 样板参考图](reference.png)

这是从空白文件搭建的小型 Blender 灰盒。岩体、木板、桩柱和灯塔均由脚本生成，不需要原 Tidemark 工程、外部素材或付费插件。它复现的是**生成、固定机位出图、独立回读验证**这一段工作流，不是原项目画面、UE 地图或可玩包。

## 从空目录生成

已在 Windows 的 Blender 2.93.18 测试。以下从本目录运行；若找不到 blender 命令，把它换成可执行文件的路径（PowerShell 用调用符 &）。建议使用新的输出目录。

```sh
blender -b --factory-startup --python-exit-code 1 --python build.py -- out render
blender -b out/coast.blend --python-exit-code 1 --python build.py -- out verify
```

1. 第一个命令以米为单位建模：固定随机种子生成岩岸，沿 X 轴铺设栈桥，最后接入灯塔平台。输出可编辑的 coast.blend、固定相机的 reference.png 和 check.txt。
2. 第二个命令在另一个 Blender 进程打开保存文件，重新检查 24 块木板、0.40 m 板间距、1.00 m 桥面标高、12 根桩柱、13 块岩石、塔、水面和相机。正常时终端与 check.txt 都会显示 PASS。
3. 打开 coast.blend 可单独编辑每个对象。材质与光照是 Workbench 预览，驱动或 Blender 版本不同可能带来像素差异。自动检查只覆盖表中的几何约束，不能替代接地、碰撞或可行走验收。

可选练习：在 Blender 中沿 X 移动一块 Plank 对象并另存副本，重新运行第二条命令（换副本路径），间距断言应失败。脚本与灰盒素材均为本样板原创，没有使用生产工程内容。
