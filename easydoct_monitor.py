import json
import os
import time
from datetime import datetime
from pathlib import Path

import requests
from dotenv import load_dotenv
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import sync_playwright


BASE_URL = "https://www.easydoct.com/rdv/radiologie-grenoble-groupe-du-mail"
ROOT = Path(__file__).resolve().parent
STATE_FILE = ROOT / "state.json"


def required(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise RuntimeError(f"Paramètre manquant dans .env : {name}")
    return value


def send_telegram(message: str) -> None:
    token = required("TELEGRAM_BOT_TOKEN")
    chat_id = required("TELEGRAM_CHAT_ID")
    response = requests.post(
        f"https://api.telegram.org/bot{token}/sendMessage",
        json={"chat_id": chat_id, "text": message, "disable_web_page_preview": False},
        timeout=20,
    )
    response.raise_for_status()


def read_previous_signature() -> str:
    try:
        return json.loads(STATE_FILE.read_text(encoding="utf-8")).get("signature", "")
    except (FileNotFoundError, json.JSONDecodeError):
        return ""


def save_signature(signature: str) -> None:
    STATE_FILE.write_text(json.dumps({"signature": signature}), encoding="utf-8")


def check_once() -> tuple[str, str]:
    birth_date = required("PATIENT_BIRTH_DATE")
    cutoff = datetime.strptime(required("CUTOFF_DATE"), "%d/%m/%Y").date()

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        page = browser.new_page(locale="fr-FR")
        page.goto(BASE_URL, wait_until="domcontentloaded", timeout=45_000)

        page.get_by_role("combobox").first.click()
        page.get_by_role("option", name="Sénologie - Mammographie", exact=True).click()
        page.get_by_role("combobox", name="Choisissez votre examen").click()
        page.get_by_role("option", name="Echographie Mammaire", exact=True).click()

        dob = page.locator("#patientDateOfBirth")
        dob.click()
        dob.press_sequentially(birth_date.replace("/", ""), delay=35)
        dob.press("Enter")

        # Lieu et praticien restent sur « indifférent » : la recherche couvre
        # automatiquement tous les centres proposés pour cet examen.
        page.get_by_role("button", name="Rechercher un rendez-vous", exact=True).click()
        page.wait_for_timeout(3_000)

        first_date_text = page.locator("#InputStart").input_value().strip()
        first_date = datetime.strptime(first_date_text, "%d/%m/%Y").date()
        times = page.get_by_role("heading", name="Disponibilités").locator("xpath=following::table[1] button").all_inner_texts()
        times = sorted({value.strip() for value in times if value.strip()})
        browser.close()

    if first_date < cutoff and times:
        signature = f"{first_date.isoformat()}|{'|'.join(times)}"
        readable = first_date.strftime("%d/%m/%Y")
        message = (
            "🚨 Créneau Easydoct détecté !\n\n"
            f"Examen : Échographie mammaire\nDate : {readable}\n"
            f"Horaire(s) affiché(s) : {', '.join(times)}\n"
            "Lieu : tous les centres du Groupe du Mail recherchés\n\n"
            f"Réserver manuellement : {BASE_URL}"
        )
        return signature, message

    return "none", ""


def main() -> None:
    load_dotenv(ROOT / ".env")
    interval_minutes = int(os.getenv("CHECK_INTERVAL_MINUTES", "20"))
    previous = read_previous_signature()
    run_once = os.getenv("RUN_ONCE", "false").lower() == "true"
    print(f"Surveillance démarrée : vérification toutes les {interval_minutes} minutes.")

    while True:
        try:
            signature, message = check_once()
            now = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            print(f"[{now}] Résultat : {signature}")
            if message and signature != previous:
                send_telegram(message)
                print("Alerte Telegram envoyée.")
            save_signature(signature)
            previous = signature
        except PlaywrightTimeoutError as error:
            print(f"Easydoct n'a pas répondu à temps : {error}")
        except Exception as error:
            print(f"Erreur : {error}")

        if run_once:
            break

        time.sleep(interval_minutes * 60)


if __name__ == "__main__":
    main()
