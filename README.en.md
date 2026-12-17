# Kazakhstan Elite Network, 1991–2026

> **This is the working branch `research/v7-elite-reproduction`.** The audit is not finished. The public version is on `main`. It adds all 14 annual Forbes Kazakhstan rankings (2013–2026) and fixes a look-ahead bias in the v6 test of political ties: with ties dated before the 2013 ranking only, 10 of 19 linked and 13 of 31 unlinked members stayed in the top 50 (p = 0.56).

[![CI](https://github.com/Timur-Urmanov/kazakhstan-elite-network/actions/workflows/ci.yml/badge.svg)](https://github.com/Timur-Urmanov/kazakhstan-elite-network/actions/workflows/ci.yml) · [Русский](README.md) · [Interactive page (Russian)](https://timur-urmanov.github.io/kazakhstan-elite-network/) · [Report (Russian)](reports/elite/REPORT.md)

> **Pre-release 6.0.0-beta.1.** Not independently reviewed yet. Expect errors. Sourced corrections are welcome: [CONTRIBUTING.md](CONTRIBUTING.md).

An open registry of ties among members of the Forbes Kazakhstan rankings, companies and state bodies: 478 ties, 291 nodes, a source for every tie. All calculations can be rerun.

## Findings
The question: is the elite being renewed, or are earlier networks reproducing themselves?

- **Most of the capital stayed with earlier members.** People on the 2013 list hold 73% of the wealth in the top 50 rows of 2026. Newcomers with a tie to them before entry hold another 5.3%. Depending on how a group is defined, the share kept by earlier groups ranges from 73% to 91%.
- **Names change faster.** 23 of the 50 people on the 2013 list remain in the 2026 top 50.
- **The data do not show a single group.** In 2026 the largest connected part of the network holds 20% of the wealth, counting documented periods only.
- **How independent the newcomers are is unknown.** $0.9–8.3 billion belongs to newcomers with no tie found before entry. Not finding a tie does not prove there was none.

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
Each tie has a type, years, sources and a reliability grade: A primary document, B business press or reference, C a single weak source. Ties count in a given year under six rules, from direct evidence only to an upper bound. Null models use 100,000 random networks, with corrections for 137 tests. Wealth figures are Forbes estimates for 2026 used in every year; they are not a wealth history. An empty value means "unknown".

## Separate study: Timur Turlov
Branch [`research/turlov`](https://github.com/Timur-Urmanov/kazakhstan-elite-network/tree/research/turlov), including a page on [the SEC complaint and Freedom Holding's response](https://github.com/Timur-Urmanov/kazakhstan-elite-network/blob/research/turlov/reports/turlov/SEC_LAWSUIT.en.md). The allegations have not been proven in court.

## Run it
```bash
pip install -r requirements.txt
python3 code/elite/src/layout.py && python3 code/elite/src/build.py
python3 code/elite/src/page.py && python3 code/elite/src/docs.py
python3 -m pytest code/elite/tests
```

## Rights
Code is MIT; our own data, reports and graphics are CC BY 4.0. Third-party facts and estimates, including Forbes wealth figures, are attributed but not licensed by us: see [THIRD_PARTY.md](THIRD_PARTY.md) (Russian). To cite, see [CITATION.cff](CITATION.cff). The code, source search and texts were prepared with Claude (Anthropic) under the author's direction.
