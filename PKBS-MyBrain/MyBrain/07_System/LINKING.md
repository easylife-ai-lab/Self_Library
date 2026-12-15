# Linking Rules

## Portable links

首选相对 Markdown 链接：

```markdown
[知识卡片](../01_Notes/知识卡片.md)
```

## Stable identity

在 frontmatter 中用 `related` 保存目标笔记 ID：

```yaml
related:
  - "urn:uuid:xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx"
```

## Obsidian convenience

可以额外添加 `[[知识卡片]]`，但要确保普通 Markdown 阅读器仍能读懂主要内容和关键链接。
