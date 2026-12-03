# CS2 Skybridge Assets | 都市：天际线 II 楼间连桥

Modular skybridge assets for Cities: Skylines II: open canopies, enclosed glass links, steel trusses, and more.

原创模块化楼间连桥资产。目标是连接不同体量的办公楼、商场、车站、医院和校园建筑，不复刻真实地标，不依赖哥大或宾大资产。

**当前状态：三款离线几何原型。** 有近、中、远三档 FBX；没有正式材质、Prefab、碰撞体或经验证的寻路，也没有发布到 Paradox Mods。

| 首批 | 特征 | 游戏场景 | 原型跨长 |
|---|---|---|---:|
| OpenCanopy | 开放两侧、栏杆、错落屋面雨棚 | 商场、车站与裙楼 | 16 m |
| GlassGallery | 封闭玻璃侧墙、重复窗框、室内风雨连廊 | 写字楼、医院、冷地街区 | 24 m |
| HighTruss | 钢桁架、深腹杆、轮廓鲜明的长跨 | 双塔办公、会展与校园 | 32 m |

[首批原型预览](docs/preview.jpg) · [九个离线 FBX 与校验清单](prototypes/offline/) · [系列路线图与参考](docs/DESIGN.md) · [开发与验收规范](AGENTS.md)

在仓库根目录运行 `blender -b -t 2 --python-exit-code 1 --python tools/build_blockouts.py` 生成 9 个离线 FBX 并回读；文件输出到 `out/`，不自动发布。
