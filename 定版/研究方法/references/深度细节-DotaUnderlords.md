# Dota Underlords 深度细节手册

> 文档性质：单款游戏深度细节手册（供《养成一个怪物》项目审阅）。只写 Dota Underlords 本身——它怎么设计、数字是多少、为什么改、为什么亡、哪些机制值得学、哪些「改进」其实是坑。不做《养成一个怪物》的落地结论。
> 取景框：自走棋 + 卡牌 + 像素风 + PC。所有「可借鉴清单」都回答「如何服务这四点」，不服务的只记为「成功因子/反面教训」。
> 取数口径：Underlords 是「抢先体验期高频改版 + 只活到第 1 赛季」的产品，几乎所有数字都随版本变。凡数字均标注**来源**与**版本/时间点**，读者应把它当「该版本快照」，不是永恒真理。
> 可信度标注：**官方**＝Valve Steam 公告/补丁说明/商店页；**wiki/数据站**＝Fandom wiki、Liquipedia、Esports Tales（拆包数据）；**媒体**＝GameSpot/IGN/PC Gamer/RPS 等评测与报道；**社区**＝Steam 评论、Metacritic 用户评论、NGA/贴吧，用于评价不用于经济数字。
> 重大口径校正（先读第 5 章）：任务书假设 Underlords「把 Dota 装备改成 5 阶合成、有完整合成树」。**这与事实相反**：Underlords 在立项时就**删除了装备合成**，改为「5 阶成品三选一」。本手册用官方与 wiki 证据纠正这一点，同时保留「若按 Dota/自走棋 mod 的配方谱系看，被删掉的那棵合成树长什么样」作为设计对照——这恰恰是它最重要的一课。

---

## 目录

- [第 1 章 定位与命运：官方正统、从 mod 到独立、停更的教训](#第-1-章-定位与命运官方正统从-mod-到独立停更的教训)
- [第 2 章 与 Dota 自走棋的关键差异：它改了什么、为什么改](#第-2-章-与-dota-自走棋的关键差异它改了什么为什么改)
- [第 3 章 一局完整时间轴：回合结构、PVE 节奏、人口上限](#第-3-章-一局完整时间轴回合结构pve-节奏人口上限)
- [第 4 章 经济数学：收入、利息、连胜连败、两个反滚雪球设计](#第-4-章-经济数学收入利息连胜连败两个反滚雪球设计)
- [第 5 章 5 阶物品系统（重点）：被删除的合成树与替代它的分阶成品制](#第-5-章-5-阶物品系统重点被删除的合成树与替代它的分阶成品制)
- [第 6 章 羁绊/联盟系统完整表：23 个联盟及断点](#第-6-章-羁绊联盟系统完整表23-个联盟及断点)
- [第 7 章 「地下城」与独特单位机制：霸主、监狱、野怪 Boss、随从](#第-7-章-地下城与独特单位机制霸主监狱野怪-boss随从)
- [第 8 章 战斗机制：伤害类型、护甲/魔抗、技能、攻击与前摇](#第-8-章-战斗机制伤害类型护甲魔抗技能攻击与前摇)
- [第 9 章 升级与人口：经验购买、每级费用、卡池概率](#第-9-章-升级与人口经验购买每级费用卡池概率)
- [第 10 章 UI/演出：Valve 官方产品的界面设计与战斗观感](#第-10-章-ui演出valve-官方产品的界面设计与战斗观感)
- [第 11 章 玩家评价与失败原因：为什么输给 TFT](#第-11-章-玩家评价与失败原因为什么输给-tft)
- [第 12 章 可借鉴细节清单（38 条）](#第-12-章-可借鉴细节清单38-条)
- [第 13 章 来源总清单](#第-13-章-来源总清单)

---

## 第 1 章 定位与命运：官方正统、从 mod 到独立、停更的教训

### 1.1 一句话定位

Dota Underlords（中文名《刀塔霸业》）是 Valve 官方开发、基于 Dota 2 社区 mod《Dota Auto Chess》自走棋玩法制作的独立免费自走棋，8 人同场、8×8 棋盘、自动战斗，以「联盟（Alliance）羁绊 + 分阶物品 + 霸主（Underlord）指挥官 + 等级运营」为核心，卖点是「正统 Dota 品质 + 比 mod 更清爽的界面 + 跨 PC/手机同服」（[Wikipedia](https://en.wikipedia.org/wiki/Dota_Underlords)、[GameVault Media](https://gamevaultmedia.com/dota-underlords-explained/)、[PC Gamer 上手记](https://www.pcgamer.com/dota-underlords-is-a-streamlined-auto-chess-with-some-nice-tweaks/)）。它把故事背景放在虚构城市「白塔（White Spire）」——一个赌博与 grit 并存的垂直都市（[Steam 商店描述镜像](http://downloads.tuxfamily.org/sdtraces/BottinHTML/Bottin_D-J_files/Dota_Underlords-15904.html)）。

它不是「另一个自走棋」，而是「品类开创者被官方收编」的第一个完整案例：Dota Auto Chess 于 2019 年 1 月由 Drodo Studio 做成 Dota 2 自定义地图，2019 年 4 月订阅者已超 700 万；Valve 找 Drodo 谈合作未果，双方各自做独立版（[Wikipedia 西语版引述](https://es.wikipedia.org/wiki/Dota_2)、[Eurogamer](https://www.eurogamer.net/valves-auto-battler-spin-off-dota-underlords-leaving-early-access-next-month)）。

### 1.2 从 mod 到独立：关键时间线

| 时间 | 事件 | 关键数字/细节 | 来源 |
|---|---|---|---|
| 2019-01 | Dota Auto Chess mod 上线 Dota 2 创意工坊 | 4 月订阅超 700 万；另一个口径称上线时已积累 800 万玩家 | [Wikipedia](https://es.wikipedia.org/wiki/Dota_2)、[Eurogamer](https://www.eurogamer.net/valves-auto-battler-spin-off-dota-underlords-leaving-early-access-next-month) |
| 2019-05 | Valve 公布 Dota Underlords | 与 Drodo 谈判破裂，双方各做各的 | [Eurogamer](https://www.eurogamer.net/valves-auto-battler-spin-off-dota-underlords-leaving-early-access-next-month) |
| 2019-06-20 | 抢先体验（Early Access / Open Beta）上线 | 数日内 Steam 峰值 **20 万+**，下载量 **150 万+**；比 TFT 晚几天 | [Wikipedia](https://en.wikipedia.org/wiki/Dota_Underlords)、[GameVault](https://gamevaultmedia.com/dota-underlords-explained/) |
| 2019-07-04 | 大平衡补丁 | 连胜/连败奖励重做：新增「8 连胜强制重置」；连败上限从 3 金砍到 2 金 | [Dot Esports 完整补丁说明](https://dotesports.com/dota-2/news/dota-underlords-full-patch-notes-july-4) |
| 2019-10-24 | 「The Big Update」 | 新增双打/自由模式、监狱机制、两名霸主、六个英雄、经验曲线重做（5 金买 5 XP） | [Steam 官方中文公告](https://steamcommunity.com/games/underlords/announcements/detail/1654436877744268905)、[Fandom 补丁页](https://dotaunderlords.fandom.com/wiki/October_24,_2019_Patch) |
| 2019-12-06 | 最后实质性内容更新 | 此后一年无更新 | [9game 转述](https://www.9game.cn/daotabaye/5697975.html)、[playground.ru](https://www.playground.ru/dota_underlords/news/dlya_dota_underlords_vypustili_pervoe_za_god_obnovlenie_no_v_nyom_net_novogo_kontenta-1161922) |
| 2020-02-25 | 正式发行 + 第一赛季 | 加入 City Crawl 战役、通行证、第四名霸主 Enno；跨 PC/移动端同服 | [Eurogamer](https://www.eurogamer.net/valves-auto-battler-spin-off-dota-underlords-leaving-early-access-next-month)、[GameVault](https://gamevaultmedia.com/dota-underlords-explained/) |
| 2021-03 | 玩家流失数据曝光 | 相比 2019 年峰值流失约 **97%** | [Gamepressure](https://www.gamepressure.com/newsroom/dota-underlords-may-share-artifacts-fate-97-of-players-left/z02ed5) |
| 2021-12 | 「更新」把第 1 赛季结束时间改到 **2031 年** | 被解读为无限期停更、永不来第 2 赛季 | [9game](https://www.9game.cn/daotabaye/5697975.html)、[Muropaketti](https://muropaketti.com/pelit/peliuutiset/valve-nayttaa-jattaneen-jalleen-yhden-pelin-kehityksen-kokonaan-kesken/)、[playground.ru](https://www.playground.ru/dota_underlords/news/dlya_dota_underlords_vypustili_pervoe_za_god_obnovlenie_no_v_nyom_net_novogo_kontenta-1161922) |
| 2025-08 | 媒体以「被 Valve 遗弃的游戏四年后还有人玩」为题回顾 | 处于「死游戏仍有小社区」状态 | [Destructoid](https://www.destructoid.com/i-cant-believe-this-abandoned-valve-game-still-has-players-and-is-fun-4-years-later/) |
| 2026 | Steam 仍可免费玩， Steam 评论约 9 万条、约 82% 好评；同时在线长期仅数百 | 历史峰值 202,254；2026 年 24h 峰值约 1,000 | [SteamRanker](https://steamranker.com/game/1046930/dota-underlords)、[GameData](https://gamedata.live/game/dota-underlords)、[SteamStat](https://steamstat.io/app/1046930) |

来源口径提示：Valve 从未发布正式「停止支持声明」，「停更」结论来自「赛季改到 2031」「一年无更新」「无第 2 赛季」三项事实的交叉推断（[GameVault](https://gamevaultmedia.com/dota-underlords-explained/)）。

### 1.3 为什么停更——可复用的教训

| 层面 | 事实 | 教训 | 来源 |
|---|---|---|---|
| 时机 | 与 TFT 同在 2019 年 6 月上线，晚几天；TFT 借英雄联盟用户基数迅速做大 | 同品类「晚几天 + IP 体量更小」= 结构性劣势，不是几个好设计能补的 | [Destructoid](https://www.destructoid.com/i-cant-believe-this-abandoned-valve-game-still-has-players-and-is-fun-4-years-later/)、[RPS](https://www.rockpapershotgun.com/dota-underlords-and-the-autobattler-genre-is-struggling-to-keep-players) |
| 内容节奏 | 2019 年高频改版（7 月、8 月、10 月、12 月），2020 年 2 月正式版后近乎停摆 | 自走棋是「内容消耗型」品类，更新一停，留存立刻塌 | [Steam 公告](https://store.steampowered.com/news/posts/?appids=1046930&enddate=1564178034)、[9game](https://www.9game.cn/daotabaye/5697975.html) |
| 定位摇摆 | 一边做「简化、易懂」（删合成、单装备槽），一边做「深度」（23 联盟 + 霸主天赋 + 5 阶物品 + 监狱轮换） | 同时讨好轻度与硬核，结果是两边都不够锋利；IGN 说它最适合新手，Polygon 说老玩家找不到玩的理由 | [Wikipedia 引述](https://en.wikipedia.org/wiki/Dota_Underlords)、[PC Gamer](https://www.pcgamer.com/dota-underlords-is-a-streamlined-auto-chess-with-some-nice-tweaks/) |
| 商业模式 | 免费 + 纯外观通行证；没有像 TFT 那样与母游戏（LoL）深度互通导流 | 独立客户端失去了 Dota 2 本体的巨大流量入口 | [Eurogamer](https://www.eurogamer.net/valves-auto-battler-spin-off-dota-underlords-leaving-early-access-next-month)、[GameVault](https://gamevaultmedia.com/dota-underlords-explained/) |
| 官方光环反噬 | 「Valve 又放弃一款游戏」（Artifact 之后），社区叙事从「正统」变成「又一个坑」 | 大厂的「停更污点」会污染同厂后续产品信任 | [Wikipedia](https://en.wikipedia.org/wiki/Dota_Underlords)、[Destructoid](https://www.destructoid.com/i-cant-believe-this-abandoned-valve-game-still-has-players-and-is-fun-4-years-later/) |

---

## 第 2 章 与 Dota 自走棋的关键差异：它改了什么、为什么改

### 2.1 差异总表

| 维度 | Dota Auto Chess（mod） | Dota Underlords（Valve 独立版） | 为什么改 | 来源 |
|---|---|---|---|---|
| 载体 | Dota 2 创意工坊自定义地图 | 独立客户端（Steam/iOS/Android 跨服） | 摆脱 Dota 2 启动依赖，做成自己的产品 | [Wikipedia](https://en.wikipedia.org/wiki/Dota_Underlords) |
| 信使 | 玩家操控信使，取货/卖货靠信使走到商店 | 无信使，UI 面板直接买/卖/上阵 | 降低操作门槛，适应移动端 | [Dotesports 上手指南](https://dotesports.com/news/dota-underlords-how-to-play-guide) |
| 棋盘 | 8×8 | 8×8（保留） | 品类基本功不动 | [Wikipedia](https://en.wikipedia.org/wiki/Dota_Underlords) |
| 起始血量 | 100 | 100（保留） | — | [Blackally 评测](https://www.blackally.net/dota-underlords-review-auto-chess-is-here-to-stay/) |
| 人口上限 | 等级决定，约 8–9 | 等级决定，1→10 级，最高 **10 人口**（无特殊物品时） | 把成长曲线做满到 10 级 | [Namu wiki 玩法页](https://dark.namu.moe/w/%EB%8F%84%ED%83%80%20%EC%96%B8%EB%8D%94%EB%A1%9C%EB%93%9C/%EA%B2%8C%EC%9E%84%ED%94%8C%EB%A0%88%EC%9D%B4) |
| 装备 | 散件掉落 + 多槽 + **需要记配方合成** | **删除合成**：5 阶成品三选一，每英雄 1 槽，可自由换装 | 「不让玩家再纠结怎么合、合什么、差什么」 | [微信装备简析](http://mp.weixin.qq.com/s?__biz=Mzg4OTExNDI1Nw==&mid=2247484036&idx=1&sn=c1d01fafc5c68acc5a3fda0cb6614240)、[3DM 物品改动](https://ol.3dmgame.com/gl/50688.html) |
| 装备类型 | 纯个人装备 | 新增**通用/全局物品**（选了无需装备，全队/全联盟生效） | 用「选择」承载构筑决策，替代合成深度 | [ProGameGuides](https://progameguides.com/underlords/dota-underlords-items-list/) |
| 羁绊命名 | 种族/职业 | 统一叫 **Alliance（联盟）**，每英雄属于 2–3 个 | 统一心智模型 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 玩家化身 | 无（信使只是工具） | **霸主（Underlord）**：有被动/主动/大招，参战、随回合升级 | 给「玩家本人」一条成长线，增加代入感 | [Fandom Underlords](https://dotaunderlords.fandom.com/wiki/Underlords) |
| 纳新 | 靠 Dota 2 内入口 | 独立启动 + 教学/ bot 模式 + City Crawl 单人战役 | 拉新留存 | [GameVault](https://gamevaultmedia.com/dota-underlords-explained/) |
| 轮换机制 | 无 | **监狱（Jail）**：每 24 小时随机关押若干英雄，保证所有联盟仍可凑齐 | 逼玩家每天换阵容，制造新鲜感 | [Steam 中文公告](https://steamcommunity.com/games/underlords/announcements/detail/1654436877744268905) |
| 连胜 | 无限滚 | **8 连胜强制重置** | 反滚雪球 | [Dot Esports 补丁](https://dotesports.com/dota-2/news/dota-underlords-full-patch-notes-july-4) |
| 失败补偿 | 无专门机制 | 输掉 PvP 后 **1 次免费刷新** | 给劣势方一次可规划的机会 | [Fandom How to play](https://dotaunderlords.fandom.com/wiki/How_to_play_guide_for_Dota_Underlords) |

### 2.2 「同时攻防」结构

Underlords 每回合玩家既在自己的棋盘上**防守**一个对手，又派军队去**攻击**另一个对手；只能对自己进攻的那个人造成伤害（[Dotesports](https://dotesports.com/news/dota-underlords-how-to-play-guide)）。这让站位同时承担「防 A」与「打 B」两重功能——与 mod 的单线对战相比，摆位维度翻倍。

### 2.3 改动的两面性（哪些是好设计、哪些是坑）

| 改动 | 评价 | 依据 |
|---|---|---|
| 独立 UI、无信使、简化装备 | 正面：IGN 称它是最容易上手的自走棋；PC Gamer 赞 UI「真的像为这个品类专门设计过」 | [Wikipedia](https://en.wikipedia.org/wiki/Dota_Underlords)、[PC Gamer](https://www.pcgamer.com/dota-underlords-is-a-streamlined-auto-chess-with-some-nice-tweaks/) |
| 删掉装备合成 | 两面：新手友好，但把「合成规划」这条深度线整个删掉，装备从「策略」退化为「选择」 | [微信装备简析](http://mp.weixin.qq.com/s?__biz=Mzg4OTExNDI1Nw==&mid=2247484036&idx=1&sn=c1d01fafc5c68acc5a3fda0cb6614240)、[3DM](https://ol.3dmgame.com/gl/50688.html) |
| 每英雄 1 装备槽 | 正面：防止「6 神装 PA 杀全家」的膨胀；负面：后期装备对核心的边际提升被压平 | [3DM 改动简评](https://ol.3dmgame.com/gl/50688.html) |
| 霸主系统 | 两面：增加代入感与开局变量；但天赋/技能随机「版本」让可控性变差 | [Fandom Underlords](https://dotaunderlords.fandom.com/wiki/Underlords) |
| 监狱轮换 | 两面：强制变化；但「锁卡」让玩家精心攒的阵容一夜作废 | [Steam 中文公告](https://steamcommunity.com/games/underlords/announcements/detail/1654436877744268905) |

---

## 第 3 章 一局完整时间轴：回合结构、PVE 节奏、人口上限

### 3.1 回合的基本结构

每个回合分两段：**准备期（备战阶段）** → **战斗期（自动战斗）**。

| 阶段 | 时长/规则 | 玩家可做 | 来源 |
|---|---|---|---|
| 准备期 | 标准模式约 **24 秒** | 买英雄、刷新商店（2 金）、买经验（5 金=5 XP，10 月改版后）、摆位、装备/换装、卖卡 | [3DM 界面指引](https://ol.3dmgame.com/gl/55366.html) |
| 战斗期 | 自动，玩家无输入 | 观战；结算胜负、掉血、发钱 | [Wikipedia](https://en.wikipedia.org/wiki/Dota_Underlords) |
| 战利品选择 | 野怪回合结束后 **约 15 秒** | 从 3（或 4）件物品里选 1；不选则系统随机选 | [3DM 界面指引](https://ol.3dmgame.com/gl/55366.html)、[Fandom Loot Rounds](https://dotaunderlords.fandom.com/wiki/Loot_Rounds) |

### 3.2 完整回合时间轴（标准模式）

| 回合区间 | 类型 | 内容 | 玩家在该阶段做的事 | 来源 |
|---|---|---|---|---|
| 1 | 野怪（热身 Warmup） | 低阶野怪；100% 掉 1 阶物品 | 熟悉棋盘，拿第一件物品 | [Fandom Loot Rounds](https://dotaunderlords.fandom.com/wiki/Loot_Rounds) |
| 2 | 野怪（Sparring Match） | 80% 1 阶 / 20% 2 阶 | 攒 2 费卡、凑对子 | [Fandom Loot Rounds](https://dotaunderlords.fandom.com/wiki/Loot_Rounds) |
| 3 | 野怪（Gear up） | 70% 1 阶 / 30% 2 阶 | 继续铺场 | [Fandom Loot Rounds](https://dotaunderlords.fandom.com/wiki/Loot_Rounds) |
| 4–9 | PvP 循环 | 玩家之间对战；基础收入递增 1/2/3/4，第 5 起 5 金 | 定阵容方向、攒钱吃利息、尽量保持连胜 | [RPS 经济指南](https://www.rockpapershotgun.com/dota-underlords-gold-october-economy-and-gold-tips-and-tricks) |
| 9（标准/双打） | 选霸主 | 从 4 名霸主中选 1，每名随机给 2 种「风格」之一 | 依当前阵容选进攻型/辅助型霸主 | [Fandom Underlords](https://dotaunderlords.fandom.com/wiki/Underlords)、[百度百科](https://baike.baidu.com/item/%E5%88%80%E5%A1%94%E9%9C%B8%E4%B8%9A/23566146) |
| 10 | 野怪（First Intermission）+ 选霸主 | 20% 1 阶 / 80% 2 阶（旧版）；正式版改为每 4 回合一次物品 | 拿 2 阶物品；霸主开始每 5 回合升级 | [Fandom Loot Rounds](https://dotaunderlords.fandom.com/wiki/Loot_Rounds)、[Fandom Underlords](https://dotaunderlords.fandom.com/wiki/Underlords) |
| 11–14 | PvP | 5 金基础 + 利息 + 连胜/连败 | 升人口、追 2 星 | — |
| 15 | 野怪（Dog and Pony Show） | 狼群；70% 2 阶 / 30% 3 阶 | 关键战：15 波狼群常是第一次大掉血点 | [Esports Tales 拆包表](https://www.esportstales.com/dota-underlords/item-drop-rate-by-creep-wave)、[9game 野怪攻略](https://a.9game.cn/news/9681794.html) |
| 16–19 | PvP | 中期成型期 | 补 4 费卡、开第二个联盟档 | — |
| 20 | 野怪（Bear Trap!） | 熊；30% 2 阶 / 70% 3 阶 | 拿 3 阶物品，核心英雄开始成型 | [Esports Tales](https://www.esportstales.com/dota-underlords/item-drop-rate-by-creep-wave) |
| 21–24 | PvP | 升 8 人口 | 开始为 3 星与高费卡投入 | — |
| 25 | 野怪（Survival of the Fittest） | 秃鹫；70% 3 阶 / 30% 4 阶 | 4 阶物品首次可及 | [Esports Tales](https://www.esportstales.com/dota-underlords/item-drop-rate-by-creep-wave) |
| 26–29 | PvP | 后期 | 8 连胜重置压力最大区 | — |
| 30 | 野怪（Big dinos, big rewards） | 蜥蜴；50% 3 阶 / 50% 4 阶 | — | [Esports Tales](https://www.esportstales.com/dota-underlords/item-drop-rate-by-creep-wave) |
| 35 | 野怪（Things are heating up） | 黑龙；20% 3 阶 / 80% 4 阶 | — | [Esports Tales](https://www.esportstales.com/dota-underlords/item-drop-rate-by-creep-wave) |
| 40 | 野怪 | 巨魔；4/5 阶 | 5 阶物品首次可能出现 | [BlueStacks 物品指南](https://www.bluestacks.com/blog/game-guides/dota-underlords/perfect-itemization-en.html) |
| 45 | 野怪（年兽） | 年兽；4/5 阶 | — | [Steam 中文公告](https://steamcommunity.com/games/underlords/announcements/detail/1654436877744268905) |
| 50 | 野怪（Boss：Roshan） | 肉山 LV9；局内最后的中立波次 | 全游戏最强 PvE 挑战 | [Fandom How to play](https://dotaunderlords.fandom.com/wiki/How_to_play_guide_for_Dota_Underlords)、[NGA 拆包资料](https://ngabbs.com/read.php?tid=17767638&page=e&rand=713) |
| 50+ | 循环机制 | 200 波时 Roshan 再次出现（为「走私犯」物品提供上升台阶） | 超长局，实际罕至 | [NGA 拆包资料](https://ngabbs.com/read.php?tid=17767638&page=e&rand=713) |

### 3.2b 逐回合时间轴（标准模式，1–50 回合逐回合展开）

> 下表把 3.2 的分组表拆成逐回合版本，供「第 N 回合玩家在做什么」的精确对照。PvP 回合的对手按匹配规则随机分配；野怪回合的敌人在 [Fandom How to play](https://dotaunderlords.fandom.com/wiki/How_to_play_guide_for_Dota_Underlords)、[9game 野怪攻略](https://a.9game.cn/news/9681794.html)、[Esports Tales 掉率表](https://www.esportstales.com/dota-underlords/item-drop-rate-by-creep-wave) 有枚举。

| 回合 | 类型 | 基础金币 | 关键事件 | 玩家决策重点 | 来源 |
|---|---|---|---|---|---|
| 1 | PvE 热身 | 1 | 100% 1 阶物品三选一 | 拿第一件物品；随便上 1–2 个 1 费卡 | [Fandom Loot Rounds](https://dotaunderlords.fandom.com/wiki/Loot_Rounds) |
| 2 | PvE 对练 | 2 | 80% 1 阶 / 20% 2 阶 | 攒对子，不追连胜 | [Fandom Loot Rounds](https://dotaunderlords.fandom.com/wiki/Loot_Rounds) |
| 3 | PvE 装备 | 3 | 70% 1 阶 / 30% 2 阶 | 确定第一联盟方向 | [Fandom Loot Rounds](https://dotaunderlords.fandom.com/wiki/Loot_Rounds) |
| 4 | PvP | 4 | 首次玩家对战；连胜/连败开始计 | 保血 vs 攒钱的第一次权衡 | [RPS 经济指南](https://www.rockpapershotgun.com/dota-underlords-gold-october-economy-and-gold-tips-and-tricks) |
| 5 | PvE | 5 | 野怪回合 | 拿装；野怪不计连胜连败但计利息 | [3DM 野怪指引](https://ol.3dmgame.com/gl/55366.html) |
| 6 | PvP | 5 | — | 3 连胜/3 连败奖金开始时点 | [BlueStacks](https://www.bluestacks.com/blog/game-guides/dota-underlords/build-strong-economy-en.html) |
| 7 | PvP | 5 | — | 7 连 +3 金 | [Dot Esports 补丁](https://dotesports.com/dota-2/news/dota-underlords-full-patch-notes-july-4) |
| 8 | PvP | 5 | **8 连胜强制重置点** | 领先方被打断，落后方得喘息 | [Dot Esports 补丁](https://dotesports.com/dota-2/news/dota-underlords-full-patch-notes-july-4) |
| 9 | PvP + 选霸主 | 5 | 标准/双打模式第 9 回合选霸主 | 依阵容选 Hobgen/Anessix/Jull/Enno 及风格 | [百度百科](https://baike.baidu.com/item/%E5%88%80%E5%A1%94%E9%9C%B8%E4%B8%9A/23566146) |
| 10 | PvE 石像鬼 | 5 | 20% 1 阶 / 80% 2 阶；霸主开始每 5 回合升级 | 拿 2 阶装；霸主 rank 2 | [Esports Tales](https://www.esportstales.com/dota-underlords/item-drop-rate-by-creep-wave)、[Fandom Underlords](https://dotaunderlords.fandom.com/wiki/Underlords) |
| 11 | PvP | 5 | 连胜重新累积 | 新循环开始；金币破 10 吃利息 | [BlueStacks](https://www.bluestacks.com/blog/game-guides/dota-underlords/build-strong-economy-en.html) |
| 12 | PvP | 5 | — | 升 6 人口；补 3 费卡 | — |
| 13 | PvP | 5 | — | 追第一批 2 星 | — |
| 14 | PvP | 5 | 第二次 3 连节点 | 决定继续攒钱还是 all-in 搜卡 | — |
| 15 | PvE 狼群 | 5 | **全局最危险野怪关**：4 小狼 LV3 + 1 大狼 LV5；70% 2 阶 / 30% 3 阶 | 没 3 个以上 2 星极易大掉血；双元素是关键解法 | [9game 野怪攻略](https://a.9game.cn/news/9681794.html)、[Esports Tales](https://www.esportstales.com/dota-underlords/item-drop-rate-by-creep-wave) |
| 16 | PvP | 5 | — | 恢复血量；选 3 阶装给核心 | — |
| 17 | PvP | 5 | — | 补 4 费卡；开第二个联盟档 | — |
| 18 | PvP | 5 | — | 升 7 人口节点 | — |
| 19 | PvP | 5 | — | 开始留意 3 星可行性 | — |
| 20 | PvE 夺命双熊 | 5 | 2 只 LV5；30% 2 阶 / 70% 3 阶；霸主 rank 3 | 熊攻击距离极短，缺前排会崩 | [9game](https://a.9game.cn/news/9681794.html)、[Esports Tales](https://www.esportstales.com/dota-underlords/item-drop-rate-by-creep-wave) |
| 21 | PvP | 5 | — | 中期成型；3 阶装分配 | — |
| 22 | PvP | 5 | — | 升 8 人口 | — |
| 23 | PvP | 5 | — | 追 4 费 2 星 | — |
| 24 | PvP | 5 | — | 最后一次安全攒钱窗口 | — |
| 25 | PvE 秃鹫 | 5 | 70% 3 阶 / 30% 4 阶 | 4 阶装首次可及 | [Esports Tales](https://www.esportstales.com/dota-underlords/item-drop-rate-by-creep-wave) |
| 26 | PvP | 5 | — | 开始为 3 星大量投入 | — |
| 27 | PvP | 5 | — | 8 连胜重置第二次触发 | — |
| 28 | PvP | 5 | — | 补 5 费卡 | — |
| 29 | PvP | 5 | — | 升 9 人口 | — |
| 30 | PvE 雷肤兽 | 5 | 50% 3 阶 / 50% 4 阶；霸主 rank 4 | 拿 4 阶装 | [Steam 中文公告](https://steamcommunity.com/games/underlords/announcements/detail/1654436877744268905) |
| 31 | PvP | 5 | — | 后期定阵 | — |
| 32 | PvP | 5 | — | 考虑 5 阶全局装 | — |
| 33 | PvP | 5 | — | 血线管理：低于 30 必须 all-in | — |
| 34 | PvP | 5 | — | 追 5 费 2 星 | — |
| 35 | PvE 黑龙 | 5 | 20% 3 阶 / 80% 4 阶；霸主 rank 5 | 高 4 阶装密度 | [Steam 中文公告](https://steamcommunity.com/games/underlords/announcements/detail/1654436877744268905) |
| 36 | PvP | 5 | — | 决赛圈布阵 | — |
| 37 | PvP | 5 | — | 针对对手联盟调整 | — |
| 38 | PvP | 5 | — | 保血站位 | — |
| 39 | PvP | 5 | — | 最后一次 8 连重置 | — |
| 40 | PvE 巨魔 | 5 | 4/5 阶；5 阶物品首次可及；霸主 rank 6 满级 | 5 阶装改变胜负手 | [BlueStacks](https://www.bluestacks.com/blog/game-guides/dota-underlords/perfect-itemization-en.html)、[Fandom Underlords](https://dotaunderlords.fandom.com/wiki/Underlords) |
| 45 | PvE 年兽 | 5 | 4/5 阶 | 终局装备补齐 | [Steam 中文公告](https://steamcommunity.com/games/underlords/announcements/detail/1654436877744268905) |
| 50 | PvE **Roshan（LV9）** | 5 | 局内最后中立波次 | 全游戏最强 PvE 挑战 | [52pk](https://pc.52pk.com/miji/7289130.shtml)、[NGA 拆包](https://ngabbs.com/read.php?tid=17767638&page=e&rand=713) |
| 200 | PvE Roshan 再现 | 5 | 为「走私犯」物品提供上升台阶 | 超长局彩蛋，实战罕至 | [NGA 拆包](https://ngabbs.com/read.php?tid=17767638&page=e&rand=713) |

### 3.3 PVE 节奏的设计意图

| 设计点 | 具体表现 | 为什么 | 来源 |
|---|---|---|---|
| 前 3 回合连续野怪 | 给玩家 3 次物品选择，而非直接 PvP | 降低开局随机死亡风险，让新手有缓冲 | [Fandom Loot Rounds](https://dotaunderlords.fandom.com/wiki/Loot_Rounds) |
| 每 5 回合一次野怪 | 10/15/20/25/30/35/40/45/50 固定节奏 | 形成「PvP 压力 → 物资补给 → 战力跳升」的呼吸感 | [3DM 野怪攻略](https://ol.3dmgame.com/gl/55366.html) |
| 正式版改为每 4 回合 | 2019-08 起物品回合改为每 4 回合一次 | 加速物品获取，配合「3 星 + 联盟」meta | [cybersport 正式版补丁](https://www.cybersport.ru/tags/dota-underlords/v-dota-underlords-vyshel-reliznyi-patch-pomenyali-devyat-geroev-i-dobavili-devyat-predmetov) |
| 打野失败削选择 | 输掉野怪回合：可选物品被划掉（低一档池） | 惩罚具体化但仍给选择，不是「什么都不给」 | [Fandom Loot Rounds](https://dotaunderlords.fandom.com/wiki/Loot_Rounds)、[3DM](https://ol.3dmgame.com/gl/50688.html) |
| 打野不计连胜/连败 | 野怪回合不参与连胜连败，但**仍计利息** | 防止刷野刷经济，同时不让连胜被 PvE 打断 | [3DM 野怪攻略](https://ol.3dmgame.com/gl/55366.html) |

### 3.4 人口上限

| 项 | 数值 | 来源 |
|---|---|---|
| 起始可上阵 | 3 名（等级 1 下限） | [Fandom Player Level](https://dotaunderlords.fandom.com/wiki/Player_Level) |
| 等级 = 人口 | 玩家等级直接决定可上阵英雄数（等级 6 = 6 名） | [GameVault](https://gamevaultmedia.com/dota-underlords-explained/) |
| 最高等级 | 10 级 = 10 人口 | [Fandom Player Level](https://dotaunderlords.fandom.com/wiki/Player_Level) |
| 特殊突破 | 全局物品「Expanded Roster（扩充名册）」+1 最大英雄数；可达 10+ | [RBK 物品指南](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/)、[Steam 补丁（10+ 概率表）](https://store.steampowered.com/news/posts/?appids=1046930&enddate=1568331876) |
| 霸主占位 | 霸主不占单位上限 | [Fandom Underlords](https://dotaunderlords.fandom.com/wiki/Underlords) |

---

## 第 4 章 经济数学：收入、利息、连胜连败、两个反滚雪球设计

### 4.1 金币来源总表

| 来源 | 数值 | 版本/备注 | 来源 |
|---|---|---|---|
| 基础收入 | 第 1–4 回合 **1/2/3/4 金**；第 5 回合起 **5 金/回合** | 抢先体验期 | [RPS](https://www.rockpapershotgun.com/dota-underlords-gold-october-economy-and-gold-tips-and-tricks)、[BlueStacks](https://www.bluestacks.com/blog/game-guides/dota-underlords/build-strong-economy-en.html) |
| 利息 | 每 10 金 +1；**上限 5 金**（需 50 金） | 2019 年 6 月说法；另一口径称上限 3 金（30 金）——见 4.3 | [MemuPlay](https://www.memuplay.com/blog/dota-underlords-tips-for-beginners.html)、[GameVault](https://gamevaultmedia.com/dota-underlords-explained/) |
| 胜利奖励 | 防守成功 **+1 金** | 注意：只有「防守」成功才给，进攻赢不给 | [BlueStacks](https://www.bluestacks.com/blog/game-guides/dota-underlords/build-strong-economy-en.html)、[9game](https://www.9game.cn/daotabaye/zy-338-1/) |
| 连胜 | 3–4 连 +1；5–6 连 +2；7 连 +3；8 连 +4；**8 连后强制重置** | 2019-07-04 补丁定型 | [Dot Esports 补丁](https://dotesports.com/dota-2/news/dota-underlords-full-patch-notes-july-4)、[BlueStacks](https://www.bluestacks.com/blog/game-guides/dota-underlords/build-strong-economy-en.html) |
| 连败 | 3–4 连 +1；5 连以上 +2；**只有胜利才重置** | 7 月补丁把 7+ 连败从 3 金砍到 2 金 | [Dot Esports 补丁](https://dotesports.com/dota-2/news/dota-underlords-full-patch-notes-july-4)、[Inven Global](https://labs.invenglobal.com/articles/8589/the-latest-dota-underlords-update-sweeps-through-with-big-reworks-new-items-and-live-scoreboards) |
| 全局物品 | 「Silver Lining（银 lining）」：失败时额外 +1 金 | 全局物品，无需装备 | [RBK 物品指南](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

**收入公式（抢先体验期，第 5 回合后）**：
```
每回合收入 = 5（基础）
           + min(⌊金币/10⌋, 5)（利息，上限 5）
           + 胜利防守 1
           + 连胜奖金（1/2/3/4，8 连封顶后清零）
           + 连败奖金（1/2）
           + 物品加成
```

### 4.2 「8 连胜强制重置」的确切规则

| 项 | 内容 | 来源 |
|---|---|---|
| 奖励阶梯 | 3–4 连 +1 金；5–6 连 +2 金；7 连 +3 金；**8 连 +4 金** | [Dot Esports 完整补丁说明](https://dotesports.com/dota-2/news/dota-underlords-full-patch-notes-july-4) |
| 重置条件（关键） | 连胜在**两种情况下都会重置**：① 输掉一回合；② **达到 8 连胜本身**（即使继续赢） | [BlueStacks 经济指南](https://www.bluestacks.com/blog/game-guides/dota-underlords/build-strong-economy-en.html) |
| 原版对比 | 7 月补丁前：7 连 +3 金后**无限继续**拿 3 金/回合 | [Inven Global](https://labs.invenglobal.com/articles/8589/the-latest-dota-underlords-update-sweeps-through-with-big-reworks-new-items-and-live-scoreboards) |
| 设计动机 | 防止长连胜收益无限滚雪球；让领先者被迫在 8 连附近重新决策 | [BlueStacks](https://www.bluestacks.com/blog/game-guides/dota-underlords/build-strong-economy-en.html)、[RPS](https://www.rockpapershotgun.com/dota-underlords-and-the-autobattler-genre-is-struggling-to-keep-players) |
| 数学含义 | 单局连胜奖金上限 = 1+1+2+2+3+4 = **13 金**（3→8 连），之后归零重来；对比无上限版 30 回合连胜可拿 3×23 ≈ 69 金 | 据 [Dot Esports](https://dotesports.com/dota-2/news/dota-underlords-full-patch-notes-july-4) 表推算 |
| 连带改动 | 同期连败上限从 3 金砍到 2 金——「双向反滚雪球」 | [Dot Esports](https://dotesports.com/dota-2/news/dota-underlords-full-patch-notes-july-4) |

### 4.3 「输后免费刷新」的确切规则

| 项 | 内容 | 来源 |
|---|---|---|
| 触发条件 | 在 PvP 战斗中**输给另一名玩家**（不是输给野怪） | [Fandom How to play](https://dotaunderlords.fandom.com/wiki/How_to_play_guide_for_Dota_Underlords) |
| 奖励 | 获得 **1 次免费刷新商店** | [RPS](https://www.rockpapershotgun.com/dota-underlords-gold-october-economy-and-gold-tips-and-tricks)、[Fandom](https://dotaunderlords.fandom.com/wiki/How_to_play_guide_for_Dota_Underlords) |
| 刷新价格 | 普通刷新 **2 金/次** | [Fandom Shop](https://dotaunderlords.fandom.com/wiki/Shop) |
| 次数限制 | 每次失败给 1 次；不能累积（下回合开始即用掉或过期） | [Fandom How to play](https://dotaunderlords.fandom.com/wiki/How_to_play_guide_for_Dota_Underlords) |
| 设计动机 | 给劣势方一次「可规划的重开机会」，减少「越输越没卡可换」的死循环 | [RPS](https://www.rockpapershotgun.com/dota-underlords-gold-october-economy-and-gold-tips-and-tricks) |
| 与「银 lining」叠加 | 选了全局物品 Silver Lining 后，失败额外 +1 金，可与免费刷新叠加 | [RBK 物品指南](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

### 4.4 利息的「快照」机制（高级经济技巧）

| 项 | 内容 | 来源 |
|---|---|---|
| 结算时点 | 准备期一结束、战斗开始的瞬间，系统**快照你的金币总数** | [RPS](https://www.rockpapershotgun.com/dota-underlords-gold-october-economy-and-gold-tips-and-tricks) |
| 利息计算 | 以快照金额算利息，每 10 金 +1，向下取整 | [RPS](https://www.rockpapershotgun.com/dota-underlords-gold-october-economy-and-gold-tips-and-tricks) |
| 可利用漏洞 | 玩家可以在战斗开始后（快照已锁定）继续买英雄，下回合卖掉回收——「零成本搜卡」 | [RPS](https://www.rockpapershotgun.com/dota-underlords-gold-october-economy-and-gold-tips-and-tricks)、[canardpc 论坛](https://forum.canardpc.com/threads/123176-Dota-2-Dota-Underlords/threads/123176-Dota-2-Dota-Underlords/newreply.php?s=e8b65645a768c22a6700831aae307c94&do=newreply&p=12437189) |
| 利息上限争议 | 多数资料称上限 5 金（50 金）；[竞品手册原稿](https://www.rockpapershotgun.com/dota-underlords-gold-october-economy-and-gold-tips-and-tricks)转述「部分资料称 30 金 +3」。本手册以多源交叉的 **50 金 / +5** 为准，30 金说法标注为早期快照 | [MemuPlay](https://www.memuplay.com/blog/dota-underlords-tips-for-beginners.html)、[GameVault](https://gamevaultmedia.com/dota-underlords-explained/)、[Ars Technica 论坛](https://arstechnica.com/civis/threads/dota-underlords-dont-worry-its-not-a-moba.1453991/?thutp_user_id=131095) |

### 4.4b 经济数学的完整算例（逐回合推演）

> 用具体数字把 4.1–4.4 的规则串起来。假设：玩家始终防守成功（+1 金）、第 5 回合起基础 5 金、利息按 50 金上限 +5、连胜按 8 连重置。单位：金。

| 回合 | 基础 | 防守胜 | 连胜档 | 利息（假设存金足够） | 当回合理论总收入 | 累计（不含花费） | 说明 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | — | — | 0 | 1 | 1 | PvE，无胜奖 |
| 2 | 2 | — | — | 0 | 2 | 3 | PvE |
| 3 | 3 | — | — | 0 | 3 | 6 | PvE |
| 4 | 4 | +1 | — | 0 | 5 | 11 | 首场 PvP |
| 5 | 5 | +1 | — | 0 | 6 | 17 | 野怪回合 |
| 6 | 5 | +1 | 1（3 连） | 1（存 10+） | 8 | 25 | 连胜启动 |
| 7 | 5 | +1 | 1（4 连） | 2（存 20+） | 9 | 34 | — |
| 8 | 5 | +1 | 2（5 连） | 3（存 30+） | 10 | 44 | — |
| 9 | 5 | +1 | 2（6 连） | 4（存 40+） | 11 | 55 | — |
| 10 | 5 | — | 3（7 连） | 5（存 50+） | 13 | 68 | 野怪无胜奖，仍有连胜？野怪不计连胜——见 3.3 |
| 11 | 5 | +1 | 4（**第 8 连**，后清零） | 5 | 15 | 83 | 连胜峰值回合 |
| 12 | 5 | +1 | 0（已清零） | 5 | 11 | 94 | 硬重置后的「断崖」 |

**从算例看出的三个设计事实**：
1. 单回合理论收入峰值 = 5 + 1 + 4 + 5 = **15 金**（第 8 连），随后立刻掉到 11 金——这是一条人为制造的「收入断崖」（据 [Dot Esports 补丁表](https://dotesports.com/dota-2/news/dota-underlords-full-patch-notes-july-4)推算）。
2. 利息上限 5 金要求**回合开始时存 50 金**；前 10 回合几乎不可能达到，所以「早期攒钱」的实际收益低于理论值（[RPS 利息快照](https://www.rockpapershotgun.com/dota-underlords-gold-october-economy-and-gold-tips-and-tricks)）。
3. 野怪回合不计连胜，但**计利息**——把 PvE 从「连胜链」中摘出去，避免打野打断连胜（[3DM 野怪指引](https://ol.3dmgame.com/gl/55366.html)）。

### 4.4c 「输后免费刷新」的触发边界（精确规则）

| 场景 | 是否给免费刷新 | 依据 |
|---|---|---|
| 输给另一名玩家（PvP） | ✅ 给 1 次 | [Fandom How to play](https://dotaunderlords.fandom.com/wiki/How_to_play_guide_for_Dota_Underlords) |
| 输给野怪（PvE） | ❌ 不给 | 免费刷新绑定 PvP 败北，野怪回合不计胜负链 |
| 赢下 PvP 防守 | ❌ 不给 | 规则只对失败方 |
| 赢下进攻（自己的军队打别人）但自己家被破 | ✅ 给——判定看「自己是否被攻破」 | [Dotesports 同时攻防](https://dotesports.com/news/dota-underlords-how-to-play-guide) |
| 连败中每回合都输 | ✅ 每回合各给 1 次，不累积 | [Fandom](https://dotaunderlords.fandom.com/wiki/How_to_play_guide_for_Dota_Underlords) |
| 与 Silver Lining 全局物品叠加 | ✅ 免费刷新 + 失败额外 +1 金同时生效 | [RBK 物品指南](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

**反滚雪球设计的完整性评价**：Underlords 用「8 连硬重置（削领先）+ 连败上限砍到 2 金（削追尾暴富）+ 输后免费刷新（保底追赶手段）」三件套，把经济曲线的方差整体压小。代价是「经济运营」的爽感被削弱——TFT 玩家引以为傲的「存 50 吃利息 + 连胜复利」在这里被硬截断（[RPS](https://www.rockpapershotgun.com/dota-underlords-and-the-autobattler-genre-is-struggling-to-keep-players)、[Inven Global](https://labs.invenglobal.com/articles/8589/the-latest-dota-underlords-update-sweeps-through-with-big-reworks-new-items-and-live-scoreboards)）。

### 4.5 反滚雪球设计的数学对比

| 局面 | TFT/自走棋 mod（无硬重置） | Underlords（8 连重置） | 差异 |
|---|---|---|---|
| 玩家 10 连胜 | 3 金/回合 × 后续每回合 | 第 8 连拿 4 金后归零 | 领先者被「强制减速」 |
| 玩家 5 连败 | 通常有较高连败金 | 2 金封顶（从 3 砍到 2） | 追尾也难暴富 |
| 结论 | 优势易复利 | 双向压平，中局悬念更强，但「爽感天花板」也被压低 | [Dot Esports](https://dotesports.com/dota-2/news/dota-underlords-full-patch-notes-july-4)、[Inven Global](https://labs.invenglobal.com/articles/8589/the-latest-dota-underlords-update-sweeps-through-with-big-reworks-new-items-and-live-scoreboards) |

---

## 第 5 章 5 阶物品系统（重点）：被删除的合成树与替代它的分阶成品制

### 5.1 必须先纠正的关键事实

> **任务书假设「Underlords 把 Dota 装备改成 5 阶合成（类似 Dota2 物品），有完整合成树」——这是错的。**

| 说法 | 事实 | 证据 |
|---|---|---|
| Underlords 有 5 阶合成树 | ❌ 错。Underlords **取消装备合成**，物品按 5 阶分档，野怪回合给三选一成品 | [微信装备系统简析](http://mp.weixin.qq.com/s?__biz=Mzg4OTExNDI1Nw==&mid=2247484036&idx=1&sn=c1d01fafc5c68acc5a3fda0cb6614240)：「去除了装备合成系统，且可以一键换装」；[3DM](https://ol.3dmgame.com/gl/50688.html)：「取消了物品合成机制，现在所有的物品均有一定概率直接抽到」；[Quarter to Three 论坛](https://forum.quartertothree.com/t/team-fight-tactics-riots-auto-chess-tft/142503/8)：「Underlords ... No item combining」；[Fandom Items](https://dotaunderlords.fandom.com/wiki/Items)：三选一成品 |
| Underlords 有配方合成树 | ❌ 错。它是「掉落成品 + 档次」，**不是**「散件 + 配方 → 合成」 | [dota2starbest](https://dota2starbest.home.blog/2019/12/07/dota-2-item-drop-faqce/)：「It's impossible to combine items in Underlords」 |
| 装备深度来自合成 | ❌ 深度来自「选哪件 + 给谁 + 全局物品搭配」，不是合成规划 | [GameVault](https://gamevaultmedia.com/dota-underlords-explained/)：「Unlike TFT, Underlords did not use a component-crafting system」 |

**为什么会混淆**：《Dota 自走棋》mod 和《Dota 2》本体确实有完整的「散件 → 成品」合成树；Underlords 的是从 mod 派生时**主动删掉**的。任务书描述的「5 阶合成」更接近 mod/Dota2 的物品体系。本章 5.3-5.4 给出「被删掉的那棵树」作对照，5.2 给出 Underlords 真正的 5 阶成品表。

### 5.2 Underlords 真正的 5 阶成品物品表（25+ 件）

来源：主表 [RBK Games 全物品指南](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/)，交叉 [ProGameGuides](https://progameguides.com/underlords/dota-underlords-items-list/)、[Fandom Items](https://dotaunderlords.fandom.com/wiki/Items)、[GameVault](https://gamevaultmedia.com/dota-underlords-explained/)。

#### 5.2.1 第 1 阶（12 件）

| 物品 | 类型 | 效果 | 来源 |
|---|---|---|---|
| Vitality Booster（生命增强器） | 防御 | +250 生命 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Blight Stone（枯萎之石） | 进攻 | 目标护甲 -3 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Brooch of the Martyr（殉道者胸针） | 辅助 | +50% 受击回蓝 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Soul Sucking Syphon（噬魂虹吸） | 全局 | 1 格内友军从术士技能/物品伤害中获得 25% 生命 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Strange Bedfellows（奇怪的同床者） | 全局 | 猎人打恶魔伤害 +30%/每个友方恶魔 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Claymore（阔剑） | 进攻 | +21 攻击 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Cloak（斗篷） | 防御 | +15% 魔抗 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Chainmail（锁子甲） | 防御 | +10 护甲 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Embarrassment of Riches（富得流油） | 全局 | 野怪回合物品选择 +1（变 4 选 1） | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Gloves of Haste（急速手套） | 进攻 | +20 攻速 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Unstable Reactor（不稳定反应堆） | 全局 | 发明家死亡爆炸，对敌人造成 20% 最大生命伤害 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Boots of Speed（速度之靴） | 辅助 | +100% 移速，+16 生命恢复 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

#### 5.2.2 第 2 阶（17 件）

| 物品 | 类型 | 效果 | 来源 |
|---|---|---|---|
| Silver Lining（一线希望） | 全局 | 失败时额外 +1 金 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Mask of Madness（疯狂面具） | 进攻 | +10 吸血、+40 攻速，但不能用技能 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Brooch of the Aggressor（侵略者胸针） | 辅助 | +100% 攻击回蓝 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Completing the Cycle（ completing the cycle） | 全局 | 德鲁伊死亡后尸体 6 秒治疗 1 格内友军 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Age of Chivalry（骑士时代） | 全局 | 每个 1 格内友方骑士使我方受伤 -10%（骑士自身无效） | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Forged in Battle（百战成钢） | 全局 | 蛮族单位每击杀一个单位 +50 生命 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Blink Dagger（闪烁匕首） | 辅助 | 闪烁到最远敌人背后 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Summoning Stone（召唤石） | 全局 | 召唤物 +150 生命、+30 攻速 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Tooth and Claw（牙与爪） | 全局 | 野蛮人每次攻击叠加流血 10 生命/秒 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Blade Mail（刃甲） | 全局 | 反弹 30% 伤害 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Smuggler（走私犯） | 全局 | 野怪回合物品档次 +1 档 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Fall From Grace（堕落） | 全局 | 每个人类单位都视为「无情」 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Unstoppable（不可阻挡） | 全局 | 战士受致命伤后多活 2 秒 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Indomitable Will（不屈意志） | 全局 | 人类种族debuff 效果减半 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Octarine Essence（奥卡林精华） | 辅助 | 技能冷却 -50% | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Coordinated Assault（协同进攻） | 全局 | 巨魔附近友军 +25 攻速 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Arcane Boots（奥术鞋） | 辅助 | 蓝量 >50% 时，1 格内友军 +25 蓝 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Aegis of the Immortal（不朽之守护） | 全局 | 保留连胜（输掉也不断） | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

#### 5.2.3 第 3 阶（13 件）

| 物品 | 类型 | 效果 | 来源 |
|---|---|---|---|
| Vanguard（先锋盾） | 防御 | +250 生命，50% 概率格挡 70 伤害 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Font of Creation（创造之源） | 全局 | 原始单位死亡后产生幻象 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Dragon's Hoard（龙之宝库） | 全局 | 龙每 1 金获 +1% 攻击伤害 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Hood of Defiance（挑战头巾） | 防御 | +50% 魔抗，+10 生命恢复 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Mekansm（梅肯斯姆） | 辅助 | 生命 <50% 时为 3 格内友军治疗 250 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Skull Basher（碎颅锤） | 进攻 | +25 攻击，20% 概率眩晕 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Elusive Targets（ elusive targets） | 全局 | 隐形单位战斗前 3 秒隐身 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Eye of Skadi（斯嘉蒂之眼） | 全局 | 持有者减速敌人，+400 生命 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Check the Bodies（搜尸） | 全局 | 蛮族击杀后 20% 概率 +1 金 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Shaman Pluck（萨满之勇） | 全局 | 攻击萨满时 5% 概率把攻击者变鸡 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Hunter's Focus（猎人专注） | 全局 | 每个攻击同一目标的猎人给猎人 +10% 攻击伤害 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Retaliate（反击） | 全局 | 攻击有鳞单位者受 80 伤害/秒，持续 3 秒 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Final Flash（最后闪光） | 全局 | 法师生命 <30% 时重置技能并回蓝 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| A Higher Class of Criminal（高级罪犯） | 全局 | 商店单位等级 +1（可达 10+） | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Pocket Sand（撒沙子） | 全局 | 刺客突进时 2 秒致盲 1 格内敌人 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

#### 5.2.4 第 4 阶（11 件）

| 物品 | 类型 | 效果 | 来源 |
|---|---|---|---|
| Dagon（达贡之神力） | 进攻 | 对生命 <50% 的随机敌人造成 800 伤害 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Black King Bar（黑皇杖） | 防御 | 敌人满蓝后自己魔免 7 秒 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Daedalus（代达罗斯之殇/大炮） | 进攻 | +80 攻击，30% 暴击 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Vicious Intent（恶毒意图） | 全局 | 上回合获胜则每个存活单位 +1 伤害 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Maelstrom（雷神之锤） | 进攻 | 25% 概率连锁闪电，4 敌各 100 伤害 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Refresher Orb（刷新球） | 辅助 | 攻击后重置技能并回 50 蓝 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Moon Shard（月光碎片） | 进攻 | +80 攻速 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Radiance（辉耀） | 进攻 | 2 格内敌人 60 伤害/秒 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Battle Fury（狂战斧） | 进攻 | 近战攻击对附近单位溅射 30% | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Friends and Family Discount（亲友折扣） | 全局 | 所有单位便宜 1 金 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Pipe of Insight（洞察烟斗） | 防御 | +50% 魔抗；敌人满蓝时 1 格内友军获得 400 魔法伤害盾 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

#### 5.2.5 第 5 阶（8 件）

| 物品 | 类型 | 效果 | 来源 |
|---|---|---|---|
| Recruiter（招募者） | 全局 | 刷新商店免费 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Expanded Roster（扩充名册） | 全局 | 最大英雄数 +1 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Divine Rapier（圣剑） | 全局 | +330 攻击；携带者输掉战斗则转给对手 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Desperate Measures（孤注一掷） | 全局 | 霸主每损失 5 生命，单位 +1% 蓝、+1% 伤害 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Bloodthorn（血棘） | 进攻 | +70 攻击；敌人蓝 >75% 时沉默 5 秒，对沉默目标必中且暴击 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Shiva's Guard（希瓦的守护） | 防御 | +10 护甲；释放冰霜波 3 格内 250 伤害并减速 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Assault Cuirass（强袭胸甲） | 防御 | 自己和相邻友军 +15 攻速/+10 护甲；相邻敌人 -15 攻速/-10 护甲 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| Heart of Tarrasque（恐鳌之心） | 防御 | +1000 生命，每秒回复 2% | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

### 5.3 「被删掉的那棵树」：Dota 自走棋 mod / Dota 2 的经典合成谱系（对照用）

> 这部分**不是 Underlords 的机制**，是它立项时删掉的东西。保留原因：任务书要「完整合成树至少 15 件」，而这正是理解「Underlords 改了什么、为什么装备深度反而变浅」的关键对照物。

| 成品（阶） | 配方（散件） | 效果 | 来源 |
|---|---|---|---|
| 恢复之球（1） | 生命之戒 + 魔能晶石 | 生命/魔法恢复 | [9game 合成表](https://www.9game.cn/news/10570731.html) |
| 屠魔斗篷（2） | 恢复指环 + 生命之戒 + 抗魔披风 | 魔抗 + 回复 | [9game](https://www.9game.cn/news/10570731.html) |
| 疯狂面具（2） | 木棍 + 饮血面具 | 吸血 + 攻速 | [9game](https://www.9game.cn/news/10570731.html) |
| 巫毒法杖（2） | 披肩 + 魔能法杖 | 法伤 | [9game](https://www.9game.cn/news/10570731.html) |
| 魔晶剑（2） | 断剑 + 白骨爪 | 攻击 + 特效 | [9game](https://www.9game.cn/news/10570731.html) |
| 龙骨盾（3） | 盾牌 + 生命之戒 + 生命晶石 | 格挡 + 生命 | [9game](https://www.9game.cn/news/10570731.html) |
| 刃甲（3） | 断剑 + 牛皮甲 | 反弹伤害 | [9game](https://www.9game.cn/news/10570731.html) |
| 魔血利斧（3） | 符文石锤 + 符文石锤 + 魔血晶石 | 攻击 + 吸血 | [9game](https://www.9game.cn/news/10570731.html) |
| 冥魂魔晶（3） | 冥魂碎片 + 冥魂碎片 | 法伤 | [9game](https://www.9game.cn/news/10570731.html) |
| 万钧神棍（3） | 幽魂利刃 + 木棍 + 鱼叉 | 攻速 | [9game](https://www.9game.cn/news/10570731.html) |
| 蛮荒战甲（4） | 牛皮甲 + 钢板甲 + 冥魂碎片 | 护甲 + 生命 | [9game](https://www.9game.cn/news/10570731.html) |
| 冲击法杖（1→5 级） | 精灵头饰 + 魔能法杖；每级 +1 魔能法杖 | 逐级增强 | [9game](https://www.9game.cn/news/10570731.html) |
| 刷新球（4） | 恢复之球 + 恢复之球 | 重置技能 | [9game](https://www.9game.cn/news/10570731.html) |
| 魔龙之心（5） | 生命晶石 + 生命晶石 + 龙血巨斧 | 高生命 + 回复 | [9game](https://www.9game.cn/news/10570731.html) |
| 龙骨大炮（5） | 魔晶剑 + 幽魂利刃 | 高攻击 + 暴击 | [9game](https://www.9game.cn/news/10570731.html) |
| 雷鸣重锤（4） | 雷电之锤 + 冥魂碎片 | 连锁闪电 | [9game](https://www.9game.cn/news/10570731.html) |
| 惊魂电锯（4） | 幽魂利刃 + 灌魔面具 | 攻速 + 吸血 | [9game](https://www.9game.cn/news/10570731.html) |

Dota 2 本体同源配方的交叉印证（水晶剑 = 阔剑 + 攻击之爪；黯灭 = 秘银锤 ×2 + 枯萎之石；强袭胸甲 = 板甲 + 锁子甲 + 振奋宝石；圣剑 = 圣者遗物 + 恶魔刀锋；恐鳌之心 = 掠夺者之斧 + 活力之球；达贡之神力 = 魔力法杖 + 王冠，可升级）（[3DM 自走棋装备合成](https://page.sm.cn/blm/midpage-317/index?h=ol.3dmgame.com&id=10_432d0578747ea339933a67d4bcacec1f)）。

### 5.3b 完整合成树逐件展开（20 件，配方 + 效果 + 数值）

> 本节逐件展开「Underlords 删掉的那棵树」——来源为 Dota 自走棋 mod 的公开合成表（[9game 合成表](https://www.9game.cn/news/10570731.html)、[ackurdeeve 属性表](http://www.ackurdeeve.com/201902/dota2chessitem1/)）与 Dota 2 本体同源配方（[3DM 同源配方](https://page.sm.cn/blm/midpage-317/index?h=ol.3dmgame.com&id=10_432d0578747ea339933a67d4bcacec1f)）。**这不是 Underlords 的机制**，是它立项时删除的对象；每件附「在 Underlords 里变成了什么」，用来看清改动方向。括号内数字为 mod/Dota2 版本数值，随版本浮动。

#### 5.3b.1 恢复之球（1 阶）

| 字段 | 内容 |
|---|---|
| 配方 | 生命之戒 + 魔能晶石 |
| 效果 | 提供生命与魔法恢复，作为后续高级回复装的基底 |
| 数值 | 具体回复量随版本变动；mod 中属低级过渡装（[9game](https://www.9game.cn/news/10570731.html)） |
| 在 Underlords 里 | 「恢复之球」作为可合成散件的身份被删除；Underlords 直接给成品，如 Vitality Booster +250 生命（[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/)） |
| 来源 | [9game 合成表](https://www.9game.cn/news/10570731.html) |

#### 5.3b.2 屠魔斗篷（2 阶）

| 字段 | 内容 |
|---|---|
| 配方 | 恢复指环 + 生命之戒 + 抗魔披风 |
| 效果 | 同时提供生命恢复与魔法抗性，对抗法伤阵容 |
| 数值 | 魔抗约 +30 量级（[ackurdeeve 属性表](http://www.ackurdeeve.com/201902/dota2chessitem1/)） |
| 在 Underlords 里 | 被拆成独立的 Cloak（+15% 魔抗）与 Hood of Defiance（+50% 魔抗、+10 回血）两件成品三选一（[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/)） |
| 来源 | [9game](https://www.9game.cn/news/10570731.html)、[ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/) |

#### 5.3b.3 疯狂面具（2 阶）

| 字段 | 内容 |
|---|---|
| 配方 | 木棍 + 饮血面具（Dota2 同源：吸血面具 + 短棍） |
| 效果 | 吸血 + 攻速，典型物理核心装 |
| 数值 | 生命偷取 +10%、攻击速度 +30（Dota2 版 +40 攻速；[ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/)、[3DM](https://page.sm.cn/blm/midpage-317/index?h=ol.3dmgame.com&id=10_432d0578747ea339933a67d4bcacec1f)） |
| 在 Underlords 里 | 变成 2 阶成品 Mask of Madness：+10 吸血、+40 攻速、**但持有者不能用技能**——新增代价，把「无脑吸血」变成取舍（[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/)） |
| 来源 | [9game](https://www.9game.cn/news/10570731.html)、[3DM 同源配方](https://page.sm.cn/blm/midpage-317/index?h=ol.3dmgame.com&id=10_432d0578747ea339933a67d4bcacec1f) |

#### 5.3b.4 巫毒法杖（2 阶）

| 字段 | 内容 |
|---|---|
| 配方 | 披肩 + 魔能法杖 |
| 效果 | 提升法术伤害 |
| 数值 | 法伤加成，mod 中为法师过渡装（[9game](https://www.9game.cn/news/10570731.html)） |
| 在 Underlords 里 | 法伤强化改由法师联盟「敌人 -40%/-100% 魔抗」与 Mage 相关成品承担（[Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview)） |
| 来源 | [9game](https://www.9game.cn/news/10570731.html) |

#### 5.3b.5 魔晶剑（2 阶）

| 字段 | 内容 |
|---|---|
| 配方 | 断剑 + 白骨爪 |
| 效果 | 攻击力 + 暴击/溅射雏形，是高级输出装的前置 |
| 数值 | mod 中攻击 +15、15% 概率 1.5 倍伤害量级（[ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/)） |
| 在 Underlords 里 | 成为 5 阶「龙骨大炮」的配方前置被删除；Underlords 直接给 4 阶 Daedalus（+80 攻击、30% 暴击）（[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/)） |
| 来源 | [9game](https://www.9game.cn/news/10570731.html)、[ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/) |

#### 5.3b.6 龙骨盾（3 阶）

| 字段 | 内容 |
|---|---|
| 配方 | 盾牌 + 生命之戒 + 生命晶石 |
| 效果 | 生命 + 格挡，典型坦克装 |
| 数值 | 最大 HP +250、HP 恢复 +10、50% 概率格挡 50 伤害量级（[ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/)） |
| 在 Underlords 里 | 对应 3 阶成品 Vanguard：+250 生命、50% 概率格挡 70 伤害——数值几乎原样搬运，但**不需要合成了**（[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/)） |
| 来源 | [9game](https://www.9game.cn/news/10570731.html)、[ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/) |

#### 5.3b.7 刃甲（3 阶）

| 字段 | 内容 |
|---|---|
| 配方 | 断剑 + 牛皮甲（Dota2 同源：锁子甲 + 阔剑） |
| 效果 | 反弹伤害，克制高攻速物理核心 |
| 数值 | 护甲 +5、攻击力 +10、反弹 10% 伤害给攻击者量级（[ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/)） |
| 在 Underlords 里 | 变成 2 阶**全局**物品 Blade Mail：反弹 30% 伤害，全队生效无需装备——从「单件装备」升级为「团队抉择」（[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/)） |
| 来源 | [9game](https://www.9game.cn/news/10570731.html)、[3DM](https://page.sm.cn/blm/midpage-317/index?h=ol.3dmgame.com&id=10_432d0578747ea339933a67d4bcacec1f) |

#### 5.3b.8 魔血利斧（3 阶）

| 字段 | 内容 |
|---|---|
| 配方 | 符文石锤 + 符文石锤 + 魔血晶石 |
| 效果 | 攻击 + 吸血，持续作战 |
| 数值 | 攻击 +15 量级，吸血比例随版本（[ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/)） |
| 在 Underlords 里 | 吸血改由 Warlock 联盟（全队 +15%/30%/50% 吸血）与 Mask of Madness 承担（[Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview)） |
| 来源 | [9game](https://www.9game.cn/news/10570731.html) |

#### 5.3b.9 冥魂魔晶（3 阶）

| 字段 | 内容 |
|---|---|
| 配方 | 冥魂碎片 + 冥魂碎片 |
| 效果 | 法术伤害装，作为高级法装前置 |
| 数值 | 目标魔抗 -60 量级（[ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/)） |
| 在 Underlords 里 | 减魔抗效果改由 Mage 联盟（敌人 -40%/-100% 魔抗）承载，物品端由 Dagon（4 阶，800 伤害）接手（[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/)） |
| 来源 | [9game](https://www.9game.cn/news/10570731.html)、[ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/) |

#### 5.3b.10 万钧神棍（3 阶）

| 字段 | 内容 |
|---|---|
| 配方 | 幽魂利刃 + 木棍 + 鱼叉 |
| 效果 | 攻速型输出装 |
| 数值 | 攻击速度 +30 量级（[ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/)） |
| 在 Underlords 里 | 攻速装被拆成 Gloves of Haste（+20）、Moon Shard（+80）、Assault Cuirass（+15 光环）三档成品（[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/)） |
| 来源 | [9game](https://www.9game.cn/news/10570731.html) |

#### 5.3b.11 蛮荒战甲（4 阶）

| 字段 | 内容 |
|---|---|
| 配方 | 牛皮甲 + 钢板甲 + 冥魂碎片 |
| 效果 | 高护甲 + 生命，顶级坦克装 |
| 数值 | 护甲 +20 量级（[ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/)） |
| 在 Underlords 里 | 对应 5 阶 Assault Cuirass：自身与相邻友军 +15 攻速/+10 护甲，相邻敌人 -15 攻速/-10 护甲——从纯防御变成攻防光环（[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/)） |
| 来源 | [9game](https://www.9game.cn/news/10570731.html)、[ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/) |

#### 5.3b.12 冲击法杖（1→5 级，可逐级升级）

| 字段 | 内容 |
|---|---|
| 配方 | 1 级：精灵头饰 + 魔能法杖；2 级：冲击法杖 1 级 + 魔能法杖；每升一级 +1 魔能法杖 |
| 效果 | 唯一**可逐级升级**的法杖，投入越多越强 |
| 数值 | 五级封顶，每级强化法伤（[9game](https://www.9game.cn/news/10570731.html)） |
| 在 Underlords 里 | 这种「一件装备吃多个散件逐级升」的深度被完全删除；Underlords 的 Dagon 是 4 阶成品，没有多级成长（[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/)） |
| 来源 | [9game](https://www.9game.cn/news/10570731.html) |

#### 5.3b.13 刷新球（4 阶）

| 字段 | 内容 |
|---|---|
| 配方 | 恢复之球 + 恢复之球（Dota2 同源：坚韧球 + 坚韧球；坚韧球 = 治疗指环 + 虚无宝石） |
| 效果 | 重置技能 CD，让核心英雄二次放技能 |
| 数值 | HP 恢复 +20、攻击回蓝 +200%、每 30 秒重置技能 CD 量级（[ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/)、[3DM](https://page.sm.cn/blm/midpage-317/index?h=ol.3dmgame.com&id=10_432d0578747ea339933a67d4bcacec1f)） |
| 在 Underlords 里 | 变成 4 阶成品 Refresher Orb：**攻击后**重置技能并回 50 蓝——触发条件具体化（[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/)） |
| 来源 | [9game](https://www.9game.cn/news/10570731.html)、[ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/) |

#### 5.3b.14 魔龙之心（5 阶）

| 字段 | 内容 |
|---|---|
| 配方 | 生命晶石 + 生命晶石 + 龙血巨斧（Dota2 同源：掠夺者之斧 + 活力之球） |
| 效果 | 顶级生命装，坦克核心 |
| 数值 | 最大 HP +1000、每 2 秒恢复 1% 生命量级（[ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/)） |
| 在 Underlords 里 | 对应 5 阶 Heart of Tarrasque：+1000 生命、每秒回复 2%——数值几乎保留，但改为成品三选一（[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/)） |
| 来源 | [9game](https://www.9game.cn/news/10570731.html)、[ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/) |

#### 5.3b.15 龙骨大炮（5 阶）

| 字段 | 内容 |
|---|---|
| 配方 | 魔晶剑 + 幽魂利刃 |
| 效果 | 顶级物理输出，高攻 + 暴击 |
| 数值 | 攻击 +150 量级（[ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/)） |
| 在 Underlords 里 | 对应 4 阶 Daedalus（+80 攻击、30% 暴击）与 5 阶 Divine Rapier（+330 攻击，输了会转给对手）——把「高攻」拆成两件并加入风险机制（[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/)） |
| 来源 | [9game](https://www.9game.cn/news/10570731.html)、[ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/) |

#### 5.3b.16 雷鸣重锤（4 阶）

| 字段 | 内容 |
|---|---|
| 配方 | 雷电之锤 + 冥魂碎片（Dota2 同源：漩涡 = 秘银锤 + 标枪；雷神之锤 = 漩涡 + 振奋宝石） |
| 效果 | 连锁闪电，清场型输出 |
| 数值 | 攻击 +25、25% 概率连锁闪电对最多 4 个敌人各 100 伤害量级（[ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/)、[3DM](https://page.sm.cn/blm/midpage-317/index?h=ol.3dmgame.com&id=10_432d0578747ea339933a67d4bcacec1f)） |
| 在 Underlords 里 | 对应 4 阶 Maelstrom：25% 概率连锁闪电，4 敌各 100 伤害——数值原样保留（[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/)） |
| 来源 | [9game](https://www.9game.cn/news/10570731.html)、[ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/) |

#### 5.3b.17 惊魂电锯（4 阶）

| 字段 | 内容 |
|---|---|
| 配方 | 幽魂利刃 + 灌魔面具 |
| 效果 | 攻速 + 吸血的持续输出装 |
| 数值 | 攻击 +50、攻速 +30、攻击时 25% 特效量级（[ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/)） |
| 在 Underlords 里 | 攻速与吸血被拆到 Moon Shard / Mask of Madness 两件独立成品（[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/)） |
| 来源 | [9game](https://www.9game.cn/news/10570731.html)、[ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/) |

#### 5.3b.18 强袭胸甲（6 阶，Dota2 顶级）

| 字段 | 内容 |
|---|---|
| 配方 | 板甲 + 锁子甲 + 振奋宝石 |
| 效果 | 攻防双向光环，顶级团队装 |
| 数值 | 1 格内友军护甲 +10/攻速 +15；1 格内敌人护甲 -10/攻速 -15（[ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/)、[3DM](https://page.sm.cn/blm/midpage-317/index?h=ol.3dmgame.com&id=10_432d0578747ea339933a67d4bcacec1f)） |
| 在 Underlords 里 | 对应 5 阶 Assault Cuirass：自身及相邻友军 +15 攻速/+10 护甲，相邻敌人 -15 攻速/-10 护甲——几乎完整继承光环设计（[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/)） |
| 来源 | [ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/)、[3DM](https://page.sm.cn/blm/midpage-317/index?h=ol.3dmgame.com&id=10_432d0578747ea339933a67d4bcacec1f) |

#### 5.3b.19 圣剑（7 阶，Dota2 顶级）

| 字段 | 内容 |
|---|---|
| 配方 | 圣者遗物 + 恶魔刀锋 |
| 效果 | 极高攻击力，死亡掉落——高风险高回报 |
| 数值 | 攻击 +150 以上量级（Dota2 中约 +300；[ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/)、[3DM](https://page.sm.cn/blm/midpage-317/index?h=ol.3dmgame.com&id=10_432d0578747ea339933a67d4bcacec1f)） |
| 在 Underlords 里 | 对应 5 阶 Divine Rapier：+330 攻击，**携带者输掉战斗则转给对手**——保留了「死亡掉落」的戏剧性（[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/)） |
| 来源 | [ackurdeeve](http://www.ackurdeeve.com/201902/dota2chessitem1/)、[3DM](https://page.sm.cn/blm/midpage-317/index?h=ol.3dmgame.com&id=10_432d0578747ea339933a67d4bcacec1f) |

#### 5.3b.20 达贡之神力（可升级，Dota2）

| 字段 | 内容 |
|---|---|
| 配方 | 魔力法杖 + 王冠；升级 = 原达贡之神力 + 魔力法杖（每级自动升级） |
| 效果 | 点杀残血，可逐级升到高级 |
| 数值 | 单发伤害随等级提升；Underlords 版 4 阶 Dagon 对生命 <50% 的随机敌人造成 800 伤害（[3DM](https://page.sm.cn/blm/midpage-317/index?h=ol.3dmgame.com&id=10_432d0578747ea339933a67d4bcacec1f)、[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/)） |
| 在 Underlords 里 | 「可逐级升级」被删除，改为固定 4 阶成品 Dagon；Underlords 中没有多级物品（[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/)） |
| 来源 | [3DM](https://page.sm.cn/blm/midpage-317/index?h=ol.3dmgame.com&id=10_432d0578747ea339933a67d4bcacec1f)、[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

#### 5.3b 小结：合成树被删除后留下的「设计空洞」

| 被删除的合成深度 | Underlords 的替代 | 净效果 |
|---|---|---|
| 散件收集与记忆负担 | 成品三选一 | 上手更快 |
| 「差一件就合成」的期待感 | 第 3 张卡发光（仅升星有，物品无） | 物品端缺少收集悬念 |
| 多级升级（冲击法杖、达贡） | 固定 5 阶 | 长线投入感消失 |
| 散件搭配的排列组合 | 全局物品 + 联盟绑定 | 策略从「配方」转到「阵容匹配」 |
| 6 神装单核的极限堆叠 | 每英雄 1 槽 | 上限被压平（[3DM 简评](https://ol.3dmgame.com/gl/50688.html)） |

### 5.4 为什么这样设计 + 对装备深度的影响

| 设计目标 | 手段 | 实际结果 | 来源 |
|---|---|---|---|
| 新手友好 | 删除合成，给成品三选一；英雄 1 装备槽且可自由换 | 「不用再纠结这个怎么合、合什么、差什么」 | [微信简析](http://mp.weixin.qq.com/s?__biz=Mzg4OTExNDI1Nw==&mid=2247484036&idx=1&sn=c1d01fafc5c68acc5a3fda0cb6614240) |
| 降低随机性不公平 | 野怪回合**保证**给选择，而非概率掉落 | 「选择 = 决策」，可玩性提高 | [BlueStacks](https://www.bluestacks.com/blog/game-guides/dota-underlords/perfect-itemization-en.html)、[52pk](https://pc.52pk.com/slg/7323022.shtml) |
| 防止单核膨胀 | 每英雄 1 槽；装备可自由脱下再给核心 | 避免「6 神装 PA 杀全家」 | [3DM 简评](https://ol.3dmgame.com/gl/50688.html) |
| 保留构筑深度 | 用**全局物品**（无需装备、全队/全联盟生效）替代合成树 | 深度从「合成路径」转到「选哪件全局 + 配哪个联盟」 | [ProGameGuides](https://progameguides.com/underlords/dota-underlords-items-list/) |
| 意外副作用 | 低阶装备后期变废；全局物品只对特定联盟生效，选错等于白拿 | 「宁可选低阶通用装，也别选用不上的高阶联盟装」 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

**对自走棋装备深度的结论**：Underlords 把装备从「**玩家主动规划的合成树**」降级成「**系统给定选项的选择树**」。规划维度少了（不用存散件、不用记配方），选择维度多了（三选一 + 给谁 + 换装）。这是一种「**用可控性换深度**」的交易——降低了挫败，也降低了天花板。对比 TFT 保留的「组件两两合成 + 选秀抢装」，Underlords 在装备策略的上限上明显更浅（[GameVault](https://gamevaultmedia.com/dota-underlords-explained/)、[Quarter to Three](https://forum.quartertothree.com/t/team-fight-tactics-riots-auto-chess-tft/142503/8)）。

### 5.5 物品掉落概率表（拆包数据）

| 回合 | 野怪名 | 1 阶 | 2 阶 | 3 阶 | 4 阶 | 5 阶 | 来源 |
|---|---|---|---|---|---|---|---|
| 1 | Warmup | 100% | — | — | — | — | [Esports Tales](https://www.esportstales.com/dota-underlords/item-drop-rate-by-creep-wave) |
| 2 | Sparring | 80% | 20% | — | — | — | [Esports Tales](https://www.esportstales.com/dota-underlords/item-drop-rate-by-creep-wave) |
| 3 | Gear up | 70% | 30% | — | — | — | [Esports Tales](https://www.esportstales.com/dota-underlords/item-drop-rate-by-creep-wave) |
| 10 | Golem | 20% | 80% | — | — | — | [Esports Tales](https://www.esportstales.com/dota-underlords/item-drop-rate-by-creep-wave) |
| 15 | Wolf | — | 70% | 30% | — | — | [Esports Tales](https://www.esportstales.com/dota-underlords/item-drop-rate-by-creep-wave) |
| 20 | Furbolg | — | 30% | 70% | — | — | [Esports Tales](https://www.esportstales.com/dota-underlords/item-drop-rate-by-creep-wave) |
| 25 | Vulture | — | — | 70% | 30% | — | [Esports Tales](https://www.esportstales.com/dota-underlords/item-drop-rate-by-creep-wave) |
| 30 | Lizard | — | — | 50% | 50% | — | [Esports Tales](https://www.esportstales.com/dota-underlords/item-drop-rate-by-creep-wave) |
| 35 | Dragon | — | — | 20% | 80% | — | [Esports Tales](https://www.esportstales.com/dota-underlords/item-drop-rate-by-creep-wave) |
| 40 | Troll | — | — | — | 70% | 30% | [Steam 中文公告](https://steamcommunity.com/games/underlords/announcements/detail/1654436877744268905) |
| 45 | 年兽 | — | — | — | 50% | 50%+ | [Steam 中文公告](https://steamcommunity.com/games/underlords/announcements/detail/1654436877744268905) |

---

## 第 6 章 羁绊/联盟系统完整表：23 个联盟及断点

### 6.1 总览

Underlords 把羁绊叫 **Alliance（联盟）**。每个英雄属于 **2–3 个**联盟；上场同联盟英雄达到人数门槛即激活一档（[Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview)、[RPS 23 联盟榜](https://www.rockpapershotgun.com/dota-underlords-alliances-tier-list-october-the-best-alliances-in-dota-underlords-2)）。断点用「竖线（vertical lines）」可视化：图标下方几条竖线，填满一条激活一档；大联盟（如刺客）每线 3 人、9 人满，小联盟（如 Blood-Bound）每线 2 人（[TapTap 联盟说明](https://www.taptap.io/post/31720)）。

版本基准：下表以 **2019-06/07 上线期快照**为主（Inven Global 2019-06-26 完整表），部分后期改动在备注标出；Season 1 起部分联盟/英雄**赛季轮换**（[GameVault](https://gamevaultmedia.com/dota-underlords-explained/)）。

### 6.2 完整 23 联盟表

| # | 联盟 | 成员英雄 | 断点与效果 | 类型 | 来源 |
|---|---|---|---|---|---|
| 1 | **Assassins 刺客** | Bloodseeker, Bounty Hunter, Morphling, QoP, Viper, PA, Templar Assassin, Sand King, Slark | 3：10% 概率 300% 暴击；6：20%/400%；9：30%/500%（后期版本改为 15%/325% 并附加 WOUNDED 减疗） | 垂直 3/6/9 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview)、[Fandom Alliances](https://dotaunderlords.fandom.com/wiki/Alliances) |
| 2 | **Blood-Bound 血亲** | Ogre Magi, Warlock | 2：任一血亲死亡，其他血亲剩余战斗 +100% 攻击 | 小联盟 2 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 3 | **Brawny 蛮力** | Axe, Beastmaster, Disruptor, Juggernaut | 2：全蛮力 +200 最大生命；4：+500（后期版改为「每次击杀 +5/+10 最大生命，按星级乘」） | 2/4 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview)、[Fandom](https://dotaunderlords.fandom.com/wiki/Alliances) |
| 4 | **Deadeye 神射手** | Gyrocopter, Sniper | 2：全神射手优先攻击生命最低的敌人 | 2 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 5 | **Demon 恶魔** | Chaos Knight, Doom, QoP, Shadow Fiend, Terrorblade | 1：场上**只有一种**恶魔时，所有恶魔 +50% 纯伤害 | 条件型 1 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 6 | **Demon Hunter 恶魔猎手** | Anti-Mage, Terrorblade | 1：废掉对手恶魔联盟；2：废掉对手恶魔 + 己方恶魔 +50% 纯伤 | 1/2 反制型 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 7 | **Dragon 龙** | Dragon Knight, Puck, Viper | 2：龙解锁额外龙族能力（DK 老年龙形态 / Puck 相位转移 / Viper 腐蚀皮肤） | 2 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 8 | **Druid 德鲁伊** | Enchantress, Lone Druid, Nature's Prophet, Treant Protector | 2：最低星德鲁伊回合开始升 1 级；4：最低的 2 个升 1 级（仅回合内有效） | 2/4 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 9 | **Elusive 灵动** | AM, Luna, Mirana, Nature's Prophet, PA, Puck, TA, Treant, Windranger | 3：+20% 闪避；6：+45%；9：+75% | 垂直 3/6/9 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 10 | **Heartless 无情** | Abaddon, Drow Ranger, Lich, Necrophos, Pudge | 2：敌人 -5 护甲；4：-10；6：-20 | 2/4/6 减益 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 11 | **Human 人类** | Bloodseeker, Crystal Maiden, Dragon Knight, KotL, Kunkka, Lina, Lycan, Omniknight | 2：20% 概率攻击沉默 4 秒；4：44%；6：66% | 2/4/6 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 12 | **Hunter 猎人** | Beastmaster, Drow, Medusa, Mirana, Sniper, Tidehunter, Windranger | 3：20% 概率快速攻击 2 次；6：35% | 3/6 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 13 | **Inventor 发明家** | Clockwerk, Gyrocopter, Techies, Timbersaw, Tinker | 2：+15 生命恢复；4：+40 | 2/4 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 14 | **Knight 骑士** | Abaddon, Batrider, Chaos Knight, Dragon Knight, Luna, Omniknight | 2：骑士受物理/魔法伤害 -15%，相邻骑士再 -20%；4：-25%/+25%；6：-35%/+30% | 2/4/6 防御 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 15 | **Mage 法师** | Crystal Maiden, KotL, Lich, Lina, Ogre Magi, Puck, Razor | 3：敌人 -40% 魔抗；6：-100% | 3/6 减益 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 16 | **Primordial 原始** | Arc Warden, Enigma, Morphling, Razor, Tiny | 2：被击时 30% 概率缴械近战攻击者 4 秒；4：全队同效 | 2/4 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 17 | **Savage  savage** | Enchantress, Lone Druid, Lycan, Sand King, Tusk, Venomancer | 2：全队 +10% 攻击伤害；4：+25%；6：+45% | 2/4/6 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 18 | **Scaled 有鳞** | Medusa, Slardar, Slark, Tidehunter | 2：全队 +30% 魔抗；4：+50% | 2/4 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 19 | **Scrappy 破烂** | Alchemist, Bounty Hunter, Clockwerk, Techies, Timbersaw, Tinker | 3：随机 1 友军 +9 护甲/+8 生命恢复，人少于对手时翻倍；6：全队同效 | 3/6 劣势补偿 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 20 | **Shaman 萨满** | Arc Warden, Disruptor, Shadow Shaman | 2：战斗开始随机 1 敌人变青蛙 6 秒 | 2 控制 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 21 | **Troll 巨魔** | Batrider, Shadow Shaman, Troll Warlord, Witch Doctor | 2：巨魔 +35 攻速；4：巨魔 +65 攻速、其他友军 +30 攻速 | 2/4 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 22 | **Warlock 术士** | Alchemist, Enigma, Necrophos, Shadow Fiend, Venomancer, Warlock, Witch Doctor | 2：全队 +15% 吸血；4：+30%；6：+50% | 2/4/6 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 23 | **Warrior 战士** | Axe, Doom, Juggernaut, Kunkka, Lycan, Pudge, Slardar, Tiny, Troll Warlord, Tusk | 3：战士 +10 护甲；6：+15；9：+25 | 垂直 3/6/9 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |

### 6.2b 逐联盟深度展开（23 个）

> 每个联盟一个小节，展开「成员构成 / 断点数值 / 战斗中的实际作用 / 设计意图 / 与全局物品的联动」。主源：[Inven Global 2019-06 完整表](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview)、[Fandom Alliances 后期版](https://dotaunderlords.fandom.com/wiki/Alliances)、[RBK 物品表](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/)。

#### 6.2b.1 刺客（Assassins）——垂直 3/6/9 的教科书

| 字段 | 内容 |
|---|---|
| 成员 | Bloodseeker、Bounty Hunter、Morphling、Queen of Pain、Viper、Phantom Assassin、Templar Assassin、Sand King、Slark（9 人满档） |
| 断点数值 | 3：10% 概率 300% 暴击；6：20%/400%；9：30%/500%（后期版本改为 15%/325% 且附加 WOUNDED——暴击后目标 3 秒内受到的治療 -75%/-100%） |
| 实战作用 | 纯输出型垂直羁绊；9 刺客是「全押」路线，牺牲所有前排与其他联盟 |
| 设计意图 | 竖线可视化（每线 3 人）让玩家一眼看懂「还差 3 个才满」 |
| 物品联动 | Pocket Sand（3 阶）：刺客突进时 2 秒致盲 1 格内敌人 |
| 来源 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview)、[Fandom](https://dotaunderlords.fandom.com/wiki/Alliances)、[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

#### 6.2b.2 血亲（Blood-Bound）——最小联盟

| 字段 | 内容 |
|---|---|
| 成员 | Ogre Magi、Warlock（仅 2 人） |
| 断点 | 2：任一血亲死亡，其他血亲剩余战斗 +100% 攻击伤害 |
| 实战作用 | 低门槛、无站位要求；「死一个强化另一个」是内置逆转 |
| 设计意图 | 小联盟只需 2 人，适合作为水平构筑的补充档 |
| 来源 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |

#### 6.2b.3 蛮力（Brawny）——击杀滚雪球型

| 字段 | 内容 |
|---|---|
| 成员 | Axe、Beastmaster、Disruptor、Juggernaut（4 人） |
| 断点 | 早期版：2：+200 最大生命；4：+500。后期版：2：每个蛮力击杀 +5 最大生命（按星级乘）；4：+10 |
| 实战作用 | 越打越肉的滚雪球型坦克羁绊；与「Forged in Battle」（2 阶全局：每个蛮力击杀 +50 生命）叠加 |
| 来源 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview)、[Fandom](https://dotaunderlords.fandom.com/wiki/Alliances)、[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

#### 6.2b.4 神射手（Deadeye）——锁定残血

| 字段 | 内容 |
|---|---|
| 成员 | Gyrocopter、Sniper（2 人） |
| 断点 | 2：全神射手优先攻击生命最低的敌人 |
| 实战作用 | 自动集火残血，提高收割效率；无数值加成而是「行为改变」 |
| 设计意图 | 用「目标选择规则」而非属性做羁绊，增加机制多样性 |
| 来源 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |

#### 6.2b.5 恶魔（Demon）——条件型单一种类

| 字段 | 内容 |
|---|---|
| 成员 | Chaos Knight、Doom、Queen of Pain、Shadow Fiend、Terrorblade（5 人） |
| 断点 | 1：场上**只有一种**恶魔单位时，所有恶魔 +50% 纯伤害 |
| 实战作用 | 「少即是多」反直觉：上 2 种恶魔反而失效；逼玩家只带 1 种恶魔 |
| 设计意图 | 制造「凑齐 vs 精简」的反向决策；与恶魔猎手形成攻防博弈 |
| 来源 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |

#### 6.2b.6 恶魔猎手（Demon Hunter）——反制型

| 字段 | 内容 |
|---|---|
| 成员 | Anti-Mage、Terrorblade（2 人） |
| 断点 | 1：废掉对手恶魔联盟；2：废对手恶魔 + 己方恶魔 +50% 纯伤 |
| 实战作用 | 看到对手走恶魔就上 1 个 AM 直接废掉；2 人时自己也能吃恶魔收益 |
| 设计意图 | 把「对手构筑」纳入自己的选卡变量，形成 meta 博弈 |
| 来源 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |

#### 6.2b.7 龙（Dragon）——解锁额外能力

| 字段 | 内容 |
|---|---|
| 成员 | Dragon Knight、Puck、Viper（3 人） |
| 断点 | 2：龙解锁额外龙族能力——DK 老年龙形态、Puck 相位转移、Viper 腐蚀皮肤 |
| 实战作用 | 不是数值加成而是「给英雄多一个技能」，改变打法 |
| 设计意图 | 羁绊与英雄个性绑定，强化 Dota IP 代入感 |
| 来源 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |

#### 6.2b.8 德鲁伊（Druid）——临时升星

| 字段 | 内容 |
|---|---|
| 成员 | Enchantress、Lone Druid、Nature's Prophet、Treant Protector（4 人） |
| 断点 | 2：回合开始最低星德鲁伊升 1 级；4：最低的 2 个升 1 级（仅回合内有效） |
| 实战作用 | 用「临时 2 星」低成本获得高星战力，后期转型平滑 |
| 物品联动 | Completing the Cycle（2 阶）：德鲁伊死后尸体 6 秒治疗 1 格内友军 |
| 来源 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview)、[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

#### 6.2b.9 灵动（Elusive）——垂直 3/6/9 闪避

| 字段 | 内容 |
|---|---|
| 成员 | Anti-Mage、Luna、Mirana、Nature's Prophet、Phantom Assassin、Puck、Templar Assassin、Treant Protector、Windranger（9 人） |
| 断点 | 3：+20% 闪避；6：+45%；9：+75% |
| 实战作用 | 高闪避克制物理队，但对法伤无效；与刺客同为 9 人垂直档 |
| 物品联动 | Elusive Targets（3 阶）：灵动单位战斗前 3 秒隐身 |
| 来源 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview)、[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

#### 6.2b.10 无情（Heartless）——敌方减甲

| 字段 | 内容 |
|---|---|
| 成员 | Abaddon、Drow Ranger、Lich、Necrophos、Pudge（5 人） |
| 断点 | 2：敌人 -5 护甲；4：-10；6：-20 |
| 实战作用 | 全队增伤型减益，配合物理核心收益最大 |
| 物品联动 | Fall From Grace（2 阶）：每个人类单位都视为无情（扩展凑数） |
| 来源 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview)、[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

#### 6.2b.11 人类（Human）——沉默链

| 字段 | 内容 |
|---|---|
| 成员 | Bloodseeker、Crystal Maiden、Dragon Knight、Keeper of the Light、Kunkka、Lina、Lycan、Omniknight（8 人） |
| 断点 | 2：20% 概率攻击沉默 4 秒；4：44%；6：66% |
| 实战作用 | 高概率沉默打断对手技能循环，克制法系 core |
| 物品联动 | Indomitable Will（2 阶）：人类 debuff 效果减半 |
| 来源 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview)、[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

#### 6.2b.12 猎人（Hunter）——双攻击概率

| 字段 | 内容 |
|---|---|
| 成员 | Beastmaster、Drow Ranger、Medusa、Mirana、Sniper、Tidehunter、Windranger（7 人） |
| 断点 | 3：20% 概率快速攻击 2 次；6：35% |
| 实战作用 | 类似「额外攻击」的爆发，与神射手（锁残血）叠加极强 |
| 物品联动 | Hunter's Focus（3 阶）：每个攻击同一目标的猎人给猎人 +10% 攻击伤害 |
| 来源 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview)、[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

#### 6.2b.13 发明家（Inventor）——回血

| 字段 | 内容 |
|---|---|
| 成员 | Clockwerk、Gyrocopter、Techies、Timbersaw、Tinker（5 人） |
| 断点 | 2：+15 生命恢复；4：+40 |
| 实战作用 | 持续回复型，配合高护甲单位 extremely 耐打 |
| 物品联动 | Unstable Reactor（1 阶）：发明家死亡爆炸造成 20% 最大生命伤害 |
| 来源 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview)、[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

#### 6.2b.14 骑士（Knight）——位置敏感减伤

| 字段 | 内容 |
|---|---|
| 成员 | Abaddon、Batrider、Chaos Knight、Dragon Knight、Luna、Omniknight（6 人） |
| 断点 | 2：物理/魔法受伤 -15%，相邻骑士再 -20%；4：-25%/+25%；6：-35%/+30% |
| 实战作用 | 最强防御羁绊之一；必须**摆成相邻**才吃满档，把站位与羁绊绑定 |
| 物品联动 | Age of Chivalry（2 阶）：每个 1 格内友方骑士使我方受伤 -10%（骑士自身无效） |
| 来源 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview)、[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

#### 6.2b.15 法师（Mage）——敌方减魔抗

| 字段 | 内容 |
|---|---|
| 成员 | Crystal Maiden、Keeper of the Light、Lich、Lina、Ogre Magi、Puck、Razor（7 人） |
| 断点 | 3：敌人 -40% 魔抗；6：-100% |
| 实战作用 | 6 法师让敌人魔抗归零甚至为负，法伤爆炸 |
| 物品联动 | Final Flash（3 阶）：法师 <30% 血时重置技能并回蓝 |
| 来源 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview)、[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

#### 6.2b.16 原始（Primordial）——缴械近战

| 字段 | 内容 |
|---|---|
| 成员 | Arc Warden、Enigma、Morphling、Razor、Tiny（5 人） |
| 断点 | 2：被击时 30% 概率缴械近战攻击者 4 秒；4：全队同效 |
| 实战作用 | 克制物理近战 core，让对方「站着你打不到」 |
| 物品联动 | Font of Creation（3 阶）：原始单位死亡后产生幻象 |
| 来源 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview)、[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

#### 6.2b.17  savage（Savage）——全队攻击伤害

| 字段 | 内容 |
|---|---|
| 成员 | Enchantress、Lone Druid、Lycan、Sand King、Tusk、Venomancer（6 人） |
| 断点 | 2：全队 +10% 攻击伤害；4：+25%；6：+45% |
| 实战作用 | 通用增伤，适配任何物理核心，是「百搭副羁绊」 |
| 物品联动 | Tooth and Claw（2 阶）：蛮族每次攻击叠加流血 10 伤害/秒 |
| 来源 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview)、[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

#### 6.2b.18 有鳞（Scaled）——全队魔抗

| 字段 | 内容 |
|---|---|
| 成员 | Medusa、Slardar、Slark、Tidehunter（4 人） |
| 断点 | 2：全队 +30% 魔抗；4：+50% |
| 实战作用 | 对抗法伤阵容的通用防御档 |
| 物品联动 | Retaliate（3 阶）：攻击有鳞单位者受 80 伤害/秒，持续 3 秒 |
| 来源 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview)、[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

#### 6.2b.19 破烂（Scrappy）——劣势补偿

| 字段 | 内容 |
|---|---|
| 成员 | Alchemist、Bounty Hunter、Clockwerk、Techies、Timbersaw、Tinker（6 人） |
| 断点 | 3：随机 1 友军 +9 护甲/+8 生命恢复，人少于对手时翻倍；6：全队同效 |
| 实战作用 | 内置落后方翻盘钩子：人少反而更强 |
| 来源 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |

#### 6.2b.20 萨满（Shaman）——变形控制

| 字段 | 内容 |
|---|---|
| 成员 | Arc Warden、Disruptor、Shadow Shaman（3 人） |
| 断点 | 2：战斗开始随机 1 敌人变青蛙 6 秒 |
| 实战作用 | 强力单体控制，废掉对手一个核心 6 秒 |
| 物品联动 | Shaman Pluck（3 阶）：攻击萨满时 5% 概率把攻击者变鸡 |
| 来源 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview)、[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

#### 6.2b.21 巨魔（Troll）——攻速

| 字段 | 内容 |
|---|---|
| 成员 | Batrider、Shadow Shaman、Troll Warlord、Witch Doctor（4 人） |
| 断点 | 2：巨魔 +35 攻速；4：巨魔 +65 攻速、其他友军 +30 攻速 |
| 实战作用 | 4 档时全队吃攻速，适配物理队 |
| 物品联动 | Coordinated Assault（2 阶）：巨魔附近友军 +25 攻速 |
| 来源 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview)、[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

#### 6.2b.22 术士（Warlock）——吸血

| 字段 | 内容 |
|---|---|
| 成员 | Alchemist、Enigma、Necrophos、Shadow Fiend、Venomancer、Warlock、Witch Doctor（7 人） |
| 断点 | 2：全队 +15% 吸血；4：+30%；6：+50% |
| 实战作用 | 全队续航，配合高输出阵容形成永动 |
| 物品联动 | Soul Sucking Syphon（1 阶）：1 格内友军从术士技能/物品伤害获得 25% 生命 |
| 来源 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview)、[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

#### 6.2b.23 战士（Warrior）——垂直 3/6/9 护甲

| 字段 | 内容 |
|---|---|
| 成员 | Axe、Doom、Juggernaut、Kunkka、Lycan、Pudge、Slardar、Tiny、Troll Warlord、Tusk（10 人） |
| 断点 | 3：战士 +10 护甲；6：+15；9：+25 |
| 实战作用 | 与刺客对称的「防御垂直档」；9 战士相当于一支高甲军队 |
| 物品联动 | Unstoppable（2 阶）：战士受致命伤后多活 2 秒 |
| 来源 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview)、[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

### 6.3 联盟系统的设计特点

| 特点 | 说明 | 对深度的影响 | 来源 |
|---|---|---|---|
| 条件型联盟 | Demon 要求「场上只有一种恶魔」——多一个反而失效 | 制造「少即是多」的反直觉决策 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 反制型联盟 | Demon Hunter 直接废掉对手联盟 | 把「对手构筑」纳入自己的选卡变量 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 位置敏感 | Knight 需要「相邻 1 格才有额外减伤」 | 让站位与羁绊绑定，不只是凑人数 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 劣势补偿 | Scrappy「人少于对手时护甲/回血翻倍」 | 内置落后方翻盘钩子 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 跨联盟英雄 | Puck / Lycan / Dragon Knight 各属 3 个联盟 | 一张卡同时推进多条线，形成「枢纽卡」争夺 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 垂直 vs 水平 | 9 刺客（垂直）收益极高但牺牲其他位；3 刺客+3 元素+2 兽人（水平）灵活但上限低 | 给玩家「赌一把 vs 稳一手」的路线选择 | [TapTap](https://www.taptap.io/post/31720) |
| 竖线可视化 | 图标下方竖线填满一档才激活 | 一眼看懂还差几人，降低理解成本 | [TapTap](https://www.taptap.io/post/31720) |
| 赛季轮换 | Season 1 起英雄/物品/联盟按赛季进出 | 保持新鲜但也让「背表」贬值 | [GameVault](https://gamevaultmedia.com/dota-underlords-explained/) |

---

## 第 7 章 「地下城」与独特单位机制：霸主、监狱、野怪 Boss、随从

### 7.1 霸主（Underlord）——玩家化身参战

| 项 | 内容 | 来源 |
|---|---|---|
| 数量 | 4 名：Hobgen（进攻纵火）、Anessix（召唤恶魔/治疗/诅咒）、Jull（Happy Hour 供酒增益）、Enno（跳跳毒伤） | [Fandom Underlords](https://dotaunderlords.fandom.com/wiki/Underlords)、[GameVault](https://gamevaultmedia.com/dota-underlords-explained/) |
| 选择时点 | 抢先体验期：开局前选；2019-12 改版后：标准/双打**第 9 回合**选，快速淘汰**第 1 回合末**选 | [百度百科](https://baike.baidu.com/item/%E5%88%80%E5%A1%94%E9%9C%B8%E4%B8%9A/23566146)、[Fandom](https://dotaunderlords.fandom.com/wiki/Underlords) |
| 技能结构 | 每名霸主 1 被动 + 1 主动 + 1 大招；每名随机获得**两种「风格」之一**，改变主动与大招 | [Fandom Underlords](https://dotaunderlords.fandom.com/wiki/Underlords) |
| 成长 | 起始 rank 1；每 5 回合升 1 rank，第 40 回合满 rank 6；每级加生命/伤害/有时护甲 | [Fandom Underlords](https://dotaunderlords.fandom.com/wiki/Underlords) |
| 天赋 | 第 10/15/25/30/35 回合选天赋，第 20 回合选大招 | [Fandom 旧版](https://dotaunderlords.fandom.com/wiki/Underlords?diff=15506&oldid=15382) |
| 能量机制 | 霸主**没有蓝量**，技能从每场战斗开始就进冷却 | [Fandom Underlords](https://dotaunderlords.fandom.com/wiki/Underlords) |
| 占位/装备 | 不占人口上限；不能装备物品 | [Fandom Underlords](https://dotaunderlords.fandom.com/wiki/Underlords) |

**设计意义**：把「玩家本人」变成棋盘上的第 11 个衍生物，解决自走棋「玩家没有代入感」的老问题；但「随机风格」让同一霸主每局手感不同，可控性下降。

### 7.2 独特单位机制：随从/召唤物

| 机制 | 内容 | 来源 |
|---|---|---|
| 德鲁伊升级 | 德鲁伊联盟「回合开始最低星单位升 1 级」——一种**临时单位变形** | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 召唤物强化 | 全局物品 Summoning Stone：召唤物 +150 生命/+30 攻速；Font of Creation：原始单位死后产生幻象 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| 德鲁伊尸体 | 全局物品 Completing the Cycle：德鲁伊死后尸体 6 秒治疗周围 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| 萨满变形 | Shaman 联盟把敌人变青蛙 6 秒；Shaman Pluck 物品把 attackers 变鸡 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview)、[RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| 龙族变形 | Dragon 联盟解锁 DK 老年龙形态等额外能力 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |

### 7.3 监狱（Jail）——每日英雄轮换

| 项 | 内容 | 来源 |
|---|---|---|
| 规则 | 每 24 小时随机关押少量英雄，次日释放；关押期间不可用 | [Steam 中文公告](https://steamcommunity.com/games/underlords/announcements/detail/1654436877744268905) |
| 约束 | 关押时**保证所有联盟仍可凑齐** | [Steam 中文公告](https://steamcommunity.com/games/underlords/announcements/detail/1654436877744268905) |
| 目的 | 强制玩家换阵容，制造每日新鲜感 | [GameSpot/PC Gamer 转述](https://www.gamestar.de/artikel/das-neue-dota-underlords-update-ist-klein-doch-bald-kommt-was-grosses-,3348985.html) |
| 副作用 | 玩家攒了半天的阵容一夜作废——「强制变化」与「策略沉淀」冲突 | 据机制推断 |

### 7.4 野怪 Boss 与地下城式 PvE

| 回合 | Boss/野怪 | 等级/特点 | 来源 |
|---|---|---|---|
| 1–3 | 天辉小兵/大兵 | 热身，2–6 只 | [9game 野怪攻略](https://a.9game.cn/news/9681794.html) |
| 10 | 石头人（2 小 1 大） | 6 人口时的主要挑战 | [9game](https://a.9game.cn/news/9681794.html) |
| 15 | 狼群（4 小狼 LV3 + 1 大狼 LV5） | **全局最危险的野怪关**，野怪数最多、掉装概率最高、失败掉血最多 | [9game](https://a.9game.cn/news/9681794.html)、[52pk 野怪表](https://pc.52pk.com/miji/7289130.shtml) |
| 20 | 夺命双熊（2 只 LV5） | 攻击距离极短，缺前排阵容易崩 | [9game](https://a.9game.cn/news/9681794.html) |
| 30 | 雷肤兽 | 3/4 阶物品 50/50 | [Steam 中文公告](https://steamcommunity.com/games/underlords/announcements/detail/1654436877744268905) |
| 35 | 黑龙 | 3 阶 20% / 4 阶 80% | [Steam 中文公告](https://steamcommunity.com/games/underlords/announcements/detail/1654436877744268905) |
| 40 | 巨魔（4 只 LV5） | 5 阶物品首次可及 | [52pk](https://pc.52pk.com/miji/7289130.shtml)、[BlueStacks](https://www.bluestacks.com/blog/game-guides/dota-underlords/perfect-itemization-en.html) |
| 45 | 年兽（LV9） | 4/5 阶 | [52pk](https://pc.52pk.com/miji/7289130.shtml) |
| 50 | **Roshan 肉山（LV9）** | 局内最后中立波次；200 波时再次出现 | [52pk](https://pc.52pk.com/miji/7289130.shtml)、[NGA 拆包](https://ngabbs.com/read.php?tid=17767638&page=e&rand=713) |
| 野怪控制 | 野怪可被晕/沉默/缴械/石化；被控制时受伤翻倍；野魔免无效 | 给玩家「用控制针对野怪」的解题空间 | [9game 野怪攻略](https://a.9game.cn/news/9681794.html) |

### 7.5 City Crawl：官方「地下城式」单人战役

| 项 | 内容 | 来源 |
|---|---|---|
| 定位 | 第一赛季主打单人战役：Mama Eeb 死后白塔权力真空，玩家逐街区夺城 | [Steam 商店描述镜像](http://downloads.tuxfamily.org/sdtraces/BottinHTML/Bottin_D-J_files/Dota_Underlords-15904.html) |
| 结构 | 4 个街区：Little Revtel / New Tenebrous / Port Slipshade / The Warrens；每区有谜题挑战 + 街头快打 + 局内挑战 | [Fandom City Crawl](https://dotaunderlords.fandom.com/wiki/City_Crawl) |
| 奖励 | 通行证 XP + 外观：霸主服装、通缉令艺术、胜利舞蹈、称号、棋盘、天气效果 | [Steam 商店描述镜像](http://downloads.tuxfamily.org/sdtraces/BottinHTML/Bottin_D-J_files/Dota_Underlords-15904.html) |
| 入门挑战 | 「Welcome to White Spire」（对中立街头斗殴）+「The First Of Many Trials」（谜题） | [Fandom City Crawl](https://dotaunderlords.fandom.com/wiki/City_Crawl) |
| 设计意义 | 给自走棋加「PvE 关卡 + 叙事 + 收集」外壳，降低 PvP 压力 | [GameVault](https://gamevaultmedia.com/dota-underlords-explained/) |

### 7.6 其他游戏模式

| 模式 | 内容 | 来源 |
|---|---|---|
| Knockout（淘汰） | 压缩版快节奏；开局 5 英雄（两个保证联盟，至少 1 个 1 费） | [Gamerbolt](https://www.gamerbolt.com/game-of-the-week-08-02-20/) |
| Duos（双打） | 2 人一队共 8 队；共享生命池与等级，可互送英雄和金币 | [Fandom Duos](https://dotaunderlords.fandom.com/wiki/Duos)、[Fandom 补丁页](https://dotaunderlords.fandom.com/wiki/October_24,_2019_Patch) |
| Freestyle（自由模式） | 沙盒自定义战斗场景，可分享棋盘 | [Steam 中文公告](https://steamcommunity.com/games/underlords/announcements/detail/1654436877744268905) |
| Bot / 私人房 | 4 档 AI 难度、好友房、观战 | [GameVault](https://gamevaultmedia.com/dota-underlords-explained/) |

---

## 第 8 章 战斗机制：伤害类型、护甲/魔抗、技能、攻击与前摇

### 8.1 伤害类型

| 类型 | 来源 | 减免方式 | 来源 |
|---|---|---|---|
| 物理伤害（Physical） | 所有主要近战/远程普攻；暴击及部分技能（如 Beastmaster 野斧、Luna 月刃、PA 恩赐解脱、Pudge 肉钩、Tiny 投掷、Tusk 海象神拳） | 目标护甲；护甲为负则受伤更多 | [Fandom Damage](https://dotaunderlords.fandom.com/wiki/Damage) |
| 魔法伤害（Magical） | 大多数技能、部分物品 | 目标魔抗；魔抗为负则受伤更多 | [Fandom Damage](https://dotaunderlords.fandom.com/wiki/Damage) |
| 纯粹伤害（Pure） | 恶魔联盟 +50% 纯伤等 | 无视护甲/魔抗 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 火焰伤害（Fire） | 霸主 Hobgen 攻击点燃 | 特殊：看起来像纯粹，但**受护甲与物理抗性影响** | [Fandom Damage 旧版注](https://dotaunderlords.fandom.com/wiki/Damage?oldid=18291) |
| 毒伤（Poison） | 霸主 Enno 毒叠加 | 持续伤害 | [Fandom Damage](https://dotaunderlords.fandom.com/wiki/Damage) |

### 8.2 护甲与魔抗数学

| 项 | 公式/数值 | 来源 |
|---|---|---|
| 护甲减伤（Dota 2 公式） | `物理伤害倍率 = 1 − (0.052 × 护甲) ÷ (0.9 + 0.048 × |护甲|)` | [Steam 社区讨论（引用 Dota2 公式）](https://steamcommunity.com/app/1046930/discussions/0/1642043267246653370) |
| 示例 | 5 甲 → 承受 77%；10 甲 → 62%；15 甲 → 52%；20 甲 → 44% | [Steam 社区](https://steamcommunity.com/app/1046930/discussions/0/1642043267246653370) |
| 魔抗 | 直接按百分比；30% 魔抗 = 承受 70% 魔法伤害 | [Steam 社区](https://steamcommunity.com/app/1046930/discussions/0/1640919103677165622/) |
| 魔抗叠加 | 乘算：30% 魔抗单位再吃 30% 魔抗 buff → 承受 0.7×0.7=49% | [Steam 社区](https://steamcommunity.com/app/1046930/discussions/0/1640919103677165622/) |
| 护甲来源 | Chainmail +10、Assault Cuirass +10（含光环）、Heartless 减益 -5/-10/-20 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/)、[Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |

### 8.3 攻击速度与前摇

| 项 | 公式/数值 | 来源 |
|---|---|---|
| 攻速计算 | `实际攻击频率 = 基础攻击频率 × (1 + 攻速加成)`；基础攻击频率以「次/秒」在面板显示 | [Fandom Attacks](https://dotaunderlords.fandom.com/wiki/Attacks) |
| 攻速示例 | 基础攻击间隔 2 秒 → 频率 0.5 次/秒；+100% 攻速 → 1 次/秒 | [Fandom Attacks](https://dotaunderlords.fandom.com/wiki/Attacks) |
| 加成叠加 | 多个攻速来源（含减速）**加算**；-50 攻速会让无其他加成的单位 DPS 减半 | [Fandom Attacks](https://dotaunderlords.fandom.com/wiki/Attacks) |
| 低频率单位 | Tiny 等低频单位**不会**因为攻速装备更高效（公式按乘算，绝对收益一致） | [Fandom Attacks](https://dotaunderlords.fandom.com/wiki/Attacks) |
| 前摇/攻击动作 | wiki 明确「Attack Speed 是两次攻击之间的秒数」；前摇以攻击动画体现，Dota2 血统决定了「抬手-命中」分离 | [Fandom Attacks](https://dotaunderlords.fandom.com/wiki/Attacks) |
| 攻速物品 | Gloves of Haste +20、Mask of Madness +40、Moon Shard +80、Assault Cuirass +15（光环） | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |

### 8.4 技能与能量

| 项 | 内容 | 来源 |
|---|---|---|
| 蓝量 | 英雄靠普攻/受击攒蓝，满蓝放技能；不同英雄有不同蓝耗 | [Fandom How to play](https://dotaunderlords.fandom.com/wiki/How_to_play_guide_for_Dota_Underlords) |
| 回蓝物品 | Brooch of the Martyr +50% 受击回蓝；Brooch of the Aggressor +100% 攻击回蓝；Octarine Essence -50% CD；Arcane Boots 团队回蓝 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| 技能触发 | 黑皇杖/洞察烟斗在「敌人满蓝」时触发——把「敌方能量」做成战斗节拍点 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| 霸主技能 | 无蓝量，纯冷却制，战斗开始即进 CD | [Fandom Underlords](https://dotaunderlords.fandom.com/wiki/Underlords) |
| 控制类型 | 眩晕、沉默、缴械、致盲、变形（青蛙/鸡）、石化、减速——控制链是战斗核心变量 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview)、[9game](https://a.9game.cn/news/9681794.html) |

### 8.5 掉血公式

| 项 | 内容 | 来源 |
|---|---|---|
| 基础规则 | 输掉 PvP 后，按**对方存活单位数量**扣自己血量 | [百度百科](https://baike.baidu.com/item/%E5%88%80%E5%A1%94%E9%9C%B8%E4%B8%9A/23566146)、[GameVault](https://gamevaultmedia.com/dota-underlords-explained/) |
| 起始血量 | 100；归零淘汰 | [Blackally](https://www.blackally.net/dota-underlords-review-auto-chess-is-here-to-stay/) |
| 设计含义 | 「留 1 个单位苟住」比「全灭」少掉血，催生「保血站位」策略 | 据规则推断 |

---

## 第 9 章 升级与人口：经验购买、每级费用、卡池概率

### 9.1 经验购买与每级费用

| 版本 | 每金 XP | 每级所需 XP（1→10） | 来源 |
|---|---|---|---|
| 上线期（2019-06 至 10 月） | **5 金 = 4 XP**（每回合白送 1 XP） | 0 / 1 / 2 / 4 / 8 / 16 / 32 / 56 / 88 / 128 | [17173 自走棋攻略（mod 口径）](https://newgame.17173.com/content/04302019/101759295.shtml)、[Steam 中文公告（旧曲线）](https://steamcommunity.com/games/underlords/announcements/detail/1654436877744268905) |
| 2019-10-24 Big Update 后 | **5 金 = 5 XP** | 0 / 1 / 2 / 5 / 10 / 20 / 40 / 65 / 100 / 150 | [Steam 中文公告](https://steamcommunity.com/games/underlords/announcements/detail/1654436877744268905)、[click-storm](https://click-storm.ru/articles/26664/) |
| 后期 wiki 快照 | 5 金 = 5 XP | 1 / 1 / 5 / 15 / 20 / 25 / 35 / 40 / 45 / N/A | [Fandom Player Level](https://dotaunderlords.fandom.com/wiki/Player_Level) |

> 三套曲线并存：本手册以 **2019-10 Big Update 官方曲线**为「主快照」，其余标注为版本差异。共同规律：越往后每级越贵，逼玩家在「升人口」与「搜卡」之间取舍。

**每级纯买经验成本估算（Big Update 曲线，5 金=5 XP）**：

| 升级 | 所需 XP | 纯买金成本（近似） | 来源 |
|---|---|---|---|
| 1→2 | 1 | 白送 | 按 [Steam 公告](https://steamcommunity.com/games/underlords/announcements/detail/1654436877744268905)推算 |
| 2→3 | 2 | 白送 | 同上 |
| 3→4 | 5 | ~5 金 | 同上 |
| 4→5 | 10 | ~10 金 | 同上 |
| 5→6 | 20 | ~20 金 | 同上 |
| 6→7 | 40 | ~40 金 | 同上 |
| 7→8 | 65 | ~65 金 | 同上 |
| 8→9 | 100 | ~100 金 | 同上 |
| 9→10 | 150 | ~150 金 | 同上 |

### 9.2 商店概率表（按等级）

主表（抢先体验期 wiki 快照，5 个商店位各自按阶概率抽取）：

| 等级 | 1 阶 | 2 阶 | 3 阶 | 4 阶 | 5 阶 | 来源 |
|---|---|---|---|---|---|---|
| 1 | 80% | 20% | — | — | — | [Fandom Shop](https://dotaunderlords.fandom.com/wiki/Shop) |
| 2 | 70% | 30% | 10% | — | — | [Fandom Shop](https://dotaunderlords.fandom.com/wiki/Shop) |
| 3 | 55% | 35% | 15% | 5% | — | [Fandom Shop](https://dotaunderlords.fandom.com/wiki/Shop) |
| 4 | 45% | 40% | 25% | 10% | — | [Fandom Shop](https://dotaunderlords.fandom.com/wiki/Shop) |
| 5 | 35% | 40% | 35% | 20% | 5% | [Fandom Shop](https://dotaunderlords.fandom.com/wiki/Shop) |
| 6 | 25% | 35% | 40% | 28% | 10% | [Fandom Shop](https://dotaunderlords.fandom.com/wiki/Shop) |
| 7 | 20% | 30% | 35% | 32% | 15% | [Fandom Shop](https://dotaunderlords.fandom.com/wiki/Shop) |
| 8 | 18% | 24% | 30% | 30% | 20% | [Fandom Shop](https://dotaunderlords.fandom.com/wiki/Shop) |
| 9 | 15% | 21% | 28% | 28% | 25% | [Fandom Shop](https://dotaunderlords.fandom.com/wiki/Shop) |
| 10 | 12% | 18% | 28% | 30% | 25% | [Fandom Shop](https://dotaunderlords.fandom.com/wiki/Shop) |

**2019-08/09 官方微调版（Steam 公告「UNIT TIER ODDS BY LEVEL VS. AUGUST 25 PATCH」，部分等级 NEW/OLD 对比）**：

| 等级 | 1 阶 NEW/OLD | 2 阶 NEW/OLD | 3 阶 NEW/OLD | 4 阶 NEW/OLD | 5 阶（Ace）NEW/OLD | 来源 |
|---|---|---|---|---|---|---|
| 2 | 70/70 | 30/0 | 0/0 | 0/0 | 0/0 | [Steam 官方补丁](https://store.steampowered.com/news/posts/?appids=1046930&enddate=1568331876) |
| 3 | 60/60 | 35/5 | 5/0 | 0/0 | 0/0 | [Steam 官方补丁](https://store.steampowered.com/news/posts/?appids=1046930&enddate=1568331876) |
| 6 | 30/30 | 30/30 | 30/10 | 10/0 | 0/0 | [Steam 官方补丁](https://store.steampowered.com/news/posts/?appids=1046930&enddate=1568331876) |
| 8 | 22/23 | 27/30 | 30/20 | 20/1 | 1/0 | [Steam 官方补丁](https://store.steampowered.com/news/posts/?appids=1046930&enddate=1568331876) |
| 9 | 20/20 | 23/29 | 28/25 | 25/3 | 3/0 | [Steam 官方补丁](https://store.steampowered.com/news/posts/?appids=1046930&enddate=1568331876) |
| 10 | 15/17 | 21/28 | 28/30 | 30/6 | 6/0 | [Steam 官方补丁](https://store.steampowered.com/news/posts/?appids=1046930&enddate=1568331876) |
| 10+（靠「高级罪犯」物品） | 15 | 20 | 25 | 30 | 10 | [Steam 官方补丁](https://store.steampowered.com/news/posts/?appids=1046930&enddate=1568331876) |

### 9.3 共享卡池与升星

| 项 | 数值/规则 | 来源 |
|---|---|---|
| 池子 | 8 名玩家从**同一个有限卡池**抽卡；同阵容玩家越多，关键卡越难 D 到 | [GameVault](https://gamevaultmedia.com/dota-underlords-explained/)、[Dot Esports 卡池指南](https://dotesports.com/dota-2/news/dota-underlords-shared-hero-pool-guide-stats) |
| 英雄总数 | 抢先体验期约 60 名，分 5 阶 | [Eurogamer](https://www.eurogamer.net/dota-underlords-guide-how-to-play-strategies-6037) |
| 升星 | 3 个 1 星 → 1 个 2 星；3 个 2 星 → 1 个 3 星；每级加血/加伤/强化技能 | [GameVault](https://gamevaultmedia.com/dota-underlords-explained/) |
| 2 星倍率 | 约 1 星的两倍血量与伤害 | [Eurogamer](https://www.eurogamer.net/dota-underlords-guide-how-to-play-strategies-6037) |
| 发光提示 | 拥有 2 个同名单位时，商店第 3 张会**发光**提示可升星 | [Eurogamer](https://www.eurogamer.net/dota-underlords-guide-how-to-play-strategies-6037) |
| 商店提示升级 | 2019-09 补丁：当商店能合成 3 星时，直接显示 3 星版本而非 2 星 | [Steam 官方补丁](https://store.steampowered.com/news/posts/?appids=1046930&enddate=1568331876) |
| 买卖 | 1 星原价卖出；2 星卖价低于 3 张 1 星买价（合成有损耗） | [canardpc 论坛](https://forum.canardpc.com/threads/123176-Dota-2-Dota-Underlords/threads/123176-Dota-2-Dota-Underlords/newreply.php?s=e8b65645a768c22a6700831aae307c94&do=newreply&p=12437189) |

---

## 第 10 章 UI/演出：Valve 官方产品的界面设计与战斗观感

### 10.1 界面设计的官方优势

| 点 | 表现 | 来源 |
|---|---|---|
| 为品类专门设计 | PC Gamer 评价：Underlords 的界面「真的像一次为这个品类专门设计的尝试，而不是从 RTS/MOBA 界面东拼西凑」 | [PC Gamer](https://www.pcgamer.com/dota-underlords-is-a-streamlined-auto-chess-with-some-nice-tweaks/) |
| 新手友好 | IGN 认为它是最容易上手的自走棋，很大程度归功于清晰界面 | [Wikipedia 引 IGN](https://en.wikipedia.org/wiki/Dota_Underlords) |
| 羁绊可视化 | 联盟竖线填满一档才激活，一眼看懂还差几人 | [TapTap](https://www.taptap.io/post/31720) |
| 升星强提示 | 第 3 张卡发光；能合 3 星时商店直接显示 3 星 | [Eurogamer](https://www.eurogamer.net/dota-underlords-guide-how-to-play-strategies-6037)、[Steam 补丁](https://store.steampowered.com/news/posts/?appids=1046930&enddate=1568331876) |
| 概率透明 | 鼠标悬停等级头像即可看到各阶概率 | [Eurogamer](https://www.eurogamer.net/dota-underlords-guide-how-to-play-strategies-6037) |
| 重播系统 | 抢先体验期加入 replay、排位、每日挑战、通行证 | [Wikipedia](https://en.wikipedia.org/wiki/Dota_Underlords) |
| 实时比分 | 2019-07 更新加入 live scoreboard | [Inven Global](https://labs.invenglobal.com/articles/8589/the-latest-dota-underlords-update-sweeps-through-with-big-reworks-new-items-and-live-scoreboards) |
| 跨端一致 | PC 与手机同服，UI 在两种尺寸下保持可读 | [Eurogamer](https://www.eurogamer.net/valves-auto-battler-spin-off-dota-underlords-leaving-early-access-next-month) |

### 10.2 战斗观感

| 点 | 表现 | 来源 |
|---|---|---|
| Dota 资产复用 | 英雄模型、技能特效、配音来自 Dota 2，观感成熟 | [GameVault](https://gamevaultmedia.com/dota-underlords-explained/) |
| 同时攻防可视化 | 你的棋盘同时展示「守家」与「出征」，双线战况同屏 | [Dotesports](https://dotesports.com/news/dota-underlords-how-to-play-guide) |
| 霸主演出 | 霸主跳跳、纵火、供酒等有独立动画，强化「玩家在场」 | [百度百科霸主技能](https://baike.baidu.com/item/%E5%88%80%E5%A1%94%E9%9C%B8%E4%B8%9A/23566146) |
| 污染问题 | 界面「干净」也意味着「信息密度低、观感平淡」，被一些玩家评价为「半成品感」 | [IGN 用户评论](https://www.ign.com/games/dota-underlords/trailers?tab=user-reviews) |

---

## 第 11 章 玩家评价与失败原因：为什么输给 TFT

### 11.1 评分数据

| 来源 | 评分/数据 | 口径 | 来源 |
|---|---|---|---|
| GameSpot | **9/10** | 媒体评测：「多样且持续吸引人，每局都不一样」 | [Metacritic 媒体页](https://www.metacritic.com/game/dota-underlords/critic-reviews/?platform=pc)、[Wikipedia](https://en.wikipedia.org/wiki/Dota_Underlords) |
| IGN 用户 | **6.3–6.7 / 10** | 玩家评分，23 条/12 条样本 | [IGN](https://www.ign.com/games/dota-underlords/trailers?tab=user-reviews) |
| Steam | 约 **82% 好评**（约 9 万条评论） | 2026 快照 | [GameData](https://gamedata.live/game/dota-underlords)、[SteamRanker](https://steamranker.com/game/1046930/dota-underlords) |
| Polygon | 「Dota Auto Chess 的克隆」 | 媒体评价：相似太多，老玩家找不到玩它的理由 | [Wikipedia 引 Polygon](https://en.wikipedia.org/wiki/Dota_Underlords) |

### 11.2 玩家数崩塌曲线

| 时间点 | 数据 | 来源 |
|---|---|---|
| 2019-06 峰值 | Steam 同时在线 **202,254** | [GameData](https://gamedata.live/game/dota-underlords)、[mein-mmo](https://mein-mmo.de/en/dota-underlords-what-about-the-auto-battler-in-early-2020,457881/) |
| 2019-12 | 月均 **11,846**；峰值从 20.2 万跌到约 2 万（<10%） | [mein-mmo 引 Steamcharts](https://mein-mmo.de/en/dota-underlords-what-about-the-auto-battler-in-early-2020,457881/) |
| 2020-01 | RPS 报道「TFT 稳定，Underlords 快速下滑」 | [RPS](https://www.rockpapershotgun.com/dota-underlords-and-the-autobattler-genre-is-struggling-to-keep-players) |
| 2021-03 | 相比 2019 年流失 **97%** | [Gamepressure](https://www.gamepressure.com/newsroom/dota-underlords-may-share-artifacts-fate-97-of-players-left/z02ed5) |
| 2026 | 同时在线长期数百至一千 | [SteamStat](https://steamstat.io/app/1046930)、[SteamRanker](https://steamranker.com/game/1046930/dota-underlords) |

### 11.3 失败原因归纳

| 原因 | 证据 | 来源 |
|---|---|---|
| TFT 的 IP 与平台优势 | TFT 借 LoL 巨大用户基数，人气约为 Underlords 的 4 倍（同期货）；Underlords 独立客户端失去 Dota 2 本体导流 | [Arkansas Democrat Gazette](https://alpha.arkansasonline.com/news/2019/jul/15/game/)、[RPS](https://www.rockpapershotgun.com/dota-underlords-and-the-autobattler-genre-is-struggling-to-keep-players) |
| 内容更新断档 | 2019 年高频 → 2020-12 后一年无更新 → 赛季改到 2031 | [9game](https://www.9game.cn/daotabaye/5697975.html)、[GameVault](https://gamevaultmedia.com/dota-underlords-explained/) |
| 「像克隆，缺理由」 | Polygon：与 mod 太像，老玩家没理由转；GameSpot 9 分也承认「不是革命」 | [Wikipedia](https://en.wikipedia.org/wiki/Dota_Underlords) |
| 「好玩但很快无聊」 | Metacritic 用户高频评价；随机因素挡住策略执行 | [Metacritic 用户评论](https://www.metacritic.com/game/dota-underlords/user-reviews/?platform=pc&sort-by=date) |
| 「半成品」观感 | IGN 用户 6.3 分：「a half hearted attempt ... never fully fleshed」 | [IGN](https://www.ign.com/games/dota-underlords/trailers?tab=user-reviews) |
| 与 Artifact 并列为「Valve 放弃的游戏」 | 社区叙事伤害信任 | [Wikipedia](https://en.wikipedia.org/wiki/Dota_Underlords)、[Destructoid](https://www.destructoid.com/i-cant-believe-this-abandoned-valve-game-still-has-players-and-is-fun-4-years-later/) |

### 11.3b 玩家社区原话与评测摘录

| 来源 | 原话/要点 | 反映的问题 | 来源 |
|---|---|---|---|
| IGN 用户（6.3 分） | "A half hearted attempt at turning Dota into an autochess battler when that mod started to get a lot of traction. Some fun ideas, but never fully fleshed." | 半成品感；靠 mod 热度起家但没做扎实 | [IGN](https://www.ign.com/games/dota-underlords/trailers?tab=user-reviews) |
| Metacritic 用户 | "Fun, but gets boring fast"；随机因素常挡住策略执行 | 重复可玩性不足；随机性挫败 | [Metacritic](https://www.metacritic.com/game/dota-underlords/user-reviews/?platform=pc&sort-by=date) |
| Metacritic 用户 | "Valve seems like giving up"；更新走错方向导致衰亡 | 官方停更的社区认知 | [Metacritic](https://www.metacritic.com/game/dota-underlords/user-reviews/?platform=pc&sort-by=date) |
| Metacritic 用户 | "It's just a clone of Dota Auto Chess" | 差异化不足，老玩家无迁移理由 | [Metacritic](https://www.metacritic.com/game/dota-underlords/user-reviews/?platform=pc&sort-by=date) |
| GameSpot 评测（9/10） | "A diverse and constantly captivating experience where no match plays out the same way twice ... wonderfully robust and well-crafted strategy game" | 媒体端认可品质；与用户端评分形成反差 | [Metacritic 媒体页](https://www.metacritic.com/game/dota-underlords/critic-reviews/?platform=pc) |
| Polygon | 称为 Dota Auto Chess 的 clone；虽对新玩家更友好，但相似太多让老玩家找不到理由 | 差异化不足 | [Wikipedia 引 Polygon](https://en.wikipedia.org/wiki/Dota_Underlords) |
| PC Gamer | "loses some of the wilder and weirder elements, but the UI is a welcome improvement" | 简化换来了UI，丢了 mod 的古怪魅力 | [PC Gamer](https://www.pcgamer.com/dota-underlords-is-a-streamlined-auto-chess-with-some-nice-tweaks/) |
| Destructoid（2025） | 标题即「无法相信这个被 Valve 遗弃的游戏四年后还有人玩」 | 社区已把它当「死游戏」 | [Destructoid](https://www.destructoid.com/i-cant-believe-this-abandoned-valve-game-still-has-players-and-is-fun-4-years-later/) |

**评分反差解读**：媒体 9/10 与用户 6.3/10 的落差，本质是「评测者看的是完成度，玩家看的是长期运营与差异化」。一个自走棋即使首发质量很高，若缺少持续内容供给，用户评分会随赛季停摆快速下滑（[Metacritic 媒体页](https://www.metacritic.com/game/dota-underlords/critic-reviews/?platform=pc)、[IGN](https://www.ign.com/games/dota-underlords/trailers?tab=user-reviews)、[GameVault](https://gamevaultmedia.com/dota-underlords-explained/)）。

### 11.3c 玩家流失的分月数据（可查快照）

| 月份 | 平均在线 | 峰值 | 环比 | 来源 |
|---|---|---|---|---|
| 2019-06（发行月） | 约 60,000+ | **202,254** | — | [GameData](https://gamedata.live/game/dota-underlords)、[mein-mmo](https://mein-mmo.de/en/dota-underlords-what-about-the-auto-battler-in-early-2020,457881/) |
| 2019-12 | **11,846** | 约 20,177 | 较 6 月跌 >80% | [mein-mmo 引 Steamcharts](https://mein-mmo.de/en/dota-underlords-what-about-the-auto-battler-in-early-2020,457881/) |
| 2021-03 | — | — | 相比 2019 峰值流失约 **97%** | [Gamepressure](https://www.gamepressure.com/newsroom/dota-underlords-may-share-artifacts-fate-97-of-players-left/z02ed5) |
| 2025-08 | — | — | 被主流媒体以「被遗弃游戏」为题报道 | [Destructoid](https://www.destructoid.com/i-cant-believe-this-abandoned-valve-game-still-has-players-and-is-fun-4-years-later/) |
| 2025-09 | 1,439 | 1,439 | — | [SteamRanker](https://steamranker.com/game/1046930/dota-underlords) |
| 2026-01 | 1,271 | 1,271 | -6% | [SteamRanker](https://steamranker.com/game/1046930/dota-underlords) |
| 2026-08 | 1,088 | 1,219 | +3% | [SteamRanker](https://steamranker.com/game/1046930/dota-underlords) |
| 2026-10 | 1,037 | 1,185 | -10% | [SteamRanker](https://steamranker.com/game/1046930/dota-underlords) |
| 2026-12 | 约 645–823 | 约 1,021 | -12% | [SteamStat](https://steamstat.io/app/1046930)、[GameData](https://gamedata.live/game/dota-underlords) |

**注**：2026 年的「小幅回升」来自长期停更后剩余核心玩家的稳定留存，以及免费游玩的低门槛，不代表产品复兴；月活绝对量已不足峰值的 0.5%（据上表推算）。

### 11.4 「改进了 mod 但不是好设计」的反面教训

| Underlords 的「改进」 | 为什么看似更好 | 为什么其实是坑 | 来源 |
|---|---|---|---|
| 删掉装备合成 | 新手不用记配方 | 把「规划深度」整个删掉，装备退化成选择题；TFT 保留合成反而更有策略上限 | [微信简析](http://mp.weixin.qq.com/s?__biz=Mzg4OTExNDI1Nw==&mid=2247484036&idx=1&sn=c1d01fafc5c68acc5a3fda0cb6614240)、[GameVault](https://gamevaultmedia.com/dota-underlords-explained/) |
| 每英雄 1 装备槽 | 防单核膨胀、装备可自由换 | 核心 carry 的边际提升被压平，「把资源堆在一个怪物身上」的爽点消失 | [3DM](https://ol.3dmgame.com/gl/50688.html) |
| 8 连胜强制重置 | 反滚雪球、中局有悬念 | 领先者的爽感被硬切断；「凭实力连胜却被打断」的挫败 | [BlueStacks](https://www.bluestacks.com/blog/game-guides/dota-underlords/build-strong-economy-en.html) |
| 连败上限砍到 2 金 | 防劣势方暴富 | 劣势方追尾更慢，连败策略收益过低 | [Dot Esports](https://dotesports.com/dota-2/news/dota-underlords-full-patch-notes-july-4) |
| 监狱轮换 | 每天有新意 | 玩家攒的阵容一夜作废，策略沉淀被摧毁 | [Steam 中文公告](https://steamcommunity.com/games/underlords/announcements/detail/1654436877744268905) |
| 霸主随机「风格」 | 同一霸主每局不同 | 可控性下降，玩家难形成稳定套路 | [Fandom Underlords](https://dotaunderlords.fandom.com/wiki/Underlords) |
| 全局物品绑定特定联盟 | 构筑维度多 | 选到用不上的联盟装等于白拿，低阶通用装反而更稳 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| 独立客户端 | 摆脱 Dota 2 依赖 | 失去母游戏巨大导流，冷启动难 | [Eurogamer](https://www.eurogamer.net/valves-auto-battler-spin-off-dota-underlords-leaving-early-access-next-month) |

---

## 第 12 章 可借鉴细节清单（38 条）

> 格式：「借鉴它的 X → 我们能怎么用」。前 30 条偏正面可借鉴，后 8 条为**反面教训**（标明「反面」）。全部回答「如何服务自走棋 + 卡牌 + 像素 + PC」。

| # | 借鉴它的 X → 我们能怎么用 | 类别 | 证据 |
|---|---|---|---|
| 1 | 借鉴它的 **8 连胜强制重置** → 给连胜奖励设硬上限并在第 8 连清零，让中后期保留翻盘悬念，避免一家独大 | 经济 | [BlueStacks](https://www.bluestacks.com/blog/game-guides/dota-underlords/build-strong-economy-en.html) |
| 2 | 借鉴它的 **输后免费刷新** → 失败方下回合获得一次免费重选，把「劣势」转成「一次可规划的机会」而非纯惩罚 | 经济 | [RPS](https://www.rockpapershotgun.com/dota-underlords-gold-october-economy-and-gold-tips-and-tricks) |
| 3 | 借鉴它的 **三选一物品且输野怪削选项** → 把装备做成「保底三选一」，打输只削不剥夺，降低纯随机挫败 | 装备 | [Fandom Loot Rounds](https://dotaunderlords.fandom.com/wiki/Loot_Rounds) |
| 4 | 借鉴它的 **每英雄 1 装备槽可自由换装** → 用「单槽 + 自由换装」替代多槽堆叠，逼玩家做「给谁」的决策，而非无脑堆料 | 装备 | [3DM](https://ol.3dmgame.com/gl/50688.html) |
| 5 | 借鉴它的 **5 阶物品分档** → 把装备按 5 阶分档，高阶只在特定回合出现，给后期一个明确的战力跳升节拍 | 装备 | [BlueStacks](https://www.bluestacks.com/blog/game-guides/dota-underlords/perfect-itemization-en.html) |
| 6 | 借鉴它的 **全局物品（无需装备、全队生效）** → 增加一批「选中即全队/全流派生效」的卡牌，让构筑深度不依赖装备槽 | 卡牌/装备 | [ProGameGuides](https://progameguides.com/underlords/dota-underlords-items-list/) |
| 7 | 借鉴它的 **联盟竖线可视化** → 用「填满几条线」的图形表达羁绊档位，一眼看懂还差几人 | UI | [TapTap](https://www.taptap.io/post/31720) |
| 8 | 借鉴它的 **第三张发光提示** → 当玩家即凑成升星/合成时强视觉提示，把收集兴奋点即时送到眼前 | UI | [Eurogamer](https://www.eurogamer.net/dota-underlords-guide-how-to-play-strategies-6037) |
| 9 | 借鉴它的 **商店直接显示 3 星形态** → 能合 3 星时预览最终形态，强化「差一张」的目标感 | UI | [Steam 补丁](https://store.steampowered.com/news/posts/?appids=1046930&enddate=1568331876) |
| 10 | 借鉴它的 **等级概率悬停可见** → 把抽卡概率做成悬停即读，做到「信息完备下的可复盘取舍」 | UI | [Eurogamer](https://www.eurogamer.net/dota-underlords-guide-how-to-play-strategies-6037) |
| 11 | 借鉴它的 **23 联盟 + 2–3 归属** → 每张卡归属多个流派，制造「枢纽卡」争夺与横向构筑 | 羁绊 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 12 | 借鉴它的 **恶魔「只能有一种」条件联盟** → 设计「少即是多」的反直觉羁绊，制造取舍 | 羁绊 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 13 | 借鉴它的 **恶魔猎手反制联盟** → 设计「针对对手构筑」的卡，把对手阵容纳入自己的决策 | 羁绊 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 14 | 借鉴它的 **骑士相邻才额外减伤** → 把羁绊强度与站位绑定，让摆位不只是前后排 | 站位 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 15 | 借鉴它的 **Scrappy 人少时翻倍** → 内置落后方翻盘钩子，用羁绊而非施舍实现反滚雪球 | 反滚雪球 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 16 | 借鉴它的 **同时攻防双线** → 让布阵同时承担「守自己」与「打别人」，站位维度翻倍 | 站位 | [Dotesports](https://dotesports.com/news/dota-underlords-how-to-play-guide) |
| 17 | 借鉴它的 **霸主随回合升级** → 给「玩家本人」一条成长线（可在 PC 上做成画面里的指挥官），解决自走棋代入感缺失 | 独特单位 | [Fandom Underlords](https://dotaunderlords.fandom.com/wiki/Underlords) |
| 18 | 借鉴它的 **霸主无蓝量、纯冷却** → 给指挥官单位独立的能量规则，与普通英雄形成节奏差 | 独特单位 | [Fandom Underlords](https://dotaunderlords.fandom.com/wiki/Underlords) |
| 19 | 借鉴它的 **德鲁伊回合开始升级** → 设计「临时升星」类卡牌，战斗中改变单位形态 | 随从 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 20 | 借鉴它的 **萨满变青蛙/变鸡** → 用「变形」类控制做戏剧性演出，适配像素风的夸张表现 | 战斗/演出 | [Inven Global](https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview) |
| 21 | 借鉴它的 **利息快照机制** → 把经济结算时点显式化，允许「快照后买卡、下回合卖回」的高级技巧 | 经济 | [RPS](https://www.rockpapershotgun.com/dota-underlords-gold-october-economy-and-gold-tips-and-tricks) |
| 22 | 借鉴它的 **利息阈值 10/20/30/40/50** → 用清晰的 5 档阈值做「留钱还是花钱」的心算锚点 | 经济 | [MemuPlay](https://www.memuplay.com/blog/dota-underlords-tips-for-beginners.html) |
| 23 | 借鉴它的 **野怪回合不计连胜连败但计利息** → 把 PvE 与 PvP 经济解耦，防止刷野刷经济 | 经济 | [3DM](https://ol.3dmgame.com/gl/55366.html) |
| 24 | 借鉴它的 **每 5 回合一次野怪** → 用固定呼吸节奏交替「PvP 压力 → 补给 → 战力跳升」 | 节奏 | [3DM](https://ol.3dmgame.com/gl/55366.html) |
| 25 | 借鉴它的 **15 波狼群作为第一次大考** → 在中前期设一个「必须成型否则大掉血」的硬检查点 | 节奏 | [9game](https://a.9game.cn/news/9681794.html) |
| 26 | 借鉴它的 **Roshan 作为第 50 波 Boss** → 用 IP 级 Boss 做长局终点，给「打到后期」一个仪式化目标 | PvE | [52pk](https://pc.52pk.com/miji/7289130.shtml) |
| 27 | 借鉴它的 **野怪被控时受伤翻倍** → 用「控制弱点」给 PvE 一道可解的题，而非纯数值墙 | PvE | [9game](https://a.9game.cn/news/9681794.html) |
| 28 | 借鉴它的 **City Crawl 单人战役** → 用轻量 PvE 关卡 + 叙事 + 外观奖励做新手缓冲与长线目标 | 模式 | [Steam 商店描述镜像](http://downloads.tuxfamily.org/sdtraces/BottinHTML/Bottin_D-J_files/Dota_Underlords-15904.html) |
| 29 | 借鉴它的 **Duos 共享生命池** → 做双人合作模式，共享资源、互送卡，扩展社交留存 | 模式 | [Fandom Duos](https://dotaunderlords.fandom.com/wiki/Duos) |
| 30 | 借鉴它的 **攻速加算公式公开** → 把战斗公式写进图鉴/帮助，让硬核玩家能精算，形成「可复盘」的信任 | 战斗 | [Fandom Attacks](https://dotaunderlords.fandom.com/wiki/Attacks) |
| 31 | **【反面】** 别学它的 **删掉装备合成** → 保留「散件→成品」的合成规划线，用合成树而非三选一承载装备深度，否则策略上限被削平 | 装备反例 | [微信简析](http://mp.weixin.qq.com/s?__biz=Mzg4OTExNDI1Nw==&mid=2247484036&idx=1&sn=c1d01fafc5c68acc5a3fda0cb6614240)、[GameVault](https://gamevaultmedia.com/dota-underlords-explained/) |
| 32 | **【反面】** 别学它的 **每英雄 1 装备槽** → 保留多槽或「装备可集中堆叠」，否则「把资源堆在一个怪物身上看它大杀四方」的爽点消失 | 装备反例 | [3DM](https://ol.3dmgame.com/gl/50688.html) |
| 33 | **【反面】** 别学它的 **8 连胜硬重置** → 用「软递减」代替「硬清零」（如奖励逐波衰减），避免「凭实力连胜却被打断」的挫败 | 经济反例 | [BlueStacks](https://www.bluestacks.com/blog/game-guides/dota-underlords/build-strong-economy-en.html) |
| 34 | **【反面】** 别学它的 **连败上限砍到 2 金** → 保留有竞争力的连败补偿，让「卖血换经济」是真实可行路线 | 经济反例 | [Dot Esports](https://dotesports.com/dota-2/news/dota-underlords-full-patch-notes-july-4) |
| 35 | **【反面】** 别学它的 **监狱每日轮换** → 用「每周轮换 + 可预告」代替「每日随机锁卡」，避免玩家精心攒的阵容一夜作废 | 运营反例 | [Steam 中文公告](https://steamcommunity.com/games/underlords/announcements/detail/1654436877744268905) |
| 36 | **【反面】** 别学它的 **霸主随机风格** → 指挥官能力做成可选/可成长，而非每局随机，保证套路可沉淀 | 独特单位反例 | [Fandom Underlords](https://dotaunderlords.fandom.com/wiki/Underlords) |
| 37 | **【反面】** 别学它的 **全局物品绑定特定联盟** → 全局效果做成「通用 + 少量流派特化」，避免选到用不上的高档物品等于白拿 | 装备反例 | [RBK](https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/) |
| 38 | **【反面】** 别学它的 **独立客户端断更新** → 自走棋是内容消耗型品类，必须承诺可持续更新节奏，否则「官方正统」也会被社区叙事反噬 | 运营反例 | [9game](https://www.9game.cn/daotabaye/5697975.html)、[Destructoid](https://www.destructoid.com/i-cant-believe-this-abandoned-valve-game-still-has-players-and-is-fun-4-years-later/) |

---

## 第 13 章 来源总清单

> 按主题分类。每条为关键数字/事实的出处。共约 50 个独立 URL。

### 官方 / wiki / 数据站

| # | 来源 | 主题 | URL |
|---|---|---|---|
| 1 | Steam 官方中文公告「大型变更日志」（2019-10-23） | 双打/自由模式、监狱、经验曲线、物品掉率、XP 5→5 | https://steamcommunity.com/games/underlords/announcements/detail/1654436877744268905 |
| 2 | Steam 官方更新（2019-09-02） | 商店概率表 NEW/OLD、3 星预览 | https://store.steampowered.com/news/posts/?appids=1046930&enddate=1568331876 |
| 3 | Steam 官方更新（2019-07 汇总） | 联盟/英雄平衡 | https://store.steampowered.com/news/posts?appids=1046930&enddate=1564178034 |
| 4 | Fandom wiki: Items | 物品机制、三选一、每 4 回合 | https://dotaunderlords.fandom.com/wiki/Items |
| 5 | Fandom wiki: Alliances | 联盟效果（后期版本） | https://dotaunderlords.fandom.com/wiki/Alliances |
| 6 | Fandom wiki: Shop | 商店概率表、定价、免费刷新 | https://dotaunderlords.fandom.com/wiki/Shop |
| 7 | Fandom wiki: Player Level | 等级/人口、XP 表 | https://dotaunderlords.fandom.com/wiki/Player_Level |
| 8 | Fandom wiki: Loot Rounds | 野怪回合、掉率、失败削选项 | https://dotaunderlords.fandom.com/wiki/Loot_Rounds |
| 9 | Fandom wiki: Damage | 伤害类型、护甲/魔抗 | https://dotaunderlords.fandom.com/wiki/Damage |
| 10 | Fandom wiki: Attacks | 攻速公式、前摇 | https://dotaunderlords.fandom.com/wiki/Attacks |
| 11 | Fandom wiki: Underlords | 霸主机制、等级、天赋 | https://dotaunderlords.fandom.com/wiki/Underlords |
| 12 | Fandom wiki: How to play guide | 野怪名单、免费刷新、基础循环 | https://dotaunderlords.fandom.com/wiki/How_to_play_guide_for_Dota_Underlords |
| 13 | Fandom wiki: Duos | 双打模式 | https://dotaunderlords.fandom.com/wiki/Duos |
| 14 | Fandom wiki: City Crawl | 战役结构、四街区 | https://dotaunderlords.fandom.com/wiki/City_Crawl |
| 15 | Fandom wiki: City Crawl/New Tenebrous | 战役叙事 | https://dotaunderlords.fandom.com/wiki/City_Crawl/New_Tenebrous |
| 16 | Fandom wiki: October 24, 2019 Patch | Big Update | https://dotaunderlords.fandom.com/wiki/October_24,_2019_Patch |
| 17 | Esports Tales（拆包） | 各波次物品掉率 | https://www.esportstales.com/dota-underlords/item-drop-rate-by-creep-wave |
| 18 | Liquipedia Glossary | 经济术语 | https://liquipedia.net/underlords/Glossary |
| 19 | 9game 物品合成表 | mod/Dota2 合成树对照 | https://www.9game.cn/news/10570731.html |
| 20 | 3DM 装备合成 | Dota2 同源配方 | https://page.sm.cn/blm/midpage-317/index?h=ol.3dmgame.com&id=10_432d0578747ea339933a67d4bcacec1f |
| 21 | Namu wiki 玩法页 | 人口上限、野怪、术语 | https://dark.namu.moe/w/%EB%8F%84%ED%83%80%20%EC%96%B8%EB%8D%94%EB%A1%9C%EB%93%9C/%EA%B2%8C%EC%9E%84%ED%94%8C%EB%A0%88%EC%9D%B4 |
| 22 | Namu wiki 物品页 | 5 阶物品详情 | https://en.namu.wiki/w/%EB%8F%84%ED%83%80%20%EC%96%B8%EB%8D%94%EB%A1%9C%EB%93%9C/%EC%95%84%EC%9D%B4%ED%85%9C |

### 媒体 / 评测 / 社区

| # | 来源 | 主题 | URL |
|---|---|---|---|
| 23 | GameSpot 评测（9/10） | 评测 | https://www.gamespot.com/reviews/dota-underlords-review/1900-6417419/ |
| 24 | Metacritic 媒体页 | GameSpot 90 分 | https://www.metacritic.com/game/dota-underlords/critic-reviews/?platform=pc |
| 25 | Metacritic 用户评论 | 「很快无聊」「Valve 放弃」 | https://www.metacritic.com/game/dota-underlords/user-reviews/?platform=pc&sort-by=date |
| 26 | IGN 用户评分 | 6.3/6.7，「半成品」 | https://www.ign.com/games/dota-underlords/trailers?tab=user-reviews |
| 27 | PC Gamer 上手记 | UI 为品类专门设计 | https://www.pcgamer.com/dota-underlords-is-a-streamlined-auto-chess-with-some-nice-tweaks/ |
| 28 | RPS「struggling to keep players」 | 被 TFT 压制、下滑 | https://www.rockpapershotgun.com/dota-underlords-and-the-autobattler-genre-is-struggling-to-keep-players |
| 29 | RPS 经济指南 | 利息快照、收入 | https://www.rockpapershotgun.com/dota-underlords-gold-october-economy-and-gold-tips-and-tricks |
| 30 | RPS 联盟榜（23 联盟） | 联盟总览 | https://www.rockpapershotgun.com/dota-underlords-alliances-tier-list-october-the-best-alliances-in-dota-underlords-2 |
| 31 | Eurogamer 上手指南 | 60 英雄、升星发光、概率悬停 | https://www.eurogamer.net/dota-underlords-guide-how-to-play-strategies-6037 |
| 32 | Eurogamer 正式版报道 | 从 mod 到独立、2 月 25 日发行 | https://www.eurogamer.net/valves-auto-battler-spin-off-dota-underlords-leaving-early-access-next-month |
| 33 | Dot Esports 7 月 4 日补丁 | 8 连胜重置、连败上限 | https://dotesports.com/dota-2/news/dota-underlords-full-patch-notes-july-4 |
| 34 | Dot Esports 上手指南 | 同时攻防 | https://dotesports.com/news/dota-underlords-how-to-play-guide |
| 35 | Dot Esports 卡池指南 | 共享卡池 | https://dotesports.com/dota-2/news/dota-underlords-shared-hero-pool-guide-stats |
| 36 | Inven Global 联盟总览 | 23 联盟完整表 | https://www.invenglobal.com/articles/8526/here-is-the-ultimate-dota-underlords-synergy-overview |
| 37 | Inven Global 大型更新 | 连胜改动、实时比分 | https://labs.invenglobal.com/articles/8589/the-latest-dota-underlords-update-sweeps-through-with-big-reworks-new-items-and-live-scoreboards |
| 38 | BlueStacks 经济指南 | 8 连胜、基础收入 | https://www.bluestacks.com/blog/game-guides/dota-underlords/build-strong-economy-en.html |
| 39 | BlueStacks 物品指南 | 5 阶、掉落回合 | https://www.bluestacks.com/blog/game-guides/dota-underlords/perfect-itemization-en.html |
| 40 | GameVault Media 解说 | 完整机制综述、2026 状态 | https://gamevaultmedia.com/dota-underlords-explained/ |
| 41 | Destructoid 回顾 | 「被遗弃四年仍有玩家」 | https://www.destructoid.com/i-cant-believe-this-abandoned-valve-game-still-has-players-and-is-fun-4-years-later/ |
| 42 | Gamepressure | 流失 97% | https://www.gamepressure.com/newsroom/dota-underlords-may-share-artifacts-fate-97-of-players-left/z02ed5 |
| 43 | mein-mmo 引 Steamcharts | 20.2 万→2 万 | https://mein-mmo.de/en/dota-underlords-what-about-the-auto-battler-in-early-2020,457881/ |
| 44 | Wikipedia | 定位、历史、评分 | https://en.wikipedia.org/wiki/Dota_Underlords |
| 45 | 9game「赛季延长到 2031」 | 停更证据 | https://www.9game.cn/daotabaye/5697975.html |
| 46 | playground.ru | 一年无更新 | https://www.playground.ru/dota_underlords/news/dlya_dota_underlords_vypustili_pervoe_za_god_obnovlenie_no_v_nyom_net_novogo_kontenta-1161922 |
| 47 | GameData.live | 历史峰值、评论数 | https://gamedata.live/game/dota-underlords |
| 48 | SteamRanker | 月度玩家数、好评率 | https://steamranker.com/game/1046930/dota-underlords |
| 49 | SteamStat | 2026 在线 | https://steamstat.io/app/1046930 |
| 50 | 微信装备系统简析 | 删合成、一键换装、羁绊技能/通用技能 | http://mp.weixin.qq.com/s?__biz=Mzg4OTExNDI1Nw==&mid=2247484036&idx=1&sn=c1d01fafc5c68acc5a3fda0cb6614240 |
| 51 | 3DM 物品改动 | 取消合成、单槽、可换装、5 阶 | https://ol.3dmgame.com/gl/50688.html |
| 52 | 3DM 界面/野怪指引 | 24 秒准备期、15 秒选装、野怪回合 | https://ol.3dmgame.com/gl/55366.html |
| 53 | 52pk 野怪表 | 各波野怪等级 | https://pc.52pk.com/miji/7289130.shtml |
| 54 | 9game 野怪攻略 | 15 波狼群关键、野怪控制机制 | https://a.9game.cn/news/9681794.html |
| 55 | RBK Games 全物品指南 | 5 阶完整物品表 | https://rbkgames.com/games/dota-underlords/articles/gajd-po-predmetam-v-dota-underlords/ |
| 56 | ProGameGuides 物品列表 | 全局物品定义 | https://progameguides.com/underlords/dota-underlords-items-list/ |
| 57 | TapTap 联盟说明 | 竖线可视化、垂直/水平 | https://www.taptap.io/post/31720 |
| 58 | 百度百科《刀塔霸业》 | 霸主、规则、选时点 | https://baike.baidu.com/item/%E5%88%80%E5%A1%94%E9%9C%B8%E4%B8%9A/23566146 |
| 59 | Steam 商店描述镜像 | City Crawl、白塔叙事 | http://downloads.tuxfamily.org/sdtraces/BottinHTML/Bottin_D-J_files/Dota_Underlords-15904.html |
| 60 | Gamerbolt | Knockout 模式 | https://www.gamerbolt.com/game-of-the-week-08-02-20/ |
| 61 | dota2starbest | 「无法合成物品」 | https://dota2starbest.home.blog/2019/12/07/dota-2-item-drop-faqce/ |
| 62 | Quarter to Three 论坛 | 与 TFT 装备对比 | https://forum.quartertothree.com/t/team-fight-tactics-riots-auto-chess-tft/142503/8 |
| 63 | Steam 社区（攻击数学） | 护甲公式 | https://steamcommunity.com/app/1046930/discussions/0/1642043267246653370 |
| 64 | Steam 社区（魔抗） | 魔抗乘算 | https://steamcommunity.com/app/1046930/discussions/0/1640919103677165622/ |
| 65 | NGA 拆包资料 | 50 波 Roshan、200 波 | https://ngabbs.com/read.php?tid=17767638&page=e&rand=713 |
| 66 | click-storm（XP 曲线） | 5 金 5 XP、新旧曲线 | https://click-storm.ru/articles/26664/ |
| 67 | MemuPlay 经济指南 | 利息 10/50 阈值 | https://www.memuplay.com/blog/dota-underlords-tips-for-beginners.html |
| 68 | 17173 自走棋攻略 | 5 金 4 XP 旧曲线 | https://newgame.17173.com/content/04302019/101759295.shtml |
| 69 | Blackally 评测 | 100 起始血 | https://www.blackally.net/dota-underlords-review-auto-chess-is-here-to-stay/ |
| 70 | Arkansas Democrat Gazette | TFT 人气约 4 倍 | https://alpha.arkansasonline.com/news/2019/jul/15/game/ |
| 71 | Gamestar | Big Update 预告 | https://www.gamestar.de/artikel/das-neue-dota-underlords-update-ist-klein-doch-bald-kommt-was-grosses-,3348985.html |
| 72 | Muropaketti | 停更报道 | https://muropaketti.com/pelit/peliuutiset/valve-nayttaa-jattaneen-jalleen-yhden-pelin-kehityksen-kokonaan-kesken/ |
| 73 | 西语 Wikipedia（Dota 2） | 700 万订阅、Valve 谈判 | https://es.wikipedia.org/wiki/Dota_2 |
| 74 | canardpc 论坛 | 买卖损耗、利息快照 | https://forum.canardpc.com/threads/123176-Dota-2-Dota-Underlords/threads/123176-Dota-2-Dota-Underlords/newreply.php?s=e8b65645a768c22a6700831aae307c94&do=newreply&p=12437189 |
| 75 | Ars Technica 论坛 | 利息 10% 阈值 | https://arstechnica.com/civis/threads/dota-underlords-dont-worry-its-not-a-moba.1453991/?thutp_user_id=131095 |
| 76 | 52pk 装备系统简析 | 取消合成改动简评 | https://pc.52pk.com/slg/7323022.shtml |
| 77 | cybersport.ru 正式版补丁 | 每 4 回合给物品、9 件新物品 | https://www.cybersport.ru/tags/dota-underlords/v-dota-underlords-vyshel-reliznyi-patch-pomenyali-devyat-geroev-i-dobavili-devyat-predmetov |
| 78 | ONE Esports | Big Update 6 英雄/3 联盟 | https://www.oneesports.gg/dota-underlords/underlords-to-roll-out-the-big-update-early-next-month/ |

---

> 文档结束。数据版本基准：抢先体验期（2019-06～2020-02）为主，标注 Big Update（2019-10）与正式版（2020-02）差异；所有「数字」为对应版本快照，赛季轮换/平衡补丁后以官方最新公告为准。



