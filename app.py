import os
import yt_dlp
import streamlit as st

# Definir pasta de download
PASTA_DOWNLOAD = "videos_baixados"
os.makedirs(PASTA_DOWNLOAD, exist_ok=True)

def baixar_midia(link, somente_audio=False):
    ydl_opts = {
        "outtmpl": os.path.join(PASTA_DOWNLOAD, "%(title)s.%(ext)s"),
        "format": "bestaudio/best" if somente_audio else "bestvideo+bestaudio/best",
        "merge_output_format": "mp4",
        "quiet": True,
        "noplaylist": True,
    }

    if somente_audio:
        ydl_opts.update({
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }]
        })

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(link, download=True)
        caminho_arquivo = ydl.prepare_filename(info)
        if somente_audio:
            caminho_arquivo = caminho_arquivo.rsplit(".", 1)[0] + ".mp3"
        return caminho_arquivo, info.get('title', 'Download concluído')

# Configuração da página Streamlit
st.set_page_config(page_title="Downloader de Vídeos", page_icon="🎬")

st.title("📥 Downloader de Vídeos")
st.write("Baixe vídeos ou áudios do YouTube e outras plataformas")

# Inicializar o histórico de downloads na sessão
if 'downloads' not in st.session_state:
    st.session_state.downloads = []

# Input para URL
url = st.text_input("Cole o link do vídeo:", "")

# Opção para escolher entre vídeo e áudio
opcao = st.radio("O que deseja baixar?", ["Vídeo", "Somente Áudio"])
somente_audio = opcao == "Somente Áudio"

# Botão de download
if st.button("Baixar"):
    if not url:
        st.error("Por favor, insira um link válido!")
    else:
        try:
            with st.spinner("Baixando, aguarde..."):
                caminho, titulo = baixar_midia(url, somente_audio=somente_audio)
            
            # Adicionar ao histórico
            st.session_state.downloads.append({
                "titulo": titulo,
                "caminho": caminho,
                "tipo": "Áudio" if somente_audio else "Vídeo",
                "link": url
            })
            
            st.success(f"Download concluído! 🎉")
            st.write(f"**Título:** {titulo}")
            st.write(f"**Salvo em:** {caminho}")
                
        except Exception as e:
            st.error(f"Erro: {e}")

# Exibir histórico de downloads
if st.session_state.downloads:
    st.header("Histórico de Downloads")
    for i, download in enumerate(st.session_state.downloads):
        with st.expander(f"{i+1}. {download['titulo']} ({download['tipo']})"):
            st.write(f"**Título:** {download['titulo']}")
            st.write(f"**Tipo:** {download['tipo']}")
            st.write(f"**Link:** {download['link']}")
            st.write(f"**Caminho:** {download['caminho']}")

# Abrir pasta de downloads
if st.button("Abrir pasta de downloads"):
    caminho_pasta = os.path.abspath(PASTA_DOWNLOAD)
    st.info(f"Pasta de downloads: {caminho_pasta}")
    # No macOS, isso abrirá o Finder na pasta especificada
    os.system(f"open {caminho_pasta}")

# Informações adicionais
with st.expander("Sobre esta aplicação"):
    st.write("""
    Esta aplicação permite baixar vídeos ou extrair o áudio de vídeos do YouTube e outros sites.
    Utiliza a biblioteca yt-dlp para realizar os downloads.
    
    **Nota:** Use esta ferramenta apenas para conteúdos que você tem permissão para baixar.
    """)