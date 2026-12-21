# natiq-darija — Authentic Algerian Darija Skill, Prompt & Open Lexicon for AI Agents and LLMs

[![License: MIT](https://img.shields.io/badge/License-MIT-emerald.svg)](LICENSE)
[![Claude Code Plugin](https://img.shields.io/badge/Claude%20Code-Plugin%20%26%20Skill-blueviolet)](.claude-plugin/plugin.json)
[![Dataset: 300k+ Algerian Comments](https://img.shields.io/badge/Corpus-300k%2B%20Algerian%20Comments-blue)](data/README.md)
[![Built by Natiq Studio](https://img.shields.io/badge/Built%20by-Natiq%20Studio-0ea5e9)](https://natiq.studio)

**`natiq-darija`** is an open-source **Algerian Darija (`الدارجة الجزائرية`) writing skill, humanizer, deterministic dialect linter, and empirical lexicon** for **Claude Code, ChatGPT (GPT), Claude.ai, Gemini, OpenAI Codex, and Cursor**, built by [Natiq Studio](https://natiq.studio).

It fixes the #1 problem with LLMs writing Algerian Arabic: models defaulting to **Moroccan Darija** (`كا-`, `دابا`, `زوين`, `مزيان`, `ديال`, `جوج`, `كليان`, `خديت`, `تنعس`, `سميتك`), **stiff Modern Standard Arabic (Fusha) with `بزاف` glued on**, **robotic Fusha dinar prices**, or **translated English dropshipping clichés**. Grounded in **297,000+ Moroccan-filtered Algerian human comments**, **500+ transcribed Algerian Meta Ad Library video ads**, and [`Natiq-Studio/Algeria-TTS-dataset`](https://huggingface.co/datasets/Natiq-Studio/Algeria-TTS-dataset), `natiq-darija` makes AI write like a **real Algerian human** — across **e-commerce video ads, TikTok/Reels UGC scripts, Cash-on-Delivery (58 wilayas) DMs, Arabizi captions, and TTS voiceovers**.

---

## Quick Start (Install in 10 Seconds)

### Claude Code (Plugin & Slash Skill)
```bash
claude plugin marketplace add Natiq-studio/natiq-darija
claude plugin install natiq-darija@natiq-darija
```
Or load locally without installing:
```bash
claude --plugin-dir ./natiq-darija
```

### ChatGPT, Claude.ai Projects & Gemini Gems (System Prompt)
- **ChatGPT custom instructions:** paste the short prompt in [`prompts/chatgpt-custom-instructions.md`](prompts/chatgpt-custom-instructions.md). The full prompt is too long there: [OpenAI's limit](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions) is 1,500 characters on Free and Go, and 5,000 on paid plans.
- **Custom GPT, Claude.ai Project instructions or Gemini Gems:** paste the full prompt in [`prompts/gpt-system-prompt.md`](prompts/gpt-system-prompt.md) (about 7,600 characters).
- **A single ChatGPT conversation:** attach the full prompt as a file and write "Follow these rules for everything you write".

### OpenAI Codex, Cursor & Other Coding Agents
Point your agent to [`skills/algerian-darija/SKILL.md`](skills/algerian-darija/SKILL.md) alongside its `references/` folder.

### Standalone Deterministic Linter (Zero Dependencies)
Check any Algerian Darija script or caption from the terminal (exits `1` on Moroccan leaks, Fusha dinar prices, AI-slop, or stutter typos; `0` when clean):
```bash
python skills/algerian-darija/scripts/lint_darija.py path/to/script.txt
```

---

## Before & After: Why Raw LLMs Fail at Algerian Darija

### E-Commerce Video Script (Arabic Script / TTS-Ready)

| Raw LLM Output (Moroccan + Fusha AI-Slop) | With `natiq-darija` (Real Algerian Human) |
| --- | --- |
| واش كتقلب على شي حل زوين لوجع الظهر ديالك؟ هل تعاني يوميا؟ لا تقلق! دابا كنقدمو ليكم المخدة السحرية الثورية بجودة عالية وتصميم أنيق باش تنعس مزيان دغيا. السعر ألفين وثمانمية دينار فقط. سارع بالطلب الآن! | عييت من وجع الظهر، وكل ليلة تبات تتقلّب في الفراش وتنوض الصباح مكسّر؟ ما تحيرش روحك، جبنالك مخدة تبدّلك الرقاد. مخدومة بقواعدها، وشكلها شباب. تحط راسك عليها وترقد مليح بالخف. راهي بـ 2800 دج برك. كوموندي دوكا، وريّح ظهرك. |

### Customer DM Reply (Algerian Arabizi — 58 Wilayas COD)

| Raw LLM Output (Moroccan / Egyptian Arabizi Leaks) | With `natiq-darija` (Real Algerian Arabizi) |
| --- | --- |
| Salam! Le hoodie b 3800 DA, kayen jouj couleurs. Ida bghiti tcommandi 3afak ab3atli smitek w la wilaya bash nconfirmiw daba. | Wa 3alikoum salam, mar7ba bik! Le hoodie b 3800 DA, w kayen zouj couleurs: noir w beige. Livraison l Constantine: 400 DA stop desk wla 600 DA l dar, tkhalles ghir ki twaslek la commande. Ila 7ab tcommandi, ab3atli berk ismek w la9bek, la taille w num de tel bach nconfirmiwlek dorka. |

---

## Key Capabilities

1. **Systematic Algerian vs. Moroccan Phonology & Grammar (Not Just a Word List):**
   - **Zero Moroccan `كا-` present prefixes:** Uses bare imperfective verbs (`ندير`, `تحوس`, `يخدم`) or Algerian `را-` (`راني`, `راك`, `راكي`, `راهو`, `راهي`, `مانيش`, `ماراكش`).
   - **Zero Moroccan `/z/ → /j/` assimilation:** Always keeps `/z/` (`زوج` and `زواج`, never Moroccan `جوج` or `جواج`).
   - **Algerian French nasal rounding (`-an/-en → -ون`):** Uses `الكليون` / `كليون` (or clean Latin `le client`), never Moroccan `الكليان`.
2. **Anti-Franken-Darija Self-Audit (5-Question Check Before Replying):**
   - **Verb/adjective-first:** Stops LLMs from coining unnatural `-ية` abstract nouns or reaching for obscure non-Algerian nouns (`الشعر` not `الزغبة`, `البالي` not `الشطابة`).
   - **Literal back-translation & idiom scope:** Prevents models from gluing human-emotion idioms onto inanimate products or translated English ad clichés.
   - **French spelling confidence gate:** Only writes universally assimilated loans in Arabic script (`كاليتي`, `كوموند`, `ليفريزون`, `كليون`, `صوليد`, `تليفون`, `كوزينة`); keeps technical/cosmetic French in clean Latin (`disponible`, `compression`, `hébergement`, `lisseur`) or plain Algerian (`يتشارجا`, `متوفر`, `التصاور`).
3. **Strict Algerian Price Formatting (Digits OR Spoken Centimes):**
   - Keeps exact digits (`2500 دج`, `3200 DA`) by default, or exact spoken Algerian centimes (`DA × 100`: `1000 DA = مية ألف`, `2500 DA = ميتين وخمسين ألف`, `10000 DA = مليون`) — never robotic Fusha dinars (`ألفين وخمسمية دينار`).
4. **3 Native Output Modes:**
   - **Code-Switched Darija** (Arabic script + natural French/English + Darija-conjugated verbs like `تكوموندي`, `تكليكي`, `تتشارجا`, `تسيي`)
   - **Algerian Arabizi** (French-influenced `3`, `7`, `9`/`g`, `ch` — never Egyptian/English `sh`)
   - **TTS / Voiceover Scripts** (clean spoken cadence ready for [Natiq Studio](https://natiq.studio) and [`natiq-voiceover`](https://github.com/Natiq-studio/natiq-voiceover))
5. **6 On-Demand Algerian E-Commerce Niche Packs:**
   - Dedicated Algerian vocabulary & spoken hooks in [`references/ecom-niches.md`](skills/algerian-darija/references/ecom-niches.md) covering **Home & Kitchen**, **Beauty / Hair & Skincare**, **Fashion & Footwear**, **Auto & DIY**, **Tech & Online Business**, and **Health / Sleep / Family**.
6. **Open Machine-Readable `data/` Lexicon:**
   - Lightweight UTF-8 TSV & JSON files ([`data/README.md`](data/README.md)) containing 246 verified Algerian words, 177 Arabizi↔Arabic pairs, 48 spoken expressions, and 20 empirical DZ-vs-MA corpus ratios.

---

## Empirical Proof: Algerian vs. Moroccan Corpus Ratios

Measured directly across **300,062 raw, unedited comments** (`nasrellahkharroubi/DarijaDz`, `DarijaDZ_SA`, and `DarijaDZ_Transliteration` — full dataset in [`data/dz_vs_ma_ratios.json`](data/dz_vs_ma_ratios.json)):

| Meaning | Authentic Algerian (`natiq-darija`) | Algerian Count | Non-Algerian / Moroccan / Fusha | Other Count | DZ Dominance |
| --- | --- | ---: | --- | ---: | ---: |
| There isn't | `ماكانش` / `ماكاش` / `مكاش` | 1,051 | `ماكاينش` | 2 | **525.5×** |
| Please / thanks | `يعطيك الصحة` / `تعيش` / `يعيشك` / `صحيت` | 16,235 | `عافاك` | 95 | **170.9×** |
| What | `واش` / `وش` | 8,557 | `شنو` / `أشنو` | 112 | **76.4×** |
| OK / yes | `إيه` / `واه` / `صحا` / `خلاص` / `صايي` | 2,930 | `واخا` | 49 | **59.8×** |
| Two / pair | `زوج` | 1,610 | `جوج` | 30 | **53.7×** |
| Look for | `نحوس` / `تحوس` / `يحوس` | 974 | `كتقلب` / `نقلب` | 20 | **48.7×** |
| Now | `دوكا` / `دوك` / `درك` / `دروك` | 1,651 | `دابا` | 51 | **32.4×** |
| Like / as | `كيما` | 4,266 | `بحال` | 174 | **24.5×** |
| Your name | `إسمك` / `اسمك` / `اسمي` | 553 | `سميتك` / `سميتي` | 23 | **24.0×** |
| Tired / tiring | `عييت` / `عيّان` / `تعبان` / `مكسّر` | 442 | `متعب` | 19 | **23.3×** |
| Good / nice | `مليح` / `شباب` / `هايل` / `فور` | 8,851 | `زوين` / `مزيان` | 401 | **22.1×** |
| Sleep | `رقد` / `ترقد` / `نرقد` / `الرقاد` | 345 | `نعست` / `تنعس` | 17 | **20.3×** |
| Took / bought | `ديت` / `شريت` | 450 | `خديت` / `خذيت` | 23 | **19.6×** |

### Evaluation Summary (10 E-Commerce & Casual Scenarios, Including 4 Unseen Tests)

Tested across 10 diverse scenarios (TTS video ads, Instagram Reels & TikTok UGC, Arabizi COD DMs, rewriting Moroccan/AI-slop ads, and Algiers tech/marketing advice — 6 core + 4 brand-new unseen generalization tasks):

| Model | Metric | Baseline (No Skill) | With `natiq-darija` |
| --- | --- | :---: | :---: |
| **Claude Code** | Moroccan / Non-DZ leaks | 6 | **0** |
| **Claude Code** | AI-Slop / Fusha Dinars / Glitches | 5 | **0** |
| **Claude Code** | Authentic Algerian voice markers | 56 | **80** |
| **Gemini Flash Lite** | Moroccan / Non-DZ leaks | 6 | **0** |
| **Gemini Flash Lite** | AI-Slop / Fusha Dinars / Glitches | 6 | **0** |
| **Gemini Flash Lite** | Authentic Algerian voice markers | 30 | **85** |

---

## Corpus Grounding

Linguistic rules, swap ratios, niche glossaries, and the open [`data/`](data/) lexicon are empirically grounded in real Algerian speech, human comments, and e-commerce video ads:
- [`Natiq-Studio/Algeria-TTS-dataset`](https://huggingface.co/datasets/Natiq-Studio/Algeria-TTS-dataset) — Natiq Studio's Algerian Darija TTS speech & text dataset
- **Transcribed Algerian Meta Ad Library video ads** — 500+ real Algerian e-commerce video ads transcribed and filtered (`484` clean Algerian transcripts) to extract authentic product hooks, niche terminology, and spoken COD phrasing (anonymized; no raw ads or advertiser data redistributed)
- [`nasrellahkharroubi/DarijaDz`](https://huggingface.co/datasets/nasrellahkharroubi/DarijaDz), [`nasrellahkharroubi/DarijaDZ_SA`](https://huggingface.co/datasets/nasrellahkharroubi/DarijaDZ_SA), and [`nasrellahkharroubi/DarijaDZ_Transliteration`](https://huggingface.co/datasets/nasrellahkharroubi/DarijaDZ_Transliteration) — 300,062 raw, unedited Algerian human comments (YouTube, TikTok, and forums), 297,222 after Moroccan filtering to retain authentic Algerian usage

---

## Repository Structure

```text
natiq-darija/
├── .claude-plugin/
│   ├── plugin.json
│   └── marketplace.json
├── data/
│   ├── README.md                         # Open data docs & corpus methodology
│   ├── algerian_words.tsv                # 246 verified Algerian words with corpus counts
│   ├── arabizi_lexicon.tsv               # 177 verified Arabizi <-> Arabic pairs
│   ├── phrases.tsv                       # 48 real Algerian expressions & e-com phrases
│   └── dz_vs_ma_ratios.json              # Empirical Algerian vs. Moroccan frequency proof
├── prompts/
│   ├── gpt-system-prompt.md              # Full prompt for Custom GPTs / Claude.ai / Gemini
│   └── chatgpt-custom-instructions.md    # Short prompt for ChatGPT custom instructions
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

---

## Frequently Asked Questions (EN / FR / الدارجة الجزائرية)

### How do I make Claude, ChatGPT, or Gemini write real Algerian Darija instead of Moroccan Darija?
Install `natiq-darija` as a Claude Code plugin (`claude plugin marketplace add Natiq-studio/natiq-darija`) or paste the full prompt ([`prompts/gpt-system-prompt.md`](prompts/gpt-system-prompt.md)) into a Custom GPT, a Claude.ai Project, or a Gemini Gem. For ChatGPT custom instructions, use the short prompt ([`prompts/chatgpt-custom-instructions.md`](prompts/chatgpt-custom-instructions.md)). The full version enforces Algerian phonology (`زوج` not `جوج`, `كليون` not `كليان`), removes Moroccan `كا-` verb prefixes, replaces Moroccan vocabulary (`دابا`, `زوين`, `مزيان`, `ديال`, `خديت`, `تنعس`, `سميتك`), and runs a self-audit before replying.

### Can I use `natiq-darija` for Algerian e-commerce ads (Meta Ads, TikTok, Instagram Reels, 58-wilaya COD)?
Yes — e-commerce copywriting is its primary use case. It writes 4-beat Algerian video ad scripts (everyday hook, concrete proof, calm trust, Cash-on-Delivery CTA for 58 wilayas / stop desk / home delivery), UGC Reels scripts, and Arabizi Instagram/Facebook DM replies without hallucinating fake stock limits or free delivery.

### How does `natiq-darija` work with Natiq Studio voiceovers?
Write your spoken Algerian TTS script with `natiq-darija`, then turn it into native Algerian studio audio using [`Natiq-studio/natiq-voiceover`](https://github.com/Natiq-studio/natiq-voiceover) (Claude Code MCP plugin) or directly in the web Studio at [natiq.studio](https://natiq.studio), which also powers its built-in **"توليد السكريبت"** script writer with these same Algerian e-commerce guardrails.

### Comment faire parler ChatGPT, Claude ou Gemini en darija algérienne (sans dérive marocaine) ?
Collez le prompt complet ([`prompts/gpt-system-prompt.md`](prompts/gpt-system-prompt.md)) dans un Custom GPT, un projet Claude.ai ou un Gem Gemini, ou installez le plugin Claude Code `Natiq-studio/natiq-darija`. Pour les instructions personnalisées de ChatGPT, utilisez le prompt court ([`prompts/chatgpt-custom-instructions.md`](prompts/chatgpt-custom-instructions.md)). La version complète couvre la darija algérienne en **script arabe + code-switching français**, l'**arabizi algérien** (`ch`, `3`, `7`, `9`, `zouj`, `ismek`, `dorka`), les **prix en dinars (`DA` / `دج`) ou centimes algériens**, et les scripts publicitaires e-commerce (livraison 58 wilayas, paiement à la livraison / stop desk).

### كيفاش نخلي ChatGPT ولا Claude يكتب سكريبت إعلاني بالدارجة الجزائرية تاع الصح؟
انسخ البرومبت الكامل ([`prompts/gpt-system-prompt.md`](prompts/gpt-system-prompt.md)) وحطو في Custom GPT ولا Claude Project ولا Gemini Gem، ولا ثبّت الـ Skill مباشرة في Claude Code. وإذا تحب تحطو في التعليمات المخصصة تاع ChatGPT، استعمل البرومبت القصير ([`prompts/chatgpt-custom-instructions.md`](prompts/chatgpt-custom-instructions.md)). `natiq-darija` مبني على أكثر من 297 ألف تعليق جزائري حقيقي وإعلانات جزائرية، يمنع الخلط مع الدارجة المغربية والفصحى المصطنعة، ويكتبلك سكريبتات e-commerce (فيديو، Reels، TikTok، ردود ميساجات بالأرابيزي، وتعليق صوتي جاهز لـ [natiq.studio](https://natiq.studio)).

---

## Contributing & Opening Issues

Algerian Darija is alive, regional, and best improved by real Algerian speakers, marketers, and developers. Contributions and bug reports are very welcome!

- **Found a Moroccan/Fusha leak, weird phrasing, or missing word?** [Open an issue](https://github.com/Natiq-studio/natiq-darija/issues) with the prompt, the awkward output, and how an Algerian would actually say it.
- **Want to add vocabulary, niche terms, or linter rules?** [Open a pull request](https://github.com/Natiq-studio/natiq-darija/pulls) targeting:
  - [`data/algerian_words.tsv`](data/algerian_words.tsv), [`data/arabizi_lexicon.tsv`](data/arabizi_lexicon.tsv), or [`data/phrases.tsv`](data/phrases.tsv) for verified words and expressions
  - [`skills/algerian-darija/references/ecom-niches.md`](skills/algerian-darija/references/ecom-niches.md) for new e-commerce niches or regional variants (Algiers, Oran, Constantine, Kabylie, South)
  - [`skills/algerian-darija/scripts/lint_darija.py`](skills/algerian-darija/scripts/lint_darija.py) for systematic dialect or AI-slop rules (general linguistic rules preferred over one-off hardcodes)

Before submitting a PR, you can sanity-check your changes with:
```bash
claude plugin validate .
echo "عييت من التخلاط في الكوزينة؟ السومة 2800 دج برك." | python skills/algerian-darija/scripts/lint_darija.py
```

---

## License

MIT — Free for commercial and open-source use. Built by [Natiq Studio](https://natiq.studio).
