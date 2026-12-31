# Athlete Tracking & Training Software

CodeBox's monorepo for athlete video analysis and training tools.

## Sprint 1 CV setup

The CV package uses Python 3.11, which uv can install during setup. [Install uv](https://docs.astral.sh/uv/getting-started/installation/)

```sh
cd packages/cv-core
uv sync --locked
uv run --locked athlete-cv --help
uv run --locked pytest
uv run --locked ruff check .
uv run --locked ruff format --check .
```

Install FFmpeg for video preprocessing. Check the installation with `ffmpeg -version` and `ffprobe -version`.

Git ignores the root `data/`, `runs/`, and `models/` directories. Keep athlete footage and participant records in approved restricted storage.

## Team

- [Vivaan Sinha](https://www.linkedin.com/) - Project Manager
- [Usman Tahir](https://www.linkedin.com/in/usmantahir2023/) - Tech Lead
- [Wieland Rodriguez](https://www.linkedin.com/) - Tech Lead
- [Sheetal Garg](https://www.linkedin.com/) - Designer
- [Saman Sepehr](https://www.linkedin.com/) - Developer
- [Lorinc Heutchy](https://www.linkedin.com/) - Developer
- [Rotanak Lim](https://www.linkedin.com/) - Developer
- [Dhruv Jadhav](https://www.linkedin.com/) - Developer

## Contributing

Visit [contributing.md](docs/contributing.md) on info for how to contribute to this repo.
