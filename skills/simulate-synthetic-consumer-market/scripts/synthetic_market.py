#!/usr/bin/env python3
"""Create and inspect a deterministic synthetic consumer cohort.

The cohort is a scenario-analysis fixture, not observed market data.
"""

from __future__ import annotations

import argparse
import json
import random
from collections import Counter
from pathlib import Path


INTERESTS = [
    "服装", "美妆", "护肤", "健身", "减脂", "母婴", "宠物", "游戏", "数码",
    "汽车", "露营", "徒步", "旅行", "摄影", "咖啡", "烘焙", "做饭", "家居",
    "收纳", "阅读", "音乐", "办公", "园艺", "钓鱼", "骑行", "跑步", "养生",
    "礼品", "潮玩",
]
PERSONAS = [
    "理性型", "冲动型", "精打细算型", "品质主义型", "颜值驱动型", "品牌驱动型",
    "跟风型", "实用主义型", "尝鲜型", "保守型", "极简主义型", "收藏型",
    "参数党", "口碑党", "达人推荐型", "朋友推荐型",
]
CHANNELS = [
    "淘宝", "天猫", "京东", "拼多多", "抖音", "小红书", "得物", "线下商场",
    "品牌官网", "社区团购", "跨境电商",
]
OCCUPATIONS = [
    "学生", "行政", "教师", "医护", "工程师", "产品经理", "销售", "设计师",
    "个体经营", "自由职业", "制造业职员", "服务业职员", "管理者", "退休",
]
EDUCATION = ["高中及以下", "大专", "本科", "硕士及以上"]
CITIES = {
    1: ["北京", "上海", "广州", "深圳"],
    2: ["杭州", "成都", "武汉", "南京", "苏州", "重庆", "西安", "天津"],
    3: ["合肥", "长沙", "郑州", "青岛", "厦门", "佛山", "东莞", "昆明"],
    4: ["保定", "洛阳", "临沂", "南通", "泉州", "桂林", "赣州", "芜湖"],
    5: ["县域及乡镇"],
}


def clamp(value: float, low: int = 0, high: int = 100) -> int:
    return int(max(low, min(high, round(value))))


def life_stage(age: int, rng: random.Random) -> str:
    if age <= 22:
        return "大学阶段"
    if age <= 26:
        return rng.choices(["初入职场", "恋爱阶段"], [0.7, 0.3])[0]
    if age <= 31:
        return rng.choices(["稳定职业", "恋爱阶段", "新婚阶段", "备孕阶段"], [0.35, 0.2, 0.3, 0.15])[0]
    if age <= 40:
        return rng.choices(["稳定职业", "育儿阶段", "二胎家庭", "职场管理层"], [0.2, 0.4, 0.15, 0.25])[0]
    if age <= 55:
        return rng.choices(["职场管理层", "中产家庭", "育儿阶段"], [0.3, 0.45, 0.25])[0]
    return "空巢家庭"


def make_consumer(index: int, rng: random.Random, version: str) -> dict:
    age = int(round(rng.triangular(18, 68, 34)))
    gender = rng.choices(["女", "男", "其他/未说明"], [0.495, 0.495, 0.01])[0]
    tier = rng.choices([1, 2, 3, 4, 5], [0.12, 0.25, 0.27, 0.21, 0.15])[0]
    city = rng.choice(CITIES[tier])
    stage = life_stage(age, rng)

    occupation_pool = OCCUPATIONS.copy()
    if age <= 22:
        occupation = "学生"
    elif age >= 61:
        occupation = rng.choices(["退休", "自由职业", "个体经营"], [0.75, 0.1, 0.15])[0]
    else:
        occupation = rng.choice([x for x in occupation_pool if x not in {"学生", "退休"}])

    education = rng.choices(EDUCATION, [0.22, 0.27, 0.43, 0.08])[0]
    married_probability = min(0.9, max(0.04, (age - 20) / 35))
    married = rng.random() < married_probability
    marital_status = "已婚" if married else rng.choice(["未婚", "恋爱中"])
    children = 0
    if married and age >= 25:
        children = rng.choices([0, 1, 2, 3], [0.22, 0.53, 0.22, 0.03])[0]
    family_structure = (
        "独居" if not married and rng.random() < 0.45 else
        "夫妻二人" if married and children == 0 else
        "核心家庭" if children > 0 and rng.random() < 0.78 else
        "与父母同住"
    )
    housing = rng.choices(["租住", "自有住房", "与家人同住"], [0.34, 0.45, 0.21])[0]

    tier_factor = {1: 1.45, 2: 1.25, 3: 1.0, 4: 0.82, 5: 0.68}[tier]
    age_factor = 0.72 if age <= 22 else 1.0 if age <= 45 else 0.9
    occupation_factor = {
        "学生": 0.28, "工程师": 1.35, "产品经理": 1.45, "管理者": 1.65,
        "医护": 1.15, "教师": 1.05, "退休": 0.62, "个体经营": 1.2,
    }.get(occupation, 0.95)
    monthly_income = int(round(max(1800, rng.lognormvariate(8.75, 0.48) * tier_factor * age_factor * occupation_factor) / 100) * 100)
    household_income = int(round(monthly_income * rng.uniform(1.0, 2.25) / 100) * 100)
    disposable_income = int(round(household_income * rng.uniform(0.32, 0.62) / 100) * 100)
    monthly_budget = int(round(disposable_income * rng.uniform(0.48, 0.78) / 100) * 100)
    discretionary_budget = int(round(monthly_budget * rng.uniform(0.12, 0.38) / 10) * 10)

    primary_persona = rng.choice(PERSONAS)
    secondary_personas = rng.sample([p for p in PERSONAS if p != primary_persona], k=2)
    persona_bias = {
        "精打细算型": (22, -5, -4, -8, 2, 3, -5, -2, 20, 2, -5, 6),
        "品质主义型": (-8, 22, 5, 2, 4, 12, 4, -2, -5, -8, -4, 4),
        "颜值驱动型": (-3, 2, 2, 28, 0, 5, 8, 10, 2, 0, 5, -3),
        "品牌驱动型": (-5, 5, 30, 2, 0, 8, -4, 8, 0, -4, 0, 4),
        "冲动型": (-5, -3, 0, 5, 0, 0, 10, 10, 12, 8, 30, -25),
        "保守型": (8, 8, 8, -2, 4, 12, -25, -10, -5, -2, -15, 25),
        "参数党": (-2, 10, -5, -4, 25, 10, 5, -8, -5, -5, -10, 8),
        "口碑党": (0, 8, 2, 0, 4, 30, -4, 0, 0, -3, -5, 10),
    }.get(primary_persona, (0,) * 12)
    base = [rng.gauss(52, 16) for _ in range(12)]
    values = [clamp(a + b) for a, b in zip(base, persona_bias)]
    decision_keys = [
        "价格敏感度", "品质敏感度", "品牌敏感度", "颜值敏感度", "功能敏感度", "口碑敏感度",
        "创新接受度", "广告敏感度", "促销敏感度", "退货倾向", "冲动购买指数", "决策谨慎度",
    ]

    interest_count = rng.choices([3, 4, 5, 6, 7], [0.16, 0.29, 0.3, 0.18, 0.07])[0]
    interests = rng.sample(INTERESTS, k=interest_count)
    if children > 0 and "母婴" not in interests and rng.random() < 0.72:
        interests[0] = "母婴"
    channels = rng.sample(CHANNELS, k=4)
    channel_trust = {channel: clamp(rng.gauss(64 if i < 2 else 51, 15)) for i, channel in enumerate(channels)}

    typical_low = max(10, int(round(discretionary_budget * rng.uniform(0.025, 0.08) / 10) * 10))
    typical_high = max(typical_low + 20, int(round(discretionary_budget * rng.uniform(0.12, 0.32) / 10) * 10))
    max_price = max(typical_high, int(round(discretionary_budget * rng.uniform(0.3, 0.72) / 10) * 10))

    return {
        "consumer_id": f"SCM{index:06d}",
        "cohort_version": version,
        "age": age,
        "gender": gender,
        "city": city,
        "city_tier": tier,
        "occupation": occupation,
        "education": education,
        "marital_status": marital_status,
        "family_structure": family_structure,
        "children": children,
        "housing": housing,
        "life_stage": stage,
        "monthly_income": monthly_income,
        "household_income": household_income,
        "disposable_income": disposable_income,
        "monthly_consumption_budget": monthly_budget,
        "discretionary_budget": discretionary_budget,
        "typical_price_band": [typical_low, typical_high],
        "max_acceptable_price": max_price,
        "brand_premium_acceptance": clamp(100 - values[0] + rng.gauss(0, 8)),
        "primary_persona": primary_persona,
        "secondary_personas": secondary_personas,
        "decision_traits": dict(zip(decision_keys, values)),
        "interests": interests,
        "preferred_channels": channels,
        "channel_trust": channel_trust,
    }


def create_cohort(args: argparse.Namespace) -> None:
    if args.count < 1 or args.count > 1_000_000:
        raise SystemExit("--count must be between 1 and 1000000")
    output = Path(args.output).expanduser().resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    rng = random.Random(args.seed)
    with output.open("w", encoding="utf-8", newline="\n") as handle:
        for index in range(1, args.count + 1):
            handle.write(json.dumps(make_consumer(index, rng, args.version), ensure_ascii=False) + "\n")
    print(json.dumps({"output": str(output), "count": args.count, "seed": args.seed, "version": args.version}, ensure_ascii=False))


def inspect_cohort(args: argparse.Namespace) -> None:
    path = Path(args.input).expanduser().resolve()
    counters = {"city_tier": Counter(), "life_stage": Counter(), "primary_persona": Counter()}
    count = 0
    versions = Counter()
    ids = set()
    with path.open("r", encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, 1):
            item = json.loads(line)
            consumer_id = item["consumer_id"]
            if consumer_id in ids:
                raise SystemExit(f"duplicate consumer_id at line {line_no}: {consumer_id}")
            ids.add(consumer_id)
            count += 1
            versions[item["cohort_version"]] += 1
            for key in counters:
                counters[key][str(item[key])] += 1
    result = {"input": str(path), "count": count, "versions": versions, "distributions": counters}
    print(json.dumps(result, ensure_ascii=False, indent=2))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    create = sub.add_parser("create-cohort", help="create a deterministic JSONL cohort")
    create.add_argument("--output", required=True)
    create.add_argument("--count", type=int, default=20000)
    create.add_argument("--seed", type=int, default=20260809)
    create.add_argument("--version", default="SCM-V1.0")
    create.set_defaults(func=create_cohort)
    inspect = sub.add_parser("inspect", help="validate IDs and show selected distributions")
    inspect.add_argument("--input", required=True)
    inspect.set_defaults(func=inspect_cohort)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
