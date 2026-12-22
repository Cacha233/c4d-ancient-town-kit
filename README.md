# 古风街市生成器套件 · Cinema 4D

**v20 · 标准材质版 v01**　|　22 类生成器　|　70 个单件预设　|　3 组组合预设

用一套可编辑的预设搭建古风街市。可以从一栋楼开始，也可以整组取用双楼廊桥、高台梯廊或临水河埠。已在 Cinema 4D 2025.1.2 中验证，使用 C4D 标准渲染器，无需 Octane。

[**下载完整 C4D 工程与贴图（ZIP，658 MiB）**](https://github.com/Cacha233/c4d-ancient-town-kit/releases/download/v20-std.1/c4d-ancient-town-v20-standard-v01.zip)　·　[查看发布页](https://github.com/Cacha233/c4d-ancient-town-kit/releases/tag/v20-std.1)

也可在发布页的 **Assets** 中选择 `c4d-ancient-town-v20-standard-v01.zip`。GitHub 自动生成的 **Source code** 和仓库的 **Download ZIP** 均不含完整工程与贴图。

[浏览 73 个预设](预设图鉴.md)　·　[打开 AI 拼装手册](AI/README.md)　·　[查询参数索引](AI/catalog_v20.json)

## 组合预设

| I01　双楼接廊桥 | I02　高台接梯廊 | I03　河埠与小舟 |
| :---: | :---: | :---: |
| ![双楼接廊桥](预设预览/I01.png) | ![高台接梯廊](预设预览/I02.png) | ![河埠与小舟](预设预览/I03.png) |

## 快速开始

1. 将压缩包完整解压到同一目录。保留工程旁的 `tex/GF20_STD01/` 文件夹，里面有 160 张贴图。
2. 在浏览器中打开 `预设图鉴.html`，按名称、编号或参数名查找预设。图鉴与 73 张预览图可离线使用。
3. 用 Cinema 4D 打开 `房屋生成器_实验_古风生成器套件_v20_标准材质_v01.c4d`。在对象管理器中找到对应编号，将根对象和全部子级复制到工作场景。复制组合时选取最外层的 I 编号对象。
4. 在「用户数据」中调节尺寸与样式。将工作场景另存，连同贴图一起保留。手动使用时无需额外运行脚本。

## 脚本与 AI

解压后先读 [AI 拼装手册](AI/README.md)，再用 [预设索引](AI/catalog_v20.json) 查询编号和参数。[ancient_v20.py](AI/ancient_v20.py) 提供预设选择面板和 Python 接口，可在 C4D 脚本管理器中运行。

## 文件校验

完整工程包共 689,878,281 字节，约 658 MiB。SHA-256 校验值如下。

```text
2258a94084538e5b3a801f6db6de1e35ea905b7df09ff3448c3146f497cd56e7
```

第三方模型与贴图沿用各自的授权条件。本仓库未另行授予第三方素材的再分发许可。
