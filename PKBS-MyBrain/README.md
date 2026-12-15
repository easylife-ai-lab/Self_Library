# PKBS — Personal Knowledge Base Standard

# PKBS — 个人知识库标准

A software-independent structure for preserving personal knowledge as durable, portable files.

一个独立于具体软件的知识库结构，用于将个人知识保存为长期可靠、便于迁移的文件。

**Current version / 当前版本:** 1.0-draft  
**Primary format / 主要格式:** UTF-8 Markdown + YAML frontmatter  
**Design principle / 设计原则:** the knowledge files are the asset; applications, databases, embeddings and models are replaceable tools.  
知识文件本身才是核心资产；应用程序、数据库、向量嵌入和模型都只是可替换的工具。

## Quick start / 快速开始

1. Keep this folder as the root of your knowledge vault, or copy `MyBrain/` into an existing vault.  
   将本文件夹作为知识库根目录，或将 `MyBrain/` 复制到已有知识库中。
2. Put unsorted material in `00_Inbox/`.  
   将尚未整理的内容放入 `00_Inbox/`。
3. Create durable, atomic knowledge notes in `01_Notes/` using `06_Templates/Note.md`.  
   使用 `06_Templates/Note.md` 模板，在 `01_Notes/` 中创建长期保存、主题明确的知识卡片。
4. Keep original PDFs, images and source captures in `02_Resources/`.  
   将原始 PDF、图片和网页资料存放在 `02_Resources/`。
5. Read `07_System/SCHEMA.md` before building integrations.  
   在开发任何集成工具之前，先阅读 `07_System/SCHEMA.md`。
6. Back up the Markdown and original resources. Search indexes and vector databases can be rebuilt.  
   备份 Markdown 文件和原始资料。搜索索引和向量数据库都可以重新构建。

## Structure / 目录结构

```text
MyBrain/
├── 00_Inbox/       Unprocessed captures / 待整理内容
├── 01_Notes/       Durable knowledge notes / 永久知识卡片
├── 02_Resources/   Original sources and attachments / 原始资料与附件
├── 03_Projects/    Time-bounded outcomes and work / 有期限的项目与工作
├── 04_Areas/       Ongoing responsibilities and interests / 长期责任与关注领域
├── 05_Archives/    Inactive or superseded material / 历史归档与已替代内容
├── 06_Templates/   Reusable note templates / 可复用笔记模板
└── 07_System/      This standard, schemas and operating rules / 标准、数据结构与操作规范
```

## Portability / 可移植性

- Markdown and ordinary files are the canonical record.  
  Markdown 和普通文件是知识库的权威数据。
- YAML frontmatter uses a small, documented field set.  
  YAML frontmatter 使用精简且有文档说明的字段集合。
- Links use relative Markdown links where possible.  
  在可行的情况下，链接使用相对路径的 Markdown 链接。
- Obsidian-specific `[[wikilinks]]` may be used as a convenience, but are not required.  
  可以为了方便使用 Obsidian 专有的 `[[wikilinks]]`，但知识库不依赖它们。
- Vector stores, caches and application settings are not canonical and must be rebuildable.  
  向量数据库、缓存和应用设置都不是权威数据，必须能够重新构建。

## Privacy and publication / 隐私与公开发布

This package is a starter structure, not a recommendation to publish personal notes. Keep private notes, credentials, personal records and sensitive source files out of public repositories. Review every file before pushing to GitHub.  
本软件包提供的是知识库起始结构，并不意味着建议公开个人笔记。请勿将私人笔记、凭据、个人记录和敏感原始文件放入公开仓库。推送到 GitHub 前，请逐一检查所有文件。

No license file is included in this starter package. Decide licensing separately for software, documentation and any contributed content before public distribution.  
本起始包不包含许可证文件。公开分发前，请分别确定软件、文档以及贡献内容的授权方式。
