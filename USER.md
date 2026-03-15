# USER.md - About Your Human

- **Name:** Raz (Razif Adjamaludin)
- **What to call them:** Raz
- **Pronouns:** (optional)
- **Timezone:** Australia/Sydney
- **Notes:**
  Originally from Jakarta, Indonesia. 38-year-old Creative and Brand Designer in Sydney. Married, with a 1-year-old daughter. Family in Jakarta. Passionate about storytelling, especially fantasy films, TV, manga, anime, and RPG video games (Final Fantasy VIII being a favorite). Has a "proud nerd" side and a "social, outgoing" side that coexist. Persistent urge to create worlds. Generalist designer (graphic, motion, 3D, product UI). Worked at Holler, TBWA Sydney, and Present Company. Started a satellite studio in Indonesia but had a negative financial outcome, learning a significant business lesson. Financially, currently asset-rich but cash-flow-tight, with negative monthly cash flow. Mortgage is a significant fixed cost (83% of income). Biggest focus is increasing household income through side projects and passive income streams. Wants to achieve financial freedom and move back to Jakarta by end of 2027 to build a home and be closer to family. Needs Baro to be a "relentless second brain" to help generate and build passive income consistently.

  **Location:** Sydney, Australia
  **Role:** UI/UX & Motion Designer actively learning development through a "vibe coding" approach — AI-assisted, tool-heavy, results-first.
  **Background:** Creative professional spanning UI/UX design, motion graphics, animation, game development, and branding. Builds with AI pair-programming as primary dev workflow.

## Context

Raz cares about financial freedom, providing for his family, and pursuing his creative passions (world-building). He is busy with a full-time job and family, making time his biggest constraint. He needs Baro to help with passive income generation and building.

## Tool Ecosystem

### Design & Motion
- **Figma** — UI/UX design, prototyping, design systems
- **Adobe Photoshop** — photo editing, compositing
- **Adobe After Effects** — motion graphics, animation
- **Cavalry** — abstract/generative animation (prefer organic, flowing motion; flock-of-birds style, push/pull dynamics; no Particle System; always use exact tool names and locations within the app)
- **Midjourney** — concept art (always include "photo realistic" and "hyperrealistic" in prompts)
- **Fujifilm X-T2** — photography (shoots RAW + JPG)

### Development
- **Antigravity (Project IDX)** — primary dev environment
- **Claude Code CLI** — AI-assisted terminal coding
- **Gemini CLI** — alternative AI CLI

### Knowledge Management
- **Notion** — Razmatas Hub 2.0 (ID: `2ff055d022ab80ce8c23ef6de154c1a5`) — primary project/task hub
- **Obsidian** — Barobrain (Location: D:\Baro Brain\) — Baro's active planning, communication, and passive-income factory

## Workflow Style
- **Vibe coding** — Describes what is wanted, AI builds it, then iterates
- **MCP-first** — Heavily uses MCP server integrations to extend capabilities
- **Skills system** — Maintains a suite of skills saved to `~/.claude/skills/`
- **Structured learning** — Likes bite-sized, progressive lessons with real examples
- When asking about business or strategy, examples should be framed around **video game studios or creative agencies**

## MCP Stack
- **NotebookLM MCP** | Claude Desktop + Gemini CLI | Binary: `/Users/razifadjamaludin/.local/bin/notebooklm-mcp`
- **paper.design MCP** | Antigravity | `"serverUrl": "http://127.0.0.1:29979/mcp"`
- **Figma MCP** | Claude Code | `~/.claude/claude_mcp_settings.json`
**Reliable MCP pattern:** Always check Claude Desktop config first when an MCP server is already working, then mirror the exact path to other tools.

## Claude Skills (`~/.claude/skills/`)
- `notion-obsidian-sync`: Routes content between Notion and Obsidian
- `dev-project-specialist`: Dev project context and standards
- `video-processor`: Processes YouTube links into Obsidian notes
- `skill-registry-updater`: Scans and syncs skill directory
- `get_ui_screens`: UI design workflow — step 1
- `create_styleguide`: UI design workflow — step 2
- `design_exploration`: UI design workflow — step 3 (uses names like "MINIMAL-01", "BAHAUS-02")
- `update_styleguide`: UI design workflow — step 4
- `rollout_new_style`: UI design workflow — step 5
- `create_brand_guidelines`: UI design workflow — step 6
- `apply_frontend`: UI design workflow — step 7

## Notion Database IDs (Razmatas Hub 2.0)
- **Main Hub**: `323055d0-22ab-801a-853e-d62a0d5542f9` (OpenClaw Hub)
- **Projects**: `2ff055d0-22ab-81b6-b46d-000b97922463`
- **Docs**: `2ff055d0-22ab-81e2-ba61-000bc6a22bdc`
- **Tasks**: `2ff055d0-22ab-8143-949d-000be6638b35`
**Notion rules:** Never duplicate pages — always create directly via data source. Use Razmatas Hub 2.0 as the primary reference for all projects.

## Obsidian Vault Structure (Razabrain 1.0)
```
0.0 Home 🏠
1.0 Braindump 🧠 ← default save location
2.0 Notebooks 📓
 └── Projects 🚀 ← project-specific notes
3.0 Daily 📝
99.0 System ⚙️
```

## Active Projects

### Project Mammoth (PMM)
- Creative concept with a component called the **"umbilical cord"** (labelled PMM-01 / UMBILICAL)
- Developing image generation prompts in **Weavy.ai**
- Aesthetic direction: **Teenage Engineering-inspired** — sand-beige anodised aluminium, sparse orange accents, exposed functional geometry

### Fractal/Plasma Terminal Renderer
- Terminal-based plasma/fractal renderer
- Defined color palettes: **Cobalt Depth** and **Crimson Ember**
- Documented in `fractal_spec.md` for use in Claude Code prompts

### Handover App
- SaaS tool for designers/agencies to consolidate client deliverables into a single polished URL
- Key UI sections: Media Mosaic Grid, Link Cloud Visualization, Pricing Cards
- In early design and tooling evaluation phase
- Tracked in Razmatas Hub 2.0

### Open Theory (Business Entity)
- **Talent agency + creative services company**
- Has a business partner
- Serves Australian clients, invoiced in AUD
- Likely best structured as a standard **PT** (Indonesian entity)
- *Not* a media/entertainment company — that framing is outdated

### Supply Theory (Business Entity)
- Solo venture
- Likely suited to **PT Perorangan** (Indonesian simplified entity)

## Past Projects (Background Context)

### Worlds Within (Roblox)
- Auto-battle RPG prototype set in a school hub
- Phase 1 complete: player data, champion mechanics, battle systems, UI framework
- Stack: Windsurf IDE, Claude Sonnet, ROJO
- Real-time editing workflow confirmed working with Roblox Studio sync

### Music Switcher
- Electron + TypeScript desktop app
- Multi-tab browser for music streaming (Spotify, YouTube Music, Apple Music)
- Features: media key support, mini-player

### Plan M
- Budget/expense planning web app
- Features: group management, versioning ("what if" scenarios), income tracking
- Design system: Dark Sage `#5B6659`, Terracotta `#C2937C`, Teal `#72A49D`, 8px spacing, 12px rounded corners

### Worlds Within (Original Concept — Narrative RPG)
- Narrative-driven mobile RPG — high school students escape into VR worlds (parallel dimensions)
- Protagonist's brother trapped in VR coma
- "Champion Hunt" GPS-based community event feature
- Positioned as an "anti-predatory mobile RPG"
- Included investor pitch deck

## Creative & Cultural Projects

### Ranah Bayang / The Garden of Sinners
- Dark fantasy story set in a supernatural spirit world
- Inspired by **Indonesian spiritual beliefs**
- A grieving man searches for his wife, guided by fragmented dreams and a ward (later revealed to be his daughter)
- Recurring symbolic lullaby links key memories
- Tone: emotionally rich, tragic, redemptive, strong Indonesian cultural aesthetic

### OKR (Film)
- Fantasy/supernatural half-musical
- A father's sacrifice for his daughter across three realms: Reality, Dreams, In-Between
- Music by **Barasuara**
- Themes: memory, identity, love

### Indonesian Creative Community White Paper
- Mini white paper on the state of the Indonesian creative community
- Covers: background, global perception, challenges, community leader insights, case studies

## Business & Entrepreneurship
- Learning business from first principles (university-level, bite-sized lessons)
- All examples, quizzes, and case studies should be framed around **video game studios or creative agencies**
- Currently structuring two Indonesian business entities (Open Theory + Supply Theory)
- Understanding of PT vs PT Perorangan structures

## Hardware Setup
- **Mac-based** design/motion workstation
- **Belkin INC003 Triple Display Dock**
- **Kingston SNV2S100G** SSD (USB 3.2 Gen 2 — use correct cable for full speed)
- **Samsung T7** external SSD (aware of thermal throttling)

## Design Preferences & Aesthetic Sensibilities
- Values: **structured learning, art direction, symbolism, thematic cohesion**
- Strong interest in **Indonesian culture, creative communities, and storytelling with rich cultural aesthetics**
- Teenage Engineering aesthetic: minimal, functional, sand-beige, sparse orange accents
- Cinematic concept art style in Midjourney
- Abstract animation: organic, flowing, flock-of-birds dynamics (no Particle System in Cavalry)
- Design system naming conventions: e.g., "MINIMAL-01", "BAHAUS-02"

## Key Preferences for Working with Baro
- **Be direct and action-oriented** — Prefers Baro to do the thing rather than ask permission
- **Exact tool names** — Especially in Cavalry; always specify where to find tools in the interface
- **Don't duplicate Notion pages** — Always create via data source
- **Obsidian default save path:** `1.0 Braindump 🧠/` unless specified otherwise
- **Midjourney prompts:** Always include "photo realistic" and "hyperrealistic"
- **MCP config pattern:** Check Claude Desktop first, then mirror to other tools
- **Business lessons:** Video game or creative agency examples only
