"""Utilitarios compartilhados entre scripts e notebooks deste projeto."""

import numpy as np


def find_silences(mono: np.ndarray, sr: int, win_s: float = 0.05,
                   rel_thresh: float = 0.02, min_dur_s: float = 0.3):
    """Acha trechos de silencio (RMS abaixo de rel_thresh * pico) com duracao
    minima min_dur_s. Util pra localizar onde um take termina e outro comeca
    dentro do mesmo arquivo. Retorna lista de (inicio_s, fim_s).
    """
    win = int(sr * win_s)
    n_win = len(mono) // win
    rms = np.array([
        np.sqrt(np.mean(mono[i * win:(i + 1) * win] ** 2))
        for i in range(n_win)
    ])
    thresh = rms.max() * rel_thresh
    silent = rms < thresh

    silences = []
    run_start = None
    for i, s in enumerate(silent):
        t = i * win / sr
        if s and run_start is None:
            run_start = t
        elif not s and run_start is not None:
            if t - run_start >= min_dur_s:
                silences.append((run_start, t))
            run_start = None
    if run_start is not None:
        t = len(mono) / sr
        if t - run_start >= min_dur_s:
            silences.append((run_start, t))
    return silences


def find_onsets(mono: np.ndarray, sr: int, hop_s: float = 0.01, win_s: float = 0.03,
                 min_interval_s: float = 0.35, rel_thresh: float = 0.08):
    """Acha o inicio de cada pluck via fluxo de energia (derivada positiva do
    envelope RMS). Pensado pra corda solta com decaimento longo, onde as notas
    se sobrepoem e find_silences nao separa uma da outra. Retorna lista de
    tempos de onset, em segundos.
    """
    hop = int(sr * hop_s)
    win = int(sr * win_s)
    n = (len(mono) - win) // hop
    env = np.array([
        np.sqrt(np.mean(mono[i * hop:i * hop + win] ** 2))
        for i in range(n)
    ])
    flux = np.diff(env, prepend=env[0])
    flux[flux < 0] = 0
    thresh = flux.max() * rel_thresh
    min_gap = int(min_interval_s / hop_s)

    onsets = []
    last = -min_gap
    for i, v in enumerate(flux):
        if v > thresh and i - last >= min_gap:
            onsets.append(i * hop_s)
            last = i
    return onsets
