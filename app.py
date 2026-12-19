import json
from datetime import date
from urllib.parse import quote
import streamlit as st
from ari_engine import run, editorial_image
from google.genai.errors import APIError

st.set_page_config(page_title="ARI NEWS V2",layout="wide")
lang=st.sidebar.radio("Idioma / Language",["PT","EN"],horizontal=True,key="language")
def tr(pt,en):
    return en if lang=="EN" else pt

def localize(html):
    if lang=="EN":
        for pt,en in [["Da informação à decisão.","From information to decisions."],["Pesquisa fundamentada e curadoria estratégica.","Grounded research and strategic curation."],["GUIA DE PESQUISA","RESEARCH GUIDE"],["CONTEXTO","CONTEXT"],["Configurar briefing","Configure briefing"],["Setor, região e data","Sector, region and date"],["PESQUISA","RESEARCH"],["Inteligência de mercado","Market intelligence"],["Até oito candidatas","Up to eight candidates"],["CURADORIA","CURATION"],["Relevância estratégica","Strategic relevance"],["Até três notícias","Up to three stories"],["ENTREGA","DELIVERY"],["Briefing executivo","Executive briefing"],["Fontes e impactos","Sources and impacts"],["Defina seu contexto","Define your context"],["Escolha um setor específico e uma região. A data orienta a seleção temporal das notícias.","Choose a specific sector and region. The date guides news selection."],["Configure sua chave Gemini no painel lateral. As referências vêm do RSS do Google News. A análise utiliza manchetes, não o texto integral.","Configure your Gemini key in the sidebar. References come from Google News RSS. Analysis uses headlines, not full articles."],["Ajude-nos a evoluir o ARI NEWS","Help us improve ARI NEWS"],["Encontrou algum problema ou tem uma sugestão?","Found an issue or have a suggestion?"]]:
            html=html.replace(pt,en)
    return html.replace("https://primeperformancedigital.com.br/", "https://primeperformancedigital.com.br/en/") if lang == "EN" else html

st.markdown(localize("""<style>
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
</style><div class="ari-hero"><small>PRIME / MARKET INTELLIGENCE</small><h1>Da informação à decisão.</h1><p>Pesquisa fundamentada e curadoria estratégica.</p><a href="https://primeperformancedigital.com.br/">Prime Performance Digital</a></div>"""),unsafe_allow_html=True)
st.markdown(localize("""<div class="ari-steps"><div class="ari-step"><b>01 / CONTEXTO</b><strong>Configurar briefing</strong><span>Setor, região e data</span></div><div class="ari-step"><b>02 / PESQUISA</b><strong>Inteligência de mercado</strong><span>Até oito candidatas</span></div><div class="ari-step"><b>03 / CURADORIA</b><strong>Relevância estratégica</strong><span>Até três notícias</span></div><div class="ari-step"><b>04 / ENTREGA</b><strong>Briefing executivo</strong><span>Fontes e impactos</span></div></div>"""),unsafe_allow_html=True)
st.sidebar.title("ARI NEWS V2")
st.sidebar.caption("Strategic News Intelligence")
st.sidebar.markdown(localize("[Prime Performance Digital](https://primeperformancedigital.com.br/)"))
key=st.sidebar.text_input(tr("Chave Gemini pessoal","Personal Gemini key"),type="password",help=tr("Utilizada nesta sessão. Não compartilhe sua chave.","Used in this session. Do not share your key."))
model="auto"
st.sidebar.caption(tr("Modelo Flash selecionado automaticamente pela API.","Flash model selected automatically through the API."))
left,right=st.columns([2,1])
with right:
    st.markdown(localize("""<div class="ari-guide"><b>GUIA DE PESQUISA</b><h3>Defina seu contexto</h3><p>Escolha um setor específico e uma região. A data orienta a seleção temporal das notícias.</p><p>Configure sua chave Gemini no painel lateral. As referências vêm do RSS do Google News. A análise utiliza manchetes, não o texto integral.</p></div>"""),unsafe_allow_html=True)
with left, st.form("research"):
    st.subheader(tr("Configurar briefing","Configure briefing"))
    a,b=st.columns(2)
    sector=a.text_input(tr("Setor","Sector"))
    region=b.text_input(tr("Região","Region"))
    reference=st.date_input(tr("Data de referência","Reference date"),date.today())
    submit=st.form_submit_button(tr("Pesquisar e gerar briefing","Research and generate briefing"),type="primary")
if submit:
    st.session_state.pop("briefing",None)
    st.session_state.pop("editorial",None)
    if not all(x.strip() for x in (key,model,sector,region)):
        st.warning(tr("Preencha os campos e informe sua chave Gemini.","Complete the fields and enter your Gemini key."))
    else:
        try:
            with st.spinner(tr("Pesquisando e selecionando notícias...","Researching and selecting news...")):
                st.session_state.briefing=run(key,model,sector,region,str(reference),lang)
        except APIError as exc:
            code=getattr(exc,"code",None)
            messages={
                400: tr("Solicitação rejeitada pela API (400).","API rejected the request (400)."),
                401: tr("Autenticação recusada (401).","Authentication rejected (401)."),
                403: tr("Permissão recusada (403).","Permission denied (403)."),
                404: tr("Modelo ou recurso indisponível (404).","Model or resource unavailable (404)."),
                429: tr("Limite de uso atingido (429).","Usage limit reached (429)."),
                503: tr("Serviço temporariamente indisponível (503).","Service temporarily unavailable (503).")
            }
            st.error(messages.get(code,tr("Falha na API Gemini.","Gemini API failure.")))
            st.caption(f"Gemini HTTP: {code if isinstance(code,int) else tr('desconhecido','unknown')}")
        except json.JSONDecodeError:
            st.error(tr("A resposta do Gemini não contém JSON válido.","Gemini response does not contain valid JSON."))
        except Exception as exc:
            st.error(tr("Falha interna no processamento.","Internal processing failure."))
            st.caption(type(exc).__name__)
if "briefing" in st.session_state:
    data=st.session_state.briefing
    st.subheader(tr("Visão executiva","Executive overview"))
    st.caption(data["summary"])
    if data.get("language") != lang:
        st.info(tr("Briefing gerado em outro idioma. Execute nova pesquisa para mudar o idioma dos resultados.","Briefing generated in another language. Run a new search to change the result language."))
    if not data["news"]:
        st.info(tr("Nenhuma candidata satisfez os critérios de seleção e rastreabilidade.","No candidates met selection and traceability criteria."))
    for item in data["news"]:
        with st.container(border=True):
            st.subheader(item["title"])
            st.caption(item["source"]+" · "+item["date"])
            st.write(item["summary"])
            st.markdown(tr("**Por que importa**","**Why it matters**"))
            st.write(item["why"])
            st.markdown(tr("**Impacto potencial**","**Potential impact**"))
            st.write(item["impact"])
            st.link_button(tr("Abrir notícia no Google News","Open story in Google News"),item["url"])
    if data["news"]:
        with st.expander(tr("Imagem editorial opcional","Optional editorial image")):
            st.caption(tr("Ilustração gerada por IA, não fotografia documental. A API de imagem pode gerar cobrança.","AI-generated illustration, not documentary photography. Image API charges may apply."))
            image_model=st.text_input(tr("Modelo de imagem","Image model"),value="gemini-3.1-flash-image")
            authorized=st.checkbox(tr("Autorizo a eventual cobrança desta geração na minha conta Gemini.","I authorize potential charges to my Gemini account."))
            if st.button(tr("Gerar imagem editorial","Generate editorial image"),disabled=not authorized):
                try:
                    st.session_state.editorial=editorial_image(key,image_model,data)
                except Exception:
                    st.error(tr("Geração indisponível. Verifique modelo, chave e faturamento.","Generation unavailable. Check model, key and billing."))
            if "editorial" in st.session_state:
                st.image(st.session_state.editorial,caption=tr("Ilustração editorial gerada por IA","AI-generated editorial illustration"))
    st.download_button(tr("Exportar briefing JSON","Export JSON briefing"),json.dumps(data,ensure_ascii=False,indent=2),"briefing.json","application/json")
with st.container(border=True):
    st.subheader("Feedback")
    st.write(tr("Encontrou um problema ou tem uma sugestão?", "Found a problem or have a suggestion?"))
    with st.expander(tr("Enviar feedback", "Send feedback")):
        category = st.selectbox(tr("Categoria", "Category"), [tr("Navegação", "Navigation"), tr("Sugestão", "Suggestion")], key="feedback_category")
        description = st.text_area(tr("Descrição", "Description"), max_chars=1500, key="feedback_description").strip()
        consent = st.checkbox(tr("Autorizo o uso do relato para suporte e melhoria do produto.", "I authorize the use of this feedback for support and product improvement."), key="feedback_consent")
        st.caption(tr("Não inclua dados confidenciais. O envio será concluído no seu aplicativo de e-mail.", "Do not include confidential data. Finish sending in your email app."))
        if consent and description:
            url = "mailto:contato@primeperformancedigital.com.br?subject=" + quote("[ARI NEWS V2] Feedback")
            st.link_button(tr("Abrir e-mail para enviar", "Open email to send"), url + "&body=" + quote(category + "\n" + description))

st.caption("ARI NEWS V2 · Prime Performance Digital")
