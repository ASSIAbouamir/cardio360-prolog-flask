# Cardio360

[Version française](README.fr.md)

A student project that combines a SWI-Prolog knowledge base with a Flask web application. Six chatbots ask about symptoms and risk factors, then show a score computed by Prolog rules.

![Coronary heart disease chatbot](docs/screenshot.png)

> **Not a medical tool.** The rules cite no clinical source and have not been validated. Do not use the scores for a real health decision.

## What it does

| Topic | Page | Prolog knowledge base |
|---|---|---|
| Coronary heart disease | `/chat` | `cad_chatbot.pl` |
| Heart failure | `/heart_failure_chatbot/f` | `heart_failure_chatbot.pl` |
| Thromboembolic disease | `/mte_chatbot` | `thrombo_embolic_chatbot.pl` |
| Stroke | `/stroke_chatbot` | `avc_chatbot.pl` |
| Heart valve disease | `/heart_valve` | `hvd_chatbot_Valve.pl` |
| General | `/chatbot` | `chatbot_diagnostic.pl` |

The application also has a risk form with a downloadable PDF report, and an appointment form that can send a confirmation e-mail.

Python and Prolog communicate through [pyswip](https://github.com/yuce/pyswip). Python handles the conversation; Prolog holds the questions, weights, advice and score calculation.

## Run it

You need Python 3.10 or later and [SWI-Prolog](https://www.swi-prolog.org/Download.html). On Windows, add the `bin` folder of SWI-Prolog to your `PATH`.

```bash
git clone https://github.com/ASSIAbouamir/cardio360-prolog-flask.git
cd cardio360-prolog-flask
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cd projet_prolog
python app.py
```

Open `http://127.0.0.1:5000`. To send appointment e-mails, set the `EMAIL_ADDRESS` and `EMAIL_PASSWORD` environment variables first.

## Tests

```bash
pip install pytest
pytest
```

The tests run the real Prolog engine. They complete each questionnaire twice and check that the second patient's score ignores the first patient's answers.

## Limits

- The conversation state is shared by everyone using the server, so only one person can use a chatbot at a time.
- The thromboembolic questionnaire reuses the stroke questions.
- Several `.pl` files, such as `Arythmie.pl`, are drafts that the application does not load.

The interface uses free HTML templates, including one from [Colorlib](https://colorlib.com).
