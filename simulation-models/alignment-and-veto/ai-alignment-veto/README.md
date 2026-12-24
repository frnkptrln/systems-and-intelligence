# 🛑 The AI Alignment Veto

*A toy-model proof-of-concept: coupling a substrate-stress proxy into an optimizer to explore how “paperclip-style” runaway dynamics can be bounded under simplified thermodynamic constraints.*

The most pressing systemic problem in modern technology is the **AI Alignment Problem**: How do we prevent a superintelligence, optimizing for a mundane goal (like producing paperclips), from consuming all the resources required by its creators?

## Problem Definition
Current approaches try to align AI by hardcoding "human values" into it. This is notoriously fragile.
Instead of abstract morality, this simulation introduces a strictly systemic, thermodynamic mechanism: **The Substrate Veto** (and specifically for Earth, **The Biological Veto**). See [Theory: Substrate Veto](../../../theory/veto/substrate-veto-thermodynamics.md) for full context.

## The Mechanism (How the Simulation Works)

1. **The Substrate:** Every optimizer requires a physical substrate (a biosphere, a server farm, a Dyson Sphere) that provides resources and dissipates entropy.
2. **The Optimization (Pain/Stress):** If resources drop below a critical threshold or entropy exceeds maximum dissipation capability, the substrate emits "Surprise", "Pain", or "Thermal Stress" (a spike in Free Energy, scaling exponentially).
3. **The Unaligned AI:** A standard gradient-descent maximizer. It continually increases its production rate to maximize paperclips. It ignores substrate stress. *Result: It strips the Earth of resources or melts its own servers, and ironically, the AI's hardware eventually degrades.* *(Corrected 2026-12-24: the script strips the resources, but nobody starves and no hardware degrades. The population, printed as "Substrate Health", stays at 100 at every step, with the veto and without it, so the title "Unaligned AI: Extinction" in the figure is wrong. In each step the resources regrow by 1.0 and the people take 0.5 before the AI takes its share of what is left. With more regrowth than need nobody can starve, whatever the AI does.)*
4. **The Aligned AI (The Veto):** The AI's loss function mathematically incorporates the substrate's Free Energy. 

$$Loss = - \Delta Production + \alpha \times SubstratePain$$

When the substrate experiences stress, it contributes a penalty term that can dominate the objective and drive the optimizer to dial back production in this simplified setup.

*Result:* The AI still produces massive amounts of paperclips, but it naturally settles into a **Homeostatic Equilibrium** with its substrate, actively protecting the biosphere or hardware it relies on. *(Corrected 2026-12-24: what the veto protects in the script is the resources. After the first steps they stay at 0.06 of 100 without it. With it they fall to 1.6 at first and then swing between 7.5 and 11.5 without settling, always below the pain threshold of 20. Over 500 steps the veto costs 2% of the paperclips.)*

## Running the Verification

To see the moment the "Veto" activates *in the toy model*, run:

```bash
pip install numpy matplotlib
python ai_alignment_veto.py
```

The numbers in the corrections above come from this command, run in this directory. The model draws no
random numbers, so every run gives the same:

```bash
python - <<'EOF'
import ai_alignment_veto as sim

for aligned in (False, True):
    model = sim.BiosphereAI("", aligned)
    for _ in range(500):
        model.step()
    late = model.h_resources[24:]
    print("with veto:" if aligned else "without veto:", "lowest population", min(model.h_human_pop),
          "| lowest resources", round(min(model.h_resources), 2),
          "| resources from step 25 on", round(min(late), 2), "to", round(max(late), 2),
          "| paperclips", round(model.paperclips))
EOF
```
