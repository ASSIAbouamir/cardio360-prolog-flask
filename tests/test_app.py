"""Tests de l'application avec le vrai moteur SWI-Prolog."""

import os
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent / "projet_prolog"
os.chdir(ROOT)  # les bases .pl et les images sont chargées par chemin relatif
sys.path.insert(0, str(ROOT))

import app as cardio  # noqa: E402

PATIENT = {"first_name": "Ana", "last_name": "Test", "email": "ana@example.com", "phone": "0600000000", "age": "60", "gender": "male"}


@pytest.fixture
def client():
    return cardio.app.test_client()


@pytest.mark.parametrize("page", ["/", "/about", "/service", "/contact", "/appointment", "/chatbot", "/form1", "/pre", "/heart_valve", "/mte_chatbot", "/stroke_chatbot"])
def test_pages_open_with_the_medical_warning(client, page):
    response = client.get(page)
    assert response.status_code == 200
    assert "not a medical tool" in response.text


def test_more_risk_factors_give_a_higher_score():
    low = cardio.predict_cad(30, "female", [], [])["probability"]
    high = cardio.predict_cad(70, "male", ["chest_pain", "cardiac_arrest"], ["smoking", "diabetes"])["probability"]
    assert low == 0
    assert low < high <= 100


def test_risk_form(client):
    assert "Your risk is" in client.post("/pre", data={**PATIENT, "chest_pain": "yes"}).text


def test_pdf_report(client):
    response = client.get("/download_report", query_string={**PATIENT, "prediction": "demo"})
    assert response.data.startswith(b"%PDF")
    assert client.get("/download_report").status_code == 400


def test_email_needs_configuration(client, monkeypatch):
    monkeypatch.setattr(cardio, "EMAIL_PASSWORD", None)
    assert client.post("/send_email", data={}).status_code == 503


def evaluate(client, url, answer, age):
    """Répond à tout le questionnaire et retourne le score affiché."""
    message = "1"
    for step in range(40):
        reply = client.post(url, json={"message": message}).get_json()["reply"]
        score = re.search(r"([\d.]+) ?%", reply)
        if step and score:
            return float(score[1])
        if "age" in reply:
            message = str(age)
        elif "gender" in reply.lower() and "yes" not in reply:
            message = "male"
        else:
            message = answer
    raise AssertionError(f"pas de score, dernier message : {reply}")


@pytest.mark.parametrize(
    "url",
    [
        "/coronie/chat",
        "/heart_failure_chatbot/chattt",
        "/mte_chatbot/chat",
        "/stroke_chatbot/chat",
        "/Heart_Valve_Disease/chat",
        "/diagnostic/chat",
    ],
)
def test_a_new_evaluation_ignores_the_previous_patient(client, url):
    assert evaluate(client, url, "yes", 70) > 40
    assert evaluate(client, url, "no", 30) < 10
