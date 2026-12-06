#!/usr/bin/env python3
"""Demonstração matemática exploratória, determinística e sintética.

Nenhum dado de pessoas ou animais é usado. Não há ajuste a SEA-AD nem a
qualquer dado biológico. Parâmetros arbitrários, para demonstrar coerência
lógica de cenários, não calibrados e sem validação biológica.

Modelo mínimo (Euler explícito):
    dS/dt = k_reparo * (1 - S)
            - (k_dano * P(t) + k_comp * C * gate(P)) * S
P(t) é exatamente igual em todos os braços. O gate é 0 abaixo de P_limiar
(equivalente a um estágio sintético) e 1 em/acima do limiar.

Uso: python3 simulacao.py
Saídas junto ao script: figura_agregada.png e saida_agregada.txt
Requisitos: Python 3, NumPy e Matplotlib.
"""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

# ---------------- Parâmetros sintéticos/arbitrários (não calibrados) ----------------
T = 10.0                 # duração em unidades de tempo arbitrárias
N = 1001                 # integração Euler explícita; dt = 0.01
P_INICIAL = 0.12         # carga sintética, escala arbitrária
P_FINAL = 0.82
P_LIMIAR_GATE = 0.48     # gate binário sintético por estágio/estado
K_DANO = 0.18            # coeficiente de dano associado à carga P
K_REPARO_BASE = 0.070    # taxa de reparo no baseline e braços com complemento
K_REPARO_BAIXO = 0.025   # única variação de reparo
K_COMPLEMENTO = 0.22     # coeficiente do termo local sintético
C_SENSIBILIDADE = (0.35, 0.75)  # somente dois valores sintéticos de C
S_INICIAL = 1.0

OUT_DIR = Path(__file__).resolve().parent
FIG_PATH = OUT_DIR / "figura_agregada.png"
TXT_PATH = OUT_DIR / "saida_agregada.txt"


def simulate(t: np.ndarray, p: np.ndarray, *, k_repair: float,
             c_local: float = 0.0, complement_enabled: bool = False):
    """Integra S(t) com Euler explícito; retorna S e o gate sintético."""
    dt = t[1] - t[0]
    gate = (p >= P_LIMIAR_GATE).astype(float) if complement_enabled else np.zeros_like(p)
    s = np.empty_like(t)
    s[0] = S_INICIAL
    for i in range(len(t) - 1):
        loss = (K_DANO * p[i] +
                K_COMPLEMENTO * c_local * gate[i]) * s[i]
        repair = k_repair * (1.0 - s[i])
        s[i + 1] = s[i] + dt * (repair - loss)
    return s, gate


def main():
    t = np.linspace(0.0, T, N)
    # Mesmo vetor P(t), sem variação entre braços; trajetória linear sintética.
    p = P_INICIAL + (P_FINAL - P_INICIAL) * (t / T)
    assert np.allclose(p, np.broadcast_to(p, (4, len(p))))

    baseline, _ = simulate(t, p, k_repair=K_REPARO_BASE)
    comp_curves = {}
    for c in C_SENSIBILIDADE:
        comp_curves[c], _ = simulate(
            t, p, k_repair=K_REPARO_BASE, c_local=c, complement_enabled=True
        )
    repair_low, _ = simulate(t, p, k_repair=K_REPARO_BAIXO)

    # Checagens simples para reprodutibilidade e integridade numérica.
    all_curves = [baseline, *comp_curves.values(), repair_low]
    assert all(np.isfinite(curve).all() for curve in all_curves)
    assert all(np.all((curve >= 0.0) & (curve <= 1.0)) for curve in all_curves)
    gate_cross_idx = int(np.flatnonzero(p >= P_LIMIAR_GATE)[0])
    gate_cross_time = float(t[gate_cross_idx])

    plt.rcParams.update({"font.size": 9, "axes.titlesize": 10})
    fig, (ax_p, ax_s) = plt.subplots(
        2, 1, figsize=(9.4, 7.0), sharex=True,
        gridspec_kw={"height_ratios": [0.8, 1.5]}, constrained_layout=True
    )
    fig.suptitle(
        "Demonstração matemática exploratória — estados sintéticos",
        fontsize=13, fontweight="bold"
    )

    ax_p.plot(t, p, color="#555555", lw=2.0, label="P(t), idêntica nos braços")
    ax_p.axhline(P_LIMIAR_GATE, color="#777777", ls="--", lw=1,
                 label=f"limiar sintético do gate P={P_LIMIAR_GATE:.2f}")
    ax_p.axvline(gate_cross_time, color="#999999", ls=":", lw=1)
    ax_p.set_ylabel("Carga P\n(escala arbitrária)")
    ax_p.set_ylim(0, 0.95)
    ax_p.legend(loc="upper left", frameon=False, ncol=2, fontsize=8)
    ax_p.set_title("A carga de patologia sintética é mantida igual em todos os cenários", loc="left")

    ax_s.plot(t, baseline, color="#1f77b4", lw=2.4,
              label=f"Baseline: sem complemento; reparo={K_REPARO_BASE:.3f}")
    colors = ["#e68613", "#c43c39"]
    for (c, curve), color in zip(comp_curves.items(), colors):
        ax_s.plot(t, curve, color=color, lw=2.0,
                  label=f"Complemento local sintético: C={c:.2f}; gate por P; reparo={K_REPARO_BASE:.3f}")
    ax_s.plot(t, repair_low, color="#6f4c9b", lw=2.2, ls="-.",
              label=f"Reparo menor: sem complemento; reparo={K_REPARO_BAIXO:.3f}")
    ax_s.axvline(gate_cross_time, color="#999999", ls=":", lw=1,
                 label=f"entrada no gate (t={gate_cross_time:.2f})")
    ax_s.set_xlabel("Tempo sintético (unidades arbitrárias)")
    ax_s.set_ylabel("Integridade S(t)\n(escala 0–1 do modelo)")
    ax_s.set_ylim(0, 1.04)
    ax_s.legend(loc="lower left", frameon=False, fontsize=7.7)
    ax_s.set_title("Saídas do modelo mínimo; curvas são cenários, não observações", loc="left")
    fig.text(
        0.5, -0.015,
        "Parâmetros ilustrativos e não calibrados. Sem dados de pessoas/animais; sem ajuste a SEA-AD. "
        "Não é evidência, mecanismo biológico validado, inferência causal humana nem previsão clínica.",
        ha="center", va="top", fontsize=8, color="#333333", wrap=True
    )
    fig.savefig(FIG_PATH, dpi=180, bbox_inches="tight")
    plt.close(fig)

    final_values = [("Baseline sem complemento", baseline[-1])]
    final_values.extend((f"Complemento local sintético C={c:.2f}", curve[-1])
                        for c, curve in comp_curves.items())
    final_values.append(("Reparo menor sem complemento", repair_low[-1]))
    max_diffs = {
        "baseline": float(np.max(np.abs(baseline - baseline))),
        **{f"C={c:.2f} vs baseline": float(np.max(np.abs(curve - baseline)))
           for c, curve in comp_curves.items()},
        "reparo menor vs baseline": float(np.max(np.abs(repair_low - baseline))),
    }

    with TXT_PATH.open("w", encoding="utf-8") as f:
        f.write("DEMONSTRAÇÃO MATEMÁTICA EXPLORATÓRIA — SAÍDA AGREGADA\n")
        f.write("Estados e valores sintéticos; parâmetros arbitrários, não calibrados.\n")
        f.write("Não são dados/observações de pessoas ou animais; nenhum ajuste a SEA-AD.\n")
        f.write("Não constitui evidência, mecanismo biológico validado, inferência causal humana ou previsão clínica.\n\n")
        f.write("Modelo: dS/dt = k_reparo*(1-S) - (k_dano*P + k_comp*C*gate(P))*S; Euler explícito.\n")
        f.write("P(t) linear idêntica em todos os braços; gate=1 se P>=limiar, senão 0.\n")
        f.write(f"T={T:.2f}; N={N}; dt={t[1]-t[0]:.3f}; P inicial/final={P_INICIAL:.2f}/{P_FINAL:.2f}; limiar={P_LIMIAR_GATE:.2f};\n")
        f.write(f"k_dano={K_DANO:.3f}; k_reparo baseline={K_REPARO_BASE:.3f}; k_reparo baixo={K_REPARO_BAIXO:.3f}; k_comp={K_COMPLEMENTO:.3f}; C={C_SENSIBILIDADE}.\n")
        f.write(f"Gate cruza o limiar em t={gate_cross_time:.2f} (tempo sintético).\n\n")
        f.write("Integridade S no fim (valor sintético do modelo):\n")
        for name, value in final_values:
            f.write(f"- {name}: {value:.4f}\n")
        f.write("\nMaior diferença absoluta em S(t) versus baseline (escala do modelo):\n")
        for name, value in max_diffs.items():
            if name != "baseline":
                f.write(f"- {name}: {value:.4f}\n")
        f.write("\nArquivos gerados: figura_agregada.png e saida_agregada.txt.\n")

    print(f"Figura: {FIG_PATH}")
    print(f"Saída agregada: {TXT_PATH}")
    print(f"Execução verificada: {N} pontos; carga P idêntica; todos S em [0,1].")
    print(f"Valores finais: {', '.join(f'{name}={value:.4f}' for name, value in final_values)}")


if __name__ == "__main__":
    main()
