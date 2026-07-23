# Teorba Audio Analysis

Primeira exploração acústica comparando técnica (com/sem unha) e material de
corda (sintética/tripa) em corda solta de teorba: envelope de
ataque/decaimento, centroide espectral, rolloff, zero-crossing rate e
achatamento espectral, com áudio de cada condição embutido nas figuras.

**Página publicada:** https://micaant.github.io/TeorbaAudioAnalysis/

## Reproduzir localmente

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/jupyter notebook notebooks/02_primeira_analise.ipynb
```

O notebook lê os áudios de `edited/*.wav` e usa `scripts/audio_utils.py`
(detecção de onset). Nenhuma outra dependência de arquivo.

## Publicar atualização da página

```bash
jupyter nbconvert --to html --no-input --output docs/index.html notebooks/02_primeira_analise.ipynb
git add -A && git commit -m "atualiza pagina" && git push
```

GitHub Pages está configurado pra servir a pasta `docs/` da branch `main`.
