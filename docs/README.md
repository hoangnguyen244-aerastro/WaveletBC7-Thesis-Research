# Electronic thesis reader / Электронная диссертация

The static reader is implemented in [index.html](index.html). It supports:
- page-turn animation, numbered pages, left chapter navigation;
- real-time search across available manuscript **draft** pages;
- references opening their DOI / official publications, figure/table navigation;
- Russian content with short Vietnamese guidance, mobile display.

**Coverage warning:** the reader currently contains a structured *scientific draft/summary*, not the full completed or supervisor-approved thesis. No experiment figures or numerical results are fabricated.

### Publish as GitHub Pages
The repository is currently PUBLIC. For the simplest publishing path:
1. Repository Settings → Pages.
2. **Build and deployment** → **Source: Deploy from a branch**.
3. Select **Branch: main** and folder **/docs**, then Save.
4. Open `https://hoangnguyen244-aerastro.github.io/WaveletBC7-Thesis-Research/` when GitHub reports the site has been published.

GitHub Pages is publicly accessible when published from this public repository; **do not put private supervisor notes or confidential drafts in `docs/`**. If the repository is made private, GitHub Pages availability and visibility depend on account plan/settings. The reader needs no server, external library, login or ads. Mobile and desktop supported.

The reference register is at [../01_Literature/references.csv](../01_Literature/references.csv). To add a complete chapter, edit the structured `pages` array inside `docs/index.html`, preserving source hyperlinks and verifying every statement.
