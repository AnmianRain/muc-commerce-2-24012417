from pathlib import Path

import pandas as pd


def answer_question(base_dir: Path, question: str) -> str:
    data_dir = base_dir / "data"
    metrics_df = pd.read_csv(data_dir / "overall_metrics.csv", encoding="utf-8-sig")
    category_df = pd.read_csv(data_dir / "category_analysis.csv", encoding="utf-8-sig")
    segment_df = pd.read_csv(data_dir / "segment_analysis.csv", encoding="utf-8-sig")
    metrics = dict(zip(metrics_df["指标"], metrics_df["数值"]))
    normalized = question.replace(" ", "").lower()

    if any(word in normalized for word in ["多少用户", "用户数", "总用户"]):
        return f"数据集中共有{int(metrics['用户数']):,}名用户。"
    # TODO 4-1：补充“流失率”“偏好品类”“生命周期风险”和“订单”四类问答。
    # 每个回答都必须引用data目录中已经计算的指标，不得编造数值。
    if any(word in normalized for word in ["流失率", "流失多少", "流失人数", "流失情况"]):
        churn_cnt = int(metrics["流失人数"])
        churn_rate = metrics["流失率"]
        return f"总体流失用户共 {churn_cnt} 人，整体流失率为 {churn_rate:.1%}。"

        # 3. 偏好品类类
    if any(word in normalized for word in ["品类最多", "哪个品类", "偏好品类", "最多用户的品类"]):
        top_category = category_df.loc[category_df["用户数"].idxmax()]
        return f"用户最多的偏好品类是「{top_category['PreferedOrderCat']}」，共 {int(top_category['用户数'])} 名用户。"

        # 4. 生命周期风险类
    if any(word in normalized for word in ["风险最高", "流失最高", "哪个阶段", "生命周期风险"]):
        highest_risk = segment_df.loc[segment_df["流失率"].idxmax()]
        return f"流失风险最高的生命周期阶段是「{highest_risk['TenureGroup']}」，该阶段流失率达 {highest_risk['流失率']:.1%}。"

        # 5. 订单情况类
    if any(word in normalized for word in ["平均订单", "订单数", "订单均值", "订单中位数"]):
        avg_order = metrics["平均订单数"]
        median_order = metrics["订单数中位数"]
        return f"用户平均订单数为 {avg_order:.2f} 单，订单数中位数为 {int(median_order)} 单。"

    return (
        "基础问答尚未完成。目前只能回答总用户数；请继续完成TODO 4-1。"
        "请换一种更具体的问法。"
    )
