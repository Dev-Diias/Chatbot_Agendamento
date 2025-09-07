from flask import Flask, request, jsonify
import os
import requests

app = Flask(__name__)

# O token de verificação que você criou na Meta
VERIFY_TOKEN = os.environ.get('VERIFY_TOKEN', 'meu_token_secreto_123')

# Informações da sua API. Substitua os valores abaixo com as suas credenciais.
# O token de acesso que você acabou de gerar
ACCESS_TOKEN = "EAAPBkw3T8WEBPTRgXConIWlbWSEaeSsgsfe61uMNSNM2MI8ENgEhw8H2n6nj1kw2655vMZB1v9re4WQLNtXyZBudG0pPeZClSOLWmZCZCJhkjA4Id9MlUZB0NXRf5WPGbVFWlXnfg7RVtDtpf4XXG9jJiwpAa6Rc3DhQZBFG96WPrC0GcfEvVhhTEn4H6G8nzCZAbqQbiZCrnMJhY95CBfv07lSW3ioW1koR5V3ssLWRQOZCW2iQZDZD"
# O ID do número de telefone
WHATSAPP_PHONE_ID = "847118711817855"

@app.route('/webhook', methods=['GET'])
def verify_webhook():
    # Isso é usado pelo WhatsApp para verificar o webhook
    mode = request.args.get('hub.mode')
    token = request.args.get('hub.verify_token')
    challenge = request.args.get('hub.challenge')

    if mode and token:
        if mode == 'subscribe' and token == VERIFY_TOKEN:
            print("Webhook verificado com sucesso!")
            return challenge, 200
        else:
            return jsonify({"error": "Token de verificação inválido"}), 403
    return jsonify({"error": "Parâmetros ausentes"}), 400

@app.route('/webhook', methods=['POST'])
def handle_webhook():
    data = request.get_json()
    print("Mensagem recebida:", data)

    # Verifica se a mensagem veio de um usuário
    try:
        if data['entry'][0]['changes'][0]['value']['messages'][0]['type'] == 'text':
            from_number = data['entry'][0]['changes'][0]['value']['messages'][0]['from']

            # Responda com uma mensagem simples
            send_whatsapp_message(from_number, "Olá! Recebi sua mensagem. Isso é um teste.")
    except (IndexError, KeyError):
        pass

    return jsonify({"status": "ok"}), 200

def send_whatsapp_message(to_number, text_message):
    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }
    data = {
        "messaging_product": "whatsapp",
        "to": to_number,
        "type": "text",
        "text": {
            "body": text_message
        }
    }
    
    url = f"https://graph.facebook.com/v19.0/{WHATSAPP_PHONE_ID}/messages"
    response = requests.post(url, headers=headers, json=data)
    
    if response.status_code == 200:
        print("Mensagem enviada com sucesso!")
    else:
        print(f"Erro ao enviar mensagem: {response.status_code}")
        print(response.json())

if __name__ == '__main__':
    app.run(port=5000)