# Claude for Open Source — Readiness Assessment

Last checked: 21 December 2026

Official programme page: https://claude.com/contact-sales/claude-for-oss  
Official terms: https://www.anthropic.com/claude-for-oss-terms

## General requirements

Anthropic's terms require all applicants to be individuals, at least 18 (or the higher local age of majority), resident in a supported location, with a GitHub account in good standing that is at least two years old, public open-source activity in the preceding 90 days, and maintenance or contribution to at least one OSI-approved-licensed project. The terms exclude Anthropic employees, contractors, agents, and immediate or household family members.

The existing `santankmr` account was reported as created on 28 January 2024. That is older than two years as of this assessment date. Recent public commits to this repository are visible. The root `LICENSE` file now contains the full MIT License text, and GitHub's repository API recognises it as `MIT`.

## Published qualification routes

At least one of these must be supported:
- Maintainer/library author: 500+ dependent repositories, 100+ dependent packages, or 200,000+ combined monthly package downloads.
- Core contributor: listed committer or maintainer on a recognised foundation or language project.
- Active contributor: 100+ merged PRs into public repositories the applicant does not own in the preceding 12 months.
- Community builder: 20+ unique external contributors with merged PRs to a repository the applicant maintains in the preceding 12 months.
- Critical infrastructure: repository OpenSSF criticality score of 0.4+.
- Discretionary Ecosystem Impact: the applicant maintains or significantly contributes to a project the open-source ecosystem meaningfully depends on.

Anthropic may discount trivial, duplicative, automated, or otherwise inconsistent activity. Meeting a published threshold does not guarantee approval. Duplicate applications do not speed up review.

## Current evidence for this repository

- Public repository: https://github.com/santankmr/unibuddies-community-tools
- Repository is a very recent proof of concept, created 20 December 2026.
- The root MIT License is now recognised by GitHub's repository API as SPDX `MIT`.
- The project has no demonstrated package downloads or downstream software dependencies.
- Four pull requests have been merged, all authored by `dependabot[bot]` for routine dependency updates (Actions checkout, pytest, FastAPI, and python-multipart). These are automated maintenance updates, not evidence of 20 unique external human contributors.
- Three other Dependabot PRs were closed without merging because the tested updates were applied directly to the main branch or became redundant after other merges.
- There are currently no demonstrated non-bot external contributors with merged PRs. The repository has no stars, forks, or subscribers in the latest repository metadata check.
- A public GitHub pull-request search for merged PRs authored by `santankmr` returned no results in the connected GitHub view; the 100-merged-PR Active Contributor route is therefore not demonstrated.
- It is not a listed foundation or language project.
- No OpenSSF criticality score of 0.4+ has been demonstrated.
- UniBuddies community reach is project-reported at approximately 14,000 students across 20+ colleges and two universities. These figures have not been independently audited. They describe the student community, not software dependents, package downloads, or proven open-source ecosystem dependency.

The current commit history is attributed to the repository-owner account rather than a group of external contributors. The code and documentation have been developed with substantial AI assistance under the project owner's direction. This should not be misrepresented as a record of independently authored human code contributions. Anthropic's terms say automated or insubstantial activity may be discounted.

## Honest application decision

**Do not submit yet.** The general account-age and recent-public-activity conditions appear to be met, but the available evidence does not currently establish a published qualification route. The discretionary route is not a substitute for evidence that the open-source ecosystem meaningfully depends on the project. The student community's size alone does not establish that dependency.

Reassess only when there is real evidence such as independently contributed and reviewed PRs, demonstrable downstream software use, actual package downloads, or another qualifying ecosystem-dependency signal. Do not manufacture metrics, contributor counts, reciprocal PRs, or automated activity.

## Draft: project reach and impact

UniBuddies is a student community initiative focused on improving how students organise and discover academic resources. The community's own estimates indicate a potential reach of approximately 14,000 students across more than 20 colleges and two universities; these figures are project-reported and have not been independently audited.

The open-source Resource Engine is an early prototype intended to reduce fragmentation across resource links and metadata. It provides a searchable local catalogue, subject and institution filters, duplicate detection, and upload/download handlers that are disabled by default and require explicit local-development opt-in. The repository currently has no demonstrated downstream software dependents, package downloads, or external human merged contributors.

This section is a factual draft, not evidence of qualification for the Ecosystem Impact Track. Update it only when independently verifiable usage and contribution evidence exists.

## Draft: intended use of Claude

I would use Claude as an engineering assistant for this open-source project: reviewing architecture and security decisions, improving automated tests, explaining unfamiliar code, drafting and checking technical documentation, and evaluating privacy-conscious integrations. The immediate priorities are authentication and access control, malware scanning, secure file handling, operational safeguards, and a controlled evaluation of resource discovery with consenting students. I would review generated changes, test them, and keep the project open to independent contributions.


## Preparation completed on 21 December 2026

- Added a controlled pilot protocol and invitation guide.
- Added contribution guidelines, issue forms, and a pull request template.
- Added a repeatable five-record synthetic demo seed and closed its implementation issue. Added scoped public issues for accessibility and access-control architecture.
- Corrected the full MIT license text; GitHub now identifies the repository as SPDX MIT.
- Disabled unauthenticated link submissions, file uploads, and file downloads by default; local writes and file access require explicit opt-in.
- Added five fictional, metadata-only demo records and an idempotent seed command.
- Corrected and tested binary-signature checks and added download `nosniff` response headers.
- GitHub Actions passed on the latest application-code, synthetic-seed, and dependency-update commits checked on 21 December 2026.
- GitHub's repository metadata reports the root license as SPDX `MIT`.
- Four automated Dependabot pull requests have been merged; they are not counted as independent human contributions.

These are project preparation steps, not evidence that external contributors have joined or that students have used the prototype.


## Submission checklist — applicant must verify personally

Before signing in and submitting, the individual applicant must personally confirm:
- The GitHub account is in good standing and its age is accurately reflected.
- They satisfy the age and geographic/legal eligibility requirements.
- They are not excluded by the Anthropic relationship or household restrictions.
- The public commits and claimed work are accurately represented.
- A qualifying track is actually supported by evidence at submission time.

The programme is an individual subscription. Do not apply on behalf of UniBuddies as an organisation, submit duplicate applications, or describe AI-generated repository changes as independent human contributions.

## Current verdict

**Application pack prepared; submission intentionally held.** The current evidence does not support a clear qualification track. An application under Ecosystem Impact would be weak because this is a newly created prototype with no demonstrated software dependents, meaningful open-source ecosystem usage, or independent external contributor base. The reported student community reach is relevant project context, but does not establish that the open-source software itself is meaningfully depended on.
