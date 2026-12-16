# Open Algerian Darija Lexicon & Empirical Corpus Data

Machine-readable, Moroccan-filtered Algerian Darija word lists, Arabizi mappings, spoken expressions, and empirical dialect-ratio tables powering `natiq-darija`.

## Files

| File | Format | Contents |
| --- | --- | --- |
| [`algerian_words.tsv`](algerian_words.tsv) | TSV (UTF-8) | 246 verified pan-Algerian words (`connector`, `pronoun_ra`, `verb`, `adjective`, `everyday_noun`, `loanword`, `ecom_niche`) with Arabizi equivalents, English glosses, and exact corpus frequencies |
| [`arabizi_lexicon.tsv`](arabizi_lexicon.tsv) | TSV (UTF-8) | 177 verified Algerian Arabizi ↔ Arabic script pairs (French-style `ch`, `3`/`7`/`9`/`g`, zero Moroccan leaks) with `DarijaDZ_Transliteration` counts |
| [`phrases.tsv`](phrases.tsv) | TSV (UTF-8) | 48 authentic multi-word Algerian expressions, e-commerce hooks, COD phrasing, and centime anchors with real corpus counts |
| [`dz_vs_ma_ratios.json`](dz_vs_ma_ratios.json) | JSON | 20 empirical Algerian vs. Moroccan/Fusha/Levantine frequency comparisons measured across 300,062 raw comments |

## Corpus Sources & Filtering

All frequencies and vocabulary entries are aggregated and anonymized from:
- [`Natiq-Studio/Algeria-TTS-dataset`](https://huggingface.co/datasets/Natiq-Studio/Algeria-TTS-dataset) — Natiq Studio's Algerian Darija speech & text dataset
- [`nasrellahkharroubi/DarijaDz`](https://huggingface.co/datasets/nasrellahkharroubi/DarijaDz), [`nasrellahkharroubi/DarijaDZ_SA`](https://huggingface.co/datasets/nasrellahkharroubi/DarijaDZ_SA), and [`nasrellahkharroubi/DarijaDZ_Transliteration`](https://huggingface.co/datasets/nasrellahkharroubi/DarijaDZ_Transliteration) — 300,062 raw human Algerian comments (YouTube, TikTok, forums) filtered to purge Moroccan-viewer comments (`297,222` pure-Algerian rows retained)
- **Transcribed Algerian Meta Ad Library video ads** (`484` verified non-gibberish Algerian e-commerce video transcripts analyzed strictly for generalized spoken vocabulary, pacing, and hooks — no raw ads, advertiser names, or personal data are redistributed)

## License

MIT
