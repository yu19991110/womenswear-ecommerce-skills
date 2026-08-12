# 典型需求示例

## 店铺定位

用户说：

> 我做女装，想走通勤轻熟风，价格 199-399，帮我做一个店铺定位。

识别：

- intent：`role_positioning`
- 输出：`positioning_plan`
- 读取：`knowledge/audience-and-positioning.md`

## 新品测款

用户说：

> 我有一批夏季连衣裙，库存 500 件，想在抖音先测款，帮我排一个 7 天计划。

识别：

- intent：`new_product_launch`
- 输出：`launch_sop`
- 读取：`sop/new-product-launch.md`

## 详情页优化

用户说：

> 这条小个子半身裙点击还行，但是转化低，帮我优化主图和详情页。

识别：

- intent：`listing_optimization`
- 输出：`listing_optimization`
- 读取：`sop/listing-content.md`

## 短视频脚本

用户说：

> 给我写 5 条小红书种草笔记，主题是梨形身材夏天显瘦穿搭。

识别：

- intent：`content_script`
- 输出：`content_script`
- 读取：`knowledge/platform-playbook.md`

## 数据诊断

用户说：

> 最近店铺流量没变，但是成交下滑，帮我分析原因。

识别：

- intent：`data_diagnosis`
- 输出：`data_diagnosis`
- 读取：`knowledge/metrics-diagnosis.md`

## 客服话术

用户说：

> 买家总问这件衬衫透不透、怎么选码，帮我写客服话术。

识别：

- intent：`customer_service_conversion`
- 输出：`service_script`
- 读取：`knowledge/category-operations.md`

## 高级运营操盘

用户说：

> 我想用顶尖运营的思维，帮我做一个女装店铺 30 天增长操盘方案，现在问题是有流量但转化低，库存也有压力。

识别：

- intent：`advanced_operations`
- 输出：`operator_control_plan`
- 读取：`knowledge/operator-thinking.md`、`sop/annual-growth-map.md`、`sop/merchandise-control.md`、`sop/profit-inventory-control.md`

## 爆款飞轮

用户说：

> 我有一条连衣裙数据不错，想打成爆款，帮我按运营大神的方式拆一下飞轮。

识别：

- intent：`advanced_operations`
- 输出：`operator_control_plan`
- 读取：`sop/bestseller-flywheel.md`、`sop/content-commerce-command.md`、`sop/paid-organic-coordination.md`

## 月度经营报表

用户说：

> 帮我写一份女装店铺 6 月经营月报，给老板看，重点说清楚 GMV 增长但利润不高的原因。

识别：

- intent：`reporting_visualization`
- 输出：`visual_report_plan`
- 读取：`knowledge/reporting-and-visualization.md`、`sop/business-report-writing.md`

## PPT 可视化汇报

用户说：

> 我要做一份 618 大促复盘 PPT，帮我设计页面结构和每页图表。

识别：

- intent：`reporting_visualization`
- 输出：`visual_report_plan`
- 读取：`sop/ppt-visual-report.md`、`templates/ppt-report-outline.template.md`

## 运营看板

用户说：

> 帮我设计一个女装店铺日常运营看板，要能看商品、内容、投放和库存。

识别：

- intent：`reporting_visualization`
- 输出：`visual_report_plan`
- 读取：`sop/dashboard-design.md`

## 投放复盘报表

用户说：

> 本周抖音投放花费上升但 ROI 下降，帮我写一份复盘报告。

识别：

- intent：`reporting_visualization`
- 输出：`visual_report_plan`
- 读取：`knowledge/reporting-and-visualization.md`、`sop/business-report-writing.md`、`sop/paid-organic-coordination.md`

## 市场需求挖掘

用户说：

> 帮我挖掘小个子通勤女装最近有哪些消费者真实需求，先不要直接推荐商品。

识别：

- intent：`market_demand_mining`
- 输出：`market_demand_report`
- 读取：`skills/mine-market-demand-signals/SKILL.md`

## 合成消费者价格测试

用户说：

> 用固定二万人市场测试这款可拆卸防晒衬衫，看看 159、199、239 三个价格的接受度。

识别：

- intent：`synthetic_consumer_market`
- 输出：`synthetic_market_report`
- 读取：`skills/simulate-synthetic-consumer-market/SKILL.md`

## 商品商业验证

用户说：

> 这款大码通勤西装到底值不值得开发？帮我查竞品、供应链和退货风险并给等级。

识别：

- intent：`product_opportunity_validation`
- 输出：`product_opportunity_decision`
- 读取：`skills/validate-product-opportunity/SKILL.md`

## 完整选品流程

用户说：

> 从公开需求挖掘开始，经过二万人虚拟市场测试，再给我最终开发判断，三个技能一起调用。

识别：

- intent：`full_market_selection_pipeline`
- 输出：`full_market_selection_report`
- 顺序：`market_demand_mining` → `synthetic_consumer_market` → `product_opportunity_validation`

## 淘宝推广计划

用户说：

> 我有一款新品连衣裙，想用万相台无界做淘宝推广，帮我搭一个 7 天测款计划。

识别：

- intent：`taobao_promotion`
- 输出：`taobao_promotion_plan`
- 读取：`knowledge/taobao-paid-promotion.md`、`sop/taobao-promotion-sop.md`、`templates/taobao-promotion-brief.template.json`

## 推广 ROI 诊断

用户说：

> 淘宝推广最近 ROI 下降，点击成本上升，帮我判断怎么调计划。

识别：

- intent：`taobao_promotion`
- 输出：`taobao_promotion_plan`
- 读取：`knowledge/taobao-paid-promotion.md`、`sop/taobao-promotion-sop.md`、`knowledge/metrics-diagnosis.md`
