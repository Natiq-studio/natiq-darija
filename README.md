# natiq-darija

Open-source **Algerian Darija Writer & Humanizer** skill for AI coding agents and LLMs (**Claude Code**, **Codex**, **Cursor**, **ChatGPT**, **Claude.ai**, and **Gemini**), built by [Natiq Studio](https://natiq.studio).

Most LLMs default to **Moroccan Darija** (`كا-`, `دابا`, `زوين`, `مزيان`, `ديال`, `جوج`, `كليان`, `خديت`, `تنعس`, `سميتك`), **stiff Fusha with `بزاف` glued on**, **Fusha dinar prices**, or **weird "franken-Darija" metaphors and mangled French loanwords**. `natiq-darija` teaches models **generalizable Algerian linguistics, phonology, e-commerce niche vocabulary, code-switching mechanics, and a self-critique pass** grounded in **300,000+ raw, unedited Algerian human comments** and real Algerian e-commerce video speech patterns.

## What It Does

- **Systematic Algerian vs. Moroccan Guardrails:** Eliminates Moroccan `كا-` verb prefixes, Moroccan `/z/ → /j/` assimilation (`زوج` not `جوج`), Moroccan `-ان` French nasal flattening (`كليون` / `le client` not `كليان`), and core Moroccan/Fusha/Levantine swaps.
- **Anti-Franken-Darija Self-Audit:** Stops models from coining fake `-ية` nouns, forcing obscure regional slang where plain Algerian is natural, gluing human idioms onto inanimate products, or guessing broken Arabic phonetic spellings for French/tech terms.
- **6 Algerian E-Commerce Niche Packs (On-Demand):** Real pan-Algerian nouns, verbs, and spoken hooks for **Home & Kitchen**, **Beauty / Hair & Skincare**, **Fashion & Footwear**, **Auto & DIY**, **Tech & Online Business**, and **Health / Sleep / Family** — zero server or RAG infra required.
- **3 Native Output Modes:**
  1. **Code-Switched Darija** (Arabic script + natural Latin French/English + Darija-conjugated loan verbs like `تكوموندي`, `تكليكي`, `تتشارجا`)
  2. **Algerian Arabizi** (French-influenced `3`, `7`, `9`/`g`, `ch` — never `sh`, keeping French words cleanly spelled)
  3. **TTS / Voiceover Scripts** (short spoken beats ready for [Natiq Studio](https://natiq.studio) and [`natiq-voiceover`](https://github.com/Natiq-studio/natiq-voiceover))
- **Strict Algerian Price Rule:** Digits (`2500 دج` / `2500 DA`) or exact spoken Algerian centimes (`DA × 100`, e.g., `ميتين وخمسين ألف`, `مليون`) — never robotic Fusha dinars.
- **Deterministic Linter Included:** Run `python skills/algerian-darija/scripts/lint_darija.py` to check any draft with zero external dependencies.

## Corpus Grounding

Linguistic rules, swap ratios, niche glossaries, and real human speech patterns are empirically grounded in **Moroccan-filtered raw Algerian comments** (YouTube, TikTok, and Algerian forums — zero LLM post-editing) and real Algerian e-commerce video speech patterns:
- [`nasrellahkharroubi/DarijaDz`](https://huggingface.co/datasets/nasrellahkharroubi/DarijaDz)
- [`nasrellahkharroubi/DarijaDZ_SA`](https://huggingface.co/datasets/nasrellahkharroubi/DarijaDZ_SA)
- [`nasrellahkharroubi/DarijaDZ_Transliteration`](https://huggingface.co/datasets/nasrellahkharroubi/DarijaDZ_Transliteration)

## Installation

### Claude Code (Plugin)
```bash
claude plugin marketplace add Natiq-studio/natiq-darija
claude plugin install natiq-darija@natiq-darija
```
Or test locally:
```bash
claude --plugin-dir ./natiq-darija
```

### ChatGPT / Claude.ai / Gemini (System Prompt)
Copy the prompt inside [`prompts/gpt-system-prompt.md`](prompts/gpt-system-prompt.md) into Custom Instructions, a Custom GPT, a Claude Project, or a Gemini Gem.

### Codex / Cursor / Other Agents
Point your agent at [`skills/algerian-darija/SKILL.md`](skills/algerian-darija/SKILL.md) and its `references/` directory.

## Repository Structure

```text
natiq-darija/
├── .claude-plugin/
│   ├── plugin.json
│   └── marketplace.json
├── prompts/
│   └── gpt-system-prompt.md              # Standalone prompt for ChatGPT / Claude.ai / Gemini
├── skills/algerian-darija/
│   ├── SKILL.md                          # Main agent skill & 5-question self-audit pipeline
│   ├── references/
│   │   ├── dz-vs-ma-and-msa.md           # Systematic DZ vs MA phonology, swaps & price rules
│   │   ├── algerian-lexicon.md           # Corpus-verified Algerian vocabulary & loanword rules
│   │   ├── ecom-niches.md                # On-demand Algerian vocab across 6 e-com verticals
│   │   ├── real-algerian-voice.md        # Human comment structures & natural cadence
│   │   ├── ecommerce-scripts.md          # Ad beats, hooks, CTAs, before/after & TTS rules
│   │   ├── code-switching.md             # Natural Darija + French/English code-switching
│   │   └── arabizi.md                    # Authentic Algerian Arabizi orthography
│   └── scripts/
│       └── lint_darija.py                # Zero-dependency rule-based dialect & slop linter
├── LICENSE
└── README.md
```

## Pairing with Natiq Studio Voiceovers

Write your Algerian TTS script with `natiq-darija`, then generate native Algerian studio voiceovers with [`Natiq-studio/natiq-voiceover`](https://github.com/Natiq-studio/natiq-voiceover) or directly at [natiq.studio](https://natiq.studio).

## License

MIT
