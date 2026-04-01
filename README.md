# Radar de Editais - UFRJ (Web Scraper + Telegram) 📡

## 💻 Sobre o Projeto
Script em Python desenvolvido para monitorar automaticamente a página de acesso à graduação da UFRJ. O sistema realiza web scraping em busca de termos específicos (como convocações, reclassificações e listas de espera para o curso de Gestão Pública para o Desenvolvimento Econômico e Social - GPDES) e envia alertas em tempo real direto para o celular via bot do Telegram.

## 🚀 Tecnologias Utilizadas
- **Python 3**
- **BeautifulSoup4** (Extração de dados do HTML)
- **Requests** (Requisições HTTP e consumo da API do Telegram)
- **python-dotenv** (Segurança e gerenciamento de variáveis de ambiente)
- **Task Scheduler / Cron** (Automação de execução em segundo plano)

## ⚙️ Como Funciona
O script acessa a URL alvo disfarçado de navegador, faz a leitura do texto invisível da página e procura por palavras-chave predefinidas. Caso encontre novidades, ele aciona a API oficial do Telegram e dispara uma mensagem de notificação imediata. O código foi projetado para rodar de forma autônoma e silenciosa no sistema operacional.

*Desenvolvido por Marlon Cunha.*
