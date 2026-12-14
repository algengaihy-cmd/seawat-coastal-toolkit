# Contributing

Issues and pull requests are welcome.

- Open an issue first for behaviour changes, especially anything touching the
  toe-measurement rule: results must stay reproducible across versions.
- Add a test for every fix. Synthetic UCN files are enough; do not commit
  model output from private projects.
- Keep the core dependency-light (numpy only). Plotting stays optional.
