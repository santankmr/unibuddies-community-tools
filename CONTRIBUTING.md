# Contributing

Thanks for helping improve UniBuddies Community Tools. Contributions from students, educators, and software developers are welcome.

## Good first contributions

- Improve search and filtering tests.
- Improve accessibility and mobile usability.
- Improve setup instructions and examples.
- Add synthetic sample resources and test fixtures.
- Review documentation for clarity.

Please check the open issues before starting substantial work. For a new idea, open an issue first so effort is not duplicated.

## Development setup

1. Fork the repository and create a focused branch.
2. Set up the Resource Engine using the README instructions.
3. Install development dependencies with `pip install -r requirements-dev.txt` from `apps/resource-engine`.
4. Run `pytest -q` from `apps/resource-engine`.
5. Add or update tests for behaviour changes.
6. Open a pull request describing the problem, solution, testing performed, and any security or privacy implications.

## Contribution expectations

- Keep pull requests focused and explain the user problem they solve.
- Do not include student records, private documents, credentials, access tokens, or copyrighted course material without permission.
- Use synthetic data in tests and screenshots.
- Do not add analytics or telemetry that collects personal data without an explicit privacy review.
- Do not claim a security improvement is malware protection unless it actually includes malware detection.
- Disclose AI-generated code or documentation where relevant and review it before submission.
- Be respectful and follow the Code of Conduct.

## Scope

The current application is an experimental local prototype. Authentication, production storage, malware scanning, and public deployment are not yet implemented. Do not propose deploying it for real student uploads without addressing the security requirements in `SECURITY.md`.
