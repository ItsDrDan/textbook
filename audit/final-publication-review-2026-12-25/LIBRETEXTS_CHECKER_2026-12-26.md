# LibreTexts Accessibility Checker, all 201 pages (December 26, 2026)

Run with the editor's own checker, option "All accessibility issues". Color contrast and abbreviations are off by default and were not run. The batch run was matched to a normal editor run on 1.2 (14 items both ways). No page was saved.

8,788 flags. 8 pages have none.

| Checker rule | Flags | Pages | Reading |
|---|---|---|---|
| pNotUsedAsHeader | 4,650 | 191 | Warning only. The rule flags any paragraph whose style differs from the one before it. 1,787 are bold labels alone on a line ("Problem 8.18", "Exercise 3"). Correction: 1,659 of them are in the print-only answer keys, hidden on the web page, so making them headings would not help web readers. Leave them |
| aLinksDontOpenNewWindow | 2,170 | 193 | Links that open a new tab. Advice, not a WCAG AA failure |
| imgAltIsTooLong | 1,541 | 168 | Limit is 100 characters. 842 are over 150, 63 are over 600. Structures need the length |
| boxLegendHasHeader | 294 | 114 | LibreTexts wants h5 for box titles. Ours are h2 to h4 so the heading order is right |
| imgWithEmptyAlt | 71 | 25 | All checked: 42 game card icons, 29 second copies of a described picture. Correct as is |
| linkMustNotContainHttp | 26 | 15 | 11 show a bare web address: fixed in batch 8. 3 are OpenStax credits, which must show the address: keep. 12 only have a slash in the title |
| CombineFigcaptionAndPTags | 25 | 11 | Text beside the caption in a figure. Layout, not a barrier |
| aAdjacentWithSameResource... | 5 | 5 | Two separate links or citations to the same page. Fine |
| tableWithBothHeadersUseScope | 3 | 3 | 12.2 (597176), 12.5 (597183), 12.11 practice (597185): scope fixed in batch 8 |
| tableDataShouldHaveTh, tableComplexHasSummary, tableUsesCaption | 1 each | 1 | Layout table on 597136, already marked as layout |

Pictures with no alt attribute: 0.

Fixed: 488223, 597270 (3), 597272, 597396 (5), 598376. Kept: 597056, 597061, 597129 (OpenStax). The drafts were run through the same checker: all 14 flags clear, no new ones. Live December 26, 2026.
