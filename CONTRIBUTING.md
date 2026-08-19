# Contributing

This project is a research infrastructure, not a popularity list. We prefer fewer entries with verifiable metadata over a large unverified catalogue.

## Add a paper, benchmark, dataset, or tool

Open a pull request with:

- a primary paper or repository link;
- title, year, venue/status, and license when applicable;
- task domain and agent topology;
- horizon and statefulness;
- objective/executable oracle, human labels, or LLM judge;
- reliability metrics used;
- trace availability and reproducibility status;
- one limitation or validity threat.

## Evidence levels

- `verified`: the primary paper/repository and the claimed artefact were checked;
- `metadata-verified`: the link and metadata were checked, but the experiment was not rerun;
- `reported`: the information is taken from the source and awaits independent checking;
- `blocked`: the source or artefact is unavailable or inconsistent.

## Inclusion rules

An entry should materially concern agent evaluation, reliability, robustness, failure diagnosis, recovery, observability, or runtime control. General LLM evaluation tools belong here only when they expose a meaningful agent or trajectory capability.

Do not add marketing claims as measurements. If a number comes from a source's own leaderboard, label it as source-reported and retain the source's scope.

## Data and privacy

Do not commit API keys, private traces, personal data, or unredacted production logs. Public trajectory examples must include provenance and a license.
