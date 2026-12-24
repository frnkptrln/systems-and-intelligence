# 🧠 Cognitive Division of Labor (Latent vs. Introspective Agents)

This simulation explores one synthetic division-of-labor design connected to the [Agentic Society
hypothesis](../../../theory/identity/agentic-society-principles.md).

> **Status:** The result follows from assigned movement delays, visibility, and pheromone rules. It
> does not show that omniscience causes paralysis or that heterogeneous teams are always superior.

## The Simulation

The simulation runs three isolated resource-gathering societies in parallel:

1. **Pure Latent (Intuition Only):**
   10 agents that move every single tick. They have $R \approx 0$ (no reflectivity). They only see 1 step ahead. They are fast but often wander aimlessly or loop around local minima.
   
2. **Pure Introspective (Reflexion Only):**
   10 agents that calculate the absolute perfect path (A* distance mapping) to the nearest resource. They have $R \approx 1$ (high reflectivity). However, computing this "god-mode" vision takes time. They only move every 5 ticks.

3. **Symbiotic (Action + Reflexion):**
   A mix of 7 Latent and 3 Introspective agents. 
   - The *Introspective* agents act as the slow-moving "consciousness" of the system. While computing their perfect paths, they leave strong gradients ("meaning"/pheromones) in the environment.
   - The *Latent* agents act as the fast-moving "body". They still only see 1 step ahead, but their instincts drive them up the gradients left by the Introspectives.
   
*Result:* The Symbiotic society typically outperforms the others in this toy environment, suggesting that a “division of cognitive labor” (slow reflection shaping fast action through environmental memory) can outperform homogeneous swarms under some conditions.

*(Corrected 2026-12-24: the script does not support this result. Until the repair of December 2026 it crashed at start. Over 30 seeds of 500 steps each, the mean scores are 17.6 for Pure Latent, 38.7 for Pure Introspective and 25.3 for Symbiotic. Symbiotic beat both others in 2 of 30 runs. In this environment the slow agents with full vision gather most, and the mixture usually lies between the two pure societies.)*

## Running the Simulation

```bash
pip install numpy matplotlib
python latent_introspective_society.py
```

The numbers in the correction above come from this command, run in this directory:

```bash
python - <<'EOF'
import numpy as np
import latent_introspective_society as sim

scores = []
for seed in range(30):
    np.random.seed(seed)
    societies = [sim.Society("latent", 10, 0), sim.Society("introspective", 0, 10), sim.Society("symbiotic", 7, 3)]
    for _ in range(500):
        for society in societies:
            society.step()
    scores.append([society.score for society in societies])
scores = np.array(scores)
latent, introspective, symbiotic = scores.T
print("mean scores:", scores.mean(axis=0).round(1))
print("symbiotic beats both:", np.sum((symbiotic > latent) & (symbiotic > introspective)), "of 30")
print("symbiotic in between:", np.sum((symbiotic > latent) & (symbiotic < introspective)), "of 30")
EOF
```
