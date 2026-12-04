# Linguistics Quiz REST API

An educational REST API for practicing introductory linguistics, developed as a collaborative ALAO course project at Université Grenoble Alpes (November 2025).

**Contributors:** Wenci LI and Hongmin XIE. The project extends course starter code credited to Nicolas David in `main.py`.

## Features

- Generate randomized quizzes by topic, difficulty and requested question count.
- Add new questions and persist them to a tab-separated file.
- Request and response models with Pydantic.
- Explicit HTTP 400 and 404 responses for invalid sampling requests and unmatched filters.
- Interactive OpenAPI documentation through Swagger UI.

## Dataset

The supplied `questions.csv` is tab-separated (TSV despite its extension). It contains 101 questions across 10 linguistic categories and three difficulty levels: Débutant (30), Intermédiaire (55), Avancé (16). The educational material is based on *Introduction à la linguistique* (Bobokalonov & Bobokalonov, 2022).

## Run locally

Python 3.12 is recommended, matching the original project environment.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn main:api --reload
```

Run these commands from the repository root. Open http://127.0.0.1:8000/docs for interactive documentation.

## API endpoints

| Method | Path | Purpose |
| --- | --- | --- |
| GET | `/` | Welcome message |
| GET | `/verify` | Service status |
| POST | `/generate_quiz` | Generate a random quiz |
| POST | `/create_question` | Append a question to the dataset |

Example:

```bash
curl -X POST http://127.0.0.1:8000/generate_quiz \
  -H 'Content-Type: application/json' \
  -d '{"level":"Débutant","categories":["Syntaxe"],"number_of_questions":3}'
```

`requests.sh` includes further examples. Its final request modifies the question file; run it on a disposable copy if you want to preserve the original dataset.

## Documentation

- [Original development notes (French)](docs/development-notes.txt)
- [Original project presentation (French)](docs/project-presentation.pdf)

## Scope and limitations

This is an academic prototype, not a production service. Quiz responses include answer keys; persistence uses a local file and in-memory records, without authentication or concurrent-write protection. Optional answers and input validation could be strengthened. The original implementation is retained, and some documented errors in the creation endpoint are not explicitly handled. The presentation uses abbreviated endpoint names; the source code is the reference for actual paths.

## Attribution and publication

This repository preserves the original course-code attribution and student contributors. No open-source license is asserted. Confirm permission to redistribute starter code, the question dataset, and presentation materials before making the repository public.
