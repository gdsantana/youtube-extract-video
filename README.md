# YouTube Channel Video Collector

Este script coleta todos os vídeos de um canal do YouTube usando a API oficial do YouTube Data API v3.

## Configuração

### 1. Instalar dependências
```bash
pip install -r requirements.txt
```

### 2. Obter chave da API do Google
1. Acesse o [Google Cloud Console](https://console.cloud.google.com/)
2. Crie um novo projeto ou selecione um existente
3. Ative a YouTube Data API v3
4. Crie credenciais (API Key)
5. Copie a chave da API

### 3. Obter ID do canal
Você pode encontrar o ID do canal de várias formas:
- Na URL do canal: `https://www.youtube.com/channel/CHANNEL_ID`
- Usando ferramentas online para converter nome de usuário em ID do canal
- No código fonte da página do canal

### 4. Configurar o script
Edite o arquivo `youtube_collector.py` e substitua:
- `YOUR_GOOGLE_API_KEY_HERE` pela sua chave da API
- `YOUR_CHANNEL_ID_HERE` pelo ID do canal desejado

## Uso

```bash
python youtube_collector.py
```

## Saída

O script gera um arquivo JSON com todos os vídeos do canal, incluindo:
- ID do vídeo
- Título
- Descrição
- Data de publicação
- URL da thumbnail
- URL do vídeo
- Estatísticas (visualizações, likes, comentários)
- Duração

O arquivo é salvo como `canal_videos_YYYYMMDD_HHMMSS.json`

## Limitações

- A API do YouTube tem limites de quota diários
- Canais com muitos vídeos podem demorar para processar
- Vídeos privados ou não listados não são incluídos
