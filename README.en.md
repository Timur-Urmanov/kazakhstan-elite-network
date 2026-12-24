# Kazakhstan Elite Network, 1991–2026

[![CI](https://github.com/Timur-Urmanov/kazakhstan-elite-network/actions/workflows/ci.yml/badge.svg)](https://github.com/Timur-Urmanov/kazakhstan-elite-network/actions/workflows/ci.yml) · [Русский](README.md) · [Interactive page (Russian)](https://timur-urmanov.github.io/kazakhstan-elite-network/) · [Report (Russian)](reports/elite/REPORT.md)

> **Pre-release 7.0.0-beta.1, open for independent review.** Not independently reviewed yet. Expect errors. Sourced corrections are welcome: [CONTRIBUTING.md](CONTRIBUTING.md).

An open registry of ties among members of the Forbes Kazakhstan rankings, companies and state bodies: 478 ties, 291 nodes, a source for every tie. All calculations can be rerun.

> **What “elite” means here.** The publicly visible economic elite as ranked by Forbes Kazakhstan. Owners the editors did not find or could not value are missing. The findings describe the ranking, not all major owners in the country.

## Findings
The question: is the elite being renewed, or are earlier networks reproducing themselves?

- **Names change more than capital.** 23 of the 50 people on the 2013 list are still in the top 50. They hold 73% of its wealth.
- **The top is more stable than the bottom.** Each year 1.5% of the top five leave the top 50, against 17% of those ranked 26–50.
- **Grouping people barely changes this.** Using only ties known by 2013, 19 of 38 groups remain.
- **About half of the assets sold stay within the circle.** Ranking members received 29 of 53 assets with a known buyer. There is no reliable answer by value, because few exact prices are public.
- **Political ties and wealth cannot be separated.** These data do not show which came first.
- **Little is known about how fortunes began.** First money is described for 16 of 127 people, never by a document.

The data do not show a single group. In 2026 the largest connected part of the network holds 20% of the wealth, counting documented periods only.

## What this does not show
A tie, kinship, deal or shared school is not evidence of corruption, coordination, joint control or dependence. Forbes rankings are not a sample of the population, so the chance of entering the elite cannot be estimated from them.

## Layout
| Folder | Contents | License |
|---|---|---|
| [`code/`](code) | calculations in Python, C and JavaScript; tests | MIT |
| [`data/`](data/elite) | registry and results, JSON and CSV | CC BY 4.0 |
| [`reports/`](reports/elite), [`docs/`](docs) | report, sources, interactive page | CC BY 4.0 |

Earlier versions are kept in branches `archive/v1`–`archive/v5`; `archive/v5` is the frozen control version. The [changelog](CHANGELOG.md) records the errors found and how they were fixed. Field values are in Russian.

## Method in brief
Each tie has a type, years, sources and a reliability grade: A primary document, B business press or reference, C a single weak source. Ties count in a given year under six rules, from direct evidence only to an upper bound. Null models use 100,000 random networks, with corrections for 137 tests. Wealth figures are Forbes estimates for 2026 used in every year; they are not a wealth history. The separate v7 panel uses each year's own estimates. An empty value means "unknown".

## Separate study: Timur Turlov
Branch [`research/turlov`](https://github.com/Timur-Urmanov/kazakhstan-elite-network/tree/research/turlov), including a page on [the SEC complaint and Freedom Holding's response](https://github.com/Timur-Urmanov/kazakhstan-elite-network/blob/research/turlov/reports/turlov/SEC_LAWSUIT.en.md). The allegations have not been proven in court.

## Run it
```bash
pip install -r requirements.txt
python3 code/tools/rebuild.py          # all tables, pages and reports, about 4 minutes
python3 -m pytest code/elite/tests
python3 code/tools/audit_release.py    # release audit
```

## Rights
Code is MIT; our own data, reports and graphics are CC BY 4.0. Third-party facts and estimates, including Forbes wealth figures, are attributed but not licensed by us. The fields are listed in [`third_party_fields`](data/elite/third_party_fields.csv), and the question of rights is still open: [THIRD_PARTY.md](THIRD_PARTY.md) (Russian). To cite, see [CITATION.cff](CITATION.cff). The code, source search and texts were prepared with Claude (Anthropic) under the author's direction.
