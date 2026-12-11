# Formato do briefing
A interface independente recebe JSON com campos de texto sector, region, date, summary e um array news. Cada notícia deve conter title, source, date, summary, relevance e url (URL original HTTP/HTTPS). O contrato é novo, não um exportador confirmado do workflow original. O operador deve mapear a saída real para esse formato, sem reconstruir URLs.

Exemplo de estrutura vazia, sem notícias fictícias:

```json
{"sector":"","region":"","date":"","summary":"","news":[]}
```

A interface não pesquisa, verifica disponibilidade de fontes, gera imagens ou executa agentes. O feedback abre o aplicativo de e-mail, sem armazenamento. Para executar localmente: python -m http.server 8000, depois abra http://localhost:8000.
