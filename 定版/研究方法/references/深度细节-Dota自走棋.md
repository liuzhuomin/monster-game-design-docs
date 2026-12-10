# Dota 自走棋 · 深度细节手册

> 文档性质：单款游戏深度细节手册（竞品参考资料）。只描述 Dota Auto Chess（刀塔自走棋）本身如何运作、数字是多少、玩家为何买账/为何流失，不做《养成一个怪物》的设计结论，不写「我修订了什么」这类过程话术。
> 取景立场：自走棋 + 卡牌 + 像素风 + PC。凡能反哺这四点的机制（经济、共享卡池、升星、羁绊断点、装备、阶段节奏、玩家心理）优先深挖；3D/大世界/手操/移动端优先的设计仅作旁证。
> 取数口径：本作是「Dota 2 自定义地图 mod + 频繁平衡」的产物，数值随 2019–2020 多个版本变动。凡数字均标注来源与版本快照，读者应视为「某一时点的公开快照」，而非永恒真理。官方（Drodo 更新说明/Wiki）与社区拆包数据分开标注；同一机制在不同来源出现差异时并列展示，不擅自选一个当唯一答案。
> 版本基准：以 2019 年 1–6 月上线期为主快照（人/兽/亡灵/精灵/恶魔/元素/龙/神等种族、战士/法师/猎人/刺客/术士/骑士/牧师/德鲁伊/萨满等职业），以 2019 下半年至 2020 年的扩展快照（虫/机械/巫师、SSR 单位、战利品代币）为辅。所有羁绊表均给出「人数档 → 效果 → 来源」。

---

## 目录

| 章 | 标题 | 回答的问题 |
|---|---|---|
| 0 | 阅读指南与版本口径 | 怎么读这本手册、数字可信度怎么判 |
| 1 | 品类起源与历史 | 谁做的、为什么叫自走棋、巅峰多大 |
| 2 | 一局完整时间轴 | 每一回合发生什么、野怪在哪几轮、人口/经济/目标 |
| 3 | 经济数学 | 钱从哪来、利息怎么算、升到各人口要多少钱 |
| 4 | 完整卡池结构 | 多少棋子、每档多少张、种族/职业清单 |
| 5 | 共享卡池机制深度 | 8 人如何抢池、抽干后怎样、如何读对手转阵容 |
| 6 | 升星系统 | 3 合 1、每星倍率、三星难度与收益 |
| 7 | 羁绊系统完整表 | 所有种族/职业的每一档人数与效果 |
| 8 | 信使/棋子承载系统 | 等级+血量+金币+装备四合一，以及拆分建议 |
| 9 | 装备系统 | 掉落、合成、分配 |
| 10 | 8×8 棋盘与站位 | 格子布局、前后排、互相可见性 |
| 11 | 战斗机制细节 | 攻击顺序、技能、伤害类型、护甲魔抗公式 |
| 12 | 玩家心理与爽点 | 麻将式博弈、胡牌时刻、8 人压迫感 |
| 13 | 为什么被 TFT/Underlords 超越 | 属性复杂、平衡、更新慢、移动端缺失 |
| 14 | 40+ 条可借鉴细节清单 | 每一条「借鉴 X → 落地为 Y → 解决 Z」 |
| 15 | 来源总清单 | 全部引用链接、可信度分级 |

---

## 第 0 章 阅读指南与版本口径

### 0.1 固定记法

| 记号 | 含义 |
|---|---|
| 1★ / 2★ / 3★ | 一星/二星/三星棋子，合成规则为 3 个同名同星 → 1 个高一星 |
| $1–$5 | 棋子费用档，也是稀有度；价格 = 费用（1–5 金） |
| 档 / 断点 | 羁绊激活所需的不同棋子数量门槛，如 3/6/9 |
| 共享池 | 8 名玩家共用的有限棋子库存，存在抢占与返还 |
| 信使 | 玩家本体单位，同时承载血量、金币（蓝量）、等级（人口）、装备 |
| 备战席/待命区 | 存储未上场棋子的区域，与战场双向移动 |
| 前期/中期/后期 | 分别指 1–4 级 / 5–6 级 / 7–8 级（社区通用口径，[九游](https://www.9game.cn/daota/2802607.html)） |

### 0.2 数值可信度分级

| 级别 | 定义 | 典型来源 |
|---|---|---|
| A 官方/Wiki | Drodo 更新说明、Fandom 官方合作 wiki、Namu wiki（大量引用游戏源码） | [Dota Auto Chess Fandom Wiki](https://dotaautochess.fandom.com/wiki/Chess_pieces)、[Namu wiki / 영웅](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| B 媒体拆包 | 从游戏代码提取的掉率、概率表 | [Esports Tales 掉率](https://www.esportstales.com/dota-2/auto-chess-item-drop-rate-by-wave)、[SGamer 掉率](http://www.sgamer.com/news/201904/29610.html) |
| C 社区攻略 | 中文媒体攻略，数值可能有版本偏差 | [九游羁绊汇总](https://www.9game.cn/news/2882017.html)、[17173 升级表](https://newgame.17173.com/content/04302019/101759295.shtml) |
| D 行业分析 | 设计点评、玩家心理、失败归因 | [GameRes 游资网](https://www.gameres.com/forum/t/840407)、[Newzoo](https://newzoo.com/resources/blog/auto-chess-mod-boosts-dota-2s-core-pc-player-base-by-23-in-two-months-and-spawns-new-genre) |

### 0.3 为什么本作值得单独深挖

| 理由 | 说明 |
|---|---|
| 品类开创者 | 它定义了「auto battler / 自走棋」这一品类，后续 TFT、Underlords、酒馆战棋都是它的分支（[Liquipedia](https://liquipedia.net/dota2/Dota_Auto_Chess)） |
| 麻将式共享池的原型 | 「有限库存 + 多人争夺 + 读对手」这个核心博弈，是它在卡牌维度最独特的贡献（[GameRes](https://www.gameres.com/forum/t/840407)） |
| 信使耦合的反面教材 | 血量/金币/等级/装备压在一个单位上，GameRes 明确建议拆分（[GameRes](https://www.gameres.com/forum/t/840407)） |
| 纯 PC mod 的兴衰样本 | 从 300 万在线到被超越，完整展示了「玩法胜利但工程/平台失败」的路径 |

---

## 第 1 章 品类起源与历史

### 1.1 一句话定位

Dota 自走棋是 Drodo Studio（巨鸟多多）于 2019 年 1 月 4 日在《Dota 2》Steam 创意工坊发布的自定义地图 mod：最多 8 名玩家各自拥有一块 8×8 棋盘，从共享卡池购买 Dota 英雄棋子，凑种族/职业羁绊，棋子自动战斗，最后存活者获胜（[Wikipedia](https://en.wikipedia.org/wiki/Dota_Auto_Chess)、[Liquipedia](https://liquipedia.net/dota2/Dota_Auto_Chess)）。

### 1.2 起源时间线

| 时间 | 事件 | 关键数字/说明 | 来源 |
|---|---|---|---|
| 更早 | 血统溯源 | 脱胎于 War3 的 RPG/兵战地图（如军团 TD、忍法战场）与 Dota 2 自定义地图生态；Liquipedia 称其「reimagination of an old Warcraft 3 mod」 | [GINX](https://www.ginx.tv/en/wherefore-art-thou-autobattlers)、[Liquipedia](https://liquipedia.net/dota2/Dota_Auto_Chess)、[九游](https://www.9game.cn/wenda/350617.html) |
| 2019-01-04 | Dota Auto Chess 上线 | 作为 Dota 2 Steam Workshop 自定义地图发布；开发团队 Drodo Studio 仅 **4 人** | [PC Games Insider](https://www.pcgamesinsider.biz/feature/69236/so-what-is-auto-chess/news/71776/where-will-you-connect-with-the-industry-next-year-join-the-steel-media-2021-world-tour/)、[Newzoo](https://newzoo.com/resources/blog/auto-chess-mod-boosts-dota-2s-core-pc-player-base-by-23-in-two-months-and-spawns-new-genre)、[新浪电竞](http://dj.sina.com.cn/article/hvhiqaw9991004.shtml) |
| 2019-01 | 首月爆发 | 单月超过 20 万玩家同时在线；Dota 2 30 天峰值达 927,664 | [4Gamers](https://www.4gamers.com.tw/news/detail/37980/dota-2-player-base-is-the-highest-its-been-in-2-years-due-to-the-auto-chess) |
| 2019-02 底 | 用户规模 | 约 **400 万**玩家；Steam Workshop 页面 4,442,984 用户、364,596 独立访客（2 月 19 日口径） | [PC Games Insider 新闻](https://www.pcgamesinsider.biz/news/68550/unofficial-dota-spin-off-auto-chess-is-far-more-popular-than-card-game-artifact/news/71776/where-will-you-connect-with-the-industry-next-year-join-the-steel-media-2021-world-tour/) |
| 2019-03-02 | Dota 2 回到 Steam 第一 | Dota 2 突破 100 万同时在线，为 2017 年 2 月以来首次；mod 订阅超 520 万 | [OneEsports](https://www.oneesports.gg/dota2/dota-2-reaches-1-million-concurrent-players-reclaims-spot-as-most-played-game-on-steam/) |
| 2019-03 中 | 巅峰在线 | Dota Auto Chess 本身峰值同时在线 **超过 30 万**；若作为独立游戏将是 Steam 第 4 热门（仅次于 Dota2、PUBG、CS:GO） | [Newzoo](https://newzoo.com/resources/blog/auto-chess-mod-boosts-dota-2s-core-pc-player-base-by-23-in-two-months-and-spawns-new-genre)、[新浪电竞](http://dj.sina.com.cn/article/hvhiqaw9991004.shtml)、[app2top](https://app2top.ru/industry/pol-zovatel-skij-mod-dota-auto-chess-vernul-v-dota-2-chetvert-auditorii-teper-iz-nego-sdelayut-mobil-nuyu-igru-138541.html) |
| 2019-03-16 | Twitch 独立频道 | 单月创造 **240 万小时**直播观看；1 月/2 月 Dota 2 主频道分别 410 万/670 万小时，3 月加独立频道共 630 万小时 | [新浪电竞](http://dj.sina.com.cn/article/hvhiqaw9991004.shtml) |
| 2019-04 | 用户与舆情 | 4 月约 **700 万**玩家；Vice 报道写作时 Dota 2 同时在线 870,233，其中 **310,000+** 在玩自走棋 | [PC Games Insider](https://www.pcgamesinsider.biz/feature/69236/so-what-is-auto-chess/news/71776/where-will-you-connect-with-the-industry-next-year-join-the-steel-media-2021-world-tour/)、[Vice](https://www.vice.com/en/article/one-of-the-biggest-games-in-the-world-is-a-mod-of-a-mod/) |
| 2019-05 | 用户峰值 | 约 **800 万**玩家（Drodo 口径）；5 月底订阅超 850 万，日活 30 万+ | [PC Games Insider](https://www.pcgamesinsider.biz/feature/69236/so-what-is-auto-chess/news/71776/where-will-you-connect-with-the-industry-next-year-join-the-steel-media-2021-world-tour/)、[波斯语维基](https://fa.wikipedia.org/wiki/%d8%b4%b7%b1%d8%b1%d9%86%d8%ac_%d8%ae%d9%88%d8%af%da%a9%d8%a7%d8%b1_%d8%af%d9%88%d8%aa%d8%a7) |
| 2019-06 | 分流与独立 | Valve 推出 Dota Underlords（6 月，比 TFT 晚几天）；Drodo 自己推出 Epic 独占的独立版 Auto Chess | [Destructoid](https://www.destructoid.com/i-cant-believe-this-abandoned-valve-game-still-has-players-and-is-fun-4-years-later/)、[GINX](https://www.ginx.tv/en/wherefore-art-thou-autobattlers) |
| 2019 下半年起 | 热度回落 | 品类迅速被 TFT/Underlords/手游版分流；mod 本体更新放缓 | [GINX](https://www.ginx.tv/en/wherefore-art-thou-autobattlers)、[202down](https://m.202down.com/news/5628.html) |

### 1.3 为什么叫「自走棋」

| 解释层次 | 内容 | 来源 |
|---|---|---|
| 字面机制 | 棋子布阵后**自动寻路、自动攻击**，玩家不做战斗操作，只做选棋/摆位/经济决策；因「棋子自主行动」得名 | [业百科/新浪问答](https://yyk.iask.sina.com.cn/q/87HATPyTybGV.html)、[九游问答](https://www.9game.cn/wenda/343235.html) |
| 称呼扩散 | 由 Dota 2 游廊地图「刀塔自走棋」带火；版权争论反而加速了词汇传播，到 2019 年 4 月已出现赤潮自走棋、09 自走棋、梦塔防自走棋、逆水寒自走棋等一批同类 | [业百科/新浪问答](https://yyk.iask.sina.com.cn/q/87HATPyTybGV.html) |
| 英文正名 | 英文语境称 **auto battler**，因「Combat is automatic — hence the term auto-battler」 | [Liquipedia](https://liquipedia.net/dota2/Dota_Auto_Chess) |
| 设计内核 | Drodo 自述灵感来自中国麻将（Mahjong），把「摸牌—凑牌—胡牌」搬进 Dota 英雄体系 | [PC Games Insider](https://www.pcgamesinsider.biz/feature/69236/so-what-is-auto-chess/news/71776/where-will-you-connect-with-the-industry-next-year-join-the-steel-media-2021-world-tour/) |

### 1.4 巅峰数据一览（按指标分列）

| 指标 | 数值 | 时间 | 来源 |
|---|---|---|---|
| 同时在线（mod 本身） | **> 300,000** | 2019-03 中 | [Newzoo](https://newzoo.com/resources/blog/auto-chess-mod-boosts-dota-2s-core-pc-player-base-by-23-in-two-months-and-spawns-new-genre) |
| 同时在线（Dota 2 宿主） | **> 1,000,000**（两年新高） | 2019-03-02 | [OneEsports](https://www.oneesports.gg/dota2/dota-2-reaches-1-million-concurrent-players-reclaims-spot-as-most-played-game-on-steam/) |
| 累计玩家 | 400 万（2 月底）→ 700 万（4 月）→ 800 万（5 月） | 2019 | [PC Games Insider](https://www.pcgamesinsider.biz/feature/69236/so-what-is-auto-chess/news/71776/where-will-you-connect-with-the-industry-next-year-join-the-steel-media-2021-world-tour/) |
| Workshop 订阅 | 4,442,984 用户 / 520 万+ | 2019-02 / 03 | [PC Games Insider 新闻](https://www.pcgamesinsider.biz/news/68550/unofficial-dota-spin-off-auto-chess-is-far-more-popular-than-card-game-artifact/news/71776/where-will-you-connect-with-the-industry-next-year-join-the-steel-media-2021-world-tour/)、[OneEsports](https://www.oneesports.gg/dota2/dota-2-reaches-1-million-concurrent-players-reclaims-spot-as-most-played-game-on-steam/) |
| 对 Dota 2 的拉动 | 核心 PC 玩家 **+23.2%**（2018-12 → 2019-02） | 2019-03 | [Newzoo](https://newzoo.com/resources/blog/auto-chess-mod-boosts-dota-2s-core-pc-player-base-by-23-in-two-months-and-spawns-new-genre)、[新浪电竞](http://dj.sina.com.cn/article/hvhiqaw9991004.shtml) |
| 直播观看 | Twitch 独立频道首月 240 万小时；含主频道 1–3 月合计 1710 万小时 | 2019-03 | [新浪电竞](http://dj.sina.com.cn/article/hvhiqaw9991004.shtml)、[app2top](https://app2top.ru/industry/pol-zovatel-skij-mod-dota-auto-chess-vernul-v-dota-2-chetvert-auditorii-teper-iz-nego-sdelayut-mobil-nuyu-igru-138541.html) |
| 频道语言分布 | 英语 52.1%、韩语 18.8%、俄语次之 | 2019-03 | [新浪电竞](http://dj.sina.com.cn/article/hvhiqaw9991004.shtml) |
| 商业化 | 虚拟货币 Candy 内购；Play Pass 0.99 美元 | 2019 | [Newzoo](https://newzoo.com/resources/blog/auto-chess-mod-boosts-dota-2s-core-pc-player-base-by-23-in-two-months-and-spawns-new-genre)、[Resetera](https://www.resetera.com/threads/%E5%88%80%E5%A1%94%E8%87%AA%E8%B5%B0%E6%A3%8B-auto-chess-ot-the-best-2019-indie-srpg-you-are-prolly-never-going-to-play-not-dota-or-chess.94682/index.php?pages/faq/) |

### 1.5 从 mod 到独立：三次分叉

| 分叉 | 主体 | 时间 | 结果 | 来源 |
|---|---|---|---|---|
| 原作独立化 | Drodo Studio 推出独立《Auto Chess》 | 2019 年（Epic 独占） | 脱离 Dota 2 客户端，但失去宿主流量 | [GINX](https://www.ginx.tv/en/wherefore-art-thou-autobattlers)、[维基百科西语版](https://es.wikipedia.org/wiki/?title=Dota_Auto_Chess&oldid=148231062) |
| Valve 收编 | Dota Underlords | 2019-06 | 官方品质但更新与运营后续乏力 | [Destructoid](https://www.destructoid.com/i-cant-believe-this-abandoned-valve-game-still-has-players-and-is-fun-4-years-later/) |
| Riot 移植 | Teamfight Tactics | 2019-06 | 借 LoL IP + 赛季化运营反超 | [GINX](https://www.ginx.tv/en/wherefore-art-thou-autobattlers)、[南华早报 Abacus](https://mcdn.i-scmp.com/abacus/who-what/what/article/3028269/auto-battlers-started-dota-auto-chess-and-now-valve-and-riot) |

---

## 第 2 章 一局完整时间轴

### 2.1 回合结构（每回合三段）

```
一局开始（8 人，各自 8×8 棋盘，信使 100 血）
   │
   └─ 循环每一回合：
       ① 结算/收入段
          ├─ 固定基础金币 5 + 利息 + 连胜/连败 + 胜利奖励
          ├─ 每回合自动 +1 经验（研读棋谱可额外买）
          └─ 信使蓝条 = 金币数，绿条 = 血量百分比
       ② 备战/商店段（玩家有输入）
          ├─ 商店 5 个棋子位，每回合自动刷新；可花 2 金手动刷新；可锁定
          ├─ 买棋子（$1–$5）、3 合 1 升星、卖棋子回池
          ├─ 信使升级 = 开人口（上场棋子数上限）
          └─ 备战席 ↔ 战场 双向拖动摆位
       ③ 战斗段（无输入，自动）
          ├─ 你防守一名随机对手（home game），同时你的棋子在另一名对手棋盘上进攻（away game）
          ├─ 野怪回合改为 vs 中立 AI
          └─ 防守失败按「存活敌方棋子数量 × 等级/星级」扣信使血；血量归零淘汰
   最后存活者获胜；常见一局 30–40 分钟
```
来源：[Wikipedia](https://en.wikipedia.org/wiki/Dota_Auto_Chess)、[百度百科](https://baike.baidu.com/item/%E5%88%80%E5%A1%94%E8%87%AA%E8%B5%B0%E6%A3%8B/23285262)、[Dota Auto Chess Wiki: Gold](https://dotaautochess.fandom.com/wiki/Gold)、[Namu wiki](https://en.namu.wiki/w/DOTA%20AUTO%20CHESS)。

### 2.2 野怪回合完整表

野怪固定出现在**第 1、2、3 回合及除第 5 回合外所有 5 的倍数回合**（10/15/20/25/30/35/40/45/50），其余回合为玩家对战（[Namu wiki](https://en.namu.wiki/w/DOTA%20AUTO%20CHESS)、[Fandom: Items](https://dotaautochess.fandom.com/wiki/Items?printable=yes)、[3DM](https://ol.3dmgame.com/gl/36860.html)）。

| 回合 | 野怪组成 | 等级 | 数量 | 玩法提示 | 来源 |
|---|---|---|---|---|---|
| 1 | 天辉近战小兵 | 1 | 2 | 开局第一波，几乎白给 | [3DM](https://ol.3dmgame.com/gl/36860.html) |
| 2 | 天辉近战小兵 + 天辉远程小兵 + 天辉大兵 | 1/1/2 | 2/2/1 | 开始有远程输出 | [3DM](https://ol.3dmgame.com/gl/36860.html) |
| 3 | 天辉近战小兵 ×4 + 天辉大兵 ×2 | 1/2 | 4/2 | 装备期望累计约 2.8 件（前三轮合计） | [SGamer](http://www.sgamer.com/news/201904/29610.html) |
| 10 | 小石头人 ×2 + 大石头人 ×1 | 3/4 | 2/1 | 首个大关卡；大石头人给较高阶装备 | [3DM](https://ol.3dmgame.com/gl/36860.html) |
| 15 | 小狼 ×4 + 大狼 ×1 | 3/5 | 4/1 | 掉落期望 2.6 件，是装备井喷回合 | [SGamer](http://www.sgamer.com/news/201904/29610.html) |
| 20 | 夺命双熊 ×2 | 5 | 2 | 攻速极快，需要前排顶住 | [Namu wiki](https://en.namu.wiki/w/DOTA%20AUTO%20CHESS) |
| 25 | 愤怒的枭兽 ×2 | 6 | 2 | 掉落期望 1.4 件 | [SGamer](http://www.sgamer.com/news/201904/29610.html) |
| 30 | 小雷霆蜥蜴 ×2 + 大雷霆蜥蜴 ×1 | 6/7 | 2/1 | 掉落期望 2.2 件 | [3DM](https://ol.3dmgame.com/gl/36860.html) |
| 35 | 黑龙王 | 8 | 1 | AOE 伤害，需散开站位；保底 1 件 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)、[SGamer](http://www.sgamer.com/news/201904/29610.html) |
| 40 | 小巨魔 ×4 + 大巨魔 ×2 | 5/7 | 4/2 | 掉落期望 4 件，全游戏最高 | [SGamer](http://www.sgamer.com/news/201904/29610.html) |
| 45 | 年兽 | 9 | 1 | 血量 2 万；保底 1 件 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 50 | 肉山（Roshan） | 9 | 1 | 血量 4 万；保底 1 件，终极考验 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |

### 2.3 每阶段人口 / 经济 / 玩家目标

| 阶段 | 回合/等级 | 人口 | 典型金币 | 玩家在做什么 | 核心目标 | 来源 |
|---|---|---|---|---|---|---|
| 开局 | 1–3 回合 | 1–3 | 起始 + 前 3 波掉落 | 买 1–2 费棋子，试手感，决定走哪条种族/职业路线 | 用最低成本确定方向 | [百度百科](https://baike.baidu.com/item/%E5%88%80%E5%A1%94%E8%87%AA%E8%B5%B0%E6%A3%8B/23285262) |
| 前期 | 1–4 级 | 1–4 | 攒到 50 金吃满利息 | 跳费升 4/5 人口保连胜，或故意卖血吃连败 | 经济成型 or 血量压制 | [九游](https://www.9game.cn/daota/2802607.html) |
| 中期 | 5–6 级（10–20 回合） | 5–6 | 利息 5 + 胜负奖励稳定入账 | 升人口 vs D 卡找核心；共享池开始体现（想要的卡在别人手里） | 在「战力 vs 经济」间选一个启动点 | [GameRes](https://www.gameres.com/forum/t/840407)、[九游](https://www.9game.cn/daota/2802607.html) |
| 后期 | 7–8 级（25 回合后） | 7–8 | 溢出经费全投 D 卡/升星 | 找 4–5 费核心、追三星、针对性摆位 | 阵容成型 + 三星质变 | [百度百科](https://baike.baidu.com/item/%E5%88%80%E5%A1%94%E8%87%AA%E8%B5%B0%E6%A3%8B/23285262) |
| 决赛 | 9–10 级 | 9–10（理论 16） | 全 in | 盯剩余对手调站位、追高费三星、抢关键池卡 | 吃鸡 or 保名次 | [373down](https://m.373down.com/news/3912.html) |

> 说明：棋盘格子 64 个，但上场人口受信使等级限制；社区实测「16 人口」是理论极限（6 人类羁绊可突破原上限），实战能稳定上 10 人口即属高手（[Namu wiki](https://en.namu.wiki/w/DOTA%20AUTO%20CHESS)、[373down](https://m.373down.com/news/3912.html)）。

### 2.4 攻防分离：你在守 A 的同时打 B

每个回合，一名随机对手的棋子出现在**你的棋盘**上攻你（home game），**你的棋子同时出现在另一名对手的棋盘**上攻他（away game）。你只能对「你进攻的那个人」造成伤害，别人对你的伤害由防守结果决定（[Wikipedia](https://en.wikipedia.org/wiki/Dota_Auto_Chess)）。这带来两个后果：

1. **摆位双向性**：前排/后排既要防自己家的入侵者，也要在别人家进攻时发挥作用，一套阵型服务两个战场（[Wikipedia](https://en.wikipedia.org/wiki/Dota_Auto_Chess)）。
2. **伤害归属清晰**：连胜/连败记在自己头上，不会因为「别人打得好」而误判（[Wikipedia](https://en.wikipedia.org/wiki/Dota_Auto_Chess)）。

### 2.5 失败扣血规则（时间轴的压力来源）

| 时期 | 规则 | 来源 |
|---|---|---|
| 早期（10 回合前） | 每个存活敌方棋子造成 1 点伤害 | [BUFF/电竞GO](https://buff.163.com/news/6240) |
| 10 回合后 | 伤害按「存活棋子数量 × 等级（星级越高等级越高）」计算 | [BUFF/电竞GO](https://buff.163.com/news/6240)、[百度百科](https://baike.baidu.com/item/%E5%88%80%E5%A1%94%E8%87%AA%E8%B5%B0%E6%A3%8B/23285262) |
| 简化后公式 | 单位等级 = 基础费用（1★）/ +2（2★）/ +4（3★，德鲁伊类 +3）；对玩家伤害 = 1 + floor(单位等级 / 3) | [Fandom: Unit Level](https://dotaautochess.fandom.com/wiki/Unit_Level?oldid=1831) |
| 最终简化版 | 星级直接等于伤害；4/5 费单位额外 +1 | [Auto Chess Origin 日文 Wiki](https://wikiwiki.jp/autochessmb/%E3%83%80%E3%83%A1%E3%83%BC%E3%82%B8%E8%A8%88%E7%AE%97%E5%BC%8F) |
| 牧师羁绊修正 | 1 牧师：战败时信使受伤 -20%；2 牧师：受伤 >8 时随机获得一件供品 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |

### 2.6 前 20 回合逐回合时间轴（示例推演）

> 下表是「一局典型节奏」的逐回合快照，用于把 2.2–2.5 的规则串成可操作的顺序。金币与人口按[九游升级表](https://www.9game.cn/daota/2802607.html)、[Namu wiki 野怪表](https://en.namu.wiki/w/DOTA%20AUTO%20CHESS)与[BUFF 早期伤害规则](https://buff.163.com/news/6240)拼接，属于「典型值」而非每局固定值。

| 回合 | 事件 | 典型人口 | 典型金币/存款 | 玩家目标 | 关键决策 |
|---|---|---|---|---|---|
| 1 | 野怪（2 天辉小兵），初始 100 血 | 1 | 0–3 + 装备期望 0.4 件 | 买 1 费棋子 | 选方向：看首抽棋子决定种族/职业路线 |
| 2 | 野怪（近战+远程+大兵） | 1 | ≈3–5 | 凑第一个羁绊雏形 | 是否锁定商店囤同名卡 |
| 3 | 野怪（4 小兵+2 大兵），累计装备期望 2.8 件 | 2 | ≈5–8 | 凑 2/3 人小羁绊 | 决定「连胜」还是「卖血连败」 |
| 4 | 首个 PvP | 2–3 | 基础 5 + 利息 0 + 胜负 | 试阵容强度 | 若打不过，顺势连败攒钱 |
| 5 | PvP（无野怪，唯一定例） | 3 | 开始积累连败金 | 保血量 or 攒钱 | 10 回合前每存活敌子仅 1 伤，卖血便宜 |
| 6 | PvP | 3 | 存款向 10 金靠拢 | 吃第一档利息 | 花到 10 的整数倍 |
| 7 | PvP | 3–4 | 10–20 金 | 跳费到 4 人口（5 金） | 4→5 级仅 5 金，前期最划算 |
| 8 | PvP | 4 | 20 金 + 利息 2 | 凑 3 人职业羁绊 | 主教局普遍 4→5、5→6 跳费 |
| 9 | PvP | 4 | 20–30 金 | 保连胜 | 胜 +1 金 + 连胜奖励 |
| 10 | **野怪**（2 小石头人+1 大石头人） | 4–5 | 30 金 + 装备 1.6 件期望 | 拿关键装备 | 大石头人给高阶装备，决定 Carry 归属 |
| 11 | PvP | 5 | 30–40 金 | 向 50 金冲刺 | 5→6 级 10 金 |
| 12 | PvP | 5 | 40 金 + 利息 4 | 吃满利息前夜 | 是否花 10 金跳 6 人口 |
| 13 | PvP | 5–6 | 50 金（利息封顶 +5） | 进入「50 金运营期」 | 溢出经费开始 D 卡/升星 |
| 14 | PvP | 6 | 50+ | 找 3 费核心 | 6→7 级 20 金，评估是否值得 |
| 15 | **野怪**（4 小狼+1 大狼） | 6 | 50+ + 装备 2.6 件期望 | 装备井喷，分配 Carry | 大狼高阶装备，决定中期战力 |
| 16 | PvP | 6–7 | 溢出经费 | 6 档羁绊成型点 | 掉血从本阶段起变重，必须「启动」 |
| 17 | PvP | 7 | 溢出经费 | 追 2★ 核心 | 7 级是 3 费峰值（30%） |
| 18 | PvP | 7 | 溢出经费 | 阵容主轴确定 | 读对手阵容决定转不转 |
| 19 | PvP | 7 | 溢出经费 | 存钱冲 8 级 | 7→8 级 30 金 |
| 20 | **野怪**（2 夺命双熊） | 7–8 | 溢出经费 | 双熊攻速快，前排顶住 | 装备期望 1.2 件 |
来源：[Namu wiki 野怪表](https://en.namu.wiki/w/DOTA%20AUTO%20CHESS)、[九游升级表](https://www.9game.cn/daota/2802607.html)、[SGamer 掉率](http://www.sgamer.com/news/201904/29610.html)、[SteamXO 跳费时机](https://www.steamxo.com/2019/01/24/546244)。

### 2.7 中后期关键节点（21–50 回合）

| 回合 | 事件 | 典型人口 | 玩家目标 | 关键决策 |
|---|---|---|---|---|
| 25 | **野怪**（2 愤怒枭兽） | 7–8 | 装备期望 1.4 件 | 8→9 级 40 金，评估冲不冲 |
| 30 | **野怪**（2 小雷蜥+1 大雷蜥） | 8–9 | 装备期望 2.2 件 | 9 级才有 3% 5 费概率 |
| 35 | **野怪**（黑龙王 LV8，AOE） | 9 | 保底 1 件装备 | 散开站位减少 AOE 命中 |
| 40 | **野怪**（4 小巨魔+2 大巨魔） | 9–10 | 装备期望 4 件（全游戏最高） | 最后一波大补给，all in |
| 45 | **野怪**（年兽 LV9，2 万血） | 9–10 | 保底 1 件 | 验证阵容极限输出 |
| 50 | **野怪**（肉山 LV9，4 万血） | 10+ | 终极考验 | 9 刺客 3★ 可秒杀；否则靠持续输出 |
来源：[Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)、[SGamer](http://www.sgamer.com/news/201904/29610.html)。

---

## 第 3 章 经济数学

### 3.1 金币来源总表

| 来源 | 数值 | 计算口径 | 来源 |
|---|---|---|---|
| 基础收入 | 每回合固定 **5 金**（部分资料称早期按阶段递增后封顶 5） | 回合结算时发放 | [九游](https://www.9game.cn/news/2801555.html)、[Redington](https://redington-cybersport.com/wiki/games/dota-auto-chess/) |
| 利息 | 每持有 **10 金 +1 金**，上限 **+5 金**（即 50 金封顶；某时期上限 40 金/5 金口径） | 按回合开始时的存款算；50 金与 60 金利息相同 | [九游](https://www.9game.cn/news/2801555.html)、[Redington](https://redington-cybersport.com/wiki/games/dota-auto-chess/) |
| 连胜奖励 | 3 连起 +1，上限 **+3** | 胜负连续才累计，一旦输/赢即重置 | [九游](https://www.9game.cn/news/2801555.html) |
| 连败安慰金 | 3 连起 +1，上限 **+3** | 与连胜对称，给劣势方翻盘资源 | [九游](https://www.9game.cn/news/2801555.html) |
| 胜利奖励 | 赢下 PvP 额外 **+1 金** | 仅 PvP，不计野怪 | [九游](https://www.9game.cn/news/2801555.html) |
| 卖棋子 | 返还 = 棋子费用 × 合成次数对应的价值 | 1★ 原价退；1 金合成的 2★ 不亏；2 金以上合成 2★ 卖会亏 | [九游](https://www.9game.cn/daota/2802607.html)、[Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 金币上限 | **100 金**（有资料称最大金钱数额 100） | 溢出浪费，逼玩家花到 10 的整数倍 | [九游](https://www.9game.cn/daota/2802607.html) |

### 3.2 利息数学：为什么「50 金」是分水岭

| 存款 | 利息 | 说明 |
|---|---|---|
| 0–9 | 0 | 无复利 |
| 10–19 | +1 | 第一档 |
| 20–29 | +2 | |
| 30–39 | +3 | |
| 40–49 | +4 | |
| ≥50 | **+5（封顶）** | 60/70/100 金利息都是 +5，多出的钱是「死钱」 |

来源：[九游](https://www.9game.cn/news/2801555.html)。

**关键推论**：
- 29 金与 20 金利息相同 → 花到 10 的整数倍是「无损操作」，老手会刻意卡在 20/30/40/50（[九游](https://www.9game.cn/news/2805507.html)）。
- 每回合稳定 5 金 + 5 利息 = 10 金基础，连胜再 +3+1 = 14 金，这是「攒钱→变强→继续攒钱」的复利飞轮（[九游](https://www.9game.cn/news/2801555.html)）。
- 「胜负摇摆」收益最低；连败在早期血量便宜时反而是优质经济来源（[九游](https://www.9game.cn/news/2801555.html)、[BUFF](https://buff.163.com/news/6240)）。

### 3.3 升级费用表（最重要的一张表）

信使等级 = 可上场棋子数（人口）。经验来源：每回合自动 +1 XP；花 **5 金买 4 XP**（「研读棋谱」）（[17173](https://newgame.17173.com/content/04302019/101759295.shtml)、[SteamXO](https://www.steamxo.com/2019/01/24/546244)）。

| 升到等级（人口） | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 该级所需经验 | 1 | 1 | 2 | 4 | 8 | 16 | 24 | 32 | 40 | — |
| 纯买经验所需金币 | — | — | — | 5 | 10 | 20 | 30 | 40 | 50 | — |
| 每回合自动 +1 XP | 1 回合 | 1 | 2 | 4 | 8 | 16 | 24 | 32 | 40 | — |

来源：[17173 新手攻略](https://newgame.17173.com/content/04302019/101759295.shtml)、[九游](https://www.9game.cn/daota/2802607.html)、[SteamXO](https://www.steamxo.com/2019/01/24/546244)、[豌豆荚](https://www.wandoujia.com/apps/7932921/5985576343633877488.html)。

> 注：早期版本另有「4 金 = 4 XP」口径（[Fandom: Gold](https://dotaautochess.fandom.com/wiki/Gold)），上线稳定版改为 5 金 = 4 XP。读者按所用版本快照取值。

**升级费用的战略含义**：

| 观察 | 数字 | 推论 | 来源 |
|---|---|---|---|
| 前期便宜 | 4→5 级仅 5 金、5→6 级 10 金 | 主教局几乎所有人都在 4→5、5→6 跳费保连胜 | [SteamXO](https://www.steamxo.com/2019/01/24/546244) |
| 中期陡增 | 6→7 要 20 金、7→8 要 30 金 | 升 8 级总成本约 100 金 | [九游](https://www.9game.cn/daota/2802607.html) |
| 后期天花板 | 8→9 要 40 金、9→10 要 50 金 | 纯靠自然 +1 XP 要 40 回合，必须用金币硬砸 | [373down](https://m.373down.com/news/3912.html) |
| 总量有限 | 一局约 320 金，升 8 级 100 金，一个 3★ 平均 ≥27 金 | 「升级 vs D 卡 vs 升星」是硬预算约束，不能全要 | [九游](https://www.9game.cn/daota/2802607.html) |

### 3.4 刷新/锁定/商店

| 项目 | 数值 | 来源 |
|---|---|---|
| 商店格子 | 每回合 **5 个**棋子位 | [Wikipedia](https://en.wikipedia.org/wiki/Dota_Auto_Chess) |
| 自动刷新 | 每回合自动换新 | [Fandom: Gold](https://dotaautochess.fandom.com/wiki/Gold) |
| 手动刷新 | **2 金 / 次** | [Fandom: Gold](https://dotaautochess.fandom.com/wiki/Gold) |
| 锁定（Lock） | 可保留当前商店，下回合不自动刷新 | [Fandom: Gold](https://dotaautochess.fandom.com/wiki/Gold) |
| 出现概率 | 与信使等级强相关（见第 4 章 4.3 概率表） | [GameRes](https://www.gameres.com/forum/t/840407) |

### 3.5 经济循环图

```
  卖血（连败 +3，早期掉血便宜）
          ↓
  攒到 50 金（利息 +5 封顶）
          ↓
  溢出经费二选一：
    ├─ 买经验跳人口 → 开更强羁绊/上更多核心
    └─ 刷新 D 卡 → 找核心棋子 / 追三星
          ↓
  阵容质变 → 转连胜（+3+1）→ 经济更厚
          ↓
  再投入升星/找 5 费 → 吃鸡
```
来源：[九游](https://www.9game.cn/news/2801555.html)、[九游金钱公式](https://www.9game.cn/news/2805507.html)、[BUFF](https://buff.163.com/news/6240)。

### 3.6 经济数学推演（把规则变成算式）

#### 3.6.1 单回合收入的最大值与常态

| 情形 | 算式 | 单回合金币 | 来源 |
|---|---|---|---|
| 常态（存款 50+、胜负交替） | 5 基础 + 5 利息 | **10** | [九游](https://www.9game.cn/news/2801555.html) |
| 连胜中（存款 50+） | 5 基础 + 5 利息 + 3 连胜 + 1 胜利 | **14** | [九游](https://www.9game.cn/news/2801555.html) |
| 连败中（存款 50+） | 5 基础 + 5 利息 + 3 连败 | **13** | [九游](https://www.9game.cn/news/2801555.html) |
| 存款不足（20 金、胜负交替） | 5 基础 + 2 利息 | 7 | [九游](https://www.9game.cn/news/2805507.html) |
| 胜负摇摆（20 金、无连胜败） | 5 基础 + 2 利息 | 7（低于连胜/连败） | [九游](https://www.9game.cn/news/2801555.html) |
来源：[九游加金钱规则](https://www.9game.cn/news/2801555.html)、[九游金钱公式](https://www.9game.cn/news/2805507.html)。

> 关键洞察：连胜 14 金 vs 连败 13 金，差 1 金来自胜利奖励；但连败方付出的代价是不可逆血量。所以「胜负摇摆」是最差策略——既没连胜金也没连败金（[九游](https://www.9game.cn/news/2801555.html)）。

#### 3.6.2 30 回合总收入估算

| 阶段 | 回合数 | 每回合平均 | 小计 | 说明 | 来源 |
|---|---|---|---|---|---|
| 前期（1–6） | 6 | ≈3–5 | ≈24 | 基础收入低，攒钱为主 | [Redington](https://redington-cybersport.com/wiki/games/dota-auto-chess/) |
| 中期（7–12） | 6 | ≈7–10 | ≈51 | 利息爬坡 + 连胜/连败 | [九游](https://www.9game.cn/news/2801555.html) |
| 中后期（13–30） | 18 | ≈10–14 | ≈216 | 50 金封顶 + 连胜 | 同上 |
| **合计** | 30 | — | **≈291 金** | 与「一局约 320 金」社区口径吻合 | [九游](https://www.9game.cn/daota/2802607.html) |

#### 3.6.3 升星成本推演

| 目标 | 需要的 1★ 张数 | 买卡成本 | 刷新损耗（按 2 金/次、5 位/次） | 总成本估算 | 来源 |
|---|---|---|---|---|---|
| 1 个 2★ $1 | 3 | 3 金 | 约 3–6 次刷新 = 6–12 金 | **9–15 金** | [Fandom: Chess pieces](https://dotaautochess.fandom.com/wiki/Chess_pieces)、[九游](https://www.9game.cn/daota/2802607.html) |
| 1 个 3★ $1 | 9 | 9 金 | 约 10–20 次刷新 = 20–40 金 | **≈27–49 金**（社区通说 27 金） | [BUFF](https://buff.163.com/news/6240) |
| 1 个 3★ $5 | 9（全池 10 张） | 45 金 | 9 级 3% 概率，刷新成本极高 | **>100 金 + 独家** | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 德鲁伊 3★ $1 | 4（2 个 2★ = 4 张 1★） | 4 金 | 显著更低 | **约 15–20 金** | [Fandom](https://dotaautochess.fandom.com/wiki/Chess_pieces) |

> 「一个 3★ 平均至少 27 金」是社区经验值（[九游](https://www.9game.cn/daota/2802607.html)）；结合「升 8 级 100 金」与「一局 320 金」，说明玩家一局最多只能兼顾 1–2 个 3★，必须取舍。

#### 3.6.4 利息的「无损消费」数学

| 操作 | 存款变化 | 利息变化 | 净损失 |
|---|---|---|---|
| 从 50 金花 10 金到 40 金 | 50→40 | 5→4 | 损失 1 金/回合的利息（未来每回合） |
| 从 49 金花 9 金到 40 金 | 49→40 | 4→4 | **0 利息损失**（白赚 9 金战力） |
| 从 29 金花 9 金到 20 金 | 29→20 | 2→2 | **0 利息损失** |
| 从 50 金花 1 金到 49 金 | 50→49 | 5→4 | 损失 1 档利息（1 金/回合） |
来源：[九游](https://www.9game.cn/news/2805507.html)。

> 推论：玩家应把存款「卡在 10 的整数倍」，花到刚好不降档；29 金花到 20 金是「免费」的，29 金只花到 25 金则白白少用 5 金还掉了一档利息（[九游](https://www.9game.cn/news/2805507.html)）。

#### 3.6.5 人口升级的机会成本

| 升级 | 花费 | 等价于 | 机会成本 | 来源 |
|---|---|---|---|---|
| 4→5 级 | 5 金 | 1 个 2★ $1 的一部分 | 前期战力提升 > 存钱，值得跳 | [SteamXO](https://www.steamxo.com/2019/01/24/546244) |
| 6→7 级 | 20 金 | ≈1 个 3★ $1 的 2/3 | 换「多 1 人口 + 10% 4 费概率」 | [九游](https://www.9game.cn/daota/2802607.html) |
| 7→8 级 | 30 金 | ≈1 个 3★ $1 | 换「15% 4 费 + 1% 5 费」 | 同上 |
| 8→9 级 | 40 金（纯经验） | ≈1.5 个 3★ $1 | 换「20% 4 费 + 3% 5 费」 | [373down](https://m.373down.com/news/3912.html) |
| 9→10 级 | 50 金（纯经验） | ≈2 个 3★ $1 | 换「25% 4 费 + 6% 5 费」 | 同上 |
来源：[SteamXO](https://www.steamxo.com/2019/01/24/546244)、[九游](https://www.9game.cn/daota/2802607.html)、[373down](https://m.373down.com/news/3912.html)。

---

## 第 4 章 完整卡池结构

### 4.1 棋子总数与费用档

| 项目 | 数值 | 来源 |
|---|---|---|
| 棋子总数 | **50+ 种**（2019 年 6 月口径「more than 50 game pieces」；Namu 列出 $1–$5 各若干共 60+） | [PC Games Insider](https://www.pcgamesinsider.biz/feature/69236/so-what-is-auto-chess/news/71776/where-will-you-connect-with-the-industry-next-year-join-the-steel-media-2021-world-tour/)、[Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 费用档 | **5 档**（$1 Common / $2 Uncommon / $3 Rare / $4 Mythic / $5 Legendary） | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 每种库存 | 见 4.2 | [Fandom: Chess pieces](https://dotaautochess.fandom.com/wiki/Chess_pieces) |
| 特殊单位 | Io（小精灵）：库存无限、独立 0.3% 概率、1 级即可出现；SSR 单位：$10/$15、7 级后亿分之一概率 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 5 费池 | 每局从 5 费英雄中随机开放 **7 种**进池，玩家可见是哪 7 种 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |

### 4.2 每种棋子的库存张数（核心表）

| 费用 | 每种棋子库存 | 3★ 理论所需 | 3★ 占该种库存比例 | 来源 |
|---|---|---|---|---|
| $1 | **45** | 9 | 20% | [Fandom: Chess pieces](https://dotaautochess.fandom.com/wiki/Chess_pieces)、[Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| $2 | **30** | 9 | 30% | 同上 |
| $3 | **25** | 9 | 36% | 同上 |
| $4 | **15** | 9 | 60% | 同上 |
| $5 | **10**（Namu 中文社区亦称 9） | 9 | **90%** | 同上、[BUFF](https://buff.163.com/news/6240) |

**这张表就是「三星难度曲线」的全部数学**：
- 1 费 3★ 只要抢到全池 20%，2 星组合常见；
- 5 费 3★ 要吃掉 90% 库存，几乎必须「独家 + 无人抢 + 抽干池」（[BUFF](https://buff.163.com/news/6240)）。
- 德鲁伊例外：库存返还按 1/2/4 张（而非 1/3/9），且 2 德鲁伊即可 2 合 1 升 2★、4 德鲁伊 2 合 1 升 3★，所以德鲁伊体系三星极快（[Fandom: Chess pieces](https://dotaautochess.fandom.com/wiki/Chess_pieces)、[Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)）。

### 4.3 商店出现概率表（按信使等级）

| 信使等级 | $1 | $2 | $3 | $4 | $5 | 来源 |
|---|---|---|---|---|---|---|
| 1 | 100% | 0 | 0 | 0 | 0 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 2 | 70% | 30% | 0 | 0 | 0 | 同上 |
| 3 | 60% | 35% | 5% | 0 | 0 | 同上 |
| 4 | 50% | 35% | 15% | 0 | 0 | 同上 |
| 5 | 40% | 35% | 23% | 2% | 0 | 同上 |
| 6 | 33% | 30% | 30% | 7% | 0 | 同上 |
| 7 | 30% | 30% | 30% | 10% | 0 | 同上 |
| 8 | 24% | 30% | 30% | 15% | 1% | 同上 |
| 9 | 22% | 30% | 25% | 20% | 3% | 同上 |
| 10 | 19% | 25% | 25% | 25% | 6% | 同上 |

规律：
- **1 级只出 1 费**，10 级仍有 19% 是 1 费 → 高等级不是「只出高费」，而是提高高费权重。
- 5 费从 8 级才出现（1%），9 级 3%、10 级 6% → 「9 级找 5 费」是数学上的硬性门槛（[Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)）。
- 7 级是「三费峰值」：30% $1 + 30% $2 + 30% $3，适合 3 费核心阵容（[Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)）。

### 4.4 种族/职业清单（全集）

| 轴 | 全部标签 | 数量 | 来源 |
|---|---|---|---|
| 种族（上线期 14 个） | 兽人、巨魔、精灵、地精、龙、亡灵、野兽、元素、恶魔、娜迦、人类、食人魔、矮人、神（另有被退环境的萨特） | 14+1 | [微信小黑盒文](http://mp.weixin.qq.com/s?__biz=MzU2NjQ4MDUxMg==&mid=2247490053&idx=2&sn=02022bf55d0d9a2f49de5fe66ae2fefa) |
| 种族（扩展期增补） | 虫（Aqir）、机械/Mec、萨特等 | 16+ | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 职业（11 个） | 战士、德鲁伊、法师、猎人、刺客、工匠、萨满、骑士、恶魔猎手、术士、牧师 | 11 | [微信小黑盒文](http://mp.weixin.qq.com/s?__biz=MzU2NjQ4MDUxMg==&mid=2247490053&idx=2&sn=02022bf55d0d9a2f49de5fe66ae2fefa) |
| 职业（扩展期增补） | 巫师（Wizard）、机械师（Mech） | 13 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 英语口径 | 13 races: Beast, Cave Clan(goblin), Demon, Dragon, Dwarf, Egersis(undead), Feathered, Glacier Clan, Goblin, Human, Kira, Marine, Spirit | 13 | [Android Authority](https://www.androidauthority.com/auto-chess-beginners-guide-996654/) |

> 说明：不同来源对种族英文译名不同（Cave Clan=地精、Egersis=亡灵、Feathered=野兽、Glacier Clan=元素、Kira=精灵、Marine=娜迦、Spirit=神），以中文社区口径为准。

### 4.5 每个棋子的双标签结构

每个棋子同时属于**一个种族 + 一个职业**（如斧王 = 兽人 + 战士，小鹿 = 野兽 + 德鲁伊，冰女 = 人类 + 法师）。这使「种族 × 职业」的组合空间呈爆炸式增长，研究阵容本身成为核心乐趣（[Dota Auto Chess Wiki](https://dotaautochess.fandom.com/wiki/Chess_pieces)、[GameRes](https://www.gameres.com/forum/t/840407)）。

**关键规则**：
- 羁绊按**不同棋子种类**计数，两个同名斧王只算 1 个战士（[GRYOnline](https://www.gry-online.pl/poradniki/dota-auto-chess/synergie/z1186aa)、[gamepressure](https://www.gamepressure.com/dota-auto-chess/synergies/z0bd4f)）。
- 棋子升级不改变其种族/职业标签，只改数值与等级。
- 「同名人权」：同名 3★ 与 1★ 算同一种，触发羁绊只计一次（[Namu wiki 脚注 10](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)）。

### 4.6 完整棋子清单（按费用档，含种族/职业/技能）

> 口径：棋名以中文社区通译为主，种族/职业取自 [Namu wiki 羁绊成员表](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) 与 [九游全棋子表](https://www.9game.cn/news/2807411.html#1)，技能与三维取自 [畅游星海查询工具](http://ackurdeeve.com/dota2chessheroes.html) 与 [游民星空全棋子技能](https://gl.ali213.net/html/2019-3/315141_4.html)。三维按 1★/2★/3★ 列出（生命 / 攻击力），来源为畅游星海拆包数据。

#### 4.6.1 $1 棋子（Common，每英雄库存 45 张）

| 棋子 | 常用简称 | 种族 | 职业 | 核心技能（1★效果） | 生命 1/2/3★ | 攻击 1/2/3★ | 适配体系 | 来源 |
|---|---|---|---|---|---|---|---|---|
| 斧王 Axe | 斧王/亲儿子 | 兽人 | 战士 | 狂战士之吼：嘲讽周围敌人并 +5/10/15 护甲，持续 2/3/4 秒 | 700/1400/2800 | 50-55/100-110/200-220 | 兽人、战士 | [畅游星海](http://ackurdeeve.com/dota2chessheroes.html) |
| 魅惑魔女 Enchantress | 小鹿/理财鹿 | 野兽 | 德鲁伊 | 自然之助：召唤 3/5/7 个小精灵，每个每秒治疗 25，持续 11 秒 | 400/800/1500 | 50-60/100-120/200-240 | 野兽、德鲁伊 | [畅游星海](http://ackurdeeve.com/dota2chessheroes.html) |
| 食人魔魔法师 Ogre Magi | 蓝胖 | 食人魔 | 法师 | 嗜血术：友方 +30/40/50 攻速与移速；法师攻击获双倍魔法 | 700/1400/2800 | 55-65/110-130/220-260 | 食人魔、法师、9 法 | [畅游星海](http://ackurdeeve.com/dota2chessheroes.html) |
| 巨牙海民 Tusk | 海民 | 野兽 | 战士 | 海象神拳：下次攻击暴击 300%/350%/400% 并击飞，落地减速 | 650/1300/2600 | 50-55/100-110/200-220 | 野兽、战士 | [畅游星海](http://ackurdeeve.com/dota2chessheroes.html) |
| 卓尔游侠 Drow Ranger | 小黑/DR | 亡灵 | 猎人 | 射手天赋：被动 +20%/30%/40% 攻击力与攻速 | 400/800/1600 | 45-50/90-100/180-200 | 亡灵、猎人 | [畅游星海](http://ackurdeeve.com/dota2chessheroes.html) |
| 赏金猎人 Bounty Hunter | 赏金/BH | 地精 | 刺客 | 投掷飞镖：造成 300/500/700 伤害并短暂眩晕 | 550/1100/2200 | 50-70/100-140/200-280 | 地精、赌狗刺 | [畅游星海](http://ackurdeeve.com/dota2chessheroes.html) |
| 发条技师 Clockwerk | 发条/CG | 地精 | 工匠 | 弹幕冲击：275 范围内随机弹片，50/75/100 伤害，持续 5 秒 | 700/1400/2800 | 45-55/90-110/180-220 | 地精、工匠 | [畅游星海](http://ackurdeeve.com/dota2chessheroes.html) |
| 暗影萨满 Shadow Shaman | 小Y | 巨魔 | 萨满 | 妖术：变敌为动物 4/6/8 秒；萨满攻击获双倍魔法 | 550/1100/2200 | 40-50/80-100/160-200 | 巨魔、萨满 | [畅游星海](http://ackurdeeve.com/dota2chessheroes.html) |
| 蝙蝠骑士 Batrider | 蝙蝠/Bat | 巨魔 | 骑士 | 燃油/燃烧枷锁（拖人），骑士体系前排 | — | — | 巨魔、骑士 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 修补匠 Tinker | 修补匠/TK | 地精 | 工匠/机械 | 热导飞弹：3 枚火箭各 200/300/400 伤害 | 500/1000/2000 | 40-50/80-100/160-200 | 地精、工匠、机械 | [畅游星海](http://ackurdeeve.com/dota2chessheroes.html) |
| 敌法师 Anti-Mage | 敌法/AM | 精灵 | 恶魔猎手 | 法力损毁：每次攻击燃烧 30/60/90 魔并造成其 50% 伤害；自带 10/20/30 魔抗 | 500/1000/2000 | 45-55/90-110/180-220 | 精灵、恶魔猎手 | [畅游星海](http://ackurdeeve.com/dota2chessheroes.html) |
| 小小 Tiny | 小小/山岭 | 元素 | 战士 | 投掷：抓起敌人投掷并眩晕 1.5/2/2.5 秒，100/200/300 伤害 | 650/1300/2600 | 60-100/120-200/240-400 | 元素、战士 | [畅游星海](http://ackurdeeve.com/dota2chessheroes.html) |
| 玛尔斯 Mars | 天界战神 | 神 | 战士 | 护身甲盾：正面减伤 30%/50%/70%、侧面 15%/25%/35%，间隔粉碎前方 3 格造成 150/300/450 | 650/1300/2600 | 0（不能普攻） | 神、战士 | [畅游星海](http://ackurdeeve.com/dota2chessheroes.html) |
| 寒冬飞龙 Winter Wyvern | 寒冰飞龙 | 龙 + 亡灵 | 法师 | 极寒之拥：冰封队友并回复 10/15/20 + 10%/15%/20% 最大生命，阻隔物理伤害 | 550/1100/2200 | 40-55/80-110/160-220 | 龙、亡灵、法师 | [畅游星海](http://ackurdeeve.com/dota2chessheroes.html) |
| 恶魔巫师 Lion | 恶魔巫师 | 恶魔 | 巫师 | 法力吸取（抽魔） | 550/1100/2200 | 40-55/80-110/160-220 | 恶魔、巫师 | [畅游星海](http://ackurdeeve.com/dota2chessheroes.html) |
| 水晶室女 Crystal Maiden | 冰女/CM | 人类 | 法师 | 奥术光环：全图友方每 2 秒回复 8/14/20 魔 | 450/900/1800 | 40-45/80-90/160-180 | 人类、法师、光法体系 | [畅游星海](http://ackurdeeve.com/dota2chessheroes.html) |

#### 4.6.2 $2 棋子（Uncommon，每英雄库存 30 张）

| 棋子 | 常用简称 | 种族 | 职业 | 核心技能（1★效果） | 生命 1/2/3★ | 攻击 1/2/3★ | 适配体系 | 来源 |
|---|---|---|---|---|---|---|---|---|
| 兽王 Beastmaster | 兽王 | 兽人 | 猎人 | 野性之斧：飞斧 70/110/150 伤害并使敌人受伤加深 10/20/30 | 600/1200/2400 | 60-70/120-140/240-280 | 兽人、猎人 | [畅游星海](http://ackurdeeve.com/dota2chessheroes.html) |
| 剑圣 Juggernaut | 剑圣/主宰 | 兽人 | 战士 | 剑刃风暴：每秒 50/100/150 伤害，持续 5 秒，期间魔免 | 600/1200/2400 | 65-70/130-140/260-280 | 兽人、战士 | [畅游星海](http://ackurdeeve.com/dota2chessheroes.html) |
| 伐木机 Timbersaw | 伐木机 | 地精 | 工匠/机械 | 死亡旋风：150/200/250 伤害并摧毁树木 | 800/1600/3200 | 55-60/110-120/220-240 | 地精、工匠 | [畅游星海](http://ackurdeeve.com/dota2chessheroes.html) |
| 痛苦女王 Queen of Pain | 女王 | 恶魔 | 刺客 | 痛苦尖叫：周围敌人 200/300/400 伤害（后期升为 5 费） | 550/1100/2200 | 55-60/110-120/220-240 | 恶魔、刺客 | [畅游星海](http://ackurdeeve.com/dota2chessheroes.html) |
| 精灵龙 Puck | 帕克 | 精灵 + 龙 | 法师 | 幻象法球：直线 150/200/250 伤害，CD 5/4/3 秒 | 450/900/1800 | 40-50/80-100/160-200 | 精灵、龙、法师 | [畅游星海](http://ackurdeeve.com/dota2chessheroes.html) |
| 巫医 Witch Doctor | 巫医/WD | 巨魔 | 术士 | 麻痹药剂：弹跳 5/7/9 次，每次 50/75/100 伤害并眩晕 1 秒 | — | — | 巨魔、术士 | [畅游星海](http://ackurdeeve.com/dota2chessheroes.html) |
| 树精卫士 Treant Protector | 大树 | 精灵 | 德鲁伊 | 自然庇护/活体护甲（前排坦克） | — | — | 精灵、德鲁伊 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 先知 Furion | 先知 | 精灵 | 德鲁伊 | 召唤树人（自然之力） | — | — | 精灵、德鲁伊、野兽 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 月之骑士 Luna | 露娜 | 精灵 | 骑士 | 月刃弹射 | — | — | 精灵、骑士 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 月之女祭司 Mirana | 白虎/POM | 精灵 | 猎人 | 月神之箭（眩晕） | — | — | 精灵、猎人 | [3loumao 攻略](https://game.3loumao.org/572781013) |
| 变体精灵 Morphling | 水人 | 元素 | 刺客 | 属性转换（敏捷/力量互换） | — | — | 元素、赌狗刺 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 混沌骑士 Chaos Knight | CK | 恶魔 | 骑士 | 混乱之箭（高伤害+眩晕） | — | — | 恶魔、骑士 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 鱼人夜行者 Slark | 小鱼人 | 娜迦 | 刺客 | 暗影之舞（隐身+敏捷偷取） | — | — | 娜迦、赌狗刺 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 鱼人守卫 Slardar | 大鱼人 | 娜迦 | 战士 | 深海重击/精华损伤（减甲） | — | — | 娜迦、战士、亡灵 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 神谕者 Oracle | 神谕 | 神 | 牧师 | 虚妄之诺（免伤/驱散） | — | — | 神、牧师 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 血魔 Bloodseeker | 血魔 | 兽人 | 萨满 | 嗜血渴望（攻速/真视） | — | — | 兽人、萨满 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 干扰者 Disruptor（部分版本 $2/$4） | 萨尔 | 兽人 | 萨满 | 静电风暴：范围 350/450/550，沉默+多波伤害 | — | — | 兽人、萨满 | [游民星空](https://gl.ali213.net/html/2019-3/315141_4.html) |

#### 4.6.3 $3 棋子（Rare，每英雄库存 25 张）

| 棋子 | 常用简称 | 种族 | 职业 | 核心技能（1★效果） | 适配体系 | 来源 |
|---|---|---|---|---|---|---|
| 幻影刺客 Phantom Assassin | PA | 精灵 | 刺客 | 窒息之刃 / 恩赐解脱（暴击） | 精灵刺客 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 树精卫士（部分版本 $3） | 大树 | 精灵 | 德鲁伊 | 活体护甲 | 精灵、德鲁伊 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 狼人 Lycan | 狼人/哈士奇 | 野兽 + 人类 | 战士 | 召唤狼（野兽羁绊+召唤物压制） | 野兽、战士 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 剧毒术士 Venomancer | 剧毒 | 野兽 + 虫 | 术士 | 毒液之球 / 瘟疫守卫（召唤物） | 野兽、虫、术士 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 全能骑士 Omniknight | 全能/OK | 人类 | 骑士 | 守护天使（无敌/魔免） | 人类、骑士 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 闪电幽魂 Razor | 电魂/剃刀 | 元素 | 法师 | 等离子场（AOE 伤害） | 元素、法师 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 风行者 Windranger | 风行/WR | 精灵 | 猎人 | 集中火力（攻速爆发） | 精灵、猎人 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 狙击手 Sniper | 火枪/矮人狙击手 | 矮人 | 猎人 | 瞄准（超远射程） | 矮人、猎人 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 莉娜 Lina | 火女 | 人类 | 法师 | 神灭斩（高伤单体） | 人类、法师 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 帕吉 Pudge | 屠夫 | 亡灵 | 战士 | 肉钩（拉人）+ 腐烂（AOE） | 亡灵、战士 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 沙王 Sand King | 沙王/SK | 虫 | 刺客/巫师 | 地震（AOE 控制）+ 掘地穿刺 | 虫、刺客 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 冥界亚龙 Viper | 毒龙 | 龙 | 刺客 | 毒性攻击（减攻速/魔抗） | 龙、刺客 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 拉比克 Rubick | 拉比克 | 神 | 巫师 | 窃取技能（大招） | 神、巫师 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 末日使者 Doom（部分版本 $3/$4） | 末日 | 恶魔 | 战士 | 末日（沉默+禁用技能） | 恶魔、战士 | [游民星空](https://gl.ali213.net/html/2019-3/315141_4.html) |
| 达兹尔 Dazzle | 戴泽/暗牧 | 巨魔 | 牧师 | 薄葬（防死亡）+ 暗影波（治疗/伤害） | 巨魔、牧师、术士 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 恐惧魔王 Terrorblade | TB | 恶魔 | 恶魔猎手 | 镜像（幻象）+ 灵魂榨取 | 恶魔、恶魔猎手 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 圣堂刺客 Templar Assassin | TA | 精灵 | 刺客 | 灵能陷阱 + 折光（护盾） | 精灵、刺客 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |

#### 4.6.4 $4 棋子（Mythic，每英雄库存 15 张）

| 棋子 | 常用简称 | 种族 | 职业 | 核心技能（1★效果） | 适配体系 | 来源 |
|---|---|---|---|---|---|---|
| 死灵法师 Necrophos | NEC/死亡骑士 | 亡灵 | 术士 | 死亡脉冲：对敌 100/150/200 伤害，对友同量治疗，CD 5 秒 | 亡灵、术士 | [游民星空](https://gl.ali213.net/html/2019-3/315141_4.html) |
| 龙骑士 Dragon Knight | 龙骑 | 龙 + 人类 | 骑士 | 真龙形态（远程+溅射） | 龙、骑士、人类 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 蛇发女妖 Medusa | 美杜莎 | 娜迦 | 猎人 | 石化凝视：盯人 2 秒石化 2/3/4 秒，受额外 30% 物理伤害，CD 20 秒 | 娜迦、猎人 | [游民星空](https://gl.ali213.net/html/2019-3/315141_4.html) |
| 巨魔战将 Troll Warlord | 巨魔 | 巨魔 | 战士 | 狂热（攻速）+ 旋风飞斧，6 巨魔时狂热扩散全军 | 巨魔、战士 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 末日使者 Doom | 末日 | 恶魔 | 战士 | 末日：目标无法使用技能/物品，满级 8 秒 | 恶魔、战士 | [游民星空](https://gl.ali213.net/html/2019-3/315141_4.html) |
| 海军上将 Kunkka | 船长/COCO | 人类 | 战士 | 幽灵船：撞击 1.4 秒晕眩 + 200/300/400 魔法伤害，友军减伤延后结算，CD 10 秒 | 人类、战士 | [游民星空](https://gl.ali213.net/html/2019-3/315141_4.html) |
| 干扰者 Disruptor | 萨尔 | 兽人 | 萨满 | 静电风暴：范围 350/450/550，8/12/16 波伤害并沉默，持续 3/4/5 秒 | 兽人、萨满 | [游民星空](https://gl.ali213.net/html/2019-3/315141_4.html) |
| 光之守卫 Keeper of the Light | 光法 | 人类 | 法师 | 查克拉魔法（回蓝）+ 冲击波（直线 AOE） | 人类、法师 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 炼金术士 Alchemist | 炼金 | 地精 + 食人魔 | 术士 | 化学狂暴（血量/攻速/移速提升） | 地精、食人魔、术士 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 育母蜘蛛 Broodmother | 蜘蛛 | 虫 | 猎人 | 孵化蜘蛛（大量召唤物） | 虫、猎人 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 噬魂鬼 Nyx Assassin | 小强 | 虫 | 刺客 | 尖刺外壳（反伤）+ 腐肉堆积 | 虫、刺客 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 独行德鲁伊 Lone Druid | 熊德 | 野兽 | 德鲁伊 | 召唤熊（强力召唤物，自带缠绕） | 野兽、德鲁伊 | [GamingScan](https://www.gamingscan.com/auto-chess-tier-list/) |
| 天涯墨客 Grimstroke | 墨客 | 恶魔 | 巫师 | 灵魂之缚（连接两敌，共享伤害） | 恶魔、巫师 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |

#### 4.6.5 $5 棋子（Legendary，每英雄库存 10 张，每局随机开放 7 种）

| 棋子 | 常用简称 | 种族 | 职业 | 核心技能（1★效果） | 适配体系 | 来源 |
|---|---|---|---|---|---|---|
| 谜团 Enigma | 谜团 | 元素 + 恶魔 | 术士 | 黑洞（大范围拉扯+控制）；SSR 版 15 金 | 元素、恶魔、术士 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 死亡先知 Death Prophet | DP | 亡灵 | 术士 | 驱使恶灵（大量恶灵 AOE） | 亡灵、术士 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 宙斯 Zeus | 宙斯 | 神 | 法师 | 雷云/静电场（全屏 AOE 真伤） | 神、法师 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 潮汐猎人 Tidehunter | 潮汐 | 娜迦 | 猎人 | 毁灭（大范围晕眩+减甲），「没有潮汐不配吃鸡」 | 娜迦、猎人 | [游民星空](https://gl.ali213.net/html/2019-3/315141_4.html) |
| 斯温 Sven | 斯温 | 恶魔 | 战士 | 神之力量（高额攻击力） | 恶魔、战士 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 风暴之灵 Gyrocopter | 飞机 | 矮人 | 机械 | 飞弹（全屏 AOE） | 矮人、机械 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 地精工程师 Techies | 地精工程师 | 地精 | 机械 | 引爆（地雷 AOE） | 地精、机械 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 小精灵 Io | 小精灵 | 精灵 | — | 无限库存、0.3% 独立概率、可作任意对的第三张 | 精灵（万能卡） | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 痛苦女王 QoP（后期） | 女王 | 恶魔 | 刺客 | 闪烁 + 痛苦尖叫（AOE） | 恶魔、刺客 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 哈斯卡 Huskar | 哈斯卡 | 巨魔 | 战士 | 灼热之矛（自残换攻速） | 巨魔、战士 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
|  Snapfire | 电炎绝手 | 地精 | 骑士 | 龙炎炮弹（AOE） | 地精、骑士 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 维萨吉 Visage | 维萨吉 | 龙 + 亡灵 | 猎人 | 召唤灵体（多个召唤物） | 龙、亡灵、猎人 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |

#### 4.6.6 SSR 彩蛋棋子（不占池，7 级后 1/100,000,000 概率）

| 棋子 | 价格 | 技能 | 强度说明 | 来源 |
|---|---|---|---|---|
| 死灵法师·腐化 Necrophos Corruption | $10 | 死神镰刀：9999 纯粹伤害即死（45 回合年兽 2 万血、50 回合肉山 4 万血除外） | 除年兽/肉山外秒杀一切 | [Namu wiki 脚注 5](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 混沌骑士·地狱火 Chaos Knight Hellfire | $15 | 幻想：召唤 3 个与本尊完全相同（无削弱）的分身 | 相当于 4 个 3★ 混沌骑士；分身不吃装备 | [Namu wiki 脚注 7](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 谜团 SSR（未上线） | $15 | 黑洞（AOE 拉扯+眩晕） | 技能破坏力最强 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |

> SSR 不可合成、无星级；源码条件 `if h:GetLevel() >= 7 and RandomInt(1,100000000) <= 1`（[Namu wiki 脚注 2](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)）。

---

## 第 5 章 共享卡池机制深度

### 5.1 8 人共享如何运作

| 机制 | 规则 | 来源 |
|---|---|---|
| 池子归属 | 所有玩家的棋子来自**同一个公共池**，每种棋子库存独立计算 | [Fandom: Chess pieces](https://dotaautochess.fandom.com/wiki/Chess_pieces)、[GameRes](https://www.gameres.com/forum/t/840407) |
| 抽卡方式 | 每人 5 个商店位，从池中各费档按等级概率抽取；买走即从池中扣除 | [Wikipedia](https://en.wikipedia.org/wiki/Dota_Auto_Chess) |
| 卖出返还 | 1★ 返 1 张、2★ 返 3 张、3★ 返 9 张 | [Fandom: Chess pieces](https://dotaautochess.fandom.com/wiki/Chess_pieces) |
| 死亡返还 | 玩家淘汰时其持有棋子全部按星级返还池 | [Fandom: Chess pieces](https://dotaautochess.fandom.com/wiki/Chess_pieces) |
| 德鲁伊例外 | 1/2/3★ 分别返 1/2/4 张 → 可通过合成「减少」池中德鲁伊总量，形成独家优势 | [Fandom: Chess pieces](https://dotaautochess.fandom.com/wiki/Chess_pieces) |
| Io 例外 | 库存无限、独立 0.3% 概率，不参与共享池 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 5 费子集 | 每局只开放 7 种 5 费英雄进池，且玩家可见 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |

### 5.2 「卡池被抽干」的实际影响

| 现象 | 数学解释 | 玩家体感 | 来源 |
|---|---|---|---|
| 刷不到关键卡 | 该棋子库存被其他 7 人买走/持有 | 「不是运气差，是有人跟我抢」 | [GameRes](https://www.gameres.com/forum/t/840407) |
| 5 费 3★ 几乎不可能 | 10 张库存要吃 9 张，只要 1 个对手拿 1 张就断供 | 高费三星是「独家专利」 | [BUFF](https://buff.163.com/news/6240) |
| 热门阵容内卷 | 8 人同抢 1 费棋子（45 张看起来多，但 3★ 要 9 张 × 多人） | 后期热门 1 费也断货 | [Fandom: Chess pieces](https://dotaautochess.fandom.com/wiki/Chess_pieces) |
| 冷门阵容捡漏 | 无人抢的棋子库存充足，2★ 便宜、3★ 可期 | 「反 meta 囤货」是有效策略 | [GameRes](https://www.gameres.com/forum/t/840407) |
| 卖回池的时机 | 玩家淘汰后大量棋子回池，可能突然刷出此前绝迹的卡 | 后期「捡尸」翻盘窗口 | [Fandom: Chess pieces](https://dotaautochess.fandom.com/wiki/Chess_pieces) |

### 5.3 如何读对手阵容判断自己该转什么

GameRes 的核心论断：共享卡池让「卡池层面的智力对抗」贯穿**整局**，而非像自建卡池只在选卡组时发生一次（[GameRes](https://www.gameres.com/forum/t/840407)）。

| 读取信号 | 判断 | 应对 | 来源 |
|---|---|---|---|
| 某英雄连续多回合出现在对手场上/备战席 | 对手在囤该棋子冲 3★ | 若你也依赖它 → 尽早抢或转；若不依赖 → 趁机囤它的「搭配卡」 | [GameRes](https://www.gameres.com/forum/t/840407) |
| 对手场上羁绊图标成型（如 6 刺客/4 兽人） | 对手阵容主轴已定 | 选克制羁绊（如高闪避克平 A、法师克骑士） | [Namu wiki 阵容克制](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 你 D 某卡连续 20+ 金不出 | 池被抽干 | 立刻止损转型，或改追其「平替棋子」 | [Fandom: Chess pieces](https://dotaautochess.fandom.com/wiki/Chess_pieces) |
| 对手血量骤降但金币暴涨 | 卖血连败攒经济 | 提防其后期一波 all in，提前抢他没有的关键卡 | [九游](https://www.9game.cn/news/2801555.html) |
| 剩余对手数量减少 | 淘汰者棋子回池 | 适当留钱，等回池窗口找绝版卡 | [Fandom: Chess pieces](https://dotaautochess.fandom.com/wiki/Chess_pieces) |

### 5.4 共享池 vs 其他卡池类型（GameRes 分析）

| 卡池类型 | 代表游戏 | 对抗发生的时间点 | 对新手的门槛 | 来源 |
|---|---|---|---|---|
| 共享卡池 | 麻将、扑克、Dota 自走棋 | **整局持续**，每回合都在抢 | 低（无需预先集卡） | [GameRes](https://www.gameres.com/forum/t/840407) |
| 自建卡池 | 炉石、游戏王、Eternal | 组卡/选卡组时一次性 | 高（需收集升级） | [GameRes](https://www.gameres.com/forum/t/840407) |
| 可选卡池 | 战就战、战争艺术：赤潮 | 规则限制下的选择 | 中 | [GameRes](https://www.gameres.com/forum/t/840407) |

GameRes 明确指出：自建卡池「一副好牌组对胜率影响极大，新手因卡牌少而放弃」，而共享池走的是某种程度上的「绝对公平」，有利于新鲜血液持续补充和长线经营（[GameRes](https://www.gameres.com/forum/t/840407)）。

### 5.5 共享卡池库存数学（把「抽干」变成可计算的量）

#### 5.5.1 每种棋子的总供给 vs 3★ 需求

| 费用 | 单种库存 | 单种棋子数（近似） | 该费总库存 | 3★ 需求 | 3★/单种库存 | 8 人全做 3★ 的供给上限 | 来源 |
|---|---|---|---|---|---|---|---|
| $1 | 45 | ≈15 种 | ≈675 | 9 | 20% | 45/9 = 5 人可同时做 3★ | [Fandom](https://dotaautochess.fandom.com/wiki/Chess_pieces)、[Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| $2 | 30 | ≈16 种 | ≈480 | 9 | 30% | 3 人 | 同上 |
| $3 | 25 | ≈17 种 | ≈425 | 9 | 36% | 2 人 | 同上 |
| $4 | 15 | ≈13 种 | ≈195 | 9 | 60% | 1 人 | 同上 |
| $5 | 10（每局仅 7 种进池） | 7 种 | 70 | 9 | **90%** | 1 人且需 90% 库存 | 同上 |

> 这张表说明：**低费棋子可以多人同时追 3★，高费棋子天然是「独家游戏」**。$1 有 45 张，理论上 5 个玩家各吃 9 张仍够；但 $5 只有 10 张，2 个玩家同时想要就必然有人失败（[Fandom](https://dotaautochess.fandom.com/wiki/Chess_pieces)）。

#### 5.5.2 「卡池被抽干」的三种量化场景

| 场景 | 数学 | 玩家应对 | 来源 |
|---|---|---|---|
| 场景 A：你差 1 张升 3★，对手持有 2 张 | 你需 1 张，对手只要不卖就断供 | 要么等对手出局（死亡返还 9 张），要么转型 | [Fandom](https://dotaautochess.fandom.com/wiki/Chess_pieces) |
| 场景 B：8 人都在抢同一 $1 核心 | 45 张 / 8 人 ≈ 5.6 张/人，远不够 9 张 | 提前囤、卡 8 人口 all in，或转冷门 | 同上 |
| 场景 C：5 费池每局只开 7 种 | 10 张 × 7 种 = 70 张分布在 8 人 | 9 级 3% 概率下，找特定 5 费 ≈ 33 次刷新才见 1 张 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |

#### 5.5.3 抽卡概率的期望值推导

以 9 级找 5 费（3% 概率）为例：

| 指标 | 计算 | 结果 | 来源 |
|---|---|---|---|
| 单次商店出 5 费的概率 | 3%（每格） | 5 格全无 5 费 = 0.97^5 = 85.9% | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 单次刷新至少 1 张 5 费 | 1 - 0.97^5 | **14.1%** | 同上 |
| 抽出指定 1 种 5 费（7 种开放） | 14.1% / 7 | ≈2.0% 每次刷新 | 同上 |
| 约需刷新次数见 1 张指定 5 费 | 1 / 2.0% | ≈50 次（100 金） | 同上 |
| 3★ 指定 5 费（9 张） | 50 × 9 | ≈450 次刷新（900 金，不可能） | 同上 |

> 结论：5 费 3★ 在数学上「必须靠独家 + 早期囤积 + 池子回流」，而非靠后期硬 D（[Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)）。

#### 5.5.4 卖回池的时机数学

| 事件 | 返还张数 | 对池的影响 | 来源 |
|---|---|---|---|
| 卖 1★ $1 | 1 张 | 池 +1（约 0.15% 供给） | [Fandom](https://dotaautochess.fandom.com/wiki/Chess_pieces) |
| 卖 2★ $1 | 3 张 | 池 +3 | 同上 |
| 卖 3★ $1 | 9 张 | 池 +9（20% 供给瞬间回流） | 同上 |
| 玩家淘汰（持有 10 个棋子） | 各按星级返还 | 一次性大量回池，可能刷出绝迹卡 | 同上 |
| 德鲁伊 3★ | 仅返 4 张 | 池中德鲁伊永久少 5 张，形成「独家囤积」 | 同上 |
来源：[Fandom: Chess pieces](https://dotaautochess.fandom.com/wiki/Chess_pieces)。

---

## 第 6 章 升星系统

### 6.1 3 合 1 基础规则

| 规则 | 内容 | 来源 |
|---|---|---|
| 合成 | 3 个同名同星 → 1 个高一星 | [Fandom: Chess pieces](https://dotaautochess.fandom.com/wiki/Chess_pieces) |
| 上限 | 3★（绝大多数棋子） | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 自动合成 | 3 个同样棋子同时在场自动合成 +1★ | [BUFF](https://buff.163.com/news/6240) |
| 德鲁伊特例 | 2 德鲁伊 → 2 个同名 1★ 可合 2★；4 德鲁伊 → 2 个同名 2★ 可合 3★ | [Fandom: Chess pieces](https://dotaautochess.fandom.com/wiki/Chess_pieces)、[Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 恶魔猎手特例 | 6 恶魔猎手也被纳近代价判定（1 敌法即可让敌方恶魔失效） | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |

### 6.2 每星属性倍率

| 口径 | 1★ | 2★ | 3★ | 来源 |
|---|---|---|---|---|
| 社区通说（血量/伤害） | 100% | 约 **200%** | 约 **400%** | [Blackally](https://www.blackally.net/dota-underlords-review-auto-chess-is-here-to-stay/)、[竞品手册原稿](https://dotaautochess.fandom.com/wiki/Chess_pieces) |
| 单位等级（决定卖价与对玩家伤害） | 基础费用 | 基础费用 +2 | 基础费用 +4（德鲁伊类 +3） | [Fandom: Unit Level](https://dotaautochess.fandom.com/wiki/Unit_Level?oldid=1831) |
| 伤害（简化后） | 星级直接等于伤害，4/5 费 +1 | — | — | [Auto Chess Origin 日 Wiki](https://wikiwiki.jp/autochessmb/%E3%83%80%E3%83%A1%E3%83%BC%E3%82%B8%E8%A8%88%E7%AE%97%E5%BC%8F) |
| 玩家伤害（早期公式） | 1 + floor(单位等级/3) | 同公式 | 同公式 | [Fandom: Unit Level](https://dotaautochess.fandom.com/wiki/Unit_Level?oldid=1831) |

> 说明：Dota 自走棋的升星倍率不像 TFT 那样有官方统一 ×1.8 公式；社区常以「2★≈2 倍、3★≈4 倍」概括（[Blackally](https://www.blackally.net/dota-underlords-review-auto-chess-is-here-to-stay/)），具体技能/血量因英雄而异。

### 6.3 三星的难度与收益

| 费用 | 3★ 所需张数 | 占单种库存 | 平均金币成本 | 难度评价 | 来源 |
|---|---|---|---|---|---|
| $1 | 9 | 20% | 约 27 金（含刷新损耗） | 前期可追，是「稳血+锁血」核心 | [BUFF](https://buff.163.com/news/6240)、[九游](https://www.9game.cn/daota/2802607.html) |
| $2 | 9 | 30% | 更高 | 中期主力三星 | [Fandom: Chess pieces](https://dotaautochess.fandom.com/wiki/Chess_pieces) |
| $3 | 9 | 36% | 高 | 需要阵容以它为核心 | 同上 |
| $4 | 9 | 60% | 很高 | 必须独家或近似独家 | 同上 |
| $5 | 9 | **90%** | 极高 | 全池 10 张要吃 9 张，「截胡」致命 | [BUFF](https://buff.163.com/news/6240) |

**收益侧**：
- 3★ 的单位等级 = 基础费用 +4，对玩家造成的战败伤害显著高于 1★（[Fandom: Unit Level](https://dotaautochess.fandom.com/wiki/Unit_Level?oldid=1831)）。
- 关键坦克 3★ 因高血量+羁绊护盾，几乎「不死」；关键输出 3★ 可单人融化后期野怪（如 3★ 影刺 + 9 刺客可秒 50 回合肉山，[Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)）。
- 升星是「前期投入、全期受益」的确定性成长，与「赌 5 费」形成风险对冲（[九游](https://www.9game.cn/news/2770764.html)）。

### 6.4 升星的玩家心理学

| 心理机制 | 表现 | 来源 |
|---|---|---|
| 进度具体化 | 「3 缺 1 升 2★、9 缺 1 升 3★」让玩家随时能数清差几张 | [九游](https://www.9game.cn/news/2770764.html) |
| 收集冲动 | 3★ 是一个有明确终点的目标，比模糊的「变强」更有驱动力 | [GameRes](https://www.gameres.com/forum/t/840407) |
| 截胡焦虑 | 共享池让「差一张」可能被对手抢走，制造紧张感 | [GameRes](https://www.gameres.com/forum/t/840407) |
| 沉没成本 | 已投入 6 张 1★ 时会不计代价追第 7–9 张 | 由 3 合 1 规则直接推导 |

---

## 第 7 章 羁绊系统完整表

### 7.0 羁绊总规则（先读这一节）

| 规则 | 内容 | 来源 |
|---|---|---|
| 双轴结构 | 每个棋子同时有「种族」与「职业」两个标签，凑齐同标签的**不同棋子**数量激活效果 | [Fandom: Chess pieces](https://dotaautochess.fandom.com/wiki/Chess_pieces) |
| 同名只算一个 | 两个斧王只算 1 个兽人/战士 | [GRYOnline](https://www.gry-online.pl/poradniki/dota-auto-chess/synergie/z1186aa)、[gamepressure](https://www.gamepressure.com/dota-auto-chess/synergies/z0bd4f) |
| 多档叠加 | 不同数量档的效果**叠加**（如 6 战士 = 3 档 + 6 档之和），但每档只触发一次 | [微信小黑盒文](http://mp.weixin.qq.com/s?__biz=MzU2NjQ4MDUxMg==&mid=2247490053&idx=2&sn=02022bf55d0d9a2f49de5fe66ae2fefa) |
| 线性 vs 非线性 | 生命/回复/攻击/攻速/射程/护甲是线性叠加；魔抗/闪避/概率是独立计算（乘算），层数越多边际收益越低 | [九游羁绊汇总](https://www.9game.cn/news/2882017.html) |
| 职业优先 | 职业羁绊通常比种族羁绊更重要（英文攻略共识） | [gamepressure](https://www.gamepressure.com/dota-auto-chess/synergies/z0bd4f) |
| 垂直 vs 水平 | 垂直=单一羁绊堆满（9 刺客/9 战士），奖励集中稀有；水平=多个羁绊各开低档（3 战 +3 猎 +2 兽），过渡平滑但上限低 | [GameRes](https://www.gameres.com/forum/t/840407) |
| 档位跨度 | 从 1 人档（恶魔/牧师/萨特）到 9 人档（战士/法师/刺客/精灵/猎人）都有 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |

> **口径说明**：本章并列两套快照。
> **A 表＝上线期（2019 上半年）中文社区口径**：来自 [九游](https://www.9game.cn/news/2882017.html)、[新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html)、[golink](https://www.golink.cn/news/p93199/)、[微信小黑盒文](http://mp.weixin.qq.com/s?__biz=MzU2NjQ4MDUxMg==&mid=2247490053&idx=2&sn=02022bf55d0d9a2f49de5fe66ae2fefa)。
> **B 表＝后期（2019 下–2020）Namu wiki 口径**：来自 [Namu wiki / 영웅](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)，大量效果由游戏源码/拆包验证，含未标在 tooltip 的独立概率说明。
> 两者数值不同正是「本作频繁平衡、数值随版本漂移」的直接证据，读者按自己参考的版本取值。

### 7.1 种族羁绊 A 表（上线期中文社区口径）

| 种族 | 人数档 | 效果（档内） | 累计实际效果 | 来源 |
|---|---|---|---|---|
| 战士*(见职业表)* | — | — | — | — |
| 兽人 | 2 / 4 | 友方兽人最大生命 +250 / +350 | 2 兽 +250；4 兽 +600 | [九游](https://www.9game.cn/news/2882017.html) |
| 巨魔 | 2 / 4 | 友方巨魔攻速 +35 / 所有友军攻速 +30 | 2 巨魔 +35；4 巨魔 +65，全军 +30 | [九游](https://www.9game.cn/news/2882017.html) |
| 精灵 | 2 / 4 / 6 | 友方精灵闪避 +20% / +25% / +30% | 按档叠加（非线性独立计算） | [新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html) |
| 地精 | 3 / 6 | 随机友军 +15 护甲、生命回复 +10 / 所有友方地精同效果 | 6 档与 3 档**不叠加**（同效果覆盖） | [九游](https://www.9game.cn/news/2882017.html) |
| 龙 | 3 | 所有友方龙开局满魔（100 法力） | 开局直接放技能 | [新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html) |
| 亡灵 | 2 / 4 | 所有敌军护甲 -5 / -7 | 2 亡灵 -5；4 亡灵 -12 | [九游](https://www.9game.cn/news/2882017.html) |
| 野兽 | 2 / 4 / 6 | 所有友军攻击力 +10% / +15% / +20% | 2 兽 +10%；4 兽 +25%；6 兽 +45% | [九游](https://www.9game.cn/news/2882017.html) |
| 元素 | 2 | 所有元素魔抗 +30 | 单一档 | [新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html) |
| 恶魔 | 1 | 场上仅 1 种恶魔时，该恶魔攻击 +50% 纯粹伤害 | 多种恶魔并存则失效 | [新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html) |
| 娜迦 | 2 / 4 | 全军魔抗 +30 / +60 | 非线性独立计算 | [新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html) |
| 人类 | 2 / 4 / 6 | 人类普攻 20% 概率缴械 3 秒 / 25% / 30% | 非线性独立计算 | [新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html) |
| 食人魔 | 2 | 食人魔血量 +10% | 单一档（部分资料未列） | [新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html) |
| 矮人 | 1 | 攻击距离 +300 | 单一档 | [新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html) |
| 神 | 2 | 神族羁绊（天界战神马尔斯、众神之王宙斯） | 上线期资料多只列存在，效果见 B 表 | [微信小黑盒文](http://mp.weixin.qq.com/s?__biz=MzU2NjQ4MDUxMg==&mid=2247490053&idx=2&sn=02022bf55d0d9a2f49de5fe66ae2fefa) |
| 萨特 | 1 | 退环境种族，效果见 B 表 | — | [微信小黑盒文](http://mp.weixin.qq.com/s?__biz=MzU2NjQ4MDUxMg==&mid=2247490053&idx=2&sn=02022bf55d0d9a2f49de5fe66ae2fefa) |

### 7.2 种族羁绊 B 表（Namu wiki 后期口径，含源码级说明）

| 种族 | 英文名 | 人数档 | 效果 | 关键细节/来源 |
|---|---|---|---|---|
| 虫 | Aqir | 2 / 4 | 友军死亡时，若场上有同种类棋子则随机召唤一只虫族单位；2 档召唤等级 = 触发者等级或 +1，4 档 = 等级或 +1/+2 | 召唤池：蜘蛛女王/毒液术士/沙王/小强；同名不同星算同种 [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 野兽 | Beast | 2 / 4 / 6 | 全军（含召唤物）攻击力 +15% / +25% / +40% | 线性叠加；6 档需巫师羁绊 [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 恶魔 | Demon | 1 | 场上只有 1 种恶魔时，其攻击附加相当于 50% 攻击力的**纯粹伤害** | 额外伤害视为一次额外打击，可回 2 次魔，但不触发吸血；同种多只有效、异种并存失效 [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 矮人 | Dwarf | 1 / 2 | 矮人 / 全军攻击距离 +300，并优先攻击射程内低血量单位 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 龙 | Dragon | 3 / 5 | 3 龙：所有友方龙开局 100 魔；5 龙：所有未获得职业羁绊加成的友军开局 100 魔 | 龙族自身即使有职业羁绊仍算满足 3 档 [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 元素 | Element | 2 / 4 | 近战攻击友方元素的敌人 30% 概率被石化 3 秒 / 攻击任意友军 30% 概率石化 4 秒 | 4 档只扩大适用范围，概率不变 [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 精灵 | Elf | 3 / 6 / 9 | 友方精灵 +20% 闪避 / 全军 +20% / 全军 +45% | 乘算：精灵自身累计 20%/36%/64.8% [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 地精 | Goblin | 3 / 6 | 随机 1 名友军 / 所有友方地精 +15 护甲、+20 生命回复/秒 | 6 档效果与 3 档**相同且不叠加**，只是对象变全部地精 [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 神 | God | 2 / 4 | 对未触发其他种族羁绊的友军，技能冷却 -50% / -50%（乘算累计 -75%） | 只作用于「其他种族羁绊未激活」的单位 [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 人类 | Human | 2 / 4 / 6 | 人类普攻 20% 概率沉默目标 3 秒 / 4 秒 / 全军普攻 20% 概率沉默 3 秒 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 娜迦 | Naga | 2 / 4 | 全军魔抗 +35% / +45% | 乘算：4 档实际承伤 = 100%×0.65×0.55 = 35.75%，即魔抗 64.25% [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 食人魔 | Ogre | 2 | 友方近战单位死亡时，所有食人魔最大生命 +25%、攻击力 +25%，最多叠 8 层 | 后期重做后成为强力大核 [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 兽人 | Orc | 2 / 4 / 6 | 全军 HP +100 / +200 / 全军获得「信使已损失血量 ×7」的额外生命 | 6 档需巫师羁绊；把「卖血」转化为后期战力 [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 萨特 | Satyr | 1 | 萨特在备战席时全席隐身；在战场上时全军开战前隐身 | 已退环境单位 [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 巨魔 | Troll | 2 / 4 / 6 | 2：巨魔攻速 +35；4：巨魔 +65、其余友军 +30；6：最高星巨魔战将的「狂热」效果扩散全军 | 乘算与线性混合 [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 亡灵 | Undead | 2 / 4 / 6 | 所有敌军护甲 -4 / -4 / -6（线性叠加，累计 -4/-8/-14） | 中文社区上线期口径为 -5/-7（累计 -5/-12），见 A 表 [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |

### 7.3 职业羁绊 A 表（上线期中文社区口径）

| 职业 | 人数档 | 效果（档内） | 累计实际效果 | 来源 |
|---|---|---|---|---|
| 战士 | 3 / 6 / 9 | 友方战士护甲 +7 / +8 / +9 | 3 战 +7；6 战 +15；9 战 +24 | [九游](https://www.9game.cn/news/2882017.html) |
| 法师 | 3 / 6 | 所有敌军魔抗 -30 / -50（或 -60） | 非线性独立计算，3 法约等于 40% 法伤加成 | [golink](https://www.golink.cn/news/p93199/)、[新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html) |
| 猎人 | 3 / 6 | 友方猎人攻击 +25% / +35% | 或「+30 固定攻击，30% 必中」的另一版本口径 | [新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html)、[九游手游](https://www.9game.cn/news/3052445.html) |
| 刺客 | 3 / 6 | 10% 概率 4 倍暴击 / 20% 概率 4 倍暴击 | 多档概率独立计算 | [新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html) |
| 术士 | 3 / 6 | 全军攻击吸血 +20% / +30% | 累计 20% / 50% | [九游](https://www.9game.cn/news/2882017.html) |
| 骑士 | 2 / 4 / 6 | 友方骑士 25% / 35% / 45% 时间被减伤护盾庇护 | 护盾可叠加 | [新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html) |
| 德鲁伊 | 2 / 4 | 2 个同名 1★ 德鲁伊可升 2★ / 2 个同名 2★ 可升 3★ | 极大降低升星门槛 | [Fandom: Chess pieces](https://dotaautochess.fandom.com/wiki/Chess_pieces) |
| 萨满 | 2 | 开战时随机 1 名敌人变青蛙 6 秒 | 单一档 | [新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html) |
| 工匠 | 2 / 4 | 友方工匠生命回复 +15 / +25 | 累计 +15 / +40 | [九游](https://www.9game.cn/news/2882017.html) |
| 恶魔猎手 | 1 | 使敌方恶魔羁绊失效 | 敌法 1 个即可 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 牧师 | — | 上线期中文资料未列（后期加入，见 B 表） | — | [微信小黑盒文](http://mp.weixin.qq.com/s?__biz=MzU2NjQ4MDUxMg==&mid=2247490053&idx=2&sn=02022bf55d0d9a2f49de5fe66ae2fefa) |

### 7.4 职业羁绊 B 表（Namu wiki 后期口径，含全部 13 职业）

| 职业 | 英文名 | 人数档 | 效果 | 关键细节/来源 |
|---|---|---|---|---|
| 刺客 | Assassin | 3 / 6 / 9 | 15% 概率造成 3 倍 / 5 倍 / 7 倍伤害 | 6 档总暴击率 27.75%、9 档 38.59%；平均普攻伤害分别 +30%/+85.5%/+162.675%；刺客开战晚 0.75 秒起跳后排 [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 恶魔猎手 | Demon Hunter | 1 / 2 | 1：敌方恶魔效果失效；2：己方恶魔效果永不失效 | 即使己方有多种恶魔或敌方有敌法也保效 [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 德鲁伊 | Druid | 2 / 4 | 2 个同名 1★ 可升 2★ / 2 个同名 2★ 可升 3★ | 德鲁伊必须在**棋盘上**，且需在棋盘上移动一次触发合成 [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 猎人 | Hunter | 3 / 6 / 9 | 攻击力 +25 且 40% 必中 / +35 且 60% 必中 / +55 且 100% 必中 | 6 档必中率乘算 = 76%；9 档无视闪避 [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 骑士 | Knight | 2 / 4 / 6 | 骑士 35% / 25% / 全军 25% 概率获得 3 秒护盾 | 每层护盾 +67 护甲、+67% 魔抗（护甲加算、魔抗乘算）；任一盾概率 35%/51.25%/63.44% [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 法师 | Mage | 3 / 6 / 9 | 敌军魔抗 -33% / -33% / -45% | 乘算：6 档实际 -76.89%（承伤 176.89%）、9 档 -156.49%；9 档需巫师羁绊 [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 机械 | Mech | 3 / 6 | 主场战斗存活 1 个机械 → 触发 1 次「绝妙发明」/ 升级为「黄金绝妙发明」 | 6 档需巫师羁绊 [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 牧师 | Priest | 1 / 2 | 战败时信使受伤 -20% / 受伤 >8 时随机获得供品 | 直接改写「失败扣血」这一时间轴压力 [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 萨满 | Shaman | 2 / 4 | 开战随机 1 敌变无害动物 6 秒 / 杀死你萨满的敌人被变成同价同星随机单位 | 4 档需巫师羁绊 [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 术士 | Warlock | 2 / 4 / 6 | 全军吸血 + 法术吸血 +15% / +15% / +30% | 线性累计 +15%/+30%/+60%；吸血按「所有伤害减免与格挡之后」的实际伤害计算，是自制机制 [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)、[Fandom: Warlocks](https://dotaautochess.fandom.com/wiki/Warlocks?diff=prev&oldid=2043) |
| 战士 | Warrior | 3 / 6 / 9 | 友方战士护甲 +6 / +6 / +11（线性累计 +6/+12/+23） | 中文上线期口径为 +7/+8/+9（累计 +7/+15/+24） [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 巫师 | Wizard | 2 | 需要 4 个以上棋子的种族/职业羁绊，激活门槛 -1 | 使 6 机械/6 兽人/4 萨满/6 野兽等成为可能，对所有种族/职业羁绊生效 [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 工匠*(已并入地精)* | Mechanic | 2 / 4 | 上线期独立职业：工匠生命回复 +15 / +25 | 后期版本归入地精/机械体系 [九游](https://www.9game.cn/news/2882017.html) |

### 7.5 羁绊断点设计的数学与心理

| 断点形态 | 例子 | 设计作用 | 来源 |
|---|---|---|---|
| 1 人档 | 恶魔、牧师、矮人、萨特 | 「单挂就有收益」，鼓励杂糅与早期试阵容 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 2 人档 | 兽人、亡灵、巨魔、娜迦、骑士、萨满、术士 | 早期最容易成型的「小档」，让用户第一局就有正反馈 | [九游](https://www.9game.cn/news/2882017.html) |
| 3 人档 | 战士、法师、猎人、刺客、术士、龙、地精 | 主力阵容轴，3 档是「能用」的门槛 | [新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html) |
| 4 人档 | 兽人、亡灵、巨魔、娜迦、人类、野兽、德鲁伊、骑士 | 中级成型点，常与 3 人职业档组合 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 6 人档 | 战士、法师、猎人、刺客、术士、骑士、精灵、地精、野兽、巨魔、人类 | 阵容质变点，玩家在这里决定「是否 all in」 | [九游](https://www.9game.cn/news/2882017.html) |
| 9 人档 | 战士、法师、猎人、刺客、精灵 | 极限垂直羁绊，稀有且强，常需巫师羁绊降门槛 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |

**「差一个」心理**：长阶梯（3/6/9）制造持续的小目标；最后一个羁绊激活时的质变感极强。如 6 刺客把平均普攻伤害推高 85.5%、9 刺客推高 162.675%（[Namu wiki 脚注 24](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)）。

### 7.6 羁绊克制关系（社区共识）

| 强势阵容 | 克制它 | 被它克制 | 来源 |
|---|---|---|---|
| 骑士（高护甲+魔抗盾） | 法师（大量削魔抗）、亡灵（减甲） | 平 A 物理流、刺客 | [17173 伤害类型](https://news.17173.com/z/zzq/content/07092019/113545554.shtml)、[Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 战士（高护甲） | 法师、亡灵 | 刺客、猎人 | [17173](https://news.17173.com/z/zzq/content/07092019/113545554.shtml) |
| 法师（AOE 爆发） | 6 地精（回血顶住技能）、高血量阵容 | 骑士、战士（成型前） | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 精灵（高闪避） | 猎人（必中/无视闪避）、法师（技能必中） | 战士、骑士等平 A 流 | [Namu wiki 脚注 41](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 刺客（切后排+暴击） | 6 战士/6 骑士/6 地精的坦度、刃甲反伤、前排保护后排站位 | 法师、猎人等脆皮后排 | [新浪问答](https://yyk.iask.sina.com.cn/q/86RJjsUxlxKR.html) |
| 地精（回血+护甲） | 法师（技能伤害压过回血） | 物理持续输出 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |

### 7.7 逐羁绊深度拆解（种族，A/B 表逐档对照）

> 本节把 7.1/7.2 的每一档「拆开讲」：为什么这样设计、玩家怎么用、数值在什么版本发生了什么变化。所有数字仍可在 7.1/7.2 的对应来源中查到。

#### 7.7.1 兽人（Orc）——最朴素的「堆血」羁绊

| 版本 | 2 人档 | 4 人档 | 6 人档 | 解读 |
|---|---|---|---|---|
| A 表（上线期） | 兽人 +250 血 | 兽人 +350 血（累计 +600） | 无 | 只加自己，纯粹的「肉度」 |
| B 表（后期） | 全军 +100 血 | 全军 +200 血 | 全军获得「信使已损失血量 ×7」的额外生命 | 从「只加自己」变为「全军共享」，6 档把「卖血」变成战力，是设计上的大跨越 |
来源：[九游](https://www.9game.cn/news/2882017.html)、[Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)。

#### 7.7.2 巨魔（Troll）——攻速的线性与扩散

| 版本 | 2 人档 | 4 人档 | 6 人档 | 解读 |
|---|---|---|---|---|
| A 表 | 巨魔 +35 攻速 | 巨魔 +65 攻速、全军 +30 攻速（累计） | 无 | 2 档只给自己，4 档外溢全军 |
| B 表 | 巨魔 +35 攻速 | 巨魔 +65、其余 +30 | 最高星巨魔战将的狂热扩散全军 | 6 档把「单核 buff」变「全队 buff」，配合刺客暴击收益极高 |
来源：[九游](https://www.9game.cn/news/2882017.html)、[Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)。

#### 7.7.3 亡灵（Undead）——减甲的线性叠加

| 版本 | 2 人档 | 4 人档 | 6 人档 | 解读 |
|---|---|---|---|---|
| A 表 | 敌军护甲 -5 | 敌军护甲 -7（累计 -12） | 无 | 减甲是线性，配合物理流收益极高 |
| B 表 | 敌军护甲 -4 | 敌军护甲 -4（累计 -8） | 敌军护甲 -6（累计 -14） | 数值微调但档位增加；注意负护甲的边际收益递减（详见 11.3） |
来源：[九游](https://www.9game.cn/news/2882017.html)、[Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)。

#### 7.7.4 精灵（Elf）——闪避的乘算陷阱

| 版本 | 3 人档 | 6 人档 | 9 人档 | 解读 |
|---|---|---|---|---|
| A 表 | 精灵 +20% 闪避 | +25% | +30% | 早期只给精灵自己 |
| B 表 | 精灵 +20% | 全军 +20%（精灵累计 36%） | 全军 +45%（精灵累计 64.8%） | 6/9 档外溢全军但用乘算：1-(0.8×0.8)=36%，1-(0.8×0.8×0.8)=48.8%，精灵自身另有 20% → 64.8% |
| 反制 | 猎人 6 档 76% 必中、9 档 100% 必中；法师技能必中 | — | — | 高闪避流被必中流克制，形成剪刀石头布 |
来源：[新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html)、[Namu wiki 脚注 17/41](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)。

#### 7.7.5 龙（Dragon）——开局满魔的质变

| 版本 | 3 人档 | 5 人档 | 解读 |
|---|---|---|---|
| A 表 | 龙开局满魔（100 魔） | 无 | 直接开大，是前期最强的「先手」羁绊之一 |
| B 表 | 龙开局 100 魔 | 未获职业羁绊加成的友军也开局 100 魔 | 5 档把「龙专属」变成「全队普惠」，但条件苛刻（不能有职业羁绊），用于混搭阵容 |
来源：[新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html)、[Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)。

#### 7.7.6 恶魔（Demon）——「唯一性」的反向设计

| 版本 | 1 人档 | 解读 |
|---|---|---|
| A 表 | 单一恶魔在场时攻击 +50% | 强制玩家「只带一个恶魔」 |
| B 表 | 单一恶魔种类在场时攻击附 50% 攻击力的纯粹伤害 | 同种多只有效、异种并存失效；纯粹伤害无视甲魔抗但可回 2 次魔、不吸血 |
| 反制 | 敌法师 1 个即可让敌方恶魔失效；恶魔猎手 2 档让己方恶魔永不失效 | 形成「恶魔 vs 敌法 vs 恶魔猎手」的三角博弈 |
来源：[新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html)、[Namu wiki 脚注 14/26](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)。

#### 7.7.7 神（God）——条件型冷却缩减

| 版本 | 档位 | 效果 | 解读 |
|---|---|---|---|
| A 表 | 存在但未给数值 | 马尔斯、宙斯 | 上线期资料不全 |
| 畅游星海版 | 1/2/3 神 | 全军技能 CD -30%/-40%/-50%（条件：场上无其他种族羁绊触发） | 条件苛刻，走「纯神单挂」流派 |
| B 表 | 2/4 神 | 未触发其他种族羁绊的友军 CD -50%，乘算累计 -75% | 大幅强化，4 神成为后期法系核心 |
来源：[微信小黑盒文](http://mp.weixin.qq.com/s?__biz=MzU2NjQ4MDUxMg==&mid=2247490053&idx=2&sn=02022bf55d0d9a2f49de5fe66ae2fefa)、[畅游星海](http://ackurdeeve.com/dota2chessheroes.html)、[Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)。

#### 7.7.8 地精/工匠（Goblin/Mechanic）——回血坦与「不叠加」陷阱

| 版本 | 3/2 人档 | 6/4 人档 | 解读 |
|---|---|---|---|
| A 表地精 | 随机友军 +15 甲、回血 +10 | 所有地精同效果（不叠加） | 6 档只换对象不增强，是常见误解点 |
| A 表工匠 | 工匠回血 +15 | 工匠回血 +25（累计 +40） | 独立职业，后期并入地精/机械体系 |
| B 表地精 | 随机友军 +15 甲、回血 +20/秒 | 所有地精同效果（不叠加） | 回血从 10 提到 20，6 地精成为「永动机」前排 |
来源：[九游](https://www.9game.cn/news/2882017.html)、[Namu wiki 脚注 18](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)。

#### 7.7.9 人类（Human）——沉默与「人类法」套路

| 版本 | 2 人档 | 4 人档 | 6 人档 | 解读 |
|---|---|---|---|---|
| A 表 | 20% 概率缴械 3 秒 | 25% | 30% | 缴械=禁用普攻，克制平 A 流 |
| B 表 | 20% 概率沉默 3 秒 | 20% 概率沉默 4 秒 | 全军普攻 20% 概率沉默 3 秒 | 沉默=禁用技能，克制法系；「4 人类常用于 6 法/战士法，让人类平 A 对方关键控制」 |
来源：[新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html)、[微信小黑盒文](http://mp.weixin.qq.com/s?__biz=MzU2NjQ4MDUxMg==&mid=2247490053&idx=2&sn=02022bf55d0d9a2f49de5fe66ae2fefa)、[Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)。

#### 7.7.10 娜迦（Naga）——魔抗乘算的教科书的例子

| 版本 | 2 人档 | 4 人档 | 解读 |
|---|---|---|---|
| A 表 | 全军魔抗 +30 | 全军魔抗 +60 | 线性口径 |
| B 表 | 全军魔抗 +35% | 全军魔抗 +45%（乘算累计 64.25%） | 承伤 = 0.65×0.55 = 35.75%；与法师 -33%/-33%/-45% 形成攻防数学对抗 |
来源：[新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html)、[Namu wiki 脚注 20](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)。

#### 7.7.11 野兽（Beast）——攻击力的线性叠加

| 版本 | 2 人档 | 4 人档 | 6 人档 | 解读 |
|---|---|---|---|---|
| A 表 | 全军 +10% | +15%（累计 +25%） | +20%（累计 +45%） | 线性叠加，召唤物也吃到 |
| B 表 | 全军 +15% | +25%（累计 +40%） | +40%（需巫师） | 数值上调，成为「兽人战士/德鲁伊召唤」流派的核心 |
来源：[九游](https://www.9game.cn/news/2882017.html)、[Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)。

#### 7.7.12 元素（Element）——近战反制石化

| 版本 | 2 人档 | 4 人档 | 解读 |
|---|---|---|---|
| A 表 | 元素魔抗 +30 | 无 | 纯自保 |
| B 表 | 近战攻击元素的敌人 30% 概率石化 3 秒 | 近战攻击任意友军的敌人 30% 概率石化 4 秒 | 从「自保」变「控场」，4 档只扩大范围不提高概率 |
来源：[新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html)、[Namu wiki 脚注 16](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)。

#### 7.7.13 矮人/食人魔/虫/萨特（补充）

| 种族 | 档位 | 效果 | 解读 | 来源 |
|---|---|---|---|---|
| 矮人 | 1 人档 | 攻击距离 +300 | 单挂即可，狙击手/飞机远程核心 | [新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html)、[Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 食人魔 | 1 人档（B 表） | 友方近战死亡时，食人魔 +25% 血/+25% 攻，最多 8 层 | 后期重做后成「越打越强」大核 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 虫 | 2/4 人档 | 友军死亡时若有同种棋子存活则召唤虫族 | 召唤流/人海流核心 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 萨特 | 1 人档 | 备战席隐身 / 战场开战前隐身 | 已退环境的信息战遗存 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |

### 7.8 逐羁绊深度拆解（职业，A/B 表逐档对照）

#### 7.8.1 战士（Warrior）——护甲的线性堆叠

| 版本 | 3 人档 | 6 人档 | 9 人档 | 解读 |
|---|---|---|---|---|
| A 表 | +7 甲 | +8（累计 +15） | +9（累计 +24） | 6 战 +15 甲按护甲公式约减伤 43%，是物理流克星 |
| B 表 | +6 甲 | +6（累计 +12） | +11（累计 +23） | 数值微调 |
| 弱点 | 法师削魔抗、亡灵减甲可穿透 | — | — | 纯甲流怕法系和减甲 |
来源：[九游](https://www.9game.cn/news/2882017.html)、[Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)。

#### 7.8.2 法师（Mage）——削魔抗的乘算核弹

| 版本 | 3 人档 | 6 人档 | 9 人档 | 解读 |
|---|---|---|---|---|
| A 表 | 敌军魔抗 -30（部分口径 -35/-40） | -50/-60（累计约 -80） | 无 | 大部分单位基础魔抗 0，所以 -40 魔抗 ≈ 40% 法伤加成 |
| B 表 | -33% | -33%（乘算累计 -76.89%） | -45%（累计 -156.49%，需巫师） | 6 法时承伤 176.89%，9 法时承伤 256.49% |
| 数学例 | 修补匠 3★ 导弹打 0 魔抗狙击手 = 450；加 3 法 = 630 | — | — | 直接放大 40% |
来源：[golink](https://www.golink.cn/news/p93199/)、[Namu wiki 脚注 31/32](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)、[17173 伤害类型](https://news.17173.com/z/zzq/content/07092019/113545554.shtml)。

#### 7.8.3 猎人（Hunter）——从百分比到固定攻击的改动

| 版本 | 3 人档 | 6 人档 | 9 人档 | 解读 |
|---|---|---|---|---|
| A 表 | 猎人攻击 +25% | +35%（累计 +60%） | 无 | 百分比成长 |
| B 表 | +25 固定攻击、40% 必中 | +35 固定攻击、60% 必中（累计 76%） | +55 固定攻击、100% 必中 | 早期效率高但 20 回合后「过期」，必中克制精灵闪避 |
| 反制关系 | 6 精灵 vs 3 猎人：势均力敌；6 猎人碾压 6 精灵 | — | — | 典型「版本答案轮换」 |
来源：[新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html)、[Namu wiki 脚注 28/41](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)。

#### 7.8.4 刺客（Assassin）——概率独立计算的暴击流

| 版本 | 3 人档 | 6 人档 | 9 人档 | 解读 |
|---|---|---|---|---|
| A 表 | 10% 概率 4 倍暴击 | 20% 概率 4 倍 | 无 | 简单直接 |
| B 表 | 15% 概率 3 倍 | 15% 概率 5 倍 + 12.75% 概率 3 倍（总 27.75%） | 15% 概率 7 倍 + 12.75% 5 倍 + 10.84% 3 倍（总 38.59%） | 多档独立判定，平均普攻伤害 +30%/+85.5%/+162.675% |
| 隐藏机制 | 刺客开战跳敌方后排；启动晚 0.75 秒 | — | — | 站位核心：底排放刺客确保跳对家底排 |
来源：[新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html)、[Namu wiki 脚注 24/25](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)。

#### 7.8.5 术士（Warlock）——吸血的两种口径

| 版本 | 2/3 人档 | 4/6 人档 | 解读 |
|---|---|---|---|
| A 表（3/6 档） | 全军吸血 +20% | +30%（累计 +50%） | 线性叠加 |
| 畅游星海版（2/4/6） | +10% | +20%（4 档）/+30%（6 档） | 档位更细 |
| B 表（2/4/6） | +15% | +15%（累计 +30%）/+30%（累计 +60%） | 自制吸血：按所有减免后的实际伤害计算，同时含法术吸血 |
来源：[九游](https://www.9game.cn/news/2882017.html)、[畅游星海](http://ackurdeeve.com/dota2chessheroes.html)、[Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)、[Fandom: Warlocks](https://dotaautochess.fandom.com/wiki/Warlocks?diff=prev&oldid=2043)。

#### 7.8.6 骑士（Knight）——护盾的概率与叠加

| 版本 | 2 人档 | 4 人档 | 6 人档 | 解读 |
|---|---|---|---|---|
| A 表 | 25% 时间有盾 | 35% | 45% | 「覆盖率」口径 |
| B 表 | 骑士 35% 概率出盾 | 25% 概率出盾（任一盾 51.25%） | 全军 25% 概率出盾（任一盾 63.44%） | 每层盾 +67 甲、+67% 魔抗（甲加算、魔抗乘算）；2 盾概率 8.75%/17.19%、3 盾 2.19% |
| 特性 | 骑士同时有物抗和魔抗，后期比纯甲流战士更全面 | — | — | 成型后是「最硬」的羁绊 |
来源：[新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html)、[Namu wiki 脚注 29/30](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85)。

#### 7.8.7 德鲁伊/萨满/牧师/恶魔猎手/机械/巫师（特殊机制拆解）

| 职业 | 档位 | 效果 | 为什么特殊 | 来源 |
|---|---|---|---|---|
| 德鲁伊 | 2/4 | 2 个同名低星可升星 | 唯一改变「3 合 1」规则的羁绊；必须在棋盘上操作 | [Fandom](https://dotaautochess.fandom.com/wiki/Chess_pieces)、[Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 萨满 | 2/4 | 变羊 6 秒 / 杀死萨满的敌人被变形 | 直接移除敌方一个单位 6 秒，是强控；4 档「反杀变形」极具戏剧性 | [新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html)、[Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 牧师 | 1/2 | 战败伤害 -20% / 受伤 >8 得供品 | 唯一直接改写「失败扣血」的羁绊，是「保名次」流派核心 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 恶魔猎手 | 1/2 | 敌方恶魔失效 / 己方恶魔保效 | 纯反制羁绊，1 个敌法即可废掉对家恶魔核心 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 机械 | 3/6 | 存活机械触发「绝妙发明」/「黄金发明」 | 唯一在「主场战斗胜利后」触发额外产出的羁绊 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 巫师 | 2 | 4+ 人档羁绊门槛 -1 | 「羁绊的羁绊」—— meta 羁绊，直接重写其他羁绊的达成条件 | [Namu wiki 脚注 39](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |

---

## 第 8 章 信使/棋子承载系统

### 8.1 四合一的信使

Dota 自走棋最独特的设计：玩家本体是一个「信使（courier）」单位，同时承载四种属性（[Wikipedia](https://en.wikipedia.org/wiki/Dota_Auto_Chess)、[GameRes](https://www.gameres.com/forum/t/840407)、[百度百科](https://baike.baidu.com/item/%E5%88%80%E5%A1%94%E8%87%AA%E8%B5%B0%E6%A3%8B/23285262)）：

| 承载属性 | 显示方式 | 作用 | 归零/变化后果 | 来源 |
|---|---|---|---|---|
| 血量 | 信使血条，初始 **100** | 玩家的生命值 | 归零即淘汰 | [百度百科](https://baike.baidu.com/item/%E5%88%80%E5%A1%94%E8%87%AA%E8%B5%B0%E6%A3%8B/23285262)、[BUFF](https://buff.163.com/news/6240) |
| 金币 | 信使**蓝量**显示金币数 | 经济资源 | 花光=蓝空，攒到 100 封顶 | [Wikipedia](https://en.wikipedia.org/wiki/Dota_Auto_Chess)、[九游](https://www.9game.cn/daota/2802607.html) |
| 等级 | 信使等级 = 可上场人口 | 每级 +1 人口，决定商店概率 | 升级要花经验/金币 | [Wikipedia](https://en.wikipedia.org/wiki/Dota_Auto_Chess) |
| 装备 | 信使自动拾取、存储装备 | 战后掉落物挂在信使身上，再分配给棋子 | 拾取与存储耦合在信使身上 | [GameRes](https://www.gameres.com/forum/t/840407) |

### 8.2 信使五大技能与操作

游戏界面左上角有问号教程；屏幕右侧显示骑士三段/迷之棋手段位、绿条血量百分比、FAILED 表示出局（[BUFF](https://buff.163.com/news/6240)）。信使有五个技能（招募/刷新/锁定/研读棋谱/拾取），其中「研读棋谱」= 花 5 金买 4 XP（[BUFF](https://buff.163.com/news/6240)、[17173](https://newgame.17173.com/content/04302019/101759295.shtml)）。

| 操作 | 按键/方式 | 效果 | 来源 |
|---|---|---|---|
| 招募棋子 | 左键点击商店英雄，花费对应金币 | 棋子进备战席 | [九游](https://www.9game.cn/wenda/350617.html) |
| 售出棋子 | 按 **E** | 返还金币（1★不亏） | [九游](https://www.9game.cn/daota/2802607.html) |
| 刷新商店 | 花 2 金 | 换 5 个新棋子 | [Fandom: Gold](https://dotaautochess.fandom.com/wiki/Gold) |
| 锁定商店 | 点击锁定 | 下回合不自动刷新 | [Fandom: Gold](https://dotaautochess.fandom.com/wiki/Gold) |
| 研读棋谱 | 花 5 金 | +4 XP | [17173](https://newgame.17173.com/content/04302019/101759295.shtml) |
| 升降星 | 3 个同名同星自动/手动合成 | +1★ | [BUFF](https://buff.163.com/news/6240) |

### 8.3 GameRes 的耦合分析与拆分建议

GameRes《刀塔自走棋分析及改进预测》专门指出信使耦合问题（[GameRes](https://www.gameres.com/forum/t/840407)）：

| 当前耦合 | 问题 | GameRes 建议的拆分方案 |
|---|---|---|
| 等级 + 血量 | 等级关乎人口上限，血量关乎胜负，二者都挂在信使上 | 功能差异化：让不同信使有不同功能，影响战略决策 |
| 装备拾取 | 信使自动捡装备 | 增加「战后清扫小精灵」自动拾取装备 |
| 装备存储 | 装备存信使身上，数量多时操作繁琐 | 增加「战备仓库」扩大装备存储上限 |
| 装备分配 | 装备从信使拖给棋子 | 可考虑装备贩卖/交易系统，增加互动博弈 |

> GameRes 原话要点：「信使三大功能的联系并不是那么紧密，完全可以进行拆分……这样可以减少玩家的操作和装备过多的问题」（[GameRes](https://www.gameres.com/forum/t/840407)）。

### 8.4 信使设计的正反两面

| 优点 | 说明 | 来源 |
|---|---|---|
| 具象化的玩家化身 | 血条/蓝条/等级一眼可读，「我的小鸡」有情感投射 | [BUFF](https://buff.163.com/news/6240) |
| 信息密度高 | 一个单位表达血量/金币/等级/装备，界面简洁 | [Wikipedia](https://en.wikipedia.org/wiki/Dota_Auto_Chess) |
| 失败可见 | 信使掉血直观，压迫感强 | [百度百科](https://baike.baidu.com/item/%E5%88%80%E5%A1%94%E8%87%AA%E8%B5%B0%E6%A3%8B/23285262) |
| 缺点 | 说明 | 来源 |
| 单点耦合 | 血量/金币/等级/装备全压一个单位，改动牵一发动全身 | [GameRes](https://www.gameres.com/forum/t/840407) |
| 升级复杂 | 等级/血量/装备新手难理解 | [GameRes](https://www.gameres.com/forum/t/840407) |
| 操作负担 | 装备过多时背包管理繁琐 | [GameRes](https://www.gameres.com/forum/t/840407) |

---

## 第 9 章 装备系统

### 9.1 装备来源：野怪掉落为主

| 来源 | 说明 | 来源 |
|---|---|---|
| 野怪回合掉落 | 每个野怪单位有等级（1–9），等级决定掉落数量/品质概率 | [Esports Tales](https://www.esportstales.com/dota-2/auto-chess-item-drop-rate-by-wave)、[3DM](https://ol.3dmgame.com/gl/36860.html) |
| 信使自动拾取 | 掉落后由信使捡起 | [GameRes](https://www.gameres.com/forum/t/840407) |
| 第九回合等固定奖励 | 部分版本在特定回合给物品选择（后续 Underlords 系统化） | [BlueStacks（Underlords 对比）](https://wp-s-cdn.bluestacks.com/blog/game-guides/dota-underlords/perfect-itemization-en.html) |

### 9.2 每波野怪掉落数量概率（拆包数据）

| 回合 | 0 件 | 1 件 | 2 件 | 3 件 | 4 件 | 5 件 | 6 件 | 期望值 | 来源 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 64% | 32% | 4% | — | — | — | — | 0.4 | [Esports Tales](https://www.esportstales.com/dota-2/auto-chess-item-drop-rate-by-wave)、[SGamer](http://www.sgamer.com/news/201904/29610.html) |
| 2 | 38.4% | 44.8% | 15.2% | 1.6% | — | — | — | 0.8 | 同上 |
| 3 | 14.7% | 34.4% | 31.7% | 14.8% | 3.74% | 0.5% | 0.0256% | 1.6 | 同上 |
| 10 | 10% | 35% | 40% | 15% | — | — | — | 1.6 | 同上 |
| 15 | 2.5% | 13.75% | 30% | 32.5% | 17.5% | 3.75% | — | 2.6 | 同上 |
| 20 | 16% | 48% | 36% | — | — | — | — | 1.2 | 同上 |
| 25 | 9% | 42% | 49% | — | — | — | — | 1.4 | 同上 |
| 30 | 1.8% | 15.6% | 43.4% | 39.2% | — | — | — | 2.2 | 同上 |
| 35 | 100%（保底 1 件） | — | — | — | — | — | — | 1 | 同上 |
| 40 | 0.1% | 1.4% | 7.9% | 22.2% | 33.7% | 26.3% | 8.3% | 4 | 同上 |
| 45 | 100%（保底 1 件） | — | — | — | — | — | — | 1 | 同上 |
| 50 | 100%（保底 1 件） | — | — | — | — | — | — | 1 | 同上 |

> 前三轮合计期望 2.8 件装备，但实际方差极大——「脸黑从头到尾不掉」与「15 回合出刷新球」都可能发生（[SGamer](http://www.sgamer.com/news/201904/29610.html)）。

### 9.3 装备等级与掉落对应

| 野怪等级 | 掉落物品等级概率 | 代表物品 | 来源 |
|---|---|---|---|
| LV1 | 不掉 80% / LV1 物品 20% | 锁子甲、圆盾、回复戒指、攻击之爪、枯萎之石、短棍、吸血面具、抗魔斗篷、虚无宝石、法师长袍、王冠 | [3DM](https://ol.3dmgame.com/gl/36860.html)、[游民星空](https://page.sm.cn/blm/midpage-317/index?id=10_65f81fe602b82b1bcd5139da28af2e5e) |
| LV2 | 不掉 60% / LV1 物品 40% | 同上 | [游民星空](https://page.sm.cn/blm/midpage-317/index?id=10_65f81fe602b82b1bcd5139da28af2e5e) |
| LV3 | 不掉 50% / LV1 物品 50% | 同上 | 同上 |
| LV4 | 不掉 40% / LV1 40% / LV2 20% | 板甲、活力之球、阔剑、秘银锤、标枪、魔力法杖 | 同上 |
| LV5 | 不掉 40% / LV1 20% / LV2 40% | 同上 | 同上 |
| LV6 | 不掉 30% / LV1 30% / LV2 30% / LV3 10% | 恶魔刀锋、振奋宝石、极限法球 | 同上 |
| LV7 | 不掉 20% / LV2 30% / LV3 40% / LV4 10% | 圣者遗物、掠夺者之斧、神秘法杖 | 同上 |
| LV8–9 | 较高概率高等级物品 | 圣剑、刷新球等 | 同上 |

### 9.4 合成机制（两代版本）

| 版本 | 合成方式 | 说明 | 来源 |
|---|---|---|---|
| 上线期（散件合成） | 继承 Dota 2 装备合成树，两件散件 → 成装 | 需要记住合成表；散件不急合，保留选择权 | [Fandom: Items](https://dotaautochess.fandom.com/wiki/Items)、[竞品手册原稿](https://www.9game.cn/news/2804092.html) |
| 后期（战利品代币） | 所有可重铸装备摧毁，铸成等级 = (装备等级之和 / 2 向上取整) 的代币 | 同名装备（除圣剑）给同一棋子无叠加效果 | [wywyx](https://www.wywyx.com/gonglue/202403/466567_2.html) |

**战利品代币示例**（[wywyx](https://www.wywyx.com/gonglue/202403/466567_2.html)）：
- 前三回合掉落 T1/T1/T2 → 可重铸成 T2。
- 15 回合狼后总装备等级约 7 → 可考虑重铸 T4。
- 25 回合后总等级约 10 → 可重铸 T5。
- 棋子可携带装备上限 **6 件**。

### 9.5 装备分配策略

| 原则 | 说明 | 来源 |
|---|---|---|
| 给核心 Carry | 一件关键成装能让低费 Carry 用到后期 | [竞品手册](https://metabot.gg/de_DE/TFT/guides/tft-items-components-recipes-how-to-combine)（同类逻辑） |
| 防刺客 | 刃甲给最柔的棋子，刺客切它大概率被反弹死 | [新浪问答](https://yyk.iask.sina.com.cn/q/86RJjsUxlxKR.html) |
| 坦度补充 | 板甲/活力之球给前排骑士/战士，放大护甲收益 | [17173](https://news.17173.com/z/zzq/content/07092019/113545554.shtml) |
| 回蓝加速 | 虚无宝石/法师长袍给法师核心，抢先放 AOE | [游民星空](https://page.sm.cn/blm/midpage-317/index?id=10_65f81fe602b82b1bcd5139da28af2e5e) |
| 同名不叠加 | 后期版本除圣剑外，同名装备给同一棋子无叠加 | [wywyx](https://www.wywyx.com/gonglue/202403/466567_2.html) |

> 装备与「谁拿」强绑定，构成独立于抽卡的另一条策略线；Dota 自走棋本体装备深度不如后继的 Underlords（5 阶物品 + 合成 + 固定选择回合），但「信使承载装备、装备影响战力」的框架已确立（[GameRes](https://www.gameres.com/forum/t/840407)、[BlueStacks](https://wp-s-cdn.bluestacks.com/blog/game-guides/dota-underlords/perfect-itemization-en.html)）。

### 9.6 完整装备合成表（上线期散件合成树）

> 以下合成公式来自 [3DM 合成公式](https://m.3dmgame.com/ol/abcd/gl/45123.html)、[新浪 iask](https://yyk.iask.sina.com.cn/q/10gOTvv6pY3T.html)、[九游](https://www.9game.cn/news/9671572.html)、[畅游星海物品合成工具](https://www.ackurdeeve.com/dota2chessitems.html)。这是「散件 → 成装」版本；后期改为战利品代币（见 9.4）。

| 成装 | 合成公式 | 核心效果 | 适用 | 来源 |
|---|---|---|---|---|
| 水晶剑 | 阔剑 + 攻击之爪 | 攻击力 +15，15% 概率 1.5× 伤害 | 物理 Carry | [3DM](https://m.3dmgame.com/ol/abcd/gl/45123.html) |
| 黯灭 | 秘银锤 + 秘银锤 + 枯萎之石 | 攻击力 +30、敌方护甲 -15 | 破甲物理流 | 同上 |
| 坚韧球 | 治疗指环 + 虚无宝石 | HP 回复 +10、攻击回魔 +100% | 回蓝核心 | 同上 |
| 漩涡 | 秘银锤 + 标枪 | 攻击 +25、25% 概率闪电箭（3 敌 100 伤害） | 清场 | 同上 |
| 雷神之锤 | 漩涡 + 振奋宝石 | 攻击 +50、攻速 +30、25% 闪电箭（5 敌 200 伤害） | 高级清场 | 同上 |
| 邪恶镰刀 | 神秘法杖 + 极限法球 + 虚无宝石 | 变羊 8 秒、目标魔抗 -20 | 强控 | 同上 |
| 刷新球 | 坚韧球 + 坚韧球 | HP 回复 +20、攻击回魔 +200%、每 30 秒重置技能 CD | 技能流核心 | 同上 |
| 金箍棒 | 标枪 + 恶魔刀锋 + 短棍 | 攻击 +80、攻速 +10、无视闪避 | 克精灵 | 同上 |
| 银月之晶 | 振奋宝石 + 振奋宝石 | 攻速 +70 | 攻速流 | 同上 |
| 强袭胸甲 | 板甲 + 锁子甲 + 振奋宝石 | 光环：1 格内友军 +10 甲/+10 攻速，敌军 -10 甲/-10 攻速 | 团队增益 | 同上 |
| 疯狂面具 | 吸血面具 + 短棍 | 吸血 +10%、攻速 +30%、沉默自己 | 极限输出 | 同上 |
| 挑战头巾 | 治疗指环 + 治疗戒指 + 抗魔斗篷 | HP 回复 +10、魔抗 +30 | 抗法 | 同上 |
| 代达罗斯之殇 | 水晶剑 + 恶魔刀锋 | 攻击 +40、10% 概率 4× 伤害 | 暴击流 | 同上 |
| 圣剑 | 圣者遗物 + 恶魔刀锋 | 攻击 +150 | 终极输出 | 同上 |
| 恐鳌之心 | 掠夺者之斧 + 活力之球 | 最大 HP +1000、每秒回 1% HP | 主坦 | 同上 |
| 达贡之神力 | 魔力法杖 + 王冠 | 主动：对敌造成大量魔法伤害，可用魔力法杖升级 | 法术爆发 | 同上 |
| 先锋盾 | 活力之球 + 圆盾 + 治疗指环 | 最大 HP +250、回血 +10、50% 概率格挡 50 伤害 | 前排 | 同上 |
| 刃甲 | 锁子甲 + 阔剑 | 护甲 +5、攻击 +10、开启 4 秒反弹 100% 纯粹伤害 | 克刺客 | 同上 |
| 慧光 | 魔力法杖 + 法师长袍 | 攻击/受伤回魔 +50%、目标魔抗 -150 | 法系 | 同上 |
| 黑皇杖 | 秘银锤 + 食人魔之斧 | 技能免疫（具体效果随版本） | 防控制 | [新浪 iask](https://yyk.iask.sina.com.cn/q/10gOTvv6pY3T.html) |

### 9.7 装备合成的操作规则

| 规则 | 说明 | 来源 |
|---|---|---|
| 自动合成 | 合成所需散件放在**同一个棋子或信使**身上，战斗结束进入准备期时自动合成 | [九游](https://www.9game.cn/wenda/328188.html?ch=UKY_24) |
| 手动合成 | 鼠标放装备上右键可合成 | [3DM](https://ol.3dmgame.com/gl/49405.html) |
| 不可拆卸 | 装备给英雄后不能取下，除非把英雄卖了（装备会掉下来） | [3DM](https://ol.3dmgame.com/gl/49405.html) |
| 不要全捡 | 不要把全部装备都捡到信使身上，避免合成不想要的装备 | [九游](https://www.9game.cn/wenda/328188.html?ch=UKY_24) |
| 囤散件 | 散件放英雄身上也能集齐合成，可提前给未来 Carry | [3DM](https://ol.3dmgame.com/gl/49405.html) |
| 携带上限 | 每个棋子最多 6 件装备 | [wywyx](https://www.wywyx.com/gonglue/202403/466567_2.html) |

---

## 第 10 章 8×8 棋盘与站位

### 10.1 格子布局

| 项目 | 数值 | 来源 |
|---|---|---|
| 棋盘尺寸 | **8×8 = 64 格** | [Fandom: Board](https://dotaautochess.fandom.com/wiki/Board?direction=next&oldid=457)、[GameRes](https://www.gameres.com/forum/t/840407) |
| 每格像素 | 128×128 | [Fandom: Board](https://dotaautochess.fandom.com/wiki/Board) |
| 棋盘总像素 | 1024×1024 | [Fandom: Board](https://dotaautochess.fandom.com/wiki/Board) |
| 可部署区域 | 己方一侧的前 **4 排**（后期版本；早期为前 2 排） | [Fandom: Board](https://dotaautochess.fandom.com/wiki/Board?direction=next&oldid=457)、[Fandom: Board](https://dotaautochess.fandom.com/wiki/Board) |
| 一棋子占一格 | 是 | [GameRes](https://www.gameres.com/forum/t/840407) |
| 8 块棋盘同图 | 8 名玩家各有 1 块棋盘，共存于同一张 Dota 2 地图 | [GameRes](https://www.gameres.com/forum/t/840407) |

### 10.2 前后排与站位原理

| 位置 | 放什么 | 理由 | 来源 |
|---|---|---|---|
| 前排（靠近中线） | 高血量骑士/战士/德鲁伊坦克 | 先接敌、吸收伤害 | [Fandom: Board](https://dotaautochess.fandom.com/wiki/Board?direction=next&oldid=457) |
| 后排 | 远程输出、法师、猎人 | 受前排保护，持续输出 | [Fandom: Board](https://dotaautochess.fandom.com/wiki/Board) |
| 底排（刺客位） | 刺客 | 开战跳到敌方最后排切核心 | [Namu wiki 脚注 25](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 一侧 | 有方向性技能的棋子 | 最大化技能命中数量 | [Fandom: Board](https://dotaautochess.fandom.com/wiki/Board) |
| 散开 | 对 AOE 野怪（如 35 回合黑龙王） | 减少同时被命中的单位数 | [SGamer](http://www.sgamer.com/news/201904/29610.html) |

### 10.3 战斗中的移动规则（站位如何生效）

| 规则 | 说明 | 来源 |
|---|---|---|
| 线性推进 | 前排对前排，单位向最近敌人移动 | [Fandom: Board](https://dotaautochess.fandom.com/wiki/Board?direction=next&oldid=457) |
| 刺客起跳 | 刺客开战跳向敌方最后排，再打最近敌人；开战晚 0.75 秒 | [Fandom: Board](https://dotaautochess.fandom.com/wiki/Board)、[Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 卡位 | 前排被己方后排卡住会短暂停留；被两个后排卡在角上会不动 | [TapTap 光羽刺攻略](https://m.taptap.cn/moment/132214118970033902) |
| 斜向吸引 | 前排冲锋时附近无敌人会被斜方向吸引，距边线 3 格会被吸引、4 格不会 | [TapTap](https://m.taptap.cn/moment/132214118970033902) |
| 后排前置 | 后排攻击范围无敌人时也会前冲，置顶放置可充当前排 | [TapTap](https://m.taptap.cn/moment/132214118970033902) |
| 刺客被截 | 刺客被对方前排冲到则不起跳，直线 4 格内都可能被截 | [TapTap](https://m.taptap.cn/moment/132214118970033902) |

### 10.4 对手之间如何互相看到

| 可见性 | 说明 | 来源 |
|---|---|---|
| 棋盘共存 | 8 块棋盘在同一张地图上，理论上可观察其他玩家布局 | [GameRes](https://www.gameres.com/forum/t/840407) |
| 读羁绊图标 | 通过对手场上棋子种类与羁绊图标判断其阵容主轴 | [GameRes](https://www.gameres.com/forum/t/840407) |
| 读备战席 | 观察对手囤了哪些同名棋子，判断其升星进度 | [GameRes](https://www.gameres.com/forum/t/840407) |
| 站位针对 | 后期针对剩余对手调整前后排（防刺客把核心后置、防 AOE 散开） | [百度百科](https://baike.baidu.com/item/%E5%88%80%E5%A1%94%E8%87%AA%E8%B5%B0%E6%A3%8B/23285262) |
| 池子作为信道 | 自己 D 不到卡 = 对手在抢，共享池本身就是信息源 | [GameRes](https://www.gameres.com/forum/t/840407) |

### 10.5 GameRes 的战场改进建议

GameRes 认为棋盘很传统（64 格、一棋子一格），类比《英雄无敌》但由回合制手动变即时自动（[GameRes](https://www.gameres.com/forum/t/840407)）。其改进方向：

| 改进方向 | 具体内容 | 来源 |
|---|---|---|
| 开放式战场 | 改为皇室战争式战场，增加观赏性与棋子移速属性 | [GameRes](https://www.gameres.com/forum/t/840407) |
| 战场元素 | 增加山川河流等障碍、天气系统 | [GameRes](https://www.gameres.com/forum/t/840407) |

---

## 第 11 章 战斗机制细节

### 11.1 攻击顺序与技能释放

| 环节 | 规则 | 来源 |
|---|---|---|
| 开战延迟 | 普通单位 1 秒内进入战斗；刺客 1.75 秒（晚 0.75 秒） | [Namu wiki 脚注 25](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 选目标 | 单位向第一目标（通常最近敌人）移动 | [Fandom: Board](https://dotaautochess.fandom.com/wiki/Board) |
| 技能释放 | 靠普攻/受伤回魔，满魔自动放技能；开局满魔羁绊（3 龙）可瞬间开大 | [新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html) |
| 回蓝 | 恶魔纯粹伤害视为额外打击，可回 2 次魔 | [Namu wiki 脚注 14](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 沉默/缴械 | 人类羁绊普攻概率沉默；沉默使目标无法放技能 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 控制链 | 萨满变羊 6 秒、元素石化 3–4 秒、潮汐/马尔斯 AOE 控场 | [新浪 iask](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html)、[Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 仿真度 | 大量机制直接继承 Dota 2（伤害类型、护甲公式、技能行为） | [17173 基础数据](https://dota2.17173.com/news/02172019/203616271.shtml) |

### 11.2 三种伤害类型

| 伤害类型 | 定义 | 受护甲减免 | 受魔抗减免 | 典型来源 | 来源 |
|---|---|---|---|---|---|
| 物理伤害 | 普攻 + 部分技能 | 是 | 否 | 所有召唤物/普攻、猎人/巨魔平 A | [17173 伤害类型](https://news.17173.com/z/zzq/content/07092019/113545554.shtml)、[Dota2 官网](https://www.dota2.com.cn/info/20131024/152162.shtml) |
| 魔法伤害 | 大部分技能 | 否 | 是 | 法师 AOE、宙斯、莉娜 | [17173 伤害类型](https://news.17173.com/z/zzq/content/07092019/113545554.shtml) |
| 纯粹伤害 | 无视护甲与魔抗 | 否 | 否 | 恶魔羁绊附伤、敌法/恶魔猎手相关、部分技能 | [17173 伤害类型](https://news.17173.com/z/zzq/content/07092019/113545554.shtml)、[Dota2 官网](https://www.dota2.com.cn/info/20131024/152162.shtml) |

> Dota 2 官方还定义混合伤害、生命移除、通用伤害等类型（[Dota2 官网](https://www.dota2.com.cn/info/20131024/152162.shtml)），但自走棋战斗主要用上述三种。

### 11.3 护甲与魔抗计算公式

**护甲（继承 Dota 2 7.20 版本公式）**：

| 项目 | 公式/数值 | 来源 |
|---|---|---|
| 物理减伤 | `0.052 × 护甲 / (0.9 + 0.048 × |护甲|)` | [17173](https://dota2.17173.com/news/02172019/203616271.shtml)、[游戏狗](http://www.gamedog.cn/pc/a/2564240.html) |
| 护甲上限 | 225 时减伤 100%（超过 225 可超 100%） | [17173](https://dota2.17173.com/news/02172019/203616271.shtml) |
| 负数护甲 | 减伤为负 = 伤害加深，极限约 -108% | [游戏狗](http://www.gamedog.cn/pc/a/2564240.html) |
| 伤害倍数 | `1 - 减伤`，区间 [0, 2.08) | [游戏狗](http://www.gamedog.cn/pc/a/2564240.html) |
| 有效生命 | `生命值 / 伤害倍数`；负护甲时下限约 50% | [游戏狗](http://www.gamedog.cn/pc/a/2564240.html) |
| 常见值 | 护甲 5 → 减伤约 23%（伤害倍数 0.77）；护甲 10 → 0.62 | [Auto Chess Origin 日 Wiki](https://wikiwiki.jp/autochessmb/%E3%83%80%E3%83%A1%E3%83%BC%E3%82%B8%E8%A8%88%E7%AE%97%E5%BC%8F) |

**魔抗与伤害加深（补数乘法）**：

| 项目 | 公式/数值 | 来源 |
|---|---|---|
| 实际受到的伤害 | `(1 + 敌方增伤) × (1 - 我的魔抗)` | [17173](https://dota2.17173.com/news/02172019/203616271.shtml) |
| 基础魔抗 | 除少数英雄（如敌法自带 10）外大部分为 0 | [17173 伤害类型](https://news.17173.com/z/zzq/content/07092019/113545554.shtml) |
| 独立计算 | 每层装备/BUFF 的魔抗独立乘算 | [17173](https://dota2.17173.com/news/02172019/203616271.shtml) |
| 实例 | 1★ 敌法（自带 10 魔抗）在 3 法（-40 增伤）下受法伤 = 1.4 × 0.9 = 126%；再加 2 娜迦（+20 魔抗）= 100.8% | [17173](https://dota2.17173.com/news/02172019/203616271.shtml) |
| 极端实例 | 6 法 vs 4 娜迦：1.4 × 1.4 × 0.8 × 0.6 = 94.08% | [17173](https://dota2.17173.com/news/02172019/203616271.shtml) |

**吸血**：非技能吸血按「实际普攻伤害」的百分比计算，不同装备/光环独立计算（在自走棋中可视为简单相加）；术士羁绊的吸血是自制机制，按「所有伤害减免与格挡之后的实际伤害」计算（[17173](https://dota2.17173.com/news/02172019/203616271.shtml)、[Fandom: Warlocks](https://dotaautochess.fandom.com/wiki/Warlocks?diff=prev&oldid=2043)）。

### 11.4 战斗结算与掉血

| 环节 | 规则 | 来源 |
|---|---|---|
| 胜负判定 | 一方棋子全部死亡即败；野怪回合同理 | [Wikipedia](https://en.wikipedia.org/wiki/Dota_Auto_Chess) |
| 伤害来源 | 只有**存活**的敌方棋子对防守玩家造成伤害 | [Fandom: Unit Level](https://dotaautochess.fandom.com/wiki/Unit_Level?oldid=1831) |
| 伤害量 | 1 + floor(单位等级/3)；简化版为星级直接等于伤害（4/5 费 +1） | [Fandom: Unit Level](https://dotaautochess.fandom.com/wiki/Unit_Level?oldid=1831)、[日 Wiki](https://wikiwiki.jp/autochessmb/%E3%83%80%E3%83%A1%E3%83%BC%E3%82%B8%E8%A8%88%E7%AE%97%E5%BC%8F) |
| 召唤物 | 召唤物对玩家伤害统一为 1 | [日 Wiki](https://wikiwiki.jp/autochessmb/%E3%83%80%E3%83%A1%E3%83%BC%E3%82%B8%E8%A8%88%E7%AE%97%E5%BC%8F) |
| 高星威慑 | 高星棋子等级更高、存活概率更大 → 造成更多伤害 | [百度百科](https://baike.baidu.com/item/%E5%88%80%E5%A1%94%E8%87%AA%E8%B5%B0%E6%A3%8B/23285262) |
| 牧师缓冲 | 1 牧师战败伤害 -20% | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |

---

## 第 12 章 玩家心理与爽点

### 12.1 麻将式博弈的快感

GameRes 的核心论断：「游戏的本质就是中国的麻将」——脱胎于 RTS 兵战玩法，用类似麻将的方式组合士兵团队对战（[GameRes](https://www.gameres.com/forum/t/840407)）。

| 麻将要素 | 在 Dota 自走棋中的对应 | 来源 |
|---|---|---|
| 共享牌池 | 8 人共享棋子池，抽牌组合 | [GameRes](https://www.gameres.com/forum/t/840407) |
| 摸牌 | 每回合 5 个商店位 + 花 2 金刷新 | [GameRes](https://www.gameres.com/forum/t/840407) |
| 胡牌 | 凑齐羁绊/升到 3★ 的质变时刻 | [GameRes](https://www.gameres.com/forum/t/840407) |
| 运气 + 随机 + 多样策略 | 库存有限、概率随等级、羁绊组合爆炸 | [GameRes](https://www.gameres.com/forum/t/840407) |
| 兵战呈现 | 棋子可攻可守，每回合策略效果可视化（麻将做不到） | [GameRes](https://www.gameres.com/forum/t/840407) |

### 12.2 「胡牌」时刻的层级

| 层级 | 触发时刻 | 心理机制 | 对应机制 | 来源 |
|---|---|---|---|---|
| 小胡 | 凑齐 2/3 人小羁绊（如 2 兽人、3 猎人） | 掌控感：阵容开始「有样子」 | 低档羁绊 | [九游](https://www.9game.cn/news/2882017.html) |
| 中胡 | 核心棋子升 2★、凑齐 6 人档羁绊 | 成长感：数值跃升可预期 | 3 合 1 + 6 档 | [Namu wiki](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) |
| 大胡 | 追到 3★ 核心 / 9 人档羁绊 / 5 费 SSR | 收集冲动 + 稀有感 | 9 张库存 + 极限档 | [BUFF](https://buff.163.com/news/6240) |
| 终极胡 | 残局 1v1 靠摆位反杀吃鸡 | 逆风翻盘：掌控感最大化 | 8 人淘汰制 + 站位 | [GameRes](https://www.gameres.com/forum/t/840407) |

### 12.3 8 人竞技的压迫感

| 心理来源 | 说明 | 来源 |
|---|---|---|
| 7 个对手 | 一局 7 个对手，提高获胜难度，也提高获胜后的快感（吃鸡逻辑） | [GameRes](https://www.gameres.com/forum/t/840407) |
| 血量单向 | 信使掉血不可逆，一次惨败可能出局，容错率越来越低 | [百度百科](https://baike.baidu.com/item/%E5%88%80%E5%A1%94%E8%87%AA%E8%B5%B0%E6%A3%8B/23285262) |
| 共享池抢夺 | 「别人在拿我的卡」的被威胁感，逼玩家持续读局势 | [GameRes](https://www.gameres.com/forum/t/840407) |
| 连败压迫 | 卖血有代价，3 连败金上限 +3，但血量单向流失 | [九游](https://www.9game.cn/news/2801555.html) |
| 后期神经紧绷 | 高费 3★ 要 90% 库存，被截胡即前功尽弃 | [BUFF](https://buff.163.com/news/6240) |

### 12.4 爽点清单（8 条）

| # | 爽点 | 触发时刻 | 心理机制 | 对应机制 | 状态 | 来源 |
|---|---|---|---|---|---|---|
| 1 | 麻将式摸牌博弈 | 每次 D 卡 | 随机性 + 掌控感 | 共享池 + 5 商店位 | 搜集到 | [GameRes](https://www.gameres.com/forum/t/840407) |
| 2 | 胡牌质变 | 3★/9 羁绊成型 | 收集冲动 | 3 合 1 + 长阶梯 | 搜集到 | [九游](https://www.9game.cn/news/2770764.html) |
| 3 | 自动战斗观赏 | 每回合 30 秒自动结算 | 戏剧化呈现 | 8×8 棋盘自动战斗 | 搜集到 | [GameSpot](https://www.gamespot.com/reviews/dota-underlords-review/1900-6417419/) |
| 4 | Dota IP 熟悉感 | 开局认出英雄 | 亲近感 | 英雄/技能/装备继承 | 搜集到 | [百度百科](https://baike.baidu.com/item/%E5%88%80%E5%A1%94%E8%87%AA%E8%B5%B0%E6%A3%8B/23285262) |
| 5 | 双标签搭配空间 | 研究阵容本身 | 探索欲 | 种族 × 职业 | 搜集到 | [Fandom](https://dotaautochess.fandom.com/wiki/Chess_pieces) |
| 6 | 共享池读心 | 发现卡被抢 | 社交博弈 | 有限库存 | 搜集到 | [GameRes](https://www.gameres.com/forum/t/840407) |
| 7 | 升星进度可数 | 「3 缺 1 / 9 缺 1」 | 目标具体化 | 3 合 1 | 搜集到 | [九游](https://www.9game.cn/news/2770764.html) |
| 8 | 失败也能转化 | 连败金 + 利息 | 公平感 | 连败补偿 | 搜集到 | [九游](https://www.9game.cn/news/2801555.html) |

> 状态说明：本表为「搜集到的爽点」（B 栏），不含《养成一个怪物》的采纳判断。

---

## 第 13 章 为什么被 TFT/Underlords 超越

### 13.1 五个核心原因

| # | 原因 | 具体表现 | 证据/来源 |
|---|---|---|---|
| 1 | 属性复杂、新人门槛高 | 种族/职业/星级/血量/护甲/技能多套信息叠加，非 Dota 玩家难以上手 | [GameRes](https://www.gameres.com/forum/t/840407)、[202down](https://m.202down.com/news/5628.html) |
| 2 | 平衡与随机性失衡 | 「亡灵猎/地精刺客」等主流阵容长期统治；装备掉落随机常让关键决策失效；高随机性与竞技公平冲突，赛事公信力受质疑 | [202down](https://m.202down.com/news/5628.html) |
| 3 | 更新慢、套路固化 | 核心玩法迭代缓慢，缺乏动态平衡调整机制，玩家陷入重复疲劳 | [202down](https://m.202down.com/news/5628.html) |
| 4 | 移动端缺失 | 自走棋天然适配碎片时间，但本作始终依赖 PC + Dota 2 客户端（需先下载数十 GB）；金铲铲等手游凭借便捷登录快速吸纳轻量用户 | [202down](https://m.202down.com/news/5628.html) |
| 5 | 平台/IP 劣势 | 作为 mod 缺乏 IP 联动与运营资源；TFT 借 LoL 原生用户零成本导流，同期评测指出 TFT 人气约为 Underlords 的 4 倍 | [202down](https://m.202down.com/news/5628.html)、[Arkansas Democrat Gazette](https://alpha.arkansasonline.com/news/2019/jul/15/game/)、[南华早报](https://mcdn.i-scmp.com/abacus/who-what/what/article/3028269/auto-battlers-started-dota-auto-chess-and-now-valve-and-riot) |

### 13.2 mod 身份的双刃剑

| 优势（早期） | 劣势（后期） | 来源 |
|---|---|---|
| 依托 Dota 2 庞大玩家池，零成本启动 | 新用户必须先装 Dota 2（数十 GB），筛掉大量潜在玩家 | [Newzoo](https://newzoo.com/resources/blog/auto-chess-mod-boosts-dota-2s-core-pc-player-base-by-23-in-two-months-and-spawns-new-genre)、[202down](https://m.202down.com/news/5628.html) |
| Steam Workshop 订阅/更新分发便利 | 独立性/优化受宿主引擎限制 | [Redington](https://redington-cybersport.com/wiki/games/dota-auto-chess/) |
| 借 Dota 英雄资产省去美术/技能设计 | 无法做移动端、无法做跨 IP 赛季化 | [202down](https://m.202down.com/news/5628.html) |
| 直播热度反哺 Dota 2 本体 | 分流后宿主也不再独占，Drodo 独立版反而失去流量 | [新浪电竞](http://dj.sina.com.cn/article/hvhiqaw9991004.shtml)、[GINX](https://www.ginx.tv/en/wherefore-art-thou-autobattlers) |

### 13.3 与 TFT 的关键差异（为什么 TFT 更「可赛季化」）

| 维度 | Dota 自走棋 | TFT | 来源 |
|---|---|---|---|
| 赛季机制 | 无强赛季机制，套路固化 | 每赛季换羁绊/强化符文，制造持续新鲜感 | [202down](https://m.202down.com/news/5628.html)、[竞品手册](https://wiki.leagueoflegends.com/en-us/TFT:Augment) |
| 引导 | 依赖玩家自行研究攻略 | 强化符文三选一 2-1/3-2/4-2 主动引导玩法 | [TFT:Augment wiki](https://wiki.leagueoflegends.com/en-us/TFT:Augment) |
| 平台 | PC + Dota 2 客户端 | PC + 移动端（金铲铲） | [202down](https://m.202down.com/news/5628.html) |
| IP 导流 | Dota 圈层内 | LoL 全球用户零成本导入 | [南华早报](https://mcdn.i-scmp.com/abacus/who-what/what/article/3028269/auto-battlers-started-dota-auto-chess-and-now-valve-and-riot) |
| 升星倍率 | 社区口径 2★≈2×/3★≈4×，无统一公式 | 官方每星 ×1.8（1★→2★ 180%→3★ 324%） | [竞品手册](https://wiki.leagueoflegends.com/en-us/TFT:Champion?diff=prev&oldid=3128016) |
| 更新节奏 | 缓慢 | 严格补丁周期 + 赛季主题 | [Riot /dev](https://teamfighttactics.leagueoflegends.com/en-sg/news/dev/dev-tft-runeterra-reforged-learnings/) |

### 13.4 一个公允的结论

Dota 自走棋赢了「玩法定义」，输了「产品运营」。它把「麻将式共享池 + 自动战斗 + 羁绊构筑」这套核心体验验证得非常彻底，但受限于 mod 身份、4 人团队规模与 PC 单一平台，没能把它做成可持续迭代的产品；TFT/Underlords/手游版各自补上了「赛季化、移动化、IP 化」的一课（[PC Games Insider](https://www.pcgamesinsider.biz/feature/69236/so-what-is-auto-chess/news/71776/where-will-you-connect-with-the-industry-next-year-join-the-steel-media-2021-world-tour/)、[202down](https://m.202down.com/news/5628.html)、[GINX](https://www.ginx.tv/en/wherefore-art-thou-autobattlers)）。

---

## 第 14 章 40+ 条可借鉴细节清单

> 格式统一为四段式：**借鉴 [Dota 自走棋的 X] → 在本项目落地为 [具体设计] → 解决 [具体问题]**。
> 只写竞品机制如何被借鉴，不替《养成一个怪物》下最终结论。

### 14.1 经济与资源（8 条）

| # | 借鉴 | 落地为 | 解决 |
|---|---|---|---|
| 1 | 借鉴 Dota 自走棋的「每 10 金 +1、50 金封顶」利息分水岭 | 把攒钱做成有明确阈值的最优停止点（每 10 一档、50 封顶），让「花到 10 的整数倍」成为可算计的动作 | 避免「存钱有奖励」的模糊感，让经济运营有可优化的数学目标 |
| 2 | 借鉴其「胜负同档连胜/连败 +3 上限」 | 让失败也产出同表可比较的资源，失败方付出不可逆血量而非被剥夺参与感 | 劣势局仍有恢复路径；公平感 |
| 3 | 借鉴其「固定 5 金基础收入」 | 用稳定基础收入 + 浮动奖励构成双层经济，玩家可预测底盘、博弈浮动层 | 经济可规划，降低随机焦虑 |
| 4 | 借鉴其「每回合自动 +1 经验 + 5 金买 4 XP」 | 把「升级」与「抽卡」做成两条独立资源线，升级给出可計算的经验表 | 玩家能算「跳费到几人口值不值」，策略有深度 |
| 5 | 借鉴其「升级费用前便宜后陡增（5/10/20/30/40/50）」 | 用递增成本曲线制造前期抢节奏、后期拼积累的节奏差 | 让前期与后期有不同的最优策略 |
| 6 | 借鉴其「刷新 2 金 + 锁定商店」 | 给玩家「花小钱换选择权」和「保留好牌到下回合」两个低成本操作 | 增加微决策密度与掌控感 |
| 7 | 借鉴其「金币上限 100」 | 设置软上限逼迫玩家在Overflow前消费，避免无限囤积导致后期决策退化 | 保持后期经济决策的紧迫性 |
| 8 | 借鉴其「一局约 320 金总预算」 | 用总量预算约束设计，确保「升级/D卡/升星」三者不可兼得 | 制造取舍，避免全能阵容 |

### 14.2 共享卡池与抽卡（7 条）

| # | 借鉴 | 落地为 | 解决 |
|---|---|---|---|
| 9 | 借鉴其「8 人共享有限卡池」 | 让抽卡结果受「别人也在拿这张」影响，把纯随机变成可解读的博弈 | 刷不到卡从「运气差」变成「有人抢」，产生社交读心 |
| 10 | 借鉴其「每种棋子库存 45/30/25/15/10」 | 用递减库存曲线控制不同费用档的稀缺度，让高费三星近乎独家 | 给「追三星」设定清晰难度梯度 |
| 11 | 借鉴其「5 费每局只开 7 种且玩家可见」 | 用「本局卡池子集公开」制造每局差异与可规划性 | 避免全池导致选择瘫痪，同时保留新鲜感 |
| 12 | 借鉴其「卖出/死亡按星级返还 1/3/9 张」 | 用返还机制让卡池动态流动，玩家淘汰后产生「捡尸」窗口 | 后期翻盘窗口；卡池不会永久枯竭 |
| 13 | 借鉴其「德鲁伊返还 1/2/4 + 2 合 1 升星」 | 设计一个「合成更省」的特权流派，作为高稀缺体系的突破口 | 给冷门棋子一个可成型的理由 |
| 14 | 借鉴其「Io 无限库存独立 0.3% 概率」 | 用一个「不占池的彩蛋单位」制造极低概率惊喜，且不破坏经济平衡 | 制造话题与极致的稀有趣味 |
| 15 | 借鉴其「商店概率随等级变化的公开表」 | 用一张公开概率表把升级时机变成可计算、可争论的策略 | 让「几级 D 卡」成为可复盘的决策点 |

### 14.3 升星与成长（5 条）

| # | 借鉴 | 落地为 | 解决 |
|---|---|---|---|
| 16 | 借鉴其「3 合 1、3 缺 1 / 9 缺 1」 | 把升星进度做成玩家随时能数清的「差几张」，并可视化提示 | 收集目标具体化、可传播 |
| 17 | 借鉴其「2★≈2×、3★≈4× 属性跃升」 | 给升星可预期、大幅的数值成长，让「三合一」收益一眼可见 | 值得为之追卡，强化爽感 |
| 18 | 借鉴其「高星造成更多战斗伤害」 | 把失败扣血与对方单位星级挂钩，让「对手养出高星」在结算里被感知 | 强化升星的威慑力与压迫感 |
| 19 | 借鉴其「单位等级 = 费用 +2/+4」 | 用统一的等级公式驱动卖价与伤害，减少特例记忆负担 | 降低认知成本 |
| 20 | 借鉴其「三星伤害/费用比随费用陡增」 | 让低费三星是稳血工具、高费三星是终极目标，形成双轨追求 | 不同阶段的玩家都有可追目标 |

### 14.4 羁绊与构筑（8 条）

| # | 借鉴 | 落地为 | 解决 |
|---|---|---|---|
| 21 | 借鉴其「每棋子种族 × 职业双标签」 | 让每个单位同时属于两条羁绊轴，用少量单位交叉激活多个小档 | 扩大搭配空间而不堆数量 |
| 22 | 借鉴其「1/2/3/4/6/9 全跨度断点」 | 给不同羁绊配不同长度与门槛的阶梯，让小混搭和大垂直都有效 | 避免所有流派同一门槛 |
| 23 | 借鉴其「多档效果叠加（3+6 档累计）」 | 让羁绊档位可累加，玩家能精确计算「6 档 = 3 档 + 6 档之和」 | 提升数值可预期性 |
| 24 | 借鉴其「线性 vs 非线性分类」 | 明确区分哪些羁绊线性叠加、哪些乘算，并在 UI 上说明 | 避免玩家误算导致信任危机 |
| 25 | 借鉴其「1 人档单挂（恶魔/矮人/牧师）」 | 设计少量「单挂即有收益」的羁绊，鼓励早期试阵容 | 降低新手第一局的理解门槛 |
| 26 | 借鉴其「巫师 -1 门槛扩展极限羁绊」 | 用一个「降门槛」的特殊羁绊让 9 人档可达，制造构筑惊喜 | 给极限流派一条可行路径 |
| 27 | 借鉴其「神族只作用于未激活其他种族羁绊的单位」 | 设计「条件型羁绊」，只在特定状态下生效，增加组合深度 | 让羁绊之间有交互而非各自独立 |
| 28 | 借鉴其「6 地精效果不叠加、只换对象」 | 明确标注「不叠加」的档位，避免玩家误解重复投资 | 降低数值误导 |

### 14.5 信使/承载与装备（6 条）

| # | 借鉴 | 落地为 | 解决 |
|---|---|---|---|
| 29 | 借鉴其「信使同时承载血量/金币/等级/装备」 | 早期用一个具象化身集中展示核心状态，降低界面复杂度 | 信息密度高、情感投射强 |
| 30 | 借鉴 GameRes 对信使耦合的批评 | 在设计中把「玩家生命/货币/人口/装备仓」拆成独立系统或明确分区 | 避免单点耦合导致的改动困难 |
| 31 | 借鉴 GameRes 的「战后清扫小精灵 + 战备仓库」建议 | 用自动化拾取 + 独立仓库解决「装备过多操作繁琐」 | 降低操作负担 |
| 32 | 借鉴其「野怪等级决定掉落数量/品质」 | 用怪物等级驱动掉落表，让「打野」成为有策略价值的回合 | 让 PvE 回合不只是过场 |
| 33 | 借鉴其「前三轮装备期望 2.8 件、后期 40 轮 4 件」 | 用期望值曲线控制装备膨胀速度，前期给基础件、后期给质变件 | 装备成长有节奏，不失控 |
| 34 | 借鉴其「同名装备（除圣剑）不叠加」 | 明确装备叠加规则，避免玩家无脑堆同名 | 促使玩家追求多样化配装 |

### 14.6 棋盘、战斗与节奏（6 条）

| # | 借鉴 | 落地为 | 解决 |
|---|---|---|---|
| 35 | 借鉴其「8×8 棋盘 + 前后排 + 刺客跳后排」 | 用网格站位让「摆位」成为真策略：坦克前顶、输出后藏、刺客切后 | 战斗前的最后一次可操作决策有分量 |
| 36 | 借鉴其「卡位/斜向吸引/后排前置」的涌现站位规则 | 保留少量位置涌现规则，让高手能靠站位微操取胜 | 增加技巧上限与可学习性 |
| 37 | 借鉴其「同时攻防（守 A 打 B）」 | 让玩家在一个回合内既防守又进攻，摆位服务两个战场 | 增加信息维度与策略深度 |
| 38 | 借鉴其「野怪在 1/2/3 及 5 的倍数回合（10/15/.../50）」 | 用固定 PvE 节奏锚定装备与呼吸点，让每局有可预期的成长节点 | 节奏有起伏，玩家能规划 |
| 39 | 借鉴其「物理/魔法/纯粹三伤害类型 + 护甲魔抗公式」 | 用成熟的伤害类型体系承载羁绊克制（减甲/削魔抗/无视减免） | 让「配阵容克制」有数学依据 |
| 40 | 借鉴其「护甲减伤 0.052A/(0.9+0.048|A|)」 | 采用有上限、负区间的减伤曲线，避免护甲无限堆导致无敌 | 保持坦度收益递减的平衡 |
| 41 | 借鉴其「魔抗补数乘法、独立计算」 | 让多层魔抗乘算，使「6 法 vs 4 娜迦」这类对抗可精确计算 | 克制关系可复盘、可争论 |

### 14.7 心理与产品（5 条）

| # | 借鉴 | 落地为 | 解决 |
|---|---|---|---|
| 42 | 借鉴其「麻将式共享牌池 + 摸牌胡牌」 | 把抽卡设计成有限库存 + 多人争夺，让每次 D 卡像摸牌 | 把纯随机变成社交博弈，提升重复可玩性 |
| 43 | 借鉴其「升星进度可数（3 缺 1 / 9 缺 1）」 | 把收集目标做成具体、可传播、可在社区分享的进度 | 强化目标感与传播性 |
| 44 | 借鉴其「8 人淘汰 + 血量不可逆」 | 用多人淘汰制制造持续压迫感，让存活本身成为成就 | 后期紧张感与吃鸡快感 |
| 45 | 借鉴其「失败转化为连败金 + 利息」 | 让劣势方有资源补偿和恢复路径，避免开局失误即挂机 | 提升留存与公平感 |
| 46 | 借鉴其「Dota IP 资产降低学习成本」 | 用玩家已熟悉的形象/技能作为棋子基础，把学习成本转移到「组合」而非「认人」 | 更快进入策略核心 |
| 47 | 借鉴其「输在运营而非平台」的教训 | 把「赛季化更新 + 移动端适配 + 新手引导」当作产品级优先项，与玩法同等重要 | 避免玩法胜利但产品失败的命运 |

---

## 第 15 章 来源总清单

### 15.1 A 级：官方 / Wiki / 源码级

| # | 来源 | 支撑内容 |
|---|---|---|
| 1 | [Dota Auto Chess Fandom Wiki: Chess pieces](https://dotaautochess.fandom.com/wiki/Chess_pieces) | 库存 45/30/25/15/10、返还规则、德鲁伊例外 |
| 2 | [Dota Auto Chess Fandom Wiki: Gold](https://dotaautochess.fandom.com/wiki/Gold) | 刷新 2 金、买经验 4 金、锁定、信使金币显示 |
| 3 | [Dota Auto Chess Fandom Wiki: Board](https://dotaautochess.fandom.com/wiki/Board) | 8×8、128×128、1024×1024、前排坦克/刺客跳后排 |
| 4 | [Dota Auto Chess Fandom Wiki: Board（旧版）](https://dotaautochess.fandom.com/wiki/Board?direction=next&oldid=457) | 前两排部署、线性推进 |
| 5 | [Dota Auto Chess Fandom Wiki: Unit Level](https://dotaautochess.fandom.com/wiki/Unit_Level?oldid=1831) | 单位等级公式、对玩家伤害 1+floor(等级/3) |
| 6 | [Dota Auto Chess Fandom Wiki: Classes](https://dotaautochess.fandom.com/wiki/Classes) | 职业羁绊（刺客 15% 350%/450%、骑士护盾、猎人、术士） |
| 7 | [Dota Auto Chess Fandom Wiki: Species](https://dotaautochess.fandom.com/wiki/Species?printable=yes) | 种族羁绊（龙、矮人、恶魔、精灵等） |
| 8 | [Dota Auto Chess Fandom Wiki: Warlocks](https://dotaautochess.fandom.com/wiki/Warlocks?diff=prev&oldid=2043) | 术士自制吸血机制 |
| 9 | [Dota Auto Chess Fandom Wiki: Items](https://dotaautochess.fandom.com/wiki/Items?printable=yes) | 野怪刷新表、等级、回合 |
| 10 | [Namu wiki: DOTA AUTO CHESS](https://en.namu.wiki/w/DOTA%20AUTO%20CHESS) | 野怪回合、1/2/3 与 5 倍数回合规则 |
| 11 | [Namu wiki: DOTA AUTO CHESS / 영웅](https://d.namu.moe/w/DOTA%20AUTO%20CHESS/%EC%98%81%EC%9B%85) | 全集棋子、概率表、双版本羁绊表、源码级脚注、SSR、阵容克制 |
| 12 | [Wikipedia: Dota Auto Chess](https://en.wikipedia.org/wiki/Dota_Auto_Chess) | 定义、8 人、信使、共享池、攻防分离 |
| 13 | [Liquipedia: Dota Auto Chess](https://liquipedia.net/dota2/Dota_Auto_Chess) | 品类开创、auto battler 命名、自动战斗 |
| 14 | [百度百科：刀塔自走棋](https://baike.baidu.com/item/%E5%88%80%E5%A1%94%E8%87%AA%E8%B5%B0%E6%A3%8B/23285262) | 信使 100 血、蓝量=金币、失败扣血、后期摆位 |
| 15 | [Dota2 官网：伤害类型介绍](https://www.dota2.com.cn/info/20131024/152162.shtml) | 物理/魔法/纯粹等伤害类型与减免交互 |

### 15.2 B 级：媒体拆包 / 数据库

| # | 来源 | 支撑内容 |
|---|---|---|
| 16 | [Newzoo: Auto Chess Mod Boosts Dota 2 Player Base by 23%](https://newzoo.com/resources/blog/auto-chess-mod-boosts-dota-2s-core-pc-player-base-by-23-in-two-months-and-spawns-new-genre) | 4 人团队、700 万下载、30 万峰值、+23% |
| 17 | [PC Games Insider: So, what is Auto Chess?](https://www.pcgamesinsider.biz/feature/69236/so-what-is-auto-chess/news/71776/where-will-you-connect-with-the-industry-next-year-join-the-steel-media-2021-world-tour/) | 上线日期、麻将灵感、400/700/800 万用户、50+ 棋子 |
| 18 | [PC Games Insider: 400 万用户新闻](https://www.pcgamesinsider.biz/news/68550/unofficial-dota-spin-off-auto-chess-is-far-more-popular-than-card-game-artifact/news/71776/where-will-you-connect-with-the-industry-next-year-join-the-steel-media-2021-world-tour/) | Workshop 4,442,984 用户、60,740 峰值 |
| 19 | [Vice: One of the Biggest Games in the World Is a Mod of a Mod](https://www.vice.com/en/article/one-of-the-biggest-games-in-the-world-is-a-mod-of-a-mod/) | 87 万同时在线中 31 万玩自走棋 |
| 20 | [OneEsports: Dota 2 reaches 1M concurrent](https://www.oneesports.gg/dota2/dota-2-reaches-1-million-concurrent-players-reclaims-spot-as-most-played-game-on-steam/) | 100 万同时在线、520 万订阅 |
| 21 | [新浪电竞：DOTA2 核心 PC 玩家激增 23%](http://dj.sina.com.cn/article/hvhiqaw9991004.shtml) | 30 万峰值、Twitch 240 万小时、语言分布 |
| 22 | [4Gamers：刀塔自走棋爆红](https://www.4gamers.com.tw/news/detail/37980/dota-2-player-base-is-the-highest-its-been-in-2-years-due-to-the-auto-chess) | 1 月 20 万在线、927,664 峰值 |
| 23 | [Esports Tales: 羁绊与棋子清单](https://www.esportstales.com/dota-2/auto-chess-class-and-species-hero-synergy-list) | 费用、羁绊、棋子分类 |
| 24 | [Esports Tales: Item drop rate by wave](https://www.esportstales.com/dota-2/auto-chess-item-drop-rate-by-wave) | 各回合掉 0–6 件装备概率 |
| 25 | [SGamer：每波野怪装备爆率研究](http://www.sgamer.com/news/201904/29610.html) | 掉率表、期望值、打野站位提示 |
| 26 | [app2top：mod 带动 Dota 2 用户回归](https://app2top.ru/industry/pol-zovatel-skij-mod-dota-auto-chess-vernul-v-dota-2-chetvert-auditorii-teper-iz-nego-sdelayut-mobil-nuyu-igru-138541.html) | 700 万下载、30 万峰值、1710 万小时 |
| 27 | [Redington: Dota Auto Chess 档案](https://redington-cybersport.com/wiki/games/dota-auto-chess/) | 基础收入、利息、连胜、mod 局限 |
| 28 | [GameSpot: Underlords Review](https://www.gamespot.com/reviews/dota-underlords-review/1900-6417419/) | 自动战斗观赏性（同类佐证） |
| 29 | [Destructoid: 被遗弃的 Valve 游戏](https://www.destructoid.com/i-cant-believe-this-abandoned-valve-game-still-has-players-and-is-fun-4-years-later/) | 2019-06 上线、热度周期、品类描述 |
| 30 | [GINX: Wherefore art thou, autobattlers?](https://www.ginx.tv/en/wherefore-art-thou-autobattlers) | 品类兴衰、Drodo Epic 独占独立版 |

### 15.3 C 级：社区攻略 / 玩家媒体

| # | 来源 | 支撑内容 |
|---|---|---|
| 31 | [GameRes 游资网：刀塔自走棋分析及改进预测](https://www.gameres.com/forum/t/840407) | 麻将本质、共享池分析、卡池类型对比、信使拆分建议、8×8 战场、改进方向 |
| 32 | [九游：羁绊效果有哪些](https://www.9game.cn/news/2882017.html) | 线性/非线性羁绊分类、战士/兽人/地精/亡灵/工匠/巨魔/术士/猎人/野兽效果 |
| 33 | [九游：怎么加金钱规则详解](https://www.9game.cn/news/2801555.html) | 5 金基础、利息 10+1 上限 5、连胜连败 +3、胜利 +1 |
| 34 | [九游：金钱计算公式](https://www.9game.cn/news/2805507.html) | 利息计算口径、卖血运营 |
| 35 | [九游：新手进阶玩法攻略](https://www.9game.cn/daota/2802607.html) | 升级经验表、320 金预算、金币上限 100、E 卖卡 |
| 36 | [九游：羁绊效果汇总（英雄属性）](https://9game.cn/news/2768350.html) | 野兽/龙/人类/恶魔/精灵/娜迦/矮人/战士/猎人/刺客/术士/法师/骑士/萨满效果 |
| 37 | [新浪 iask：全职业技能介绍](https://iask.sina.com.cn/b/new4V0jXcWJYEx.html) | 德鲁伊/战士/猎人/骑士/刺客/术士/法师/萨满效果 |
| 38 | [golink：职业 BUFF 怎么触发](https://www.golink.cn/news/p93199/) | 法师/猎人/刺客/骑士/术士/萨满及累计实际效果 |
| 39 | [17173：新手快速入门攻略](https://newgame.17173.com/content/04302019/101759295.shtml) | 升级经验/金币表、5 金=4 XP、320 金总量 |
| 40 | [SteamXO：地精流阵容与技巧](https://www.steamxo.com/2019/01/24/546244) | 4–10 级经验表、跳费时机 |
| 41 | [豌豆荚：升级经验机制](https://www.wandoujia.com/apps/7932921/5985576343633877488.html) | 每级经验翻倍规则、7 级后 +8 |
| 42 | [17173：棋子基础数据介绍](https://dota2.17173.com/news/02172019/203616271.shtml) | 护甲公式、魔抗补数乘法、吸血 |
| 43 | [游戏狗：护甲机制介绍](http://www.gamedog.cn/pc/a/2564240.html) | 减伤公式、225 上限、有效生命 |
| 44 | [17173：伤害类型介绍](https://news.17173.com/z/zzq/content/07092019/113545554.shtml) | 三伤害类型、魔抗为 0、3 法/6 法增伤 |
| 45 | [3DM：野怪介绍](https://ol.3dmgame.com/gl/36860.html) | 各回合野怪组成与等级 |
| 46 | [BUFF/电竞GO：快速上手攻略](https://buff.163.com/news/6240) | 信使 100 血/蓝量=金币、五级棋子每种 9 枚、早期伤害规则 |
| 47 | [九游：新手攻略（升星）](https://www.9game.cn/news/2770764.html) | 3 缺 1 / 9 缺 1 升星说法 |
| 48 | [九游：为什么叫自走棋](https://www.9game.cn/wenda/343235.html) | 自走棋命名来源（自动寻路） |
| 49 | [业百科/新浪：什么叫自走棋](https://yyk.iask.sina.com.cn/q/87HATPyTybGV.html) | 命名来源、版权争论、同类游戏扩散 |
| 50 | [TapTap：光羽刺站位分析](https://m.taptap.cn/moment/132214118970033902) | 8×8 横向四区、卡位、斜向吸引、刺客被截 |
| 51 | [ wywyx：装备机制介绍](https://www.wywyx.com/gonglue/202403/466567_2.html) | 战利品代币、合成公式、同名不叠加、6 件上限 |
| 52 | [新浪问答：刺客怕什么](https://yyk.iask.sina.com.cn/q/86RJjsUxlxKR.html) | 刺客克制关系、刃甲反伤 |
| 53 | [202down：dota 自走棋为啥不火了](https://m.202down.com/news/5628.html) | 准入门槛、平衡、更新慢、移动端缺失、电竞化挫败 |
| 54 | [南华早报 Abacus：Auto battler war](https://mcdn.i-scmp.com/abacus/who-what/what/article/3028269/auto-battlers-started-dota-auto-chess-and-now-valve-and-riot) | 品类战争、TFT/Underlords/Auto Chess 竞争 |
| 55 | [Arkansas Democrat Gazette](https://alpha.arkansasonline.com/news/2019/jul/15/game/) | TFT 人气约为 Underlords 4 倍 |
| 56 | [Android Authority: Auto Chess beginner's guide](https://www.androidauthority.com/auto-chess-beginners-guide-996654/) | 13 races 英文口径、棋子费用 |
| 57 | [GRYOnline: Synergie](https://www.gry-online.pl/poradniki/dota-auto-chess/synergie/z1186aa) | 职业羁绊更重要、同名只算一个 |
| 58 | [gamepressure: Synergies](https://www.gamepressure.com/dota-auto-chess/synergies/z0bd4f) | 同上（英文版） |
| 59 | [微信小黑盒文：羁绊系统](http://mp.weixin.qq.com/s?__biz=MzU2NjQ4MDUxMg==&mid=2247490053&idx=2&sn=02022bf55d0d9a2f49de5fe66ae2fefa) | 14 种族 + 11 职业清单、档位叠加规则 |
| 60 | [Auto Chess Origin 日 Wiki：伤害计算式](https://wikiwiki.jp/autochessmb/%E3%83%80%E3%83%A1%E3%83%BC%E3%82%B8%E8%A8%88%E7%AE%97%E5%BC%8F) | 三伤害类型、护甲减伤表、对玩家伤害简化 |
| 61 | [游民星空：野怪等级及装备掉落几率](https://page.sm.cn/blm/midpage-317/index?id=10_65f81fe602b82b1bcd5139da28af2e5e) | 装备等级对应物品、野怪等级掉落表 |
| 62 | [373down：最多多少人口](https://m.373down.com/news/3912.html) | 16 人口上限、升级经验、野怪回合升级时机 |
| 63 | [九游：全种族羁绊汇总](https://www.9game.cn/news/2807411.html) | 全棋子/全种族羁绊图 |
| 64 | [Blackally: Underlords Review](https://www.blackally.net/dota-underlords-review-auto-chess-is-here-to-stay/) | 2★≈2×/3★≈4× 社区倍率口径 |
| 65 | [九游：全棋子表（2807411#1）](https://www.9game.cn/news/2807411.html#1) | 全棋子名/价格/种族/职业清单 |
| 66 | [畅游星海：英雄技能查询工具](http://ackurdeeve.com/dota2chessheroes.html) | 各棋子 1/2/3★ 三维、技能效果、羁绊成员 |
| 67 | [畅游星海：物品合成查询工具](https://www.ackurdeeve.com/dota2chessitems.html) | 成装等级与效果 |
| 68 | [3DM：自走棋合成公式](https://m.3dmgame.com/ol/abcd/gl/45123.html) | 19 件成装合成树 |
| 69 | [新浪 iask：装备合成配方](https://yyk.iask.sina.com.cn/q/10gOTvv6pY3T.html) | 合成公式交叉验证 |
| 70 | [九游：装备合成表](https://www.9game.cn/news/9671572.html) | 合成公式交叉验证 |
| 71 | [3DM：自走棋装备合成（含操作规则）](https://ol.3dmgame.com/gl/49405.html) | 右键合成、不可拆卸、囤散件 |
| 72 | [游民星空：全棋子技能介绍](https://gl.ali213.net/html/2019-3/315141_4.html) | 末日/船长/光法/NEC/干扰者/美杜莎技能 |
| 73 | [3loumao：入门至精通攻略](https://game.3loumao.org/572781013) | 各费棋子适配体系 |
| 74 | [GamingScan: Auto Chess Tier List](https://www.gamingscan.com/auto-chess-tier-list/) | 熊德召唤物强度、Io 万能卡特性 |
| 75 | [NGA：全英雄图鉴速查表](https://ngabbs.com/read.php?tid=16502979&topid=324186790&page=1&rand=837) | 羁绊与棋子对照速查 |
| 76 | [九游：棋子介绍（属性基数）](https://www.9game.cn/wenda/345081_2.html#2) | 各棋子护甲/魔抗/攻速/买卖价 |
| 77 | [九游：装备合成表介绍（操作细节）](https://www.9game.cn/wenda/328188.html?ch=UKY_24) | 自动合成规则、避免误合成 |
| 78 | [斗鱼鱼吧：自走棋术语黑话](https://yuba.douyu.com/postDetail/1171644891436990048) | 棋子简称、种族别称 |

### 15.4 来源统计

| 级别 | 数量 |
|---|---|
| A 官方/Wiki/源码级 | 15 |
| B 媒体拆包/数据库 | 15 |
| C 社区攻略/玩家媒体 | 48 |
| **合计** | **78** |

> 本手册每个关键数字均在上述来源中可追溯；同一数字出现多口径时已在正文并列展示并注明「按所用版本快照取值」。

