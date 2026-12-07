<a href="https://vedicscriptures.github.io/docs/rigveda/"><img align="right" width="250" src="https://vedicscriptures.github.io/assets/images/covers/rigveda.webp" alt="The sacrificial fire at dawn"></a>

# Rigveda API

The [Rigveda API](https://vedicscriptures.github.io/rigveda/) serves the Sanskrit Wikisource Saṃhitā transcription in accented Devanagari. This edition contains 10 mandalas, 1,028 suktas and 10,552 numbered mantras.

[Reader & API reference](https://vedicscriptures.github.io/docs/rigveda/) · [JSON index](https://vedicscriptures.github.io/rigveda/) · [Playground](https://vedicscriptures.github.io/?resource=rigveda/1/1/1#playground) · [Kaggle download](https://www.kaggle.com/datasets/ptprashanttripathi/rigveda-api-database)

**Read the opening mantra to Agni**

```sh
curl -fsSL https://vedicscriptures.github.io/rigveda/1/1/1/
```

The canonical JSON lives in `mandalas/`, with one file per mandala. The [website build](https://github.com/vedicscriptures/vedicscriptures.github.io) reads these files to publish the following endpoints.

| GET endpoint | Response |
| --- | --- |
| [/rigveda/](https://vedicscriptures.github.io/rigveda/) | Edition totals and mandala index |
| [/rigveda/1/](https://vedicscriptures.github.io/rigveda/1/) | Mandala 1 and its sukta index |
| [/rigveda/1/1/](https://vedicscriptures.github.io/rigveda/1/1/) | All nine mantras of the first sukta |
| [/rigveda/1/1/1/](https://vedicscriptures.github.io/rigveda/1/1/1/) | The opening Sanskrit mantra |

## Source and license

The transcription is credited to Sanskrit Wikisource contributors and shared under [Creative Commons Attribution-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-sa/4.0/). For attribution and edit history, see the two source pages.

- [ऋग्वेदः/संहिता/सस्वरपाठः/१-५, revision 363001](https://sa.wikisource.org/w/index.php?oldid=363001)
- [ऋग्वेदः/संहिता/सस्वरपाठः/६-१०, revision 39391](https://sa.wikisource.org/w/index.php?oldid=39391)

The import replaces the prefixed line identifiers with numeric mandala, sukta and mantra fields. It preserves the wording, accents, punctuation and line breaks within each mantra. Numbering follows these revisions, including all 103 suktas of mandala 8. Each mandala file identifies its specific source revision and license.

To reproduce the checked-in files, run `python3 scripts/import_rigveda.py` with Python 3.9 or later and an internet connection. Website builds use the checked-in JSON.

## Regenerating IAST

The `iast` field gives the Roman reading of each numbered Sanskrit passage. After importing Sanskrit, run `python scripts/update_iast.py ../rigveda` from a sibling website checkout with `indic-transliteration==2.3.110` installed. Add `--check` to verify every field against its source. [Generator and conventions](https://github.com/vedicscriptures/vedicscriptures.github.io#languages-and-translation-editions)
