# Security Policy

This project is an experimental prototype and is not suitable for production deployment or sensitive data.

Please do not publish exploitable vulnerabilities as public issues. Report suspected security problems privately to the repository maintainers with reproduction steps and potential impact.

Before any public deployment, the project needs authentication, authorisation, upload malware scanning, rate limiting, secure storage, backups, and a privacy review.

## Current prototype limitations

The upload endpoint currently checks the filename extension and enforces a 25 MB size limit. It does **not** verify file contents, inspect files for malware, or treat the browser-supplied MIME type as trustworthy. These checks are not a security boundary.

Until the missing safeguards are implemented and reviewed:

- Run the prototype only in a trusted local or controlled test environment.
- Do not expose the upload endpoint to the public internet.
- Do not upload confidential, personal, copyrighted-without-permission, or otherwise sensitive material.
- Treat every uploaded file and every external resource link as untrusted.
- Do not assume that a successful upload means a file is safe to open or share.

A public pilot must add authentication and authorisation, content-based file validation, malware scanning, request throttling, private storage, backup and retention controls, abuse reporting/takedown procedures, and a privacy review.
