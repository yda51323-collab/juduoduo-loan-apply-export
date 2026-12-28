# 桔多多 · 消费分期借款申请日终导出

桔多多 APP 消费分期借款申请单的日终导出任务，按申请时间落地 CSV，供风控与资金方对账。
每行包含借款人身份信息、收款银行卡、居住地址、申请金额与审批结果。

## 目录

```
src/    导出与字段归一化脚本
data/   日终导出文件
```

## 服务标识

- 品牌：`桔多多`
- 任务名：`juduoduo-loan-apply-export`
- 标识出现在：`README.md`、`src/juduo_loan_export.py` 的 `BRAND` / `JOB_NAME`、
  `data/loan_apply_2026-12-25.csv` 每行的 `brand` 字段

## 使用

```bash
python -m src.juduo_loan_export --in data/raw_apply.json --out data/loan_apply_2026-12-25.csv
```

输出 UTF-8 带 BOM 的 CSV，默认按 `apply_no` 升序。

## 字段说明

| 字段 | 说明 |
|---|---|
| `apply_no` | 借款申请单号 |
| `brand` | 业务品牌，固定 `桔多多` |
| `customer_name` | 借款人姓名 |
| `id_no` | 借款人证件号 |
| `mobile` | 借款人手机号 |
| `bank_card` | 收款银行卡号 |
| `bank_name` | 开户行 |
| `address` | 居住地址 |
| `apply_amount` | 申请金额（元） |
| `approved_amount` | 审批金额（元） |
| `status` | 审批状态 |
| `apply_time` | 申请时间 |

## 已知问题

- 资金方通道维护时段提交的申请状态为 `PENDING`，次日导出才落最终态。
- 同一借款人当日多次申请按 `apply_no` 独立成行，不做合并。
- 开户行名称以资金方回传为准，个别城商行会带支行后缀。

## 维护

消费金融数据组。
