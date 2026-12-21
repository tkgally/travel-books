## How the check is done

Every two weeks, pages are chosen at random from all the books published on this site, about 240 pages each time. The choice is spread across books transcribed at different times and across the different kinds of scan (grey, black and white, and dark or faded), so that no one kind of book decides the result. Some books end with pages of the publisher’s catalogue, lists of titles set in small capitals and italics; errors gather on such pages, so the figure is also given without them. The random choices can be repeated exactly: each check records the number that started them and the list of pages.

Each chosen page is transcribed again by a Claude model, working only from the image of the page; it is not shown the published text. The new transcription is then compared with the published one word by word. Every difference is checked again against the image of the page, to decide whether the published text is wrong, the new transcription is wrong, or the print itself is too unclear to settle it. Only differences found to be errors in the published text are counted.

The figure is the number of such errors in every 1,000 words of text. A page of these books has about 250 words, so 0.4 errors per 1,000 words would be about one error in every ten pages. The interval shows how far the true figure for all the books could be from the figure for the sample: with 95% confidence, it lies within the interval.

What counts as an error: a wrong letter or word; a word left out or added; a wrong capital or accent; a wrong punctuation mark or apostrophe; a hyphen added or lost; italics or small capitals that do not match the print; a paragraph break or a footnote mark in the wrong place. Spacing does not count, because the spacing of these editions is modern on purpose. Misprints in the original books are kept as printed, so they are not errors of the transcription; where we have corrected one, the comparison uses the printed form.

Errors that both transcriptions make in the same way cannot be found by this comparison, so the true figure may be somewhat higher. To estimate how many errors are missed in this way, some checks have each page transcribed again by two different models.

Every error found is corrected in a new version of the book concerned; the book’s page lists its versions. If you find an error, please [report it on GitHub](https://github.com/tkgally/travel-books/issues).
