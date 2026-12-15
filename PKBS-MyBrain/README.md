# PKBS — Personal Knowledge Base Standard

A software-independent structure for preserving personal knowledge as durable, portable files.

**Current version:** 1.0-draft  
**Primary format:** UTF-8 Markdown + YAML frontmatter  
**Design principle:** the knowledge files are the asset; applications, databases, embeddings and models are replaceable tools.

## Quick start

1. Keep this folder as the root of your knowledge vault, or copy `MyBrain/` into an existing vault.
2. Put unsorted material in `00_Inbox/`.
3. Create durable, atomic knowledge notes in `01_Notes/` using `06_Templates/Note.md`.
4. Keep original PDFs, images and source captures in `02_Resources/`.
5. Read `07_System/SCHEMA.md` before building integrations.
6. Back up the Markdown and original resources. Search indexes and vector databases can be rebuilt.

## Structure

```text
MyBrain/
├── 00_Inbox/       Unprocessed captures
├── 01_Notes/       Durable knowledge notes
├── 02_Resources/  Original sources and attachments
├── 03_Projects/   Time-bounded outcomes and work
├── 04_Areas/      Ongoing responsibilities and interests
├── 05_Archives/   Inactive or superseded material
├── 06_Templates/  Reusable note templates
└── 07_System/     This standard, schemas and operating rules
```

## Portability

- Markdown and ordinary files are the canonical record.
- YAML frontmatter uses a small, documented field set.
- Links use relative Markdown links where possible.
- Obsidian-specific `[[wikilinks]]` may be used as a convenience, but are not required.
- Vector stores, caches and application settings are not canonical and must be rebuildable.

## Privacy and publication

This package is a starter structure, not a recommendation to publish personal notes. Keep private notes, credentials, personal records and sensitive source files out of public repositories. Review every file before pushing to GitHub.

No license file is included in this starter package. Decide licensing separately for software, documentation and any contributed content before public distribution.
