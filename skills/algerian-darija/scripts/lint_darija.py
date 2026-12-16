#!/usr/bin/env python3
"""Deterministic rule-based Algerian Darija dialect & AI-slop linter (zero external dependencies).

Checks systematic Algerian vs. Moroccan phonology/grammar rules, Fusha dinar prices,
AI-slop clichés, Arabizi orthography rules, and general stutter/mangled-loan patterns.

Usage:
    python scripts/lint_darija.py path/to/script.txt
    echo "text..." | python scripts/lint_darija.py
"""
import json
import re
import sys
from pathlib import Path

MOROCCAN_AND_FOREIGN = [
    # Systematic Moroccan grammar & phonology
    (r"\bك[نتي][^\s،.؟!]{2,}", "Moroccan ka- present prefix -> use bare verb or Algerian ra-"),
    (r"\bجوج\b|\bجواج\b|\bjouj\b", "Moroccan /z/->/j/ assimilation -> Algerian keeps /z/: زوج / زواج (zouj)"),
    (r"\b(ال|ل)?كليان[ي]?\b", "Moroccan -an French nasal spelling -> Algerian rounds to الكليون / كليون (or Latin 'client')"),
    # Core Moroccan / Levantine / Fusha lexical traps (corpus-verified)
    (r"\bدابا\b|\bdaba\b", "Moroccan 'now' -> use دوكا / دوك / درك (dorka / dok)"),
    (r"\bزوين[ةين]?\b|\bzwina?\b", "Moroccan 'nice' -> use شباب / شابة / مليح / هايل (chbab / chaba / mli7)"),
    (r"\bمزيان[ةين]?\b|\bmzyan[ae]?\b", "Moroccan 'good' -> use مليح / هايل / فور (mli7 / hayel)"),
    (r"\bعافاك\b|\bعفاك\b|\b3afak\b", "Moroccan 'please' -> use تعيش / يعيشك / يرحم والديك (t3ich / ya3ichek)"),
    (r"\bحيت(اش)?\b|\bحقاش\b|\b7it(ach)?\b", "Moroccan 'because' -> use باسكو / خاطرش / على خاطر (psq / khatar)"),
    (r"\bواخا\b|\bwakha\b", "Moroccan 'OK' -> use صحا / إيه / خلاص / صايي / داكور"),
    (r"\bدغيا\b|\bدغرة\b|\bdeghya\b|\bdghya\b|في الساع", "Non-Algerian 'quickly' -> use بالخف / تم تم / في ثواني (belkhaf)"),
    (r"\bأشنو\b|\bشنو\b", "Moroccan 'what' -> use واش / وش (wach)"),
    (r"\bعاوتاني\b", "Moroccan 'again/also' -> use تاني / ثاني / وزيد (tani)"),
    (r"\bديال[كيوهم]?\b|\bdyal[a-z]*\b", "Moroccan possessive -> use تاع / نتاع (ta3 / nta3)"),
    (r"\bكتقلب\b|\bنقلب\b|\bتقلب على\b|\bkat9aleb\b", "Moroccan 'look for' -> use نحوس / تحوس على (n7awes / t7awes)"),
    (r"\bبغيت[يو]?\b|\bbghit[a-z]*\b", "Moroccan 'want' -> use حاب / حابة / حبيت / نحب (7ab / 7abit)"),
    (r"\bخديت[يو]?\b|\bخذيت[يو]?\b", "Moroccan 'took' -> use ديت / شريت (dit / chrit)"),
    (r"\bو?متعب[ة]?\b", "Stiff Fusha/Moroccan 'tired/tiring' -> use عيّان / يعيّي / تعبان / مكسّر"),
    (r"\bتنعس[يو]?\b|\bنعست[يو]?\b|\bننعس\b", "Moroccan 'sleep' -> use ترقد / رقدت / نرقد (tor9od)"),
    (r"\bسميت[كيو]\b|\bsmitek\b", "Moroccan 'your name' -> use إسمك / إسمك ولقبك (ismek / ismek w la9bek)"),
    (r"\bتكبس\b", "Levantine 'press' -> use تكليكي / تعبّز (tcliki / t3abez)"),
    (r"\bبحال\b", "Moroccan 'like' -> use كيما (kima)"),
    (r"\bدرهم\b", "Moroccan currency -> use دج / DA or Algerian centimes (مية ألف، مليون)"),
    (r"\bبسلامة\b", "Moroccan goodbye -> use بقا على خير / تهلا في روحك / سلام"),
    # Arabizi orthography rule
    (r"\b(wash|kifash|mashi|bash|sh7al)\b", "Non-Algerian 'sh' in Arabizi -> use French-style 'ch' (wach, kifach, machi, bach, ch7al)"),
    (r"🇲🇦", "Moroccan flag emoji in Algerian copy"),
]

KA_FALSE_POSITIVES = (
    "كيف", "كيم", "كين", "كيل", "كيس", "كيت", "كنز", "كنت", "كنا", "كني",
    "كتا", "كتب", "كثي", "كتر", "كيلو", "كيب", "كيه", "كيبل", "كيتي", "كبير",
)

AI_SLOP_AND_STRUCTURE = [
    (r"هل تعاني", "Fusha infomercial opener -> use عييتي من / راك تعاني من"),
    (r"لا تقلق", "Fusha cliché -> use ما تخممش / ما تحيرش روحك"),
    (r"الحل السحري|السحري[ة]?|الثوري[ة]?|سيغير حياتك", "AI hype superlative -> state concrete reality"),
    (r"بكل سهولة ويسر", "Fusha doublet -> use بالساهل / بالخف / في ثواني وانت فريتها"),
    (r"سارع بالطلب|سارع واطلب|لا تضيع الفرصة|ما تضيّ?عش الفرصة|قبل نفاد الكمية", "Spammy AI urgency -> use calm Algerian CTA"),
    (r"جودة عالية وتصميم", "Generic AI triad -> use كاليتي فور / مخدومة بقواعدها / صوليد"),
    (r"\b(سوف|الآن|فقط|لماذا|لذلك|يمنحك|يتيح لك)\b", "Fusha word -> use راح / دوكا / برك / علاش / عليها / يخليك"),
    (r"(آلاف|الاف|ألفين|الفين).{0,25}دينار", "Fusha dinar price -> use digits (3200 دج) OR exact Algerian centimes (DA x 100)"),
    # General structural glitch checks (not hardcoded to one prompt):
    (r"([\u0621-\u064A]{3,5})\1", "Possible duplicated-syllable Arabic typo (e.g., stuttered word) -> verify spelling"),
    (r"\bقواليتي\b", "Mangled Arabic loanword -> write كاليتي or Latin 'qualité'"),
]


def lint_text(text: str) -> dict:
    issues = []
    low = text.lower()
    for pat, msg in MOROCCAN_AND_FOREIGN:
        for m in re.finditer(pat, low):
            w = m.group(0)
            if pat.startswith(r"\bك[نتي]") and (w.startswith(KA_FALSE_POSITIVES) or len(w) <= 3):
                continue
            issues.append({"severity": "dialect", "match": w, "advice": msg})
    for pat, msg in AI_SLOP_AND_STRUCTURE:
        for m in re.finditer(pat, low):
            issues.append({"severity": "humanizer", "match": m.group(0), "advice": msg})
    seen, unique = set(), []
    for it in issues:
        key = (it["match"], it["advice"])
        if key not in seen:
            seen.add(key)
            unique.append(it)
    return {"ok": len(unique) == 0, "issue_count": len(unique), "issues": unique}


def main():
    if len(sys.argv) > 1:
        text = Path(sys.argv[1]).read_text(encoding="utf-8")
    else:
        text = sys.stdin.read()
    result = lint_text(text)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(0 if result["ok"] else 1)


if __name__ == "__main__":
    main()
