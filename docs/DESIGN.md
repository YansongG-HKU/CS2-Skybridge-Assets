# 连桥设计矩阵与交付顺序

参考用于抽取设计机制，不等于复刻照片、尺寸或真实通行规则。

- [香港路政署：行人天桥及隧道](https://www.hyd.gov.hk/en/information_corner/hyd_factsheets/doc/e_Footbridges_and_Subways.pdf)：连续雨棚、裙楼端头、街道路口转折。
- [香港政府：公共行人天桥](https://www.info.gov.hk/gia/general/202505/21/P2025052100234.htm)：把升降机、坡道、接驳地面和周围建筑视为独立接口。
- [卡尔加里 +15 网络](https://www.calgary.ca/bike-walk-roll/plus-15-network.html)：封闭风雨连廊、办公楼端口与跨街组合。
- [明尼阿波利斯市：Skyway access](https://lims.minneapolismn.gov/Download/RCAV2/51409/Skyway-Access-Updated-Staff-Presentation.pdf)：入口和桥体分工，先测可达性再宣称连通。
- [PETRONAS Twin Towers](https://www.petronastwintowers.com.my/plan-your-visit/admission-ticketing/)：高位双塔连桥作为地标型用途，做原创桁架与双层变体。
- [CS2 官方导入流程](https://www.paradoxinteractive.com/games/cities-skylines-ii/news/adding-custom-assets)：实机测试依赖游戏主菜单 Editor，不能用离线渲染代替。

| 次序 | 结构变化 | 接口/玩法 |
|---|---|---|
| 01 OpenCanopy | 开放雨棚、侧栏杆 | 同高 16 m 裙楼与车站 |
| 02 GlassGallery | 封闭玻璃、连续窗框 | 同高 24 m 写字楼或医疗楼 |
| 03 HighTruss | 深钢桁架、长跨 | 高位 32 m 双塔，可适配不同端头 |
| 04 SplitLevel | 错层长缓坡/折返 | 不同楼层，楼梯和升降机各自可选 |
| 05 CornerJunction | L 形转角、T 形三端节点 | 车站、裙楼与商场组成网络 |
| 06 DoubleDeck | 双层、层间独立楼板 | 上下两条路线分别验收 |
| 07 GardenLink | 开放花园、局部遮荫 | 退台建筑、步道带留出净宽 |
| 08 BrickArcade | 砖石拱廊、短跨 | 校园、历史街区 |
| 09 ServiceLink | 实体侧壁、简洁箱梁 | 医院后勤、工业园 |

先统一端口与测试地图，再扩展跨长、桥面高度和桥端组合。普通变体先考虑 16/24/32 m 等演示尺寸，不宣称工程规范。24 m 玻璃桥先验证贴图/夜间与桥下净空；错层与双层须在寻路机制可验证后再承诺功能。
