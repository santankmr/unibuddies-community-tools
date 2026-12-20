# Controlled Student Pilot Protocol

## Purpose

Evaluate whether the Resource Engine makes it easier for students to find and share approved academic resources. This is a research and usability exercise, not a public launch.

## Current go / no-go decision

**NO-GO for internet-facing or real-document uploads.** The prototype has no authentication or authorisation, no malware scanning, no rate limiting, and no production storage or backup controls. Link submissions, uploads, and downloads are disabled by default; local-only opt-in flags exist for development. Basic file-signature checks are not a security boundary.

Until those controls are implemented and reviewed, do not:
- Deploy the app to a public URL.
- Invite students to upload their own files.
- Collect names, phone numbers, email addresses, student IDs, grades, or other personal data.
- Upload confidential, private, or copyrighted material without permission.

## Safe preparation that can happen now

1. Run the app locally on a trusted device.
2. From `apps/resource-engine`, run `python -m app.demo_data` to load five fictional metadata-only records. The command is safe to rerun.
3. Use only synthetic/demo resources created for testing, or links to materials that are already public and approved for sharing.
4. Ask a small number of volunteers to try search and filtering while the operator is present.
5. Do not ask volunteers to sign in or provide identifying details.
6. Explain that this is an experimental prototype and that feedback is optional.
7. Record feedback without names or contact details.

## Suggested usability tasks

Ask each volunteer to:
- Find a sample resource by title keyword.
- Find resources by subject.
- Identify whether the result metadata is sufficient to judge relevance.
- Explain what information they expected but could not find.
- Describe any confusing wording or navigation.

Do not use the upload feature in a student-facing session until the security gates above are cleared.

## Feedback questions

1. What were you trying to find?
2. Did search results make the right resource easy to identify?
3. Which filters would be most useful?
4. What metadata was missing or unclear?
5. Did anything feel confusing or inaccessible?
6. What is the one improvement that would make this useful to you?

## Operator notes

For each session, record only:
- Anonymous session code (e.g. P01).
- Date (optional; use a broad week if exact date is unnecessary).
- Task completed / not completed.
- Issue observed.
- Suggested improvement.

Do not record names, handles, phone numbers, email addresses, institution IDs, or sensitive personal information.

## Exit criteria before any wider pilot

A wider pilot must remain blocked until all of the following are complete and reviewed:
- Authentication and role-based authorisation.
- Content-aware validation appropriate to each supported format.
- Malware scanning with a defined quarantine and failure policy.
- Rate limiting and abuse controls.
- Private file storage with access controls; no public bucket or guessable file paths.
- Backup, retention, deletion, and takedown procedures.
- Privacy notice, data minimisation, consent flow, and contact for concerns.
- Security review and documented incident-response owner.
- Test coverage for access control, upload limits, malformed files, and failure cases.

## Reporting

Publish only aggregated, non-identifying findings. Distinguish observed results from estimates and anecdotes. Do not claim adoption, impact, or student satisfaction from a handful of usability sessions.
