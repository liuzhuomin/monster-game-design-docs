# -*- coding: utf-8 -*-
"""v12 PVE 副本：波次战力与掉落期望复算（所有数值由此脚本产出，可重跑核对）。
口径：单卡战力 C(c,s)=d(c,s)×10，d 为 v8 §2.2 道行伤害；满血英雄100=10 道行当量。
波次修正：小兵×1.0 / 精英×1.30 / Boss×1.60；Boss 阶段 P1/P2/P3=1.00/1.35/1.80。
"""
import math
D = {1:{1:1,2:3,3:5}, 2:{1:1,2:3,3:5}, 3:{1:2,2:4,3:6},
     4:{1:3,2:5,3:7}, 5:{1:4,2:6,3:8}}
def C(c,s): return D[c][s]*10
WAVE_MOD = {"小兵":1.0,"精英":1.30,"Boss":1.60}
BOSS_PHASE = {1:1.00,2:1.35,3:1.80}
def wpow(cards,kind): return round(sum(C(*x) for x in cards)*WAVE_MOD[kind])
def bpow(cards,ph): return round(sum(C(*x) for x in cards)*WAVE_MOD["Boss"]*BOSS_PHASE[ph])
FEE={"白":1,"绿":2,"蓝":3,"紫":4,"橙":5}
def cc(col,st): return (FEE[col],st)

# 8 副本：小兵2波 / 精英1波 / Boss(3阶段)。卡牌费用星级按真实卡库匹配道统。
DG=[
 dict(id="D1",name="蓬莱渡迷津",theme="寻仙·召唤/持续",tier=1,unlock="默认",
  small=[cc("白",1),cc("白",1),cc("绿",1)],
  elite=[cc("绿",2),cc("蓝",1),cc("蓝",1)],
  boss=[cc("橙",1),cc("紫",2),cc("蓝",2)]),
 dict(id="D2",name="崆峒问道台",theme="问道·禅定/符箓",tier=2,unlock="默认",
  small=[cc("白",1),cc("白",1),cc("绿",1)],
  elite=[cc("绿",2),cc("蓝",1),cc("紫",1)],
  boss=[cc("橙",2),cc("紫",2),cc("蓝",2)]),
 dict(id="D3",name="干将铸剑炉",theme="铸剑·剑意/反伤",tier=3,unlock="默认",
  small=[cc("白",1),cc("绿",1),cc("绿",1)],
  elite=[cc("绿",2),cc("蓝",2),cc("紫",1)],
  boss=[cc("橙",2),cc("紫",2),cc("紫",2),cc("白",1)]),
 dict(id="D4",name="淮南丹霞洞",theme="炼丹·治疗/化形",tier=4,unlock="默认",
  small=[cc("白",1),cc("绿",1),cc("绿",1)],
  elite=[cc("蓝",2),cc("蓝",1),cc("紫",1)],
  boss=[cc("橙",2),cc("紫",3),cc("蓝",3)]),
 dict(id="D5",name="焚天血狱",theme="魔·血祭/剑意",tier=5,unlock="成就/付费",
  small=[cc("绿",1),cc("绿",1),cc("蓝",1)],
  elite=[cc("蓝",2),cc("紫",1),cc("紫",1)],
  boss=[cc("橙",2),cc("橙",1),cc("紫",3),cc("蓝",2)]),
 dict(id="D6",name="九霄雷泽",theme="神·雷法/爆发",tier=6,unlock="成就/付费",
  small=[cc("绿",1),cc("蓝",1),cc("蓝",1)],
  elite=[cc("蓝",2),cc("紫",2),cc("紫",1)],
  boss=[cc("橙",3),cc("橙",1),cc("紫",3),cc("蓝",2)]),
 dict(id="D7",name="幽都鬼门",theme="鬼·魂道/召唤",tier=7,unlock="成就/付费",
  small=[cc("绿",1),cc("蓝",1),cc("蓝",1)],
  elite=[cc("蓝",2),cc("紫",2),cc("紫",1)],
  boss=[cc("橙",3),cc("橙",2),cc("紫",3),cc("蓝",2)]),
 dict(id="D8",name="傩神咒坛",theme="巫·咒印/雷法",tier=8,unlock="成就/付费",
  small=[cc("蓝",1),cc("蓝",1),cc("紫",1)],
  elite=[cc("紫",2),cc("紫",2),cc("橙",1)],
  boss=[cc("橙",3),cc("橙",3),cc("紫",3),cc("蓝",2)]),
]

DROP={"小兵":{"skill":0.25,"equip":0.15,"crystal":1,"gold":2},
      "精英":{"skill":0.60,"equip":0.45,"crystal":3,"gold":6},
      "Boss":{"skill":1.00,"equip":1.00,"crystal":6,"gold":15}}
def clear_expect(waves):
    e={"skill":0.0,"equip":0.0,"crystal":0,"gold":0}
    for wt,n in waves:
        for k in ("skill","equip"): e[k]+=DROP[wt][k]*n
        e["crystal"]+=DROP[wt]["crystal"]*n; e["gold"]+=DROP[wt]["gold"]*n
    return e

print("="*112)
print("表A 单卡战力 C(c,s)=d(c,s)×10")
for c in range(1,6):
    print("  %s费(费%d): "%(["白","绿","蓝","紫","橙"][c-1],c)+"  ".join("%d★=%d"%(s,C(c,s)) for s in (1,2,3)))
print("="*112)
print("表B 波次强度曲线（玩家推荐构筑 = Boss P1×1.10）")
print("%-4s%-12s%-18s%-6s%-8s%-8s%-8s%-8s%-9s%-9s%-9s"%(
      "本","副本","主题","解锁","小兵/波","精英","BossP1","BossP3","推荐构筑","P1/玩家","P3/玩家"))
for g in DG:
    sm=wpow(g["small"],"小兵"); el=wpow(g["elite"],"精英")
    b1=bpow(g["boss"],1); b3=bpow(g["boss"],3)
    rec=round(b1*1.10)
    print("%-4s%-12s%-18s%-6s%-8s%-8s%-8s%-8s%-9s%-9.2f%-9.2f"%(
        g["id"],g["name"],g["theme"],g["unlock"],sm,el,b1,b3,rec,b1/rec,b3/rec))
print("="*112)
print("表C 单场通关掉落期望（2 小兵波 + 1 精英波 + 1 Boss[含3阶段]）")
waves=[("小兵",2),("精英",1),("Boss",1)]
e=clear_expect(waves)
print("  技能卡 %.2f 张 | 装备卡 %.2f 张 | 命数结晶 %d 枚 | 金币 %d"%(e["skill"],e["equip"],e["crystal"],e["gold"]))
for wt,n in waves:
    print("    %s×%d: 技能 %.2f / 装备 %.2f / 结晶 %d / 金币 %d"%(
        wt,n,DROP[wt]["skill"]*n,DROP[wt]["equip"]*n,DROP[wt]["crystal"]*n,DROP[wt]["gold"]*n))
print("="*112)
print("表D 命数结晶补星成本（全品质3★=9张1★当量）")
for col,stk,fee in [("白",9,1),("绿",6,2),("蓝",4,3),("紫",3,4),("橙",3,5)]:
    print("  %s费%d: 库存%d → 补%d枚"%(col,fee,stk,max(0,9-stk)))
print("="*112)
print("表E 构筑达成所需场次（单场期望11枚结晶，目标=补星成本）")
for col,need in [("绿",3),("蓝",5),("紫",6),("橙",6)]:
    runs=math.ceil(need/11)
    print("  %s卡上3★需%d枚 → 约%d次通关（含Boss全清）"%(col,need,runs))
