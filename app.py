from flask import Flask, request, Response
from plivo import RestClient
from plivo.xml import (
    ResponseElement,
    SpeakElement,
    GetDigitsElement
)

app = Flask(__name__)

# =====================
# PLIVO CREDENTIALS
# =====================
AUTH_ID = "YOUR_PLIVO_AUTH_ID"
AUTH_TOKEN = "YOUR_PLIVO_AUTH_TOKEN"


# =====================
# PHONE NUMBERS
# =====================
PLIVO_NUMBER = "14692463987"
USER_NUMBER = "918296069207"     # your number
AGENT_NUMBER = "14692463990"     # placeholder agent

# =====================
# NGROK URL
# =====================
BASE_URL = "https://nonadapting-dale-overtheatrically.ngrok-free.dev"

client = RestClient(AUTH_ID, AUTH_TOKEN)

# =====================
# TRIGGER CALL
# =====================
@app.route("/call", methods=["GET"])
def call():
    client.calls.create(
        from_=PLIVO_NUMBER,
        to_=USER_NUMBER,
        answer_url=f"{BASE_URL}/ivr",
        answer_method="GET"
    )
    return "Call triggered"

# =====================
# LEVEL 1: LANGUAGE MENU
# =====================
@app.route("/ivr", methods=["GET", "POST"])
def ivr():
    response = ResponseElement()

    response.add(
        SpeakElement(
            "Welcome to the Plivo IVR demo. "
            "Press 1 for English. "
            "Press 2 for Spanish."
        )
    )

    response.add(
        GetDigitsElement(
            action=f"{BASE_URL}/language",
            method="POST",
            timeout=15,
            retries=1,
            num_digits=1
        )
    )

    return Response(response.to_string(), mimetype="application/xml")

# =====================
# LANGUAGE ROUTING
# =====================
@app.route("/language", methods=["POST"])
def language():
    digit = request.form.get("Digits")
    response = ResponseElement()

    if digit == "1":
        # Speak English menu options
        response.add(
            SpeakElement(
                "You have selected English. "
                "Press 1 to play a short audio message. "
                "Press 2 to connect to a live associate."
            )
        )
        response.add(
            GetDigitsElement(
                action=f"{BASE_URL}/english",
                method="POST",
                timeout=15,
                retries=1,
                num_digits=1
            )
        )

    elif digit == "2":
        # Speak Spanish menu options
        response.add(
            SpeakElement(
                "Ha seleccionado español. "
                "Presione 1 para escuchar un mensaje de audio. "
                "Presione 2 para hablar con un agente."
            )
        )
        response.add(
            GetDigitsElement(
                action=f"{BASE_URL}/spanish",
                method="POST",
                timeout=15,
                retries=1,
                num_digits=1
            )
        )

    else:
        response.add(SpeakElement("Invalid input. Goodbye."))

    return Response(response.to_string(), mimetype="application/xml")

# =====================
# LEVEL 2: ENGLISH OPTIONS
# =====================
@app.route("/english", methods=["POST"])
def english():
    digit = request.form.get("Digits")
    response = ResponseElement()

    if digit == "1":
        response.add(
            SpeakElement(
                "This is an English audio message. "
                "The multi level IVR is working correctly."
            )
        )

    elif digit == "2":
        response.add(
            SpeakElement(
                "Connecting you to a live associate. "
                "This is a placeholder demonstration."
            )
        )

    else:
        response.add(SpeakElement("Invalid input."))

    return Response(response.to_string(), mimetype="application/xml")

# =====================
# LEVEL 2: SPANISH OPTIONS
# =====================
@app.route("/spanish", methods=["POST"])
def spanish():
    digit = request.form.get("Digits")
    response = ResponseElement()

    if digit == "1":
        response.add(
            SpeakElement(
                "Este es un mensaje de audio en español. "
                "El sistema funciona correctamente."
            )
        )

    elif digit == "2":
        response.add(
            SpeakElement(
                "Conectándolo con un agente. "
                "Esta es una demostración."
            )
        )

    else:
        response.add(SpeakElement("Entrada inválida."))

    return Response(response.to_string(), mimetype="application/xml")

# =====================
# RUN SERVER
# =====================
if __name__ == "__main__":
    app.run(port=5000)
