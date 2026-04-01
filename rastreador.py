import os
import requests
import json
from bs4 import BeautifulSoup
from dotenv import load_dotenv

load_dotenv()

# ==============================================================================
# CONFIGURAÇÕES PRINCIPAIS (Altere estas variáveis conforme necessário)
# ==============================================================================

# Insira a URL exata da página de editais da UFRJ que deseja monitorar.
# Exemplo fictício de URL, altere para o link real quando for testar.
TELEGRAM_TOKEN = os.getenv('TELEGRAM_TOKEN')
CHAT_ID = os.getenv('CHAT_ID')

URL_ALVO = "https://acessograduacao.ufrj.br/" 

# Insira as palavras-chave que o script deve procurar na página.
# Para o seu caso, estamos buscando a reclassificação do curso específico.
PALAVRAS_CHAVE = [
    "Gestão Pública para o Desenvolvimento Econômico e Social",
    "GPDES",
    "Reclassificação",
    "Convocação",
    "Marlon Cunha Lima",
    "Thawany Cristina Vicente Santos",
    "Entrevista"
]

# ==============================================================================
# LÓGICA DO SCRIPT
# ==============================================================================

def enviar_mensagem_telegram(mensagem):
    """
    Envia uma mensagem para o chat do Telegram configurado.
    """
    url = f'https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage'
    payload = {'chat_id': CHAT_ID, 'text': mensagem}
    try:
        requests.post(url, json=payload)
    except Exception as e:
        print(f"[!] Erro ao enviar mensagem para o Telegram: {e}")

def verificar_atualizacoes():
    """
    Função principal que acessa o site e procura pelas palavras-chave indicadas.
    """
    print(f"[*] Iniciando acesso à página: {URL_ALVO}")
    
    try:
        # 1. Fazendo uma requisição HTTP GET para a URL especificada.
        # Isso simula o comportamento de um navegador acessando a página web.
        resposta = requests.get(URL_ALVO)
        
        # 2. Verifica se a requisição foi bem-sucedida.
        # O código 200 significa "OK". Se ocorrer um erro (ex: 404 página não encontrada),
        # a linha abaixo irá interromper o fluxo gerando uma exceção (Exception).
        resposta.raise_for_status()
        
    except requests.exceptions.RequestException as erro:
        # Se houver algum erro de conexão ou de link inválido, exibimos a mensagem de erro.
        print(f"[!] Erro crítico ao tentar acessar o site: {erro}")
        return

    # 3. Se a página foi carregada com sucesso, repassamos o conteúdo HTML para o BeautifulSoup.
    # O BeautifulSoup é a ferramenta que transforma o código-fonte HTML desorganizado em uma 
    # estrutura que o Python consegue ler e pesquisar facilmente.
    sopa = BeautifulSoup(resposta.content, 'html.parser')
    
    # 4. Extraímos todo o texto legível/visível da página HTML, retirando as partes de código estrutural.
    texto_da_pagina = sopa.get_text(separator=' ', strip=True)
    
    # 5. Convertendo todo o texto para letras minúsculas.
    # Fazemos isso para facilitar a busca, evitando que o script deixe de encontrar uma palavra
    # apenas porque "Reclassificação" começou com 'R' maiúsculo e a nossa busca não.
    texto_minusculo = texto_da_pagina.lower()
    
    print("[*] Procurando pelas palavras-chave...")
    
    # Variável para acompanhar se encontramos tudo
    encontramos_todas = True
    
    # 6. Verificando se as palavras-chave definidas no topo estão presentes no conteúdo da página.
    for palavra in PALAVRAS_CHAVE:
        # Verifica cada palavra individualmente (também convertida para minúsculo para a comparação ser justa)
        if palavra.lower() in texto_minusculo:
            print(f"  [+] Palavra encontrada: '{palavra}'")
        else:
            print(f"  [-] Palavra não encontrada nesta página: '{palavra}'")
            encontramos_todas = False
            
    # 7. Resumo do resultado final
    print("\n" + "="*60)
    if encontramos_todas:
        print("[ALERTA] Todas as palavras-chave foram encontradas na página!")
        print("Consulte a URL manualmente pois a lista de reclassificação pode ter sido publicada.")
        enviar_mensagem_telegram(f'🚨 ALERTA: Atualização detectada na página da UFRJ! Acesse: {URL_ALVO}')
    else:
        print("[INFO] Não encontramos todas as palavras-chave desta vez. Nada de novo.")
    print("="*60 + "\n")

# Este bloco condicional garante que o código abaixo só será executado 
# se este arquivo for rodado diretamente (e não caso seja importado dentro de outro projeto Python)
if __name__ == "__main__":
    print("-" * 60)
    print("RASTREADOR WEB INICIADO")
    print("-" * 60)
    enviar_mensagem_telegram('✅ Monitor de editais GPDES ativado com sucesso!')
    verificar_atualizacoes()
    print("Processo finalizado.")
