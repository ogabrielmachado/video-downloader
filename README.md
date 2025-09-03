# 📥 Downloader de Vídeos

Uma aplicação web simples para baixar vídeos e áudios do YouTube e outras plataformas de streaming.

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## 📋 Descrição

Este projeto consiste em uma interface web construída com Streamlit que permite aos usuários baixar vídeos ou extrair o áudio de vídeos do YouTube e outros sites compatíveis com yt-dlp. A aplicação é simples de usar e mantém um histórico de downloads realizados durante a sessão.

## ✨ Funcionalidades

- Download de vídeos em alta qualidade
- Extração de áudio em formato MP3
- Interface amigável e intuitiva
- Histórico de downloads da sessão
- Acesso rápido à pasta de arquivos baixados
- Suporte a diversas plataformas de vídeo (não apenas YouTube)

## 🛠️ Instalação

### Pré-requisitos

- Python 3.7 ou superior
- pip (gerenciador de pacotes do Python)

### Passos de instalação

1. Clone este repositório:
```bash
git clone https://github.com/ogabrielmachado/video-downloader.git
cd video-downloader
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

Ou instale manualmente:
```bash
pip install streamlit yt-dlp
```

## 🚀 Como usar

1. Inicie a aplicação:
```bash
streamlit run app.py
```

2. Acesse a interface web pelo navegador (geralmente em http://localhost:8501)

3. Cole o link do vídeo que deseja baixar

4. Selecione o formato desejado (vídeo completo ou somente áudio)

5. Clique em "Baixar" e aguarde a conclusão do download

6. Os arquivos serão salvos na pasta "videos_baixados" dentro do diretório da aplicação

## 📦 Dependências

- [Streamlit](https://streamlit.io/) - Framework para criar aplicações web
- [yt-dlp](https://github.com/yt-dlp/yt-dlp) - Ferramenta para download de vídeos (fork aprimorado do youtube-dl)

## 📄 Arquivo requirements.txt

Você pode criar um arquivo requirements.txt com o seguinte conteúdo:

```
streamlit>=1.15.0
yt-dlp>=2023.3.4
```

## ⚠️ Aviso Legal

Esta ferramenta destina-se apenas para uso pessoal e educacional. Baixe apenas conteúdos que você tem permissão para acessar. Respeite os direitos autorais e os termos de serviço das plataformas de vídeo.

## 📝 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 🤝 Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para abrir um issue ou enviar um pull request com melhorias ou correções.

1. Faça um Fork do projeto
2. Crie sua branch de feature (`git checkout -b feature/AmazingFeature`)
3. Faça commit das suas alterações (`git commit -m 'Add some AmazingFeature'`)
4. Faça push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request