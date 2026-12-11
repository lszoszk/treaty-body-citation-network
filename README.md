# Treaty Body Citation Network

**Explore the network:** https://lszoszk.github.io/treaty-body-citation-network/ · **Citation errors:** https://lszoszk.github.io/treaty-body-citation-network/errors.html

Which general comments the ten UN treaty bodies rely on, and how: about 25,700 references to general comments in 2,008 decisions, in the general comments themselves (115 cite another) and in 2,160 concluding observations, UPR and Special Procedures documents (from UN-HRDB and UHRI+). The map shows each committee's comments by year, who cites them and how comments cite one another across committees; the atlas shows the citing decisions by State.

## Citation errors

Every reference was also checked: does the comment exist, was it adopted by then, does the paragraph exist, had it been replaced, do the year, subject and quoted words fit. A small share turned out to be wrong:

- **95 confirmed errors** (54 in jurisprudence and general comments, 41 in concluding observations, UPR and Special Procedures), plus 9 repeats of the same error in the same document; about 0.4 % of the references checked. The list also gives 9 errors that are only in a database copy (the official text is right).
- Each was flagged by an automated check and then read in the document and in the official text; the UN-HRDB part was checked again by an independent blind second reading (kappa 0.87).

Example: in *Mellet v. Ireland* (CCPR/C/116/D/2324/2013, para. 7.11) the Human Rights Committee attributes to general comment No. 28, para. 13, words that come from general comment No. 18 (1989), para. 13; *E.B. v. Ireland* (CCPR/C/144/D/3622/2019, para. 8.11) repeats the reference.

Method, scale and caveats: [METHOD.md](METHOD.md). Data: [`data/errors.csv`](data/errors.csv), [`data/errors.json`](data/errors.json).

The documents themselves are not changed: the list is an errata layer beside them. UN-HRDB (https://lszoszk.github.io/generalcomments/) links each error from the document it concerns.

Corrections and further errors are welcome as GitHub issues.

Łukasz Szoszkiewicz, Adam Mickiewicz University, Poznań. Data and text under [CC BY 4.0](LICENSE).
