<a href="https://vedicscriptures.github.io/docs/rigveda/"><img align="right" width="250" src="https://vedicscriptures.github.io/assets/images/covers/rigveda.webp" alt="The sacrificial fire at dawn"></a>

# Rigveda API

The [Rigveda API](https://vedicscriptures.github.io/rigveda/) serves the Ṛgveda Saṃhitā in accented Devanagari. This edition contains 10 mandalas, 1,028 suktas and 10,552 numbered mantras. All 10,552 mantras include English. Hindi is available for 8,766 mantras. See the [coverage and sources for mandalas 6–10](#translation-sources-for-mandalas-610) for the remaining gaps.

[Reader & API reference](https://vedicscriptures.github.io/docs/rigveda/) · [JSON index](https://vedicscriptures.github.io/rigveda/) · [Playground](https://vedicscriptures.github.io/?resource=rigveda/1/1/1#playground) · [Kaggle download](https://www.kaggle.com/datasets/ptprashanttripathi/rigveda-api-database)

**Read the opening mantra to Agni**

```sh
curl -fsSL https://vedicscriptures.github.io/rigveda/1/1/1/
```

The canonical JSON lives under `data/<mandala>/`. The mandala and its suktas have their own metadata files. Each mantra has a separate file at `data/<mandala>/<sukta>/<mantra>/index.json`. The [website build](https://github.com/vedicscriptures/vedicscriptures.github.io) reads these files to publish the following endpoints.

The `reference` identifies Rigveda and gives the mandala, sukta and mantra numbers applicable to the record.

| GET endpoint                                                        | Response                                                  |
| ------------------------------------------------------------------- | --------------------------------------------------------- |
| [/rigveda/](https://vedicscriptures.github.io/rigveda/)             | Edition totals and mandala index                          |
| [/rigveda/1/](https://vedicscriptures.github.io/rigveda/1/)         | Mandala 1 and its sukta index                             |
| [/rigveda/1/1/](https://vedicscriptures.github.io/rigveda/1/1/)     | All nine mantras of the first sukta                       |
| [/rigveda/1/1/1/](https://vedicscriptures.github.io/rigveda/1/1/1/) | The opening mantra with Sanskrit, IAST, Hindi and English |

## Source and license

The Sanskrit text follows the accented _Ṛgveda Saṃhitā_. [Dataset license](LICENSE) · [Transcription notice](NOTICE.md)

The import replaces the prefixed line identifiers with numeric mandala, sukta and mantra fields. It preserves the wording, accents, punctuation and line breaks within each mantra. Numbering follows this edition, including all 103 suktas of mandala 8. Each mandala file identifies its specific source revision and license.

Maintainers can refresh this dataset using a sibling checkout of the private `scaraper` repository. From this dataset checkout, run `python3 ../scaraper/scripts/import_rigveda.py`. The importer retains IAST and translations when the Sanskrit matches and asks for review if a translated mantra changes. Website builds use the checked-in JSON.

## Translation pages for mandala 1

Each mantra in the first mandala contains `translations.hi` and `translations.en`. The same two fields appear in the individual mantra and in its parent sukta. Open [1.1.1 in the playground](https://vedicscriptures.github.io/?resource=rigveda/1/1/1#playground) or read the [final sukta](https://vedicscriptures.github.io/docs/rigveda/1/191/).

**Hindi.** Swami Dayananda Saraswati, _Ṛgvedabhāṣyam_. The Hindi follows the _padārthānvayabhāṣā_, including the parenthesized Sanskrit words and alternative interpretations. The glosses at 1.1.2 and 1.1.3 follow printed pp. 3 and 5. Editorial footnotes are omitted.

**English.** Ralph T. H. Griffith, _The Hymns of the Rigveda_, vol. I, second edition (1896), Book I and Appendix I. The reading at 1.3.10 follows the first edition (1889), p. 6.

**Numbering and translation choices.** In 1.65–70 the editions group adjacent short stanzas. The API retains each Sanskrit address. The thirty pairs share Dayananda’s Hindi gloss, and their English follows the corresponding lines in Griffith. At 1.65.1–2 his English interweaves the two stanzas, so each record includes the complete couplet. The eleventh mantra of 1.70 stands on its own. At 1.108.10 Dayananda refers to the preceding verse, so the project supplies a Hindi rendering with the order of the three regions as printed in 1.108.10. Griffith gives 1.126.6–7 and 1.179.3–4 in Latin. The project translated those four stanzas into English from his appendix.

| Sukta                                                   | Mantras | Hindi edition (pages from cover) | English edition (pages from cover) |
| ------------------------------------------------------- | ------: | -------------------------------- | ---------------------------------- |
| [1](https://vedicscriptures.github.io/rigveda/1/1/)     |       9 | 34–40                            | 20–21                              |
| [2](https://vedicscriptures.github.io/rigveda/1/2/)     |       9 | 41–43                            | 21–22                              |
| [3](https://vedicscriptures.github.io/rigveda/1/3/)     |      12 | 44–49                            | 22–23, first edition 33–36         |
| [4](https://vedicscriptures.github.io/rigveda/1/4/)     |      10 | 50–53                            | 23                                 |
| [5](https://vedicscriptures.github.io/rigveda/1/5/)     |      10 | 54–60                            | 24                                 |
| [6](https://vedicscriptures.github.io/rigveda/1/6/)     |      10 | 60–66                            | 24–26                              |
| [7](https://vedicscriptures.github.io/rigveda/1/7/)     |      10 | 67–71                            | 26–27                              |
| [8](https://vedicscriptures.github.io/rigveda/1/8/)     |      10 | 71–75                            | 27–29                              |
| [9](https://vedicscriptures.github.io/rigveda/1/9/)     |      10 | 76–80                            | 29                                 |
| [10](https://vedicscriptures.github.io/rigveda/1/10/)   |      12 | 81–85                            | 30–31                              |
| [11](https://vedicscriptures.github.io/rigveda/1/11/)   |       8 | 86–89                            | 31–33                              |
| [12](https://vedicscriptures.github.io/rigveda/1/12/)   |      12 | 90–96                            | 33–34                              |
| [13](https://vedicscriptures.github.io/rigveda/1/13/)   |      12 | 97–101                           | 34–36                              |
| [14](https://vedicscriptures.github.io/rigveda/1/14/)   |      12 | 102–107                          | 36–37                              |
| [15](https://vedicscriptures.github.io/rigveda/1/15/)   |      12 | 107–111                          | 37–39                              |
| [16](https://vedicscriptures.github.io/rigveda/1/16/)   |       9 | 112–115                          | 39                                 |
| [17](https://vedicscriptures.github.io/rigveda/1/17/)   |       9 | 115–118                          | 40                                 |
| [18](https://vedicscriptures.github.io/rigveda/1/18/)   |       9 | 119–124                          | 40–41                              |
| [19](https://vedicscriptures.github.io/rigveda/1/19/)   |       9 | 124–127                          | 42                                 |
| [20](https://vedicscriptures.github.io/rigveda/1/20/)   |       8 | 128–132                          | 42–43                              |
| [21](https://vedicscriptures.github.io/rigveda/1/21/)   |       6 | 133–135                          | 43–44                              |
| [22](https://vedicscriptures.github.io/rigveda/1/22/)   |      21 | 135–143                          | 44–46                              |
| [23](https://vedicscriptures.github.io/rigveda/1/23/)   |      24 | 144–152                          | 47–49                              |
| [24](https://vedicscriptures.github.io/rigveda/1/24/)   |      15 | 153–163                          | 49–51                              |
| [25](https://vedicscriptures.github.io/rigveda/1/25/)   |      21 | 163–169                          | 51–53                              |
| [26](https://vedicscriptures.github.io/rigveda/1/26/)   |      10 | 169–172                          | 53                                 |
| [27](https://vedicscriptures.github.io/rigveda/1/27/)   |      13 | 173–175                          | 54–55                              |
| [28](https://vedicscriptures.github.io/rigveda/1/28/)   |       9 | 176–179                          | 55–56                              |
| [29](https://vedicscriptures.github.io/rigveda/1/29/)   |       7 | 180–183                          | 56–57                              |
| [30](https://vedicscriptures.github.io/rigveda/1/30/)   |      22 | 184–192                          | 57–59                              |
| [31](https://vedicscriptures.github.io/rigveda/1/31/)   |      18 | 193–201                          | 59–61                              |
| [32](https://vedicscriptures.github.io/rigveda/1/32/)   |      15 | 202–209                          | 62–64                              |
| [33](https://vedicscriptures.github.io/rigveda/1/33/)   |      15 | 212–220                          | 64–66                              |
| [34](https://vedicscriptures.github.io/rigveda/1/34/)   |      12 | 220–227                          | 66–67                              |
| [35](https://vedicscriptures.github.io/rigveda/1/35/)   |      11 | 228–234                          | 67–68                              |
| [36](https://vedicscriptures.github.io/rigveda/1/36/)   |      20 | 235–243                          | 69–71                              |
| [37](https://vedicscriptures.github.io/rigveda/1/37/)   |      15 | 244–252                          | 71–72                              |
| [38](https://vedicscriptures.github.io/rigveda/1/38/)   |      15 | 253–258                          | 72–74                              |
| [39](https://vedicscriptures.github.io/rigveda/1/39/)   |      10 | 259–265                          | 74–75                              |
| [40](https://vedicscriptures.github.io/rigveda/1/40/)   |       8 | 265–268                          | 75–76                              |
| [41](https://vedicscriptures.github.io/rigveda/1/41/)   |       9 | 269–272                          | 76–77                              |
| [42](https://vedicscriptures.github.io/rigveda/1/42/)   |      10 | 272–276                          | 77–78                              |
| [43](https://vedicscriptures.github.io/rigveda/1/43/)   |       9 | 276–279                          | 78–79                              |
| [44](https://vedicscriptures.github.io/rigveda/1/44/)   |      14 | 279–284                          | 79–80                              |
| [45](https://vedicscriptures.github.io/rigveda/1/45/)   |      10 | 285–291                          | 81                                 |
| [46](https://vedicscriptures.github.io/rigveda/1/46/)   |      15 | 291–295                          | 82–83                              |
| [47](https://vedicscriptures.github.io/rigveda/1/47/)   |      10 | 296–300                          | 83–84                              |
| [48](https://vedicscriptures.github.io/rigveda/1/48/)   |      16 | 300–307                          | 84–86                              |
| [49](https://vedicscriptures.github.io/rigveda/1/49/)   |       4 | 307–309                          | 86                                 |
| [50](https://vedicscriptures.github.io/rigveda/1/50/)   |      13 | 309–313                          | 86–87                              |
| [51](https://vedicscriptures.github.io/rigveda/1/51/)   |      15 | 314–320                          | 88–90                              |
| [52](https://vedicscriptures.github.io/rigveda/1/52/)   |      15 | 321–327                          | 90–92                              |
| [53](https://vedicscriptures.github.io/rigveda/1/53/)   |      11 | 328–333                          | 92–94                              |
| [54](https://vedicscriptures.github.io/rigveda/1/54/)   |      11 | 334–339                          | 94–95                              |
| [55](https://vedicscriptures.github.io/rigveda/1/55/)   |       8 | 339–343                          | 95–96                              |
| [56](https://vedicscriptures.github.io/rigveda/1/56/)   |       6 | 344–346                          | 97                                 |
| [57](https://vedicscriptures.github.io/rigveda/1/57/)   |       6 | 346–349                          | 97–98                              |
| [58](https://vedicscriptures.github.io/rigveda/1/58/)   |       9 | 349–351                          | 98–99                              |
| [59](https://vedicscriptures.github.io/rigveda/1/59/)   |       7 | 352–355                          | 99–100                             |
| [60](https://vedicscriptures.github.io/rigveda/1/60/)   |       5 | 355–357                          | 100–101                            |
| [61](https://vedicscriptures.github.io/rigveda/1/61/)   |      16 | 358–365                          | 101–103                            |
| [62](https://vedicscriptures.github.io/rigveda/1/62/)   |      13 | 366–372                          | 103–105                            |
| [63](https://vedicscriptures.github.io/rigveda/1/63/)   |       9 | 372–376                          | 105–106                            |
| [64](https://vedicscriptures.github.io/rigveda/1/64/)   |      15 | 377–383                          | 106–108                            |
| [65](https://vedicscriptures.github.io/rigveda/1/65/)   |      10 | 383–384                          | 109                                |
| [66](https://vedicscriptures.github.io/rigveda/1/66/)   |      10 | 385–387                          | 109–110                            |
| [67](https://vedicscriptures.github.io/rigveda/1/67/)   |      10 | 387–390                          | 110–111                            |
| [68](https://vedicscriptures.github.io/rigveda/1/68/)   |      10 | 391–392                          | 111                                |
| [69](https://vedicscriptures.github.io/rigveda/1/69/)   |      10 | 392–393                          | 112                                |
| [70](https://vedicscriptures.github.io/rigveda/1/70/)   |      11 | 393–396                          | 112–113                            |
| [71](https://vedicscriptures.github.io/rigveda/1/71/)   |      10 | 396–401                          | 113–114                            |
| [72](https://vedicscriptures.github.io/rigveda/1/72/)   |      10 | 402–406                          | 115–116                            |
| [73](https://vedicscriptures.github.io/rigveda/1/73/)   |      10 | 407–411                          | 116–117                            |
| [74](https://vedicscriptures.github.io/rigveda/1/74/)   |       9 | 411–414                          | 118                                |
| [75](https://vedicscriptures.github.io/rigveda/1/75/)   |       5 | 414–416                          | 118                                |
| [76](https://vedicscriptures.github.io/rigveda/1/76/)   |       5 | 416–418                          | 119                                |
| [77](https://vedicscriptures.github.io/rigveda/1/77/)   |       5 | 418–420                          | 119–120                            |
| [78](https://vedicscriptures.github.io/rigveda/1/78/)   |       5 | 421–422                          | 120                                |
| [79](https://vedicscriptures.github.io/rigveda/1/79/)   |      12 | 423–426                          | 120–121                            |
| [80](https://vedicscriptures.github.io/rigveda/1/80/)   |      16 | 427–434                          | 122–123                            |
| [81](https://vedicscriptures.github.io/rigveda/1/81/)   |       9 | 435–438                          | 123–124                            |
| [82](https://vedicscriptures.github.io/rigveda/1/82/)   |       6 | 439–441                          | 124–125                            |
| [83](https://vedicscriptures.github.io/rigveda/1/83/)   |       6 | 441–444                          | 125–126                            |
| [84](https://vedicscriptures.github.io/rigveda/1/84/)   |      20 | 445–453                          | 126–128                            |
| [85](https://vedicscriptures.github.io/rigveda/1/85/)   |      12 | 453–459                          | 128–130                            |
| [86](https://vedicscriptures.github.io/rigveda/1/86/)   |      10 | 459–462                          | 130                                |
| [87](https://vedicscriptures.github.io/rigveda/1/87/)   |       6 | 463–466                          | 131                                |
| [88](https://vedicscriptures.github.io/rigveda/1/88/)   |       6 | 466–469                          | 132                                |
| [89](https://vedicscriptures.github.io/rigveda/1/89/)   |      10 | 469–474                          | 132–134                            |
| [90](https://vedicscriptures.github.io/rigveda/1/90/)   |       9 | 475–477                          | 134                                |
| [91](https://vedicscriptures.github.io/rigveda/1/91/)   |      23 | 478–487                          | 134–136                            |
| [92](https://vedicscriptures.github.io/rigveda/1/92/)   |      18 | 488–496                          | 137–139                            |
| [93](https://vedicscriptures.github.io/rigveda/1/93/)   |      12 | 497–507                          | 139–140                            |
| [94](https://vedicscriptures.github.io/rigveda/1/94/)   |      16 | 508–513                          | 140–142                            |
| [95](https://vedicscriptures.github.io/rigveda/1/95/)   |      11 | 514–518                          | 142–144                            |
| [96](https://vedicscriptures.github.io/rigveda/1/96/)   |       9 | 518–522                          | 144–145                            |
| [97](https://vedicscriptures.github.io/rigveda/1/97/)   |       8 | 522–523                          | 145–146                            |
| [98](https://vedicscriptures.github.io/rigveda/1/98/)   |       3 | 523–525                          | 146                                |
| [99](https://vedicscriptures.github.io/rigveda/1/99/)   |       1 | 525                              | 146                                |
| [100](https://vedicscriptures.github.io/rigveda/1/100/) |      19 | 526–537                          | 147–149                            |
| [101](https://vedicscriptures.github.io/rigveda/1/101/) |      11 | 537–542                          | 149–150                            |
| [102](https://vedicscriptures.github.io/rigveda/1/102/) |      11 | 542–548                          | 151–152                            |
| [103](https://vedicscriptures.github.io/rigveda/1/103/) |       8 | 549–552                          | 152–153                            |
| [104](https://vedicscriptures.github.io/rigveda/1/104/) |       9 | 553–557                          | 153–154                            |
| [105](https://vedicscriptures.github.io/rigveda/1/105/) |      19 | 558–567                          | 155–157                            |
| [106](https://vedicscriptures.github.io/rigveda/1/106/) |       7 | 567–570                          | 157–158                            |
| [107](https://vedicscriptures.github.io/rigveda/1/107/) |       3 | 571–574                          | 158–159                            |
| [108](https://vedicscriptures.github.io/rigveda/1/108/) |      13 | 574–580                          | 159–160                            |
| [109](https://vedicscriptures.github.io/rigveda/1/109/) |       8 | 580–584                          | 160–161                            |
| [110](https://vedicscriptures.github.io/rigveda/1/110/) |       9 | 584–588                          | 161–163                            |
| [111](https://vedicscriptures.github.io/rigveda/1/111/) |       5 | 589–591                          | 163                                |
| [112](https://vedicscriptures.github.io/rigveda/1/112/) |      25 | 591–603                          | 163–168                            |
| [113](https://vedicscriptures.github.io/rigveda/1/113/) |      20 | 604–612                          | 168–170                            |
| [114](https://vedicscriptures.github.io/rigveda/1/114/) |      11 | 613–618                          | 171–172                            |
| [115](https://vedicscriptures.github.io/rigveda/1/115/) |       6 | 618–621                          | 172–173                            |
| [116](https://vedicscriptures.github.io/rigveda/1/116/) |      25 | 622–634                          | 173–176                            |
| [117](https://vedicscriptures.github.io/rigveda/1/117/) |      25 | 635–645                          | 176–179                            |
| [118](https://vedicscriptures.github.io/rigveda/1/118/) |      11 | 645–649                          | 180–181                            |
| [119](https://vedicscriptures.github.io/rigveda/1/119/) |      10 | 649–654                          | 181–182                            |
| [120](https://vedicscriptures.github.io/rigveda/1/120/) |      12 | 654–659                          | 182–183                            |
| [121](https://vedicscriptures.github.io/rigveda/1/121/) |      15 | 660–667                          | 183–186                            |
| [122](https://vedicscriptures.github.io/rigveda/1/122/) |      15 | 668–674                          | 186–188                            |
| [123](https://vedicscriptures.github.io/rigveda/1/123/) |      13 | 675–680                          | 188–190                            |
| [124](https://vedicscriptures.github.io/rigveda/1/124/) |      13 | 681–687                          | 190–192                            |
| [125](https://vedicscriptures.github.io/rigveda/1/125/) |       7 | 688–693                          | 192–193                            |
| [126](https://vedicscriptures.github.io/rigveda/1/126/) |       7 | 694–696                          | 193, appendix 660                  |
| [127](https://vedicscriptures.github.io/rigveda/1/127/) |      11 | 697–703                          | 194–196                            |
| [128](https://vedicscriptures.github.io/rigveda/1/128/) |       8 | 703–708                          | 196–197                            |
| [129](https://vedicscriptures.github.io/rigveda/1/129/) |      11 | 709–716                          | 197–199                            |
| [130](https://vedicscriptures.github.io/rigveda/1/130/) |      10 | 716–722                          | 199–201                            |
| [131](https://vedicscriptures.github.io/rigveda/1/131/) |       7 | 723–727                          | 201–202                            |
| [132](https://vedicscriptures.github.io/rigveda/1/132/) |       6 | 728–729                          | 202–204                            |
| [133](https://vedicscriptures.github.io/rigveda/1/133/) |       7 | 730–732                          | 204                                |
| [134](https://vedicscriptures.github.io/rigveda/1/134/) |       6 | 733–737                          | 205–206                            |
| [135](https://vedicscriptures.github.io/rigveda/1/135/) |       9 | 737–743                          | 206–207                            |
| [136](https://vedicscriptures.github.io/rigveda/1/136/) |       7 | 743–747                          | 207–209                            |
| [137](https://vedicscriptures.github.io/rigveda/1/137/) |       3 | 748–749                          | 209                                |
| [138](https://vedicscriptures.github.io/rigveda/1/138/) |       4 | 750–752                          | 209–210                            |
| [139](https://vedicscriptures.github.io/rigveda/1/139/) |      11 | 752–758                          | 210–212                            |
| [140](https://vedicscriptures.github.io/rigveda/1/140/) |      13 | 759–765                          | 212–214                            |
| [141](https://vedicscriptures.github.io/rigveda/1/141/) |      13 | 765–771                          | 214–216                            |
| [142](https://vedicscriptures.github.io/rigveda/1/142/) |      13 | 771–776                          | 216–217                            |
| [143](https://vedicscriptures.github.io/rigveda/1/143/) |       8 | 776–780                          | 217–218                            |
| [144](https://vedicscriptures.github.io/rigveda/1/144/) |       7 | 780–783                          | 218–219                            |
| [145](https://vedicscriptures.github.io/rigveda/1/145/) |       5 | 784–786                          | 219–220                            |
| [146](https://vedicscriptures.github.io/rigveda/1/146/) |       5 | 786–788                          | 220                                |
| [147](https://vedicscriptures.github.io/rigveda/1/147/) |       5 | 789–791                          | 221                                |
| [148](https://vedicscriptures.github.io/rigveda/1/148/) |       5 | 791–793                          | 221–222                            |
| [149](https://vedicscriptures.github.io/rigveda/1/149/) |       5 | 793–795                          | 222                                |
| [150](https://vedicscriptures.github.io/rigveda/1/150/) |       3 | 796                              | 222                                |
| [151](https://vedicscriptures.github.io/rigveda/1/151/) |       9 | 797–801                          | 223–224                            |
| [152](https://vedicscriptures.github.io/rigveda/1/152/) |       7 | 801–806                          | 224–225                            |
| [153](https://vedicscriptures.github.io/rigveda/1/153/) |       4 | 806–808                          | 225                                |
| [154](https://vedicscriptures.github.io/rigveda/1/154/) |       6 | 808–811                          | 226                                |
| [155](https://vedicscriptures.github.io/rigveda/1/155/) |       6 | 811–814                          | 226–227                            |
| [156](https://vedicscriptures.github.io/rigveda/1/156/) |       5 | 814–817                          | 227–228                            |
| [157](https://vedicscriptures.github.io/rigveda/1/157/) |       6 | 817–819                          | 228–229                            |
| [158](https://vedicscriptures.github.io/rigveda/1/158/) |       6 | 820–822                          | 229–230                            |
| [159](https://vedicscriptures.github.io/rigveda/1/159/) |       5 | 823–825                          | 230                                |
| [160](https://vedicscriptures.github.io/rigveda/1/160/) |       5 | 825–827                          | 230–231                            |
| [161](https://vedicscriptures.github.io/rigveda/1/161/) |      14 | 828–834                          | 231–233                            |
| [162](https://vedicscriptures.github.io/rigveda/1/162/) |      22 | 834–844                          | 233–236                            |
| [163](https://vedicscriptures.github.io/rigveda/1/163/) |      13 | 844–850                          | 236–238                            |
| [164](https://vedicscriptures.github.io/rigveda/1/164/) |      52 | 850–875                          | 238–247                            |
| [165](https://vedicscriptures.github.io/rigveda/1/165/) |      15 | 875–882                          | 247–249                            |
| [166](https://vedicscriptures.github.io/rigveda/1/166/) |      15 | 882–889                          | 249–250                            |
| [167](https://vedicscriptures.github.io/rigveda/1/167/) |      11 | 889–894                          | 251–252                            |
| [168](https://vedicscriptures.github.io/rigveda/1/168/) |      10 | 894–898                          | 252–253                            |
| [169](https://vedicscriptures.github.io/rigveda/1/169/) |       8 | 899–902                          | 253–254                            |
| [170](https://vedicscriptures.github.io/rigveda/1/170/) |       5 | 902–904                          | 254–255                            |
| [171](https://vedicscriptures.github.io/rigveda/1/171/) |       6 | 905–907                          | 255–256                            |
| [172](https://vedicscriptures.github.io/rigveda/1/172/) |       3 | 907–908                          | 256                                |
| [173](https://vedicscriptures.github.io/rigveda/1/173/) |      13 | 909–914                          | 256–258                            |
| [174](https://vedicscriptures.github.io/rigveda/1/174/) |      10 | 915–919                          | 258–259                            |
| [175](https://vedicscriptures.github.io/rigveda/1/175/) |       6 | 920–922                          | 259–260                            |
| [176](https://vedicscriptures.github.io/rigveda/1/176/) |       6 | 922–924                          | 260                                |
| [177](https://vedicscriptures.github.io/rigveda/1/177/) |       5 | 925                              | 261                                |
| [178](https://vedicscriptures.github.io/rigveda/1/178/) |       5 | 925–927                          | 261–262                            |
| [179](https://vedicscriptures.github.io/rigveda/1/179/) |       6 | 928–932                          | 661                                |
| [180](https://vedicscriptures.github.io/rigveda/1/180/) |      10 | 933–937                          | 262–263                            |
| [181](https://vedicscriptures.github.io/rigveda/1/181/) |       9 | 937–941                          | 263–264                            |
| [182](https://vedicscriptures.github.io/rigveda/1/182/) |       8 | 941–945                          | 264–265                            |
| [183](https://vedicscriptures.github.io/rigveda/1/183/) |       6 | 945–948                          | 265–266                            |
| [184](https://vedicscriptures.github.io/rigveda/1/184/) |       6 | 948–951                          | 266–267                            |
| [185](https://vedicscriptures.github.io/rigveda/1/185/) |      11 | 951–953                          | 267–268                            |
| [186](https://vedicscriptures.github.io/rigveda/1/186/) |      11 | 954–957                          | 268–269                            |
| [187](https://vedicscriptures.github.io/rigveda/1/187/) |      11 | 957–963                          | 270                                |
| [188](https://vedicscriptures.github.io/rigveda/1/188/) |      11 | 963–967                          | 271                                |
| [189](https://vedicscriptures.github.io/rigveda/1/189/) |       8 | 967–969                          | 272                                |
| [190](https://vedicscriptures.github.io/rigveda/1/190/) |       8 | 969–973                          | 273–274                            |
| [191](https://vedicscriptures.github.io/rigveda/1/191/) |      16 | 973–980                          | 274–276                            |

## Translation pages for mandalas 2–5

All 2,362 mantras in these four mandalas have Hindi and English translations. Each individual mantra and its parent sukta return the same two fields, `translations.hi` and `translations.en`. Try the [Gāyatrī mantra, 3.62.10](https://vedicscriptures.github.io/?resource=rigveda/3/62/10#playground), or read the [last sukta of mandala 5](https://vedicscriptures.github.io/docs/rigveda/5/87/).

**Hindi.** Swami Dayananda Saraswati, _Ṛgvedabhāṣyam_. The parenthesized Sanskrit words belong to the Hindi gloss. The API corrects the terminal verse number at 2.13.7. Dayananda explains 5.24.1–2 and 5.24.3–4 in pairs. The two mantras in each pair share his Hindi interpretation.

**English.** Ralph T. H. Griffith, _The Hymns of the Rigveda_, vol. I, second edition (1896), Books II–V. The API follows the printed numbering for stanza 14 in 5.44 and stanza 8 in 5.55.

## Mandala 2 sources

| Sukta                                                   | Mantras | Hindi pages from cover | English pages from cover |
| ------------------------------------------------------- | ------: | ---------------------- | ------------------------ |
| [2.1](https://vedicscriptures.github.io/rigveda/2/1/)   |      16 | 3–17                   | 278–280                  |
| [2.2](https://vedicscriptures.github.io/rigveda/2/2/)   |      13 | 18–30                  | 280–281                  |
| [2.3](https://vedicscriptures.github.io/rigveda/2/3/)   |      11 | 31–41                  | 281–283                  |
| [2.4](https://vedicscriptures.github.io/rigveda/2/4/)   |       9 | 42–50                  | 283–284                  |
| [2.5](https://vedicscriptures.github.io/rigveda/2/5/)   |       8 | 51–57                  | 284–285                  |
| [2.6](https://vedicscriptures.github.io/rigveda/2/6/)   |       8 | 58–63                  | 285–286                  |
| [2.7](https://vedicscriptures.github.io/rigveda/2/7/)   |       6 | 64–67                  | 286                      |
| [2.8](https://vedicscriptures.github.io/rigveda/2/8/)   |       6 | 68–72                  | 287                      |
| [2.9](https://vedicscriptures.github.io/rigveda/2/9/)   |       6 | 73–78                  | 287–288                  |
| [2.10](https://vedicscriptures.github.io/rigveda/2/10/) |       6 | 79–84                  | 288–289                  |
| [2.11](https://vedicscriptures.github.io/rigveda/2/11/) |      21 | 85–103                 | 289–291                  |
| [2.12](https://vedicscriptures.github.io/rigveda/2/12/) |      15 | 104–117                | 291–293                  |
| [2.13](https://vedicscriptures.github.io/rigveda/2/13/) |      13 | 118–129                | 293–295                  |
| [2.14](https://vedicscriptures.github.io/rigveda/2/14/) |      12 | 130–140                | 295–297                  |
| [2.15](https://vedicscriptures.github.io/rigveda/2/15/) |      10 | 141–150                | 297–298                  |
| [2.16](https://vedicscriptures.github.io/rigveda/2/16/) |       9 | 151–159                | 298–299                  |
| [2.17](https://vedicscriptures.github.io/rigveda/2/17/) |       9 | 160–168                | 299–300                  |
| [2.18](https://vedicscriptures.github.io/rigveda/2/18/) |       9 | 169–176                | 300–301                  |
| [2.19](https://vedicscriptures.github.io/rigveda/2/19/) |       9 | 177–184                | 302–303                  |
| [2.20](https://vedicscriptures.github.io/rigveda/2/20/) |       9 | 185–192                | 303–304                  |
| [2.21](https://vedicscriptures.github.io/rigveda/2/21/) |       6 | 193–198                | 304–305                  |
| [2.22](https://vedicscriptures.github.io/rigveda/2/22/) |       4 | 199–203                | 305                      |
| [2.23](https://vedicscriptures.github.io/rigveda/2/23/) |      19 | 204–221                | 306–308                  |
| [2.24](https://vedicscriptures.github.io/rigveda/2/24/) |      16 | 223–236                | 308–310                  |
| [2.25](https://vedicscriptures.github.io/rigveda/2/25/) |       5 | 238–242                | 310                      |
| [2.26](https://vedicscriptures.github.io/rigveda/2/26/) |       4 | 243–246                | 310–311                  |
| [2.27](https://vedicscriptures.github.io/rigveda/2/27/) |      17 | 247–262                | 311–313                  |
| [2.28](https://vedicscriptures.github.io/rigveda/2/28/) |      11 | 263–272                | 313–314                  |
| [2.29](https://vedicscriptures.github.io/rigveda/2/29/) |       7 | 273–279                | 314–315                  |
| [2.30](https://vedicscriptures.github.io/rigveda/2/30/) |      11 | 280–290                | 315–316                  |
| [2.31](https://vedicscriptures.github.io/rigveda/2/31/) |       7 | 291–297                | 316–317                  |
| [2.32](https://vedicscriptures.github.io/rigveda/2/32/) |       8 | 298–305                | 317–318                  |
| [2.33](https://vedicscriptures.github.io/rigveda/2/33/) |      15 | 306–319                | 318–320                  |
| [2.34](https://vedicscriptures.github.io/rigveda/2/34/) |      15 | 320–334                | 320–322                  |
| [2.35](https://vedicscriptures.github.io/rigveda/2/35/) |      15 | 335–348                | 322–324                  |
| [2.36](https://vedicscriptures.github.io/rigveda/2/36/) |       6 | 349–354                | 324–325                  |
| [2.37](https://vedicscriptures.github.io/rigveda/2/37/) |       6 | 355–360                | 325–326                  |
| [2.38](https://vedicscriptures.github.io/rigveda/2/38/) |      11 | 361–371                | 326–327                  |
| [2.39](https://vedicscriptures.github.io/rigveda/2/39/) |       8 | 372–379                | 327–328                  |
| [2.40](https://vedicscriptures.github.io/rigveda/2/40/) |       6 | 380–385                | 328–329                  |
| [2.41](https://vedicscriptures.github.io/rigveda/2/41/) |      21 | 386–400                | 329–331                  |
| [2.42](https://vedicscriptures.github.io/rigveda/2/42/) |       3 | 401–403                | 331                      |
| [2.43](https://vedicscriptures.github.io/rigveda/2/43/) |       3 | 404–407                | 331–332                  |

## Mandala 3 sources

| Sukta                                                   | Mantras | Hindi pages from cover | English pages from cover |
| ------------------------------------------------------- | ------: | ---------------------- | ------------------------ |
| [3.1](https://vedicscriptures.github.io/rigveda/3/1/)   |      23 | 2–21                   | 334–337                  |
| [3.2](https://vedicscriptures.github.io/rigveda/3/2/)   |      15 | 22–34                  | 337–339                  |
| [3.3](https://vedicscriptures.github.io/rigveda/3/3/)   |      11 | 35–44                  | 339–340                  |
| [3.4](https://vedicscriptures.github.io/rigveda/3/4/)   |      11 | 45–54                  | 340–342                  |
| [3.5](https://vedicscriptures.github.io/rigveda/3/5/)   |      11 | 55–64                  | 342–343                  |
| [3.6](https://vedicscriptures.github.io/rigveda/3/6/)   |      11 | 65–74                  | 343–344                  |
| [3.7](https://vedicscriptures.github.io/rigveda/3/7/)   |      11 | 75–84                  | 345–346                  |
| [3.8](https://vedicscriptures.github.io/rigveda/3/8/)   |      11 | 85–94                  | 346–348                  |
| [3.9](https://vedicscriptures.github.io/rigveda/3/9/)   |       9 | 95–102                 | 348–349                  |
| [3.10](https://vedicscriptures.github.io/rigveda/3/10/) |       9 | 103–109                | 349                      |
| [3.11](https://vedicscriptures.github.io/rigveda/3/11/) |       9 | 110–115                | 349–350                  |
| [3.12](https://vedicscriptures.github.io/rigveda/3/12/) |       9 | 116–121                | 350–351                  |
| [3.13](https://vedicscriptures.github.io/rigveda/3/13/) |       7 | 122–127                | 351                      |
| [3.14](https://vedicscriptures.github.io/rigveda/3/14/) |       7 | 128–133                | 352                      |
| [3.15](https://vedicscriptures.github.io/rigveda/3/15/) |       7 | 134–140                | 352–353                  |
| [3.16](https://vedicscriptures.github.io/rigveda/3/16/) |       6 | 141–145                | 353–354                  |
| [3.17](https://vedicscriptures.github.io/rigveda/3/17/) |       5 | 146–150                | 354                      |
| [3.18](https://vedicscriptures.github.io/rigveda/3/18/) |       5 | 151–155                | 354–355                  |
| [3.19](https://vedicscriptures.github.io/rigveda/3/19/) |       5 | 156–160                | 355                      |
| [3.20](https://vedicscriptures.github.io/rigveda/3/20/) |       5 | 161–165                | 355–356                  |
| [3.21](https://vedicscriptures.github.io/rigveda/3/21/) |       5 | 166–169                | 356–357                  |
| [3.22](https://vedicscriptures.github.io/rigveda/3/22/) |       5 | 171–175                | 357                      |
| [3.23](https://vedicscriptures.github.io/rigveda/3/23/) |       5 | 176–180                | 357–358                  |
| [3.24](https://vedicscriptures.github.io/rigveda/3/24/) |       5 | 181–184                | 358                      |
| [3.25](https://vedicscriptures.github.io/rigveda/3/25/) |       5 | 185–189                | 358–359                  |
| [3.26](https://vedicscriptures.github.io/rigveda/3/26/) |       9 | 190–197                | 359–360                  |
| [3.27](https://vedicscriptures.github.io/rigveda/3/27/) |      15 | 198–207                | 360–361                  |
| [3.28](https://vedicscriptures.github.io/rigveda/3/28/) |       6 | 208–212                | 361–362                  |
| [3.29](https://vedicscriptures.github.io/rigveda/3/29/) |      16 | 213–226                | 362–364                  |
| [3.30](https://vedicscriptures.github.io/rigveda/3/30/) |      22 | 227–245                | 364–366                  |
| [3.31](https://vedicscriptures.github.io/rigveda/3/31/) |      22 | 246–265                | 366–369                  |
| [3.32](https://vedicscriptures.github.io/rigveda/3/32/) |      17 | 266–281                | 370–371                  |
| [3.33](https://vedicscriptures.github.io/rigveda/3/33/) |      13 | 282–294                | 372–373                  |
| [3.34](https://vedicscriptures.github.io/rigveda/3/34/) |      11 | 295–304                | 373–375                  |
| [3.35](https://vedicscriptures.github.io/rigveda/3/35/) |      11 | 306–315                | 375–376                  |
| [3.36](https://vedicscriptures.github.io/rigveda/3/36/) |      11 | 316–325                | 376–377                  |
| [3.37](https://vedicscriptures.github.io/rigveda/3/37/) |      11 | 326–333                | 377–378                  |
| [3.38](https://vedicscriptures.github.io/rigveda/3/38/) |      10 | 334–342                | 378–380                  |
| [3.39](https://vedicscriptures.github.io/rigveda/3/39/) |       9 | 343–351                | 380–381                  |
| [3.40](https://vedicscriptures.github.io/rigveda/3/40/) |       9 | 352–357                | 381–382                  |
| [3.41](https://vedicscriptures.github.io/rigveda/3/41/) |       9 | 358–363                | 382                      |
| [3.42](https://vedicscriptures.github.io/rigveda/3/42/) |       9 | 364–369                | 382–383                  |
| [3.43](https://vedicscriptures.github.io/rigveda/3/43/) |       8 | 370–376                | 383–384                  |
| [3.44](https://vedicscriptures.github.io/rigveda/3/44/) |       5 | 378–382                | 384–385                  |
| [3.45](https://vedicscriptures.github.io/rigveda/3/45/) |       5 | 383–386                | 385                      |
| [3.46](https://vedicscriptures.github.io/rigveda/3/46/) |       5 | 388–392                | 386                      |
| [3.47](https://vedicscriptures.github.io/rigveda/3/47/) |       5 | 393–397                | 386–387                  |
| [3.48](https://vedicscriptures.github.io/rigveda/3/48/) |       5 | 398–402                | 387                      |
| [3.49](https://vedicscriptures.github.io/rigveda/3/49/) |       5 | 403–407                | 387–388                  |
| [3.50](https://vedicscriptures.github.io/rigveda/3/50/) |       5 | 408–412                | 388–389                  |
| [3.51](https://vedicscriptures.github.io/rigveda/3/51/) |      12 | 413–422                | 389–390                  |
| [3.52](https://vedicscriptures.github.io/rigveda/3/52/) |       8 | 423–429                | 390–391                  |
| [3.53](https://vedicscriptures.github.io/rigveda/3/53/) |      24 | 430–449                | 391–395                  |
| [3.54](https://vedicscriptures.github.io/rigveda/3/54/) |      22 | 450–468                | 395–398                  |
| [3.55](https://vedicscriptures.github.io/rigveda/3/55/) |      22 | 470–488                | 398–402                  |
| [3.56](https://vedicscriptures.github.io/rigveda/3/56/) |       8 | 489–496                | 402–403                  |
| [3.57](https://vedicscriptures.github.io/rigveda/3/57/) |       6 | 497–502                | 403–404                  |
| [3.58](https://vedicscriptures.github.io/rigveda/3/58/) |       9 | 503–510                | 404–405                  |
| [3.59](https://vedicscriptures.github.io/rigveda/3/59/) |       9 | 512–519                | 405–406                  |
| [3.60](https://vedicscriptures.github.io/rigveda/3/60/) |       7 | 520–525                | 406–407                  |
| [3.61](https://vedicscriptures.github.io/rigveda/3/61/) |       7 | 526–531                | 407                      |
| [3.62](https://vedicscriptures.github.io/rigveda/3/62/) |      18 | 532–543                | 408–409                  |

## Mandala 4 sources

| Sukta                                                   | Mantras | Hindi pages from cover | English pages from cover |
| ------------------------------------------------------- | ------: | ---------------------- | ------------------------ |
| [4.1](https://vedicscriptures.github.io/rigveda/4/1/)   |      20 | 3–20                   | 410–412                  |
| [4.2](https://vedicscriptures.github.io/rigveda/4/2/)   |      20 | 21–37                  | 413–415                  |
| [4.3](https://vedicscriptures.github.io/rigveda/4/3/)   |      16 | 38–51                  | 415–417                  |
| [4.4](https://vedicscriptures.github.io/rigveda/4/4/)   |      15 | 52–64                  | 417–419                  |
| [4.5](https://vedicscriptures.github.io/rigveda/4/5/)   |      15 | 65–77                  | 419–421                  |
| [4.6](https://vedicscriptures.github.io/rigveda/4/6/)   |      11 | 78–87                  | 421–422                  |
| [4.7](https://vedicscriptures.github.io/rigveda/4/7/)   |      11 | 88–96                  | 422–424                  |
| [4.8](https://vedicscriptures.github.io/rigveda/4/8/)   |       8 | 97–101                 | 424                      |
| [4.9](https://vedicscriptures.github.io/rigveda/4/9/)   |       8 | 102–106                | 424–425                  |
| [4.10](https://vedicscriptures.github.io/rigveda/4/10/) |       8 | 107–112                | 425–426                  |
| [4.11](https://vedicscriptures.github.io/rigveda/4/11/) |       6 | 113–117                | 426                      |
| [4.12](https://vedicscriptures.github.io/rigveda/4/12/) |       6 | 119–124                | 426–427                  |
| [4.13](https://vedicscriptures.github.io/rigveda/4/13/) |       5 | 125–129                | 427–428                  |
| [4.14](https://vedicscriptures.github.io/rigveda/4/14/) |       5 | 130–134                | 428                      |
| [4.15](https://vedicscriptures.github.io/rigveda/4/15/) |      10 | 135–140                | 428–429                  |
| [4.16](https://vedicscriptures.github.io/rigveda/4/16/) |      21 | 142–158                | 429–432                  |
| [4.17](https://vedicscriptures.github.io/rigveda/4/17/) |      21 | 159–176                | 432–434                  |
| [4.18](https://vedicscriptures.github.io/rigveda/4/18/) |      13 | 177–187                | 435–437                  |
| [4.19](https://vedicscriptures.github.io/rigveda/4/19/) |      11 | 188–197                | 437–438                  |
| [4.20](https://vedicscriptures.github.io/rigveda/4/20/) |      11 | 198–207                | 438–440                  |
| [4.21](https://vedicscriptures.github.io/rigveda/4/21/) |      11 | 208–216                | 440–441                  |
| [4.22](https://vedicscriptures.github.io/rigveda/4/22/) |      11 | 217–226                | 441–443                  |
| [4.23](https://vedicscriptures.github.io/rigveda/4/23/) |      11 | 227–236                | 443–444                  |
| [4.24](https://vedicscriptures.github.io/rigveda/4/24/) |      11 | 237–245                | 444–446                  |
| [4.25](https://vedicscriptures.github.io/rigveda/4/25/) |       8 | 247–254                | 446–447                  |
| [4.26](https://vedicscriptures.github.io/rigveda/4/26/) |       7 | 255–260                | 447–448                  |
| [4.27](https://vedicscriptures.github.io/rigveda/4/27/) |       5 | 262–266                | 448                      |
| [4.28](https://vedicscriptures.github.io/rigveda/4/28/) |       5 | 267–271                | 449                      |
| [4.29](https://vedicscriptures.github.io/rigveda/4/29/) |       5 | 272–275                | 449–450                  |
| [4.30](https://vedicscriptures.github.io/rigveda/4/30/) |      24 | 277–290                | 450–452                  |
| [4.31](https://vedicscriptures.github.io/rigveda/4/31/) |      15 | 291–299                | 453–454                  |
| [4.32](https://vedicscriptures.github.io/rigveda/4/32/) |      24 | 300–313                | 454–456                  |
| [4.33](https://vedicscriptures.github.io/rigveda/4/33/) |      11 | 314–323                | 456–457                  |
| [4.34](https://vedicscriptures.github.io/rigveda/4/34/) |      11 | 324–332                | 457–459                  |
| [4.35](https://vedicscriptures.github.io/rigveda/4/35/) |       9 | 334–341                | 459–460                  |
| [4.36](https://vedicscriptures.github.io/rigveda/4/36/) |       9 | 342–349                | 460–461                  |
| [4.37](https://vedicscriptures.github.io/rigveda/4/37/) |       8 | 350–356                | 461–462                  |
| [4.38](https://vedicscriptures.github.io/rigveda/4/38/) |      10 | 357–365                | 462–464                  |
| [4.39](https://vedicscriptures.github.io/rigveda/4/39/) |       6 | 366–370                | 464                      |
| [4.40](https://vedicscriptures.github.io/rigveda/4/40/) |       5 | 372–376                | 464–465                  |
| [4.41](https://vedicscriptures.github.io/rigveda/4/41/) |      11 | 377–385                | 465–466                  |
| [4.42](https://vedicscriptures.github.io/rigveda/4/42/) |      10 | 387–395                | 467–468                  |
| [4.43](https://vedicscriptures.github.io/rigveda/4/43/) |       7 | 396–401                | 468                      |
| [4.44](https://vedicscriptures.github.io/rigveda/4/44/) |       7 | 403–408                | 469                      |
| [4.45](https://vedicscriptures.github.io/rigveda/4/45/) |       7 | 409–415                | 469–470                  |
| [4.46](https://vedicscriptures.github.io/rigveda/4/46/) |       7 | 416–420                | 470–471                  |
| [4.47](https://vedicscriptures.github.io/rigveda/4/47/) |       4 | 421–423                | 471                      |
| [4.48](https://vedicscriptures.github.io/rigveda/4/48/) |       5 | 424–427                | 471–472                  |
| [4.49](https://vedicscriptures.github.io/rigveda/4/49/) |       6 | 428–431                | 472                      |
| [4.50](https://vedicscriptures.github.io/rigveda/4/50/) |      11 | 432–441                | 472–474                  |
| [4.51](https://vedicscriptures.github.io/rigveda/4/51/) |      11 | 442–450                | 474–475                  |
| [4.52](https://vedicscriptures.github.io/rigveda/4/52/) |       7 | 452–456                | 475                      |
| [4.53](https://vedicscriptures.github.io/rigveda/4/53/) |       7 | 457–462                | 476                      |
| [4.54](https://vedicscriptures.github.io/rigveda/4/54/) |       6 | 463–467                | 476–477                  |
| [4.55](https://vedicscriptures.github.io/rigveda/4/55/) |      10 | 468–475                | 477–478                  |
| [4.56](https://vedicscriptures.github.io/rigveda/4/56/) |       7 | 476–481                | 478–479                  |
| [4.57](https://vedicscriptures.github.io/rigveda/4/57/) |       8 | 482–488                | 479–480                  |
| [4.58](https://vedicscriptures.github.io/rigveda/4/58/) |      11 | 489–498                | 480–482                  |

## Mandala 5 sources

| Sukta                                                   | Mantras | Hindi pages from cover | English pages from cover |
| ------------------------------------------------------- | ------: | ---------------------- | ------------------------ |
| [5.1](https://vedicscriptures.github.io/rigveda/5/1/)   |      12 | 2–11                   | 484–485                  |
| [5.2](https://vedicscriptures.github.io/rigveda/5/2/)   |      12 | 12–22                  | 485–487                  |
| [5.3](https://vedicscriptures.github.io/rigveda/5/3/)   |      12 | 23–32                  | 487–488                  |
| [5.4](https://vedicscriptures.github.io/rigveda/5/4/)   |      11 | 33–41                  | 489–490                  |
| [5.5](https://vedicscriptures.github.io/rigveda/5/5/)   |      11 | 42–47                  | 490–491                  |
| [5.6](https://vedicscriptures.github.io/rigveda/5/6/)   |      10 | 48–55                  | 491–492                  |
| [5.7](https://vedicscriptures.github.io/rigveda/5/7/)   |      10 | 56–62                  | 492–493                  |
| [5.8](https://vedicscriptures.github.io/rigveda/5/8/)   |       7 | 63–68                  | 493–494                  |
| [5.9](https://vedicscriptures.github.io/rigveda/5/9/)   |       7 | 69–73                  | 494–495                  |
| [5.10](https://vedicscriptures.github.io/rigveda/5/10/) |       7 | 75–79                  | 495                      |
| [5.11](https://vedicscriptures.github.io/rigveda/5/11/) |       6 | 81–85                  | 496                      |
| [5.12](https://vedicscriptures.github.io/rigveda/5/12/) |       6 | 87–91                  | 496–497                  |
| [5.13](https://vedicscriptures.github.io/rigveda/5/13/) |       6 | 92–95                  | 497                      |
| [5.14](https://vedicscriptures.github.io/rigveda/5/14/) |       6 | 96–99                  | 498                      |
| [5.15](https://vedicscriptures.github.io/rigveda/5/15/) |       5 | 100–103                | 498–499                  |
| [5.16](https://vedicscriptures.github.io/rigveda/5/16/) |       5 | 105–108                | 499                      |
| [5.17](https://vedicscriptures.github.io/rigveda/5/17/) |       5 | 109–112                | 499–500                  |
| [5.18](https://vedicscriptures.github.io/rigveda/5/18/) |       5 | 113–116                | 500–501                  |
| [5.19](https://vedicscriptures.github.io/rigveda/5/19/) |       5 | 117–120                | 501–502                  |
| [5.20](https://vedicscriptures.github.io/rigveda/5/20/) |       4 | 121–123                | 502                      |
| [5.21](https://vedicscriptures.github.io/rigveda/5/21/) |       4 | 124–126                | 502–503                  |
| [5.22](https://vedicscriptures.github.io/rigveda/5/22/) |       4 | 128–130                | 503                      |
| [5.23](https://vedicscriptures.github.io/rigveda/5/23/) |       4 | 131–133                | 503–504                  |
| [5.24](https://vedicscriptures.github.io/rigveda/5/24/) |       4 | 135–136                | 504                      |
| [5.25](https://vedicscriptures.github.io/rigveda/5/25/) |       9 | 137–143                | 504–505                  |
| [5.26](https://vedicscriptures.github.io/rigveda/5/26/) |       9 | 144–149                | 505–506                  |
| [5.27](https://vedicscriptures.github.io/rigveda/5/27/) |       6 | 150–154                | 506                      |
| [5.28](https://vedicscriptures.github.io/rigveda/5/28/) |       6 | 155–159                | 506–507                  |
| [5.29](https://vedicscriptures.github.io/rigveda/5/29/) |      15 | 160–172                | 507–509                  |
| [5.30](https://vedicscriptures.github.io/rigveda/5/30/) |      15 | 173–185                | 509–511                  |
| [5.31](https://vedicscriptures.github.io/rigveda/5/31/) |      13 | 186–196                | 511–513                  |
| [5.32](https://vedicscriptures.github.io/rigveda/5/32/) |      12 | 198–207                | 513–514                  |
| [5.33](https://vedicscriptures.github.io/rigveda/5/33/) |      10 | 209–216                | 514–515                  |
| [5.34](https://vedicscriptures.github.io/rigveda/5/34/) |       9 | 217–224                | 515–517                  |
| [5.35](https://vedicscriptures.github.io/rigveda/5/35/) |       8 | 225–230                | 517                      |
| [5.36](https://vedicscriptures.github.io/rigveda/5/36/) |       6 | 231–235                | 518                      |
| [5.37](https://vedicscriptures.github.io/rigveda/5/37/) |       5 | 237–241                | 518–519                  |
| [5.38](https://vedicscriptures.github.io/rigveda/5/38/) |       5 | 242–245                | 519                      |
| [5.39](https://vedicscriptures.github.io/rigveda/5/39/) |       5 | 246–249                | 519–520                  |
| [5.40](https://vedicscriptures.github.io/rigveda/5/40/) |       9 | 250–256                | 520–521                  |
| [5.41](https://vedicscriptures.github.io/rigveda/5/41/) |      20 | 257–273                | 521–524                  |
| [5.42](https://vedicscriptures.github.io/rigveda/5/42/) |      18 | 274–288                | 524–526                  |
| [5.43](https://vedicscriptures.github.io/rigveda/5/43/) |      17 | 289–302                | 526–528                  |
| [5.44](https://vedicscriptures.github.io/rigveda/5/44/) |      15 | 303–315                | 529–531                  |
| [5.45](https://vedicscriptures.github.io/rigveda/5/45/) |      11 | 316–324                | 531–533                  |
| [5.46](https://vedicscriptures.github.io/rigveda/5/46/) |       8 | 326–332                | 533–534                  |
| [5.47](https://vedicscriptures.github.io/rigveda/5/47/) |       7 | 333–338                | 534–535                  |
| [5.48](https://vedicscriptures.github.io/rigveda/5/48/) |       5 | 340–343                | 535                      |
| [5.49](https://vedicscriptures.github.io/rigveda/5/49/) |       5 | 344–347                | 536                      |
| [5.50](https://vedicscriptures.github.io/rigveda/5/50/) |       5 | 348–351                | 536–537                  |
| [5.51](https://vedicscriptures.github.io/rigveda/5/51/) |      15 | 352–360                | 537–538                  |
| [5.52](https://vedicscriptures.github.io/rigveda/5/52/) |      17 | 362–373                | 538–540                  |
| [5.53](https://vedicscriptures.github.io/rigveda/5/53/) |      16 | 374–384                | 541–542                  |
| [5.54](https://vedicscriptures.github.io/rigveda/5/54/) |      15 | 385–396                | 542–544                  |
| [5.55](https://vedicscriptures.github.io/rigveda/5/55/) |      10 | 397–405                | 544–545                  |
| [5.56](https://vedicscriptures.github.io/rigveda/5/56/) |       9 | 406–412                | 545–546                  |
| [5.57](https://vedicscriptures.github.io/rigveda/5/57/) |       8 | 413–419                | 546–547                  |
| [5.58](https://vedicscriptures.github.io/rigveda/5/58/) |       8 | 420–426                | 547–548                  |
| [5.59](https://vedicscriptures.github.io/rigveda/5/59/) |       8 | 427–433                | 548–549                  |
| [5.60](https://vedicscriptures.github.io/rigveda/5/60/) |       8 | 434–440                | 549–550                  |
| [5.61](https://vedicscriptures.github.io/rigveda/5/61/) |      19 | 441–451                | 550–551                  |
| [5.62](https://vedicscriptures.github.io/rigveda/5/62/) |       9 | 453–460                | 552–553                  |
| [5.63](https://vedicscriptures.github.io/rigveda/5/63/) |       7 | 461–466                | 553–554                  |
| [5.64](https://vedicscriptures.github.io/rigveda/5/64/) |       7 | 467–471                | 554–555                  |
| [5.65](https://vedicscriptures.github.io/rigveda/5/65/) |       6 | 472–476                | 555                      |
| [5.66](https://vedicscriptures.github.io/rigveda/5/66/) |       6 | 477–480                | 555–556                  |
| [5.67](https://vedicscriptures.github.io/rigveda/5/67/) |       5 | 481–484                | 556–557                  |
| [5.68](https://vedicscriptures.github.io/rigveda/5/68/) |       5 | 485–487                | 557                      |
| [5.69](https://vedicscriptures.github.io/rigveda/5/69/) |       4 | 488–491                | 557–558                  |
| [5.70](https://vedicscriptures.github.io/rigveda/5/70/) |       4 | 492–494                | 558                      |
| [5.71](https://vedicscriptures.github.io/rigveda/5/71/) |       3 | 495–496                | 558                      |
| [5.72](https://vedicscriptures.github.io/rigveda/5/72/) |       3 | 497–498                | 558–559                  |
| [5.73](https://vedicscriptures.github.io/rigveda/5/73/) |      10 | 500–506                | 559–560                  |
| [5.74](https://vedicscriptures.github.io/rigveda/5/74/) |      10 | 508–515                | 560–561                  |
| [5.75](https://vedicscriptures.github.io/rigveda/5/75/) |       9 | 516–522                | 562                      |
| [5.76](https://vedicscriptures.github.io/rigveda/5/76/) |       5 | 523–526                | 563                      |
| [5.77](https://vedicscriptures.github.io/rigveda/5/77/) |       5 | 528–532                | 563–564                  |
| [5.78](https://vedicscriptures.github.io/rigveda/5/78/) |       9 | 533–538                | 564                      |
| [5.79](https://vedicscriptures.github.io/rigveda/5/79/) |      10 | 539–546                | 565–566                  |
| [5.80](https://vedicscriptures.github.io/rigveda/5/80/) |       6 | 547–551                | 566–567                  |
| [5.81](https://vedicscriptures.github.io/rigveda/5/81/) |       5 | 552–556                | 567                      |
| [5.82](https://vedicscriptures.github.io/rigveda/5/82/) |       9 | 557–562                | 567–568                  |
| [5.83](https://vedicscriptures.github.io/rigveda/5/83/) |      10 | 563–570                | 568–569                  |
| [5.84](https://vedicscriptures.github.io/rigveda/5/84/) |       3 | 571–573                | 569–570                  |
| [5.85](https://vedicscriptures.github.io/rigveda/5/85/) |       8 | 574–580                | 570–571                  |
| [5.86](https://vedicscriptures.github.io/rigveda/5/86/) |       6 | 581–585                | 571–572                  |
| [5.87](https://vedicscriptures.github.io/rigveda/5/87/) |       9 | 586–593                | 572–573                  |

## Translation sources for mandalas 6–10

All 6,184 mantras in these five mandalas have an English translation. For 4,398 there is also a Hindi interpretation from a published historical commentary. When we could not establish a redistributable published Hindi gloss for the mantra, the API omits `translations.hi`. Individual mantra endpoints and their parent suktas use the same fields. [Try the opening of the Nāsadīya hymn](https://vedicscriptures.github.io/?resource=rigveda/10/129/1#playground) · [Read the complete hymn](https://vedicscriptures.github.io/docs/rigveda/10/129/)

| Mandala | Suktas | English | Hindi | Awaiting a Hindi source |
| ------- | -----: | ------: | ----: | ----------------------: |
| 6       |     75 |     765 |   765 |                       0 |
| 7       |    104 |     841 |   841 |                       0 |
| 8       |    103 |   1,716 | 1,323 |                     393 |
| 9       |    114 |   1,108 | 1,108 |                       0 |
| 10      |    191 |   1,754 |   361 |                   1,393 |

**Hindi editions.** Swami Dayananda Saraswati’s _Ṛgvedabhāṣyam_ provides the Hindi word glosses for mandala 6 and through 7.61.2. Pandit Aryamuni’s continuation provides the remaining 325 mantras of mandala 7, 576 in mandala 8, and all 1,108 in mandala 9. The six historical volumes of Aryamuni’s commentary appeared in Varanasi in Vikram Saṃvat 1974–1980. The text of 9.7.2 was transcribed from printed p. 59.

Pandit Shivshankar Sharma Kavyatirtha’s published _Ṛgvedabhāṣya_ supplies another 647 mantras in mandala 8. The API matches each Hindi gloss to its Sanskrit mantra. The gloss for 8.74.14 follows printed p. 282.

Dayananda also quotes and explains individual mantras in his separately published _Ṛgvedādibhāṣyabhūmikā_. This supplies 37 Hindi passages beyond his running Rigveda commentary. The initial release identified 255 mantras that repeat the Sanskrit of a passage with a published Hindi interpretation in Dayananda’s Rigveda or Yajurveda commentary, or Kshemkarandas Trivedi’s Atharvaveda commentary. Matches were made on the full Sanskrit verse, disregarding accents, punctuation and spacing. The source addresses below distinguish these interpretations from commentary written at the Rigveda address. Source verse numbers follow the cited edition. In 10.81.1–3 the Bhūmikā edition quotes Dayananda’s Yajurveda commentary. At 10.90.1, 5 and 11 and 10.189.1 it comments on a parallel reading with minor wording differences. At 10.129.2 the Bhūmikā explains only the opening words. For 10.129.2–6, see [Sapre’s complete rendering](#additional-hindi-sources-for-mandalas-8-and-10).

**English editions.** Ralph T. H. Griffith’s _The Hymns of the Rigveda_, second edition (Benares, 1896–97), is the principal English edition. API hymns 8.49–59 correspond to the eleven Vālakhilya hymns printed separately. API hymns 8.60–103 correspond to Griffith’s regular hymns 49–92. In his appendix Griffith quotes H. H. Wilson’s translation of 10.106.5–8 and also gives the translations for hymns 10.162, 10.163 and 10.184. At 10.61.5–9 and 10.86.16–17 the English follows H. H. Wilson, _Rig-Veda-Sanhita_, vol. VI. Griffith also quotes Wilson’s rendering of 10.61.9 in his appendix. Hymn 10.34 and mantra 10.86.14 follow Griffith’s historical text. Lines are joined within each API mantra. Verse boundaries and transcription errors were checked against the printed editions.

The tables list the mantra numbers covered by each Hindi source within a sukta. The tables below identify the individual Bhūmikā citations and parallel editions. The [additional Hindi sources](#additional-hindi-sources-for-mandalas-8-and-10) give the edition for each subsequent addition.

<details><summary>Mandala 6 · sources by sukta</summary>

| Sukta | Hindi source and mantra numbers | Awaiting Hindi |
| ----- | ------------------------------- | -------------- |
| 6.1   | Dayananda 1–13                  | —              |
| 6.2   | Dayananda 1–11                  | —              |
| 6.3   | Dayananda 1–8                   | —              |
| 6.4   | Dayananda 1–8                   | —              |
| 6.5   | Dayananda 1–7                   | —              |
| 6.6   | Dayananda 1–7                   | —              |
| 6.7   | Dayananda 1–7                   | —              |
| 6.8   | Dayananda 1–7                   | —              |
| 6.9   | Dayananda 1–7                   | —              |
| 6.10  | Dayananda 1–7                   | —              |
| 6.11  | Dayananda 1–6                   | —              |
| 6.12  | Dayananda 1–6                   | —              |
| 6.13  | Dayananda 1–6                   | —              |
| 6.14  | Dayananda 1–6                   | —              |
| 6.15  | Dayananda 1–19                  | —              |
| 6.16  | Dayananda 1–48                  | —              |
| 6.17  | Dayananda 1–15                  | —              |
| 6.18  | Dayananda 1–15                  | —              |
| 6.19  | Dayananda 1–13                  | —              |
| 6.20  | Dayananda 1–13                  | —              |
| 6.21  | Dayananda 1–12                  | —              |
| 6.22  | Dayananda 1–11                  | —              |
| 6.23  | Dayananda 1–10                  | —              |
| 6.24  | Dayananda 1–10                  | —              |
| 6.25  | Dayananda 1–9                   | —              |
| 6.26  | Dayananda 1–8                   | —              |
| 6.27  | Dayananda 1–8                   | —              |
| 6.28  | Dayananda 1–8                   | —              |
| 6.29  | Dayananda 1–6                   | —              |
| 6.30  | Dayananda 1–5                   | —              |
| 6.31  | Dayananda 1–5                   | —              |
| 6.32  | Dayananda 1–5                   | —              |
| 6.33  | Dayananda 1–5                   | —              |
| 6.34  | Dayananda 1–5                   | —              |
| 6.35  | Dayananda 1–5                   | —              |
| 6.36  | Dayananda 1–5                   | —              |
| 6.37  | Dayananda 1–5                   | —              |
| 6.38  | Dayananda 1–5                   | —              |
| 6.39  | Dayananda 1–5                   | —              |
| 6.40  | Dayananda 1–5                   | —              |
| 6.41  | Dayananda 1–5                   | —              |
| 6.42  | Dayananda 1–4                   | —              |
| 6.43  | Dayananda 1–4                   | —              |
| 6.44  | Dayananda 1–24                  | —              |
| 6.45  | Dayananda 1–33                  | —              |
| 6.46  | Dayananda 1–14                  | —              |
| 6.47  | Dayananda 1–31                  | —              |
| 6.48  | Dayananda 1–22                  | —              |
| 6.49  | Dayananda 1–15                  | —              |
| 6.50  | Dayananda 1–15                  | —              |
| 6.51  | Dayananda 1–16                  | —              |
| 6.52  | Dayananda 1–17                  | —              |
| 6.53  | Dayananda 1–10                  | —              |
| 6.54  | Dayananda 1–10                  | —              |
| 6.55  | Dayananda 1–6                   | —              |
| 6.56  | Dayananda 1–6                   | —              |
| 6.57  | Dayananda 1–6                   | —              |
| 6.58  | Dayananda 1–4                   | —              |
| 6.59  | Dayananda 1–10                  | —              |
| 6.60  | Dayananda 1–15                  | —              |
| 6.61  | Dayananda 1–14                  | —              |
| 6.62  | Dayananda 1–11                  | —              |
| 6.63  | Dayananda 1–11                  | —              |
| 6.64  | Dayananda 1–6                   | —              |
| 6.65  | Dayananda 1–6                   | —              |
| 6.66  | Dayananda 1–11                  | —              |
| 6.67  | Dayananda 1–11                  | —              |
| 6.68  | Dayananda 1–11                  | —              |
| 6.69  | Dayananda 1–8                   | —              |
| 6.70  | Dayananda 1–6                   | —              |
| 6.71  | Dayananda 1–6                   | —              |
| 6.72  | Dayananda 1–5                   | —              |
| 6.73  | Dayananda 1–3                   | —              |
| 6.74  | Dayananda 1–4                   | —              |
| 6.75  | Dayananda 1–19                  | —              |

</details>

<details><summary>Mandala 7 · sources by sukta</summary>

| Sukta | Hindi source and mantra numbers | Awaiting Hindi |
| ----- | ------------------------------- | -------------- |
| 7.1   | Dayananda 1–25                  | —              |
| 7.2   | Dayananda 1–11                  | —              |
| 7.3   | Dayananda 1–10                  | —              |
| 7.4   | Dayananda 1–10                  | —              |
| 7.5   | Dayananda 1–9                   | —              |
| 7.6   | Dayananda 1–7                   | —              |
| 7.7   | Dayananda 1–7                   | —              |
| 7.8   | Dayananda 1–7                   | —              |
| 7.9   | Dayananda 1–6                   | —              |
| 7.10  | Dayananda 1–5                   | —              |
| 7.11  | Dayananda 1–5                   | —              |
| 7.12  | Dayananda 1–3                   | —              |
| 7.13  | Dayananda 1–3                   | —              |
| 7.14  | Dayananda 1–3                   | —              |
| 7.15  | Dayananda 1–15                  | —              |
| 7.16  | Dayananda 1–12                  | —              |
| 7.17  | Dayananda 1–7                   | —              |
| 7.18  | Dayananda 1–25                  | —              |
| 7.19  | Dayananda 1–11                  | —              |
| 7.20  | Dayananda 1–10                  | —              |
| 7.21  | Dayananda 1–10                  | —              |
| 7.22  | Dayananda 1–9                   | —              |
| 7.23  | Dayananda 1–6                   | —              |
| 7.24  | Dayananda 1–6                   | —              |
| 7.25  | Dayananda 1–6                   | —              |
| 7.26  | Dayananda 1–5                   | —              |
| 7.27  | Dayananda 1–5                   | —              |
| 7.28  | Dayananda 1–5                   | —              |
| 7.29  | Dayananda 1–5                   | —              |
| 7.30  | Dayananda 1–5                   | —              |
| 7.31  | Dayananda 1–12                  | —              |
| 7.32  | Dayananda 1–27                  | —              |
| 7.33  | Dayananda 1–14                  | —              |
| 7.34  | Dayananda 1–25                  | —              |
| 7.35  | Dayananda 1–15                  | —              |
| 7.36  | Dayananda 1–9                   | —              |
| 7.37  | Dayananda 1–8                   | —              |
| 7.38  | Dayananda 1–8                   | —              |
| 7.39  | Dayananda 1–7                   | —              |
| 7.40  | Dayananda 1–7                   | —              |
| 7.41  | Dayananda 1–7                   | —              |
| 7.42  | Dayananda 1–6                   | —              |
| 7.43  | Dayananda 1–5                   | —              |
| 7.44  | Dayananda 1–5                   | —              |
| 7.45  | Dayananda 1–4                   | —              |
| 7.46  | Dayananda 1–4                   | —              |
| 7.47  | Dayananda 1–4                   | —              |
| 7.48  | Dayananda 1–4                   | —              |
| 7.49  | Dayananda 1–4                   | —              |
| 7.50  | Dayananda 1–4                   | —              |
| 7.51  | Dayananda 1–3                   | —              |
| 7.52  | Dayananda 1–3                   | —              |
| 7.53  | Dayananda 1–3                   | —              |
| 7.54  | Dayananda 1–3                   | —              |
| 7.55  | Dayananda 1–8                   | —              |
| 7.56  | Dayananda 1–25                  | —              |
| 7.57  | Dayananda 1–7                   | —              |
| 7.58  | Dayananda 1–6                   | —              |
| 7.59  | Dayananda 1–12                  | —              |
| 7.60  | Dayananda 1–12                  | —              |
| 7.61  | Dayananda 1–2 · Aryamuni 3–7    | —              |
| 7.62  | Aryamuni 1–6                    | —              |
| 7.63  | Aryamuni 1–6                    | —              |
| 7.64  | Aryamuni 1–5                    | —              |
| 7.65  | Aryamuni 1–5                    | —              |
| 7.66  | Aryamuni 1–19                   | —              |
| 7.67  | Aryamuni 1–10                   | —              |
| 7.68  | Aryamuni 1–9                    | —              |
| 7.69  | Aryamuni 1–8                    | —              |
| 7.70  | Aryamuni 1–7                    | —              |
| 7.71  | Aryamuni 1–6                    | —              |
| 7.72  | Aryamuni 1–5                    | —              |
| 7.73  | Aryamuni 1–5                    | —              |
| 7.74  | Aryamuni 1–6                    | —              |
| 7.75  | Aryamuni 1–8                    | —              |
| 7.76  | Aryamuni 1–7                    | —              |
| 7.77  | Aryamuni 1–6                    | —              |
| 7.78  | Aryamuni 1–5                    | —              |
| 7.79  | Aryamuni 1–5                    | —              |
| 7.80  | Aryamuni 1–3                    | —              |
| 7.81  | Aryamuni 1–6                    | —              |
| 7.82  | Aryamuni 1–10                   | —              |
| 7.83  | Aryamuni 1–10                   | —              |
| 7.84  | Aryamuni 1–5                    | —              |
| 7.85  | Aryamuni 1–5                    | —              |
| 7.86  | Aryamuni 1–8                    | —              |
| 7.87  | Aryamuni 1–7                    | —              |
| 7.88  | Aryamuni 1–7                    | —              |
| 7.89  | Aryamuni 1–5                    | —              |
| 7.90  | Aryamuni 1–7                    | —              |
| 7.91  | Aryamuni 1–7                    | —              |
| 7.92  | Aryamuni 1–5                    | —              |
| 7.93  | Aryamuni 1–8                    | —              |
| 7.94  | Aryamuni 1–12                   | —              |
| 7.95  | Aryamuni 1–6                    | —              |
| 7.96  | Aryamuni 1–6                    | —              |
| 7.97  | Aryamuni 1–10                   | —              |
| 7.98  | Aryamuni 1–7                    | —              |
| 7.99  | Aryamuni 1–7                    | —              |
| 7.100 | Aryamuni 1–7                    | —              |
| 7.101 | Aryamuni 1–6                    | —              |
| 7.102 | Aryamuni 1–3                    | —              |
| 7.103 | Aryamuni 1–10                   | —              |
| 7.104 | Aryamuni 1–25                   | —              |

</details>

<details><summary>Mandala 8 · sources by sukta</summary>

| Sukta | Hindi source and mantra numbers                                                                                                     | Awaiting Hindi                    |
| ----- | ----------------------------------------------------------------------------------------------------------------------------------- | --------------------------------- |
| 8.1   | Aryamuni 1–34                                                                                                                       | —                                 |
| 8.2   | Aryamuni 1–42                                                                                                                       | —                                 |
| 8.3   | Aryamuni 1–24                                                                                                                       | —                                 |
| 8.4   | Aryamuni 1–21                                                                                                                       | —                                 |
| 8.5   | Aryamuni 1–39                                                                                                                       | —                                 |
| 8.6   | Aryamuni 1–48                                                                                                                       | —                                 |
| 8.7   | Aryamuni 1–36                                                                                                                       | —                                 |
| 8.8   | Aryamuni 1–23                                                                                                                       | —                                 |
| 8.9   | Aryamuni 1–21                                                                                                                       | —                                 |
| 8.10  | Aryamuni 1–6                                                                                                                        | —                                 |
| 8.11  | Aryamuni 1–10                                                                                                                       | —                                 |
| 8.12  | Aryamuni 1–33                                                                                                                       | —                                 |
| 8.13  | Aryamuni 1–33                                                                                                                       | —                                 |
| 8.14  | Aryamuni 1–15                                                                                                                       | —                                 |
| 8.15  | Aryamuni 1–13                                                                                                                       | —                                 |
| 8.16  | Aryamuni 1–12                                                                                                                       | —                                 |
| 8.17  | Aryamuni 1–15                                                                                                                       | —                                 |
| 8.18  | Aryamuni 1–22                                                                                                                       | —                                 |
| 8.19  | Aryamuni 1–37                                                                                                                       | —                                 |
| 8.20  | Aryamuni 1–26                                                                                                                       | —                                 |
| 8.21  | Aryamuni 1–18                                                                                                                       | —                                 |
| 8.22  | Aryamuni 1–18                                                                                                                       | —                                 |
| 8.23  | Aryamuni 1–30                                                                                                                       | —                                 |
| 8.24  | Shivshankar 1–30                                                                                                                    | —                                 |
| 8.25  | Shivshankar 1–24                                                                                                                    | —                                 |
| 8.26  | Shivshankar 1–25                                                                                                                    | —                                 |
| 8.27  | Shivshankar 1–22                                                                                                                    | —                                 |
| 8.28  | Shivshankar 1–5                                                                                                                     | —                                 |
| 8.29  | Shivshankar 1–10                                                                                                                    | —                                 |
| 8.30  | —                                                                                                                                   | 1–4                               |
| 8.31  | Shivshankar 2–18                                                                                                                    | 1                                 |
| 8.32  | Aryamuni 30                                                                                                                         | 1–29                              |
| 8.33  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/52/1) 1–3, 7 · Trivedi 8–9                                     | 4–6, 10–19                        |
| 8.34  | Jvalaprasada 1                                                                                                                      | 2–18                              |
| 8.35  | Shivshankar 1–24                                                                                                                    | —                                 |
| 8.36  | —                                                                                                                                   | 1–7                               |
| 8.37  | —                                                                                                                                   | 1–7                               |
| 8.38  | Shivshankar 1–10                                                                                                                    | —                                 |
| 8.39  | Shivshankar 1–10                                                                                                                    | —                                 |
| 8.40  | —                                                                                                                                   | 1–12                              |
| 8.41  | Shivshankar 1–10                                                                                                                    | —                                 |
| 8.42  | Shivshankar 1–6                                                                                                                     | —                                 |
| 8.43  | Shivshankar 1–33                                                                                                                    | —                                 |
| 8.44  | Shivshankar 1–30                                                                                                                    | —                                 |
| 8.45  | Shivshankar 1–42                                                                                                                    | —                                 |
| 8.46  | Shivshankar 1–26                                                                                                                    | 27–33                             |
| 8.47  | Shivshankar 1–18                                                                                                                    | —                                 |
| 8.48  | Shivshankar 1–15                                                                                                                    | —                                 |
| 8.49  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/51/1) 1–2                                                      | 3–10                              |
| 8.50  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/51/3) 1 · Trivedi 2                                            | 3–10                              |
| 8.51  | Parallel 7, 10                                                                                                                      | 1–6, 8–9                          |
| 8.52  | Trivedi 9                                                                                                                           | 1–8, 10                           |
| 8.53  | Jvalaprasada 5                                                                                                                      | 1–4, 6–8                          |
| 8.54  | —                                                                                                                                   | 1–8                               |
| 8.55  | —                                                                                                                                   | 1–5                               |
| 8.56  | —                                                                                                                                   | 1–5                               |
| 8.57  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/143/9) 3                                                       | 1–2, 4                            |
| 8.58  | —                                                                                                                                   | 1–3                               |
| 8.59  | —                                                                                                                                   | 1–7                               |
| 8.60  | Shivshankar 1–20                                                                                                                    | —                                 |
| 8.61  | Shivshankar 1–18                                                                                                                    | —                                 |
| 8.62  | Shivshankar 1–12                                                                                                                    | —                                 |
| 8.63  | Shivshankar 1–12                                                                                                                    | —                                 |
| 8.64  | Shivshankar 1–12                                                                                                                    | —                                 |
| 8.65  | Shivshankar 2–12                                                                                                                    | 1                                 |
| 8.66  | Shivshankar 1–15                                                                                                                    | —                                 |
| 8.67  | Shivshankar 1–21                                                                                                                    | —                                 |
| 8.68  | Shivshankar 1–19                                                                                                                    | —                                 |
| 8.69  | Shivshankar 1–9 · [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/92/8) 11, 14–15, 18 · Trivedi 10, 13, 16–17  | 12                                |
| 8.70  | Shivshankar 1–15                                                                                                                    | —                                 |
| 8.71  | Shivshankar 1–15                                                                                                                    | —                                 |
| 8.72  | Shivshankar 1–3 · Parallel 12                                                                                                       | 4–11, 13–18                       |
| 8.73  | Shivshankar 1–18                                                                                                                    | —                                 |
| 8.74  | Shivshankar 1–15                                                                                                                    | —                                 |
| 8.75  | Shivshankar 1–16                                                                                                                    | —                                 |
| 8.76  | Shivshankar 1–11 · Trivedi 12                                                                                                       | —                                 |
| 8.77  | Shivshankar 1–3, 5–11                                                                                                               | 4                                 |
| 8.78  | Shivshankar 1–10                                                                                                                    | —                                 |
| 8.79  | Shivshankar 1–9                                                                                                                     | —                                 |
| 8.80  | Shivshankar 1–10                                                                                                                    | —                                 |
| 8.81  | Shivshankar 1–9                                                                                                                     | —                                 |
| 8.82  | Jvalaprasada 7                                                                                                                      | 1–6, 8–9                          |
| 8.83  | Jvalaprasada 1                                                                                                                      | 2–9                               |
| 8.84  | —                                                                                                                                   | 1–9                               |
| 8.85  | —                                                                                                                                   | 1–9                               |
| 8.86  | —                                                                                                                                   | 1–5                               |
| 8.87  | —                                                                                                                                   | 1–6                               |
| 8.88  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/49/4) 1–2                                                      | 3–6                               |
| 8.89  | Parallel 1–3                                                                                                                        | 4–7                               |
| 8.90  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/104/3) 1 · Trivedi 2                                           | 3–6                               |
| 8.91  | —                                                                                                                                   | 1–7                               |
| 8.92  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/110/2) 20–21, 28, 30 · Jvalaprasada 1, 7, 22 · Trivedi 19, 29  | 2–6, 8–18, 23–27, 31–33           |
| 8.93  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/7/1) 1–5, 7–8, 19 · Trivedi 6, 9 · Jvalaprasada 13, 28, 31, 34 | 10–12, 14–18, 20–27, 29–30, 32–33 |
| 8.94  | Jvalaprasada 1, 4                                                                                                                   | 2–3, 5–12                         |
| 8.95  | Jvalaprasada 4                                                                                                                      | 1–3, 5–9                          |
| 8.96  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/137/7) 13–15, 17 · Jvalaprasada 7 · Trivedi 16                 | 1–6, 8–12, 18–21                  |
| 8.97  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/55/2) 1–2, 10–13 · Jvalaprasada 4                              | 3, 5–9, 14–15                     |
| 8.98  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/62/5) 1–2, 4–12 · Trivedi 3                                    | —                                 |
| 8.99  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/58/1) 3–7                                                      | 1–2, 8                            |
| 8.100 | —                                                                                                                                   | 1–12                              |
| 8.101 | Parallel 9, 12 · Dayananda 1 · Trivedi 11                                                                                           | 2–8, 10, 13–16                    |
| 8.102 | Jvalaprasada 4, 7, 13                                                                                                               | 1–3, 5–6, 8–12, 14–22             |
| 8.103 | Jvalaprasada 8                                                                                                                      | 1–7, 9–14                         |

</details>

<details><summary>Mandala 9 · sources by sukta</summary>

| Sukta | Hindi source and mantra numbers | Awaiting Hindi |
| ----- | ------------------------------- | -------------- |
| 9.1   | Aryamuni 1–10                   | —              |
| 9.2   | Aryamuni 1–10                   | —              |
| 9.3   | Aryamuni 1–10                   | —              |
| 9.4   | Aryamuni 1–10                   | —              |
| 9.5   | Aryamuni 1–11                   | —              |
| 9.6   | Aryamuni 1–9                    | —              |
| 9.7   | Aryamuni 1–9                    | —              |
| 9.8   | Aryamuni 1–9                    | —              |
| 9.9   | Aryamuni 1–9                    | —              |
| 9.10  | Aryamuni 1–9                    | —              |
| 9.11  | Aryamuni 1–9                    | —              |
| 9.12  | Aryamuni 1–9                    | —              |
| 9.13  | Aryamuni 1–9                    | —              |
| 9.14  | Aryamuni 1–8                    | —              |
| 9.15  | Aryamuni 1–8                    | —              |
| 9.16  | Aryamuni 1–8                    | —              |
| 9.17  | Aryamuni 1–8                    | —              |
| 9.18  | Aryamuni 1–7                    | —              |
| 9.19  | Aryamuni 1–7                    | —              |
| 9.20  | Aryamuni 1–7                    | —              |
| 9.21  | Aryamuni 1–7                    | —              |
| 9.22  | Aryamuni 1–7                    | —              |
| 9.23  | Aryamuni 1–7                    | —              |
| 9.24  | Aryamuni 1–7                    | —              |
| 9.25  | Aryamuni 1–6                    | —              |
| 9.26  | Aryamuni 1–6                    | —              |
| 9.27  | Aryamuni 1–6                    | —              |
| 9.28  | Aryamuni 1–6                    | —              |
| 9.29  | Aryamuni 1–6                    | —              |
| 9.30  | Aryamuni 1–6                    | —              |
| 9.31  | Aryamuni 1–6                    | —              |
| 9.32  | Aryamuni 1–6                    | —              |
| 9.33  | Aryamuni 1–6                    | —              |
| 9.34  | Aryamuni 1–6                    | —              |
| 9.35  | Aryamuni 1–6                    | —              |
| 9.36  | Aryamuni 1–6                    | —              |
| 9.37  | Aryamuni 1–6                    | —              |
| 9.38  | Aryamuni 1–6                    | —              |
| 9.39  | Aryamuni 1–6                    | —              |
| 9.40  | Aryamuni 1–6                    | —              |
| 9.41  | Aryamuni 1–6                    | —              |
| 9.42  | Aryamuni 1–6                    | —              |
| 9.43  | Aryamuni 1–6                    | —              |
| 9.44  | Aryamuni 1–6                    | —              |
| 9.45  | Aryamuni 1–6                    | —              |
| 9.46  | Aryamuni 1–6                    | —              |
| 9.47  | Aryamuni 1–5                    | —              |
| 9.48  | Aryamuni 1–5                    | —              |
| 9.49  | Aryamuni 1–5                    | —              |
| 9.50  | Aryamuni 1–5                    | —              |
| 9.51  | Aryamuni 1–5                    | —              |
| 9.52  | Aryamuni 1–5                    | —              |
| 9.53  | Aryamuni 1–4                    | —              |
| 9.54  | Aryamuni 1–4                    | —              |
| 9.55  | Aryamuni 1–4                    | —              |
| 9.56  | Aryamuni 1–4                    | —              |
| 9.57  | Aryamuni 1–4                    | —              |
| 9.58  | Aryamuni 1–4                    | —              |
| 9.59  | Aryamuni 1–4                    | —              |
| 9.60  | Aryamuni 1–4                    | —              |
| 9.61  | Aryamuni 1–30                   | —              |
| 9.62  | Aryamuni 1–30                   | —              |
| 9.63  | Aryamuni 1–30                   | —              |
| 9.64  | Aryamuni 1–30                   | —              |
| 9.65  | Aryamuni 1–30                   | —              |
| 9.66  | Aryamuni 1–30                   | —              |
| 9.67  | Aryamuni 1–32                   | —              |
| 9.68  | Aryamuni 1–10                   | —              |
| 9.69  | Aryamuni 1–10                   | —              |
| 9.70  | Aryamuni 1–10                   | —              |
| 9.71  | Aryamuni 1–9                    | —              |
| 9.72  | Aryamuni 1–9                    | —              |
| 9.73  | Aryamuni 1–9                    | —              |
| 9.74  | Aryamuni 1–9                    | —              |
| 9.75  | Aryamuni 1–5                    | —              |
| 9.76  | Aryamuni 1–5                    | —              |
| 9.77  | Aryamuni 1–5                    | —              |
| 9.78  | Aryamuni 1–5                    | —              |
| 9.79  | Aryamuni 1–5                    | —              |
| 9.80  | Aryamuni 1–5                    | —              |
| 9.81  | Aryamuni 1–5                    | —              |
| 9.82  | Aryamuni 1–5                    | —              |
| 9.83  | Aryamuni 1–5                    | —              |
| 9.84  | Aryamuni 1–5                    | —              |
| 9.85  | Aryamuni 1–12                   | —              |
| 9.86  | Aryamuni 1–48                   | —              |
| 9.87  | Aryamuni 1–9                    | —              |
| 9.88  | Aryamuni 1–8                    | —              |
| 9.89  | Aryamuni 1–7                    | —              |
| 9.90  | Aryamuni 1–6                    | —              |
| 9.91  | Aryamuni 1–6                    | —              |
| 9.92  | Aryamuni 1–6                    | —              |
| 9.93  | Aryamuni 1–5                    | —              |
| 9.94  | Aryamuni 1–5                    | —              |
| 9.95  | Aryamuni 1–5                    | —              |
| 9.96  | Aryamuni 1–24                   | —              |
| 9.97  | Aryamuni 1–58                   | —              |
| 9.98  | Aryamuni 1–12                   | —              |
| 9.99  | Aryamuni 1–8                    | —              |
| 9.100 | Aryamuni 1–9                    | —              |
| 9.101 | Aryamuni 1–16                   | —              |
| 9.102 | Aryamuni 1–8                    | —              |
| 9.103 | Aryamuni 1–6                    | —              |
| 9.104 | Aryamuni 1–6                    | —              |
| 9.105 | Aryamuni 1–6                    | —              |
| 9.106 | Aryamuni 1–14                   | —              |
| 9.107 | Aryamuni 1–26                   | —              |
| 9.108 | Aryamuni 1–16                   | —              |
| 9.109 | Aryamuni 1–22                   | —              |
| 9.110 | Aryamuni 1–12                   | —              |
| 9.111 | Aryamuni 1–3                    | —              |
| 9.112 | Aryamuni 1–4                    | —              |
| 9.113 | Aryamuni 1–11                   | —              |
| 9.114 | Aryamuni 1–4                    | —              |

</details>

<details><summary>Mandala 10 · sources by sukta</summary>

| Sukta  | Hindi source and mantra numbers                                                                                                                 | Awaiting Hindi                                                 |
| ------ | ----------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------- |
| 10.1   | Dayananda 1                                                                                                                                     | 2–7                                                            |
| 10.2   | —                                                                                                                                               | 1–7                                                            |
| 10.3   | —                                                                                                                                               | 1–7                                                            |
| 10.4   | —                                                                                                                                               | 1–7                                                            |
| 10.5   | —                                                                                                                                               | 1–7                                                            |
| 10.6   | —                                                                                                                                               | 1–7                                                            |
| 10.7   | —                                                                                                                                               | 1–7                                                            |
| 10.8   | Dayananda 6                                                                                                                                     | 1–5, 7–9                                                       |
| 10.9   | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/5/1) 1–5, 7–9 · Trivedi 6                                                   | —                                                              |
| 10.10  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/5) 5–6, 8 · Trivedi 7, 10–11                                             | 1–4, 9, 12–14                                                  |
| 10.11  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/23) 6, 8–9 · Trivedi 3                                                   | 1–2, 4–5, 7                                                    |
| 10.12  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/30) 2, 7, 9 · Trivedi 1, 3, 5–6, 8                                       | 4                                                              |
| 10.13  | Bhūmikā 1                                                                                                                                       | 2–5                                                            |
| 10.14  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/58) 6, 9                                                                 | 1–5, 7–8, 10–16                                                |
| 10.15  | Parallel 2 · Dayananda 1, 4–6, 13 · Trivedi 3, 7                                                                                                | 8–12, 14                                                       |
| 10.16  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/3/55) 6 · Dayananda 12                                                     | 1–5, 7–11, 13–14                                               |
| 10.17  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/2/54) 3, 6 · Trivedi 5                                                     | 1–2, 4, 7–14                                                   |
| 10.18  | Bhūmikā 8 · Dayananda 4                                                                                                                         | 1–3, 5–7, 9–14                                                 |
| 10.19  | —                                                                                                                                               | 1–8                                                            |
| 10.20  | —                                                                                                                                               | 1–10                                                           |
| 10.21  | —                                                                                                                                               | 1–8                                                            |
| 10.22  | —                                                                                                                                               | 1–15                                                           |
| 10.23  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/73/4) 3, 5 · Trivedi 4                                                     | 1–2, 6–7                                                       |
| 10.24  | —                                                                                                                                               | 1–6                                                            |
| 10.25  | —                                                                                                                                               | 1–11                                                           |
| 10.26  | —                                                                                                                                               | 1–9                                                            |
| 10.27  | —                                                                                                                                               | 1–24                                                           |
| 10.28  | —                                                                                                                                               | 1–12                                                           |
| 10.29  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/76/2) 2, 4–5, 7 · Trivedi 1, 3, 6, 8                                       | —                                                              |
| 10.30  | —                                                                                                                                               | 1–15                                                           |
| 10.31  | —                                                                                                                                               | 1–11                                                           |
| 10.32  | —                                                                                                                                               | 1–9                                                            |
| 10.33  | —                                                                                                                                               | 1–9                                                            |
| 10.34  | —                                                                                                                                               | 1–14                                                           |
| 10.35  | Dayananda 13                                                                                                                                    | 1–12, 14                                                       |
| 10.36  | Parallel 12                                                                                                                                     | 1–11, 13–14                                                    |
| 10.37  | Parallel 1                                                                                                                                      | 2–12                                                           |
| 10.38  | —                                                                                                                                               | 1–5                                                            |
| 10.39  | —                                                                                                                                               | 1–14                                                           |
| 10.40  | Bhūmikā 2                                                                                                                                       | 1, 3–14                                                        |
| 10.41  | —                                                                                                                                               | 1–3                                                            |
| 10.42  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/89/1) 1–4, 6–7, 10 · Trivedi 8, 11                                         | 5, 9                                                           |
| 10.43  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/17/5) 5–6, 10 · Trivedi 1–2, 4, 7–9, 11                                    | 3                                                              |
| 10.44  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/94/1) 1, 3, 5, 8, 10 · Trivedi 2, 6–7, 9, 11                               | 4                                                              |
| 10.45  | Parallel 1–3, 9, 11 · Dayananda 5–6, 12                                                                                                         | 4, 7–8, 10                                                     |
| 10.46  | Dayananda 7                                                                                                                                     | 1–6, 8–10                                                      |
| 10.47  | —                                                                                                                                               | 1–8                                                            |
| 10.48  | —                                                                                                                                               | 1–11                                                           |
| 10.49  | —                                                                                                                                               | 1–11                                                           |
| 10.50  | Dayananda 1                                                                                                                                     | 2–7                                                            |
| 10.51  | —                                                                                                                                               | 1–9                                                            |
| 10.52  | [Parallel](https://vedicscriptures.github.io/rigveda/3/9/9) 6                                                                                   | 1–5                                                            |
| 10.53  | —                                                                                                                                               | 1–11                                                           |
| 10.54  | —                                                                                                                                               | 1–6                                                            |
| 10.55  | Jvalaprasada 5                                                                                                                                  | 1–4, 6–8                                                       |
| 10.56  | —                                                                                                                                               | 1–7                                                            |
| 10.57  | Parallel 6 · Dayananda 5                                                                                                                        | 1–4                                                            |
| 10.58  | —                                                                                                                                               | 1–12                                                           |
| 10.59  | Bhūmikā 6–7                                                                                                                                     | 1–5, 8–10                                                      |
| 10.60  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/13/6) 12                                                                    | 1–11                                                           |
| 10.61  | —                                                                                                                                               | 1–27                                                           |
| 10.62  | Bhūmikā 1                                                                                                                                       | 2–11                                                           |
| 10.63  | Parallel 10                                                                                                                                     | 1–9, 11–17                                                     |
| 10.64  | —                                                                                                                                               | 1–17                                                           |
| 10.65  | Bhūmikā 6                                                                                                                                       | 1–5, 7–15                                                      |
| 10.66  | —                                                                                                                                               | 1–15                                                           |
| 10.67  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/91/1) 1–3, 5, 7–10, 12 · Trivedi 4, 6                                      | 11                                                             |
| 10.68  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/16/1) 1, 6, 8–12 · Trivedi 5, 7                                            | 2–4                                                            |
| 10.69  | —                                                                                                                                               | 1–12                                                           |
| 10.70  | —                                                                                                                                               | 1–11                                                           |
| 10.71  | Bhūmikā 4–5                                                                                                                                     | 1–3, 6–11                                                      |
| 10.72  | —                                                                                                                                               | 1–9                                                            |
| 10.73  | Parallel 1 · Jvalaprasada 9                                                                                                                     | 2–8, 10–11                                                     |
| 10.74  | —                                                                                                                                               | 1–6                                                            |
| 10.75  | —                                                                                                                                               | 1–9                                                            |
| 10.76  | —                                                                                                                                               | 1–8                                                            |
| 10.77  | —                                                                                                                                               | 1–8                                                            |
| 10.78  | —                                                                                                                                               | 1–8                                                            |
| 10.79  | —                                                                                                                                               | 1–7                                                            |
| 10.80  | —                                                                                                                                               | 1–7                                                            |
| 10.81  | Bhūmikā 1–3 · Parallel 4, 7 · Dayananda 5                                                                                                       | 6                                                              |
| 10.82  | Parallel 6–7 · Dayananda 2–4                                                                                                                    | 1, 5                                                           |
| 10.83  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/32/3) 3                                                                     | 1–2, 4–7                                                       |
| 10.84  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/31/2) 2, 5                                                                  | 1, 3–4, 6–7                                                    |
| 10.85  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/14/1/1) 1–2, 7–9, 12, 16, 25, 28, 39 · Bhūmikā 36, 40, 42, 45 · Trivedi 4, 41 | 3, 5–6, 10–11, 13–15, 17–24, 26–27, 29–35, 37–38, 43–44, 46–47 |
| 10.86  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/1) 1–3, 5–6, 8–9, 11, 15–16, 18–21, 23 · Trivedi 4, 7, 10, 12, 14, 22  | 13, 17                                                         |
| 10.87  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/3/1) 1, 9–10, 13, 16 · Dayananda 22                                         | 2–8, 11–12, 14–15, 17–21, 23–25                                |
| 10.88  | Bhūmikā 15                                                                                                                                      | 1–14, 16–19                                                    |
| 10.89  | [Parallel](https://vedicscriptures.github.io/rigveda/3/30/22) 18                                                                                | 1–17                                                           |
| 10.90  | Bhūmikā 1–2, 4–12, 14–16 · Parallel 3, 13                                                                                                       | —                                                              |
| 10.91  | [Parallel](https://vedicscriptures.github.io/rigveda/2/1/2) 10, 14 · Dayananda 15                                                               | 1–9, 11–13                                                     |
| 10.92  | —                                                                                                                                               | 1–15                                                           |
| 10.93  | —                                                                                                                                               | 1–15                                                           |
| 10.94  | —                                                                                                                                               | 1–14                                                           |
| 10.95  | —                                                                                                                                               | 1–18                                                           |
| 10.96  | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/30/1) 1, 3–6, 8, 11–12 · Trivedi 2, 7, 9–10, 13                            | —                                                              |
| 10.97  | Parallel 4–5, 8, 11–13, 17 · Dayananda 1–3, 6, 14–15, 19, 21, 23                                                                                | 7, 9–10, 16, 18, 20, 22                                        |
| 10.98  | —                                                                                                                                               | 1–12                                                           |
| 10.99  | —                                                                                                                                               | 1–12                                                           |
| 10.100 | —                                                                                                                                               | 1–12                                                           |
| 10.101 | Bhūmikā 3 · Parallel 4, 12                                                                                                                      | 1–2, 5–11                                                      |
| 10.102 | —                                                                                                                                               | 1–12                                                           |
| 10.103 | Parallel 2–3, 6, 9, 12 · Dayananda 1, 5, 8, 11, 13                                                                                              | 4, 7, 10                                                       |
| 10.104 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/33/1) 2–3, 11 · Trivedi 4                                                  | 1, 5–10                                                        |
| 10.105 | —                                                                                                                                               | 1–11                                                           |
| 10.106 | —                                                                                                                                               | 1–11                                                           |
| 10.107 | —                                                                                                                                               | 1–11                                                           |
| 10.108 | —                                                                                                                                               | 1–11                                                           |
| 10.109 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/17/5) 5 · Trivedi 2                                                         | 1, 3–4, 6–7                                                    |
| 10.110 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/12/1) 1, 4–7, 9–10 · Dayananda 2–3, 11                                      | 8                                                              |
| 10.111 | —                                                                                                                                               | 1–10                                                           |
| 10.112 | —                                                                                                                                               | 1–10                                                           |
| 10.113 | —                                                                                                                                               | 1–10                                                           |
| 10.114 | —                                                                                                                                               | 1–10                                                           |
| 10.115 | —                                                                                                                                               | 1–9                                                            |
| 10.116 | —                                                                                                                                               | 1–9                                                            |
| 10.117 | —                                                                                                                                               | 1–9                                                            |
| 10.118 | —                                                                                                                                               | 1–9                                                            |
| 10.119 | —                                                                                                                                               | 1–13                                                           |
| 10.120 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/107/5) 2, 5 · Dayananda 1                                                  | 3–4, 6–9                                                       |
| 10.121 | Bhūmikā 1 · Parallel 2–4, 8                                                                                                                     | 5–7, 9–10                                                      |
| 10.122 | —                                                                                                                                               | 1–8                                                            |
| 10.123 | Trivedi 6                                                                                                                                       | 1–5, 7–8                                                       |
| 10.124 | —                                                                                                                                               | 1–9                                                            |
| 10.125 | Trivedi 1, 6                                                                                                                                    | 2–5, 7–8                                                       |
| 10.126 | [Parallel](https://vedicscriptures.github.io/rigveda/4/12/6) 8                                                                                  | 1–7                                                            |
| 10.127 | —                                                                                                                                               | 1–8                                                            |
| 10.128 | Trivedi 1 · Dayananda 9                                                                                                                         | 2–8                                                            |
| 10.129 | Bhūmikā 1, 7 · Sapre 2–6                                                                                                                        | —                                                              |
| 10.130 | Bhūmikā 3 · Dayananda 7                                                                                                                         | 1–2, 4–6                                                       |
| 10.131 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/125/2) 2–5 · Dayananda 6–7                                                 | 1                                                              |
| 10.132 | —                                                                                                                                               | 1–7                                                            |
| 10.133 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/95/2) 1–2 · Trivedi 3                                                      | 4–7                                                            |
| 10.134 | Jvalaprasada 1                                                                                                                                  | 2–7                                                            |
| 10.135 | —                                                                                                                                               | 1–7                                                            |
| 10.136 | —                                                                                                                                               | 1–7                                                            |
| 10.137 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/13/1) 1                                                                     | 2–7                                                            |
| 10.138 | —                                                                                                                                               | 1–6                                                            |
| 10.139 | Dayananda 1                                                                                                                                     | 2–6                                                            |
| 10.140 | Parallel 1–2, 4–5 · Dayananda 3, 6                                                                                                              | —                                                              |
| 10.141 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/20/7) 5                                                                     | 1–4, 6                                                         |
| 10.142 | —                                                                                                                                               | 1–8                                                            |
| 10.143 | —                                                                                                                                               | 1–6                                                            |
| 10.144 | —                                                                                                                                               | 1–6                                                            |
| 10.145 | —                                                                                                                                               | 1–6                                                            |
| 10.146 | —                                                                                                                                               | 1–6                                                            |
| 10.147 | —                                                                                                                                               | 1–5                                                            |
| 10.148 | —                                                                                                                                               | 1–5                                                            |
| 10.149 | —                                                                                                                                               | 1–5                                                            |
| 10.150 | —                                                                                                                                               | 1–5                                                            |
| 10.151 | —                                                                                                                                               | 1–5                                                            |
| 10.152 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/21/3) 3 · Dayananda 4                                                       | 1–2, 5                                                         |
| 10.153 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/93/4) 1–4 · Trivedi 5                                                      | —                                                              |
| 10.154 | Trivedi 1–3, 5                                                                                                                                  | 4                                                              |
| 10.155 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/137/1) 4 · Dayananda 5                                                     | 1–3                                                            |
| 10.156 | —                                                                                                                                               | 1–5                                                            |
| 10.157 | —                                                                                                                                               | 1–5                                                            |
| 10.158 | —                                                                                                                                               | 1–5                                                            |
| 10.159 | —                                                                                                                                               | 1–6                                                            |
| 10.160 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/1) 1–5                                                                  | —                                                              |
| 10.161 | Trivedi 2                                                                                                                                       | 1, 3–5                                                         |
| 10.162 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/12) 2–3, 5–6 · Trivedi 1, 4                                             | —                                                              |
| 10.163 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/33/1) 1–2                                                                   | 3–6                                                            |
| 10.164 | —                                                                                                                                               | 1–5                                                            |
| 10.165 | Trivedi 1                                                                                                                                       | 2–5                                                            |
| 10.166 | —                                                                                                                                               | 1–5                                                            |
| 10.167 | —                                                                                                                                               | 1–4                                                            |
| 10.168 | —                                                                                                                                               | 1–4                                                            |
| 10.169 | —                                                                                                                                               | 1–4                                                            |
| 10.170 | Parallel 1                                                                                                                                      | 2–4                                                            |
| 10.171 | —                                                                                                                                               | 1–4                                                            |
| 10.172 | Jvalaprasada 1                                                                                                                                  | 2–4                                                            |
| 10.173 | Trivedi 5                                                                                                                                       | 1–4, 6                                                         |
| 10.174 | —                                                                                                                                               | 1–5                                                            |
| 10.175 | —                                                                                                                                               | 1–4                                                            |
| 10.176 | —                                                                                                                                               | 1–4                                                            |
| 10.177 | [Parallel](https://vedicscriptures.github.io/rigveda/1/164/31) 3                                                                                | 1–2                                                            |
| 10.178 | —                                                                                                                                               | 1–3                                                            |
| 10.179 | Trivedi 2                                                                                                                                       | 1, 3                                                           |
| 10.180 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/84/2) 3 · Dayananda 2                                                       | 1                                                              |
| 10.181 | Jvalaprasada 1                                                                                                                                  | 2–3                                                            |
| 10.182 | —                                                                                                                                               | 1–3                                                            |
| 10.183 | —                                                                                                                                               | 1–3                                                            |
| 10.184 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/25/5) 1                                                                     | 2–3                                                            |
| 10.185 | Parallel 1–2                                                                                                                                    | 3                                                              |
| 10.186 | —                                                                                                                                               | 1–3                                                            |
| 10.187 | [Parallel](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/34/1) 1–2, 4–5                                                              | 3                                                              |
| 10.188 | —                                                                                                                                               | 1–3                                                            |
| 10.189 | Bhūmikā 1 · Parallel 2 · Dayananda 3                                                                                                            | —                                                              |
| 10.190 | —                                                                                                                                               | 1–3                                                            |
| 10.191 | Trivedi 1, 4                                                                                                                                    | 2–3                                                            |

</details>

<details><summary>Individual Bhūmikā citations and parallel passages</summary>

| Rigveda mantra | Published Hindi source                                                                              |
| -------------- | --------------------------------------------------------------------------------------------------- |
| 8.33.1         | [atharvaveda/shaunaka/20/52/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/52/1/)     |
| 8.33.2         | [atharvaveda/shaunaka/20/52/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/52/2/)     |
| 8.33.3         | [atharvaveda/shaunaka/20/57/16](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/57/16/)   |
| 8.33.7         | [atharvaveda/shaunaka/20/53/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/53/1/)     |
| 8.49.1         | [atharvaveda/shaunaka/20/51/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/51/1/)     |
| 8.49.2         | [atharvaveda/shaunaka/20/51/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/51/2/)     |
| 8.50.1         | [atharvaveda/shaunaka/20/51/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/51/3/)     |
| 8.51.7         | yajurveda/3/34                                                                                      |
| 8.51.10        | [atharvaveda/shaunaka/20/119/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/119/2/)   |
| 8.57.3         | [atharvaveda/shaunaka/20/143/9](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/143/9/)   |
| 8.69.11        | [atharvaveda/shaunaka/20/92/8](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/92/8/)     |
| 8.69.14        | [atharvaveda/shaunaka/20/92/11](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/92/11/)   |
| 8.69.15        | [atharvaveda/shaunaka/20/92/12](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/92/12/)   |
| 8.69.18        | [atharvaveda/shaunaka/20/92/15](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/92/15/)   |
| 8.72.12        | yajurveda/33/19                                                                                     |
| 8.88.1         | [atharvaveda/shaunaka/20/49/4](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/49/4/)     |
| 8.88.2         | [atharvaveda/shaunaka/20/9/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/9/2/)       |
| 8.89.1         | yajurveda/20/30                                                                                     |
| 8.89.2         | yajurveda/33/95                                                                                     |
| 8.89.3         | yajurveda/33/96                                                                                     |
| 8.90.1         | [atharvaveda/shaunaka/20/104/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/104/3/)   |
| 8.92.20        | [atharvaveda/shaunaka/20/110/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/110/2/)   |
| 8.92.21        | [atharvaveda/shaunaka/20/110/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/110/3/)   |
| 8.92.28        | [atharvaveda/shaunaka/20/60/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/60/1/)     |
| 8.92.30        | [atharvaveda/shaunaka/20/60/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/60/3/)     |
| 8.93.1         | [atharvaveda/shaunaka/20/7/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/7/1/)       |
| 8.93.2         | [atharvaveda/shaunaka/20/7/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/7/2/)       |
| 8.93.3         | [atharvaveda/shaunaka/20/7/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/7/3/)       |
| 8.93.4         | [atharvaveda/shaunaka/20/112/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/112/1/)   |
| 8.93.5         | [atharvaveda/shaunaka/20/112/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/112/2/)   |
| 8.93.7         | [atharvaveda/shaunaka/20/47/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/47/1/)     |
| 8.93.8         | [atharvaveda/shaunaka/20/47/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/47/2/)     |
| 8.93.19        | yajurveda/36/7                                                                                      |
| 8.96.13        | [atharvaveda/shaunaka/20/137/7](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/137/7/)   |
| 8.96.14        | [atharvaveda/shaunaka/20/137/8](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/137/8/)   |
| 8.96.15        | [atharvaveda/shaunaka/20/137/9](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/137/9/)   |
| 8.96.17        | [atharvaveda/shaunaka/20/137/11](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/137/11/) |
| 8.97.1         | [atharvaveda/shaunaka/20/55/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/55/2/)     |
| 8.97.2         | [atharvaveda/shaunaka/20/55/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/55/3/)     |
| 8.97.10        | [atharvaveda/shaunaka/20/54/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/54/1/)     |
| 8.97.11        | [atharvaveda/shaunaka/20/54/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/54/2/)     |
| 8.97.12        | [atharvaveda/shaunaka/20/54/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/54/3/)     |
| 8.97.13        | [atharvaveda/shaunaka/20/55/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/55/1/)     |
| 8.98.1         | [atharvaveda/shaunaka/20/62/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/62/5/)     |
| 8.98.2         | [atharvaveda/shaunaka/20/62/6](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/62/6/)     |
| 8.98.4         | [atharvaveda/shaunaka/20/64/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/64/1/)     |
| 8.98.5         | [atharvaveda/shaunaka/20/64/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/64/2/)     |
| 8.98.6         | [atharvaveda/shaunaka/20/64/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/64/3/)     |
| 8.98.7         | [atharvaveda/shaunaka/20/100/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/100/1/)   |
| 8.98.8         | [atharvaveda/shaunaka/20/100/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/100/2/)   |
| 8.98.9         | [atharvaveda/shaunaka/20/100/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/100/3/)   |
| 8.98.10        | [atharvaveda/shaunaka/20/108/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/108/1/)   |
| 8.98.11        | [atharvaveda/shaunaka/20/108/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/108/2/)   |
| 8.98.12        | [atharvaveda/shaunaka/20/108/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/108/3/)   |
| 8.99.3         | [atharvaveda/shaunaka/20/58/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/58/1/)     |
| 8.99.4         | [atharvaveda/shaunaka/20/58/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/58/2/)     |
| 8.99.5         | [atharvaveda/shaunaka/20/105/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/105/1/)   |
| 8.99.6         | [atharvaveda/shaunaka/20/105/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/105/2/)   |
| 8.99.7         | [atharvaveda/shaunaka/20/105/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/105/3/)   |
| 8.101.9        | yajurveda/33/85                                                                                     |
| 8.101.12       | [atharvaveda/shaunaka/20/58/4](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/58/4/)     |
| 10.9.1         | [atharvaveda/shaunaka/1/5/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/5/1/)         |
| 10.9.2         | [atharvaveda/shaunaka/1/5/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/5/2/)         |
| 10.9.3         | [atharvaveda/shaunaka/1/5/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/5/3/)         |
| 10.9.4         | [atharvaveda/shaunaka/1/6/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/6/1/)         |
| 10.9.5         | [atharvaveda/shaunaka/1/5/4](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/5/4/)         |
| 10.9.7         | [rigveda/1/23/21](https://vedicscriptures.github.io/rigveda/1/23/21/)                               |
| 10.9.8         | [rigveda/1/23/22](https://vedicscriptures.github.io/rigveda/1/23/22/)                               |
| 10.9.9         | [rigveda/1/23/23](https://vedicscriptures.github.io/rigveda/1/23/23/)                               |
| 10.10.5        | [atharvaveda/shaunaka/18/1/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/5/)       |
| 10.10.6        | [atharvaveda/shaunaka/18/1/7](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/7/)       |
| 10.10.8        | [atharvaveda/shaunaka/18/1/9](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/9/)       |
| 10.11.6        | [atharvaveda/shaunaka/18/1/23](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/23/)     |
| 10.11.8        | [atharvaveda/shaunaka/18/1/26](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/26/)     |
| 10.11.9        | [atharvaveda/shaunaka/18/1/25](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/25/)     |
| 10.12.2        | [atharvaveda/shaunaka/18/1/30](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/30/)     |
| 10.12.7        | [atharvaveda/shaunaka/18/1/35](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/35/)     |
| 10.12.9        | [atharvaveda/shaunaka/18/1/25](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/25/)     |
| 10.13.1        | Bhūmikā                                                                                             |
| 10.14.6        | [atharvaveda/shaunaka/18/1/58](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/58/)     |
| 10.14.9        | [atharvaveda/shaunaka/18/1/55](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/1/55/)     |
| 10.15.2        | yajurveda/19/68                                                                                     |
| 10.16.6        | [atharvaveda/shaunaka/18/3/55](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/3/55/)     |
| 10.17.3        | [atharvaveda/shaunaka/18/2/54](https://vedicscriptures.github.io/atharvaveda/shaunaka/18/2/54/)     |
| 10.17.6        | [atharvaveda/shaunaka/7/9/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/9/1/)         |
| 10.18.8        | Bhūmikā                                                                                             |
| 10.23.3        | [atharvaveda/shaunaka/20/73/4](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/73/4/)     |
| 10.23.5        | [atharvaveda/shaunaka/20/73/6](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/73/6/)     |
| 10.29.2        | [atharvaveda/shaunaka/20/76/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/76/2/)     |
| 10.29.4        | [atharvaveda/shaunaka/20/76/4](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/76/4/)     |
| 10.29.5        | [atharvaveda/shaunaka/20/76/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/76/5/)     |
| 10.29.7        | [atharvaveda/shaunaka/20/76/7](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/76/7/)     |
| 10.36.12       | yajurveda/33/17                                                                                     |
| 10.37.1        | yajurveda/4/35                                                                                      |
| 10.40.2        | Bhūmikā                                                                                             |
| 10.42.1        | [atharvaveda/shaunaka/20/89/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/89/1/)     |
| 10.42.2        | [atharvaveda/shaunaka/20/89/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/89/2/)     |
| 10.42.3        | [atharvaveda/shaunaka/20/89/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/89/3/)     |
| 10.42.4        | [atharvaveda/shaunaka/20/89/4](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/89/4/)     |
| 10.42.6        | [atharvaveda/shaunaka/20/89/6](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/89/6/)     |
| 10.42.7        | [atharvaveda/shaunaka/20/89/7](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/89/7/)     |
| 10.42.10       | [atharvaveda/shaunaka/20/17/10](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/17/10/)   |
| 10.43.5        | [atharvaveda/shaunaka/20/17/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/17/5/)     |
| 10.43.6        | [atharvaveda/shaunaka/20/17/6](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/17/6/)     |
| 10.43.10       | [atharvaveda/shaunaka/20/17/10](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/17/10/)   |
| 10.44.1        | [atharvaveda/shaunaka/20/94/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/94/1/)     |
| 10.44.3        | [atharvaveda/shaunaka/20/94/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/94/3/)     |
| 10.44.5        | [atharvaveda/shaunaka/20/94/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/94/5/)     |
| 10.44.8        | [atharvaveda/shaunaka/20/94/8](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/94/8/)     |
| 10.44.10       | [atharvaveda/shaunaka/20/17/10](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/17/10/)   |
| 10.45.1        | yajurveda/12/18                                                                                     |
| 10.45.2        | yajurveda/12/19                                                                                     |
| 10.45.3        | yajurveda/12/20                                                                                     |
| 10.45.9        | yajurveda/12/26                                                                                     |
| 10.45.11       | yajurveda/12/28                                                                                     |
| 10.52.6        | [rigveda/3/9/9](https://vedicscriptures.github.io/rigveda/3/9/9/)                                   |
| 10.57.6        | yajurveda/3/56                                                                                      |
| 10.59.6        | Bhūmikā                                                                                             |
| 10.59.7        | Bhūmikā                                                                                             |
| 10.60.12       | [atharvaveda/shaunaka/4/13/6](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/13/6/)       |
| 10.62.1        | Bhūmikā                                                                                             |
| 10.63.10       | yajurveda/21/6                                                                                      |
| 10.65.6        | Bhūmikā                                                                                             |
| 10.67.1        | [atharvaveda/shaunaka/20/91/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/91/1/)     |
| 10.67.2        | [atharvaveda/shaunaka/20/91/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/91/2/)     |
| 10.67.3        | [atharvaveda/shaunaka/20/91/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/91/3/)     |
| 10.67.5        | [atharvaveda/shaunaka/20/91/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/91/5/)     |
| 10.67.7        | [atharvaveda/shaunaka/20/91/7](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/91/7/)     |
| 10.67.8        | [atharvaveda/shaunaka/20/91/8](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/91/8/)     |
| 10.67.9        | [atharvaveda/shaunaka/20/91/9](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/91/9/)     |
| 10.67.10       | [atharvaveda/shaunaka/20/91/10](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/91/10/)   |
| 10.67.12       | [atharvaveda/shaunaka/20/91/12](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/91/12/)   |
| 10.68.1        | [atharvaveda/shaunaka/20/16/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/16/1/)     |
| 10.68.6        | [atharvaveda/shaunaka/20/16/6](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/16/6/)     |
| 10.68.8        | [atharvaveda/shaunaka/20/16/8](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/16/8/)     |
| 10.68.9        | [atharvaveda/shaunaka/20/16/9](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/16/9/)     |
| 10.68.10       | [atharvaveda/shaunaka/20/16/10](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/16/10/)   |
| 10.68.11       | [atharvaveda/shaunaka/20/16/11](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/16/11/)   |
| 10.68.12       | [atharvaveda/shaunaka/20/16/12](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/16/12/)   |
| 10.71.4        | Bhūmikā                                                                                             |
| 10.71.5        | Bhūmikā                                                                                             |
| 10.73.1        | yajurveda/33/64                                                                                     |
| 10.81.1        | Bhūmikā                                                                                             |
| 10.81.2        | Bhūmikā                                                                                             |
| 10.81.3        | Bhūmikā                                                                                             |
| 10.81.4        | yajurveda/17/20                                                                                     |
| 10.81.7        | yajurveda/17/23                                                                                     |
| 10.82.6        | yajurveda/17/30                                                                                     |
| 10.82.7        | yajurveda/17/31                                                                                     |
| 10.83.3        | [atharvaveda/shaunaka/4/32/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/32/3/)       |
| 10.84.2        | [atharvaveda/shaunaka/4/31/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/31/2/)       |
| 10.84.5        | [atharvaveda/shaunaka/4/31/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/31/5/)       |
| 10.85.1        | [atharvaveda/shaunaka/14/1/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/14/1/1/)       |
| 10.85.2        | [atharvaveda/shaunaka/14/1/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/14/1/2/)       |
| 10.85.7        | [atharvaveda/shaunaka/14/1/6](https://vedicscriptures.github.io/atharvaveda/shaunaka/14/1/6/)       |
| 10.85.8        | [atharvaveda/shaunaka/14/1/8](https://vedicscriptures.github.io/atharvaveda/shaunaka/14/1/8/)       |
| 10.85.9        | [atharvaveda/shaunaka/14/1/9](https://vedicscriptures.github.io/atharvaveda/shaunaka/14/1/9/)       |
| 10.85.12       | [atharvaveda/shaunaka/14/1/12](https://vedicscriptures.github.io/atharvaveda/shaunaka/14/1/12/)     |
| 10.85.16       | [atharvaveda/shaunaka/14/1/16](https://vedicscriptures.github.io/atharvaveda/shaunaka/14/1/16/)     |
| 10.85.25       | [atharvaveda/shaunaka/14/1/18](https://vedicscriptures.github.io/atharvaveda/shaunaka/14/1/18/)     |
| 10.85.28       | [atharvaveda/shaunaka/14/1/26](https://vedicscriptures.github.io/atharvaveda/shaunaka/14/1/26/)     |
| 10.85.36       | Bhūmikā                                                                                             |
| 10.85.39       | [atharvaveda/shaunaka/14/2/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/14/2/2/)       |
| 10.85.40       | Bhūmikā                                                                                             |
| 10.85.42       | Bhūmikā                                                                                             |
| 10.85.45       | Bhūmikā                                                                                             |
| 10.86.1        | [atharvaveda/shaunaka/20/126/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/1/)   |
| 10.86.2        | [atharvaveda/shaunaka/20/126/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/2/)   |
| 10.86.3        | [atharvaveda/shaunaka/20/126/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/3/)   |
| 10.86.5        | [atharvaveda/shaunaka/20/126/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/5/)   |
| 10.86.6        | [atharvaveda/shaunaka/20/126/6](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/6/)   |
| 10.86.8        | [atharvaveda/shaunaka/20/126/8](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/8/)   |
| 10.86.9        | [atharvaveda/shaunaka/20/126/9](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/9/)   |
| 10.86.11       | [atharvaveda/shaunaka/20/126/11](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/11/) |
| 10.86.15       | [atharvaveda/shaunaka/20/126/15](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/15/) |
| 10.86.16       | [atharvaveda/shaunaka/20/126/16](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/16/) |
| 10.86.18       | [atharvaveda/shaunaka/20/126/18](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/18/) |
| 10.86.19       | [atharvaveda/shaunaka/20/126/19](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/19/) |
| 10.86.20       | [atharvaveda/shaunaka/20/126/20](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/20/) |
| 10.86.21       | [atharvaveda/shaunaka/20/126/21](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/21/) |
| 10.86.23       | [atharvaveda/shaunaka/20/126/23](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/126/23/) |
| 10.87.1        | [atharvaveda/shaunaka/8/3/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/3/1/)         |
| 10.87.9        | [atharvaveda/shaunaka/8/3/9](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/3/9/)         |
| 10.87.10       | [atharvaveda/shaunaka/8/3/10](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/3/10/)       |
| 10.87.13       | [atharvaveda/shaunaka/8/3/12](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/3/12/)       |
| 10.87.16       | [atharvaveda/shaunaka/8/3/15](https://vedicscriptures.github.io/atharvaveda/shaunaka/8/3/15/)       |
| 10.88.15       | Bhūmikā                                                                                             |
| 10.89.18       | [rigveda/3/30/22](https://vedicscriptures.github.io/rigveda/3/30/22/)                               |
| 10.90.1        | Bhūmikā                                                                                             |
| 10.90.2        | Bhūmikā                                                                                             |
| 10.90.3        | yajurveda/31/3                                                                                      |
| 10.90.4        | Bhūmikā                                                                                             |
| 10.90.5        | Bhūmikā                                                                                             |
| 10.90.6        | Bhūmikā                                                                                             |
| 10.90.7        | Bhūmikā                                                                                             |
| 10.90.8        | Bhūmikā                                                                                             |
| 10.90.9        | Bhūmikā                                                                                             |
| 10.90.10       | Bhūmikā                                                                                             |
| 10.90.11       | Bhūmikā                                                                                             |
| 10.90.12       | Bhūmikā                                                                                             |
| 10.90.13       | [atharvaveda/shaunaka/19/6/7](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/6/7/)       |
| 10.90.14       | Bhūmikā                                                                                             |
| 10.90.15       | Bhūmikā                                                                                             |
| 10.90.16       | Bhūmikā                                                                                             |
| 10.91.10       | [rigveda/2/1/2](https://vedicscriptures.github.io/rigveda/2/1/2/)                                   |
| 10.91.14       | yajurveda/20/78                                                                                     |
| 10.96.1        | [atharvaveda/shaunaka/20/30/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/30/1/)     |
| 10.96.3        | [atharvaveda/shaunaka/20/30/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/30/3/)     |
| 10.96.4        | [atharvaveda/shaunaka/20/30/4](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/30/4/)     |
| 10.96.5        | [atharvaveda/shaunaka/20/30/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/30/5/)     |
| 10.96.6        | [atharvaveda/shaunaka/20/31/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/31/1/)     |
| 10.96.8        | [atharvaveda/shaunaka/20/31/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/31/3/)     |
| 10.96.11       | [atharvaveda/shaunaka/20/32/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/32/1/)     |
| 10.96.12       | [atharvaveda/shaunaka/20/32/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/32/2/)     |
| 10.97.4        | yajurveda/12/78                                                                                     |
| 10.97.5        | yajurveda/12/79                                                                                     |
| 10.97.8        | yajurveda/12/82                                                                                     |
| 10.97.11       | yajurveda/12/85                                                                                     |
| 10.97.12       | yajurveda/12/86                                                                                     |
| 10.97.13       | yajurveda/12/87                                                                                     |
| 10.97.17       | yajurveda/12/91                                                                                     |
| 10.101.3       | Bhūmikā                                                                                             |
| 10.101.4       | yajurveda/12/67                                                                                     |
| 10.101.12      | [atharvaveda/shaunaka/20/137/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/137/2/)   |
| 10.103.2       | yajurveda/17/34                                                                                     |
| 10.103.3       | [atharvaveda/shaunaka/19/13/4](https://vedicscriptures.github.io/atharvaveda/shaunaka/19/13/4/)     |
| 10.103.6       | yajurveda/17/38                                                                                     |
| 10.103.9       | yajurveda/17/41                                                                                     |
| 10.103.12      | yajurveda/17/44                                                                                     |
| 10.104.2       | [atharvaveda/shaunaka/20/33/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/33/1/)     |
| 10.104.3       | [atharvaveda/shaunaka/20/25/7](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/25/7/)     |
| 10.104.11      | [rigveda/3/30/22](https://vedicscriptures.github.io/rigveda/3/30/22/)                               |
| 10.109.5       | [atharvaveda/shaunaka/5/17/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/17/5/)       |
| 10.110.1       | [atharvaveda/shaunaka/5/12/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/12/1/)       |
| 10.110.4       | [atharvaveda/shaunaka/5/12/4](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/12/4/)       |
| 10.110.5       | [atharvaveda/shaunaka/5/12/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/12/5/)       |
| 10.110.6       | [atharvaveda/shaunaka/5/12/6](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/12/6/)       |
| 10.110.7       | [atharvaveda/shaunaka/5/12/7](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/12/7/)       |
| 10.110.9       | [atharvaveda/shaunaka/5/12/9](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/12/9/)       |
| 10.110.10      | [atharvaveda/shaunaka/5/12/10](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/12/10/)     |
| 10.120.2       | [atharvaveda/shaunaka/20/107/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/107/5/)   |
| 10.120.5       | [atharvaveda/shaunaka/5/2/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/2/5/)         |
| 10.121.1       | Bhūmikā                                                                                             |
| 10.121.2       | yajurveda/25/13                                                                                     |
| 10.121.3       | yajurveda/23/3                                                                                      |
| 10.121.4       | yajurveda/25/12                                                                                     |
| 10.121.8       | yajurveda/27/26                                                                                     |
| 10.126.8       | [rigveda/4/12/6](https://vedicscriptures.github.io/rigveda/4/12/6/)                                 |
| 10.129.1       | Bhūmikā                                                                                             |
| 10.129.7       | Bhūmikā                                                                                             |
| 10.130.3       | Bhūmikā                                                                                             |
| 10.131.2       | [atharvaveda/shaunaka/20/125/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/125/2/)   |
| 10.131.3       | [atharvaveda/shaunaka/20/125/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/125/3/)   |
| 10.131.4       | [atharvaveda/shaunaka/20/125/4](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/125/4/)   |
| 10.131.5       | [atharvaveda/shaunaka/20/125/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/125/5/)   |
| 10.133.1       | [atharvaveda/shaunaka/20/95/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/95/2/)     |
| 10.133.2       | [atharvaveda/shaunaka/20/95/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/95/3/)     |
| 10.137.1       | [atharvaveda/shaunaka/4/13/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/4/13/1/)       |
| 10.140.1       | yajurveda/12/106                                                                                    |
| 10.140.2       | yajurveda/12/107                                                                                    |
| 10.140.4       | yajurveda/12/109                                                                                    |
| 10.140.5       | yajurveda/12/110                                                                                    |
| 10.141.5       | [atharvaveda/shaunaka/3/20/7](https://vedicscriptures.github.io/atharvaveda/shaunaka/3/20/7/)       |
| 10.152.3       | [atharvaveda/shaunaka/1/21/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/1/21/3/)       |
| 10.153.1       | [atharvaveda/shaunaka/20/93/4](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/93/4/)     |
| 10.153.2       | [atharvaveda/shaunaka/20/93/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/93/5/)     |
| 10.153.3       | [atharvaveda/shaunaka/20/93/6](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/93/6/)     |
| 10.153.4       | [atharvaveda/shaunaka/20/93/7](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/93/7/)     |
| 10.155.4       | [atharvaveda/shaunaka/20/137/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/137/1/)   |
| 10.160.1       | [atharvaveda/shaunaka/20/96/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/1/)     |
| 10.160.2       | [atharvaveda/shaunaka/20/96/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/2/)     |
| 10.160.3       | [atharvaveda/shaunaka/20/96/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/3/)     |
| 10.160.4       | [atharvaveda/shaunaka/20/96/4](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/4/)     |
| 10.160.5       | [atharvaveda/shaunaka/20/96/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/5/)     |
| 10.162.2       | [atharvaveda/shaunaka/20/96/12](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/12/)   |
| 10.162.3       | [atharvaveda/shaunaka/20/96/13](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/13/)   |
| 10.162.5       | [atharvaveda/shaunaka/20/96/15](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/15/)   |
| 10.162.6       | [atharvaveda/shaunaka/20/96/16](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/16/)   |
| 10.163.1       | [atharvaveda/shaunaka/2/33/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/2/33/1/)       |
| 10.163.2       | [atharvaveda/shaunaka/20/96/18](https://vedicscriptures.github.io/atharvaveda/shaunaka/20/96/18/)   |
| 10.170.1       | yajurveda/33/30                                                                                     |
| 10.177.3       | [rigveda/1/164/31](https://vedicscriptures.github.io/rigveda/1/164/31/)                             |
| 10.180.3       | [atharvaveda/shaunaka/7/84/2](https://vedicscriptures.github.io/atharvaveda/shaunaka/7/84/2/)       |
| 10.184.1       | [atharvaveda/shaunaka/5/25/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/5/25/5/)       |
| 10.185.1       | yajurveda/3/31                                                                                      |
| 10.185.2       | yajurveda/3/32                                                                                      |
| 10.187.1       | [atharvaveda/shaunaka/6/34/1](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/34/1/)       |
| 10.187.2       | [atharvaveda/shaunaka/6/34/3](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/34/3/)       |
| 10.187.4       | [atharvaveda/shaunaka/6/34/4](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/34/4/)       |
| 10.187.5       | [atharvaveda/shaunaka/6/34/5](https://vedicscriptures.github.io/atharvaveda/shaunaka/6/34/5/)       |
| 10.189.1       | Bhūmikā                                                                                             |
| 10.189.2       | yajurveda/3/7                                                                                       |

</details>

## Additional Hindi sources for mandalas 8 and 10

Of the 1,955 mantras awaiting Hindi when this review began, 39 in mandala 8 and 130 in mandala 10 now have a published Hindi interpretation. The table gives the edition used for each entry. [Open 8.32.30 in the playground](https://vedicscriptures.github.io/?resource=rigveda/8/32/30#playground) · [Read the complete Nāsadīya hymn](https://vedicscriptures.github.io/docs/rigveda/10/129/)

**Nāsadīya hymn.** For 10.129.2–6, the Hindi follows the _Bhāvāntara_ column in Madhavrao Sapre’s 1917 Hindi edition of Bal Gangadhar Tilak’s _Gītārahasya_, printed pp. 252–254. The Sanskrit and Hindi appear in adjacent columns. The transcription follows the printed Hindi, joins line breaks and omits footnote markers and verse numbers. Mantras 1 and 7 retain Dayananda’s previously published interpretation.

**Shared mantras.** Swami Dayananda Saraswati’s _Yajurvedabhāṣya_ supplies 50 glosses. Kshemkarandas Trivedi’s _Atharvavedabhāṣya_ supplies 86. Two more glosses come from Dayananda’s Rigveda commentary at 6.47.12–13, and one from Pandit Aryamuni at 8.6.45. Each gloss is attributed at the address where its author interpreted the mantra. The comparison used the complete Sanskrit, allowing differences in accents, word division, punctuation and sandhi spelling. Where Sanskrit transcriptions differ, the cited edition identifies the reading used. Hindi word glosses retain the commentator’s interpretation. Terminal source verse numbers and presentation markup are omitted.

Pandit Jvalaprasada Bhargava Sharma’s historical _Brahmabhāṣya_ on the Sāmaveda supplies 25 further interpretations. The Hindi follows the first _Bhāṣārtha_ after the Sanskrit verse. We transcribed the printed Pūrvārcika, separated words for reading, and omitted the interlinear word numbers and final verse number. The interpretation of 10.134.1 continues onto the next page, and 10.73.9 begins on the preceding page.

#### Pandit Madhavprasad Tripathi Samavedi

_हिन्दी ऋग्वेदभाष्य_ — पं. माधवप्रसाद त्रिपाठी सामवेदी (Pandit Madhavprasad Tripathi Samavedi), Lakhimpur, 1891.

<details>
<summary>Find the printed opening page of each of the 84 suktas and the mantras awaiting Hindi</summary>

[Dataset revision 3fea9f9](https://github.com/vedicscriptures/rigveda/blob/3fea9f99c519c857efcfff5e008eda3e145b417e/mandalas/10.json) has Hindi for 149 of the 868 mantras in this range. The last column lists the other 719 by mantra number within each sukta. The print sometimes groups mantras or refers back to an earlier explanation.

| Sukta in the reader                                            | Printed opening page | Mantras awaiting Hindi at that revision |
| -------------------------------------------------------------- | -------------------: | --------------------------------------- |
| [10.1](https://vedicscriptures.github.io/docs/rigveda/10/1/)   |                    1 | 2–7                                     |
| [10.2](https://vedicscriptures.github.io/docs/rigveda/10/2/)   |                    2 | 1–7                                     |
| [10.3](https://vedicscriptures.github.io/docs/rigveda/10/3/)   |                    3 | 1–7                                     |
| [10.4](https://vedicscriptures.github.io/docs/rigveda/10/4/)   |                    4 | 1–7                                     |
| [10.5](https://vedicscriptures.github.io/docs/rigveda/10/5/)   |                    5 | 1–7                                     |
| [10.6](https://vedicscriptures.github.io/docs/rigveda/10/6/)   |                    6 | 1–7                                     |
| [10.7](https://vedicscriptures.github.io/docs/rigveda/10/7/)   |                    6 | 1–7                                     |
| [10.8](https://vedicscriptures.github.io/docs/rigveda/10/8/)   |                    7 | 1–5, 7–9                                |
| [10.9](https://vedicscriptures.github.io/docs/rigveda/10/9/)   |                    8 | —                                       |
| [10.10](https://vedicscriptures.github.io/docs/rigveda/10/10/) |                    9 | 1–4, 9, 12–14                           |
| [10.11](https://vedicscriptures.github.io/docs/rigveda/10/11/) |                   11 | 1–2, 4–5, 7                             |
| [10.12](https://vedicscriptures.github.io/docs/rigveda/10/12/) |                   12 | 4                                       |
| [10.13](https://vedicscriptures.github.io/docs/rigveda/10/13/) |                   13 | 2–5                                     |
| [10.14](https://vedicscriptures.github.io/docs/rigveda/10/14/) |                   14 | 1–5, 7–8, 10–16                         |
| [10.15](https://vedicscriptures.github.io/docs/rigveda/10/15/) |                   16 | 8–12, 14                                |
| [10.16](https://vedicscriptures.github.io/docs/rigveda/10/16/) |                   18 | 1–5, 7–11, 13–14                        |
| [10.17](https://vedicscriptures.github.io/docs/rigveda/10/17/) |                   19 | 1–2, 4, 7–14                            |
| [10.18](https://vedicscriptures.github.io/docs/rigveda/10/18/) |                   21 | 1–3, 5–7, 9–14                          |
| [10.19](https://vedicscriptures.github.io/docs/rigveda/10/19/) |                   23 | 1–8                                     |
| [10.20](https://vedicscriptures.github.io/docs/rigveda/10/20/) |                   24 | 1–10                                    |
| [10.21](https://vedicscriptures.github.io/docs/rigveda/10/21/) |                   25 | 1–8                                     |
| [10.22](https://vedicscriptures.github.io/docs/rigveda/10/22/) |                   26 | 1–15                                    |
| [10.23](https://vedicscriptures.github.io/docs/rigveda/10/23/) |                   27 | 1–2, 6–7                                |
| [10.24](https://vedicscriptures.github.io/docs/rigveda/10/24/) |                   28 | 1–6                                     |
| [10.25](https://vedicscriptures.github.io/docs/rigveda/10/25/) |                   29 | 1–11                                    |
| [10.26](https://vedicscriptures.github.io/docs/rigveda/10/26/) |                   30 | 1–9                                     |
| [10.27](https://vedicscriptures.github.io/docs/rigveda/10/27/) |                   31 | 1–24                                    |
| [10.28](https://vedicscriptures.github.io/docs/rigveda/10/28/) |                   34 | 1–12                                    |
| [10.29](https://vedicscriptures.github.io/docs/rigveda/10/29/) |                   35 | —                                       |
| [10.30](https://vedicscriptures.github.io/docs/rigveda/10/30/) |                   37 | 1–15                                    |
| [10.31](https://vedicscriptures.github.io/docs/rigveda/10/31/) |                   39 | 1–11                                    |
| [10.32](https://vedicscriptures.github.io/docs/rigveda/10/32/) |                   40 | 1–9                                     |
| [10.33](https://vedicscriptures.github.io/docs/rigveda/10/33/) |                   41 | 1–9                                     |
| [10.34](https://vedicscriptures.github.io/docs/rigveda/10/34/) |                   42 | 1–14                                    |
| [10.35](https://vedicscriptures.github.io/docs/rigveda/10/35/) |                   44 | 1–12, 14                                |
| [10.36](https://vedicscriptures.github.io/docs/rigveda/10/36/) |                   45 | 1–11, 13–14                             |
| [10.37](https://vedicscriptures.github.io/docs/rigveda/10/37/) |                   47 | 2–12                                    |
| [10.38](https://vedicscriptures.github.io/docs/rigveda/10/38/) |                   48 | 1–5                                     |
| [10.39](https://vedicscriptures.github.io/docs/rigveda/10/39/) |                   49 | 1–14                                    |
| [10.40](https://vedicscriptures.github.io/docs/rigveda/10/40/) |                   50 | 1, 3–14                                 |
| [10.41](https://vedicscriptures.github.io/docs/rigveda/10/41/) |                   52 | 1–3                                     |
| [10.42](https://vedicscriptures.github.io/docs/rigveda/10/42/) |                   53 | 5, 9                                    |
| [10.43](https://vedicscriptures.github.io/docs/rigveda/10/43/) |                   54 | 3                                       |
| [10.44](https://vedicscriptures.github.io/docs/rigveda/10/44/) |                   55 | 4                                       |
| [10.45](https://vedicscriptures.github.io/docs/rigveda/10/45/) |                   57 | 4, 7–8, 10                              |
| [10.46](https://vedicscriptures.github.io/docs/rigveda/10/46/) |                   58 | 1–6, 8–10                               |
| [10.47](https://vedicscriptures.github.io/docs/rigveda/10/47/) |                   59 | 1–8                                     |
| [10.48](https://vedicscriptures.github.io/docs/rigveda/10/48/) |                   60 | 1–11                                    |
| [10.49](https://vedicscriptures.github.io/docs/rigveda/10/49/) |                   62 | 1–11                                    |
| [10.50](https://vedicscriptures.github.io/docs/rigveda/10/50/) |                   63 | 2–7                                     |
| [10.51](https://vedicscriptures.github.io/docs/rigveda/10/51/) |                   64 | 1–9                                     |
| [10.52](https://vedicscriptures.github.io/docs/rigveda/10/52/) |                   65 | 1–5                                     |
| [10.53](https://vedicscriptures.github.io/docs/rigveda/10/53/) |                   66 | 1–11                                    |
| [10.54](https://vedicscriptures.github.io/docs/rigveda/10/54/) |                   67 | 1–6                                     |
| [10.55](https://vedicscriptures.github.io/docs/rigveda/10/55/) |                   68 | 1–4, 6–8                                |
| [10.56](https://vedicscriptures.github.io/docs/rigveda/10/56/) |                   69 | 1–7                                     |
| [10.57](https://vedicscriptures.github.io/docs/rigveda/10/57/) |                   70 | 1–4                                     |
| [10.58](https://vedicscriptures.github.io/docs/rigveda/10/58/) |                   71 | 1–12                                    |
| [10.59](https://vedicscriptures.github.io/docs/rigveda/10/59/) |                   71 | 1–5, 8–10                               |
| [10.60](https://vedicscriptures.github.io/docs/rigveda/10/60/) |                   72 | 1–11                                    |
| [10.61](https://vedicscriptures.github.io/docs/rigveda/10/61/) |                   74 | 1–27                                    |
| [10.62](https://vedicscriptures.github.io/docs/rigveda/10/62/) |                   77 | 2–11                                    |
| [10.63](https://vedicscriptures.github.io/docs/rigveda/10/63/) |                   79 | 1–9, 11–17                              |
| [10.64](https://vedicscriptures.github.io/docs/rigveda/10/64/) |                   81 | 1–17                                    |
| [10.65](https://vedicscriptures.github.io/docs/rigveda/10/65/) |                   82 | 1–5, 7–15                               |
| [10.66](https://vedicscriptures.github.io/docs/rigveda/10/66/) |                   84 | 1–15                                    |
| [10.67](https://vedicscriptures.github.io/docs/rigveda/10/67/) |                   86 | 11                                      |
| [10.68](https://vedicscriptures.github.io/docs/rigveda/10/68/) |                   87 | 2–4                                     |
| [10.69](https://vedicscriptures.github.io/docs/rigveda/10/69/) |                   89 | 1–12                                    |
| [10.70](https://vedicscriptures.github.io/docs/rigveda/10/70/) |                   91 | 1–11                                    |
| [10.71](https://vedicscriptures.github.io/docs/rigveda/10/71/) |                   92 | 1–3, 6–11                               |
| [10.72](https://vedicscriptures.github.io/docs/rigveda/10/72/) |                   94 | 1–9                                     |
| [10.73](https://vedicscriptures.github.io/docs/rigveda/10/73/) |                   94 | 2–8, 10–11                              |
| [10.74](https://vedicscriptures.github.io/docs/rigveda/10/74/) |                   96 | 1–6                                     |
| [10.75](https://vedicscriptures.github.io/docs/rigveda/10/75/) |                   97 | 1–9                                     |
| [10.76](https://vedicscriptures.github.io/docs/rigveda/10/76/) |                   98 | 1–8                                     |
| [10.77](https://vedicscriptures.github.io/docs/rigveda/10/77/) |                   99 | 1–8                                     |
| [10.78](https://vedicscriptures.github.io/docs/rigveda/10/78/) |                  100 | 1–8                                     |
| [10.79](https://vedicscriptures.github.io/docs/rigveda/10/79/) |                  101 | 1–7                                     |
| [10.80](https://vedicscriptures.github.io/docs/rigveda/10/80/) |                  102 | 1–7                                     |
| [10.81](https://vedicscriptures.github.io/docs/rigveda/10/81/) |                  103 | 6                                       |
| [10.82](https://vedicscriptures.github.io/docs/rigveda/10/82/) |                  103 | 1, 5                                    |
| [10.83](https://vedicscriptures.github.io/docs/rigveda/10/83/) |                  104 | 1–2, 4–7                                |
| [10.84](https://vedicscriptures.github.io/docs/rigveda/10/84/) |                  105 | 1, 3–4, 6–7                             |

</details>

| Rigveda mantra | Hindi commentator | Source passage           |
| -------------- | ----------------- | ------------------------ |
| 8.32.30        | Aryamuni          | Rigveda 8.6.45           |
| 8.33.8         | Trivedi           | Atharvaveda 20.57.12     |
| 8.33.9         | Trivedi           | Atharvaveda 20.53.3      |
| 8.34.1         | Jvalaprasada      | Sāmaveda, Pūrvārcika 348 |
| 8.50.2         | Trivedi           | Atharvaveda 20.51.4      |
| 8.52.9         | Trivedi           | Atharvaveda 20.119.1     |
| 8.53.5         | Jvalaprasada      | Sāmaveda, Pūrvārcika 282 |
| 8.69.10        | Trivedi           | Atharvaveda 20.92.7      |
| 8.69.13        | Trivedi           | Atharvaveda 20.92.10     |
| 8.69.16        | Trivedi           | Atharvaveda 20.92.13     |
| 8.69.17        | Trivedi           | Atharvaveda 20.92.14     |
| 8.76.12        | Trivedi           | Atharvaveda 20.42.1      |
| 8.82.7         | Jvalaprasada      | Sāmaveda, Pūrvārcika 162 |
| 8.83.1         | Jvalaprasada      | Sāmaveda, Pūrvārcika 138 |
| 8.90.2         | Trivedi           | Atharvaveda 20.104.4     |
| 8.92.1         | Jvalaprasada      | Sāmaveda, Pūrvārcika 155 |
| 8.92.7         | Jvalaprasada      | Sāmaveda, Pūrvārcika 170 |
| 8.92.19        | Trivedi           | Atharvaveda 20.110.1     |
| 8.92.22        | Jvalaprasada      | Sāmaveda, Pūrvārcika 197 |
| 8.92.29        | Trivedi           | Atharvaveda 20.60.2      |
| 8.93.6         | Trivedi           | Atharvaveda 20.112.3     |
| 8.93.9         | Trivedi           | Atharvaveda 20.137.14    |
| 8.93.13        | Jvalaprasada      | Sāmaveda, Pūrvārcika 595 |
| 8.93.28        | Jvalaprasada      | Sāmaveda, Pūrvārcika 173 |
| 8.93.31        | Jvalaprasada      | Sāmaveda, Pūrvārcika 150 |
| 8.93.34        | Jvalaprasada      | Sāmaveda, Pūrvārcika 199 |
| 8.94.1         | Jvalaprasada      | Sāmaveda, Pūrvārcika 149 |
| 8.94.4         | Jvalaprasada      | Sāmaveda, Pūrvārcika 174 |
| 8.95.4         | Jvalaprasada      | Sāmaveda, Pūrvārcika 346 |
| 8.96.7         | Jvalaprasada      | Sāmaveda, Pūrvārcika 324 |
| 8.96.16        | Trivedi           | Atharvaveda 20.137.10    |
| 8.97.4         | Jvalaprasada      | Sāmaveda, Pūrvārcika 264 |
| 8.98.3         | Trivedi           | Atharvaveda 20.62.7      |
| 8.101.1        | Dayananda         | Yajurveda 33.87          |
| 8.101.11       | Trivedi           | Atharvaveda 20.58.3      |
| 8.102.4        | Jvalaprasada      | Sāmaveda, Pūrvārcika 18  |
| 8.102.7        | Jvalaprasada      | Sāmaveda, Pūrvārcika 21  |
| 8.102.13       | Jvalaprasada      | Sāmaveda, Pūrvārcika 13  |
| 8.103.8        | Jvalaprasada      | Sāmaveda, Pūrvārcika 107 |
| 10.1.1         | Dayananda         | Yajurveda 12.13          |
| 10.8.6         | Dayananda         | Yajurveda 15.23          |
| 10.9.6         | Trivedi           | Atharvaveda 1.6.2        |
| 10.10.7        | Trivedi           | Atharvaveda 18.1.8       |
| 10.10.10       | Trivedi           | Atharvaveda 18.1.11      |
| 10.10.11       | Trivedi           | Atharvaveda 18.1.12      |
| 10.11.3        | Trivedi           | Atharvaveda 18.1.20      |
| 10.12.1        | Trivedi           | Atharvaveda 18.1.29      |
| 10.12.3        | Trivedi           | Atharvaveda 18.1.32      |
| 10.12.5        | Trivedi           | Atharvaveda 18.1.33      |
| 10.12.6        | Trivedi           | Atharvaveda 18.1.34      |
| 10.12.8        | Trivedi           | Atharvaveda 18.1.36      |
| 10.15.1        | Dayananda         | Yajurveda 19.49          |
| 10.15.3        | Trivedi           | Atharvaveda 18.1.45      |
| 10.15.4        | Dayananda         | Yajurveda 19.55          |
| 10.15.5        | Dayananda         | Yajurveda 19.57          |
| 10.15.6        | Dayananda         | Yajurveda 19.62          |
| 10.15.7        | Trivedi           | Atharvaveda 18.3.43      |
| 10.15.13       | Dayananda         | Yajurveda 19.67          |
| 10.16.12       | Dayananda         | Yajurveda 19.70          |
| 10.17.5        | Trivedi           | Atharvaveda 7.9.2        |
| 10.18.4        | Dayananda         | Yajurveda 35.15          |
| 10.23.4        | Trivedi           | Atharvaveda 20.73.5      |
| 10.29.1        | Trivedi           | Atharvaveda 20.76.1      |
| 10.29.3        | Trivedi           | Atharvaveda 20.76.3      |
| 10.29.6        | Trivedi           | Atharvaveda 20.76.6      |
| 10.29.8        | Trivedi           | Atharvaveda 20.76.8      |
| 10.35.13       | Dayananda         | Yajurveda 18.31          |
| 10.42.8        | Trivedi           | Atharvaveda 20.89.8      |
| 10.42.11       | Trivedi           | Atharvaveda 20.94.11     |
| 10.43.1        | Trivedi           | Atharvaveda 20.17.1      |
| 10.43.2        | Trivedi           | Atharvaveda 20.17.2      |
| 10.43.4        | Trivedi           | Atharvaveda 20.17.4      |
| 10.43.7        | Trivedi           | Atharvaveda 20.17.7      |
| 10.43.8        | Trivedi           | Atharvaveda 20.17.8      |
| 10.43.9        | Trivedi           | Atharvaveda 20.17.9      |
| 10.43.11       | Trivedi           | Atharvaveda 20.94.11     |
| 10.44.2        | Trivedi           | Atharvaveda 20.94.2      |
| 10.44.6        | Trivedi           | Atharvaveda 20.94.6      |
| 10.44.7        | Trivedi           | Atharvaveda 20.94.7      |
| 10.44.9        | Trivedi           | Atharvaveda 20.94.9      |
| 10.44.11       | Trivedi           | Atharvaveda 20.94.11     |
| 10.45.5        | Dayananda         | Yajurveda 12.22          |
| 10.45.6        | Dayananda         | Yajurveda 12.23          |
| 10.45.12       | Dayananda         | Yajurveda 12.29          |
| 10.46.7        | Dayananda         | Yajurveda 33.1           |
| 10.50.1        | Dayananda         | Yajurveda 33.23          |
| 10.55.5        | Jvalaprasada      | Sāmaveda, Pūrvārcika 325 |
| 10.57.5        | Dayananda         | Yajurveda 3.55           |
| 10.67.4        | Trivedi           | Atharvaveda 20.91.4      |
| 10.67.6        | Trivedi           | Atharvaveda 20.91.6      |
| 10.68.5        | Trivedi           | Atharvaveda 20.16.5      |
| 10.68.7        | Trivedi           | Atharvaveda 20.16.7      |
| 10.73.9        | Jvalaprasada      | Sāmaveda, Pūrvārcika 331 |
| 10.81.5        | Dayananda         | Yajurveda 17.21          |
| 10.82.2        | Dayananda         | Yajurveda 17.26          |
| 10.82.3        | Dayananda         | Yajurveda 17.27          |
| 10.82.4        | Dayananda         | Yajurveda 17.28          |
| 10.85.4        | Trivedi           | Atharvaveda 14.1.5       |
| 10.85.41       | Trivedi           | Atharvaveda 14.2.4       |
| 10.86.4        | Trivedi           | Atharvaveda 20.126.4     |
| 10.86.7        | Trivedi           | Atharvaveda 20.126.7     |
| 10.86.10       | Trivedi           | Atharvaveda 20.126.10    |
| 10.86.12       | Trivedi           | Atharvaveda 20.126.12    |
| 10.86.14       | Trivedi           | Atharvaveda 20.126.14    |
| 10.86.22       | Trivedi           | Atharvaveda 20.126.22    |
| 10.87.22       | Dayananda         | Yajurveda 11.26          |
| 10.91.15       | Dayananda         | Yajurveda 20.79          |
| 10.96.2        | Trivedi           | Atharvaveda 20.30.2      |
| 10.96.7        | Trivedi           | Atharvaveda 20.31.2      |
| 10.96.9        | Trivedi           | Atharvaveda 20.31.4      |
| 10.96.10       | Trivedi           | Atharvaveda 20.31.5      |
| 10.96.13       | Trivedi           | Atharvaveda 20.32.3      |
| 10.97.1        | Dayananda         | Yajurveda 12.75          |
| 10.97.2        | Dayananda         | Yajurveda 12.76          |
| 10.97.3        | Dayananda         | Yajurveda 12.77          |
| 10.97.6        | Dayananda         | Yajurveda 12.80          |
| 10.97.14       | Dayananda         | Yajurveda 12.88          |
| 10.97.15       | Dayananda         | Yajurveda 12.89          |
| 10.97.19       | Dayananda         | Yajurveda 12.93          |
| 10.97.21       | Dayananda         | Yajurveda 12.94          |
| 10.97.23       | Dayananda         | Yajurveda 12.101         |
| 10.103.1       | Dayananda         | Yajurveda 17.33          |
| 10.103.5       | Dayananda         | Yajurveda 17.37          |
| 10.103.8       | Dayananda         | Yajurveda 17.40          |
| 10.103.11      | Dayananda         | Yajurveda 17.43          |
| 10.103.13      | Dayananda         | Yajurveda 17.46          |
| 10.104.4       | Trivedi           | Atharvaveda 20.33.3      |
| 10.109.2       | Trivedi           | Atharvaveda 5.17.2       |
| 10.110.2       | Dayananda         | Yajurveda 29.26          |
| 10.110.3       | Dayananda         | Yajurveda 29.28          |
| 10.110.11      | Dayananda         | Yajurveda 29.36          |
| 10.120.1       | Dayananda         | Yajurveda 33.80          |
| 10.123.6       | Trivedi           | Atharvaveda 18.3.66      |
| 10.125.1       | Trivedi           | Atharvaveda 4.30.1       |
| 10.125.6       | Trivedi           | Atharvaveda 4.30.5       |
| 10.128.1       | Trivedi           | Atharvaveda 5.3.1        |
| 10.128.9       | Dayananda         | Yajurveda 34.46          |
| 10.129.2       | Sapre             | Gītārahasya, p. 252      |
| 10.129.3       | Sapre             | Gītārahasya, p. 253      |
| 10.129.4       | Sapre             | Gītārahasya, p. 253      |
| 10.129.5       | Sapre             | Gītārahasya, p. 254      |
| 10.129.6       | Sapre             | Gītārahasya, p. 254      |
| 10.130.7       | Dayananda         | Yajurveda 34.49          |
| 10.131.6       | Dayananda         | Rigveda 6.47.12          |
| 10.131.7       | Dayananda         | Rigveda 6.47.13          |
| 10.133.3       | Trivedi           | Atharvaveda 20.95.4      |
| 10.134.1       | Jvalaprasada      | Sāmaveda, Pūrvārcika 379 |
| 10.139.1       | Dayananda         | Yajurveda 17.58          |
| 10.140.3       | Dayananda         | Yajurveda 12.108         |
| 10.140.6       | Dayananda         | Yajurveda 12.111         |
| 10.152.4       | Dayananda         | Yajurveda 18.70          |
| 10.153.5       | Trivedi           | Atharvaveda 20.93.8      |
| 10.154.1       | Trivedi           | Atharvaveda 18.2.14      |
| 10.154.2       | Trivedi           | Atharvaveda 18.2.16      |
| 10.154.3       | Trivedi           | Atharvaveda 18.2.17      |
| 10.154.5       | Trivedi           | Atharvaveda 18.2.18      |
| 10.155.5       | Dayananda         | Yajurveda 35.18          |
| 10.161.2       | Trivedi           | Atharvaveda 3.11.2       |
| 10.162.1       | Trivedi           | Atharvaveda 20.96.11     |
| 10.162.4       | Trivedi           | Atharvaveda 20.96.14     |
| 10.165.1       | Trivedi           | Atharvaveda 6.27.1       |
| 10.172.1       | Jvalaprasada      | Sāmaveda, Pūrvārcika 443 |
| 10.173.5       | Trivedi           | Atharvaveda 6.88.2       |
| 10.179.2       | Trivedi           | Atharvaveda 7.72.2       |
| 10.180.2       | Dayananda         | Yajurveda 18.71          |
| 10.181.1       | Jvalaprasada      | Sāmaveda, Pūrvārcika 599 |
| 10.189.3       | Dayananda         | Yajurveda 3.8            |
| 10.191.1       | Trivedi           | Atharvaveda 6.63.4       |
| 10.191.4       | Trivedi           | Atharvaveda 6.64.3       |

## Regenerating IAST

The `iast` field gives the Roman reading of each numbered Sanskrit passage. After importing Sanskrit, run `python scripts/update_iast.py ../rigveda` from a sibling website checkout with `indic-transliteration==2.3.110` installed. Add `--check` to verify every field against its source. [Generator and conventions](https://github.com/vedicscriptures/vedicscriptures.github.io#languages-and-translation-editions)
