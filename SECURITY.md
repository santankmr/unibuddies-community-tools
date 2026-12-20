# Security Policy

UniBuddies Community Tools is an experimental prototype. It is not approved for production deployment or for storing sensitive or personal data.

## Reporting a vulnerability

Please do not publish exploitable vulnerabilities as public issues. Report suspected security problems privately to the repository maintainers with reproduction steps and potential impact. Do not include real student records, credentials, or private documents in a report.

## Current safeguards and limitations

The upload handler enforces a 25 MB size limit, checks filename extensions, computes SHA-256 hashes for duplicate detection, and performs basic signature checks for supported PDF, image, Office, TXT, and CSV files. These checks reject some mismatched files but are not comprehensive format validation and do not detect malware. Office archive contents are not inspected, and the browser-supplied MIME type is not trusted as evidence of file safety.

**Resource link submissions, file uploads, and file downloads are disabled by default.** Link submissions can be enabled with `UNIBUDDIES_ENABLE_LINK_SUBMISSIONS=true`, and file uploads/downloads with `UNIBUDDIES_ENABLE_UPLOADS=true`, for isolated local development only. Do not enable unauthenticated writes or file access on an internet-facing service.

## Do not use this prototype for

- Public internet-facing deployment.
- Real student uploads or confidential/private documents.
- Personal information such as names, phone numbers, email addresses, student IDs, or grades.
- Copyrighted academic material unless you have permission to distribute it.

Treat every external link and any test upload as untrusted. A successful upload does not mean a file is safe to open or share.

## Requirements before a wider pilot

A wider pilot remains blocked until authentication and authorisation, malware scanning with a fail-closed policy, rate limiting and abuse controls, private file storage, backup and retention controls, deletion and takedown procedures, a privacy notice and consent flow, operational monitoring, and an independent security review are completed.
