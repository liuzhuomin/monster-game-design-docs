# -*- coding: utf-8 -*-
"""v8 双血载体 + 失败扣血公式 + 全品质3星 复算脚本
运行: python calc_双血扣血.py
所有输出数字用于 11-双血载体与扣血公式.md
"""
from math import floor

def show(title):
    print("=" * 74)
    print(title)

# ---------- 1. 双血载体换算 ----------
show("1. 双血载体：战斗血 HP_b vs 道行 T")
HP_B_MAX = 100          # 英雄面板最大生命（卡库基准）
T_MAX = 100             # 道行初始值（与 Dota 100 血对齐）
LAMBDA = 20             # 展示换算率：1 道行 = 20 战斗血当量
print(f"HP_b_max = {HP_B_MAX};  T_max = {T_MAX};  Lambda = {LAMBDA} 战斗血当量/道行")
print(f"满血英雄战斗血当量 = {HP_B_MAX}/{LAMBDA} = {HP_B_MAX//LAMBDA} 道行")
print("规则：战斗血归零=本场负(不淘汰)；道行归零=淘汰；两者不自动互转")

# ---------- 2. 失败扣血公式 ----------
show("2. 失败扣血 f(敌方存活卡) = max(1, round(phi * S * (1-r)))")

# 单卡道行伤害 d(c,s) = 1 + floor((c-1)/2) + 2(s-1) + [c>=4]
def d(cost, star):
    return 1 + (cost - 1)//2 + 2*(star - 1) + (1 if cost >= 4 else 0)

print("d(c,s) = 1 + floor((c-1)/2) + 2(s-1) + [cost>=4]")
print("       c\\s |   1★ |   2★ |   3★")
for c in range(1, 6):
    print(f"       {c}费  |  {d(c,1):3d} |  {d(c,2):3d} |  {d(c,3):3d}")

# 分时期系数 phi
PHASE = {(1,10): 1.0, (11,30): 1.0, (31,36): 1.25}
def phase_factor(rd):
    for (a,b),v in PHASE.items():
        if a <= rd <= b:
            return v, ("早期" if rd<=10 else "中期" if rd<=30 else "决赛")
    return 1.0, "未知"

# 早期每卡固定1点（卖血便宜），用 d_early
def d_early(cost, star):
    return 1

def D(cards, rd, r=0.0):
    """cards: [(cost,star),...] 只含存活卡; rd:回合; r:守方道统减伤"""
    early = rd <= 10
    f = d_early if early else d
    S = sum(f(c,s) for c,s in cards)
    phi, pname = phase_factor(rd)
    raw = phi * S * (1 - r)
    final = max(1, floor(raw + 0.5))   # 四舍五入 + 下限1
    return final, S, phi, pname, raw

# ---- 6个数值算例 ----
examples = [
    ("例1 早期·3白卡铺场",      [(1,1),(1,1),(1,1)],                              3,  0.00),
    ("例2 中期·2绿2蓝成型",     [(2,2),(2,2),(3,1),(3,1)],                        15, 0.00),
    ("例3 中期·紫橙主力",       [(4,2),(5,2),(3,3)],                              22, 0.00),
    ("例4 决赛·9卡满编",        [(1,1),(1,1),(2,2),(2,2),(3,2),(3,2),(4,3),(4,3),(5,3)], 33, 0.00),
    ("例5 中期·道统减伤30%",    [(4,2),(5,2),(3,3)],                              22, 0.30),
    ("例6 后期·单橙3★碾压",    [(5,3)],                                          28, 0.00),
]
show("6 个数值算例（Python 复算）")
for name, cards, rd, r in examples:
    fin, S, phi, pname, raw = D(cards, rd, r)
    detail = " + ".join(f"{d(c,s)}({c}费{s}★)" if rd>10 else "1" for c,s in cards)
    print(f"\n  {name}  [第{rd}回合·{pname}]")
    print(f"    存活卡 n={len(cards)}；明细 = {detail}")
    print(f"    S = {S};  phi = {phi};  r = {r}")
    print(f"    raw = {phi} * {S} * (1-{r}) = {raw:.4f}")
    print(f"    D = max(1, round(raw)) = {fin}  → 守方道行 {T_MAX} → {T_MAX-fin}")

# ---------- 3. 全品质3星库存方案 ----------
show("3. 全品质3★：库存递减 + 道行结晶补足")
# 3★ = 9张同名1★当量; 同名库存不足9时, 用结晶按 1结晶=1张1★当量补
inv = {1:9, 2:6, 3:4, 4:3, 5:3}
crystal = {c: 9 - inv[c] for c in range(1,6)}
print("品质 费用 每卡种库存 3★需同名1★ 需补结晶 倍率")
for c in range(1,6):
    print(f"  {c}费  {c}    {inv[c]:2d}      9        {crystal[c]:2d}    x3.24")
print("池中总张数 =", sum(inv[c]*24 for c in range(1,6)), "(每品质24卡种)")
print("橙卡旧规则「3张满星x2.4」废除，统一9张1★当量x3.24")
# 稀缺性三锁量化
show("3b. 稀缺性三把锁")
print("锁1 商店9级概率: 1费5% 2费15% 3费30% 4费35% 5费15%")
print("锁2 等级门槛: 紫LV5起 / 橙LV7起；未达门槛权重=0")
print("锁3 道行结晶: 3★需结晶数 = 0/3/5/6/6；结晶仅来自PVE野怪与奇遇")
# 道行结晶供给估算
print("一局结晶供给(估算): 野怪波次 8 波 x 1.5枚 + 奇遇 3 次 x 2枚 = 12+6 = 18枚")
print("=> 橙卡3★需6枚=1/3局全部结晶; 白卡3★需0枚")

# ---------- 4. 排队/时长 ----------
show("4. 排队/时长影响")
ROUNDS, PREP, BATTLE, SETTLE = 36, 30, 12, 3
per = PREP+BATTLE+SETTLE
print(f"单局时长 = {ROUNDS} x ({PREP}+{BATTLE}+{SETTLE})s = {ROUNDS*per/60:.1f} 分钟")
print("匹配等待(8人房): 目标 < 30秒；双血载体不改变单局时长")
print("淘汰回合 = T_max / 平均D:")
for davg in (2,4,6,8):
    print(f"  平均D={davg} -> 淘汰回合 ≈ {T_MAX//davg}")

print("\n复算完成")
