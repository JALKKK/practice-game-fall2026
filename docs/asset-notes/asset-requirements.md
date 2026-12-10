# 《大实践》素材盘点与灰盒需求对照

**现有 37 张原图。** 五章灰盒的 9 个基础场景视图中，8 个能找到同地点画面。11 个角色身份中，9 个有独立透明立绘。六道听证题的配图均已齐备。最需要补的是**社区活动中心门外的傍晚外景、候选地四点调查底图**，以及供水地图和四个设施之间的对应关系。

逐张核对了原始素材压缩包和当前游戏的 62 个运行节点。下文的“已有”指原图可供使用。当前游戏仍显示黑白灰占位，本次整理的原图放在本文同目录。点击表内文件名可看原图，也可先看三张缩略总览。[场景总览](../../assets/thumbnails/scenes.jpg) · [人物总览](../../assets/thumbnails/characters.jpg) · [听证插图与指标总览](../../assets/thumbnails/hearing.jpg)

## 按灰盒需求看覆盖

| 灰盒需要什么 | 现有素材 | 接入前还差什么 |
| --- | --- | --- |
| 9 个基础场景视图 | 8 个地点有图。车内、县会议室、水务会议室等画面自带人物 | 社区活动中心门外傍晚缺图。酒店仅有夜景，清晨与听证会上午共用时会露出月亮 |
| 11 个角色身份 | 9 张全身透明 PNG，均为 1024 × 1536 | `PLAYER` 和 `DRIVER` 缺独立立绘。主角可沿用第一人称姓名牌，司机可沿用车内画面。只有要单独显示或高亮人物图时才需要补绘 |
| 2 张调查地图，各有 4 个热点 | 一张供水纸图可改用，一张候选地远景可作现场背景 | 候选地缺可定位四处物件的底图，供水图需把四类设施逐一定位。两张地图均要保留已读标记、详情层和完成进度 |
| 6 道听证题、4 项指标 | 6 张题图逐题对应。四个白色指标图形在同一张透明 PNG 内 | 将指标拆成四个图标或按区域显示，配深色底。题干、选项、分数和反馈继续由游戏渲染 |
| 4 个结局 | A/B/C/D 各有一张插画，可共用同一结算页 | A 图已画出建成设施，剧本此时仅“附条件批准”。若作当前状态图，宜改为筹备现场。保留原图时可作为未来设想 |
| 通用界面与终章探索 | 功能已有线框，人物和插画可以复用 | 对白、文档、地图、选择、结算等界面还需定样式。终章空地已有静态远景，真正的 3D 自由探索另需场景资源 |

## 场景原图 · 21 张

场景均为不透明横版 PNG，宽 1670–1672、高 941 像素，接近 16:9。下表覆盖全部 21 张，包含可复用背景、过场和结局插画。

| 灰盒位置 | 原图 | 画面识别与使用判断 |
| --- | --- | --- |
| 第 1 章开场 `S00-01-I01`，第 5 章离开 `S05-03` | [飞机客舱](../../assets/source/scenes/airplane-cabin.png) · [离开图森](../../assets/source/scenes/tucson-departure.png) | 客舱窗边有电脑，可承载开篇邮件和收尾旁白。飞机起飞外景适合作为离场切镜 |
| 第 1 章车内 `S00-02` | [前往会面地点的车内](../../assets/source/scenes/car-interior.png) | 驾驶座已有司机侧影，可直接用姓名牌标识发言人 |
| 第 1、3 章县方会面 `S00-03-A`、`S02-02-A` | [县经济发展部门会议室](../../assets/source/scenes/county-economic-development-room.png) · [县政府门口](../../assets/source/scenes/county-office-entrance.png) | 会议室自带多人和项目投影，适合全景。门口是县政府外景，可作抵达过场 |
| 第 1 章勘探 `S00-04-A`、`S00-04-B`，第 5 章重访 `S05-02` | [候选地现场](../../assets/source/scenes/field.png) | 荒地、仙人掌、远处房屋和电杆。两次到访可复用，画面中难以辨认规划供水接入点。 |
| 第 2 章水务会面 `S01-01-A` 至调查后汇合 | [水务部门会议室](../../assets/source/scenes/water-department-room.png) | 人物已坐在桌后。墙面有英文“COUNTY”，剧本角色是市水务联系人，正式使用时可裁去或校正机构字样 |
| 第 2 章地图 `S01-03-I01` | [供水基础设施地图](../../assets/source/scenes/water-infrastructure-map.png) · [地图导入](../../assets/source/scenes/map-introduction.png) | 前者是桌上倾斜的图森用水分区图，地图区有三个未标名水滴。后者是美国州级概览，适合交代区位 |
| 第 2–5 章酒店，如 `S01-04-INTRO`、`S02-01-A`、`S02-05-A`、`S04-01-A`、`S05-01` | [酒店房间](../../assets/source/scenes/hotel-room.png) | 台灯、电脑、窗外月亮，适合写报告和晚间讨论。清晨来电、听证前上午可补日景，或裁开夜窗 |
| 第 3 章说明会及自由交谈 `S02-03-A`、`D02-A` 至 `D02-D` | [社区活动中心](../../assets/source/scenes/community-center.png) · [单独角色交谈背景](../../assets/source/scenes/community-conversation.png) · [抗议人群](../../assets/source/scenes/community-protest.png) | 分别为会场全景、空座与出口、室内举牌人群。空座背景最适合叠加单人立绘。三张都在室内，`S02-04-A`、`S02-04-B` 的门外通话仍缺傍晚外景 |
| 第 3 章来电与新闻 `S02-01-A`、`S02-01-I01` | [一条新闻](../../assets/source/scenes/news-call.png) · [新闻报道导入](../../assets/source/scenes/news-broadcast.png) | 第一张是手机来电特写，屏上写“Boss”，本场来电者是县负责人。第二张是迈阿密 G20 电视新闻，与图森项目报道主题不符。新闻弹窗应显示剧本原题、摘要和四条评论 |
| 第 4 章听证、结算 `S04-05-A`、`S04-06-I` | [市政会议厅](../../assets/source/scenes/city-hearing-hall.png) | 讲台、听众和听证投影都已入画。适合作为会场全景和题卡下方背景 |
| 可选开篇过场 | [导入 公司背景](../../assets/source/scenes/company-office.png) | 公司办公室群像，墙上带公司字样。当前五章从飞机上收邮件起步，公司办公室无独立剧情节点 |
| 第 5 章结局 `S05-03-ENDING` | [结局A](../../assets/source/scenes/ending-a.png) · [结局B](../../assets/source/scenes/ending-b.png) · [结局C](../../assets/source/scenes/ending-c.png) · [结局D](../../assets/source/scenes/ending-d.png) | A 已建园区，对应《沙漠中的机器》，需处理建设进度。B 空地对应《等待中的土地》。C 否决项目的发布会对应《另一种未来》。D 航线地图对应《下一个目的地》，可作去向示意 |

## 人物原图 · 9 张

九张都是有真实透明通道的单姿态全身立绘。头像、提问者小图可从同一张裁出。对白当前靠发言高亮区分角色，一人一张即可覆盖这个状态。

| 出场场合 | 已有的角色与原图 | 可复用位置 |
| --- | --- | --- |
| 县方与水务 | [COUNTY 县负责人](../../assets/source/characters/COUNTY.png) · [LIAISON 项目联络员](../../assets/source/characters/LIAISON.png) · [WATER 市水务联系人](../../assets/source/characters/WATER.png) | 谈判、勘探、水务会谈、听证与故地重访。电话可复用头像与姓名牌 |
| 公司 | [HQ 总部负责人](../../assets/source/characters/HQ.png) · [ENGINEER 工程师](../../assets/source/characters/ENGINEER.png) | 远程会议、工程简报、听证前准备。邮件发件人可复用头像 |
| 社区 | [RESIDENT 居民](../../assets/source/characters/RESIDENT.png) · [ENV 环保人士](../../assets/source/characters/ENV.png) · [REPORTER 地方记者](../../assets/source/characters/REPORTER.png) · [SUPPORTER 本地经营者](../../assets/source/characters/SUPPORTER.png) | 第 3 章四条交谈支线，第 4 章提问者标识。居民在第 1、3 题可共用同一头像 |

## 听证原图 · 6 张题图与 1 张指标合图

原始素材集中归档为 `hearing-cards/`。六张题图均为 1254 × 1254 的透明边缘 PNG，可放在 `I04-01` 的题卡正文旁。

| 题号与提问者 | 原图与画面 | 对应议题 |
| --- | --- | --- |
| Q01 居民 | [01 · 住家水龙头、机房与水滴](../../assets/source/hearing-cards/question-01.png) | 生活用水与企业需求的优先顺序 |
| Q02 环保人士 | [02 · 管道向河道出水](../../assets/source/hearing-cards/question-02.png) | 生态河道补水与再生水分配 |
| Q03 居民 | [03 · 沟槽、管道与挖掘机](../../assets/source/hearing-cards/question-03.png) | 新增供水管道由谁付钱 |
| Q04 市水务联系人 | [04 · 流量表与告警图表](../../assets/source/hearing-cards/question-04.png) | 实际用水超出约定后的处理 |
| Q05 地方记者 | [05 · 摄像机、发言席与文件](../../assets/source/hearing-cards/question-05.png) | 公共资源条款何时公开 |
| Q06 本地经营者 | [06 · 工人、店铺与采购清单](../../assets/source/hearing-cards/question-06.png) | 本地企业参与采购的机会 |

[数值图标](../../assets/source/hearing-cards/metric-icons.png)是 2172 × 724 的透明横条。由左至右可对应社区 C（人群）、环境 E（树）、政府 G（政府建筑）、企业 B（楼宇）。图标是白色，深底预览见[听证总览](../../assets/thumbnails/hearing.jpg)。题卡、听证结算和最终结局可共享这四个图标，名称和实时数值保留为文字。

## 交互界面还需要什么

| 可定位的界面 | 目前已有 | 视觉工作 |
| --- | --- | --- |
| 固定舞台、`DialogueBox`、`DebugBar` | 44 个对白节点共用文本框，已有打字机、系统提示、顶部跳关和结局模拟 | 定人物站位、发言高亮、姓名牌、句数、补全与推进状态。对白框占节点舞台 32%，在 1280×720 和 1920×1080 下均应留出固定按钮 |
| `DocumentModal`、`ModalFrame` | 7 个文档节点覆盖邮件、保密协议、拒签返回、资料、报告和新闻 | 共用弹窗，区分标题、元信息、评论、附件及签署状态。高度上限为舞台 85%，长文可独立滚动 |
| `HubMenu` | 县方提问、水源调查、社区交谈三组菜单。社区人物头像已有来源 | 定选项、已读、未读、结束、悬停及键盘焦点样式 |
| 候选地地图 `S00-04-I01` | 荒地远景可作参考 | 准备能识别道路、地形、输电设施和规划供水接入点的底图。现有热点依次在 (24%,25%)、(73%,25%)、(27%,70%)、(72%,70%) |
| 供水地图 `S01-03-I01` | 已有区域水资源图 | 为 CAP 输水与回灌、地下水井与含水层、再生水处理与管网、市政供水管网各定一处。灰盒坐标依次为 (25%,25%)、(75%,25%)、(25%,70%)、(75%,70%)。两张图共用热点、已读进度和调查详情层 |
| 管线规划 `S01-03-I02`、工程简报 `S02-05-I01` | 已有 SVG 连线和文字简报 | 管线要表现三个端点、选中、连错、短期实线和长期虚线。简报要区分输入、待处理项和“待评估”状态 |
| 听证与结算 `I04-01`、`S04-06-I` | 题图、指标图形齐备 | 题卡还需题号、查看资料、A/B 选择、提交锁定、反馈、分值变化的布局。结算要容纳六条答复和分支字母 |
| 终章 `S05-01-MAIL`、`S05-02-EXPLORE`、`S05-03-ENDING` | 四张结局图、四封动态邮件、空地静态背景 | 邮件和结局页均展示本轮六条决策记录。结局页还要留出名单、滚动区和重新开始按钮。空地探索当前可以跳过，制作可行走版本才需要 3D 模型与场景 |

## 灰盒存档

| 项目 | 记录 |
| --- | --- |
| 存档版本 | 2026-12-08，五章对白优化版，接入美术前 |
| 本地 Git | `main` 提交 `fcda6bb48aa331a2eabfd310327d6a080ab1b58d`，标签 `greybox-v7-dialogue-pre-art-20261208` |
| 核验 | 23 项测试全部通过，TypeScript 检查和生产构建通过。与上次发布源码 `5d44fe0` 的 42 个受跟踪文件逐字节一致 |
| 核对依据 | [五章节点数据](../../game/vn-greybox/src/data) · [表现组件](../../game/vn-greybox/src/ui) · [原视觉需求清单](../../game/vn-greybox/docs/visual-design-checklist.md) |

37 张原图已按用途保存在 [素材目录](../../assets/source)，逐张解码并排除了 macOS 附属文件。三张缩略总览供检索。游戏存档可在 `game/vn-greybox` 目录用 `git show --stat greybox-v7-dialogue-pre-art-20261208` 查看。
