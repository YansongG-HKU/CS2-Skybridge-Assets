# 连桥与节点组件

本次覆盖11 座连桥及 16 件道具。候选共 209 个文件，含 84 个 FBX、98 张 PNG、27 份设置。
Blender 逐一回读了 84 个 FBX。11 组带有进一步观察项。**全套尚待游戏 Editor 导入和保存重载。**

[来源版本 4d01d55c](https://github.com/YansongG-HKU/CS2-Skybridge-Assets/commit/4d01d55c73a08126ef584010d74372e1d6a5a926) · [跟踪 #8](https://github.com/YansongG-HKU/CS2-Skybridge-Assets/issues/8) · [草稿 PR #9](https://github.com/YansongG-HKU/CS2-Skybridge-Assets/pull/9)

## 核查顺序

1. 按[来源清单](https://github.com/YansongG-HKU/CS2-Skybridge-Assets/blob/model-qa/20261226-strict/quality/20261226/source-ledger.json)核对纳入的文件及摘要。另校验了 0 份历史增量。旧版记录保留用于比对。
2. 查阅[模型表](https://github.com/YansongG-HKU/CS2-Skybridge-Assets/blob/model-qa/20261226-strict/quality/20261226/models.csv)、[窗面表](https://github.com/YansongG-HKU/CS2-Skybridge-Assets/blob/model-qa/20261226-strict/quality/20261226/windows.csv)、[玻璃、草地和水面表](https://github.com/YansongG-HKU/CS2-Skybridge-Assets/blob/model-qa/20261226-strict/quality/20261226/surfaces.csv)、[主体表面复核](https://github.com/YansongG-HKU/CS2-Skybridge-Assets/blob/model-qa/20261226-strict/quality/20261226/finishes.csv)、[汇总](https://github.com/YansongG-HKU/CS2-Skybridge-Assets/blob/model-qa/20261226-strict/quality/20261226/validation.json)。完整下载包在 `QA/` 提供相同记录。`models.csv` 中的 `directory` 给出相对路径，`observations` 给出复查项目。空表仅有表头。
3. 查看文件前后变化。桥体、玻璃、道具和整组实例分别计量。此处不套用校园建筑的主体预算。
4. 先用 GlassGallery 试验透光和净空，再按接口坐标逐件核对错层坡道、L/T 节点、栏杆和远景。按照[官方导入流程](https://www.paradoxinteractive.com/games/cities-skylines-ii/news/adding-custom-assets)选择项目、资产目录和匹配的预设。在隔离项目中保留相对目录、共享贴图和 `settings.json`。在跟踪单记录游戏版本、预设、导入日志、截图及保存重载结果。

11 座连桥按组件摆放。[原点与坐标](https://github.com/YansongG-HKU/CS2-Skybridge-Assets/blob/model-qa/20261226-strict/quality/20261226/assembly-placement.json)、[88 处挂件](https://github.com/YansongG-HKU/CS2-Skybridge-Assets/blob/model-qa/20261226-strict/quality/20261226/attachments.csv)及 [按实例计入的三档面数](https://github.com/YansongG-HKU/CS2-Skybridge-Assets/blob/model-qa/20261226-strict/quality/20261226/LOD-ledger.tsv) 需配套使用。按实装次数计，近、中、远分别为 20,455、12,913、9,463 个三角面。挂件原点与既有摆放相符，仍须实测通行、碰撞、净空与灯光。

设计和材质来自本项目。[原始说明](https://github.com/YansongG-HKU/CS2-Skybridge-Assets/blob/4d01d55c73a08126ef584010d74372e1d6a5a926/model-qa/20261224-0500/README.md) 记录了砖拱廊等方案的概念参考。

## 表面与遮挡

主体以调整表面前的版本作对照。在 25 个 512 像素视角和 32 个 640 像素视角中检查同向、局部距离不超过 0.02 毫米的重叠三角面。桥体另看下方。检查接近可见表层的采样点，标出基础色通道差至少 12 或法线差超过 5° 的冲突。同一视角中相同像素只计一次，再按视角和主体累计。

- 共检查 81 个主体层级，修订 12 个。上述冲突采样数由 24,336 降至 0。
- 修订处另用 96 个视角复测，桥体用 144 个。加测冲突 0 次。修订前后轮廓一致，深度变化超过 1 毫米的采样为零。部分加测视角用于修订取舍。
- 窗后正向支撑在 3 米内命中 0 / 0 个探针。没有窗面时两项均为零。遮挡、背面命中、透明过滤、地基和光照仍需实机复查。

## 逐档安放与修订记录

第二版按安放清单的 `Main`、`_LOD1`、`_LOD2` 键读取各档道具坐标。原预览曾在远景沿用近景的值。两者最大差约 0.00048 毫米。重新计算后，错层桥 6 盏灯的抽样间隙各变化 0.001 毫米。抽样值用于比较档位，不能用来证明完整表面接触。209 个模型文件和 66 张固定投影的校验值均不变。

## 下载与重建

仓库保存了[增量索引](https://github.com/YansongG-HKU/CS2-Skybridge-Assets/blob/model-qa/20261226-strict/quality/20261226/payload/index.json)和 `changes.zip.partNNN` 分片。分片需要匹配的输入，不能直接导入。维护者可在 [GitHub Releases](https://github.com/YansongG-HKU/CS2-Skybridge-Assets/releases) 查看未发布的草稿文件 `CS2-Skybridge-20261226-r2.zip`。草稿只供有相应仓库权限的协作者使用。

从[共用工具](https://github.com/YansongG-HKU/Columbia-CS2-Assets-Next/tree/model-qa/20261226-strict/tools/cs2_models)取同一分支的脚本，以下命令在该工具目录执行。`QUALITY` 表示此仓库的 `quality/20261226` 的实际路径。校验下载包需要 Python 3.11 或更新版本。独立地从 Git 获取索引，勿以包内索引自证。

```sh
python delivery.py QUALITY CS2-Skybridge-20261226-r2.zip
python replay.py verify QUALITY/payload Ready/Skybridge
```

第一条校验下载包中的每个模型文件和复核记录，第二条校验解压后的模型目录。若持有来源清单所列的 `reference/` 或 `separated/` 原件，在单独环境安装 `zstandard==0.25.0`。用包含这些目录的路径替代 `INPUT`，向不存在的 `OUTPUT` 恢复。

```sh
python replay.py restore QUALITY/payload INPUT OUTPUT
```

当前记录只覆盖文件与离线几何。游戏内表现、可玩性、帧耗与发布均待验证。
