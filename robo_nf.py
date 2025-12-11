import telebot
import pyautogui
import time
import os

# --- CONFIGURAÇÃO ---
CHAVE_API = "COLE_SEU_TOKEN_AQUI"  # O Token do BotFather
bot = telebot.TeleBot(CHAVE_API)

# Função que o robô executa quando recebe comando
@bot.message_handler(func=lambda message: True)
def emitir_nota(mensagem):
    pedido_id = mensagem.text
    chat_id = mensagem.chat.id
    
    bot.reply_to(mensagem, f"Recebido! Iniciando emissão para pedido {pedido_id}...")

    # --- INÍCIO DO RPA (Ajustar coordenadas) ---
    # Dica: Use print(pyautogui.position()) num script separado para descobrir onde clicar
    
    # 1. Clicar no ERP (focar na janela)
    pyautogui.click(x=100, y=200) 
    time.sleep(1)

    # 2. Ir para menu de Vendas
    pyautogui.hotkey('ctrl', 'v') # Exemplo de atalho do ERP
    time.sleep(2)

    # 3. Digitar o pedido
    pyautogui.write(pedido_id)
    pyautogui.press('enter')
    time.sleep(3) # Espera o ERP carregar

    # 4. Clicar em "Emitir NF"
    pyautogui.click(x=500, y=600) 
    time.sleep(10) # Tempo para processar e gerar PDF

    # --- ENVIAR O ARQUIVO DE VOLTA ---
    # Vamos supor que o ERP salve sempre na pasta Downloads com nome padrao
    arquivo_pdf = r"C:\Users\Voce\Downloads\nota_fiscal.pdf"
    
    if os.path.exists(arquivo_pdf):
        with open(arquivo_pdf, 'rb') as pdf:
            bot.send_document(chat_id, pdf)
        bot.send_message(chat_id, "✅ Nota emitida com sucesso!")
    else:
        bot.send_message(chat_id, "❌ Erro: Não encontrei o PDF gerado.")

# Mantém o robô rodando eternamente
bot.polling()
