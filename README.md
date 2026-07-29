# Teorba Audio Analysis

Comparação acústica de uma nota de corda solta de teorba, cruzando técnica de
pinçamento (unha/polpa) e material de corda (tripa/sintética): forma de onda e
transiente, espectrograma, envelope de ataque/decaimento, centroide espectral,
zero-crossing rate e rolloff espectral — cada descritor com definição em
linguagem natural, definição matemática, interpretação musical e leitura dos
resultados, com áudio de cada condição embutido junto às figuras.

**Página publicada:** https://micaant.github.io/TeorbaAudioAnalysis/

## Reproduzir localmente

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/jupyter notebook notebooks/analiseUmaNotaTeorba.ipynb
```

O notebook lê os áudios de `edited/*.wav`. Nenhuma outra dependência de arquivo.

## Publicar atualização da página

```bash
jupyter nbconvert --to html --no-input --output docs/index.html notebooks/analiseUmaNotaTeorba.ipynb
git add -A && git commit -m "atualiza pagina" && git push
```

GitHub Pages está configurado pra servir a pasta `docs/` da branch `main`.
