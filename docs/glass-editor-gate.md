# 24 m 玻璃连廊：导入与游戏验收

跟踪 [#2](https://github.com/YansongG-HKU/CS2-Skybridge-Assets/issues/2)。本页为 [#6](https://github.com/YansongG-HKU/CS2-Skybridge-Assets/pull/6) 的五件几何候选提供可核验记录，不发布资产，不把 Blender 回读或表单通过称为游戏通过。

## 先核对输入

```sh
python tools/check_glass_gate.py --self-test
python tools/check_glass_gate.py
python tools/check_glass_gate.py --template > glass-editor-run.json
```

默认只读检查 `prototypes/glass-isolation` 五件 FBX 的 SHA-256、文件集合和 FBX 头。三角数是和固定离线回读记录对账，不是脚本重新解析网格。输出的 FBX 版本号是观察值；不改扩展名冒充兼容版，也不以版本号单独判定游戏可导入。近档桥身/玻璃 288+24、中档 192+24、远档 144；远档与原来的不透明占位内容相同，未完成透明切换。五件几何是候选，不是运行包。

## 最小 Editor 试件

1. 固定目标游戏构建、播放集、天气、画质、路型、两侧入口和贴图候选。先在干净测试图用已知可放置、可通行的原版对照核实路、人行和模拟本来就能用。试件和对照用独立导入目录、独立身份；不改原版 prefab。不要把工作站绝对路径、Import Seed 或带个人资料的存档提交到公开仓。
2. 在相同近/中/远机位比较「同一桥身不带玻璃」与「桥身 + 原生 `_Gls`」；两侧斜视，保留窗后的固定辨识物，逐档各做日与夜。先查后墙遮挡、法线、UV、原生材质、背面和远档占位，再考虑厚度。现有玻璃是 65 mm 双面侧壳；若显示发黑或重复反射，以同枢轴、同 UV 的独立单面样件作单变量对照；不预设其结果，也不覆盖原件。
3. 过滤本轮 Asset Importer 和 Editor 日志；核对被实际放置及选中的根 prefab、两端接口、可见碰撞边界、桥下车流、附着关系和删除回退。固定同一路型，记录从路面到限制下缘的最小净高以及限制构件，不用效果图读数。夜间检查需要区分发光外观和实际路面照明。记录保存退出后冷启动差异。
4. 只在提供步行功能时标为可通行。测试连接两个出口的 A→B、B→A，引导真实路径穿过桥面而不是外侧地面绕行；断开桥端再跑同一组起终点作为负对照，验证先前经过的桥段不再可走，而不是要求整个街区没有其他道路。冷启动重做双向。不能做出这些证据则保持装饰标签。

逐项填写状态 `pass`／`fail`／`not_run`。如有实测，填入游戏构建、播放集、试场、路型、根 prefab、两端、机位和测试人（可用代号），并录入脚本打印的候选记录哈希。每个已观察项给出脱敏证据名或仓库可见、获准的链接。完成后执行：

```sh
python tools/check_glass_gate.py --editor-record glass-editor-run.json
```

退出码 1 表示文件或记录无效；2 表示记录可读但仍有必测项不通过；0 表示本次请求的离线检查或结构检查完成。记录验证**不检查画面的真伪、寻路或发布许可**。如生成本地运行包，另记 `.cok` 与配套 `.cok.cid` 的字节、SHA-256 和实际加载依赖；不上传、不清理原包。

## 后续原型

- [#5 错层](https://github.com/YansongG-HKU/CS2-Skybridge-Assets/pull/5)：先通过同高控制，再用对应标高的两端分别验证坡道路径、桥底和重开；不能把同高控制成绩继承给错层版本。
- [#3 L/T 接点](https://github.com/YansongG-HKU/CS2-Skybridge-Assets/issues/3)：对每对端点记录预期方向与反向；给不存在的连接一个负例。
- [#4 双层与花园](https://github.com/YansongG-HKU/CS2-Skybridge-Assets/issues/4)：上下通路须分别验证，并查禁止跨层捷径；花园必须保留全长连续通道，局部断面够宽不是全程可通行。

参考：[Paradox 官方自定义资产开发日志](https://www.paradoxinteractive.com/games/cities-skylines-ii/news/adding-custom-assets)。Herald Towers 只作隔离外观对照，不随包、不当依赖、不用它的实测代替本资产。
