# 数据分析进度记录

## 1. 数据读取

- **consumer_trends.csv**：包含 6 个商品，字段为 Product_ID、Search_Volume、Daily_Sales_Velocity。
- **warehouse_stock.json**：包含 6 个商品，字段为 Product_ID、Current_Stock。
- 两份数据通过 Product_ID 进行关联。

## 2. 数据清洗

- 确认两个数据源的 Product_ID 集合完全一致（P1001–P1006），无缺失或多余记录。
- CSV 使用 DictReader 解析，自动处理表头和空格。
- JSON 使用 json.load 标准解析。
- 无需额外清洗步骤。

## 3. 跨表关联与计算

- 按 Product_ID 将 CSV 与 JSON 关联。
- 计算公式：Days_Remaining = Current_Stock / Daily_Sales_Velocity

| Product_ID | Current_Stock | Daily_Sales_Velocity | Search_Volume | Days_Remaining |
|------------|---------------|----------------------|---------------|----------------|
| P1001      | 500           | 100                  | 6200          | 5.0            |
| P1002      | 200           | 80                   | 4800          | 2.5            |
| P1003      | 3000          | 300                  | 8300          | 10.0           |
| P1004      | 6000          | 1000                 | 9100          | 6.0            |
| P1005      | 100           | 10                   | 5300          | 10.0           |
| P1006      | 1200          | 50                   | 7600          | 24.0           |

## 4. 异常检测

高危断货商品筛选条件：
- Search_Volume > 5000 **且** Days_Remaining < 7

结果：
- **P1001**：Search_Volume=6200，Days_Remaining=5.0 → 触发预警
- **P1004**：Search_Volume=9100，Days_Remaining=6.0 → 触发预警

共 2 个商品触发预警。

## 5. 产出物

- `analysis.py`：数据处理与分析脚本。
- `alert.txt`：预警报告，包含触发预警的商品 ID 及可用天数（保留一位小数）。
