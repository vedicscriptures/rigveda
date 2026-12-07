<a href="https://vedicscriptures.github.io/docs/rigveda/"><img align="right" width="250" src="https://vedicscriptures.github.io/assets/images/covers/rigveda.webp" alt="The sacrificial fire at dawn"></a>

# Rigveda API

The [Rigveda API](https://vedicscriptures.github.io/rigveda/) serves the Sanskrit Wikisource Saṃhitā transcription in accented Devanagari. This edition contains 10 mandalas, 1,028 suktas and 10,552 numbered mantras. All 10,552 mantras include English. Hindi is available for 8,766 mantras. See the [coverage and sources for mandalas 6–10](#translation-sources-for-mandalas-610) for the remaining gaps.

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
| [/rigveda/1/1/1/](https://vedicscriptures.github.io/rigveda/1/1/1/) | The opening mantra with Sanskrit, IAST, Hindi and English |

## Source and license

The transcription is credited to Sanskrit Wikisource contributors and shared under [Creative Commons Attribution-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-sa/4.0/). For attribution and edit history, see the two source pages.

- [ऋग्वेदः/संहिता/सस्वरपाठः/१-५, revision 363001](https://sa.wikisource.org/w/index.php?oldid=363001)
- [ऋग्वेदः/संहिता/सस्वरपाठः/६-१०, revision 39391](https://sa.wikisource.org/w/index.php?oldid=39391)

The import replaces the prefixed line identifiers with numeric mandala, sukta and mantra fields. It preserves the wording, accents, punctuation and line breaks within each mantra. Numbering follows these revisions, including all 103 suktas of mandala 8. Each mandala file identifies its specific source revision and license.

To reproduce the checked-in files, run `python3 scripts/import_rigveda.py` with Python 3.9 or later and an internet connection. The importer retains IAST and translations when the Sanskrit matches and asks for review if a translated mantra changes. Website builds use the checked-in JSON.

## Translation pages for mandala 1

Each mantra in the first mandala contains `translations.hi` and `translations.en`. The same two fields appear in the individual mantra and in its parent sukta. Open [1.1.1 in the playground](https://vedicscriptures.github.io/?resource=rigveda/1/1/1#playground) or read the [final sukta](https://vedicscriptures.github.io/docs/rigveda/1/191/).

**Hindi.** Swami Dayananda Saraswati’s *Ṛgvedabhāṣyam* gives one or more interpretations in each *padārthānvayabhāṣā*, with the Sanskrit words in parentheses. The Hindi comes from the Ved Portal transcription of this section and was compared with the *Ṛgveda Prathama Maṇḍala (Hindī Bhāṣya)* printed by the Sarvadeshik Arya Pratinidhi Sabha. The scan’s title page identifies it as the Arya Samaj centenary edition. The Hindi for 1.1.2 and 1.1.3 was transcribed from printed pp. 3 and 5, taking the word glosses on either side of the prose discussion. The table counts PDF pages from the cover. Spacing and transcription errors have been corrected and editorial footnotes omitted. [Complete mandala scan](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf) · [Earlier Vedic Press, Kashi printing](https://archive.org/details/nyRn_rigveda-bhashyam-by-sri-dayananda-saraswati-with-sanskrit-and-hindi-commentary-1) · [Ved Portal](https://www.xn--j2b3a4c.com/rigveda/1/1/1)

**English.** Ralph T. H. Griffith, *The Hymns of the Rigveda*, vol. I, second edition, Benares, 1896, Book I, printed pp. 1–257 and Appendix I, pp. 649–650. The English Wikisource hymn transcriptions were compared with scans of the printed translation. The table links each hymn revision and the corresponding scan. At 1.3.10 the text follows the first edition, p. 6. [Second edition](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu) · [Digital Library of India scan](https://archive.org/download/in.ernet.dli.2015.104118/2015.104118.Hymns-Of-The-Rigveda-Voli.pdf) · [First edition, 1889](https://archive.org/download/hymnsrigveda02grifgoog/hymnsrigveda02grifgoog.pdf#page=35)

**Numbering and translation choices.** In 1.65–70 the editions group adjacent short stanzas. The API retains each Sanskrit address. The thirty pairs share Dayananda’s Hindi gloss, and their English follows the corresponding lines in Griffith. At 1.65.1–2 his English interweaves the two stanzas, so each record includes the complete couplet. The eleventh mantra of 1.70 stands on its own. At 1.108.10 Dayananda refers to the preceding verse, so the project supplies a Hindi rendering with the order of the three regions as printed in 1.108.10. Griffith gives 1.126.6–7 and 1.179.3–4 in Latin. The project translated those four stanzas into English from his appendix. [1.126.6–7 on p. 649](https://archive.org/download/in.ernet.dli.2015.104118/2015.104118.Hymns-Of-The-Rigveda-Voli.pdf#page=660) · [1.179 on p. 650](https://archive.org/download/in.ernet.dli.2015.104118/2015.104118.Hymns-Of-The-Rigveda-Voli.pdf#page=661)

**Reuse.** Dayananda’s original Hindi and Griffith’s printed translation are in the public domain. Credit English Wikisource contributors for their digital transcription under CC BY-SA 4.0. The project’s translation additions and JSON adaptation use the same license. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

| Sukta | Mantras | Hindi scan (PDF pages) | English scan (viewer pages) | Transcriptions |
| --- | ---: | --- | --- | --- |
| [1](https://vedicscriptures.github.io/rigveda/1/1/) | 9 | [34–40](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=34) | [20–21](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=20) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/1/1) · [English](https://en.wikisource.org/w/index.php?oldid=14400993) |
| [2](https://vedicscriptures.github.io/rigveda/1/2/) | 9 | [41–43](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=41) | [21–22](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=21) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/2/1) · [English](https://en.wikisource.org/w/index.php?oldid=14400994) |
| [3](https://vedicscriptures.github.io/rigveda/1/3/) | 12 | [44–49](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=44) | [22–23](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=22), [first edition 33–36](https://archive.org/download/hymnsrigveda02grifgoog/hymnsrigveda02grifgoog.pdf#page=33) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/3/1) · [English](https://en.wikisource.org/w/index.php?oldid=14400995) |
| [4](https://vedicscriptures.github.io/rigveda/1/4/) | 10 | [50–53](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=50) | [23](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=23) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/4/1) · [English](https://en.wikisource.org/w/index.php?oldid=14400996) |
| [5](https://vedicscriptures.github.io/rigveda/1/5/) | 10 | [54–60](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=54) | [24](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=24) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/5/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396867) |
| [6](https://vedicscriptures.github.io/rigveda/1/6/) | 10 | [60–66](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=60) | [24–26](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=24) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/6/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396878) |
| [7](https://vedicscriptures.github.io/rigveda/1/7/) | 10 | [67–71](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=67) | [26–27](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=26) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/7/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396889) |
| [8](https://vedicscriptures.github.io/rigveda/1/8/) | 10 | [71–75](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=71) | [27–29](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=27) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/8/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396900) |
| [9](https://vedicscriptures.github.io/rigveda/1/9/) | 10 | [76–80](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=76) | [29](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=29) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/9/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396911) |
| [10](https://vedicscriptures.github.io/rigveda/1/10/) | 12 | [81–85](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=81) | [30–31](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=30) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/10/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396730) |
| [11](https://vedicscriptures.github.io/rigveda/1/11/) | 8 | [86–89](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=86) | [31–33](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=31) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/11/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396742) |
| [12](https://vedicscriptures.github.io/rigveda/1/12/) | 12 | [90–96](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=90) | [33–34](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=33) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/12/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396753) |
| [13](https://vedicscriptures.github.io/rigveda/1/13/) | 12 | [97–101](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=97) | [34–36](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=34) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/13/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396764) |
| [14](https://vedicscriptures.github.io/rigveda/1/14/) | 12 | [102–107](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=102) | [36–37](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=36) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/14/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396775) |
| [15](https://vedicscriptures.github.io/rigveda/1/15/) | 12 | [107–111](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=107) | [37–39](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=37) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/15/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396788) |
| [16](https://vedicscriptures.github.io/rigveda/1/16/) | 9 | [112–115](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=112) | [39](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=39) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/16/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396799) |
| [17](https://vedicscriptures.github.io/rigveda/1/17/) | 9 | [115–118](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=115) | [40](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=40) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/17/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396810) |
| [18](https://vedicscriptures.github.io/rigveda/1/18/) | 9 | [119–124](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=119) | [40–41](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=40) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/18/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396822) |
| [19](https://vedicscriptures.github.io/rigveda/1/19/) | 9 | [124–127](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=124) | [42](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=42) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/19/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396833) |
| [20](https://vedicscriptures.github.io/rigveda/1/20/) | 8 | [128–132](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=128) | [42–43](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=42) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/20/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396837) |
| [21](https://vedicscriptures.github.io/rigveda/1/21/) | 6 | [133–135](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=133) | [43–44](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=43) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/21/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396838) |
| [22](https://vedicscriptures.github.io/rigveda/1/22/) | 21 | [135–143](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=135) | [44–46](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=44) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/22/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396839) |
| [23](https://vedicscriptures.github.io/rigveda/1/23/) | 24 | [144–152](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=144) | [47–49](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=47) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/23/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396840) |
| [24](https://vedicscriptures.github.io/rigveda/1/24/) | 15 | [153–163](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=153) | [49–51](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=49) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/24/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396841) |
| [25](https://vedicscriptures.github.io/rigveda/1/25/) | 21 | [163–169](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=163) | [51–53](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=51) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/25/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396843) |
| [26](https://vedicscriptures.github.io/rigveda/1/26/) | 10 | [169–172](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=169) | [53](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=53) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/26/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396844) |
| [27](https://vedicscriptures.github.io/rigveda/1/27/) | 13 | [173–175](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=173) | [54–55](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=54) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/27/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396845) |
| [28](https://vedicscriptures.github.io/rigveda/1/28/) | 9 | [176–179](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=176) | [55–56](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=55) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/28/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396846) |
| [29](https://vedicscriptures.github.io/rigveda/1/29/) | 7 | [180–183](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=180) | [56–57](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=56) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/29/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396847) |
| [30](https://vedicscriptures.github.io/rigveda/1/30/) | 22 | [184–192](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=184) | [57–59](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=57) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/30/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396848) |
| [31](https://vedicscriptures.github.io/rigveda/1/31/) | 18 | [193–201](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=193) | [59–61](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=59) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/31/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396849) |
| [32](https://vedicscriptures.github.io/rigveda/1/32/) | 15 | [202–209](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=202) | [62–64](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=62) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/32/1) · [English](https://en.wikisource.org/w/index.php?oldid=14400997) |
| [33](https://vedicscriptures.github.io/rigveda/1/33/) | 15 | [212–220](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=212) | [64–66](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=64) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/33/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396850) |
| [34](https://vedicscriptures.github.io/rigveda/1/34/) | 12 | [220–227](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=220) | [66–67](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=66) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/34/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396851) |
| [35](https://vedicscriptures.github.io/rigveda/1/35/) | 11 | [228–234](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=228) | [67–68](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=67) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/35/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396852) |
| [36](https://vedicscriptures.github.io/rigveda/1/36/) | 20 | [235–243](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=235) | [69–71](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=69) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/36/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396853) |
| [37](https://vedicscriptures.github.io/rigveda/1/37/) | 15 | [244–252](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=244) | [71–72](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=71) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/37/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396854) |
| [38](https://vedicscriptures.github.io/rigveda/1/38/) | 15 | [253–258](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=253) | [72–74](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=72) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/38/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396855) |
| [39](https://vedicscriptures.github.io/rigveda/1/39/) | 10 | [259–265](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=259) | [74–75](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=74) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/39/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396856) |
| [40](https://vedicscriptures.github.io/rigveda/1/40/) | 8 | [265–268](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=265) | [75–76](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=75) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/40/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396857) |
| [41](https://vedicscriptures.github.io/rigveda/1/41/) | 9 | [269–272](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=269) | [76–77](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=76) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/41/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396858) |
| [42](https://vedicscriptures.github.io/rigveda/1/42/) | 10 | [272–276](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=272) | [77–78](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=77) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/42/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396859) |
| [43](https://vedicscriptures.github.io/rigveda/1/43/) | 9 | [276–279](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=276) | [78–79](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=78) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/43/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396860) |
| [44](https://vedicscriptures.github.io/rigveda/1/44/) | 14 | [279–284](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=279) | [79–80](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=79) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/44/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396861) |
| [45](https://vedicscriptures.github.io/rigveda/1/45/) | 10 | [285–291](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=285) | [81](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=81) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/45/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396862) |
| [46](https://vedicscriptures.github.io/rigveda/1/46/) | 15 | [291–295](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=291) | [82–83](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=82) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/46/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396863) |
| [47](https://vedicscriptures.github.io/rigveda/1/47/) | 10 | [296–300](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=296) | [83–84](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=83) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/47/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396864) |
| [48](https://vedicscriptures.github.io/rigveda/1/48/) | 16 | [300–307](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=300) | [84–86](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=84) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/48/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396865) |
| [49](https://vedicscriptures.github.io/rigveda/1/49/) | 4 | [307–309](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=307) | [86](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=86) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/49/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396866) |
| [50](https://vedicscriptures.github.io/rigveda/1/50/) | 13 | [309–313](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=309) | [86–87](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=86) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/50/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396868) |
| [51](https://vedicscriptures.github.io/rigveda/1/51/) | 15 | [314–320](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=314) | [88–90](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=88) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/51/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396869) |
| [52](https://vedicscriptures.github.io/rigveda/1/52/) | 15 | [321–327](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=321) | [90–92](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=90) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/52/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396870) |
| [53](https://vedicscriptures.github.io/rigveda/1/53/) | 11 | [328–333](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=328) | [92–94](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=92) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/53/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396871) |
| [54](https://vedicscriptures.github.io/rigveda/1/54/) | 11 | [334–339](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=334) | [94–95](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=94) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/54/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396872) |
| [55](https://vedicscriptures.github.io/rigveda/1/55/) | 8 | [339–343](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=339) | [95–96](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=95) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/55/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396873) |
| [56](https://vedicscriptures.github.io/rigveda/1/56/) | 6 | [344–346](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=344) | [97](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=97) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/56/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396874) |
| [57](https://vedicscriptures.github.io/rigveda/1/57/) | 6 | [346–349](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=346) | [97–98](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=97) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/57/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396875) |
| [58](https://vedicscriptures.github.io/rigveda/1/58/) | 9 | [349–351](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=349) | [98–99](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=98) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/58/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396876) |
| [59](https://vedicscriptures.github.io/rigveda/1/59/) | 7 | [352–355](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=352) | [99–100](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=99) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/59/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396877) |
| [60](https://vedicscriptures.github.io/rigveda/1/60/) | 5 | [355–357](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=355) | [100–101](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=100) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/60/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396879) |
| [61](https://vedicscriptures.github.io/rigveda/1/61/) | 16 | [358–365](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=358) | [101–103](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=101) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/61/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396880) |
| [62](https://vedicscriptures.github.io/rigveda/1/62/) | 13 | [366–372](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=366) | [103–105](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=103) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/62/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396881) |
| [63](https://vedicscriptures.github.io/rigveda/1/63/) | 9 | [372–376](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=372) | [105–106](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=105) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/63/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396882) |
| [64](https://vedicscriptures.github.io/rigveda/1/64/) | 15 | [377–383](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=377) | [106–108](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=106) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/64/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396883) |
| [65](https://vedicscriptures.github.io/rigveda/1/65/) | 10 | [383–384](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=383) | [109](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=109) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/65/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396884) |
| [66](https://vedicscriptures.github.io/rigveda/1/66/) | 10 | [385–387](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=385) | [109–110](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=109) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/66/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396885) |
| [67](https://vedicscriptures.github.io/rigveda/1/67/) | 10 | [387–390](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=387) | [110–111](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=110) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/67/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396886) |
| [68](https://vedicscriptures.github.io/rigveda/1/68/) | 10 | [391–392](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=391) | [111](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=111) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/68/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396887) |
| [69](https://vedicscriptures.github.io/rigveda/1/69/) | 10 | [392–393](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=392) | [112](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=112) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/69/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396888) |
| [70](https://vedicscriptures.github.io/rigveda/1/70/) | 11 | [393–396](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=393) | [112–113](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=112) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/70/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396890) |
| [71](https://vedicscriptures.github.io/rigveda/1/71/) | 10 | [396–401](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=396) | [113–114](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=113) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/71/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396891) |
| [72](https://vedicscriptures.github.io/rigveda/1/72/) | 10 | [402–406](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=402) | [115–116](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=115) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/72/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396892) |
| [73](https://vedicscriptures.github.io/rigveda/1/73/) | 10 | [407–411](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=407) | [116–117](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=116) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/73/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396893) |
| [74](https://vedicscriptures.github.io/rigveda/1/74/) | 9 | [411–414](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=411) | [118](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=118) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/74/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396894) |
| [75](https://vedicscriptures.github.io/rigveda/1/75/) | 5 | [414–416](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=414) | [118](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=118) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/75/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396895) |
| [76](https://vedicscriptures.github.io/rigveda/1/76/) | 5 | [416–418](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=416) | [119](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=119) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/76/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396896) |
| [77](https://vedicscriptures.github.io/rigveda/1/77/) | 5 | [418–420](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=418) | [119–120](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=119) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/77/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396897) |
| [78](https://vedicscriptures.github.io/rigveda/1/78/) | 5 | [421–422](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=421) | [120](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=120) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/78/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396898) |
| [79](https://vedicscriptures.github.io/rigveda/1/79/) | 12 | [423–426](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=423) | [120–121](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=120) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/79/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396899) |
| [80](https://vedicscriptures.github.io/rigveda/1/80/) | 16 | [427–434](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=427) | [122–123](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=122) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/80/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396901) |
| [81](https://vedicscriptures.github.io/rigveda/1/81/) | 9 | [435–438](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=435) | [123–124](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=123) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/81/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396902) |
| [82](https://vedicscriptures.github.io/rigveda/1/82/) | 6 | [439–441](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=439) | [124–125](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=124) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/82/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396903) |
| [83](https://vedicscriptures.github.io/rigveda/1/83/) | 6 | [441–444](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=441) | [125–126](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=125) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/83/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396904) |
| [84](https://vedicscriptures.github.io/rigveda/1/84/) | 20 | [445–453](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=445) | [126–128](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=126) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/84/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396905) |
| [85](https://vedicscriptures.github.io/rigveda/1/85/) | 12 | [453–459](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=453) | [128–130](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=128) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/85/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396906) |
| [86](https://vedicscriptures.github.io/rigveda/1/86/) | 10 | [459–462](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=459) | [130](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=130) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/86/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396907) |
| [87](https://vedicscriptures.github.io/rigveda/1/87/) | 6 | [463–466](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=463) | [131](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=131) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/87/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396908) |
| [88](https://vedicscriptures.github.io/rigveda/1/88/) | 6 | [466–469](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=466) | [132](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=132) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/88/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396909) |
| [89](https://vedicscriptures.github.io/rigveda/1/89/) | 10 | [469–474](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=469) | [132–134](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=132) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/89/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396910) |
| [90](https://vedicscriptures.github.io/rigveda/1/90/) | 9 | [475–477](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=475) | [134](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=134) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/90/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396912) |
| [91](https://vedicscriptures.github.io/rigveda/1/91/) | 23 | [478–487](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=478) | [134–136](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=134) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/91/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396913) |
| [92](https://vedicscriptures.github.io/rigveda/1/92/) | 18 | [488–496](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=488) | [137–139](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=137) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/92/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396914) |
| [93](https://vedicscriptures.github.io/rigveda/1/93/) | 12 | [497–507](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=497) | [139–140](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=139) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/93/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396915) |
| [94](https://vedicscriptures.github.io/rigveda/1/94/) | 16 | [508–513](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=508) | [140–142](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=140) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/94/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396916) |
| [95](https://vedicscriptures.github.io/rigveda/1/95/) | 11 | [514–518](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=514) | [142–144](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=142) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/95/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396917) |
| [96](https://vedicscriptures.github.io/rigveda/1/96/) | 9 | [518–522](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=518) | [144–145](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=144) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/96/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396918) |
| [97](https://vedicscriptures.github.io/rigveda/1/97/) | 8 | [522–523](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=522) | [145–146](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=145) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/97/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396919) |
| [98](https://vedicscriptures.github.io/rigveda/1/98/) | 3 | [523–525](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=523) | [146](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=146) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/98/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396920) |
| [99](https://vedicscriptures.github.io/rigveda/1/99/) | 1 | [525](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=525) | [146](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=146) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/99/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396921) |
| [100](https://vedicscriptures.github.io/rigveda/1/100/) | 19 | [526–537](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=526) | [147–149](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=147) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/100/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396731) |
| [101](https://vedicscriptures.github.io/rigveda/1/101/) | 11 | [537–542](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=537) | [149–150](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=149) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/101/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396732) |
| [102](https://vedicscriptures.github.io/rigveda/1/102/) | 11 | [542–548](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=542) | [151–152](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=151) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/102/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396733) |
| [103](https://vedicscriptures.github.io/rigveda/1/103/) | 8 | [549–552](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=549) | [152–153](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=152) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/103/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396734) |
| [104](https://vedicscriptures.github.io/rigveda/1/104/) | 9 | [553–557](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=553) | [153–154](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=153) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/104/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396736) |
| [105](https://vedicscriptures.github.io/rigveda/1/105/) | 19 | [558–567](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=558) | [155–157](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=155) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/105/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396737) |
| [106](https://vedicscriptures.github.io/rigveda/1/106/) | 7 | [567–570](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=567) | [157–158](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=157) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/106/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396738) |
| [107](https://vedicscriptures.github.io/rigveda/1/107/) | 3 | [571–574](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=571) | [158–159](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=158) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/107/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396739) |
| [108](https://vedicscriptures.github.io/rigveda/1/108/) | 13 | [574–580](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=574) | [159–160](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=159) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/108/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396740) |
| [109](https://vedicscriptures.github.io/rigveda/1/109/) | 8 | [580–584](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=580) | [160–161](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=160) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/109/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396741) |
| [110](https://vedicscriptures.github.io/rigveda/1/110/) | 9 | [584–588](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=584) | [161–163](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=161) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/110/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396743) |
| [111](https://vedicscriptures.github.io/rigveda/1/111/) | 5 | [589–591](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=589) | [163](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=163) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/111/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396744) |
| [112](https://vedicscriptures.github.io/rigveda/1/112/) | 25 | [591–603](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=591) | [163–168](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=163) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/112/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396745) |
| [113](https://vedicscriptures.github.io/rigveda/1/113/) | 20 | [604–612](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=604) | [168–170](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=168) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/113/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396746) |
| [114](https://vedicscriptures.github.io/rigveda/1/114/) | 11 | [613–618](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=613) | [171–172](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=171) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/114/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396747) |
| [115](https://vedicscriptures.github.io/rigveda/1/115/) | 6 | [618–621](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=618) | [172–173](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=172) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/115/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396748) |
| [116](https://vedicscriptures.github.io/rigveda/1/116/) | 25 | [622–634](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=622) | [173–176](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=173) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/116/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396749) |
| [117](https://vedicscriptures.github.io/rigveda/1/117/) | 25 | [635–645](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=635) | [176–179](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=176) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/117/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396750) |
| [118](https://vedicscriptures.github.io/rigveda/1/118/) | 11 | [645–649](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=645) | [180–181](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=180) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/118/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396751) |
| [119](https://vedicscriptures.github.io/rigveda/1/119/) | 10 | [649–654](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=649) | [181–182](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=181) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/119/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396752) |
| [120](https://vedicscriptures.github.io/rigveda/1/120/) | 12 | [654–659](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=654) | [182–183](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=182) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/120/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396754) |
| [121](https://vedicscriptures.github.io/rigveda/1/121/) | 15 | [660–667](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=660) | [183–186](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=183) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/121/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396755) |
| [122](https://vedicscriptures.github.io/rigveda/1/122/) | 15 | [668–674](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=668) | [186–188](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=186) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/122/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396756) |
| [123](https://vedicscriptures.github.io/rigveda/1/123/) | 13 | [675–680](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=675) | [188–190](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=188) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/123/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396757) |
| [124](https://vedicscriptures.github.io/rigveda/1/124/) | 13 | [681–687](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=681) | [190–192](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=190) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/124/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396758) |
| [125](https://vedicscriptures.github.io/rigveda/1/125/) | 7 | [688–693](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=688) | [192–193](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=192) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/125/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396759) |
| [126](https://vedicscriptures.github.io/rigveda/1/126/) | 7 | [694–696](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=694) | [193](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=193), [appendix 660](https://archive.org/download/in.ernet.dli.2015.104118/2015.104118.Hymns-Of-The-Rigveda-Voli.pdf#page=660) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/126/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396760) |
| [127](https://vedicscriptures.github.io/rigveda/1/127/) | 11 | [697–703](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=697) | [194–196](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=194) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/127/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396761) |
| [128](https://vedicscriptures.github.io/rigveda/1/128/) | 8 | [703–708](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=703) | [196–197](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=196) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/128/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396762) |
| [129](https://vedicscriptures.github.io/rigveda/1/129/) | 11 | [709–716](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=709) | [197–199](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=197) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/129/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396763) |
| [130](https://vedicscriptures.github.io/rigveda/1/130/) | 10 | [716–722](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=716) | [199–201](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=199) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/130/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396765) |
| [131](https://vedicscriptures.github.io/rigveda/1/131/) | 7 | [723–727](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=723) | [201–202](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=201) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/131/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396766) |
| [132](https://vedicscriptures.github.io/rigveda/1/132/) | 6 | [728–729](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=728) | [202–204](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=202) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/132/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396767) |
| [133](https://vedicscriptures.github.io/rigveda/1/133/) | 7 | [730–732](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=730) | [204](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=204) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/133/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396768) |
| [134](https://vedicscriptures.github.io/rigveda/1/134/) | 6 | [733–737](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=733) | [205–206](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=205) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/134/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396769) |
| [135](https://vedicscriptures.github.io/rigveda/1/135/) | 9 | [737–743](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=737) | [206–207](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=206) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/135/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396770) |
| [136](https://vedicscriptures.github.io/rigveda/1/136/) | 7 | [743–747](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=743) | [207–209](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=207) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/136/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396771) |
| [137](https://vedicscriptures.github.io/rigveda/1/137/) | 3 | [748–749](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=748) | [209](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=209) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/137/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396772) |
| [138](https://vedicscriptures.github.io/rigveda/1/138/) | 4 | [750–752](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=750) | [209–210](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=209) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/138/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396773) |
| [139](https://vedicscriptures.github.io/rigveda/1/139/) | 11 | [752–758](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=752) | [210–212](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=210) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/139/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396774) |
| [140](https://vedicscriptures.github.io/rigveda/1/140/) | 13 | [759–765](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=759) | [212–214](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=212) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/140/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396776) |
| [141](https://vedicscriptures.github.io/rigveda/1/141/) | 13 | [765–771](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=765) | [214–216](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=214) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/141/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396778) |
| [142](https://vedicscriptures.github.io/rigveda/1/142/) | 13 | [771–776](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=771) | [216–217](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=216) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/142/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396779) |
| [143](https://vedicscriptures.github.io/rigveda/1/143/) | 8 | [776–780](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=776) | [217–218](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=217) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/143/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396780) |
| [144](https://vedicscriptures.github.io/rigveda/1/144/) | 7 | [780–783](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=780) | [218–219](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=218) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/144/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396782) |
| [145](https://vedicscriptures.github.io/rigveda/1/145/) | 5 | [784–786](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=784) | [219–220](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=219) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/145/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396783) |
| [146](https://vedicscriptures.github.io/rigveda/1/146/) | 5 | [786–788](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=786) | [220](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=220) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/146/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396784) |
| [147](https://vedicscriptures.github.io/rigveda/1/147/) | 5 | [789–791](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=789) | [221](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=221) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/147/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396785) |
| [148](https://vedicscriptures.github.io/rigveda/1/148/) | 5 | [791–793](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=791) | [221–222](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=221) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/148/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396786) |
| [149](https://vedicscriptures.github.io/rigveda/1/149/) | 5 | [793–795](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=793) | [222](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=222) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/149/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396787) |
| [150](https://vedicscriptures.github.io/rigveda/1/150/) | 3 | [796](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=796) | [222](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=222) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/150/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396789) |
| [151](https://vedicscriptures.github.io/rigveda/1/151/) | 9 | [797–801](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=797) | [223–224](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=223) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/151/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396790) |
| [152](https://vedicscriptures.github.io/rigveda/1/152/) | 7 | [801–806](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=801) | [224–225](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=224) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/152/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396791) |
| [153](https://vedicscriptures.github.io/rigveda/1/153/) | 4 | [806–808](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=806) | [225](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=225) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/153/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396792) |
| [154](https://vedicscriptures.github.io/rigveda/1/154/) | 6 | [808–811](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=808) | [226](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=226) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/154/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396793) |
| [155](https://vedicscriptures.github.io/rigveda/1/155/) | 6 | [811–814](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=811) | [226–227](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=226) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/155/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396794) |
| [156](https://vedicscriptures.github.io/rigveda/1/156/) | 5 | [814–817](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=814) | [227–228](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=227) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/156/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396795) |
| [157](https://vedicscriptures.github.io/rigveda/1/157/) | 6 | [817–819](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=817) | [228–229](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=228) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/157/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396796) |
| [158](https://vedicscriptures.github.io/rigveda/1/158/) | 6 | [820–822](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=820) | [229–230](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=229) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/158/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396797) |
| [159](https://vedicscriptures.github.io/rigveda/1/159/) | 5 | [823–825](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=823) | [230](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=230) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/159/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396798) |
| [160](https://vedicscriptures.github.io/rigveda/1/160/) | 5 | [825–827](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=825) | [230–231](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=230) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/160/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396800) |
| [161](https://vedicscriptures.github.io/rigveda/1/161/) | 14 | [828–834](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=828) | [231–233](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=231) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/161/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396801) |
| [162](https://vedicscriptures.github.io/rigveda/1/162/) | 22 | [834–844](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=834) | [233–236](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=233) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/162/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396802) |
| [163](https://vedicscriptures.github.io/rigveda/1/163/) | 13 | [844–850](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=844) | [236–238](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=236) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/163/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396803) |
| [164](https://vedicscriptures.github.io/rigveda/1/164/) | 52 | [850–875](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=850) | [238–247](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=238) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/164/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396804) |
| [165](https://vedicscriptures.github.io/rigveda/1/165/) | 15 | [875–882](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=875) | [247–249](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=247) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/165/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396805) |
| [166](https://vedicscriptures.github.io/rigveda/1/166/) | 15 | [882–889](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=882) | [249–250](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=249) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/166/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396806) |
| [167](https://vedicscriptures.github.io/rigveda/1/167/) | 11 | [889–894](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=889) | [251–252](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=251) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/167/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396807) |
| [168](https://vedicscriptures.github.io/rigveda/1/168/) | 10 | [894–898](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=894) | [252–253](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=252) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/168/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396808) |
| [169](https://vedicscriptures.github.io/rigveda/1/169/) | 8 | [899–902](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=899) | [253–254](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=253) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/169/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396809) |
| [170](https://vedicscriptures.github.io/rigveda/1/170/) | 5 | [902–904](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=902) | [254–255](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=254) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/170/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396811) |
| [171](https://vedicscriptures.github.io/rigveda/1/171/) | 6 | [905–907](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=905) | [255–256](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=255) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/171/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396812) |
| [172](https://vedicscriptures.github.io/rigveda/1/172/) | 3 | [907–908](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=907) | [256](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=256) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/172/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396813) |
| [173](https://vedicscriptures.github.io/rigveda/1/173/) | 13 | [909–914](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=909) | [256–258](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=256) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/173/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396815) |
| [174](https://vedicscriptures.github.io/rigveda/1/174/) | 10 | [915–919](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=915) | [258–259](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=258) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/174/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396816) |
| [175](https://vedicscriptures.github.io/rigveda/1/175/) | 6 | [920–922](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=920) | [259–260](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=259) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/175/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396817) |
| [176](https://vedicscriptures.github.io/rigveda/1/176/) | 6 | [922–924](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=922) | [260](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=260) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/176/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396818) |
| [177](https://vedicscriptures.github.io/rigveda/1/177/) | 5 | [925](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=925) | [261](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=261) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/177/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396819) |
| [178](https://vedicscriptures.github.io/rigveda/1/178/) | 5 | [925–927](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=925) | [261–262](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=261) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/178/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396820) |
| [179](https://vedicscriptures.github.io/rigveda/1/179/) | 6 | [928–932](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=928) | [661](https://archive.org/download/in.ernet.dli.2015.104118/2015.104118.Hymns-Of-The-Rigveda-Voli.pdf#page=661) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/179/1) · [Appendix](https://archive.org/download/in.ernet.dli.2015.104118/2015.104118.Hymns-Of-The-Rigveda-Voli.pdf#page=661) |
| [180](https://vedicscriptures.github.io/rigveda/1/180/) | 10 | [933–937](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=933) | [262–263](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=262) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/180/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396823) |
| [181](https://vedicscriptures.github.io/rigveda/1/181/) | 9 | [937–941](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=937) | [263–264](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=263) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/181/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396824) |
| [182](https://vedicscriptures.github.io/rigveda/1/182/) | 8 | [941–945](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=941) | [264–265](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=264) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/182/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396825) |
| [183](https://vedicscriptures.github.io/rigveda/1/183/) | 6 | [945–948](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=945) | [265–266](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=265) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/183/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396826) |
| [184](https://vedicscriptures.github.io/rigveda/1/184/) | 6 | [948–951](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=948) | [266–267](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=266) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/184/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396827) |
| [185](https://vedicscriptures.github.io/rigveda/1/185/) | 11 | [951–953](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=951) | [267–268](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=267) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/185/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396828) |
| [186](https://vedicscriptures.github.io/rigveda/1/186/) | 11 | [954–957](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=954) | [268–269](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=268) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/186/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396829) |
| [187](https://vedicscriptures.github.io/rigveda/1/187/) | 11 | [957–963](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=957) | [270](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=270) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/187/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396830) |
| [188](https://vedicscriptures.github.io/rigveda/1/188/) | 11 | [963–967](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=963) | [271](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=271) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/188/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396831) |
| [189](https://vedicscriptures.github.io/rigveda/1/189/) | 8 | [967–969](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=967) | [272](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=272) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/189/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396832) |
| [190](https://vedicscriptures.github.io/rigveda/1/190/) | 8 | [969–973](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=969) | [273–274](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=273) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/190/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396834) |
| [191](https://vedicscriptures.github.io/rigveda/1/191/) | 16 | [973–980](https://archive.org/download/in.ernet.dli.2015.402398/2015.402398.Rigved-Prathane.pdf#page=973) | [274–276](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=274) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/1/191/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396835) |

## Translation pages for mandalas 2–5

All 2,362 mantras in these four mandalas have Hindi and English translations. Each individual mantra and its parent sukta return the same two fields, `translations.hi` and `translations.en`. Try the [Gāyatrī mantra, 3.62.10](https://vedicscriptures.github.io/?resource=rigveda/3/62/10#playground), or read the [last sukta of mandala 5](https://vedicscriptures.github.io/docs/rigveda/5/87/).

**Hindi.** Swami Dayananda Saraswati’s *Ṛgvedabhāṣyam*, the Hindi word-by-word interpretation (*padārtha*). The Sanskrit words in parentheses belong to the translation. The Ved Portal transcription was matched to the accented Sanskrit at each address and compared with the four corresponding Hindi volumes. At 2.13.7 the API corrects the terminal verse number. Dayananda explains 5.24.1–2 and 5.24.3–4 in pairs. Both addresses in each pair carry the shared Hindi interpretation, while each has its own English stanza. The table links to the first PDF page of each sukta. [Hindi volumes](https://archive.org/details/RigvedBhashyaRishiDayanand) · [Ved Portal](https://www.xn--j2b3a4c.com/rigveda/2/1/1)

**English.** Ralph T. H. Griffith, *The Hymns of the Rigveda*, vol. I, second edition (Benares, 1896), Books II–V. Each table entry links to the Wikisource revision and the corresponding pages of the printed edition. The API corrects transcription errors and retains Griffith’s historical diction. In 5.44 the online transcription numbers the fourteenth stanza 11. In 5.55 the eighth stanza runs on from the seventh. Both follow the printed numbering here. [Printed volume](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu) · [Second copy](https://archive.org/details/in.ernet.dli.2015.104118)

**Reuse.** Dayananda’s Hindi and Griffith’s published translation are in the public domain. Credit English Wikisource contributors for their digital transcription. The edition’s JSON and transcription corrections are shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Mandala 2 sources

| Sukta | Mantras | Hindi PDF pages | English viewer pages | Transcriptions |
| --- | ---: | --- | --- | --- |
| [2.1](https://vedicscriptures.github.io/rigveda/2/1/) | 16 | [3–17](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=3) | [278–280](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=278) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/1/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397117) |
| [2.2](https://vedicscriptures.github.io/rigveda/2/2/) | 13 | [18–30](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=18) | [280–281](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=280) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/2/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397128) |
| [2.3](https://vedicscriptures.github.io/rigveda/2/3/) | 11 | [31–41](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=31) | [281–283](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=281) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/3/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397140) |
| [2.4](https://vedicscriptures.github.io/rigveda/2/4/) | 9 | [42–50](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=42) | [283–284](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=283) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/4/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397152) |
| [2.5](https://vedicscriptures.github.io/rigveda/2/5/) | 8 | [51–57](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=51) | [284–285](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=284) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/5/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397158) |
| [2.6](https://vedicscriptures.github.io/rigveda/2/6/) | 8 | [58–63](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=58) | [285–286](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=285) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/6/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397159) |
| [2.7](https://vedicscriptures.github.io/rigveda/2/7/) | 6 | [64–67](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=64) | [286](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=286) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/7/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397160) |
| [2.8](https://vedicscriptures.github.io/rigveda/2/8/) | 6 | [68–72](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=68) | [287](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=287) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/8/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397161) |
| [2.9](https://vedicscriptures.github.io/rigveda/2/9/) | 6 | [73–78](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=73) | [287–288](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=287) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/9/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397162) |
| [2.10](https://vedicscriptures.github.io/rigveda/2/10/) | 6 | [79–84](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=79) | [288–289](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=288) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/10/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397118) |
| [2.11](https://vedicscriptures.github.io/rigveda/2/11/) | 21 | [85–103](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=85) | [289–291](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=289) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/11/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397119) |
| [2.12](https://vedicscriptures.github.io/rigveda/2/12/) | 15 | [104–117](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=104) | [291–293](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=291) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/12/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397120) |
| [2.13](https://vedicscriptures.github.io/rigveda/2/13/) | 13 | [118–129](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=118) | [293–295](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=293) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/13/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397121) |
| [2.14](https://vedicscriptures.github.io/rigveda/2/14/) | 12 | [130–140](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=130) | [295–297](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=295) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/14/1) · [English](https://en.wikisource.org/w/index.php?oldid=15681811) |
| [2.15](https://vedicscriptures.github.io/rigveda/2/15/) | 10 | [141–150](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=141) | [297–298](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=297) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/15/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397123) |
| [2.16](https://vedicscriptures.github.io/rigveda/2/16/) | 9 | [151–159](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=151) | [298–299](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=298) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/16/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397124) |
| [2.17](https://vedicscriptures.github.io/rigveda/2/17/) | 9 | [160–168](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=160) | [299–300](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=299) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/17/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397125) |
| [2.18](https://vedicscriptures.github.io/rigveda/2/18/) | 9 | [169–176](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=169) | [300–301](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=300) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/18/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397126) |
| [2.19](https://vedicscriptures.github.io/rigveda/2/19/) | 9 | [177–184](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=177) | [302–303](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=302) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/19/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397127) |
| [2.20](https://vedicscriptures.github.io/rigveda/2/20/) | 9 | [185–192](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=185) | [303–304](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=303) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/20/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397129) |
| [2.21](https://vedicscriptures.github.io/rigveda/2/21/) | 6 | [193–198](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=193) | [304–305](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=304) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/21/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397130) |
| [2.22](https://vedicscriptures.github.io/rigveda/2/22/) | 4 | [199–203](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=199) | [305](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=305) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/22/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397131) |
| [2.23](https://vedicscriptures.github.io/rigveda/2/23/) | 19 | [204–221](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=204) | [306–308](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=306) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/23/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397132) |
| [2.24](https://vedicscriptures.github.io/rigveda/2/24/) | 16 | [223–236](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=223) | [308–310](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=308) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/24/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397133) |
| [2.25](https://vedicscriptures.github.io/rigveda/2/25/) | 5 | [238–242](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=238) | [310](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=310) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/25/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397134) |
| [2.26](https://vedicscriptures.github.io/rigveda/2/26/) | 4 | [243–246](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=243) | [310–311](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=310) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/26/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397135) |
| [2.27](https://vedicscriptures.github.io/rigveda/2/27/) | 17 | [247–262](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=247) | [311–313](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=311) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/27/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397136) |
| [2.28](https://vedicscriptures.github.io/rigveda/2/28/) | 11 | [263–272](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=263) | [313–314](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=313) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/28/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397137) |
| [2.29](https://vedicscriptures.github.io/rigveda/2/29/) | 7 | [273–279](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=273) | [314–315](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=314) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/29/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397138) |
| [2.30](https://vedicscriptures.github.io/rigveda/2/30/) | 11 | [280–290](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=280) | [315–316](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=315) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/30/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397141) |
| [2.31](https://vedicscriptures.github.io/rigveda/2/31/) | 7 | [291–297](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=291) | [316–317](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=316) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/31/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397142) |
| [2.32](https://vedicscriptures.github.io/rigveda/2/32/) | 8 | [298–305](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=298) | [317–318](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=317) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/32/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397143) |
| [2.33](https://vedicscriptures.github.io/rigveda/2/33/) | 15 | [306–319](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=306) | [318–320](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=318) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/33/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397144) |
| [2.34](https://vedicscriptures.github.io/rigveda/2/34/) | 15 | [320–334](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=320) | [320–322](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=320) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/34/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397145) |
| [2.35](https://vedicscriptures.github.io/rigveda/2/35/) | 15 | [335–348](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=335) | [322–324](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=322) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/35/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397146) |
| [2.36](https://vedicscriptures.github.io/rigveda/2/36/) | 6 | [349–354](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=349) | [324–325](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=324) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/36/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397148) |
| [2.37](https://vedicscriptures.github.io/rigveda/2/37/) | 6 | [355–360](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=355) | [325–326](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=325) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/37/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397149) |
| [2.38](https://vedicscriptures.github.io/rigveda/2/38/) | 11 | [361–371](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=361) | [326–327](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=326) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/38/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397150) |
| [2.39](https://vedicscriptures.github.io/rigveda/2/39/) | 8 | [372–379](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=372) | [327–328](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=327) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/39/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397151) |
| [2.40](https://vedicscriptures.github.io/rigveda/2/40/) | 6 | [380–385](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=380) | [328–329](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=328) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/40/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397153) |
| [2.41](https://vedicscriptures.github.io/rigveda/2/41/) | 21 | [386–400](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=386) | [329–331](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=329) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/41/1) · [English](https://en.wikisource.org/w/index.php?oldid=14504593) |
| [2.42](https://vedicscriptures.github.io/rigveda/2/42/) | 3 | [401–403](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=401) | [331](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=331) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/42/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397155) |
| [2.43](https://vedicscriptures.github.io/rigveda/2/43/) | 3 | [404–407](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal2Final.pdf#page=404) | [331–332](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=331) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/2/43/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397156) |

## Mandala 3 sources

| Sukta | Mantras | Hindi PDF pages | English viewer pages | Transcriptions |
| --- | ---: | --- | --- | --- |
| [3.1](https://vedicscriptures.github.io/rigveda/3/1/) | 23 | [2–21](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=2) | [334–337](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=334) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/1/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397163) |
| [3.2](https://vedicscriptures.github.io/rigveda/3/2/) | 15 | [22–34](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=22) | [337–339](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=337) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/2/1) · [English](https://en.wikisource.org/w/index.php?oldid=15397296) |
| [3.3](https://vedicscriptures.github.io/rigveda/3/3/) | 11 | [35–44](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=35) | [339–340](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=339) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/3/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397187) |
| [3.4](https://vedicscriptures.github.io/rigveda/3/4/) | 11 | [45–54](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=45) | [340–342](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=340) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/4/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397199) |
| [3.5](https://vedicscriptures.github.io/rigveda/3/5/) | 11 | [55–64](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=55) | [342–343](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=342) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/5/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397211) |
| [3.6](https://vedicscriptures.github.io/rigveda/3/6/) | 11 | [65–74](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=65) | [343–344](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=343) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/6/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397223) |
| [3.7](https://vedicscriptures.github.io/rigveda/3/7/) | 11 | [75–84](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=75) | [345–346](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=345) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/7/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397227) |
| [3.8](https://vedicscriptures.github.io/rigveda/3/8/) | 11 | [85–94](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=85) | [346–348](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=346) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/8/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397228) |
| [3.9](https://vedicscriptures.github.io/rigveda/3/9/) | 9 | [95–102](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=95) | [348–349](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=348) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/9/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397229) |
| [3.10](https://vedicscriptures.github.io/rigveda/3/10/) | 9 | [103–109](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=103) | [349](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=349) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/10/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397164) |
| [3.11](https://vedicscriptures.github.io/rigveda/3/11/) | 9 | [110–115](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=110) | [349–350](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=349) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/11/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397165) |
| [3.12](https://vedicscriptures.github.io/rigveda/3/12/) | 9 | [116–121](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=116) | [350–351](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=350) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/12/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397166) |
| [3.13](https://vedicscriptures.github.io/rigveda/3/13/) | 7 | [122–127](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=122) | [351](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=351) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/13/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397167) |
| [3.14](https://vedicscriptures.github.io/rigveda/3/14/) | 7 | [128–133](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=128) | [352](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=352) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/14/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397168) |
| [3.15](https://vedicscriptures.github.io/rigveda/3/15/) | 7 | [134–140](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=134) | [352–353](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=352) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/15/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397169) |
| [3.16](https://vedicscriptures.github.io/rigveda/3/16/) | 6 | [141–145](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=141) | [353–354](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=353) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/16/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397170) |
| [3.17](https://vedicscriptures.github.io/rigveda/3/17/) | 5 | [146–150](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=146) | [354](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=354) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/17/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397171) |
| [3.18](https://vedicscriptures.github.io/rigveda/3/18/) | 5 | [151–155](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=151) | [354–355](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=354) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/18/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397172) |
| [3.19](https://vedicscriptures.github.io/rigveda/3/19/) | 5 | [156–160](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=156) | [355](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=355) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/19/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397173) |
| [3.20](https://vedicscriptures.github.io/rigveda/3/20/) | 5 | [161–165](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=161) | [355–356](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=355) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/20/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397175) |
| [3.21](https://vedicscriptures.github.io/rigveda/3/21/) | 5 | [166–169](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=166) | [356–357](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=356) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/21/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397176) |
| [3.22](https://vedicscriptures.github.io/rigveda/3/22/) | 5 | [171–175](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=171) | [357](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=357) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/22/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397177) |
| [3.23](https://vedicscriptures.github.io/rigveda/3/23/) | 5 | [176–180](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=176) | [357–358](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=357) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/23/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397178) |
| [3.24](https://vedicscriptures.github.io/rigveda/3/24/) | 5 | [181–184](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=181) | [358](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=358) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/24/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397179) |
| [3.25](https://vedicscriptures.github.io/rigveda/3/25/) | 5 | [185–189](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=185) | [358–359](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=358) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/25/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397180) |
| [3.26](https://vedicscriptures.github.io/rigveda/3/26/) | 9 | [190–197](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=190) | [359–360](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=359) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/26/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397182) |
| [3.27](https://vedicscriptures.github.io/rigveda/3/27/) | 15 | [198–207](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=198) | [360–361](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=360) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/27/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397183) |
| [3.28](https://vedicscriptures.github.io/rigveda/3/28/) | 6 | [208–212](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=208) | [361–362](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=361) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/28/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397185) |
| [3.29](https://vedicscriptures.github.io/rigveda/3/29/) | 16 | [213–226](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=213) | [362–364](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=362) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/29/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397186) |
| [3.30](https://vedicscriptures.github.io/rigveda/3/30/) | 22 | [227–245](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=227) | [364–366](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=364) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/30/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397188) |
| [3.31](https://vedicscriptures.github.io/rigveda/3/31/) | 22 | [246–265](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=246) | [366–369](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=366) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/31/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397189) |
| [3.32](https://vedicscriptures.github.io/rigveda/3/32/) | 17 | [266–281](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=266) | [370–371](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=370) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/32/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397190) |
| [3.33](https://vedicscriptures.github.io/rigveda/3/33/) | 13 | [282–294](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=282) | [372–373](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=372) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/33/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397192) |
| [3.34](https://vedicscriptures.github.io/rigveda/3/34/) | 11 | [295–304](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=295) | [373–375](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=373) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/34/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397193) |
| [3.35](https://vedicscriptures.github.io/rigveda/3/35/) | 11 | [306–315](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=306) | [375–376](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=375) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/35/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397194) |
| [3.36](https://vedicscriptures.github.io/rigveda/3/36/) | 11 | [316–325](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=316) | [376–377](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=376) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/36/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397195) |
| [3.37](https://vedicscriptures.github.io/rigveda/3/37/) | 11 | [326–333](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=326) | [377–378](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=377) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/37/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397196) |
| [3.38](https://vedicscriptures.github.io/rigveda/3/38/) | 10 | [334–342](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=334) | [378–380](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=378) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/38/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397197) |
| [3.39](https://vedicscriptures.github.io/rigveda/3/39/) | 9 | [343–351](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=343) | [380–381](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=380) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/39/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397198) |
| [3.40](https://vedicscriptures.github.io/rigveda/3/40/) | 9 | [352–357](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=352) | [381–382](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=381) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/40/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397200) |
| [3.41](https://vedicscriptures.github.io/rigveda/3/41/) | 9 | [358–363](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=358) | [382](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=382) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/41/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397201) |
| [3.42](https://vedicscriptures.github.io/rigveda/3/42/) | 9 | [364–369](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=364) | [382–383](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=382) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/42/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397202) |
| [3.43](https://vedicscriptures.github.io/rigveda/3/43/) | 8 | [370–376](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=370) | [383–384](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=383) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/43/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397203) |
| [3.44](https://vedicscriptures.github.io/rigveda/3/44/) | 5 | [378–382](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=378) | [384–385](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=384) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/44/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397204) |
| [3.45](https://vedicscriptures.github.io/rigveda/3/45/) | 5 | [383–386](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=383) | [385](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=385) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/45/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397205) |
| [3.46](https://vedicscriptures.github.io/rigveda/3/46/) | 5 | [388–392](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=388) | [386](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=386) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/46/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397206) |
| [3.47](https://vedicscriptures.github.io/rigveda/3/47/) | 5 | [393–397](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=393) | [386–387](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=386) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/47/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397207) |
| [3.48](https://vedicscriptures.github.io/rigveda/3/48/) | 5 | [398–402](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=398) | [387](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=387) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/48/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397209) |
| [3.49](https://vedicscriptures.github.io/rigveda/3/49/) | 5 | [403–407](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=403) | [387–388](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=387) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/49/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397210) |
| [3.50](https://vedicscriptures.github.io/rigveda/3/50/) | 5 | [408–412](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=408) | [388–389](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=388) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/50/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397212) |
| [3.51](https://vedicscriptures.github.io/rigveda/3/51/) | 12 | [413–422](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=413) | [389–390](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=389) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/51/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397213) |
| [3.52](https://vedicscriptures.github.io/rigveda/3/52/) | 8 | [423–429](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=423) | [390–391](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=390) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/52/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397214) |
| [3.53](https://vedicscriptures.github.io/rigveda/3/53/) | 24 | [430–449](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=430) | [391–395](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=391) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/53/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397215) |
| [3.54](https://vedicscriptures.github.io/rigveda/3/54/) | 22 | [450–468](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=450) | [395–398](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=395) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/54/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397216) |
| [3.55](https://vedicscriptures.github.io/rigveda/3/55/) | 22 | [470–488](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=470) | [398–402](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=398) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/55/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397217) |
| [3.56](https://vedicscriptures.github.io/rigveda/3/56/) | 8 | [489–496](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=489) | [402–403](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=402) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/56/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397219) |
| [3.57](https://vedicscriptures.github.io/rigveda/3/57/) | 6 | [497–502](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=497) | [403–404](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=403) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/57/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397220) |
| [3.58](https://vedicscriptures.github.io/rigveda/3/58/) | 9 | [503–510](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=503) | [404–405](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=404) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/58/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397221) |
| [3.59](https://vedicscriptures.github.io/rigveda/3/59/) | 9 | [512–519](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=512) | [405–406](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=405) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/59/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397222) |
| [3.60](https://vedicscriptures.github.io/rigveda/3/60/) | 7 | [520–525](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=520) | [406–407](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=406) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/60/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397224) |
| [3.61](https://vedicscriptures.github.io/rigveda/3/61/) | 7 | [526–531](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=526) | [407](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=407) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/61/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397225) |
| [3.62](https://vedicscriptures.github.io/rigveda/3/62/) | 18 | [532–543](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal3Final.pdf#page=532) | [408–409](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=408) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/3/62/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397226) |

## Mandala 4 sources

| Sukta | Mantras | Hindi PDF pages | English viewer pages | Transcriptions |
| --- | ---: | --- | --- | --- |
| [4.1](https://vedicscriptures.github.io/rigveda/4/1/) | 20 | [3–20](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=3) | [410–412](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=410) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/1/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397230) |
| [4.2](https://vedicscriptures.github.io/rigveda/4/2/) | 20 | [21–37](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=21) | [413–415](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=413) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/2/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397243) |
| [4.3](https://vedicscriptures.github.io/rigveda/4/3/) | 16 | [38–51](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=38) | [415–417](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=415) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/3/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397254) |
| [4.4](https://vedicscriptures.github.io/rigveda/4/4/) | 15 | [52–64](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=52) | [417–419](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=417) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/4/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397266) |
| [4.5](https://vedicscriptures.github.io/rigveda/4/5/) | 15 | [65–77](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=65) | [419–421](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=419) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/5/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397278) |
| [4.6](https://vedicscriptures.github.io/rigveda/4/6/) | 11 | [78–87](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=78) | [421–422](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=421) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/6/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397290) |
| [4.7](https://vedicscriptures.github.io/rigveda/4/7/) | 11 | [88–96](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=88) | [422–424](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=422) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/7/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397291) |
| [4.8](https://vedicscriptures.github.io/rigveda/4/8/) | 8 | [97–101](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=97) | [424](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=424) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/8/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397292) |
| [4.9](https://vedicscriptures.github.io/rigveda/4/9/) | 8 | [102–106](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=102) | [424–425](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=424) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/9/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397293) |
| [4.10](https://vedicscriptures.github.io/rigveda/4/10/) | 8 | [107–112](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=107) | [425–426](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=425) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/10/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397232) |
| [4.11](https://vedicscriptures.github.io/rigveda/4/11/) | 6 | [113–117](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=113) | [426](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=426) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/11/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397233) |
| [4.12](https://vedicscriptures.github.io/rigveda/4/12/) | 6 | [119–124](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=119) | [426–427](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=426) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/12/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397234) |
| [4.13](https://vedicscriptures.github.io/rigveda/4/13/) | 5 | [125–129](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=125) | [427–428](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=427) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/13/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397235) |
| [4.14](https://vedicscriptures.github.io/rigveda/4/14/) | 5 | [130–134](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=130) | [428](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=428) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/14/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397236) |
| [4.15](https://vedicscriptures.github.io/rigveda/4/15/) | 10 | [135–140](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=135) | [428–429](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=428) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/15/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397237) |
| [4.16](https://vedicscriptures.github.io/rigveda/4/16/) | 21 | [142–158](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=142) | [429–432](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=429) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/16/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397238) |
| [4.17](https://vedicscriptures.github.io/rigveda/4/17/) | 21 | [159–176](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=159) | [432–434](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=432) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/17/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397239) |
| [4.18](https://vedicscriptures.github.io/rigveda/4/18/) | 13 | [177–187](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=177) | [435–437](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=435) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/18/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397240) |
| [4.19](https://vedicscriptures.github.io/rigveda/4/19/) | 11 | [188–197](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=188) | [437–438](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=437) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/19/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397241) |
| [4.20](https://vedicscriptures.github.io/rigveda/4/20/) | 11 | [198–207](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=198) | [438–440](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=438) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/20/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397244) |
| [4.21](https://vedicscriptures.github.io/rigveda/4/21/) | 11 | [208–216](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=208) | [440–441](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=440) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/21/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397245) |
| [4.22](https://vedicscriptures.github.io/rigveda/4/22/) | 11 | [217–226](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=217) | [441–443](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=441) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/22/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397246) |
| [4.23](https://vedicscriptures.github.io/rigveda/4/23/) | 11 | [227–236](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=227) | [443–444](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=443) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/23/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397247) |
| [4.24](https://vedicscriptures.github.io/rigveda/4/24/) | 11 | [237–245](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=237) | [444–446](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=444) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/24/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397248) |
| [4.25](https://vedicscriptures.github.io/rigveda/4/25/) | 8 | [247–254](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=247) | [446–447](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=446) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/25/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397250) |
| [4.26](https://vedicscriptures.github.io/rigveda/4/26/) | 7 | [255–260](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=255) | [447–448](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=447) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/26/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397251) |
| [4.27](https://vedicscriptures.github.io/rigveda/4/27/) | 5 | [262–266](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=262) | [448](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=448) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/27/1) · [English](https://en.wikisource.org/w/index.php?oldid=14396163) |
| [4.28](https://vedicscriptures.github.io/rigveda/4/28/) | 5 | [267–271](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=267) | [449](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=449) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/28/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397252) |
| [4.29](https://vedicscriptures.github.io/rigveda/4/29/) | 5 | [272–275](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=272) | [449–450](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=449) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/29/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397253) |
| [4.30](https://vedicscriptures.github.io/rigveda/4/30/) | 24 | [277–290](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=277) | [450–452](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=450) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/30/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397255) |
| [4.31](https://vedicscriptures.github.io/rigveda/4/31/) | 15 | [291–299](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=291) | [453–454](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=453) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/31/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397256) |
| [4.32](https://vedicscriptures.github.io/rigveda/4/32/) | 24 | [300–313](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=300) | [454–456](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=454) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/32/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397257) |
| [4.33](https://vedicscriptures.github.io/rigveda/4/33/) | 11 | [314–323](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=314) | [456–457](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=456) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/33/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397258) |
| [4.34](https://vedicscriptures.github.io/rigveda/4/34/) | 11 | [324–332](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=324) | [457–459](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=457) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/34/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397259) |
| [4.35](https://vedicscriptures.github.io/rigveda/4/35/) | 9 | [334–341](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=334) | [459–460](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=459) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/35/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397260) |
| [4.36](https://vedicscriptures.github.io/rigveda/4/36/) | 9 | [342–349](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=342) | [460–461](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=460) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/36/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397261) |
| [4.37](https://vedicscriptures.github.io/rigveda/4/37/) | 8 | [350–356](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=350) | [461–462](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=461) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/37/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397262) |
| [4.38](https://vedicscriptures.github.io/rigveda/4/38/) | 10 | [357–365](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=357) | [462–464](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=462) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/38/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397263) |
| [4.39](https://vedicscriptures.github.io/rigveda/4/39/) | 6 | [366–370](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=366) | [464](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=464) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/39/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397265) |
| [4.40](https://vedicscriptures.github.io/rigveda/4/40/) | 5 | [372–376](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=372) | [464–465](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=464) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/40/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397267) |
| [4.41](https://vedicscriptures.github.io/rigveda/4/41/) | 11 | [377–385](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=377) | [465–466](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=465) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/41/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397268) |
| [4.42](https://vedicscriptures.github.io/rigveda/4/42/) | 10 | [387–395](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=387) | [467–468](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=467) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/42/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397269) |
| [4.43](https://vedicscriptures.github.io/rigveda/4/43/) | 7 | [396–401](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=396) | [468](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=468) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/43/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397270) |
| [4.44](https://vedicscriptures.github.io/rigveda/4/44/) | 7 | [403–408](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=403) | [469](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=469) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/44/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397272) |
| [4.45](https://vedicscriptures.github.io/rigveda/4/45/) | 7 | [409–415](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=409) | [469–470](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=469) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/45/1) · [English](https://en.wikisource.org/w/index.php?oldid=14888200) |
| [4.46](https://vedicscriptures.github.io/rigveda/4/46/) | 7 | [416–420](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=416) | [470–471](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=470) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/46/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397274) |
| [4.47](https://vedicscriptures.github.io/rigveda/4/47/) | 4 | [421–423](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=421) | [471](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=471) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/47/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397275) |
| [4.48](https://vedicscriptures.github.io/rigveda/4/48/) | 5 | [424–427](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=424) | [471–472](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=471) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/48/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397276) |
| [4.49](https://vedicscriptures.github.io/rigveda/4/49/) | 6 | [428–431](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=428) | [472](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=472) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/49/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397277) |
| [4.50](https://vedicscriptures.github.io/rigveda/4/50/) | 11 | [432–441](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=432) | [472–474](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=472) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/50/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397279) |
| [4.51](https://vedicscriptures.github.io/rigveda/4/51/) | 11 | [442–450](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=442) | [474–475](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=474) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/51/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397280) |
| [4.52](https://vedicscriptures.github.io/rigveda/4/52/) | 7 | [452–456](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=452) | [475](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=475) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/52/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397282) |
| [4.53](https://vedicscriptures.github.io/rigveda/4/53/) | 7 | [457–462](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=457) | [476](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=476) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/53/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397283) |
| [4.54](https://vedicscriptures.github.io/rigveda/4/54/) | 6 | [463–467](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=463) | [476–477](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=476) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/54/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397284) |
| [4.55](https://vedicscriptures.github.io/rigveda/4/55/) | 10 | [468–475](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=468) | [477–478](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=477) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/55/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397285) |
| [4.56](https://vedicscriptures.github.io/rigveda/4/56/) | 7 | [476–481](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=476) | [478–479](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=478) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/56/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397286) |
| [4.57](https://vedicscriptures.github.io/rigveda/4/57/) | 8 | [482–488](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=482) | [479–480](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=479) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/57/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397288) |
| [4.58](https://vedicscriptures.github.io/rigveda/4/58/) | 11 | [489–498](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal4Final.pdf#page=489) | [480–482](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=480) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/4/58/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397289) |

## Mandala 5 sources

| Sukta | Mantras | Hindi PDF pages | English viewer pages | Transcriptions |
| --- | ---: | --- | --- | --- |
| [5.1](https://vedicscriptures.github.io/rigveda/5/1/) | 12 | [2–11](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=2) | [484–485](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=484) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/1/1) · [English](https://en.wikisource.org/w/index.php?oldid=14823744) |
| [5.2](https://vedicscriptures.github.io/rigveda/5/2/) | 12 | [12–22](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=12) | [485–487](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=485) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/2/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397306) |
| [5.3](https://vedicscriptures.github.io/rigveda/5/3/) | 12 | [23–32](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=23) | [487–488](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=487) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/3/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397317) |
| [5.4](https://vedicscriptures.github.io/rigveda/5/4/) | 11 | [33–41](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=33) | [489–490](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=489) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/4/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397329) |
| [5.5](https://vedicscriptures.github.io/rigveda/5/5/) | 11 | [42–47](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=42) | [490–491](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=490) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/5/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397340) |
| [5.6](https://vedicscriptures.github.io/rigveda/5/6/) | 10 | [48–55](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=48) | [491–492](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=491) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/6/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397351) |
| [5.7](https://vedicscriptures.github.io/rigveda/5/7/) | 10 | [56–62](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=56) | [492–493](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=492) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/7/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397362) |
| [5.8](https://vedicscriptures.github.io/rigveda/5/8/) | 7 | [63–68](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=63) | [493–494](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=493) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/8/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397373) |
| [5.9](https://vedicscriptures.github.io/rigveda/5/9/) | 7 | [69–73](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=69) | [494–495](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=494) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/9/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397383) |
| [5.10](https://vedicscriptures.github.io/rigveda/5/10/) | 7 | [75–79](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=75) | [495](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=495) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/10/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397296) |
| [5.11](https://vedicscriptures.github.io/rigveda/5/11/) | 6 | [81–85](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=81) | [496](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=496) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/11/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397297) |
| [5.12](https://vedicscriptures.github.io/rigveda/5/12/) | 6 | [87–91](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=87) | [496–497](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=496) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/12/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397298) |
| [5.13](https://vedicscriptures.github.io/rigveda/5/13/) | 6 | [92–95](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=92) | [497](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=497) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/13/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397299) |
| [5.14](https://vedicscriptures.github.io/rigveda/5/14/) | 6 | [96–99](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=96) | [498](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=498) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/14/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397300) |
| [5.15](https://vedicscriptures.github.io/rigveda/5/15/) | 5 | [100–103](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=100) | [498–499](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=498) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/15/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397301) |
| [5.16](https://vedicscriptures.github.io/rigveda/5/16/) | 5 | [105–108](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=105) | [499](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=499) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/16/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397302) |
| [5.17](https://vedicscriptures.github.io/rigveda/5/17/) | 5 | [109–112](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=109) | [499–500](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=499) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/17/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397303) |
| [5.18](https://vedicscriptures.github.io/rigveda/5/18/) | 5 | [113–116](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=113) | [500–501](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=500) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/18/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397304) |
| [5.19](https://vedicscriptures.github.io/rigveda/5/19/) | 5 | [117–120](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=117) | [501–502](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=501) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/19/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397305) |
| [5.20](https://vedicscriptures.github.io/rigveda/5/20/) | 4 | [121–123](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=121) | [502](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=502) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/20/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397307) |
| [5.21](https://vedicscriptures.github.io/rigveda/5/21/) | 4 | [124–126](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=124) | [502–503](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=502) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/21/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397308) |
| [5.22](https://vedicscriptures.github.io/rigveda/5/22/) | 4 | [128–130](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=128) | [503](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=503) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/22/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397309) |
| [5.23](https://vedicscriptures.github.io/rigveda/5/23/) | 4 | [131–133](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=131) | [503–504](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=503) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/23/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397310) |
| [5.24](https://vedicscriptures.github.io/rigveda/5/24/) | 4 | [135–136](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=135) | [504](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=504) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/24/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397311) |
| [5.25](https://vedicscriptures.github.io/rigveda/5/25/) | 9 | [137–143](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=137) | [504–505](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=504) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/25/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397312) |
| [5.26](https://vedicscriptures.github.io/rigveda/5/26/) | 9 | [144–149](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=144) | [505–506](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=505) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/26/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397313) |
| [5.27](https://vedicscriptures.github.io/rigveda/5/27/) | 6 | [150–154](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=150) | [506](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=506) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/27/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397314) |
| [5.28](https://vedicscriptures.github.io/rigveda/5/28/) | 6 | [155–159](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=155) | [506–507](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=506) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/28/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397315) |
| [5.29](https://vedicscriptures.github.io/rigveda/5/29/) | 15 | [160–172](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=160) | [507–509](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=507) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/29/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397316) |
| [5.30](https://vedicscriptures.github.io/rigveda/5/30/) | 15 | [173–185](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=173) | [509–511](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=509) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/30/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397318) |
| [5.31](https://vedicscriptures.github.io/rigveda/5/31/) | 13 | [186–196](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=186) | [511–513](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=511) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/31/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397319) |
| [5.32](https://vedicscriptures.github.io/rigveda/5/32/) | 12 | [198–207](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=198) | [513–514](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=513) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/32/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397320) |
| [5.33](https://vedicscriptures.github.io/rigveda/5/33/) | 10 | [209–216](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=209) | [514–515](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=514) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/33/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397321) |
| [5.34](https://vedicscriptures.github.io/rigveda/5/34/) | 9 | [217–224](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=217) | [515–517](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=515) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/34/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397322) |
| [5.35](https://vedicscriptures.github.io/rigveda/5/35/) | 8 | [225–230](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=225) | [517](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=517) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/35/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397323) |
| [5.36](https://vedicscriptures.github.io/rigveda/5/36/) | 6 | [231–235](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=231) | [518](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=518) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/36/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397324) |
| [5.37](https://vedicscriptures.github.io/rigveda/5/37/) | 5 | [237–241](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=237) | [518–519](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=518) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/37/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397325) |
| [5.38](https://vedicscriptures.github.io/rigveda/5/38/) | 5 | [242–245](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=242) | [519](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=519) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/38/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397326) |
| [5.39](https://vedicscriptures.github.io/rigveda/5/39/) | 5 | [246–249](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=246) | [519–520](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=519) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/39/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397328) |
| [5.40](https://vedicscriptures.github.io/rigveda/5/40/) | 9 | [250–256](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=250) | [520–521](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=520) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/40/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397330) |
| [5.41](https://vedicscriptures.github.io/rigveda/5/41/) | 20 | [257–273](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=257) | [521–524](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=521) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/41/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397331) |
| [5.42](https://vedicscriptures.github.io/rigveda/5/42/) | 18 | [274–288](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=274) | [524–526](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=524) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/42/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397332) |
| [5.43](https://vedicscriptures.github.io/rigveda/5/43/) | 17 | [289–302](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=289) | [526–528](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=526) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/43/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397333) |
| [5.44](https://vedicscriptures.github.io/rigveda/5/44/) | 15 | [303–315](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=303) | [529–531](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=529) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/44/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397334) |
| [5.45](https://vedicscriptures.github.io/rigveda/5/45/) | 11 | [316–324](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=316) | [531–533](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=531) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/45/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397335) |
| [5.46](https://vedicscriptures.github.io/rigveda/5/46/) | 8 | [326–332](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=326) | [533–534](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=533) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/46/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397336) |
| [5.47](https://vedicscriptures.github.io/rigveda/5/47/) | 7 | [333–338](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=333) | [534–535](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=534) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/47/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397337) |
| [5.48](https://vedicscriptures.github.io/rigveda/5/48/) | 5 | [340–343](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=340) | [535](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=535) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/48/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397338) |
| [5.49](https://vedicscriptures.github.io/rigveda/5/49/) | 5 | [344–347](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=344) | [536](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=536) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/49/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397339) |
| [5.50](https://vedicscriptures.github.io/rigveda/5/50/) | 5 | [348–351](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=348) | [536–537](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=536) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/50/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397341) |
| [5.51](https://vedicscriptures.github.io/rigveda/5/51/) | 15 | [352–360](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=352) | [537–538](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=537) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/51/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397342) |
| [5.52](https://vedicscriptures.github.io/rigveda/5/52/) | 17 | [362–373](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=362) | [538–540](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=538) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/52/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397343) |
| [5.53](https://vedicscriptures.github.io/rigveda/5/53/) | 16 | [374–384](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=374) | [541–542](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=541) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/53/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397344) |
| [5.54](https://vedicscriptures.github.io/rigveda/5/54/) | 15 | [385–396](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=385) | [542–544](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=542) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/54/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397345) |
| [5.55](https://vedicscriptures.github.io/rigveda/5/55/) | 10 | [397–405](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=397) | [544–545](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=544) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/55/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397346) |
| [5.56](https://vedicscriptures.github.io/rigveda/5/56/) | 9 | [406–412](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=406) | [545–546](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=545) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/56/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397347) |
| [5.57](https://vedicscriptures.github.io/rigveda/5/57/) | 8 | [413–419](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=413) | [546–547](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=546) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/57/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397348) |
| [5.58](https://vedicscriptures.github.io/rigveda/5/58/) | 8 | [420–426](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=420) | [547–548](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=547) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/58/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397349) |
| [5.59](https://vedicscriptures.github.io/rigveda/5/59/) | 8 | [427–433](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=427) | [548–549](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=548) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/59/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397350) |
| [5.60](https://vedicscriptures.github.io/rigveda/5/60/) | 8 | [434–440](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=434) | [549–550](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=549) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/60/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397352) |
| [5.61](https://vedicscriptures.github.io/rigveda/5/61/) | 19 | [441–451](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=441) | [550–551](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=550) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/61/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397353) |
| [5.62](https://vedicscriptures.github.io/rigveda/5/62/) | 9 | [453–460](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=453) | [552–553](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=552) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/62/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397354) |
| [5.63](https://vedicscriptures.github.io/rigveda/5/63/) | 7 | [461–466](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=461) | [553–554](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=553) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/63/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397355) |
| [5.64](https://vedicscriptures.github.io/rigveda/5/64/) | 7 | [467–471](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=467) | [554–555](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=554) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/64/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397356) |
| [5.65](https://vedicscriptures.github.io/rigveda/5/65/) | 6 | [472–476](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=472) | [555](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=555) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/65/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397357) |
| [5.66](https://vedicscriptures.github.io/rigveda/5/66/) | 6 | [477–480](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=477) | [555–556](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=555) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/66/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397358) |
| [5.67](https://vedicscriptures.github.io/rigveda/5/67/) | 5 | [481–484](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=481) | [556–557](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=556) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/67/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397359) |
| [5.68](https://vedicscriptures.github.io/rigveda/5/68/) | 5 | [485–487](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=485) | [557](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=557) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/68/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397360) |
| [5.69](https://vedicscriptures.github.io/rigveda/5/69/) | 4 | [488–491](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=488) | [557–558](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=557) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/69/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397361) |
| [5.70](https://vedicscriptures.github.io/rigveda/5/70/) | 4 | [492–494](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=492) | [558](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=558) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/70/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397363) |
| [5.71](https://vedicscriptures.github.io/rigveda/5/71/) | 3 | [495–496](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=495) | [558](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=558) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/71/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397364) |
| [5.72](https://vedicscriptures.github.io/rigveda/5/72/) | 3 | [497–498](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=497) | [558–559](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=558) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/72/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397365) |
| [5.73](https://vedicscriptures.github.io/rigveda/5/73/) | 10 | [500–506](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=500) | [559–560](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=559) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/73/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397366) |
| [5.74](https://vedicscriptures.github.io/rigveda/5/74/) | 10 | [508–515](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=508) | [560–561](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=560) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/74/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397367) |
| [5.75](https://vedicscriptures.github.io/rigveda/5/75/) | 9 | [516–522](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=516) | [562](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=562) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/75/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397368) |
| [5.76](https://vedicscriptures.github.io/rigveda/5/76/) | 5 | [523–526](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=523) | [563](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=563) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/76/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397369) |
| [5.77](https://vedicscriptures.github.io/rigveda/5/77/) | 5 | [528–532](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=528) | [563–564](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=563) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/77/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397370) |
| [5.78](https://vedicscriptures.github.io/rigveda/5/78/) | 9 | [533–538](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=533) | [564](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=564) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/78/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397371) |
| [5.79](https://vedicscriptures.github.io/rigveda/5/79/) | 10 | [539–546](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=539) | [565–566](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=565) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/79/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397372) |
| [5.80](https://vedicscriptures.github.io/rigveda/5/80/) | 6 | [547–551](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=547) | [566–567](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=566) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/80/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397374) |
| [5.81](https://vedicscriptures.github.io/rigveda/5/81/) | 5 | [552–556](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=552) | [567](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=567) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/81/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397375) |
| [5.82](https://vedicscriptures.github.io/rigveda/5/82/) | 9 | [557–562](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=557) | [567–568](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=567) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/82/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397376) |
| [5.83](https://vedicscriptures.github.io/rigveda/5/83/) | 10 | [563–570](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=563) | [568–569](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=568) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/83/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397377) |
| [5.84](https://vedicscriptures.github.io/rigveda/5/84/) | 3 | [571–573](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=571) | [569–570](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=569) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/84/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397378) |
| [5.85](https://vedicscriptures.github.io/rigveda/5/85/) | 8 | [574–580](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=574) | [570–571](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=570) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/85/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397379) |
| [5.86](https://vedicscriptures.github.io/rigveda/5/86/) | 6 | [581–585](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=581) | [571–572](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=571) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/86/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397380) |
| [5.87](https://vedicscriptures.github.io/rigveda/5/87/) | 9 | [586–593](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal5Final.pdf#page=586) | [572–573](https://commons.wikimedia.org/wiki/File:The_Hymns_of_the_Rigveda_Vol_1.djvu?page=572) | [Hindi](https://www.xn--j2b3a4c.com/rigveda/5/87/1) · [English](https://en.wikisource.org/w/index.php?oldid=14397381) |

## Translation sources for mandalas 6–10

All 6,184 mantras in these five mandalas have an English translation. For 4,398 there is also a Hindi interpretation from a published historical commentary. When we could not establish a redistributable published Hindi gloss for the mantra, the API omits `translations.hi`. Individual mantra endpoints and their parent suktas use the same fields. [Try the opening of the Nāsadīya hymn](https://vedicscriptures.github.io/?resource=rigveda/10/129/1#playground) · [Read the complete hymn](https://vedicscriptures.github.io/docs/rigveda/10/129/)

| Mandala | Suktas | English | Hindi | Awaiting a Hindi source |
| --- | ---: | ---: | ---: | ---: |
| 6 | 75 | 765 | 765 | 0 |
| 7 | 104 | 841 | 841 | 0 |
| 8 | 103 | 1,716 | 1,323 | 393 |
| 9 | 114 | 1,108 | 1,108 | 0 |
| 10 | 191 | 1,754 | 361 | 1,393 |

**Hindi editions.** Swami Dayananda Saraswati’s *Ṛgvedabhāṣyam* provides the Hindi word glosses for mandala 6 and through 7.61.2. Pandit Aryamuni’s continuation provides the remaining 325 mantras of mandala 7, 576 in mandala 8, and all 1,108 in mandala 9. The six historical volumes of Aryamuni’s commentary appeared in Varanasi in Vikram Saṃvat 1974–1980. The text of 9.7.2 was transcribed from printed p. 59. [Dayananda, mandala 6](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf) · [Dayananda, mandala 7](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf) · [Historical bibliography](https://vishvasa.github.io/vedAH/meta/shAkhA/articles/agarvAla-vishAlaH/) · [Aryamuni, p. 59](https://archive.org/details/bRon_rigveda-bhashyam-by-arya-muni-vol-3-1973-benaras-chandra-prabha-yantralay/page/n124/mode/1up)

Pandit Shivshankar Sharma Kavyatirtha’s published *Ṛgvedabhāṣya* supplies another 647 mantras in mandala 8. In part of the online transcription the Hindi commentary is attached three mantras later than the Sanskrit it explains. The table links to the actual location of the Hindi text, and the API places it with its Sanskrit mantra. The gloss for 8.74.14 follows printed p. 282. [Ajmer printing, 1930](https://archive.org/details/yzDH_rigved-bhashya-by-pt.-pravar-shivshankar-sharma-1930-ajmeir-vedic-yantralay/page/n2/mode/1up) · [Printed p. 282](https://archive.org/details/yzDH_rigved-bhashya-by-pt.-pravar-shivshankar-sharma-1930-ajmeir-vedic-yantralay/page/n285/mode/1up)

Dayananda also quotes and explains individual mantras in his separately published *Ṛgvedādibhāṣyabhūmikā*. This supplies 37 Hindi passages beyond his running Rigveda commentary. The initial release identified 255 mantras that repeat the Sanskrit of a passage with a published Hindi interpretation in Dayananda’s Rigveda or Yajurveda commentary, or Kshemkarandas Trivedi’s Atharvaveda commentary. Matches were made on the full Sanskrit verse, disregarding accents, punctuation and spacing. The source addresses below distinguish these interpretations from commentary written at the Rigveda address. Source verse numbers follow the cited edition. In 10.81.1–3 the Bhūmikā edition quotes Dayananda’s Yajurveda commentary. At 10.90.1, 5 and 11 and 10.189.1 it comments on a parallel reading with minor wording differences. At 10.129.2 the Bhūmikā explains only the opening words. For 10.129.2–6, see [Sapre’s complete rendering](#additional-hindi-sources-for-mandalas-8-and-10). [Bhūmikā, creation chapter](https://sa.wikisource.org/w/index.php?oldid=313822) · [Trivedi’s edition and scans](https://github.com/vedicscriptures/atharvaveda#source-and-license)

**English editions.** Ralph T. H. Griffith’s *The Hymns of the Rigveda*, second edition (Benares, 1896–97), is the principal English edition. API hymns 8.49–59 correspond to the eleven Vālakhilya hymns printed separately. API hymns 8.60–103 correspond to Griffith’s regular hymns 49–92. In his appendix Griffith quotes H. H. Wilson’s translation of 10.106.5–8 and also gives the translations for hymns 10.162, 10.163 and 10.184. At 10.61.5–9 and 10.86.16–17 the English follows H. H. Wilson, *Rig-Veda-Sanhita*, vol. VI. Griffith also quotes Wilson’s rendering of 10.61.9 in his appendix. Hymn 10.34 and mantra 10.86.14 follow Griffith’s historical text. Lines are joined within each API mantra. Verse boundaries and transcription errors were checked against the printed editions. [Griffith, vol. I](https://archive.org/details/in.ernet.dli.2015.104118) · [Griffith, vol. II and appendix](https://archive.org/details/in.ernet.dli.2015.104119/page/n617/mode/1up) · [Wilson, 10.61](https://ignca.gov.in/eBooks/RigVeda_Samhita_Vol_06.pdf#page=110) · [Wilson, 10.86](https://ignca.gov.in/eBooks/RigVeda_Samhita_Vol_06.pdf#page=163)

**Reuse and attribution.** These historical printed commentaries and translations are in the public domain. The Hindi edition links identify the published wording transcribed on Ved Portal. Credit English Wikisource contributors for the Griffith transcription and Sanskrit Wikisource contributors for the Bhūmikā transcription. This dataset, including its transcription corrections and arrangement, is distributed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

The tables list the mantra numbers covered by each Hindi source within a sukta. Each linked name opens its first cited passage in that sukta. The tables below identify the individual Bhūmikā citations and parallel editions. The [additional Hindi sources](#additional-hindi-sources-for-mandalas-8-and-10) give the edition for each subsequent addition.

<details><summary>Mandala 6 · sources by sukta</summary>

| Sukta | Hindi source and mantra numbers | Awaiting Hindi | English hymn |
| --- | --- | --- | --- |
| 6.1 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=2) 1–13 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397384) |
| 6.2 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=13) 1–11 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397395) |
| 6.3 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=22) 1–8 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397406) |
| 6.4 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=29) 1–8 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397418) |
| 6.5 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=36) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397429) |
| 6.6 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=42) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397440) |
| 6.7 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=48) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397451) |
| 6.8 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=54) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397458) |
| 6.9 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=60) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397459) |
| 6.10 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=67) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397385) |
| 6.11 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=73) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397386) |
| 6.12 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=78) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397387) |
| 6.13 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=84) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397388) |
| 6.14 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=89) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397389) |
| 6.15 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=94) 1–19 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397390) |
| 6.16 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=110) 1–48 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397391) |
| 6.17 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=137) 1–15 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397392) |
| 6.18 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=149) 1–15 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397393) |
| 6.19 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=161) 1–13 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397394) |
| 6.20 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=172) 1–13 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397396) |
| 6.21 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=183) 1–12 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397397) |
| 6.22 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=193) 1–11 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397398) |
| 6.23 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=202) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397399) |
| 6.24 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=210) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397400) |
| 6.25 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=218) 1–9 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397401) |
| 6.26 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=226) 1–8 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397402) |
| 6.27 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=233) 1–8 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397403) |
| 6.28 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=240) 1–8 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397404) |
| 6.29 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=247) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397405) |
| 6.30 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=253) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397408) |
| 6.31 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=258) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397409) |
| 6.32 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=263) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397410) |
| 6.33 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=268) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397411) |
| 6.34 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=273) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397412) |
| 6.35 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=278) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397413) |
| 6.36 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=283) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397414) |
| 6.37 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=288) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397415) |
| 6.38 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=293) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397416) |
| 6.39 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=298) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397417) |
| 6.40 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=303) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397419) |
| 6.41 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=308) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397420) |
| 6.42 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=313) 1–4 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397421) |
| 6.43 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=316) 1–4 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397422) |
| 6.44 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=319) 1–24 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397423) |
| 6.45 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=339) 1–33 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397424) |
| 6.46 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=359) 1–14 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397425) |
| 6.47 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=370) 1–31 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397426) |
| 6.48 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=396) 1–22 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397427) |
| 6.49 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=413) 1–15 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397428) |
| 6.50 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=426) 1–15 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397430) |
| 6.51 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=439) 1–16 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397431) |
| 6.52 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=452) 1–17 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397432) |
| 6.53 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=465) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397433) |
| 6.54 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=471) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397434) |
| 6.55 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=477) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397435) |
| 6.56 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=481) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397436) |
| 6.57 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=485) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397437) |
| 6.58 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=489) 1–4 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397438) |
| 6.59 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=493) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397439) |
| 6.60 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=501) 1–15 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397441) |
| 6.61 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=511) 1–14 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397442) |
| 6.62 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=521) 1–11 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397443) |
| 6.63 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=530) 1–11 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397444) |
| 6.64 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=539) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397445) |
| 6.65 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=545) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397446) |
| 6.66 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=551) 1–11 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397447) |
| 6.67 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=561) 1–11 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397448) |
| 6.68 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=571) 1–11 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397449) |
| 6.69 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=581) 1–8 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397450) |
| 6.70 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=588) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397452) |
| 6.71 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=594) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397453) |
| 6.72 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=600) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397454) |
| 6.73 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=605) 1–3 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397455) |
| 6.74 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=608) 1–4 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397456) |
| 6.75 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedaMandal6Final.pdf#page=612) 1–19 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397457) |

</details>

<details><summary>Mandala 7 · sources by sukta</summary>

| Sukta | Hindi source and mantra numbers | Awaiting Hindi | English hymn |
| --- | --- | --- | --- |
| 7.1 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=2) 1–25 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397460) |
| 7.2 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=21) 1–11 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397477) |
| 7.3 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=30) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397488) |
| 7.4 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=38) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397500) |
| 7.5 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=46) 1–9 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397512) |
| 7.6 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=54) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397524) |
| 7.7 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=60) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397535) |
| 7.8 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=66) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397546) |
| 7.9 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=72) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397558) |
| 7.10 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=77) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397461) |
| 7.11 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=82) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397468) |
| 7.12 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=86) 1–3 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397469) |
| 7.13 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=89) 1–3 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397470) |
| 7.14 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=92) 1–3 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397471) |
| 7.15 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=95) 1–15 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397472) |
| 7.16 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=104) 1–12 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397473) |
| 7.17 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=113) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397474) |
| 7.18 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=117) 1–25 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397475) |
| 7.19 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=138) 1–11 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397476) |
| 7.20 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=147) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397478) |
| 7.21 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=156) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397479) |
| 7.22 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=164) 1–9 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397480) |
| 7.23 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=171) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397481) |
| 7.24 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=177) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397482) |
| 7.25 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=182) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397483) |
| 7.26 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=187) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397484) |
| 7.27 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=192) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397485) |
| 7.28 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=197) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397486) |
| 7.29 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=201) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397487) |
| 7.30 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=206) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397489) |
| 7.31 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=211) 1–12 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397490) |
| 7.32 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=218) 1–27 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397492) |
| 7.33 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=237) 1–14 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397493) |
| 7.34 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=248) 1–25 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397494) |
| 7.35 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=263) 1–15 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397495) |
| 7.36 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=276) 1–9 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397496) |
| 7.37 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=284) 1–8 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397497) |
| 7.38 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=291) 1–8 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397498) |
| 7.39 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=298) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397499) |
| 7.40 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=304) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397501) |
| 7.41 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=310) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397503) |
| 7.42 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=316) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397504) |
| 7.43 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=321) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397505) |
| 7.44 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=325) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397506) |
| 7.45 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=329) 1–4 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397507) |
| 7.46 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=333) 1–4 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397508) |
| 7.47 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=337) 1–4 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397509) |
| 7.48 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=341) 1–4 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397510) |
| 7.49 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=345) 1–4 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397511) |
| 7.50 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=349) 1–4 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397513) |
| 7.51 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=353) 1–3 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397514) |
| 7.52 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=356) 1–3 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397515) |
| 7.53 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=359) 1–3 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397516) |
| 7.54 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=362) 1–3 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397517) |
| 7.55 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=365) 1–8 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397518) |
| 7.56 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=371) 1–25 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397519) |
| 7.57 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=388) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397521) |
| 7.58 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=394) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397522) |
| 7.59 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=399) 1–12 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397523) |
| 7.60 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=408) 1–12 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397525) |
| 7.61 | [Dayananda](https://archive.org/download/RigvedBhashyaRishiDayanand/RigvedMandal7Final.pdf#page=418) 1–2 · [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/61/3) 3–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397526) |
| 7.62 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/62/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397527) |
| 7.63 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/63/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397528) |
| 7.64 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/64/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397529) |
| 7.65 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/65/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397530) |
| 7.66 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/66/1) 1–19 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397531) |
| 7.67 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/67/1) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397532) |
| 7.68 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/68/1) 1–9 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397533) |
| 7.69 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/69/1) 1–8 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397534) |
| 7.70 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/70/1) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397536) |
| 7.71 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/71/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397537) |
| 7.72 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/72/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397538) |
| 7.73 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/73/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397539) |
| 7.74 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/74/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397540) |
| 7.75 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/75/1) 1–8 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397541) |
| 7.76 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/76/1) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397542) |
| 7.77 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/77/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397543) |
| 7.78 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/78/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397544) |
| 7.79 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/79/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397545) |
| 7.80 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/80/1) 1–3 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397547) |
| 7.81 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/81/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397548) |
| 7.82 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/82/1) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397549) |
| 7.83 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/83/1) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397550) |
| 7.84 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/84/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397551) |
| 7.85 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/85/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397552) |
| 7.86 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/86/1) 1–8 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397553) |
| 7.87 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/87/1) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397554) |
| 7.88 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/88/1) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397555) |
| 7.89 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/89/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397557) |
| 7.90 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/90/1) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397559) |
| 7.91 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/91/1) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397560) |
| 7.92 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/92/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397561) |
| 7.93 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/93/1) 1–8 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397562) |
| 7.94 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/94/1) 1–12 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397563) |
| 7.95 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/95/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397564) |
| 7.96 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/96/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397565) |
| 7.97 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/97/1) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397566) |
| 7.98 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/98/1) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397567) |
| 7.99 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/99/1) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397568) |
| 7.100 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/100/1) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397462) |
| 7.101 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/101/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397464) |
| 7.102 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/102/1) 1–3 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397465) |
| 7.103 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/103/1) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397466) |
| 7.104 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/7/104/1) 1–25 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397467) |

</details>

<details><summary>Mandala 8 · sources by sukta</summary>

| Sukta | Hindi source and mantra numbers | Awaiting Hindi | English hymn |
| --- | --- | --- | --- |
| 8.1 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/8/1/1) 1–34 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397569) |
| 8.2 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/8/2/1) 1–42 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397585) |
| 8.3 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/8/3/1) 1–24 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397597) |
| 8.4 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/8/4/1) 1–21 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397608) |
| 8.5 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/8/5/1) 1–39 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397620) |
| 8.6 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/8/6/1) 1–48 | — | [English](https://en.wikisource.org/w/index.php?oldid=14526331) |
| 8.7 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/8/7/1) 1–36 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397645) |
| 8.8 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/8/8/1) 1–23 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397656) |
| 8.9 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/8/9/1) 1–21 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397667) |
| 8.10 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/8/10/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397570) |
| 8.11 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/8/11/1) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397575) |
| 8.12 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/8/12/1) 1–33 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397576) |
| 8.13 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/8/13/1) 1–33 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397578) |
| 8.14 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/8/14/1) 1–15 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397579) |
| 8.15 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/8/15/1) 1–13 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397580) |
| 8.16 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/8/16/1) 1–12 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397581) |
| 8.17 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/8/17/1) 1–15 | — | [English](https://en.wikisource.org/w/index.php?oldid=15865877) |
| 8.18 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/8/18/1) 1–22 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397583) |
| 8.19 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/8/19/1) 1–37 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397584) |
| 8.20 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/8/20/1) 1–26 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397586) |
| 8.21 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/8/21/1) 1–18 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397587) |
| 8.22 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/8/22/1) 1–18 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397588) |
| 8.23 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/8/23/1) 1–30 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397589) |
| 8.24 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/24/1) 1–30 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397590) |
| 8.25 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/25/1) 1–24 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397591) |
| 8.26 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/26/1) 1–25 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397592) |
| 8.27 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/27/1) 1–22 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397593) |
| 8.28 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/28/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397594) |
| 8.29 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/29/1) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397595) |
| 8.30 | — | 1–4 | [English](https://en.wikisource.org/w/index.php?oldid=14397598) |
| 8.31 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/31/2) 2–18 | 1 | [English](https://en.wikisource.org/w/index.php?oldid=14397599) |
| 8.32 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/8/6/45) 30 | 1–29 | [English](https://en.wikisource.org/w/index.php?oldid=14397600) |
| 8.33 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/52/1) 1–3, 7 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/20/57/0/12) 8–9 | 4–6, 10–19 | [English](https://en.wikisource.org/w/index.php?oldid=14397601) |
| 8.34 | [Jvalaprasada](https://archive.org/details/in.ernet.dli.2015.405436/page/n248/mode/1up) 1 | 2–18 | [English](https://en.wikisource.org/w/index.php?oldid=14397602) |
| 8.35 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/35/1) 1–24 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397603) |
| 8.36 | — | 1–7 | [English](https://en.wikisource.org/w/index.php?oldid=14397604) |
| 8.37 | — | 1–7 | [English](https://en.wikisource.org/w/index.php?oldid=14397605) |
| 8.38 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/38/4) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397606) |
| 8.39 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/39/4) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397607) |
| 8.40 | — | 1–12 | [English](https://en.wikisource.org/w/index.php?oldid=14397609) |
| 8.41 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/41/4) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397610) |
| 8.42 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/42/4) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397611) |
| 8.43 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/43/4) 1–33 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397612) |
| 8.44 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/44/4) 1–30 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397613) |
| 8.45 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/45/4) 1–42 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397614) |
| 8.46 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/46/4) 1–26 | 27–33 | [English](https://en.wikisource.org/w/index.php?oldid=14913340) |
| 8.47 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/47/4) 1–18 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397617) |
| 8.48 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/48/4) 1–15 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397618) |
| 8.49 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/51/1) 1–2 | 3–10 | [English](https://archive.sacred-texts.com/hin/rigveda/rv08093.htm) |
| 8.50 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/51/3) 1 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/20/51/0/4) 2 | 3–10 | [English](https://archive.sacred-texts.com/hin/rigveda/rv08094.htm) |
| 8.51 | [Parallel](https://www.xn--j2b3a4c.com/yajurveda/3/34) 7, 10 | 1–6, 8–9 | [English](https://archive.sacred-texts.com/hin/rigveda/rv08095.htm) |
| 8.52 | [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/20/119/0/1) 9 | 1–8, 10 | [English](https://archive.sacred-texts.com/hin/rigveda/rv08096.htm) |
| 8.53 | [Jvalaprasada](https://archive.org/details/in.ernet.dli.2015.405436/page/n205/mode/1up) 5 | 1–4, 6–8 | [English](https://archive.sacred-texts.com/hin/rigveda/rv08097.htm) |
| 8.54 | — | 1–8 | [English](https://archive.sacred-texts.com/hin/rigveda/rv08098.htm) |
| 8.55 | — | 1–5 | [English](https://archive.sacred-texts.com/hin/rigveda/rv08099.htm) |
| 8.56 | — | 1–5 | [English](https://archive.sacred-texts.com/hin/rigveda/rv08100.htm) |
| 8.57 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/143/9) 3 | 1–2, 4 | [English](https://archive.sacred-texts.com/hin/rigveda/rv08101.htm) |
| 8.58 | — | 1–3 | [English](https://archive.sacred-texts.com/hin/rigveda/rv08102.htm) |
| 8.59 | — | 1–7 | [English](https://archive.sacred-texts.com/hin/rigveda/rv08103.htm) |
| 8.60 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/60/4) 1–20 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397619) |
| 8.61 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/61/4) 1–18 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397622) |
| 8.62 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/62/4) 1–12 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397623) |
| 8.63 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/63/4) 1–12 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397624) |
| 8.64 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/64/4) 1–12 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397626) |
| 8.65 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/65/5) 2–12 | 1 | [English](https://en.wikisource.org/w/index.php?oldid=14397627) |
| 8.66 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/66/4) 1–15 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397628) |
| 8.67 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/67/4) 1–21 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397629) |
| 8.68 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/68/4) 1–19 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397631) |
| 8.69 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/69/4) 1–9 · [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/92/8) 11, 14–15, 18 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/20/92/0/7) 10, 13, 16–17 | 12 | [English](https://en.wikisource.org/w/index.php?oldid=16182721) |
| 8.70 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/70/4) 1–15 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397633) |
| 8.71 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/71/4) 1–15 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397635) |
| 8.72 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/72/4) 1–3 · [Parallel](https://www.xn--j2b3a4c.com/yajurveda/33/19) 12 | 4–11, 13–18 | [English](https://en.wikisource.org/w/index.php?oldid=14397636) |
| 8.73 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/73/4) 1–18 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397637) |
| 8.74 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/74/4) 1–15 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397638) |
| 8.75 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/75/4) 1–16 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397639) |
| 8.76 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/76/4) 1–11 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/20/42/0/1) 12 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397640) |
| 8.77 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/77/4) 1–3, 5–11 | 4 | [English](https://en.wikisource.org/w/index.php?oldid=14397641) |
| 8.78 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/78/4) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397642) |
| 8.79 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/79/4) 1–9 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397643) |
| 8.80 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/80/4) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397644) |
| 8.81 | [Shivshankar](https://www.xn--j2b3a4c.com/rigveda/8/81/4) 1–9 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397646) |
| 8.82 | [Jvalaprasada](https://archive.org/details/in.ernet.dli.2015.405436/page/n139/mode/1up) 7 | 1–6, 8–9 | [English](https://en.wikisource.org/w/index.php?oldid=14397647) |
| 8.83 | [Jvalaprasada](https://archive.org/details/in.ernet.dli.2015.405436/page/n127/mode/1up) 1 | 2–9 | [English](https://en.wikisource.org/w/index.php?oldid=14397648) |
| 8.84 | — | 1–9 | [English](https://en.wikisource.org/w/index.php?oldid=14397649) |
| 8.85 | — | 1–9 | [English](https://en.wikisource.org/w/index.php?oldid=14397650) |
| 8.86 | — | 1–5 | [English](https://en.wikisource.org/w/index.php?oldid=14397651) |
| 8.87 | — | 1–6 | [English](https://en.wikisource.org/w/index.php?oldid=14397652) |
| 8.88 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/49/4) 1–2 | 3–6 | [English](https://en.wikisource.org/w/index.php?oldid=14397653) |
| 8.89 | [Parallel](https://www.xn--j2b3a4c.com/yajurveda/20/30) 1–3 | 4–7 | [English](https://en.wikisource.org/w/index.php?oldid=14397654) |
| 8.90 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/104/3) 1 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/20/104/0/4) 2 | 3–6 | [English](https://en.wikisource.org/w/index.php?oldid=14397655) |
| 8.91 | — | 1–7 | [English](https://en.wikisource.org/w/index.php?oldid=14397657) |
| 8.92 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/110/2) 20–21, 28, 30 · [Jvalaprasada](https://archive.org/details/in.ernet.dli.2015.405436/page/n136/mode/1up) 1, 7, 22 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/20/110/0/1) 19, 29 | 2–6, 8–18, 23–27, 31–33 | [English](https://en.wikisource.org/w/index.php?oldid=14397658) |
| 8.93 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/7/1) 1–5, 7–8, 19 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/20/112/0/3) 6, 9 · [Jvalaprasada](https://archive.org/details/in.ernet.dli.2015.405436/page/n394/mode/1up) 13, 28, 31, 34 | 10–12, 14–18, 20–27, 29–30, 32–33 | [English](https://en.wikisource.org/w/index.php?oldid=14631067) |
| 8.94 | [Jvalaprasada](https://archive.org/details/in.ernet.dli.2015.405436/page/n133/mode/1up) 1, 4 | 2–3, 5–12 | [English](https://en.wikisource.org/w/index.php?oldid=14397660) |
| 8.95 | [Jvalaprasada](https://archive.org/details/in.ernet.dli.2015.405436/page/n247/mode/1up) 4 | 1–3, 5–9 | [English](https://en.wikisource.org/w/index.php?oldid=14397661) |
| 8.96 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/137/7) 13–15, 17 · [Jvalaprasada](https://archive.org/details/in.ernet.dli.2015.405436/page/n232/mode/1up) 7 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/20/137/0/10) 16 | 1–6, 8–12, 18–21 | [English](https://en.wikisource.org/w/index.php?oldid=14397662) |
| 8.97 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/55/2) 1–2, 10–13 · [Jvalaprasada](https://archive.org/details/in.ernet.dli.2015.405436/page/n194/mode/1up) 4 | 3, 5–9, 14–15 | [English](https://en.wikisource.org/w/index.php?oldid=14397663) |
| 8.98 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/62/5) 1–2, 4–12 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/20/62/0/7) 3 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397664) |
| 8.99 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/58/1) 3–7 | 1–2, 8 | [English](https://en.wikisource.org/w/index.php?oldid=14397665) |
| 8.100 | — | 1–12 | [English](https://en.wikisource.org/w/index.php?oldid=14397666) |
| 8.101 | [Parallel](https://www.xn--j2b3a4c.com/yajurveda/33/85) 9, 12 · [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/33/87) 1 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/20/58/0/3) 11 | 2–8, 10, 13–16 | [English](https://en.wikisource.org/w/index.php?oldid=14397668) |
| 8.102 | [Jvalaprasada](https://archive.org/details/in.ernet.dli.2015.405436/page/n32/mode/1up) 4, 7, 13 | 1–3, 5–6, 8–12, 14–22 | [English](https://en.wikisource.org/w/index.php?oldid=14397669) |
| 8.103 | [Jvalaprasada](https://archive.org/details/in.ernet.dli.2015.405436/page/n111/mode/1up) 8 | 1–7, 9–14 | [English](https://en.wikisource.org/w/index.php?oldid=14397670) |

</details>

<details><summary>Mandala 9 · sources by sukta</summary>

| Sukta | Hindi source and mantra numbers | Awaiting Hindi | English hymn |
| --- | --- | --- | --- |
| 9.1 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/1/1) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397678) |
| 9.2 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/2/1) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397704) |
| 9.3 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/3/1) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397716) |
| 9.4 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/4/1) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397728) |
| 9.5 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/5/1) 1–11 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397739) |
| 9.6 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/6/1) 1–9 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397751) |
| 9.7 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/7/1) 1–9 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397762) |
| 9.8 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/8/1) 1–9 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397773) |
| 9.9 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/9/1) 1–9 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397784) |
| 9.10 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/10/1) 1–9 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397679) |
| 9.11 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/11/1) 1–9 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397690) |
| 9.12 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/12/1) 1–9 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397696) |
| 9.13 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/13/1) 1–9 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397697) |
| 9.14 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/14/1) 1–8 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397698) |
| 9.15 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/15/1) 1–8 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397699) |
| 9.16 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/16/1) 1–8 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397700) |
| 9.17 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/17/1) 1–8 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397701) |
| 9.18 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/18/1) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397702) |
| 9.19 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/19/1) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397703) |
| 9.20 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/20/1) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397705) |
| 9.21 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/21/1) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397706) |
| 9.22 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/22/1) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397707) |
| 9.23 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/23/1) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397709) |
| 9.24 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/24/1) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397710) |
| 9.25 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/25/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397711) |
| 9.26 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/26/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397712) |
| 9.27 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/27/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397713) |
| 9.28 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/28/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397714) |
| 9.29 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/29/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397715) |
| 9.30 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/30/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397717) |
| 9.31 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/31/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397718) |
| 9.32 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/32/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397719) |
| 9.33 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/33/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397720) |
| 9.34 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/34/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397721) |
| 9.35 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/35/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397723) |
| 9.36 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/36/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397724) |
| 9.37 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/37/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397725) |
| 9.38 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/38/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397726) |
| 9.39 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/39/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397727) |
| 9.40 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/40/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397729) |
| 9.41 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/41/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397730) |
| 9.42 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/42/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397731) |
| 9.43 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/43/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397732) |
| 9.44 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/44/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397733) |
| 9.45 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/45/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397734) |
| 9.46 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/46/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397735) |
| 9.47 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/47/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397736) |
| 9.48 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/48/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397737) |
| 9.49 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/49/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397738) |
| 9.50 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/50/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397740) |
| 9.51 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/51/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397741) |
| 9.52 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/52/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397743) |
| 9.53 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/53/1) 1–4 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397744) |
| 9.54 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/54/1) 1–4 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397745) |
| 9.55 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/55/1) 1–4 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397746) |
| 9.56 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/56/1) 1–4 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397747) |
| 9.57 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/57/1) 1–4 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397748) |
| 9.58 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/58/1) 1–4 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397749) |
| 9.59 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/59/1) 1–4 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397750) |
| 9.60 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/60/1) 1–4 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397752) |
| 9.61 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/61/1) 1–30 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397753) |
| 9.62 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/62/1) 1–30 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397754) |
| 9.63 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/63/1) 1–30 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397755) |
| 9.64 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/64/1) 1–30 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397756) |
| 9.65 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/65/1) 1–30 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397757) |
| 9.66 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/66/1) 1–30 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397758) |
| 9.67 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/67/1) 1–32 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397759) |
| 9.68 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/68/1) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397760) |
| 9.69 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/69/1) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397761) |
| 9.70 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/70/1) 1–10 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397763) |
| 9.71 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/71/1) 1–9 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397764) |
| 9.72 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/72/1) 1–9 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397765) |
| 9.73 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/73/1) 1–9 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397766) |
| 9.74 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/74/1) 1–9 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397767) |
| 9.75 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/75/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397768) |
| 9.76 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/76/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397769) |
| 9.77 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/77/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397770) |
| 9.78 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/78/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397771) |
| 9.79 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/79/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397772) |
| 9.80 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/80/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397774) |
| 9.81 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/81/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397775) |
| 9.82 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/82/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397776) |
| 9.83 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/83/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397777) |
| 9.84 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/84/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397778) |
| 9.85 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/85/1) 1–12 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397779) |
| 9.86 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/86/1) 1–48 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397780) |
| 9.87 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/87/1) 1–9 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397781) |
| 9.88 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/88/1) 1–8 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397782) |
| 9.89 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/89/1) 1–7 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397783) |
| 9.90 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/90/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397785) |
| 9.91 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/91/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397786) |
| 9.92 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/92/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397787) |
| 9.93 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/93/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397788) |
| 9.94 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/94/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397789) |
| 9.95 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/95/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397790) |
| 9.96 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/96/1) 1–24 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397791) |
| 9.97 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/97/1) 1–58 | — | [English](https://en.wikisource.org/w/index.php?oldid=15397295) |
| 9.98 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/98/1) 1–12 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397793) |
| 9.99 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/99/1) 1–8 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397794) |
| 9.100 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/100/1) 1–9 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397680) |
| 9.101 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/101/1) 1–16 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397681) |
| 9.102 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/102/1) 1–8 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397682) |
| 9.103 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/103/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397683) |
| 9.104 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/104/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397684) |
| 9.105 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/105/1) 1–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397685) |
| 9.106 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/106/1) 1–14 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397686) |
| 9.107 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/107/1) 1–26 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397687) |
| 9.108 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/108/1) 1–16 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397688) |
| 9.109 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/109/1) 1–22 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397689) |
| 9.110 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/110/1) 1–12 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397691) |
| 9.111 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/111/1) 1–3 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397692) |
| 9.112 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/112/1) 1–4 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397693) |
| 9.113 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/113/1) 1–11 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397694) |
| 9.114 | [Aryamuni](https://www.xn--j2b3a4c.com/rigveda/9/114/1) 1–4 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397695) |

</details>

<details><summary>Mandala 10 · sources by sukta</summary>

| Sukta | Hindi source and mantra numbers | Awaiting Hindi | English hymn |
| --- | --- | --- | --- |
| 10.1 | [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/12/13) 1 | 2–7 | [English](https://en.wikisource.org/w/index.php?oldid=14396922) |
| 10.2 | — | 1–7 | [English](https://en.wikisource.org/w/index.php?oldid=14397025) |
| 10.3 | — | 1–7 | [English](https://en.wikisource.org/w/index.php?oldid=14397037) |
| 10.4 | — | 1–7 | [English](https://en.wikisource.org/w/index.php?oldid=14397048) |
| 10.5 | — | 1–7 | [English](https://en.wikisource.org/w/index.php?oldid=14397059) |
| 10.6 | — | 1–7 | [English](https://en.wikisource.org/w/index.php?oldid=14397071) |
| 10.7 | — | 1–7 | [English](https://en.wikisource.org/w/index.php?oldid=14397082) |
| 10.8 | [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/15/23) 6 | 1–5, 7–9 | [English](https://en.wikisource.org/w/index.php?oldid=14397093) |
| 10.9 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/5/1) 1–5, 7–9 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/1/6/0/2) 6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397106) |
| 10.10 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/5) 5–6, 8 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/18/1/0/8) 7, 10–11 | 1–4, 9, 12–14 | [English](https://en.wikisource.org/w/index.php?oldid=14396923) |
| 10.11 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/23) 6, 8–9 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/18/1/0/20) 3 | 1–2, 4–5, 7 | [English](https://en.wikisource.org/w/index.php?oldid=14396934) |
| 10.12 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/30) 2, 7, 9 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/18/1/0/29) 1, 3, 5–6, 8 | 4 | [English](https://en.wikisource.org/w/index.php?oldid=14396945) |
| 10.13 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313798) 1 | 2–5 | [English](https://en.wikisource.org/w/index.php?oldid=14396956) |
| 10.14 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/58) 6, 9 | 1–5, 7–8, 10–16 | [English](https://en.wikisource.org/w/index.php?oldid=14396967) |
| 10.15 | [Parallel](https://www.xn--j2b3a4c.com/yajurveda/19/68) 2 · [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/19/49) 1, 4–6, 13 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/18/1/0/45) 3, 7 | 8–12, 14 | [English](https://en.wikisource.org/w/index.php?oldid=14396978) |
| 10.16 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/3/55) 6 · [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/19/70) 12 | 1–5, 7–11, 13–14 | [English](https://en.wikisource.org/w/index.php?oldid=14396990) |
| 10.17 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/2/54) 3, 6 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/7/9/0/2) 5 | 1–2, 4, 7–14 | [English](https://en.wikisource.org/w/index.php?oldid=14397001) |
| 10.18 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313805) 8 · [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/35/15) 4 | 1–3, 5–7, 9–14 | [English](https://en.wikisource.org/w/index.php?oldid=14397012) |
| 10.19 | — | 1–8 | [English](https://en.wikisource.org/w/index.php?oldid=14397023) |
| 10.20 | — | 1–10 | [English](https://en.wikisource.org/w/index.php?oldid=14397027) |
| 10.21 | — | 1–8 | [English](https://en.wikisource.org/w/index.php?oldid=14397028) |
| 10.22 | — | 1–15 | [English](https://en.wikisource.org/w/index.php?oldid=14397029) |
| 10.23 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/73/4) 3, 5 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/20/73/0/5) 4 | 1–2, 6–7 | [English](https://en.wikisource.org/w/index.php?oldid=14397030) |
| 10.24 | — | 1–6 | [English](https://en.wikisource.org/w/index.php?oldid=14397031) |
| 10.25 | — | 1–11 | [English](https://en.wikisource.org/w/index.php?oldid=14397032) |
| 10.26 | — | 1–9 | [English](https://en.wikisource.org/w/index.php?oldid=14397033) |
| 10.27 | — | 1–24 | [English](https://en.wikisource.org/w/index.php?oldid=14397034) |
| 10.28 | — | 1–12 | [English](https://en.wikisource.org/w/index.php?oldid=14397035) |
| 10.29 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/76/2) 2, 4–5, 7 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/20/76/0/1) 1, 3, 6, 8 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397036) |
| 10.30 | — | 1–15 | [English](https://en.wikisource.org/w/index.php?oldid=14397038) |
| 10.31 | — | 1–11 | [English](https://en.wikisource.org/w/index.php?oldid=14397039) |
| 10.32 | — | 1–9 | [English](https://en.wikisource.org/w/index.php?oldid=14397040) |
| 10.33 | — | 1–9 | [English](https://en.wikisource.org/w/index.php?oldid=14397041) |
| 10.34 | — | 1–14 | [English](https://archive.sacred-texts.com/hin/rigveda/rv10034.htm) |
| 10.35 | [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/18/31) 13 | 1–12, 14 | [English](https://en.wikisource.org/w/index.php?oldid=14397043) |
| 10.36 | [Parallel](https://www.xn--j2b3a4c.com/yajurveda/33/17) 12 | 1–11, 13–14 | [English](https://en.wikisource.org/w/index.php?oldid=14397044) |
| 10.37 | [Parallel](https://www.xn--j2b3a4c.com/yajurveda/4/35) 1 | 2–12 | [English](https://en.wikisource.org/w/index.php?oldid=14397045) |
| 10.38 | — | 1–5 | [English](https://en.wikisource.org/w/index.php?oldid=14397046) |
| 10.39 | — | 1–14 | [English](https://en.wikisource.org/w/index.php?oldid=14397047) |
| 10.40 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313805) 2 | 1, 3–14 | [English](https://en.wikisource.org/w/index.php?oldid=14397049) |
| 10.41 | — | 1–3 | [English](https://en.wikisource.org/w/index.php?oldid=14397050) |
| 10.42 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/89/1) 1–4, 6–7, 10 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/20/89/0/8) 8, 11 | 5, 9 | [English](https://en.wikisource.org/w/index.php?oldid=14397051) |
| 10.43 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/17/5) 5–6, 10 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/20/17/0/1) 1–2, 4, 7–9, 11 | 3 | [English](https://en.wikisource.org/w/index.php?oldid=14397052) |
| 10.44 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/94/1) 1, 3, 5, 8, 10 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/20/94/0/2) 2, 6–7, 9, 11 | 4 | [English](https://en.wikisource.org/w/index.php?oldid=14397053) |
| 10.45 | [Parallel](https://www.xn--j2b3a4c.com/yajurveda/12/18) 1–3, 9, 11 · [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/12/22) 5–6, 12 | 4, 7–8, 10 | [English](https://en.wikisource.org/w/index.php?oldid=14397054) |
| 10.46 | [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/33/1) 7 | 1–6, 8–10 | [English](https://en.wikisource.org/w/index.php?oldid=14397055) |
| 10.47 | — | 1–8 | [English](https://en.wikisource.org/w/index.php?oldid=14397056) |
| 10.48 | — | 1–11 | [English](https://en.wikisource.org/w/index.php?oldid=14397057) |
| 10.49 | — | 1–11 | [English](https://en.wikisource.org/w/index.php?oldid=14397058) |
| 10.50 | [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/33/23) 1 | 2–7 | [English](https://en.wikisource.org/w/index.php?oldid=14397060) |
| 10.51 | — | 1–9 | [English](https://en.wikisource.org/w/index.php?oldid=14430057) |
| 10.52 | [Parallel](https://vedicscriptures.github.io/rigveda/3/9/9) 6 | 1–5 | [English](https://en.wikisource.org/w/index.php?oldid=14397062) |
| 10.53 | — | 1–11 | [English](https://en.wikisource.org/w/index.php?oldid=14397063) |
| 10.54 | — | 1–6 | [English](https://en.wikisource.org/w/index.php?oldid=14397064) |
| 10.55 | [Jvalaprasada](https://archive.org/details/in.ernet.dli.2015.405436/page/n233/mode/1up) 5 | 1–4, 6–8 | [English](https://en.wikisource.org/w/index.php?oldid=14397065) |
| 10.56 | — | 1–7 | [English](https://en.wikisource.org/w/index.php?oldid=14397067) |
| 10.57 | [Parallel](https://www.xn--j2b3a4c.com/yajurveda/3/56) 6 · [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/3/55) 5 | 1–4 | [English](https://en.wikisource.org/w/index.php?oldid=14397068) |
| 10.58 | — | 1–12 | [English](https://en.wikisource.org/w/index.php?oldid=14397069) |
| 10.59 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313803) 6–7 | 1–5, 8–10 | [English](https://en.wikisource.org/w/index.php?oldid=14397070) |
| 10.60 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/13/6) 12 | 1–11 | [English](https://en.wikisource.org/w/index.php?oldid=14397072) |
| 10.61 | — | 1–27 | [English](https://en.wikisource.org/w/index.php?oldid=14397073) |
| 10.62 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313799) 1 | 2–11 | [English](https://en.wikisource.org/w/index.php?oldid=14397074) |
| 10.63 | [Parallel](https://www.xn--j2b3a4c.com/yajurveda/21/6) 10 | 1–9, 11–17 | [English](https://en.wikisource.org/w/index.php?oldid=14397075) |
| 10.64 | — | 1–17 | [English](https://en.wikisource.org/w/index.php?oldid=14397076) |
| 10.65 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313821) 6 | 1–5, 7–15 | [English](https://en.wikisource.org/w/index.php?oldid=14397077) |
| 10.66 | — | 1–15 | [English](https://en.wikisource.org/w/index.php?oldid=14397078) |
| 10.67 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/91/1) 1–3, 5, 7–10, 12 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/20/91/0/4) 4, 6 | 11 | [English](https://en.wikisource.org/w/index.php?oldid=14397079) |
| 10.68 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/16/1) 1, 6, 8–12 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/20/16/0/5) 5, 7 | 2–4 | [English](https://en.wikisource.org/w/index.php?oldid=14397080) |
| 10.69 | — | 1–12 | [English](https://en.wikisource.org/w/index.php?oldid=14397081) |
| 10.70 | — | 1–11 | [English](https://en.wikisource.org/w/index.php?oldid=14397083) |
| 10.71 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313810) 4–5 | 1–3, 6–11 | [English](https://en.wikisource.org/w/index.php?oldid=14397084) |
| 10.72 | — | 1–9 | [English](https://en.wikisource.org/w/index.php?oldid=14397085) |
| 10.73 | [Parallel](https://www.xn--j2b3a4c.com/yajurveda/33/64) 1 · [Jvalaprasada](https://archive.org/details/in.ernet.dli.2015.405436/page/n237/mode/1up) 9 | 2–8, 10–11 | [English](https://en.wikisource.org/w/index.php?oldid=14397086) |
| 10.74 | — | 1–6 | [English](https://en.wikisource.org/w/index.php?oldid=14397087) |
| 10.75 | — | 1–9 | [English](https://en.wikisource.org/w/index.php?oldid=14397088) |
| 10.76 | — | 1–8 | [English](https://en.wikisource.org/w/index.php?oldid=14397089) |
| 10.77 | — | 1–8 | [English](https://en.wikisource.org/w/index.php?oldid=14397090) |
| 10.78 | — | 1–8 | [English](https://en.wikisource.org/w/index.php?oldid=14397091) |
| 10.79 | — | 1–7 | [English](https://en.wikisource.org/w/index.php?oldid=14397092) |
| 10.80 | — | 1–7 | [English](https://en.wikisource.org/w/index.php?oldid=14397094) |
| 10.81 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=201524) 1–3 · [Parallel](https://www.xn--j2b3a4c.com/yajurveda/17/20) 4, 7 · [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/17/21) 5 | 6 | [English](https://en.wikisource.org/w/index.php?oldid=14397095) |
| 10.82 | [Parallel](https://www.xn--j2b3a4c.com/yajurveda/17/30) 6–7 · [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/17/26) 2–4 | 1, 5 | [English](https://en.wikisource.org/w/index.php?oldid=14397096) |
| 10.83 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/32/3) 3 | 1–2, 4–7 | [English](https://en.wikisource.org/w/index.php?oldid=14397098) |
| 10.84 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/31/2) 2, 5 | 1, 3–4, 6–7 | [English](https://en.wikisource.org/w/index.php?oldid=14397099) |
| 10.85 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/14/1/1) 1–2, 7–9, 12, 16, 25, 28, 39 · [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313804) 36, 40, 42, 45 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/14/1/0/5) 4, 41 | 3, 5–6, 10–11, 13–15, 17–24, 26–27, 29–35, 37–38, 43–44, 46–47 | [English](https://en.wikisource.org/w/index.php?oldid=14397100) |
| 10.86 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/1) 1–3, 5–6, 8–9, 11, 15–16, 18–21, 23 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/20/126/0/4) 4, 7, 10, 12, 14, 22 | 13, 17 | [English](https://en.wikisource.org/w/index.php?oldid=14397101) |
| 10.87 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/3/1) 1, 9–10, 13, 16 · [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/11/26) 22 | 2–8, 11–12, 14–15, 17–21, 23–25 | [English](https://en.wikisource.org/w/index.php?oldid=14397103) |
| 10.88 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313803) 15 | 1–14, 16–19 | [English](https://en.wikisource.org/w/index.php?oldid=14397104) |
| 10.89 | [Parallel](https://vedicscriptures.github.io/rigveda/3/30/22) 18 | 1–17 | [English](https://en.wikisource.org/w/index.php?oldid=14397105) |
| 10.90 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313822) 1–2, 4–12, 14–16 · [Parallel](https://www.xn--j2b3a4c.com/yajurveda/31/3) 3, 13 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397107) |
| 10.91 | [Parallel](https://vedicscriptures.github.io/rigveda/2/1/2) 10, 14 · [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/20/79) 15 | 1–9, 11–13 | [English](https://en.wikisource.org/w/index.php?oldid=14397108) |
| 10.92 | — | 1–15 | [English](https://en.wikisource.org/w/index.php?oldid=14397109) |
| 10.93 | — | 1–15 | [English](https://en.wikisource.org/w/index.php?oldid=14397110) |
| 10.94 | — | 1–14 | [English](https://en.wikisource.org/w/index.php?oldid=14397111) |
| 10.95 | — | 1–18 | [English](https://en.wikisource.org/w/index.php?oldid=14397112) |
| 10.96 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/30/1) 1, 3–6, 8, 11–12 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/20/30/0/2) 2, 7, 9–10, 13 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397113) |
| 10.97 | [Parallel](https://www.xn--j2b3a4c.com/yajurveda/12/78) 4–5, 8, 11–13, 17 · [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/12/75) 1–3, 6, 14–15, 19, 21, 23 | 7, 9–10, 16, 18, 20, 22 | [English](https://en.wikisource.org/w/index.php?oldid=14397114) |
| 10.98 | — | 1–12 | [English](https://en.wikisource.org/w/index.php?oldid=14397115) |
| 10.99 | — | 1–12 | [English](https://en.wikisource.org/w/index.php?oldid=14397116) |
| 10.100 | — | 1–12 | [English](https://en.wikisource.org/w/index.php?oldid=14396924) |
| 10.101 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313798) 3 · [Parallel](https://www.xn--j2b3a4c.com/yajurveda/12/67) 4, 12 | 1–2, 5–11 | [English](https://en.wikisource.org/w/index.php?oldid=14396925) |
| 10.102 | — | 1–12 | [English](https://en.wikisource.org/w/index.php?oldid=14396926) |
| 10.103 | [Parallel](https://www.xn--j2b3a4c.com/yajurveda/17/34) 2–3, 6, 9, 12 · [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/17/33) 1, 5, 8, 11, 13 | 4, 7, 10 | [English](https://en.wikisource.org/w/index.php?oldid=14396927) |
| 10.104 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/33/1) 2–3, 11 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/20/33/0/3) 4 | 1, 5–10 | [English](https://en.wikisource.org/w/index.php?oldid=14396928) |
| 10.105 | — | 1–11 | [English](https://en.wikisource.org/w/index.php?oldid=14396929) |
| 10.106 | — | 1–11 | [English](https://en.wikisource.org/w/index.php?oldid=14396930) |
| 10.107 | — | 1–11 | [English](https://en.wikisource.org/w/index.php?oldid=14396931) |
| 10.108 | — | 1–11 | [English](https://en.wikisource.org/w/index.php?oldid=14396932) |
| 10.109 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/17/5) 5 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/5/17/0/2) 2 | 1, 3–4, 6–7 | [English](https://en.wikisource.org/w/index.php?oldid=15040191) |
| 10.110 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/12/1) 1, 4–7, 9–10 · [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/29/26) 2–3, 11 | 8 | [English](https://en.wikisource.org/w/index.php?oldid=14396935) |
| 10.111 | — | 1–10 | [English](https://en.wikisource.org/w/index.php?oldid=14396936) |
| 10.112 | — | 1–10 | [English](https://en.wikisource.org/w/index.php?oldid=14396937) |
| 10.113 | — | 1–10 | [English](https://en.wikisource.org/w/index.php?oldid=14396938) |
| 10.114 | — | 1–10 | [English](https://en.wikisource.org/w/index.php?oldid=14396939) |
| 10.115 | — | 1–9 | [English](https://en.wikisource.org/w/index.php?oldid=14396940) |
| 10.116 | — | 1–9 | [English](https://en.wikisource.org/w/index.php?oldid=14396941) |
| 10.117 | — | 1–9 | [English](https://en.wikisource.org/w/index.php?oldid=14396942) |
| 10.118 | — | 1–9 | [English](https://en.wikisource.org/w/index.php?oldid=14396943) |
| 10.119 | — | 1–13 | [English](https://en.wikisource.org/w/index.php?oldid=14396944) |
| 10.120 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/107/5) 2, 5 · [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/33/80) 1 | 3–4, 6–9 | [English](https://en.wikisource.org/w/index.php?oldid=14396946) |
| 10.121 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313822) 1 · [Parallel](https://www.xn--j2b3a4c.com/yajurveda/25/13) 2–4, 8 | 5–7, 9–10 | [English](https://en.wikisource.org/w/index.php?oldid=14396947) |
| 10.122 | — | 1–8 | [English](https://en.wikisource.org/w/index.php?oldid=14396948) |
| 10.123 | [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/18/3/0/66) 6 | 1–5, 7–8 | [English](https://en.wikisource.org/w/index.php?oldid=14396949) |
| 10.124 | — | 1–9 | [English](https://en.wikisource.org/w/index.php?oldid=14396950) |
| 10.125 | [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/4/30/0/1) 1, 6 | 2–5, 7–8 | [English](https://en.wikisource.org/w/index.php?oldid=14396951) |
| 10.126 | [Parallel](https://vedicscriptures.github.io/rigveda/4/12/6) 8 | 1–7 | [English](https://en.wikisource.org/w/index.php?oldid=14396952) |
| 10.127 | — | 1–8 | [English](https://en.wikisource.org/w/index.php?oldid=14396953) |
| 10.128 | [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/5/3/0/1) 1 · [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/34/46) 9 | 2–8 | [English](https://en.wikisource.org/w/index.php?oldid=14396954) |
| 10.129 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313822) 1, 7 · [Sapre](https://hi.wikisource.org/w/index.php?oldid=414568) 2–6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14396955) |
| 10.130 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313797) 3 · [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/34/49) 7 | 1–2, 4–6 | [English](https://en.wikisource.org/w/index.php?oldid=14396957) |
| 10.131 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/125/2) 2–5 · [Dayananda](https://www.xn--j2b3a4c.com/rigveda/6/47/12) 6–7 | 1 | [English](https://en.wikisource.org/w/index.php?oldid=14396958) |
| 10.132 | — | 1–7 | [English](https://en.wikisource.org/w/index.php?oldid=14396959) |
| 10.133 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/95/2) 1–2 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/20/95/0/4) 3 | 4–7 | [English](https://en.wikisource.org/w/index.php?oldid=14396960) |
| 10.134 | [Jvalaprasada](https://archive.org/details/in.ernet.dli.2015.405436/page/n266/mode/1up) 1 | 2–7 | [English](https://en.wikisource.org/w/index.php?oldid=14396961) |
| 10.135 | — | 1–7 | [English](https://en.wikisource.org/w/index.php?oldid=14396962) |
| 10.136 | — | 1–7 | [English](https://en.wikisource.org/w/index.php?oldid=14396963) |
| 10.137 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/13/1) 1 | 2–7 | [English](https://en.wikisource.org/w/index.php?oldid=14396964) |
| 10.138 | — | 1–6 | [English](https://en.wikisource.org/w/index.php?oldid=14396965) |
| 10.139 | [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/17/58) 1 | 2–6 | [English](https://en.wikisource.org/w/index.php?oldid=14396966) |
| 10.140 | [Parallel](https://www.xn--j2b3a4c.com/yajurveda/12/106) 1–2, 4–5 · [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/12/108) 3, 6 | — | [English](https://en.wikisource.org/w/index.php?oldid=14396968) |
| 10.141 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/20/7) 5 | 1–4, 6 | [English](https://en.wikisource.org/w/index.php?oldid=14396969) |
| 10.142 | — | 1–8 | [English](https://en.wikisource.org/w/index.php?oldid=14396970) |
| 10.143 | — | 1–6 | [English](https://en.wikisource.org/w/index.php?oldid=14396971) |
| 10.144 | — | 1–6 | [English](https://en.wikisource.org/w/index.php?oldid=14396972) |
| 10.145 | — | 1–6 | [English](https://en.wikisource.org/w/index.php?oldid=14396973) |
| 10.146 | — | 1–6 | [English](https://en.wikisource.org/w/index.php?oldid=14396974) |
| 10.147 | — | 1–5 | [English](https://en.wikisource.org/w/index.php?oldid=14396975) |
| 10.148 | — | 1–5 | [English](https://en.wikisource.org/w/index.php?oldid=14396976) |
| 10.149 | — | 1–5 | [English](https://en.wikisource.org/w/index.php?oldid=14396977) |
| 10.150 | — | 1–5 | [English](https://en.wikisource.org/w/index.php?oldid=14396979) |
| 10.151 | — | 1–5 | [English](https://en.wikisource.org/w/index.php?oldid=14396980) |
| 10.152 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/21/3) 3 · [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/18/70) 4 | 1–2, 5 | [English](https://en.wikisource.org/w/index.php?oldid=14396981) |
| 10.153 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/93/4) 1–4 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/20/93/0/8) 5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14396982) |
| 10.154 | [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/18/2/0/14) 1–3, 5 | 4 | [English](https://en.wikisource.org/w/index.php?oldid=14396983) |
| 10.155 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/137/1) 4 · [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/35/18) 5 | 1–3 | [English](https://en.wikisource.org/w/index.php?oldid=14396984) |
| 10.156 | — | 1–5 | [English](https://en.wikisource.org/w/index.php?oldid=14396985) |
| 10.157 | — | 1–5 | [English](https://en.wikisource.org/w/index.php?oldid=14396986) |
| 10.158 | — | 1–5 | [English](https://en.wikisource.org/w/index.php?oldid=14396987) |
| 10.159 | — | 1–6 | [English](https://en.wikisource.org/w/index.php?oldid=14396989) |
| 10.160 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/1) 1–5 | — | [English](https://en.wikisource.org/w/index.php?oldid=14396991) |
| 10.161 | [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/3/11/0/2) 2 | 1, 3–5 | [English](https://en.wikisource.org/w/index.php?oldid=14396992) |
| 10.162 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/12) 2–3, 5–6 · [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/20/96/0/11) 1, 4 | — | [English](https://archive.org/details/in.ernet.dli.2015.104119/page/n617/mode/1up) |
| 10.163 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/33/1) 1–2 | 3–6 | [English](https://archive.org/details/in.ernet.dli.2015.104119/page/n617/mode/1up) |
| 10.164 | — | 1–5 | [English](https://en.wikisource.org/w/index.php?oldid=14396995) |
| 10.165 | [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/6/27/0/1) 1 | 2–5 | [English](https://en.wikisource.org/w/index.php?oldid=14781653) |
| 10.166 | — | 1–5 | [English](https://en.wikisource.org/w/index.php?oldid=14396997) |
| 10.167 | — | 1–4 | [English](https://en.wikisource.org/w/index.php?oldid=14396998) |
| 10.168 | — | 1–4 | [English](https://en.wikisource.org/w/index.php?oldid=14396999) |
| 10.169 | — | 1–4 | [English](https://en.wikisource.org/w/index.php?oldid=14397000) |
| 10.170 | [Parallel](https://www.xn--j2b3a4c.com/yajurveda/33/30) 1 | 2–4 | [English](https://en.wikisource.org/w/index.php?oldid=14397002) |
| 10.171 | — | 1–4 | [English](https://en.wikisource.org/w/index.php?oldid=14397003) |
| 10.172 | [Jvalaprasada](https://archive.org/details/in.ernet.dli.2015.405436/page/n303/mode/1up) 1 | 2–4 | [English](https://en.wikisource.org/w/index.php?oldid=14397004) |
| 10.173 | [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/6/88/0/2) 5 | 1–4, 6 | [English](https://en.wikisource.org/w/index.php?oldid=14397005) |
| 10.174 | — | 1–5 | [English](https://en.wikisource.org/w/index.php?oldid=14397006) |
| 10.175 | — | 1–4 | [English](https://en.wikisource.org/w/index.php?oldid=14397007) |
| 10.176 | — | 1–4 | [English](https://en.wikisource.org/w/index.php?oldid=14397008) |
| 10.177 | [Parallel](https://vedicscriptures.github.io/rigveda/1/164/31) 3 | 1–2 | [English](https://en.wikisource.org/w/index.php?oldid=14397009) |
| 10.178 | — | 1–3 | [English](https://en.wikisource.org/w/index.php?oldid=14397010) |
| 10.179 | [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/7/72/0/2) 2 | 1, 3 | [English](https://en.wikisource.org/w/index.php?oldid=14397011) |
| 10.180 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/84/2) 3 · [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/18/71) 2 | 1 | [English](https://en.wikisource.org/w/index.php?oldid=14397013) |
| 10.181 | [Jvalaprasada](https://archive.org/details/in.ernet.dli.2015.405436/page/n396/mode/1up) 1 | 2–3 | [English](https://en.wikisource.org/w/index.php?oldid=14397014) |
| 10.182 | — | 1–3 | [English](https://en.wikisource.org/w/index.php?oldid=14397015) |
| 10.183 | — | 1–3 | [English](https://en.wikisource.org/w/index.php?oldid=14397016) |
| 10.184 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/25/5) 1 | 2–3 | [English](https://archive.org/details/in.ernet.dli.2015.104119/page/n617/mode/1up) |
| 10.185 | [Parallel](https://www.xn--j2b3a4c.com/yajurveda/3/31) 1–2 | 3 | [English](https://en.wikisource.org/w/index.php?oldid=14397018) |
| 10.186 | — | 1–3 | [English](https://en.wikisource.org/w/index.php?oldid=14397019) |
| 10.187 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/34/1) 1–2, 4–5 | 3 | [English](https://en.wikisource.org/w/index.php?oldid=14397020) |
| 10.188 | — | 1–3 | [English](https://en.wikisource.org/w/index.php?oldid=14397021) |
| 10.189 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313821) 1 · [Parallel](https://www.xn--j2b3a4c.com/yajurveda/3/7) 2 · [Dayananda](https://www.xn--j2b3a4c.com/yajurveda/3/8) 3 | — | [English](https://en.wikisource.org/w/index.php?oldid=14397022) |
| 10.190 | — | 1–3 | [English](https://en.wikisource.org/w/index.php?oldid=14397024) |
| 10.191 | [Trivedi](https://www.xn--j2b3a4c.com/atharvaveda/6/63/0/4) 1, 4 | 2–3 | [English](https://en.wikisource.org/w/index.php?oldid=14395948) |

</details>

<details><summary>Individual Bhūmikā citations and parallel passages</summary>

| Rigveda mantra | Published Hindi source |
| --- | --- |
| 8.33.1 | [atharvaveda/shaunaka/20/52/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/52/1/) |
| 8.33.2 | [atharvaveda/shaunaka/20/52/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/52/2/) |
| 8.33.3 | [atharvaveda/shaunaka/20/57/16](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/57/16/) |
| 8.33.7 | [atharvaveda/shaunaka/20/53/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/53/1/) |
| 8.49.1 | [atharvaveda/shaunaka/20/51/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/51/1/) |
| 8.49.2 | [atharvaveda/shaunaka/20/51/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/51/2/) |
| 8.50.1 | [atharvaveda/shaunaka/20/51/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/51/3/) |
| 8.51.7 | [yajurveda/3/34](https://www.xn--j2b3a4c.com/yajurveda/3/34/) |
| 8.51.10 | [atharvaveda/shaunaka/20/119/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/119/2/) |
| 8.57.3 | [atharvaveda/shaunaka/20/143/9](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/143/9/) |
| 8.69.11 | [atharvaveda/shaunaka/20/92/8](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/92/8/) |
| 8.69.14 | [atharvaveda/shaunaka/20/92/11](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/92/11/) |
| 8.69.15 | [atharvaveda/shaunaka/20/92/12](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/92/12/) |
| 8.69.18 | [atharvaveda/shaunaka/20/92/15](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/92/15/) |
| 8.72.12 | [yajurveda/33/19](https://www.xn--j2b3a4c.com/yajurveda/33/19/) |
| 8.88.1 | [atharvaveda/shaunaka/20/49/4](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/49/4/) |
| 8.88.2 | [atharvaveda/shaunaka/20/9/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/9/2/) |
| 8.89.1 | [yajurveda/20/30](https://www.xn--j2b3a4c.com/yajurveda/20/30/) |
| 8.89.2 | [yajurveda/33/95](https://www.xn--j2b3a4c.com/yajurveda/33/95/) |
| 8.89.3 | [yajurveda/33/96](https://www.xn--j2b3a4c.com/yajurveda/33/96/) |
| 8.90.1 | [atharvaveda/shaunaka/20/104/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/104/3/) |
| 8.92.20 | [atharvaveda/shaunaka/20/110/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/110/2/) |
| 8.92.21 | [atharvaveda/shaunaka/20/110/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/110/3/) |
| 8.92.28 | [atharvaveda/shaunaka/20/60/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/60/1/) |
| 8.92.30 | [atharvaveda/shaunaka/20/60/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/60/3/) |
| 8.93.1 | [atharvaveda/shaunaka/20/7/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/7/1/) |
| 8.93.2 | [atharvaveda/shaunaka/20/7/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/7/2/) |
| 8.93.3 | [atharvaveda/shaunaka/20/7/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/7/3/) |
| 8.93.4 | [atharvaveda/shaunaka/20/112/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/112/1/) |
| 8.93.5 | [atharvaveda/shaunaka/20/112/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/112/2/) |
| 8.93.7 | [atharvaveda/shaunaka/20/47/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/47/1/) |
| 8.93.8 | [atharvaveda/shaunaka/20/47/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/47/2/) |
| 8.93.19 | [yajurveda/36/7](https://www.xn--j2b3a4c.com/yajurveda/36/7/) |
| 8.96.13 | [atharvaveda/shaunaka/20/137/7](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/137/7/) |
| 8.96.14 | [atharvaveda/shaunaka/20/137/8](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/137/8/) |
| 8.96.15 | [atharvaveda/shaunaka/20/137/9](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/137/9/) |
| 8.96.17 | [atharvaveda/shaunaka/20/137/11](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/137/11/) |
| 8.97.1 | [atharvaveda/shaunaka/20/55/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/55/2/) |
| 8.97.2 | [atharvaveda/shaunaka/20/55/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/55/3/) |
| 8.97.10 | [atharvaveda/shaunaka/20/54/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/54/1/) |
| 8.97.11 | [atharvaveda/shaunaka/20/54/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/54/2/) |
| 8.97.12 | [atharvaveda/shaunaka/20/54/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/54/3/) |
| 8.97.13 | [atharvaveda/shaunaka/20/55/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/55/1/) |
| 8.98.1 | [atharvaveda/shaunaka/20/62/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/62/5/) |
| 8.98.2 | [atharvaveda/shaunaka/20/62/6](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/62/6/) |
| 8.98.4 | [atharvaveda/shaunaka/20/64/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/64/1/) |
| 8.98.5 | [atharvaveda/shaunaka/20/64/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/64/2/) |
| 8.98.6 | [atharvaveda/shaunaka/20/64/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/64/3/) |
| 8.98.7 | [atharvaveda/shaunaka/20/100/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/100/1/) |
| 8.98.8 | [atharvaveda/shaunaka/20/100/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/100/2/) |
| 8.98.9 | [atharvaveda/shaunaka/20/100/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/100/3/) |
| 8.98.10 | [atharvaveda/shaunaka/20/108/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/108/1/) |
| 8.98.11 | [atharvaveda/shaunaka/20/108/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/108/2/) |
| 8.98.12 | [atharvaveda/shaunaka/20/108/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/108/3/) |
| 8.99.3 | [atharvaveda/shaunaka/20/58/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/58/1/) |
| 8.99.4 | [atharvaveda/shaunaka/20/58/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/58/2/) |
| 8.99.5 | [atharvaveda/shaunaka/20/105/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/105/1/) |
| 8.99.6 | [atharvaveda/shaunaka/20/105/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/105/2/) |
| 8.99.7 | [atharvaveda/shaunaka/20/105/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/105/3/) |
| 8.101.9 | [yajurveda/33/85](https://www.xn--j2b3a4c.com/yajurveda/33/85/) |
| 8.101.12 | [atharvaveda/shaunaka/20/58/4](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/58/4/) |
| 10.9.1 | [atharvaveda/shaunaka/1/5/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/5/1/) |
| 10.9.2 | [atharvaveda/shaunaka/1/5/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/5/2/) |
| 10.9.3 | [atharvaveda/shaunaka/1/5/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/5/3/) |
| 10.9.4 | [atharvaveda/shaunaka/1/6/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/6/1/) |
| 10.9.5 | [atharvaveda/shaunaka/1/5/4](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/5/4/) |
| 10.9.7 | [rigveda/1/23/21](https://vedicscriptures.github.io/rigveda/1/23/21/) |
| 10.9.8 | [rigveda/1/23/22](https://vedicscriptures.github.io/rigveda/1/23/22/) |
| 10.9.9 | [rigveda/1/23/23](https://vedicscriptures.github.io/rigveda/1/23/23/) |
| 10.10.5 | [atharvaveda/shaunaka/18/1/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/5/) |
| 10.10.6 | [atharvaveda/shaunaka/18/1/7](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/7/) |
| 10.10.8 | [atharvaveda/shaunaka/18/1/9](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/9/) |
| 10.11.6 | [atharvaveda/shaunaka/18/1/23](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/23/) |
| 10.11.8 | [atharvaveda/shaunaka/18/1/26](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/26/) |
| 10.11.9 | [atharvaveda/shaunaka/18/1/25](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/25/) |
| 10.12.2 | [atharvaveda/shaunaka/18/1/30](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/30/) |
| 10.12.7 | [atharvaveda/shaunaka/18/1/35](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/35/) |
| 10.12.9 | [atharvaveda/shaunaka/18/1/25](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/25/) |
| 10.13.1 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313798) |
| 10.14.6 | [atharvaveda/shaunaka/18/1/58](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/58/) |
| 10.14.9 | [atharvaveda/shaunaka/18/1/55](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/55/) |
| 10.15.2 | [yajurveda/19/68](https://www.xn--j2b3a4c.com/yajurveda/19/68/) |
| 10.16.6 | [atharvaveda/shaunaka/18/3/55](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/3/55/) |
| 10.17.3 | [atharvaveda/shaunaka/18/2/54](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/2/54/) |
| 10.17.6 | [atharvaveda/shaunaka/7/9/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/9/1/) |
| 10.18.8 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313805) |
| 10.23.3 | [atharvaveda/shaunaka/20/73/4](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/73/4/) |
| 10.23.5 | [atharvaveda/shaunaka/20/73/6](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/73/6/) |
| 10.29.2 | [atharvaveda/shaunaka/20/76/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/76/2/) |
| 10.29.4 | [atharvaveda/shaunaka/20/76/4](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/76/4/) |
| 10.29.5 | [atharvaveda/shaunaka/20/76/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/76/5/) |
| 10.29.7 | [atharvaveda/shaunaka/20/76/7](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/76/7/) |
| 10.36.12 | [yajurveda/33/17](https://www.xn--j2b3a4c.com/yajurveda/33/17/) |
| 10.37.1 | [yajurveda/4/35](https://www.xn--j2b3a4c.com/yajurveda/4/35/) |
| 10.40.2 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313805) |
| 10.42.1 | [atharvaveda/shaunaka/20/89/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/89/1/) |
| 10.42.2 | [atharvaveda/shaunaka/20/89/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/89/2/) |
| 10.42.3 | [atharvaveda/shaunaka/20/89/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/89/3/) |
| 10.42.4 | [atharvaveda/shaunaka/20/89/4](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/89/4/) |
| 10.42.6 | [atharvaveda/shaunaka/20/89/6](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/89/6/) |
| 10.42.7 | [atharvaveda/shaunaka/20/89/7](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/89/7/) |
| 10.42.10 | [atharvaveda/shaunaka/20/17/10](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/17/10/) |
| 10.43.5 | [atharvaveda/shaunaka/20/17/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/17/5/) |
| 10.43.6 | [atharvaveda/shaunaka/20/17/6](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/17/6/) |
| 10.43.10 | [atharvaveda/shaunaka/20/17/10](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/17/10/) |
| 10.44.1 | [atharvaveda/shaunaka/20/94/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/94/1/) |
| 10.44.3 | [atharvaveda/shaunaka/20/94/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/94/3/) |
| 10.44.5 | [atharvaveda/shaunaka/20/94/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/94/5/) |
| 10.44.8 | [atharvaveda/shaunaka/20/94/8](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/94/8/) |
| 10.44.10 | [atharvaveda/shaunaka/20/17/10](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/17/10/) |
| 10.45.1 | [yajurveda/12/18](https://www.xn--j2b3a4c.com/yajurveda/12/18/) |
| 10.45.2 | [yajurveda/12/19](https://www.xn--j2b3a4c.com/yajurveda/12/19/) |
| 10.45.3 | [yajurveda/12/20](https://www.xn--j2b3a4c.com/yajurveda/12/20/) |
| 10.45.9 | [yajurveda/12/26](https://www.xn--j2b3a4c.com/yajurveda/12/26/) |
| 10.45.11 | [yajurveda/12/28](https://www.xn--j2b3a4c.com/yajurveda/12/28/) |
| 10.52.6 | [rigveda/3/9/9](https://vedicscriptures.github.io/rigveda/3/9/9/) |
| 10.57.6 | [yajurveda/3/56](https://www.xn--j2b3a4c.com/yajurveda/3/56/) |
| 10.59.6 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313803) |
| 10.59.7 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313803) |
| 10.60.12 | [atharvaveda/shaunaka/4/13/6](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/13/6/) |
| 10.62.1 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313799) |
| 10.63.10 | [yajurveda/21/6](https://www.xn--j2b3a4c.com/yajurveda/21/6/) |
| 10.65.6 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313821) |
| 10.67.1 | [atharvaveda/shaunaka/20/91/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/91/1/) |
| 10.67.2 | [atharvaveda/shaunaka/20/91/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/91/2/) |
| 10.67.3 | [atharvaveda/shaunaka/20/91/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/91/3/) |
| 10.67.5 | [atharvaveda/shaunaka/20/91/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/91/5/) |
| 10.67.7 | [atharvaveda/shaunaka/20/91/7](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/91/7/) |
| 10.67.8 | [atharvaveda/shaunaka/20/91/8](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/91/8/) |
| 10.67.9 | [atharvaveda/shaunaka/20/91/9](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/91/9/) |
| 10.67.10 | [atharvaveda/shaunaka/20/91/10](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/91/10/) |
| 10.67.12 | [atharvaveda/shaunaka/20/91/12](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/91/12/) |
| 10.68.1 | [atharvaveda/shaunaka/20/16/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/16/1/) |
| 10.68.6 | [atharvaveda/shaunaka/20/16/6](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/16/6/) |
| 10.68.8 | [atharvaveda/shaunaka/20/16/8](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/16/8/) |
| 10.68.9 | [atharvaveda/shaunaka/20/16/9](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/16/9/) |
| 10.68.10 | [atharvaveda/shaunaka/20/16/10](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/16/10/) |
| 10.68.11 | [atharvaveda/shaunaka/20/16/11](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/16/11/) |
| 10.68.12 | [atharvaveda/shaunaka/20/16/12](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/16/12/) |
| 10.71.4 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313810) |
| 10.71.5 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313810) |
| 10.73.1 | [yajurveda/33/64](https://www.xn--j2b3a4c.com/yajurveda/33/64/) |
| 10.81.1 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=201524) |
| 10.81.2 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=201524) |
| 10.81.3 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=201524) |
| 10.81.4 | [yajurveda/17/20](https://www.xn--j2b3a4c.com/yajurveda/17/20/) |
| 10.81.7 | [yajurveda/17/23](https://www.xn--j2b3a4c.com/yajurveda/17/23/) |
| 10.82.6 | [yajurveda/17/30](https://www.xn--j2b3a4c.com/yajurveda/17/30/) |
| 10.82.7 | [yajurveda/17/31](https://www.xn--j2b3a4c.com/yajurveda/17/31/) |
| 10.83.3 | [atharvaveda/shaunaka/4/32/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/32/3/) |
| 10.84.2 | [atharvaveda/shaunaka/4/31/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/31/2/) |
| 10.84.5 | [atharvaveda/shaunaka/4/31/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/31/5/) |
| 10.85.1 | [atharvaveda/shaunaka/14/1/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/14/1/1/) |
| 10.85.2 | [atharvaveda/shaunaka/14/1/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/14/1/2/) |
| 10.85.7 | [atharvaveda/shaunaka/14/1/6](https://vedicscriptures.github.io/atharvaveda/shaunaka/14/1/6/) |
| 10.85.8 | [atharvaveda/shaunaka/14/1/8](https://vedicscriptures.github.io/atharvaveda/shaunaka/14/1/8/) |
| 10.85.9 | [atharvaveda/shaunaka/14/1/9](https://vedicscriptures.github.io/atharvaveda/shaunaka/14/1/9/) |
| 10.85.12 | [atharvaveda/shaunaka/14/1/12](https://vedicscriptures.github.io/atharvaveda/shaunaka/14/1/12/) |
| 10.85.16 | [atharvaveda/shaunaka/14/1/16](https://vedicscriptures.github.io/atharvaveda/shaunaka/14/1/16/) |
| 10.85.25 | [atharvaveda/shaunaka/14/1/18](https://vedicscriptures.github.io/atharvaveda/shaunaka/14/1/18/) |
| 10.85.28 | [atharvaveda/shaunaka/14/1/26](https://vedicscriptures.github.io/atharvaveda/shaunaka/14/1/26/) |
| 10.85.36 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313804) |
| 10.85.39 | [atharvaveda/shaunaka/14/2/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/14/2/2/) |
| 10.85.40 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313805) |
| 10.85.42 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313804) |
| 10.85.45 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313805) |
| 10.86.1 | [atharvaveda/shaunaka/20/126/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/1/) |
| 10.86.2 | [atharvaveda/shaunaka/20/126/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/2/) |
| 10.86.3 | [atharvaveda/shaunaka/20/126/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/3/) |
| 10.86.5 | [atharvaveda/shaunaka/20/126/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/5/) |
| 10.86.6 | [atharvaveda/shaunaka/20/126/6](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/6/) |
| 10.86.8 | [atharvaveda/shaunaka/20/126/8](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/8/) |
| 10.86.9 | [atharvaveda/shaunaka/20/126/9](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/9/) |
| 10.86.11 | [atharvaveda/shaunaka/20/126/11](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/11/) |
| 10.86.15 | [atharvaveda/shaunaka/20/126/15](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/15/) |
| 10.86.16 | [atharvaveda/shaunaka/20/126/16](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/16/) |
| 10.86.18 | [atharvaveda/shaunaka/20/126/18](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/18/) |
| 10.86.19 | [atharvaveda/shaunaka/20/126/19](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/19/) |
| 10.86.20 | [atharvaveda/shaunaka/20/126/20](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/20/) |
| 10.86.21 | [atharvaveda/shaunaka/20/126/21](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/21/) |
| 10.86.23 | [atharvaveda/shaunaka/20/126/23](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/23/) |
| 10.87.1 | [atharvaveda/shaunaka/8/3/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/3/1/) |
| 10.87.9 | [atharvaveda/shaunaka/8/3/9](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/3/9/) |
| 10.87.10 | [atharvaveda/shaunaka/8/3/10](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/3/10/) |
| 10.87.13 | [atharvaveda/shaunaka/8/3/12](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/3/12/) |
| 10.87.16 | [atharvaveda/shaunaka/8/3/15](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/3/15/) |
| 10.88.15 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313803) |
| 10.89.18 | [rigveda/3/30/22](https://vedicscriptures.github.io/rigveda/3/30/22/) |
| 10.90.1 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313822) |
| 10.90.2 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313822) |
| 10.90.3 | [yajurveda/31/3](https://www.xn--j2b3a4c.com/yajurveda/31/3/) |
| 10.90.4 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313822) |
| 10.90.5 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313822) |
| 10.90.6 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313822) |
| 10.90.7 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313822) |
| 10.90.8 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313822) |
| 10.90.9 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=201522) |
| 10.90.10 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313822) |
| 10.90.11 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313822) |
| 10.90.12 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313822) |
| 10.90.13 | [atharvaveda/shaunaka/19/6/7](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/6/7/) |
| 10.90.14 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313822) |
| 10.90.15 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313822) |
| 10.90.16 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313822) |
| 10.91.10 | [rigveda/2/1/2](https://vedicscriptures.github.io/rigveda/2/1/2/) |
| 10.91.14 | [yajurveda/20/78](https://www.xn--j2b3a4c.com/yajurveda/20/78/) |
| 10.96.1 | [atharvaveda/shaunaka/20/30/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/30/1/) |
| 10.96.3 | [atharvaveda/shaunaka/20/30/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/30/3/) |
| 10.96.4 | [atharvaveda/shaunaka/20/30/4](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/30/4/) |
| 10.96.5 | [atharvaveda/shaunaka/20/30/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/30/5/) |
| 10.96.6 | [atharvaveda/shaunaka/20/31/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/31/1/) |
| 10.96.8 | [atharvaveda/shaunaka/20/31/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/31/3/) |
| 10.96.11 | [atharvaveda/shaunaka/20/32/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/32/1/) |
| 10.96.12 | [atharvaveda/shaunaka/20/32/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/32/2/) |
| 10.97.4 | [yajurveda/12/78](https://www.xn--j2b3a4c.com/yajurveda/12/78/) |
| 10.97.5 | [yajurveda/12/79](https://www.xn--j2b3a4c.com/yajurveda/12/79/) |
| 10.97.8 | [yajurveda/12/82](https://www.xn--j2b3a4c.com/yajurveda/12/82/) |
| 10.97.11 | [yajurveda/12/85](https://www.xn--j2b3a4c.com/yajurveda/12/85/) |
| 10.97.12 | [yajurveda/12/86](https://www.xn--j2b3a4c.com/yajurveda/12/86/) |
| 10.97.13 | [yajurveda/12/87](https://www.xn--j2b3a4c.com/yajurveda/12/87/) |
| 10.97.17 | [yajurveda/12/91](https://www.xn--j2b3a4c.com/yajurveda/12/91/) |
| 10.101.3 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313798) |
| 10.101.4 | [yajurveda/12/67](https://www.xn--j2b3a4c.com/yajurveda/12/67/) |
| 10.101.12 | [atharvaveda/shaunaka/20/137/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/137/2/) |
| 10.103.2 | [yajurveda/17/34](https://www.xn--j2b3a4c.com/yajurveda/17/34/) |
| 10.103.3 | [atharvaveda/shaunaka/19/13/4](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/13/4/) |
| 10.103.6 | [yajurveda/17/38](https://www.xn--j2b3a4c.com/yajurveda/17/38/) |
| 10.103.9 | [yajurveda/17/41](https://www.xn--j2b3a4c.com/yajurveda/17/41/) |
| 10.103.12 | [yajurveda/17/44](https://www.xn--j2b3a4c.com/yajurveda/17/44/) |
| 10.104.2 | [atharvaveda/shaunaka/20/33/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/33/1/) |
| 10.104.3 | [atharvaveda/shaunaka/20/25/7](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/25/7/) |
| 10.104.11 | [rigveda/3/30/22](https://vedicscriptures.github.io/rigveda/3/30/22/) |
| 10.109.5 | [atharvaveda/shaunaka/5/17/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/17/5/) |
| 10.110.1 | [atharvaveda/shaunaka/5/12/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/12/1/) |
| 10.110.4 | [atharvaveda/shaunaka/5/12/4](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/12/4/) |
| 10.110.5 | [atharvaveda/shaunaka/5/12/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/12/5/) |
| 10.110.6 | [atharvaveda/shaunaka/5/12/6](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/12/6/) |
| 10.110.7 | [atharvaveda/shaunaka/5/12/7](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/12/7/) |
| 10.110.9 | [atharvaveda/shaunaka/5/12/9](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/12/9/) |
| 10.110.10 | [atharvaveda/shaunaka/5/12/10](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/12/10/) |
| 10.120.2 | [atharvaveda/shaunaka/20/107/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/107/5/) |
| 10.120.5 | [atharvaveda/shaunaka/5/2/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/2/5/) |
| 10.121.1 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313822) |
| 10.121.2 | [yajurveda/25/13](https://www.xn--j2b3a4c.com/yajurveda/25/13/) |
| 10.121.3 | [yajurveda/23/3](https://www.xn--j2b3a4c.com/yajurveda/23/3/) |
| 10.121.4 | [yajurveda/25/12](https://www.xn--j2b3a4c.com/yajurveda/25/12/) |
| 10.121.8 | [yajurveda/27/26](https://www.xn--j2b3a4c.com/yajurveda/27/26/) |
| 10.126.8 | [rigveda/4/12/6](https://vedicscriptures.github.io/rigveda/4/12/6/) |
| 10.129.1 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313822) |
| 10.129.7 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313822) |
| 10.130.3 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313797) |
| 10.131.2 | [atharvaveda/shaunaka/20/125/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/125/2/) |
| 10.131.3 | [atharvaveda/shaunaka/20/125/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/125/3/) |
| 10.131.4 | [atharvaveda/shaunaka/20/125/4](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/125/4/) |
| 10.131.5 | [atharvaveda/shaunaka/20/125/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/125/5/) |
| 10.133.1 | [atharvaveda/shaunaka/20/95/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/95/2/) |
| 10.133.2 | [atharvaveda/shaunaka/20/95/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/95/3/) |
| 10.137.1 | [atharvaveda/shaunaka/4/13/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/13/1/) |
| 10.140.1 | [yajurveda/12/106](https://www.xn--j2b3a4c.com/yajurveda/12/106/) |
| 10.140.2 | [yajurveda/12/107](https://www.xn--j2b3a4c.com/yajurveda/12/107/) |
| 10.140.4 | [yajurveda/12/109](https://www.xn--j2b3a4c.com/yajurveda/12/109/) |
| 10.140.5 | [yajurveda/12/110](https://www.xn--j2b3a4c.com/yajurveda/12/110/) |
| 10.141.5 | [atharvaveda/shaunaka/3/20/7](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/20/7/) |
| 10.152.3 | [atharvaveda/shaunaka/1/21/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/21/3/) |
| 10.153.1 | [atharvaveda/shaunaka/20/93/4](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/93/4/) |
| 10.153.2 | [atharvaveda/shaunaka/20/93/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/93/5/) |
| 10.153.3 | [atharvaveda/shaunaka/20/93/6](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/93/6/) |
| 10.153.4 | [atharvaveda/shaunaka/20/93/7](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/93/7/) |
| 10.155.4 | [atharvaveda/shaunaka/20/137/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/137/1/) |
| 10.160.1 | [atharvaveda/shaunaka/20/96/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/1/) |
| 10.160.2 | [atharvaveda/shaunaka/20/96/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/2/) |
| 10.160.3 | [atharvaveda/shaunaka/20/96/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/3/) |
| 10.160.4 | [atharvaveda/shaunaka/20/96/4](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/4/) |
| 10.160.5 | [atharvaveda/shaunaka/20/96/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/5/) |
| 10.162.2 | [atharvaveda/shaunaka/20/96/12](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/12/) |
| 10.162.3 | [atharvaveda/shaunaka/20/96/13](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/13/) |
| 10.162.5 | [atharvaveda/shaunaka/20/96/15](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/15/) |
| 10.162.6 | [atharvaveda/shaunaka/20/96/16](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/16/) |
| 10.163.1 | [atharvaveda/shaunaka/2/33/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/33/1/) |
| 10.163.2 | [atharvaveda/shaunaka/20/96/18](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/18/) |
| 10.170.1 | [yajurveda/33/30](https://www.xn--j2b3a4c.com/yajurveda/33/30/) |
| 10.177.3 | [rigveda/1/164/31](https://vedicscriptures.github.io/rigveda/1/164/31/) |
| 10.180.3 | [atharvaveda/shaunaka/7/84/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/84/2/) |
| 10.184.1 | [atharvaveda/shaunaka/5/25/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/25/5/) |
| 10.185.1 | [yajurveda/3/31](https://www.xn--j2b3a4c.com/yajurveda/3/31/) |
| 10.185.2 | [yajurveda/3/32](https://www.xn--j2b3a4c.com/yajurveda/3/32/) |
| 10.187.1 | [atharvaveda/shaunaka/6/34/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/34/1/) |
| 10.187.2 | [atharvaveda/shaunaka/6/34/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/34/3/) |
| 10.187.4 | [atharvaveda/shaunaka/6/34/4](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/34/4/) |
| 10.187.5 | [atharvaveda/shaunaka/6/34/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/34/5/) |
| 10.189.1 | [Bhūmikā](https://sa.wikisource.org/w/index.php?oldid=313821) |
| 10.189.2 | [yajurveda/3/7](https://www.xn--j2b3a4c.com/yajurveda/3/7/) |

</details>

## Additional Hindi sources for mandalas 8 and 10

Of the 1,955 mantras awaiting Hindi when this review began, 39 in mandala 8 and 130 in mandala 10 now have a published Hindi interpretation. The table gives the edition used for each entry. [Open 8.32.30 in the playground](https://vedicscriptures.github.io/?resource=rigveda/8/32/30#playground) · [Read the complete Nāsadīya hymn](https://vedicscriptures.github.io/docs/rigveda/10/129/)

**Nāsadīya hymn.** For 10.129.2–6, the Hindi follows the *Bhāvāntara* column in Madhavrao Sapre’s 1917 Hindi edition of Bal Gangadhar Tilak’s *Gītārahasya*, printed pp. 252–254. The Sanskrit and Hindi appear in adjacent columns. The transcription follows the printed Hindi, joins line breaks and omits footnote markers and verse numbers. Mantras 1 and 7 retain Dayananda’s previously published interpretation. Tilak died in 1920 and Sapre in 1926. This historical Hindi edition is in the public domain. [Edition and scan](https://commons.wikimedia.org/wiki/File:गीतारहस्य_अथवा_कर्मयोगशास्त्र.djvu) · [Sapre’s author record](https://hi.wikisource.org/wiki/लेखक:माधवराव_सप्रे)

**Shared mantras.** Swami Dayananda Saraswati’s *Yajurvedabhāṣya* supplies 50 glosses. Kshemkarandas Trivedi’s *Atharvavedabhāṣya* supplies 86. Two more glosses come from Dayananda’s Rigveda commentary at 6.47.12–13, and one from Pandit Aryamuni at 8.6.45. Each gloss is attributed at the address where its author interpreted the mantra. The comparison used the complete Sanskrit, allowing differences in accents, word division, punctuation and sandhi spelling. Where Sanskrit transcriptions differ, the cited edition identifies the reading used. Hindi word glosses retain the commentator’s interpretation. Terminal source verse numbers and presentation markup are omitted. The historical commentaries are in the public domain. [Atharvaveda editions and page references](https://github.com/vedicscriptures/atharvaveda#source-and-license) · [Rigveda editions](#translation-sources-for-mandalas-610)

Pandit Jvalaprasada Bhargava Sharma’s historical *Brahmabhāṣya* on the Sāmaveda supplies 25 further interpretations. The Hindi follows the first *Bhāṣārtha* after the Sanskrit verse. We transcribed the printed Pūrvārcika, separated words for reading, and omitted the interlinear word numbers and final verse number. Each link opens the printed Hindi. The interpretation of 10.134.1 continues onto the next page, and 10.73.9 begins on the preceding page. The catalogue records the Agra publication of the Sanskrit and Hindi commentary in 1890–91. [British Museum catalogue](https://dsal.uchicago.edu/bibliographic/bmcatalogs/Z7049.I3B81.pdf#page=175) · [Scanned volume](https://archive.org/details/in.ernet.dli.2015.405436)

#### Madhavaprasada Tripathi’s 1891 Hindi commentary

The Tokyo University of Foreign Studies holds a digitized copy of Pandit Madhavaprasada Tripathi’s *Hindī Ṛgvedabhāṣya* (Lakhimpur, 1891). Printed pages 1–106 cover Rigveda 10.1–84. The British Museum catalogue independently identifies the same hymns under shelfmark 14154.e.43. [Title page](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=4) · [Library record](https://doi.org/10.15026/56902) · [British Museum catalogue](https://dsal.uchicago.edu/bibliographic/bmcatalogs/Z7049.I3B81.pdf#page=175)

**Reuse status.** The library record offers the scan for reading and gives no republication licence. The translator’s year of death is unverified, so the Indian copyright term for his Hindi commentary remains unresolved. This edition is indexed here for comparison. [Repository record](https://tufs.repo.nii.ac.jp/records/11397) · [Indian Copyright Act, section 22](https://copyright.gov.in/Copyright_Act_1957/chapter_v.html)

<details>
<summary>Find the printed opening page of each of the 84 suktas and the mantras awaiting Hindi</summary>

[Dataset revision 3fea9f9](https://github.com/vedicscriptures/rigveda/blob/3fea9f99c519c857efcfff5e008eda3e145b417e/mandalas/10.json) has Hindi for 149 of the 868 mantras in this range. The last column lists the other 719 by mantra number within each sukta. Each page link opens the two-page scan containing the sukta heading. The print sometimes groups mantras or refers back to an earlier explanation.

| Sukta in the reader | Printed opening page | Mantras awaiting Hindi at that revision |
| --- | ---: | --- |
| [10.1](https://vedicscriptures.github.io/docs/rigveda/10/1/) | [1](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=7) | 2–7 |
| [10.2](https://vedicscriptures.github.io/docs/rigveda/10/2/) | [2](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=8) | 1–7 |
| [10.3](https://vedicscriptures.github.io/docs/rigveda/10/3/) | [3](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=8) | 1–7 |
| [10.4](https://vedicscriptures.github.io/docs/rigveda/10/4/) | [4](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=9) | 1–7 |
| [10.5](https://vedicscriptures.github.io/docs/rigveda/10/5/) | [5](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=9) | 1–7 |
| [10.6](https://vedicscriptures.github.io/docs/rigveda/10/6/) | [6](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=10) | 1–7 |
| [10.7](https://vedicscriptures.github.io/docs/rigveda/10/7/) | [6](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=10) | 1–7 |
| [10.8](https://vedicscriptures.github.io/docs/rigveda/10/8/) | [7](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=10) | 1–5, 7–9 |
| [10.9](https://vedicscriptures.github.io/docs/rigveda/10/9/) | [8](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=11) | — |
| [10.10](https://vedicscriptures.github.io/docs/rigveda/10/10/) | [9](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=11) | 1–4, 9, 12–14 |
| [10.11](https://vedicscriptures.github.io/docs/rigveda/10/11/) | [11](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=12) | 1–2, 4–5, 7 |
| [10.12](https://vedicscriptures.github.io/docs/rigveda/10/12/) | [12](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=13) | 4 |
| [10.13](https://vedicscriptures.github.io/docs/rigveda/10/13/) | [13](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=13) | 2–5 |
| [10.14](https://vedicscriptures.github.io/docs/rigveda/10/14/) | [14](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=14) | 1–5, 7–8, 10–16 |
| [10.15](https://vedicscriptures.github.io/docs/rigveda/10/15/) | [16](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=15) | 8–12, 14 |
| [10.16](https://vedicscriptures.github.io/docs/rigveda/10/16/) | [18](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=16) | 1–5, 7–11, 13–14 |
| [10.17](https://vedicscriptures.github.io/docs/rigveda/10/17/) | [19](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=16) | 1–2, 4, 7–14 |
| [10.18](https://vedicscriptures.github.io/docs/rigveda/10/18/) | [21](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=17) | 1–3, 5–7, 9–14 |
| [10.19](https://vedicscriptures.github.io/docs/rigveda/10/19/) | [23](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=18) | 1–8 |
| [10.20](https://vedicscriptures.github.io/docs/rigveda/10/20/) | [24](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=19) | 1–10 |
| [10.21](https://vedicscriptures.github.io/docs/rigveda/10/21/) | [25](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=19) | 1–8 |
| [10.22](https://vedicscriptures.github.io/docs/rigveda/10/22/) | [26](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=20) | 1–15 |
| [10.23](https://vedicscriptures.github.io/docs/rigveda/10/23/) | [27](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=20) | 1–2, 6–7 |
| [10.24](https://vedicscriptures.github.io/docs/rigveda/10/24/) | [28](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=21) | 1–6 |
| [10.25](https://vedicscriptures.github.io/docs/rigveda/10/25/) | [29](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=21) | 1–11 |
| [10.26](https://vedicscriptures.github.io/docs/rigveda/10/26/) | [30](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=22) | 1–9 |
| [10.27](https://vedicscriptures.github.io/docs/rigveda/10/27/) | [31](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=22) | 1–24 |
| [10.28](https://vedicscriptures.github.io/docs/rigveda/10/28/) | [34](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=24) | 1–12 |
| [10.29](https://vedicscriptures.github.io/docs/rigveda/10/29/) | [35](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=24) | — |
| [10.30](https://vedicscriptures.github.io/docs/rigveda/10/30/) | [37](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=25) | 1–15 |
| [10.31](https://vedicscriptures.github.io/docs/rigveda/10/31/) | [39](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=26) | 1–11 |
| [10.32](https://vedicscriptures.github.io/docs/rigveda/10/32/) | [40](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=27) | 1–9 |
| [10.33](https://vedicscriptures.github.io/docs/rigveda/10/33/) | [41](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=27) | 1–9 |
| [10.34](https://vedicscriptures.github.io/docs/rigveda/10/34/) | [42](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=28) | 1–14 |
| [10.35](https://vedicscriptures.github.io/docs/rigveda/10/35/) | [44](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=29) | 1–12, 14 |
| [10.36](https://vedicscriptures.github.io/docs/rigveda/10/36/) | [45](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=29) | 1–11, 13–14 |
| [10.37](https://vedicscriptures.github.io/docs/rigveda/10/37/) | [47](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=30) | 2–12 |
| [10.38](https://vedicscriptures.github.io/docs/rigveda/10/38/) | [48](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=31) | 1–5 |
| [10.39](https://vedicscriptures.github.io/docs/rigveda/10/39/) | [49](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=31) | 1–14 |
| [10.40](https://vedicscriptures.github.io/docs/rigveda/10/40/) | [50](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=32) | 1, 3–14 |
| [10.41](https://vedicscriptures.github.io/docs/rigveda/10/41/) | [52](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=33) | 1–3 |
| [10.42](https://vedicscriptures.github.io/docs/rigveda/10/42/) | [53](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=33) | 5, 9 |
| [10.43](https://vedicscriptures.github.io/docs/rigveda/10/43/) | [54](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=34) | 3 |
| [10.44](https://vedicscriptures.github.io/docs/rigveda/10/44/) | [55](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=34) | 4 |
| [10.45](https://vedicscriptures.github.io/docs/rigveda/10/45/) | [57](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=35) | 4, 7–8, 10 |
| [10.46](https://vedicscriptures.github.io/docs/rigveda/10/46/) | [58](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=36) | 1–6, 8–10 |
| [10.47](https://vedicscriptures.github.io/docs/rigveda/10/47/) | [59](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=36) | 1–8 |
| [10.48](https://vedicscriptures.github.io/docs/rigveda/10/48/) | [60](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=37) | 1–11 |
| [10.49](https://vedicscriptures.github.io/docs/rigveda/10/49/) | [62](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=38) | 1–11 |
| [10.50](https://vedicscriptures.github.io/docs/rigveda/10/50/) | [63](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=38) | 2–7 |
| [10.51](https://vedicscriptures.github.io/docs/rigveda/10/51/) | [64](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=39) | 1–9 |
| [10.52](https://vedicscriptures.github.io/docs/rigveda/10/52/) | [65](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=39) | 1–5 |
| [10.53](https://vedicscriptures.github.io/docs/rigveda/10/53/) | [66](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=40) | 1–11 |
| [10.54](https://vedicscriptures.github.io/docs/rigveda/10/54/) | [67](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=40) | 1–6 |
| [10.55](https://vedicscriptures.github.io/docs/rigveda/10/55/) | [68](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=41) | 1–4, 6–8 |
| [10.56](https://vedicscriptures.github.io/docs/rigveda/10/56/) | [69](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=41) | 1–7 |
| [10.57](https://vedicscriptures.github.io/docs/rigveda/10/57/) | [70](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=42) | 1–4 |
| [10.58](https://vedicscriptures.github.io/docs/rigveda/10/58/) | [71](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=42) | 1–12 |
| [10.59](https://vedicscriptures.github.io/docs/rigveda/10/59/) | [71](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=42) | 1–5, 8–10 |
| [10.60](https://vedicscriptures.github.io/docs/rigveda/10/60/) | [72](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=43) | 1–11 |
| [10.61](https://vedicscriptures.github.io/docs/rigveda/10/61/) | [74](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=44) | 1–27 |
| [10.62](https://vedicscriptures.github.io/docs/rigveda/10/62/) | [77](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=45) | 2–11 |
| [10.63](https://vedicscriptures.github.io/docs/rigveda/10/63/) | [79](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=46) | 1–9, 11–17 |
| [10.64](https://vedicscriptures.github.io/docs/rigveda/10/64/) | [81](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=47) | 1–17 |
| [10.65](https://vedicscriptures.github.io/docs/rigveda/10/65/) | [82](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=48) | 1–5, 7–15 |
| [10.66](https://vedicscriptures.github.io/docs/rigveda/10/66/) | [84](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=49) | 1–15 |
| [10.67](https://vedicscriptures.github.io/docs/rigveda/10/67/) | [86](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=50) | 11 |
| [10.68](https://vedicscriptures.github.io/docs/rigveda/10/68/) | [87](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=50) | 2–4 |
| [10.69](https://vedicscriptures.github.io/docs/rigveda/10/69/) | [89](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=51) | 1–12 |
| [10.70](https://vedicscriptures.github.io/docs/rigveda/10/70/) | [91](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=52) | 1–11 |
| [10.71](https://vedicscriptures.github.io/docs/rigveda/10/71/) | [92](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=53) | 1–3, 6–11 |
| [10.72](https://vedicscriptures.github.io/docs/rigveda/10/72/) | [94](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=54) | 1–9 |
| [10.73](https://vedicscriptures.github.io/docs/rigveda/10/73/) | [94](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=54) | 2–8, 10–11 |
| [10.74](https://vedicscriptures.github.io/docs/rigveda/10/74/) | [96](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=55) | 1–6 |
| [10.75](https://vedicscriptures.github.io/docs/rigveda/10/75/) | [97](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=55) | 1–9 |
| [10.76](https://vedicscriptures.github.io/docs/rigveda/10/76/) | [98](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=56) | 1–8 |
| [10.77](https://vedicscriptures.github.io/docs/rigveda/10/77/) | [99](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=56) | 1–8 |
| [10.78](https://vedicscriptures.github.io/docs/rigveda/10/78/) | [100](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=57) | 1–8 |
| [10.79](https://vedicscriptures.github.io/docs/rigveda/10/79/) | [101](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=57) | 1–7 |
| [10.80](https://vedicscriptures.github.io/docs/rigveda/10/80/) | [102](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=58) | 1–7 |
| [10.81](https://vedicscriptures.github.io/docs/rigveda/10/81/) | [103](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=58) | 6 |
| [10.82](https://vedicscriptures.github.io/docs/rigveda/10/82/) | [103](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=58) | 1, 5 |
| [10.83](https://vedicscriptures.github.io/docs/rigveda/10/83/) | [104](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=59) | 1–2, 4–7 |
| [10.84](https://vedicscriptures.github.io/docs/rigveda/10/84/) | [105](https://tufs.repo.nii.ac.jp/record/11397/files/56902.pdf#page=59) | 1, 3–4, 6–7 |

</details>

Jayadeva Sharma’s later Rigveda volumes cover mandalas 8 and 10. The title page of the fifth volume gives 1935 as the year of its first printing. Sharma died in 1961. That volume has a different publication history from his 1926 Sāmaveda commentary, catalogued by the India Office Library under San. B. 896. [India Office catalogue, p. 54 of the scan](https://www.ebharatisampat.in/pdfs/1749444397.pdf#page=54) · [Biographical record](https://aryasamaj.site/haryana-ke-abhiyutthan-mein-arya-vibhutiyon-ka-yogdan/) · [Digitized editions](https://archive.org/details/rigveda-yajurveda-samveda-atharvaveda-hindi-by-pandit-jaydev-sharma-collection)

| Rigveda mantra | Hindi commentator | Source passage |
| --- | --- | --- |
| 8.32.30 | Aryamuni | [Rigveda 8.6.45](https://www.xn--j2b3a4c.com/rigveda/8/6/45) |
| 8.33.8 | Trivedi | [Atharvaveda 20.57.12](https://www.xn--j2b3a4c.com/atharvaveda/20/57/0/12) |
| 8.33.9 | Trivedi | [Atharvaveda 20.53.3](https://www.xn--j2b3a4c.com/atharvaveda/20/53/0/3) |
| 8.34.1 | Jvalaprasada | [Sāmaveda, Pūrvārcika 348](https://archive.org/details/in.ernet.dli.2015.405436/page/n248/mode/1up) |
| 8.50.2 | Trivedi | [Atharvaveda 20.51.4](https://www.xn--j2b3a4c.com/atharvaveda/20/51/0/4) |
| 8.52.9 | Trivedi | [Atharvaveda 20.119.1](https://www.xn--j2b3a4c.com/atharvaveda/20/119/0/1) |
| 8.53.5 | Jvalaprasada | [Sāmaveda, Pūrvārcika 282](https://archive.org/details/in.ernet.dli.2015.405436/page/n205/mode/1up) |
| 8.69.10 | Trivedi | [Atharvaveda 20.92.7](https://www.xn--j2b3a4c.com/atharvaveda/20/92/0/7) |
| 8.69.13 | Trivedi | [Atharvaveda 20.92.10](https://www.xn--j2b3a4c.com/atharvaveda/20/92/0/10) |
| 8.69.16 | Trivedi | [Atharvaveda 20.92.13](https://www.xn--j2b3a4c.com/atharvaveda/20/92/0/13) |
| 8.69.17 | Trivedi | [Atharvaveda 20.92.14](https://www.xn--j2b3a4c.com/atharvaveda/20/92/0/14) |
| 8.76.12 | Trivedi | [Atharvaveda 20.42.1](https://www.xn--j2b3a4c.com/atharvaveda/20/42/0/1) |
| 8.82.7 | Jvalaprasada | [Sāmaveda, Pūrvārcika 162](https://archive.org/details/in.ernet.dli.2015.405436/page/n139/mode/1up) |
| 8.83.1 | Jvalaprasada | [Sāmaveda, Pūrvārcika 138](https://archive.org/details/in.ernet.dli.2015.405436/page/n127/mode/1up) |
| 8.90.2 | Trivedi | [Atharvaveda 20.104.4](https://www.xn--j2b3a4c.com/atharvaveda/20/104/0/4) |
| 8.92.1 | Jvalaprasada | [Sāmaveda, Pūrvārcika 155](https://archive.org/details/in.ernet.dli.2015.405436/page/n136/mode/1up) |
| 8.92.7 | Jvalaprasada | [Sāmaveda, Pūrvārcika 170](https://archive.org/details/in.ernet.dli.2015.405436/page/n143/mode/1up) |
| 8.92.19 | Trivedi | [Atharvaveda 20.110.1](https://www.xn--j2b3a4c.com/atharvaveda/20/110/0/1) |
| 8.92.22 | Jvalaprasada | [Sāmaveda, Pūrvārcika 197](https://archive.org/details/in.ernet.dli.2015.405436/page/n157/mode/1up) |
| 8.92.29 | Trivedi | [Atharvaveda 20.60.2](https://www.xn--j2b3a4c.com/atharvaveda/20/60/0/2) |
| 8.93.6 | Trivedi | [Atharvaveda 20.112.3](https://www.xn--j2b3a4c.com/atharvaveda/20/112/0/3) |
| 8.93.9 | Trivedi | [Atharvaveda 20.137.14](https://www.xn--j2b3a4c.com/atharvaveda/20/137/0/14) |
| 8.93.13 | Jvalaprasada | [Sāmaveda, Pūrvārcika 595](https://archive.org/details/in.ernet.dli.2015.405436/page/n394/mode/1up) |
| 8.93.28 | Jvalaprasada | [Sāmaveda, Pūrvārcika 173](https://archive.org/details/in.ernet.dli.2015.405436/page/n145/mode/1up) |
| 8.93.31 | Jvalaprasada | [Sāmaveda, Pūrvārcika 150](https://archive.org/details/in.ernet.dli.2015.405436/page/n133/mode/1up) |
| 8.93.34 | Jvalaprasada | [Sāmaveda, Pūrvārcika 199](https://archive.org/details/in.ernet.dli.2015.405436/page/n158/mode/1up) |
| 8.94.1 | Jvalaprasada | [Sāmaveda, Pūrvārcika 149](https://archive.org/details/in.ernet.dli.2015.405436/page/n133/mode/1up) |
| 8.94.4 | Jvalaprasada | [Sāmaveda, Pūrvārcika 174](https://archive.org/details/in.ernet.dli.2015.405436/page/n145/mode/1up) |
| 8.95.4 | Jvalaprasada | [Sāmaveda, Pūrvārcika 346](https://archive.org/details/in.ernet.dli.2015.405436/page/n247/mode/1up) |
| 8.96.7 | Jvalaprasada | [Sāmaveda, Pūrvārcika 324](https://archive.org/details/in.ernet.dli.2015.405436/page/n232/mode/1up) |
| 8.96.16 | Trivedi | [Atharvaveda 20.137.10](https://www.xn--j2b3a4c.com/atharvaveda/20/137/0/10) |
| 8.97.4 | Jvalaprasada | [Sāmaveda, Pūrvārcika 264](https://archive.org/details/in.ernet.dli.2015.405436/page/n194/mode/1up) |
| 8.98.3 | Trivedi | [Atharvaveda 20.62.7](https://www.xn--j2b3a4c.com/atharvaveda/20/62/0/7) |
| 8.101.1 | Dayananda | [Yajurveda 33.87](https://www.xn--j2b3a4c.com/yajurveda/33/87) |
| 8.101.11 | Trivedi | [Atharvaveda 20.58.3](https://www.xn--j2b3a4c.com/atharvaveda/20/58/0/3) |
| 8.102.4 | Jvalaprasada | [Sāmaveda, Pūrvārcika 18](https://archive.org/details/in.ernet.dli.2015.405436/page/n32/mode/1up) |
| 8.102.7 | Jvalaprasada | [Sāmaveda, Pūrvārcika 21](https://archive.org/details/in.ernet.dli.2015.405436/page/n35/mode/1up) |
| 8.102.13 | Jvalaprasada | [Sāmaveda, Pūrvārcika 13](https://archive.org/details/in.ernet.dli.2015.405436/page/n27/mode/1up) |
| 8.103.8 | Jvalaprasada | [Sāmaveda, Pūrvārcika 107](https://archive.org/details/in.ernet.dli.2015.405436/page/n111/mode/1up) |
| 10.1.1 | Dayananda | [Yajurveda 12.13](https://www.xn--j2b3a4c.com/yajurveda/12/13) |
| 10.8.6 | Dayananda | [Yajurveda 15.23](https://www.xn--j2b3a4c.com/yajurveda/15/23) |
| 10.9.6 | Trivedi | [Atharvaveda 1.6.2](https://www.xn--j2b3a4c.com/atharvaveda/1/6/0/2) |
| 10.10.7 | Trivedi | [Atharvaveda 18.1.8](https://www.xn--j2b3a4c.com/atharvaveda/18/1/0/8) |
| 10.10.10 | Trivedi | [Atharvaveda 18.1.11](https://www.xn--j2b3a4c.com/atharvaveda/18/1/0/11) |
| 10.10.11 | Trivedi | [Atharvaveda 18.1.12](https://www.xn--j2b3a4c.com/atharvaveda/18/1/0/12) |
| 10.11.3 | Trivedi | [Atharvaveda 18.1.20](https://www.xn--j2b3a4c.com/atharvaveda/18/1/0/20) |
| 10.12.1 | Trivedi | [Atharvaveda 18.1.29](https://www.xn--j2b3a4c.com/atharvaveda/18/1/0/29) |
| 10.12.3 | Trivedi | [Atharvaveda 18.1.32](https://www.xn--j2b3a4c.com/atharvaveda/18/1/0/32) |
| 10.12.5 | Trivedi | [Atharvaveda 18.1.33](https://www.xn--j2b3a4c.com/atharvaveda/18/1/0/33) |
| 10.12.6 | Trivedi | [Atharvaveda 18.1.34](https://www.xn--j2b3a4c.com/atharvaveda/18/1/0/34) |
| 10.12.8 | Trivedi | [Atharvaveda 18.1.36](https://www.xn--j2b3a4c.com/atharvaveda/18/1/0/36) |
| 10.15.1 | Dayananda | [Yajurveda 19.49](https://www.xn--j2b3a4c.com/yajurveda/19/49) |
| 10.15.3 | Trivedi | [Atharvaveda 18.1.45](https://www.xn--j2b3a4c.com/atharvaveda/18/1/0/45) |
| 10.15.4 | Dayananda | [Yajurveda 19.55](https://www.xn--j2b3a4c.com/yajurveda/19/55) |
| 10.15.5 | Dayananda | [Yajurveda 19.57](https://www.xn--j2b3a4c.com/yajurveda/19/57) |
| 10.15.6 | Dayananda | [Yajurveda 19.62](https://www.xn--j2b3a4c.com/yajurveda/19/62) |
| 10.15.7 | Trivedi | [Atharvaveda 18.3.43](https://www.xn--j2b3a4c.com/atharvaveda/18/3/0/43) |
| 10.15.13 | Dayananda | [Yajurveda 19.67](https://www.xn--j2b3a4c.com/yajurveda/19/67) |
| 10.16.12 | Dayananda | [Yajurveda 19.70](https://www.xn--j2b3a4c.com/yajurveda/19/70) |
| 10.17.5 | Trivedi | [Atharvaveda 7.9.2](https://www.xn--j2b3a4c.com/atharvaveda/7/9/0/2) |
| 10.18.4 | Dayananda | [Yajurveda 35.15](https://www.xn--j2b3a4c.com/yajurveda/35/15) |
| 10.23.4 | Trivedi | [Atharvaveda 20.73.5](https://www.xn--j2b3a4c.com/atharvaveda/20/73/0/5) |
| 10.29.1 | Trivedi | [Atharvaveda 20.76.1](https://www.xn--j2b3a4c.com/atharvaveda/20/76/0/1) |
| 10.29.3 | Trivedi | [Atharvaveda 20.76.3](https://www.xn--j2b3a4c.com/atharvaveda/20/76/0/3) |
| 10.29.6 | Trivedi | [Atharvaveda 20.76.6](https://www.xn--j2b3a4c.com/atharvaveda/20/76/0/6) |
| 10.29.8 | Trivedi | [Atharvaveda 20.76.8](https://www.xn--j2b3a4c.com/atharvaveda/20/76/0/8) |
| 10.35.13 | Dayananda | [Yajurveda 18.31](https://www.xn--j2b3a4c.com/yajurveda/18/31) |
| 10.42.8 | Trivedi | [Atharvaveda 20.89.8](https://www.xn--j2b3a4c.com/atharvaveda/20/89/0/8) |
| 10.42.11 | Trivedi | [Atharvaveda 20.94.11](https://www.xn--j2b3a4c.com/atharvaveda/20/94/0/11) |
| 10.43.1 | Trivedi | [Atharvaveda 20.17.1](https://www.xn--j2b3a4c.com/atharvaveda/20/17/0/1) |
| 10.43.2 | Trivedi | [Atharvaveda 20.17.2](https://www.xn--j2b3a4c.com/atharvaveda/20/17/0/2) |
| 10.43.4 | Trivedi | [Atharvaveda 20.17.4](https://www.xn--j2b3a4c.com/atharvaveda/20/17/0/4) |
| 10.43.7 | Trivedi | [Atharvaveda 20.17.7](https://www.xn--j2b3a4c.com/atharvaveda/20/17/0/7) |
| 10.43.8 | Trivedi | [Atharvaveda 20.17.8](https://www.xn--j2b3a4c.com/atharvaveda/20/17/0/8) |
| 10.43.9 | Trivedi | [Atharvaveda 20.17.9](https://www.xn--j2b3a4c.com/atharvaveda/20/17/0/9) |
| 10.43.11 | Trivedi | [Atharvaveda 20.94.11](https://www.xn--j2b3a4c.com/atharvaveda/20/94/0/11) |
| 10.44.2 | Trivedi | [Atharvaveda 20.94.2](https://www.xn--j2b3a4c.com/atharvaveda/20/94/0/2) |
| 10.44.6 | Trivedi | [Atharvaveda 20.94.6](https://www.xn--j2b3a4c.com/atharvaveda/20/94/0/6) |
| 10.44.7 | Trivedi | [Atharvaveda 20.94.7](https://www.xn--j2b3a4c.com/atharvaveda/20/94/0/7) |
| 10.44.9 | Trivedi | [Atharvaveda 20.94.9](https://www.xn--j2b3a4c.com/atharvaveda/20/94/0/9) |
| 10.44.11 | Trivedi | [Atharvaveda 20.94.11](https://www.xn--j2b3a4c.com/atharvaveda/20/94/0/11) |
| 10.45.5 | Dayananda | [Yajurveda 12.22](https://www.xn--j2b3a4c.com/yajurveda/12/22) |
| 10.45.6 | Dayananda | [Yajurveda 12.23](https://www.xn--j2b3a4c.com/yajurveda/12/23) |
| 10.45.12 | Dayananda | [Yajurveda 12.29](https://www.xn--j2b3a4c.com/yajurveda/12/29) |
| 10.46.7 | Dayananda | [Yajurveda 33.1](https://www.xn--j2b3a4c.com/yajurveda/33/1) |
| 10.50.1 | Dayananda | [Yajurveda 33.23](https://www.xn--j2b3a4c.com/yajurveda/33/23) |
| 10.55.5 | Jvalaprasada | [Sāmaveda, Pūrvārcika 325](https://archive.org/details/in.ernet.dli.2015.405436/page/n233/mode/1up) |
| 10.57.5 | Dayananda | [Yajurveda 3.55](https://www.xn--j2b3a4c.com/yajurveda/3/55) |
| 10.67.4 | Trivedi | [Atharvaveda 20.91.4](https://www.xn--j2b3a4c.com/atharvaveda/20/91/0/4) |
| 10.67.6 | Trivedi | [Atharvaveda 20.91.6](https://www.xn--j2b3a4c.com/atharvaveda/20/91/0/6) |
| 10.68.5 | Trivedi | [Atharvaveda 20.16.5](https://www.xn--j2b3a4c.com/atharvaveda/20/16/0/5) |
| 10.68.7 | Trivedi | [Atharvaveda 20.16.7](https://www.xn--j2b3a4c.com/atharvaveda/20/16/0/7) |
| 10.73.9 | Jvalaprasada | [Sāmaveda, Pūrvārcika 331](https://archive.org/details/in.ernet.dli.2015.405436/page/n237/mode/1up) |
| 10.81.5 | Dayananda | [Yajurveda 17.21](https://www.xn--j2b3a4c.com/yajurveda/17/21) |
| 10.82.2 | Dayananda | [Yajurveda 17.26](https://www.xn--j2b3a4c.com/yajurveda/17/26) |
| 10.82.3 | Dayananda | [Yajurveda 17.27](https://www.xn--j2b3a4c.com/yajurveda/17/27) |
| 10.82.4 | Dayananda | [Yajurveda 17.28](https://www.xn--j2b3a4c.com/yajurveda/17/28) |
| 10.85.4 | Trivedi | [Atharvaveda 14.1.5](https://www.xn--j2b3a4c.com/atharvaveda/14/1/0/5) |
| 10.85.41 | Trivedi | [Atharvaveda 14.2.4](https://www.xn--j2b3a4c.com/atharvaveda/14/2/0/4) |
| 10.86.4 | Trivedi | [Atharvaveda 20.126.4](https://www.xn--j2b3a4c.com/atharvaveda/20/126/0/4) |
| 10.86.7 | Trivedi | [Atharvaveda 20.126.7](https://www.xn--j2b3a4c.com/atharvaveda/20/126/0/7) |
| 10.86.10 | Trivedi | [Atharvaveda 20.126.10](https://www.xn--j2b3a4c.com/atharvaveda/20/126/0/10) |
| 10.86.12 | Trivedi | [Atharvaveda 20.126.12](https://www.xn--j2b3a4c.com/atharvaveda/20/126/0/12) |
| 10.86.14 | Trivedi | [Atharvaveda 20.126.14](https://www.xn--j2b3a4c.com/atharvaveda/20/126/0/14) |
| 10.86.22 | Trivedi | [Atharvaveda 20.126.22](https://www.xn--j2b3a4c.com/atharvaveda/20/126/0/22) |
| 10.87.22 | Dayananda | [Yajurveda 11.26](https://www.xn--j2b3a4c.com/yajurveda/11/26) |
| 10.91.15 | Dayananda | [Yajurveda 20.79](https://www.xn--j2b3a4c.com/yajurveda/20/79) |
| 10.96.2 | Trivedi | [Atharvaveda 20.30.2](https://www.xn--j2b3a4c.com/atharvaveda/20/30/0/2) |
| 10.96.7 | Trivedi | [Atharvaveda 20.31.2](https://www.xn--j2b3a4c.com/atharvaveda/20/31/0/2) |
| 10.96.9 | Trivedi | [Atharvaveda 20.31.4](https://www.xn--j2b3a4c.com/atharvaveda/20/31/0/4) |
| 10.96.10 | Trivedi | [Atharvaveda 20.31.5](https://www.xn--j2b3a4c.com/atharvaveda/20/31/0/5) |
| 10.96.13 | Trivedi | [Atharvaveda 20.32.3](https://www.xn--j2b3a4c.com/atharvaveda/20/32/0/3) |
| 10.97.1 | Dayananda | [Yajurveda 12.75](https://www.xn--j2b3a4c.com/yajurveda/12/75) |
| 10.97.2 | Dayananda | [Yajurveda 12.76](https://www.xn--j2b3a4c.com/yajurveda/12/76) |
| 10.97.3 | Dayananda | [Yajurveda 12.77](https://www.xn--j2b3a4c.com/yajurveda/12/77) |
| 10.97.6 | Dayananda | [Yajurveda 12.80](https://www.xn--j2b3a4c.com/yajurveda/12/80) |
| 10.97.14 | Dayananda | [Yajurveda 12.88](https://www.xn--j2b3a4c.com/yajurveda/12/88) |
| 10.97.15 | Dayananda | [Yajurveda 12.89](https://www.xn--j2b3a4c.com/yajurveda/12/89) |
| 10.97.19 | Dayananda | [Yajurveda 12.93](https://www.xn--j2b3a4c.com/yajurveda/12/93) |
| 10.97.21 | Dayananda | [Yajurveda 12.94](https://www.xn--j2b3a4c.com/yajurveda/12/94) |
| 10.97.23 | Dayananda | [Yajurveda 12.101](https://www.xn--j2b3a4c.com/yajurveda/12/101) |
| 10.103.1 | Dayananda | [Yajurveda 17.33](https://www.xn--j2b3a4c.com/yajurveda/17/33) |
| 10.103.5 | Dayananda | [Yajurveda 17.37](https://www.xn--j2b3a4c.com/yajurveda/17/37) |
| 10.103.8 | Dayananda | [Yajurveda 17.40](https://www.xn--j2b3a4c.com/yajurveda/17/40) |
| 10.103.11 | Dayananda | [Yajurveda 17.43](https://www.xn--j2b3a4c.com/yajurveda/17/43) |
| 10.103.13 | Dayananda | [Yajurveda 17.46](https://www.xn--j2b3a4c.com/yajurveda/17/46) |
| 10.104.4 | Trivedi | [Atharvaveda 20.33.3](https://www.xn--j2b3a4c.com/atharvaveda/20/33/0/3) |
| 10.109.2 | Trivedi | [Atharvaveda 5.17.2](https://www.xn--j2b3a4c.com/atharvaveda/5/17/0/2) |
| 10.110.2 | Dayananda | [Yajurveda 29.26](https://www.xn--j2b3a4c.com/yajurveda/29/26) |
| 10.110.3 | Dayananda | [Yajurveda 29.28](https://www.xn--j2b3a4c.com/yajurveda/29/28) |
| 10.110.11 | Dayananda | [Yajurveda 29.36](https://www.xn--j2b3a4c.com/yajurveda/29/36) |
| 10.120.1 | Dayananda | [Yajurveda 33.80](https://www.xn--j2b3a4c.com/yajurveda/33/80) |
| 10.123.6 | Trivedi | [Atharvaveda 18.3.66](https://www.xn--j2b3a4c.com/atharvaveda/18/3/0/66) |
| 10.125.1 | Trivedi | [Atharvaveda 4.30.1](https://www.xn--j2b3a4c.com/atharvaveda/4/30/0/1) |
| 10.125.6 | Trivedi | [Atharvaveda 4.30.5](https://www.xn--j2b3a4c.com/atharvaveda/4/30/0/5) |
| 10.128.1 | Trivedi | [Atharvaveda 5.3.1](https://www.xn--j2b3a4c.com/atharvaveda/5/3/0/1) |
| 10.128.9 | Dayananda | [Yajurveda 34.46](https://www.xn--j2b3a4c.com/yajurveda/34/46) |
| 10.129.2 | Sapre | [Gītārahasya, p. 252](https://hi.wikisource.org/w/index.php?oldid=414568) |
| 10.129.3 | Sapre | [Gītārahasya, p. 253](https://hi.wikisource.org/w/index.php?oldid=414700) |
| 10.129.4 | Sapre | [Gītārahasya, p. 253](https://hi.wikisource.org/w/index.php?oldid=414700) |
| 10.129.5 | Sapre | [Gītārahasya, p. 254](https://hi.wikisource.org/w/index.php?oldid=414715) |
| 10.129.6 | Sapre | [Gītārahasya, p. 254](https://hi.wikisource.org/w/index.php?oldid=414715) |
| 10.130.7 | Dayananda | [Yajurveda 34.49](https://www.xn--j2b3a4c.com/yajurveda/34/49) |
| 10.131.6 | Dayananda | [Rigveda 6.47.12](https://www.xn--j2b3a4c.com/rigveda/6/47/12) |
| 10.131.7 | Dayananda | [Rigveda 6.47.13](https://www.xn--j2b3a4c.com/rigveda/6/47/13) |
| 10.133.3 | Trivedi | [Atharvaveda 20.95.4](https://www.xn--j2b3a4c.com/atharvaveda/20/95/0/4) |
| 10.134.1 | Jvalaprasada | [Sāmaveda, Pūrvārcika 379](https://archive.org/details/in.ernet.dli.2015.405436/page/n266/mode/1up) |
| 10.139.1 | Dayananda | [Yajurveda 17.58](https://www.xn--j2b3a4c.com/yajurveda/17/58) |
| 10.140.3 | Dayananda | [Yajurveda 12.108](https://www.xn--j2b3a4c.com/yajurveda/12/108) |
| 10.140.6 | Dayananda | [Yajurveda 12.111](https://www.xn--j2b3a4c.com/yajurveda/12/111) |
| 10.152.4 | Dayananda | [Yajurveda 18.70](https://www.xn--j2b3a4c.com/yajurveda/18/70) |
| 10.153.5 | Trivedi | [Atharvaveda 20.93.8](https://www.xn--j2b3a4c.com/atharvaveda/20/93/0/8) |
| 10.154.1 | Trivedi | [Atharvaveda 18.2.14](https://www.xn--j2b3a4c.com/atharvaveda/18/2/0/14) |
| 10.154.2 | Trivedi | [Atharvaveda 18.2.16](https://www.xn--j2b3a4c.com/atharvaveda/18/2/0/16) |
| 10.154.3 | Trivedi | [Atharvaveda 18.2.17](https://www.xn--j2b3a4c.com/atharvaveda/18/2/0/17) |
| 10.154.5 | Trivedi | [Atharvaveda 18.2.18](https://www.xn--j2b3a4c.com/atharvaveda/18/2/0/18) |
| 10.155.5 | Dayananda | [Yajurveda 35.18](https://www.xn--j2b3a4c.com/yajurveda/35/18) |
| 10.161.2 | Trivedi | [Atharvaveda 3.11.2](https://www.xn--j2b3a4c.com/atharvaveda/3/11/0/2) |
| 10.162.1 | Trivedi | [Atharvaveda 20.96.11](https://www.xn--j2b3a4c.com/atharvaveda/20/96/0/11) |
| 10.162.4 | Trivedi | [Atharvaveda 20.96.14](https://www.xn--j2b3a4c.com/atharvaveda/20/96/0/14) |
| 10.165.1 | Trivedi | [Atharvaveda 6.27.1](https://www.xn--j2b3a4c.com/atharvaveda/6/27/0/1) |
| 10.172.1 | Jvalaprasada | [Sāmaveda, Pūrvārcika 443](https://archive.org/details/in.ernet.dli.2015.405436/page/n303/mode/1up) |
| 10.173.5 | Trivedi | [Atharvaveda 6.88.2](https://www.xn--j2b3a4c.com/atharvaveda/6/88/0/2) |
| 10.179.2 | Trivedi | [Atharvaveda 7.72.2](https://www.xn--j2b3a4c.com/atharvaveda/7/72/0/2) |
| 10.180.2 | Dayananda | [Yajurveda 18.71](https://www.xn--j2b3a4c.com/yajurveda/18/71) |
| 10.181.1 | Jvalaprasada | [Sāmaveda, Pūrvārcika 599](https://archive.org/details/in.ernet.dli.2015.405436/page/n396/mode/1up) |
| 10.189.3 | Dayananda | [Yajurveda 3.8](https://www.xn--j2b3a4c.com/yajurveda/3/8) |
| 10.191.1 | Trivedi | [Atharvaveda 6.63.4](https://www.xn--j2b3a4c.com/atharvaveda/6/63/0/4) |
| 10.191.4 | Trivedi | [Atharvaveda 6.64.3](https://www.xn--j2b3a4c.com/atharvaveda/6/64/0/3) |

## Regenerating IAST

The `iast` field gives the Roman reading of each numbered Sanskrit passage. After importing Sanskrit, run `python scripts/update_iast.py ../rigveda` from a sibling website checkout with `indic-transliteration==2.3.110` installed. Add `--check` to verify every field against its source. [Generator and conventions](https://github.com/vedicscriptures/vedicscriptures.github.io#languages-and-translation-editions)
