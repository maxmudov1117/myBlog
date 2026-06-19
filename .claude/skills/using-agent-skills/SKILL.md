---
name: using-agent-skills
description: Meta-skill — vazifa kelganda qaysi skill/agentni tanlashni ko'rsatadi.
             Sessiya boshida yuklanadi. "Use at start of any non-trivial task to route work."
---

# Using Agent Skills — Discovery / Routing

## Overview
Bu meta-skill: yangi vazifa kelganda **qaysi skill yoki agentni** ishlatishni hal qilishga yordam beradi.
Avval shu flowchart bo'yicha yo'nalishni aniqla, keyin tegishli skill/agentni yukla.

## Routing flowchart
```
Vazifa keldi
  │
  ├─ Trivial (typo, 1-qator)? ──────────────→ to'g'ridan-to'g'ri bajar
  │
  ├─ Yangi feature / bir necha qatlam? ─────→ /feature  (orchestrator pipeline)
  │
  ├─ Xavfsizlik / auth / input / sirlar? ───→ skill: security-and-hardening
  │
  ├─ Test yozish / bug-fix? ────────────────→ skill: test-driven-development
  │
  ├─ Kod sifatini ko'rib chiqish? ──────────→ skill: code-review  yoki /review
  │
  ├─ UI / komponent / sahifa? ──────────────→ skill: frontend-ui-engineering  (agent: frontend)
  │
  └─ Aniq emas / yirik scope? ──────────────→ agent: system-designer (gate)
```

## Mavjud skillar
| Skill | Qachon |
|-------|--------|
| `security-and-hardening` | foydalanuvchi kiritmasi, auth, data saqlash, sirlar bilan ishlaganda |
| `test-driven-development` | yangi logika yoki bug-fix — avval test |
| `code-review` | o'zgarishlarni merge oldidan ko'rib chiqishda |
| `frontend-ui-engineering` | UI komponent, sahifa, stil, accessibility |

## Mavjud agentlar
`orchestrator, research, plan, system-designer, developer, frontend, security, qa, sre, fix-developer, tech-writer`.
Tafsilot: `.claude/agents/*.md`. Pipeline qoidasi: `.claude/references/orchestration-patterns.md`.

## Qoida
- Shubha bo'lsa — kichikdan boshla (soddalik birinchi). Ortiqcha pipeline ishlatma.
- Skillni agent ham, komanda ham, foydalanuvchi (`/skill-nomi`) ham yuklashi mumkin.
