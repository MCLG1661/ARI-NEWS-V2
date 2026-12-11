import json
from datetime import date
from urllib.parse import quote
import streamlit as st
from ari_engine import run, editorial_image

st.set_page_config(page_title="ARI NEWS V2",layout="wide")
st.markdown("""<style>
.block-container{max-width:1200px;padding-top:2rem}.ari-hero{background:linear-gradient(120deg,#14213d,#176b83);color:white;padding:clamp(20px,4vw,42px);border-radius:22px}.ari-hero h1{color:white}.ari-hero a{color:#bae6fd}.ari-hero p{color:#e2e8f0} [data-testid="stMetric"]{background:#eff6ff;padding:16px;border-radius:12px;color:#14213d} @media(max-width:640px){.block-container{padding:1rem}}

.stApp{background:#f3f6fb}
[data-testid="stSidebar"]{background:#14213d}
[data-testid="stSidebar"] h1,[data-testid="stSidebar"] p,[data-testid="stSidebar"] label,[data-testid="stSidebar"] a,[data-testid="stSidebar"] small{color:#e2e8f0!important}
[data-testid="stSidebar"] input{color:#14213d!important;background:white}
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p{color:#e2e8f0!important}
.ari-hero{margin-bottom:20px;box-shadow:0 12px 30px #14213d20}
.ari-steps{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:4px 0 20px}
.ari-step{background:white;border:1px solid #dbe5f1;border-radius:14px;padding:16px;min-width:0;color:#14213d}
.ari-step b{display:block;font-size:13px;color:#2563eb;margin-bottom:8px}
.ari-step strong{display:block;font-size:16px}.ari-step span{display:block;font-size:12px;color:#475569;margin-top:5px}
.ari-step:first-child{border-top:3px solid #2563eb}
[data-testid="stForm"],[data-testid="stVerticalBlockBorderWrapper"]{border-radius:16px}
[data-testid="stForm"]{background:white;padding:22px;border:1px solid #dbe5f1}
.ari-guide{background:#eaf2ff;border-radius:14px;padding:20px;color:#14213d;margin-top:8px}.ari-guide p{font-size:14px;color:#475569}
.ari-feedback{border-left:4px solid #2563eb;padding:12px 18px;background:#eff6ff;border-radius:12px;color:#14213d}
@media(max-width:700px){.ari-steps{grid-template-columns:repeat(2,minmax(0,1fr))}.ari-step{padding:12px}}
</style><div class="ari-hero"><small>PRIME / MARKET INTELLIGENCE</small><h1>Da informação à decisão.</h1><p>Pesquisa fundamentada e curadoria estratégica.</p><a href="https://primeperformancedigital.com.br/">Prime Performance Digital</a></div>""",unsafe_allow_html=True)
st.markdown("""<div class="ari-steps"><div class="ari-step"><b>01 / CONTEXTO</b><strong>Configurar briefing</strong><span>Setor, região e data</span></div><div class="ari-step"><b>02 / PESQUISA</b><strong>Inteligência de mercado</strong><span>Até oito candidatas</span></div><div class="ari-step"><b>03 / CURADORIA</b><strong>Relevância estratégica</strong><span>Até três notícias</span></div><div class="ari-step"><b>04 / ENTREGA</b><strong>Briefing executivo</strong><span>Fontes e impactos</span></div></div>""",unsafe_allow_html=True)
st.sidebar.title("ARI NEWS V2")
st.sidebar.caption("Strategic News Intelligence")
st.sidebar.markdown("[Prime Performance Digital](https://primeperformancedigital.com.br/)")
key=st.sidebar.text_input("Chave Gemini pessoal",type="password",help="Utilizada nesta sessão. Não compartilhe sua chave.")
model=st.sidebar.text_input("Modelo Gemini habilitado para Google Search",value="gemini-2.5-flash-lite")
left,right=st.columns([2,1])
with right:
    st.markdown("""<div class="ari-guide"><b>GUIA DE PESQUISA</b><h3>Defina seu contexto</h3><p>Escolha um setor específico e uma região. A data orienta a seleção temporal das notícias.</p><p>Configure sua chave Gemini no painel lateral. As referências são recuperadas da pesquisa, não inventadas pelo curador.</p></div>""",unsafe_allow_html=True)
with left, st.form("research"):
    st.subheader("Configurar briefing")
    a,b=st.columns(2)
    sector=a.text_input("Setor")
    region=b.text_input("Região")
    reference=st.date_input("Data de referência",date.today())
    submit=st.form_submit_button("Pesquisar e gerar briefing",type="primary")
if submit:
    st.session_state.pop("briefing",None)
    st.session_state.pop("editorial",None)
    if not all(x.strip() for x in (key,model,sector,region)):
        st.warning("Preencha os campos e configure sua chave e modelo.")
    else:
        try:
            with st.spinner("Pesquisando e selecionando notícias..."):
                st.session_state.briefing=run(key,model,sector,region,str(reference))
        except Exception:
            st.error("Não foi possível concluir a pesquisa. Verifique modelo, credenciais, quota e disponibilidade da API.")
if "briefing" in st.session_state:
    data=st.session_state.briefing
    st.subheader("Visão executiva")
    st.caption(data["summary"])
    if not data["news"]:
        st.info("Nenhuma candidata satisfez os critérios de seleção e rastreabilidade.")
    for item in data["news"]:
        with st.container(border=True):
            st.subheader(item["title"])
            st.caption(item["source"]+" · "+item["date"])
            st.write(item["summary"])
            st.markdown("**Por que importa**")
            st.write(item["why"])
            st.markdown("**Impacto potencial**")
            st.write(item["impact"])
            st.link_button("Abrir referência da pesquisa",item["url"])
    if data["news"]:
        with st.expander("Imagem editorial opcional"):
            st.caption("Ilustração gerada por IA, não fotografia documental. A API de imagem pode gerar cobrança.")
            image_model=st.text_input("Modelo de imagem",value="gemini-3.1-flash-image")
            authorized=st.checkbox("Autorizo a eventual cobrança desta geração na minha conta Gemini.")
            if st.button("Gerar imagem editorial",disabled=not authorized):
                try:
                    st.session_state.editorial=editorial_image(key,image_model,data)
                except Exception:
                    st.error("Geração indisponível. Verifique modelo, chave e faturamento.")
            if "editorial" in st.session_state:
                st.image(st.session_state.editorial,caption="Ilustração editorial gerada por IA")
    st.download_button("Exportar briefing JSON",json.dumps(data,ensure_ascii=False,indent=2),"briefing.json","application/json")
with st.container(border=True):
    st.markdown('<div class="ari-feedback"><small>FEEDBACK &amp; SUPPORT</small><h3>Ajude-nos a evoluir o ARI NEWS</h3><p>Encontrou algum problema ou tem uma sugestão?</p></div>',unsafe_allow_html=True)
    with st.expander("Enviar feedback"):
        category=st.selectbox("Categoria",["Erro funcional","Navegação","Responsividade","Sugestão"])
        description=st.text_area("Descrição",max_chars=1500)
        consent=st.checkbox("Autorizo o uso do relato para suporte e melhoria.")
        if description.strip() and consent:
            st.link_button("Abrir e-mail para enviar","mailto:contato@primeperformancedigital.com.br?subject="+quote("[ARI NEWS] Feedback")+"&body="+quote(category+"\n"+description))
        st.caption("Não inclua credenciais. O envio é concluído no aplicativo de e-mail.")
st.caption("ARI NEWS V2 · Prime Performance Digital")
