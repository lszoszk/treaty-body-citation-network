# Treaty Body Citation Audit

**Browse the list:** https://lszoszk.github.io/treaty-body-citation-audit/ · **Citation graph:** https://lszoszk.github.io/treaty-body-citation-audit/graph.html

Confirmed errors in references to the general comments of the ten UN treaty bodies, found in their decisions, general comments, concluding observations and in UPR and Special Procedures recommendations: a wrong year, a comment cited after it was replaced, a paragraph that does not exist, words attributed to the wrong comment.

- **95 confirmed errors** (54 in decisions and general comments, 41 in concluding observations, UPR and Special Procedures), plus 9 repeats of the same error in the same document, out of about 25,700 references checked. The list also gives 9 errors that are only in a database copy (the official text is right).
- Each was flagged by an automated check and then read in the document and in the official text; the UN-HRDB part was checked again by an independent blind second reading (kappa 0.87).

Example: in *Mellet v. Ireland* (CCPR/C/116/D/2324/2013, para. 7.11) the Human Rights Committee attributes to general comment No. 28, para. 13, words that come from general comment No. 18 (1989), para. 13; *E.B. v. Ireland* (CCPR/C/144/D/3622/2019, para. 8.11) repeats the reference.

Method, scale and caveats: [METHOD.md](METHOD.md). Data: [`data/errors.csv`](data/errors.csv), [`data/errors.json`](data/errors.json).

The documents themselves are not changed: the list is an errata layer beside them. UN-HRDB (https://lszoszk.github.io/generalcomments/) links each error from the document it concerns.

Corrections and further errors are welcome as GitHub issues.

Łukasz Szoszkiewicz, Adam Mickiewicz University, Poznań. Data and text under [CC BY 4.0](LICENSE).
