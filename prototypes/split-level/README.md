# SplitLevel 24 m：错层缓坡连桥（离线原型）

桥长 24 m，横向桥面 4.20 m，双侧栏杆间名义净宽 3.74 m。两端各留 2 m 水平接驳段，中间 20 m 连续上升 1 m（5% 示意设计值）。门口中心分别是 `(-12,0,6.40)`、`(12,0,7.40)`，开口朝外，低侧桥底标高 5.84 m。标高按模型原点计算，不是实际道路净高。1 m 错层不是跨整层：例如 3.2 m 高差按同坡度需要 64 m 坡段，不含水平平台，更适合折返或楼侧独立竖向连接。

![SplitLevel 24 m Blender 几何预览](preview.jpg)

- Blender 4.3.2 三档重新导入：356 / 260 / 156 三角面。三档接口和边界一致，桥面为一段连通网格；沿 X 的 11 站分别验证桥面标高、桥面可通行带取样及桥底。压缩差异来自栏杆和立柱，不改坡度、踏面和出口高度。原点为零，UV 为体块检查用，不是最终材质展开。栏杆和桥面是独立封闭构件，游戏碰撞不靠这份几何自动生成。
- 运行 `blender -b -t 2 --python-exit-code 9 -P tools/build_split_level.py` 重建并回读，文件哈希见 manifest；生成器版本或 FBX 元数据变化可能改变再导出哈希。模型与预览为项目原创，不含现实项目模型、标识或贴图。设计参考：[Calgary Plus 15 指引](https://www-prd.calgary.ca/content/dam/www/transportation/roads/documents/road-maintenance/plus-15-design-guidelines.pdf)。不代表现实无障碍合规。
- 下一步：在同一地图对比同高基准、仅摆放和已绑定路径三种状态，确认跨错层双向通行以及重开后是否复现。另验低端道路净空、端口方向、碰撞和 LOD 切换。本包没有贴图、Prefab 或路径配置，未通过 Asset Editor 或游戏验收。
