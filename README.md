# vinicody.com.br: portfólio e página de links

Site estático (HTML, CSS e um pouco de JavaScript), sem servidor, sem banco e sem build.
Substitui a landing antiga em Django (`VINICODY/vinicody-home`, cópia em
`C:\Projetos Pessoais BKP\ServerFestis\vinicody-landingoficial`). O GodMode **não** volta.

| Endereço | Arquivo | O que é |
|---|---|---|
| `/` | `index.html` | Portfólio: projetos, serviços, stack, como trabalho, contato |
| `/links/` | `links/index.html` | Página de links da bio do Instagram (no estilo do Linktree) |
| `/go/<nome>/` | `go/<nome>/index.html` | Redireciona os links antigos (`/go/pedis/` e outros). Gerados por `scripts/gerar_redirecionamentos.py` |
| qualquer outro | `404.html` | Página de "não encontrada" |

`CNAME` (domínio do GitHub Pages), `.nojekyll`, `robots.txt`, `sitemap.xml` e `favicon.svg` ficam na raiz.

## Ver no computador

```
python -m http.server 8080
```

Abra `http://localhost:8080/` e `http://localhost:8080/links/`. Os caminhos começam com `/`, então
abrir o arquivo com dois cliques não carrega o CSS: use o servidor acima.

## Mudar um link ou um texto

- Página de links: edite `links/index.html` (cada cartão é um `<a class="vc-link-card">`).
- Link antigo `/go/<nome>/`: edite a lista `DESTINOS` em `scripts/gerar_redirecionamentos.py` e rode
  `python scripts/gerar_redirecionamentos.py`.
- O número de pedidos ("75 mil+") aparece em `index.html` (3 vezes) e em `links/index.html` (2 vezes).
  Medido em 16/12/2026, só por leitura: 75.460 pedidos com status `entregue` em lojas reais (`is_test = false`).

## Publicar no GitHub Pages (grátis): só com o OK do Vinicius

1. Crie um repositório **público** na conta `VINICODY` (exemplo: `vinicody-site`). No plano grátis o Pages
   só publica repositório público. O código de uma landing já fica visível no navegador de qualquer forma.
2. Envie esta pasta para a branch `main`.
3. No repositório: **Settings > Pages > Build and deployment**: "Deploy from a branch", branch `main`, pasta `/ (root)`.
4. Em **Custom domain**, coloque `vinicody.com.br` e salve (o arquivo `CNAME` já diz isso).
5. Depois que o DNS abaixo propagar e o certificado sair, marque **Enforce HTTPS**.
6. Recomendado: verifique o domínio em **Settings da conta > Pages > Add a domain**. O GitHub pede um
   registro TXT `_github-pages-challenge-VINICODY` e, depois disso, ninguém mais consegue usar o domínio
   num repositório de outra pessoa.

## DNS no registro.br (a zona usa a.sec.dns.br e c.sec.dns.br)

Em 16/12/2026, `vinicody.com.br` e `www` ainda apontavam para **89.167.65.168**, o IP da VPS Festis,
que foi excluída. Apague esses dois registros A.

Registros novos para o GitHub Pages:

| Nome | Tipo | Valor |
|---|---|---|
| `vinicody.com.br` | A | `185.199.108.153` |
| `vinicody.com.br` | A | `185.199.109.153` |
| `vinicody.com.br` | A | `185.199.110.153` |
| `vinicody.com.br` | A | `185.199.111.153` |
| `vinicody.com.br` | AAAA | `2606:50c0:8000::153` |
| `vinicody.com.br` | AAAA | `2606:50c0:8001::153` |
| `vinicody.com.br` | AAAA | `2606:50c0:8002::153` |
| `vinicody.com.br` | AAAA | `2606:50c0:8003::153` |
| `www` | CNAME | `vinicody.github.io` |

Para conferir depois: `nslookup vinicody.com.br 1.1.1.1` precisa mostrar os quatro `185.199.x.153`.

O registro `studio.vinicody.com.br` (também em 89.167.65.168) era do Social Studio, descontinuado em
22/10/2026: apague e não recrie.

## E-mail

Decisão do Vinicius (16/12/2026): o contato público é o Gmail dele, `vinicodybr@gmail.com`.
O domínio não tem e-mail próprio (nenhum registro MX).

## Foto

`assets/img/vinicius.jpg` (400x400, página de links) e `assets/img/compartilhar.jpg` (1200x630, prévia
do link no WhatsApp e nas redes) foram recortadas da foto que ele mandou em 16/12/2026.
