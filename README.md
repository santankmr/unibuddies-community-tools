# UniBuddies Community Tools

Open-source tools for organising and discovering academic resources shared by student communities.

## Resource Engine (prototype)

The first component is a lightweight resource catalogue. It supports:
- Adding resources by external link or file upload (both submission endpoints are disabled by default)
- Searching titles, descriptions and course metadata
- Filtering by subject, institution and source channel
- Downloading uploaded files in explicitly enabled local test environments
- Recording file hashes to detect duplicate uploads

This is an early proof of concept, not a production student platform.

## Quick start

```bash
cd apps/resource-engine
python -m venv .venv
pip install -r requirements.txt
python -m app.demo_data
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000.

Resource link submissions, file uploads, and file downloads are disabled by default. For isolated local development only, set `UNIBUDDIES_ENABLE_LINK_SUBMISSIONS=true` and/or `UNIBUDDIES_ENABLE_UPLOADS=true` before starting the app. Do not enable unauthenticated submissions, uploads, or file access on an internet-facing service.

## Tests

```bash
pip install -r requirements-dev.txt
pytest
```

## Controlled pilot

See [the controlled student pilot protocol](docs/CONTROLLED_PILOT.md). The current prototype is for local, controlled evaluation only; it is not approved for public deployment or student file uploads.

## Project status

Implemented in this prototype: local SQLite catalogue, resource link creation, upload and download handlers (link submissions and uploads disabled by default), basic search and filters, API health check, and automated tests.

Not implemented: authentication, permissions, malware scanning, cloud storage, Telegram/WhatsApp integrations, Google Drive sync, production backups, or production deployment. Do not use this prototype to store sensitive or private student information.

## Community context

UniBuddies is a student community initiative. Community reach figures and institutional coverage are project-reported and should be treated as estimates unless independently documented.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) and the [contributor invitation guide](docs/CONTRIBUTOR_INVITE.md). Good starting tasks are listed in the [open issues](https://github.com/santankmr/unibuddies-community-tools/issues). The project is released under the MIT License.

## Project and programme notes

- [Controlled student pilot protocol](docs/CONTROLLED_PILOT.md)
- [Claude for Open Source readiness assessment](docs/CLAUDE_FOR_OSS_READINESS.md)
- [Claude for Open Source application draft — not submitted](docs/CLAUDE_FOR_OSS_APPLICATION_DRAFT.md)
