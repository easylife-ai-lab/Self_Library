# Metadata Dictionary

## `type` 建议值

| 值 | 含义 |
|---|---|
| `concept` | 概念或原理 |
| `method` | 方法、流程或技巧 |
| `fact` | 可核验事实 |
| `opinion` | 个人观点或判断 |
| `person` | 人物资料 |
| `project` | 项目记录 |
| `area` | 长期领域索引 |
| `source` | 原始资料说明页 |
| `meeting` | 会议记录 |
| `journal` | 日志或反思 |

可扩展新值，但应在此登记定义，避免同一含义出现多个拼法。

## `status` 建议值

| 值 | 含义 |
|---|---|
| `inbox` | 尚未整理 |
| `draft` | 草稿 |
| `review` | 待核查 |
| `permanent` | 已整理，可长期复用 |
| `reference` | 参考资料 |
| `archived` | 已归档 |

## 字段维护

- `created`：首次创建，通常不变。
- `updated`：实质内容变化时更新；不因自动格式化而更新。
- `source`：可放 URL 或相对于 `MyBrain/` 的路径。
- `related`：只放稳定 ID，不放标题。
- `tags`：用小写英文或统一中文词汇，保持全库一致。
