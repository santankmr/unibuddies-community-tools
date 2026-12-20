# Architecture

## Current prototype
- FastAPI provides the HTTP API and a minimal browser interface.
- SQLite stores resource metadata.
- Local filesystem stores uploaded files.
- SHA-256 hashes identify duplicate file content.
- Pytest covers core API behaviours.
- GitHub Actions runs the test suite on relevant pushes and pull requests.

## Current data flow
1. A contributor submits a link or uploads a file with metadata.
2. The API validates basic fields and file extension/size.
3. Metadata is stored in SQLite; uploaded content is stored locally.
4. Students search the catalogue and open links or download uploaded files.

## Deliberate limitations
The current design has no authentication, role-based permissions, malware scanning, object storage, audit logging, backups, or production observability. Local SQLite and filesystem storage are intended only for development and demonstration.
