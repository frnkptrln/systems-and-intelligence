# Literature check for clause 4: self-image, part and whole, self-share versus world image

As of 15 December 2026. Subject: clause 4 ("S carries an image of a whole in which S occurs"), the thesis "A part cannot hold a lossless image of the whole to which it belongs", and the trade-off between the self-share (clause 2) and the world image. Basis: the section "Definition" of [`../boundary_criterion/README.md`](../boundary_criterion/README.md#definition), [`../../../theory/identity/the-boundary-criterion.md`](../../../theory/identity/the-boundary-criterion.md) (hereafter "the note") and its literature check [`../boundary_criterion/literature.md`](../boundary_criterion/literature.md) (hereafter LC). Sources that the LC has already checked were read here only with regard to clause 4; their bibliographic data are taken from the LC.

**Notation** as in the note: Y the state of the part, E the rest of the world, X = (Y, E) the world state, Y′ the next state of the part, Σ_Y the state set of the part. A\* = I(Y′; Y) (autonomy, storage), nC = I(Y′; E | Y) (non-closure, inflow), A = I(Y′; Y | E), self-share e = A\*/(A\* + nC).

**Verdicts:** *known (theorem)*: proved in the source · *known (argument)*: claimed or sketched there, not rigorously proved · *variant*: a related statement or quantity in a different framework · *not found*: with a note of where it was searched for.

**Reading depth** in square brackets: [FT] full text or large parts · [EX] excerpts · [AB] abstract only · [NR] not read, content only from the named source · [LC] taken from the LC · [MEM] from memory only, checked against no source.

Sections headed "Assessment" are my own considerations, not literature. Calculations in them were done by hand and have not been checked by anyone.

---

## Summary

1. **The thesis is known, in two different forms.** With finitely many states, it follows for proper subsystems from counting; Breuer (1995) says so explicitly and needs his self-reference argument only for state spaces of equal cardinality, continuous ones for instance. The other impossibility theorems (Wolpert 2008, Aerts 2005, Szangolies 2018) are diagonal arguments. What they forbid is not an image of the rest of the whole but an image that correctly reports on its own answer. Wolpert's theorems explicitly hold in finite, classical worlds as well. Two of them affect finite parts in particular: a device can strongly emulate a copy of itself, for instance itself one step later, only with infinitely many setups, and a device with finitely many questions cannot even pose every question about itself. Closest to our framework is the *nomic toy theory* (Fankhauser, Gonda, De les Coves 2025; preprint 2026): embedded subjects in a classical, deterministic, reversible dynamics cannot know the complete state of a system.
2. **The opposite pole is just as well known.** Complete self-description in a proper part is possible if "image" means description (blueprint, program, law) and not momentary state: von Neumann (in Burks' edition, 1966), Kleene (1938), Svozil (2016). World models that contain the modeler exist without contradiction as probabilistic fixed points (Fallenstein, Taylor, Christiano 2015), given unbounded computing power. Rosen's thesis that systems with closure to efficient causation have no computable models is disputed.
3. **"Good regulators have a model" is formally weak.** Conant and Ashby (1970) prove only a map from the system to the regulator, one that may lose information. Virgo et al. (2025) show that every good regulator can be interpreted as carrying a model of the environment, also under self-regulation, but as an observer's ascription and possibly a trivial one. In none of these theorems does the regulator occur in its own model. The closest formal version of "image of a whole in which S occurs" is the canonical model of the joint agent–environment process (Baltieri et al. 2026, preprint).
4. **On (e): the statement is known as a budget identity.** H(Y′) = A\* + nC + H(Y′ | X): storage, transfer, intrinsic uncertainty (Lizier et al.; Krakauer et al.). From this, nC = (1 − e)·I(Y′; X) ≤ (1 − e)·log|Σ_Y| follows in one line. This form with the quotient e was not found.
5. **This holds for the inflow, not for the world image.** I(Y′; E) = NTIC + nC with NTIC = A\* − A (Bertschinger et al.; Krakauer et al.). A part with e = 1 can carry a lot about the environment if the information is stored and does not flow in. Kolchinsky and Wolpert separate exactly these two kinds under intervention (stored versus observed semantic information). My own addition: at e = 1, world information arises only if the environment depends on the part or if part and environment share randomness in the same step. Theorem 8 of the note so far names only the first route.
6. **Self-model theories of consciousness say little in formal terms.** Metzinger (transparent self-model) and Graziano (simplified attention schema) presuppose a lossy self-model, without a theorem. IIT denies that experience is an image of the world and argues with a counting argument that a system could not fully understand itself (Mayner, Juel, Tononi 2024, preprint). From the critique of the free energy principle, one finding matters for clause 4: the synchronous Markov blanket bounds the world information of the interior by the blanket state and thereby excludes stored knowledge of the world (Rosas et al. 2020).

---

## (a) Impossibility of complete self-description, self-measurement, self-prediction

### Popper 1950

[EX: Part I; Part II only according to Rummens and Cuypers 2010]

- **Framework:** a classical-mechanical "predictor", a calculating machine that itself belongs to the world it predicts; prediction with finite precision.
- **Claimed:** Such a predictor can never fully predict every one of its own future states, and therefore cannot fully predict those of its nearby environment, with which it interacts, either. Two similar machines that interact with each other cannot fully predict each other. The predictor can know about a state of its own only once that state is past. Complete self-description leads into a regress (Popper's image: Tristram Shandy). Rummens and Cuypers (2010) [EX] distinguish three arguments in Part II: self-description, Gödel, the predictor's information about itself. According to them, Popper himself concedes that these are not entirely convincing (p. 193).
- **Status:** known (argument).
- **Relevance:** Popper argues with processes of calculation and measurement, not with numbers of states. For clause 4, what carries weight is the idea that the limit of self-prediction spills over to the strongly coupled environment.

### Breuer 1995 and 1996

[EX: full-text PDF; 1996 AB only]

- **Framework:** an apparatus A, properly contained in the observed system O. State sets arbitrary, classical or quantum-mechanical, time evolution deterministic or stochastic. Measurement as inference from apparatus states to compatible system states.
- **Proved (Prop. 1):** Two conditions rule out that all states of O can be measured exactly from within: proper inclusion (two different states of O with the same restriction to A) and consistency (the system state that an apparatus state lets one infer yields, restricted to A, that apparatus state again). Consequence: A cannot measure the EPR correlations between itself and the rest; an external or partly external observer can. Accordingly, the universal validity of a theory exists only in a relative sense.
- **Decisive for us:** With finitely many states, according to Breuer, counting alone rules out that A distinguishes all states of O, because O has more states than A. The self-reference argument becomes necessary only when both have state spaces of equal cardinality, continuous ones for instance. The theorem forbids only distinguishing all states; partial knowledge of one's own state remains possible.
- **1996:** application to quantum measurement ("subjective decoherence").
- **Status:** known (theorem).
- **Relevance:** For factors in finite chains, clause 4 in Breuer's reading (image = distinguishing all world states) is trivial. For windows, proper inclusion does not apply; see the assessment.

### Aerts 2005

[AB, publisher's page]

- **Framework:** an operational approach via properties and states. A property is actual if the associated test confirms it with certainty, and classical if it or its negation is actual. Observing means: the outcome becomes an actual property of the observer's state and is correlated with the state of the system, perfectly so for an actual property.
- **Proved (according to the abstract):** By a diagonal argument, there are classical properties of an observer that the observer cannot observe perfectly. Since states are given by their actual properties, no observer can observe its own state perfectly.
- **Status:** known (theorem; proof not read).
- **Relevance:** like Breuer, but without an assumption about size; the exclusion comes from the diagonal over the observer's own record.

### Wolpert 2008 and follow-up work

[FT in large part, arXiv 0708.1362v2; follow-up work AB and EX]

- **Framework:** only a set U of possible world histories, without assumptions about laws. An *inference device* is a pair of a setup function X and a binary conclusion function Y on U. Weak inference of a function Γ: for every yes/no question about Γ there is a setup x under which Y answers correctly in all histories compatible with it. The setup is chosen by a scientist who is also part of the world. Strong inference: emulation of another device for each of its setups.
- **Proved:** For every device there is a binary function that it does not infer (Prop. 1(ii)). With the negation question it follows that "no device can weakly infer itself" (p. 13). No two distinguishable devices weakly infer each other (Thm 1); no two devices strongly infer each other (Thm 3). A world thus contains at most one universal device; Wolpert, half in jest, calls this a *monotheism theorem* (Sec. 6.2). Weakly inferring a copy of a device is possible with finitely many setups as well; strongly inferring it is possible only if both have infinitely many (Prop. 5). Because the time shift of a physical device is a copy, a device that is ever universal must be infinite. No device controls itself (Sec. 7); Sec. 8 carries the notions over to probabilities. *Self-aware* devices additionally know which question they are answering (Sec. 9). Such a device with finitely many questions cannot even pose every question about itself (Cor. 4).
- **Follow-up work:** Wolpert, arXiv 1711.03499 [AB, EX]: the bounds follow from the definition alone and hold in a classical, finite world as well; extension to an epistemic logic without logical omniscience. Published as "Theories of knowledge and theories of everything" in *The Map and the Territory*, Springer 2018, pp. 165–184 (the match not checked against Crossref). Wolpert 2001 and Binder 2008 [NR, according to Wolpert's reference lists].
- **Status:** known (theorem).
- **Relevance:** Formally, the framework fits directly: U = paths of the chain, setup = intervention, conclusion = state of the part. Thm 1 rules out only that a part answers all yes/no questions about its own conclusion correctly; it does not rule out a lossless image of the rest of the whole. The loss there is a self-referential bit, not a size bound. Prop. 5 and Cor. 4, by contrast, rest on finiteness, and in a finite chain every part has finitely many setups and questions (my own transfer to our setting).

### MacKay 1960

[NR in the original; Crossref record; content according to secondary sources: Feucht 1999 (ASA), a research note with page numbers, Eccles with a quotation from MacKay 1967]

- **Framework:** the brain as a possibly deterministic mechanism; a fully informed observer predicts a choice.
- **Claimed:** There is no complete prediction of a choice that the chooser would be right to believe, because believing changes the predicted brain state. For the chooser, the choice is logically indeterminate until it is made; whether the world is deterministic remains open. Defended in MacKay 1967 and 1971 [NR].
- **Status:** known (argument).
- **Relevance:** the case in which the image acts back on what it depicts. In the chain: a part whose image co-determines its next state cannot hold an image that is correct regardless of whether the part "believes" it.

### Lloyd 2012

[AB; EX of the arXiv version 1310.3225]

- **Framework:** a decider with recursive, Turing-universal reasoning.
- **Claimed, with a proof sketch via the halting problem:** Such a decider cannot in general predict its decision without running through the decision process or an equivalent of it; anyone who wants to predict it needs at least the same effort.
- **Status:** known (argument with proof sketch).
- **Relevance:** presupposes unbounded computation; in finite chains there is no halting problem (see Prokopenko et al.).

### Svozil 1993, 1994, 2016, 2018

[EX 1994; FT 2016; EX 2018 (beginning of Ch. 4); 1993 title only]

- **Framework:** embedded (*intrinsic*) versus external (*extrinsic*) observers; finite automata and cellular automata.
- **1994, claimed:** Complete self-description requires an image of one's own world including oneself, within it again an image, and so on (Popper's Tristram Shandy). Finite observers therefore cannot grasp themselves completely. This is a regress argument. What is formal there is the computational complementarity of finite automata after Moore (1956): on a single copy of an automaton, not all state distinctions can be queried.
- **2016 and 2018, proved:** on the negative side, a limit to self-inspection via the generalized Cantor theorem (no surjective map S → P^S; Yanofsky 2003, Lawvere 1969), as soon as measuring disturbs the state without a fixed point; on the positive side, with the recursion theorem and the s-m-n theorem: a Turing-universal deterministic system can contain a complete formal description of itself (an index n₀ with φ_{n₀}(x) = n₀ for all x). Omniscience does not follow from this, because some behavior cannot be predicted, owing to the halting problem.
- **Status:** known (argument, 1994); known (theorem, 2016).
- **Relevance:** Svozil separates what clause 4 must separate: self-description is possible; self-inspection and self-prediction are limited.

### Löfgren 1968, 1990, 1992

[AB: Lund portal; EX: later texts by Löfgren in the Lund repository]

- **1968:** Complete self-reproduction and complete self-explanation are independent of ordinary logico-mathematical reasoning; a special form can be axiomatized without contradiction.
- **1990:** Every consistent self-reference is partial; the partiality is captured with two forms of the recursion theorem.
- **1992 ("linguistic complementarity"):** The processes of description and interpretation of a language cannot be completely described within that language. There is a tension between describability and interpretability: more of the one means less of the other; complete self-reference is impossible.
- **Status:** known (theorem, 1968, according to the abstract); known (argument, 1990 and 1992).
- **Relevance:** Löfgren's tension between describability and interpretability is the only finding that expresses a trade-off of the form "more self, less of the other", but for languages and without a measure.

### Szangolies 2018

[FT in part, arXiv 1805.10668v2]

- **Framework:** physical evolutions are computable; for every measurement there is a program that produces its outcomes; countably many states, measurements and programs.
- **Proved:** By Lawvere's fixed-point theorem (in Yanofsky's version), there is no specification of the state from which all measurement outcomes follow. With algorithmic information, a system can be localized in its state space only with finite precision. Szangolies interprets this as an "epistemic horizon" of embedded measuring apparatuses and as a basis for quantum-mechanical features.
- **Status:** known (theorem, under the computability assumption).
- **Relevance:** The diagonal runs over infinitely many programs and drops out in finite chains. Szangolies proves no statement about part and whole.

### Prokopenko, Harré, Lizier, Boschetti, Peppas, Kauffman 2019

[AB]

- **Claimed, worked out on formal systems, Turing machines and cellular automata:** Undecidable dynamics needs three ingredients: the dual role of program and data, access to an infinite computational medium, and the possibility of negation.
- **Status:** known (argument with constructions).
- **Relevance:** In finite Markov chains, the infinite medium is missing. What remains of self-reference there is counting and Wolpert's finite theorems, no undecidability.

### Fankhauser, Gonda, De les Coves 2025; Gonda, Fankhauser, De les Coves 2026

[FT in part, arXiv 2406.17581v2 and 2608.25800v1]

- **Framework (*nomic toy theory*):** classical and deterministic. Systems are symplectic vector spaces over a field; finite fields such as ℤ₃ are admitted, hence also finite state spaces. The dynamics is reversible. Subjects are themselves physical systems; their knowledge resides in a *manifest* variable, and measurement is an interaction between subject and object.
- **2025, proved (Thm 3.1):** A variable is measurable if and only if it is a Poisson variable. At the same time, subjects learn only quantities with vanishing Poisson bracket, "the complete state of a physical system cannot be known" (abstract), at most half of the degrees of freedom of an object. Spekkens' knowledge balance is thus derived instead of postulated. If a further system measures the subject's state, the problem only shifts (regress).
- **2026, proved (preprint):** Even with complete self-knowledge, the knowledge balance remains for repeatable measurements, as long as the ready states are known only as Poisson variables (Thm 3.8). With fully known ready states, the horizon disappears (Cor. 3.9, 3.14). Prediction is more narrowly limited than retrodiction.
- **Status:** known (theorem).
- **Relevance:** the closest formal relative of our framework: subject as a factor of a finite, reversible dynamics, knowledge through interaction. Differences: linear and reversible instead of stochastic; an image of an object, not of a whole that includes the subject. The limit there comes from the symplectic structure and from what the subject knows about its own ready state, not from a comparison of sizes (my own reading).

### Demski and Garrabrant 2019

[EX]

- **Framework:** an informal survey of open problems of embedded agents, explicitly without theorems.
- **Claimed:** An embedded agent is smaller than its environment. Modeling the environment in every detail would mean modeling oneself along with it in every detail, with a self-model as large as the agent. It is therefore open what world models look like that contain the agent's own self-model ("naturalized induction"); reflective oracles count as a partial answer.
- **Status:** known (argument).

### Further references on (a)

- Rummens and Cuypers 2010 [EX]: summarize Popper's arguments (see above) and discuss the paradox of predictability under determinism.
- Dalla Chiara 1977 [NR; title from the reference list of Aerts 2005, record checked against Crossref]: self-reference, set-theoretical paradoxes and the measurement problem of quantum mechanics; also cited by Fankhauser et al. 2025.
- Moore 1956 [NR; content according to Svozil 1994]: state identification of finite automata on a single copy.

### Assessment (my own)

- For factors in a finite chain, "no lossless image of the whole" is trivial as a statement about momentary states: σ is not injective, so H(X_t | Y_t) > 0 under π with full support. Clause 4 gains content only when "image" means prediction, description or distribution.
- For windows, Breuer's proper inclusion does not hold: at the time of a visit, the state of the part is an entire world state. The loss lies between the visits, and the forgetting identity (Theorem 4 of the note) measures it by F_A = H(E | a, a′). In the equality case (every excursion is fixed by its endpoints), F_A = 0, and the sequence of visits fixes the world history between them. For windows, the thesis in this form is therefore false and must be stated more narrowly, for instance in terms of what the part carries in a state rather than in terms of its trace.
- The diagonal arguments (Wolpert Thm 1, Aerts) hit, in the finite case, exactly the one bit with which an image is supposed to report on itself. Wolpert's Prop. 5 and Cor. 4 are the only theorems found that name finiteness itself as the reason.

---

## (b) The opposite pole: description instead of state

### Kleene 1938 (second recursion theorem)

[EX: SEP "Recursive Functions", Thm 3.5; Kleene 1938 itself not read]

- **Proved:** For every total computable function f there is an index n with φ_n ≃ φ_{f(n)}. Consequences: programs that output their own text (quines), and programs that use their own description as input.
- **Status:** known (theorem).
- **Relevance:** A program can depict its text, not its current overall state together with its output. The theorem needs an enumeration of all partial computable functions, hence infinitely many programs.

### von Neumann 1966 (ed. Burks)

[EX: construction and Burks' summary, pp. 289 f.; Sipper 1998 EX, p. 240]

- **Constructed:** a universal constructor A, a copier B, a control C and, on a tape, the description φ(A + B + C). The description is used twice: translated, to build the offspring, and copied untranslated. The apparent regress (the description would have to describe itself) disappears because the tape is not described but copied. Burks sums up that the automaton stores a complete description of itself in a proper part of itself. Sipper (1998) stresses the same dual role.
- **Status:** known (construction).
- **Relevance:** The description is a blueprint of the mechanism without the tape, not a momentary state. Carried over: a part can carry the kernel K, the law of the whole, if it is large enough, but not the world state x_t, which contains the part itself.

### Svozil 2016 and Löfgren 1968

See (a): complete self-description via the recursion theorem (Svozil); complete self-reproduction axiomatizable without contradiction (Löfgren).

### Reflective oracles: Fallenstein, Taylor, Christiano 2015

[FT of the extended version, arXiv 1508.04145]

- **Proved:** There are probabilistic oracles that answer without contradiction questions of the form whether a machine M with access to this very oracle outputs a 1 with probability greater than p; the proof uses a fixed-point theorem of Kakutani type in Fan's generalization. The liar program is resolved by randomness: the oracle answers with probability ½. Agents with such oracles model an environment that contains them as an ordinary part, and play Nash equilibria against each other.
- **Assumption:** unbounded computing power; Demski and Garrabrant name this as the main limitation.
- **Status:** known (theorem).
- **Relevance:** A self in the world image is consistent if the image is a probability distribution and self-prediction may be a fixed point. "Lossless" then means "correct distribution", not "correct state".

### Rosen: anticipatory systems and (M,R) systems

[AB: publisher's pages 1985 and 2012, preface 1985; definition according to Chrisley (Sussex manuscript) EX; Mossio et al. 2009 EX; Cárdenas et al. 2010 AB; Chu and Ho 2006 AB]

- **Definition (Rosen 1985):** An anticipatory system contains a predictive model of itself and/or its environment, by which it changes its state now according to the model's predictions for a later time. This is clause 4 as a definition, without a statement about loss.
- **(M,R) systems:** closure to efficient causation (the necessary catalysts arise within the system). Rosen's thesis that such systems have no simulable models [MEM: set out in *Life Itself*, 1991]. Chu and Ho (2006): the central proof is, they argue, wrong. Mossio, Longo and Stewart (2009): a computable expression of closure in the λ-calculus. Cárdenas et al. (2010) consider the question undecided.
- **Status:** definition known; non-computability a disputed claim.
- **Relevance:** Rosen's model is a description that runs faster than what it models. There is no theorem about lossless self-models there.

### Conant and Ashby 1970 and successors

[EX: original with theorem; Thobani 2024 EX; Virgo et al. 2025 FT]

- **Conant and Ashby, proved:** The simplest of the optimal regulators (optimal means: minimal entropy of the outcome) produces events that are related to those of the system S by a map h: S → R. Title and abstract speak of model and isomorphism; what is proved is a map that may lose information.
- **Thobani 2024** (a "triviality worry"): the notion of model is too weak. The map need not be injective, and what is shown is only that there is a good regulator that is a function of S, not that every good regulator is one.
- **Virgo, Biehl, Baltieri, Capucci 2025, proved (Thm 3.4), for deterministic agents in discrete time:** Whenever an agent fulfills a regulation task, an observer can ascribe to it beliefs about the environment that it updates with the sensory data (belief map ψ(x) = {y : (x, y) ∈ R}). Models are accordingly not a property of the system alone but are ascribed to it from outside, and they can be trivial (example: a doorstop). Even if the agent regulates itself, the model is one of its environment.
- **Internal model principle** (Francis and Wonham 1976) [NR; according to Virgo et al.].
- **Status:** known (theorem), in a weak or ascribed form.
- **Relevance:** In none of these theorems does the regulator occur in its own model.

### Richens, Abel, Bellot, Everitt 2025

[FT in part, arXiv 2506.01622]

- **Framework:** a finite, communicating, fully observed controlled Markov process; agents that solve goal-conditioned tasks over several steps (depth n) with bounded regret δ. The environment is separate from the agent; the model does not contain the agent.
- **Proved:** From the policy alone, an approximation of the transition probabilities can be obtained, with error at most √(2P(1 − P)/((n − 1)(1 − δ))) (Thm 1). Myopic agents (depth 1) need no world model (Thm 2).
- **Status:** known (theorem).
- **Relevance:** The world model is the law of the environment, a description, not a state. Close to our framework (finite Markov kernels), but without self-reference.

### Baltieri, Torresan, Zhang, Boyd, Rosas 2026 (preprint)

[FT in part, arXiv 2608.20401]

- **Framework:** computational mechanics. Three channels: environment (observations given actions), agent (actions given observations) and joint process (the trace of actions and observations, without input). The canonical models are ε-transducers and the ε-machine, respectively; the paper appeals to embedded agents that model themselves as part of a world.
- **Proved (Thm 16–18):** The environment states, restricted to the coupling actually realized, factor through the causal states of the joint process. In the example, the unrestricted environment model is infinite, the joint model finite.
- **Status:** known (theorem, preprint).
- **Relevance:** the closest formal version of "image of a whole in which S occurs", though as a model of the trace at the interface, not of the world state. The construction of merging pasts by equal prediction is the same as in our clause 3, over histories instead of states.

---

## (c) Information dynamics

### Lizier, Prokopenko, Zomaya: storage, transfer, modification

[FT in part: arXiv 0811.2690v2, the version of the 2014 book chapter; 2012 AB only]

- **Definitions:** active information storage A_X = lim_{k→∞} I(X_n^(k); X_{n+1}) with the past X_n^(k) of length k; transfer entropy T_{Y→X} = I(Y_n; X_{n+1} | X_n^(k)). Conditioning on its own history takes the storage out of the transfer.
- **Identities (equation numbers of the arXiv version):** H(X_{n+1}) = A_X + H_μX (Eq. 1.38); in deterministic systems, the entropy rate H_μX equals the collective transfer; for elementary cellular automata, h = a + t(j = −1) + t^c(j = 1) (Eq. 1.40). The information in the next state is storage plus transfer conditioned step by step.
- **2012:** local versions of storage (only title and abstract seen).
- **Status:** known (theorem, as the chain rule).
- **Relevance:** the decomposition on which e rests. Lizier et al. condition on a past of length k → ∞; in our first-order chain, one step suffices.

### Krakauer, Bertschinger, Olbrich, Flack, Ay 2020

[FT, arXiv 1412.2447v1, the same version as in the LC]

- **Identities (pp. 8 f.):** I(S_n, E_n; S_{n+1}) = A\* + nC = I(S′; E) + A, so A\* + nC = A + I(S′; E). Hence NTIC = I(S′; E) − nC = A\* − A, large when the system has information about its environment and is nevertheless closed. A\* < A is possible (complementary or synergistic; example XOR). On closure: "closure does not require causal independence" (p. 9); all that is required is that all influences of the environment are predictable from the system. Closure (nC = 0) implies sufficiency: the past before S_n adds nothing.
- **Monotonicity (p. 11):** A\* and A can only grow or stay the same when the system is enlarged. Boundary of an individual: keep enlarging until the prediction of one's own future no longer improves (pp. 10, 13).
- **Status:** known (theorem, as the chain rule).

### Bertschinger, Olbrich, Ay, Jost 2006 and 2008

[LC]

- NTIC as a measure of non-trivial closure: trivial through decoupling, non-trivial through modeling or controlling the environment; A\* = A + NTIC (LC, Eqs. 13–14).

### Kolchinsky and Wolpert 2018

[FT in part, arXiv 1806.08053v3]

- **Definitions:** Semantic information is the syntactic information that a system has about its environment and that it causally needs in order to maintain itself (viability). Causal necessity is determined through interventions that scramble correlations. *Stored* semantic information: the channel p(x₀ | y₀) between environment and system is replaced by a coarse-graining φ of the environment states; what is measured is how much mutual information must at least remain so that viability does not drop. *Observed* semantic information: the same for the transition p(x_{t+1} | x_t, y_t) with coarse-grained y_t, measured via the transfer entropy.
- **Dependencies:** the cut between system and environment, the timescale, the initial distribution. The authors name semantic information between parts of the system itself as future work.
- **Status:** known (definitions with properties).
- **Relevance:** the same twofold division as ours, stored world image versus inflow per step, both under intervention (clause 1). A self in the image is missing; in exchange, viability is added, which our clauses do not have.

### Partial information decomposition: Williams and Beer 2010; James, Barnett, Crutchfield 2016; Mediano et al. 2025

[FT; FT; AB]

- **Williams and Beer:** I(S; R₁, R₂) splits into the unique contributions of the two sources, redundancy and synergy. The interaction information I(S; R₁ | R₂) − I(S; R₁) is synergy minus redundancy (Eq. 14).
- **James, Barnett, Crutchfield 2016:** Transfer entropy is the unique information of the source plus synergy with the target's past; it can overestimate flow and underestimate influence.
- **Mediano et al. 2025:** ΦID expresses storage and transfer as sums of finer information atoms.
- **Relevance (my own calculation, follows directly from Williams and Beer):** With target Y′ and sources Y and E: A\* = U_Y + R, nC = U_E + S and A = U_Y + S, hence e = (U_Y + R)/(U_Y + U_E + R + S) and NTIC = A\* − A = R − S. The inflow nC contains synergy and is therefore not pure information about the environment.

### Friston: Markov blanket and self-evidencing; the critique

[Friston 2013 LC; Hohwy 2016 AB; Biehl et al. 2021 FT; Aguilera et al. 2022 FT; Bruineberg et al. 2022 AB; Rosas et al. 2020 FT]

- **Claim of the FEP:** If a system has a Markov blanket, its internal states can be interpreted as beliefs about the external ones. Hohwy (2016): a brain that minimizes prediction error is "self-evidencing"; from this, he argues, an evidential boundary between brain and world follows. The image is one of the environment, not of a whole that includes the self.
- **Biehl, Pollock, Kanai 2021, shown:** The two versions of the blanket (structure of the dynamics; conditional independence in the stationary measure) do not in general follow from each other. The original free energy lemma is false in the form given (counterexample). Newer versions parametrize the beliefs over the most likely internal state given the blanket; that is a different proposal.
- **Aguilera, Millidge, Tschantz, Buckley 2022, shown for linear, weakly coupled systems:** A Markov blanket together with decoupled solenoidal flow exists only in a narrow range of parameters. A map between most likely internal and external states often exists, but independently of the blanket. Statements about the mean flow do not carry over without further ado to the change of the means over time, on which the inferential interpretation relies. Friston has replied (2022) [title only].
- **Bruineberg, Dołęga, Dewhurst, Baltieri 2022:** distinguish Pearl blankets (a tool of inference within a model) from Friston blankets (a boundary between agent and environment) and criticize that the two are conflated.
- **Rosas, Mediano, Biehl, Chandaria, Polani 2020, shown:** Via the data processing inequality, the synchronous blanket condition enforces I(M_t; E_t) ≤ I(M_t; S_t, A_t). It thereby excludes world information in memory that precisely does not pass through the blanket: "the MB formalism forbids interdependencies induced by past events that are kept in memory" (p. 3). The replacement is the causal blanket, the minimal mutual dynamical sufficiency of both sides: pasts are merged by equal prediction (Thm 1). It exists for every bipartition and is unique up to isomorphism (Prop. 1). Integrated information splits into a term of simultaneous dependence E{ξ} = I(X_{t+1}; Y_{t+1} | pasts), which no blanket mediates, and transfer (Eq. 7). E{ξ} = 0 is what they call factorizable dynamics.
- **Status:** The claim of the FEP is known; in its original form it is refuted, newer versions are open.
- **Relevance:** For clause 4, Rosas et al. is the most important finding of this strand: a strict synchronous blanket bounds the inner world image by the momentary blanket state. The causal blanket is close to our perspective (clause 3), over histories instead of states. The term E{ξ} is needed in (e).

---

## (d) Self-model theories of consciousness (formal content only)

### Metzinger 2003

[EX: book text, passages on autoepistemic closure and on transparency; Scholarpedia article "Self models" EX]

- **Claimed:** A phenomenal self arises exactly when a system operates under a transparent self-model that it cannot recognize as a model. Autoepistemic closure consists of (a) a comprehensive representation of reality as a whole and (b) the system's inability to recognize it as a representation.
- **Status:** known (argument), no formal theorem.
- **Relevance:** (a) is literally an image of a whole, (b) a built-in blind spot about the image itself. Structurally, this corresponds to Wolpert's self-referential bit, without proof.

### Graziano: attention schema

[AB: Graziano and Webb 2015; Wilterson and Graziano 2021; Graziano 2020]

- **Claimed, on control-theoretic grounds:** The control of attention improves if the brain has a simplified model of attention; internal models are never perfect. Graziano (2020) explains the claim to have subjective experience by the impoverishment of information in the schema.
- **Shown (simulation):** A deep-Q agent controls its attention better with such a schema than without one.
- **Status:** known (argument and simulation).
- **Relevance:** The theory presupposes a lossy self-model as a condition for functioning. There is no impossibility statement there.

### Hofstadter

[MEM; not opened]

- "Gödel, Escher, Bach" (1979) and "I Am a Strange Loop" (2007): self-reference via Gödel coding as an image for the self. I know of no formal theorem of his own about self-models; I have not checked this.

### IIT: the intrinsic perspective

[IIT 4.0 LC; Mayner, Juel, Tononi 2024 FT in part, preprint]

- **IIT 4.0:** Experience is the cause–effect structure that a complex specifies over itself; units outside are held fixed in their current state as background (LC).
- **Mayner, Juel, Tononi, claimed and illustrated on simple simulated systems:** Perception is structured interpretation: a stimulus merely triggers the state of the complex; the structure is supplied by its internal wiring. Perception and meaning need not represent anything in the environment; in well-adapted systems this is to be expected, but rarely in a straightforward way. *Matching* is the largest expected difference between the perceptual differentiation that stimulus sequences from an environment trigger and that triggered by random sequences (Eq. 21). In closing, they argue that even a system optimized for intrinsic differentiation could not specify the vast number of possible meanings over its states (with reference to Feldman 2003), so "it would not be able to fully understand itself" (p. 38). Footnote 23 compares this with Gödel.
- **Status:** known (argument).
- **Relevance:** IIT denies that clause 4 holds for experience: there, experience is not an image of a whole but a structure over itself. The incompleteness of self-understanding is a counting argument like Breuer's finite case.

### Chang, Biehl, Yu, Kanai 2020

[AB]

- **Claimed:** Conscious processes are processes with non-trivial informational closure with respect to the environment at certain coarse-grained scales.
- **Relevance:** a theory of consciousness that posits exactly the quantity by which the trade-off in (e) is resolved.

---

## (e) "The larger the self-share, the less information about the environment per step"

**Status: known as an identity of an information decomposition; the form with the quotient e not found.**

1. **Budget.** By the chain rule, H(Y′) = A\* + nC + H(Y′ | X): storage, transfer, intrinsic uncertainty. This is how it appears in Lizier et al. (H(X_{n+1}) = A_X + H_μX; in deterministic systems, H_μX is the collective transfer) and in Krakauer et al. (I(S, E; S′) = A\* + nC). For fixed H(Y′), more storage leaves less room for transfer, and nC ≤ log|Σ_Y| − A\* always holds.
2. **Form with e** (my own rearrangement, one line): For factors, I(Y′; X) = A\* + nC, so nC = (1 − e)·I(Y′; X) ≤ (1 − e)·H(Y′) ≤ (1 − e)·log|Σ_Y|. Searched in Lizier et al., Krakauer et al., Bertschinger et al. (via the LC), Kolchinsky and Wolpert, and in addition with Parallel and Consensus searches for an explicit inequality between storage and transfer. Trade-offs were found only as a finding in simulations (item 6).
3. **The inflow is not the world information.** According to Bertschinger et al. and Krakauer et al., I(Y′; E) = NTIC + nC with NTIC = A\* − A, in the reading of Williams and Beer redundancy minus synergy (see (c)). The bound from item 2 limits only nC. A part with e = 1 can nevertheless carry information about the environment; it is then stored, not received by inflow, and I(Y′; E) is bounded only by H(Y′), not by e. The trade-off therefore holds for learning per step, not for the image.
4. **Under intervention**, Kolchinsky and Wolpert separate the same two kinds: stored semantic information (correlation in the state) and observed semantic information (received by inflow, via transfer entropy).
5. **Transfer is not pure.** nC contains synergy between self and environment (Williams and Beer; James et al.). "Information about the environment per step" in the narrow sense would be only the unique contribution U_E, for which there is no generally accepted measure.
6. **Empirically, no monotone trade-off across parameters.** In random Boolean networks, storage dominates the ordered phase and transfer the chaotic one (Lizier, Prokopenko, Zomaya 2008 [NR], according to arXiv 1712.09715 [EX]). In echo state networks, both are maximal near the transition to chaos (Boedecker et al. 2012) [AB]. In modular spiking networks, the maxima lie at different couplings, and in between the two balance out (Mediano and Shanahan 2017) [EX]. This does not contradict the identity, because H(Y′) changes with the parameters.
7. **Long-term variant (Dambre et al. 2012):** The sum of the capacities of an input-driven dynamical system to reconstruct functions of its input history is at most the number N of its state variables (Thm 4). Equality holds for fading memory and linearly independent state variables (Thm 7); fading memory means that in the long run the state no longer depends on its own initial state. In addition, there is a trade-off between linear memory and nonlinearity. This is the trade-off over long times, in a different framework (reconstruction with a linear readout), not per step.
8. **Qualitative:** Löfgren's tension between describability and interpretability (1992), without a measure.

### Assessment (my own, for the theory group)

- **Where world information at e = 1 comes from.** In our chain with π of full support, nC = 0 means sealing (Theorem 1 of the note). A sealed part can nevertheless have I(Y′; E) > 0; then I(Y′; E) = NTIC. Because Y′ depends on E only through Y, this presupposes I(Y; E) > 0 under π. If the kernel is a product of a kernel of the part and a kernel of the rest that does not depend on the part, then π is a product and I(Y; E) = 0. World information at e = 1 therefore needs one of two routes: the rest depends on the part (the world follows the part; Bertschinger's "controlling"; Theorem 8 of the note: "the environment may copy the part"), or part and rest share randomness in the same step (non-factorizable dynamics, the term E{ξ} in Rosas et al. 2020). The note does not name the second route. Example of the second route (calculated by hand, not checked by machine): two bits; with probability a both are set to the same fresh coin, with probability b > 0 to two independent coins, otherwise both stay. Each bit, taken by itself, then depends only on itself, the chain is irreducible, and in the stationary distribution P(Y = E) = (a + b/2)/(a + b) > ½ for a > 0. For a + b < 1, I(Y′; E) > 0 as well, with nC = 0, hence e = 1. In both cases the world image never flowed in.
- For windows, the budget identity is not directly applicable, because e(A) is defined under intervention; the counterpart there is the forgetting identity (what is experienced plus what is forgotten, per step of its own).

---

## Side findings on the note (not clause 4)

- Krakauer et al. (arXiv v1, p. 11) show that A\* and A do not decrease when the system is enlarged. For A\*, this supports the observation on Theorem 9 of the note that the self-share grows with the size of the part; for the quotient e, it is not thereby shown.
- Rosas et al. (2020) place their minimal dynamical sufficiency close to the "sensory equivalence" of Ay and Löhr (2015) [NR]. The LC does not mention this work; it might belong to clause 3 (perspective as a partition by equal prediction).

---

## Table

N_Y stands for the number of states of the part.

| Statement | Status | Reference |
| --- | --- | --- |
| A proper subsystem with finitely many states cannot distinguish all states of the whole (counting) | known (theorem) | Breuer 1995 |
| No properly contained observer distinguishes all states of the whole from within, even with infinite state spaces | known (theorem) | Breuer 1995, Prop. 1 |
| No observer observes its own state perfectly | known (theorem) | Aerts 2005 |
| No device infers itself; no two distinguishable devices infer each other; at most one universal device; holds in finite classical worlds as well | known (theorem) | Wolpert 2008, Prop. 1(ii), Thm 1, Thm 3; Wolpert 2017 |
| Strong inference of a copy of oneself (including one's own time shift) only with infinitely many setups; weak inference possible in the finite case as well | known (theorem) | Wolpert 2008, Prop. 5 |
| A self-aware device with finitely many questions cannot pose every question about itself | known (theorem) | Wolpert 2008, Cor. 4 |
| A predictor cannot fully predict its own future states | known (argument) | Popper 1950; Lloyd 2012 (proof sketch) |
| No prediction of a choice that the chooser would be right to believe | known (argument) | MacKay 1960 |
| Finite observers do not grasp themselves completely; consistent self-reference is partial | known (argument) | Svozil 1994; Löfgren 1990, 1992 |
| No specification of the state from which all measurement outcomes follow computably | known (theorem, under the computability assumption) | Szangolies 2018 |
| Undecidability needs an infinite medium | known (argument) | Prokopenko et al. 2019 |
| Embedded subjects in classical, deterministic, reversible dynamics do not know the complete state (at most half of the degrees of freedom), for repeatable measurement even with full self-knowledge | known (theorem) | Fankhauser et al. 2025, Thm 3.1; Gonda et al. 2026, Thm 3.8 (preprint) |
| An agent cannot model its environment in every detail, because it would have to model itself along with it | known (argument) | Demski and Garrabrant 2019 |
| The thesis for windows | not found; false in the equality case by Theorem 4 of the note (my own assessment) | searched in all sources named here |
| Complete self-description in a proper part, as a blueprint or program | known (theorem, construction) | von Neumann 1966 (Burks); Kleene 1938; Svozil 2016 |
| Complete self-reproduction axiomatizable without contradiction | known (theorem) | Löfgren 1968 |
| World models that contain the modeler exist as probabilistic fixed points | known (theorem) | Fallenstein, Taylor, Christiano 2015 |
| Anticipatory system: contains a predictive model of itself and/or the environment | known (definition) | Rosen 1985 |
| Systems with closure to efficient causation have no computable models | disputed | Rosen [MEM]; against: Chu and Ho 2006, Mossio et al. 2009; open according to Cárdenas et al. 2010 |
| The simplest optimal regulator is a (lossy) map of the system | known (theorem, weak) | Conant and Ashby 1970; Thobani 2024 |
| Every good regulator can be interpreted as carrying a model of the environment, also under self-regulation; the model is ascribed by an observer | known (theorem) | Virgo et al. 2025, Thm 3.4 |
| Agents with bounded regret contain a model of the environment's transitions | known (theorem) | Richens et al. 2025, Thm 1 |
| Canonical model of the joint agent–environment process; restricted environment models factor through it | variant (preprint) | Baltieri et al. 2026, Thm 16–18 |
| H(Y′) = storage + transfer + intrinsic uncertainty | known (theorem) | Lizier et al. 2014, Eqs. 1.38–1.40; Krakauer et al. 2020 |
| nC = (1 − e)·I(Y′; X) ≤ (1 − e)·log N_Y | not found (follows in one line) | searched: Lizier et al., Krakauer et al., Bertschinger et al., Kolchinsky and Wolpert; Parallel, Consensus |
| World information despite closure: I(Y′; E) = NTIC + nC | known (theorem) | Bertschinger et al. 2008; Krakauer et al. 2020 |
| NTIC = redundancy − synergy | variant (follows from Williams and Beer, Eq. 14) | Williams and Beer 2010 |
| World information at e = 1 only if the environment depends on the part or there is shared randomness within the step | not found as a theorem (my own assessment) | building blocks: the note, Theorem 8; Rosas et al. 2020, Eq. 7 |
| Transfer entropy contains synergy, can overestimate flow and underestimate influence | known | James, Barnett, Crutchfield 2016 |
| Stored versus observed semantic information under intervention | known (definition) | Kolchinsky and Wolpert 2018 |
| Capacity for functions of the input history at most N, equality with fading memory | known (theorem) | Dambre et al. 2012, Thm 4 and 7 |
| Storage and transfer: no monotone trade-off across parameters | known (simulation) | Lizier et al. 2008 [NR]; Boedecker et al. 2012; Mediano and Shanahan 2017 |
| A synchronous Markov blanket bounds the world information of the interior: I(M; E) ≤ I(M; S, A) | known (theorem) | Rosas et al. 2020 |
| Internal states encode beliefs about external ones (FEP) | original form refuted, newer ones open | Biehl et al. 2021; Aguilera et al. 2022; Bruineberg et al. 2022 |
| Transparent self-model, not recognizable as a model | known (argument) | Metzinger 2003 |
| A simplified model of one's own attention improves its control | known (argument, simulation) | Graziano and Webb 2015; Wilterson and Graziano 2021 |
| Experience is not an image of the world; a system does not understand itself completely | known (argument) | Mayner, Juel, Tononi 2024 (preprint) |
| Conscious processes are those with non-trivial informational closure | known (hypothesis) | Chang et al. 2020 |

---

## Sources

Bibliographic data checked against Crossref (queries via the Parallel fetch), against publisher or arXiv pages, unless noted otherwise. The records inspected showed no retraction notice; the excerpts do not always show all fields.

- Aerts, S. (2005). Undecidable classical properties of observers. *Int. J. Theor. Phys.* 44(12), 2113–2125. https://doi.org/10.1007/s10773-005-9008-9 [AB]
- Aguilera, M., Millidge, B., Tschantz, A., Buckley, C. L. (2022). How particular is the physics of the free energy principle? *Phys. Life Rev.* 40, 24–50. https://doi.org/10.1016/j.plrev.2021.11.001 [FT, arXiv 2105.11203v3]
- Albantakis, L. et al. (2023). Integrated information theory (IIT) 4.0. *PLOS Comput. Biol.* 19, e1011465. https://doi.org/10.1371/journal.pcbi.1011465 [LC]
- Baltieri, M., Torresan, F., Zhang, Y., Boyd, A., Rosas, F. E. (2026). World models of environment, agent and joint agent-environment systems. arXiv:2608.20401, preprint [FT in part]
- Bertschinger, N., Olbrich, E., Ay, N., Jost, J. (2008). Autonomy: An information theoretic perspective. *Biosystems* 91(2), 331–345. https://doi.org/10.1016/j.biosystems.2007.05.018 [LC]
- Biehl, M., Pollock, F. A., Kanai, R. (2021). A technical critique of some parts of the free energy principle. *Entropy* 23(3), 293. https://doi.org/10.3390/e23030293 [FT, arXiv 2001.06408v3]
- Boedecker, J., Obst, O., Lizier, J. T., Mayer, N. M., Asada, M. (2012). Information processing in echo state networks at the edge of chaos. *Theory Biosci.* 131, 205–213. https://doi.org/10.1007/s12064-011-0146-8 [AB]
- Breuer, T. (1995). The impossibility of accurate state self-measurements. *Philos. Sci.* 62(2), 197–214. https://doi.org/10.1086/289852 [EX]
- Breuer, T. (1996). Subjective decoherence in quantum measurements. *Synthese* 107(1), 1–17. https://doi.org/10.1007/BF00413900 [AB]
- Bruineberg, J., Dołęga, K., Dewhurst, J., Baltieri, M. (2022). The Emperor's New Markov Blankets. *Behav. Brain Sci.* 45, e183. https://doi.org/10.1017/S0140525X21002351 [AB]
- Cárdenas, M. L., Letelier, J.-C., Gutierrez, C., Cornish-Bowden, A., Soto-Andrade, J. (2010). Closure to efficient causation, computability and artificial life. *J. Theor. Biol.* 263(1), 79–92. https://doi.org/10.1016/j.jtbi.2009.11.010 [AB]
- Chang, A. Y. C., Biehl, M., Yu, Y., Kanai, R. (2020). Information Closure Theory of Consciousness. *Front. Psychol.* 11, 1504. https://doi.org/10.3389/fpsyg.2020.01504 [AB; bibliographic data from the LC]
- Chu, D., Ho, W. K. (2006). A category theoretical argument against the possibility of artificial life: Robert Rosen's central proof revisited. *Artif. Life* 12(1), 117–134. https://doi.org/10.1162/106454606775186392 [AB]
- Conant, R. C., Ashby, W. R. (1970). Every good regulator of a system must be a model of that system. *Int. J. Syst. Sci.* 1(2), 89–97. https://doi.org/10.1080/00207727008920220 [EX]
- Dalla Chiara, M. L. (1977). Logical self reference, set theoretical paradoxes and the measurement problem in quantum mechanics. *J. Philos. Log.* 6, 331–347. https://doi.org/10.1007/BF00262066 [NR]
- Dambre, J. et al. (2012). Information processing capacity of dynamical systems. *Sci. Rep.* 2, 514. https://doi.org/10.1038/srep00514 [EX; further authors not checked]
- Demski, A., Garrabrant, S. (2019). Embedded Agency. arXiv:1902.09469 [EX]
- Fallenstein, B., Taylor, J., Christiano, P. F. (2015). Reflective Oracles: A Foundation for Game Theory in Artificial Intelligence. In: *Logic, Rationality, and Interaction* (LORI 2015), LNCS, 411–415. https://doi.org/10.1007/978-3-662-48561-3_34; extended version arXiv:1508.04145 [FT of the extended version]
- Fankhauser, J., Gonda, T., De les Coves, G. (2025). Epistemic horizons from deterministic laws: lessons from a nomic toy theory. *Synthese* 205(4), Art. 136. https://doi.org/10.1007/s11229-024-04852-0 [FT in part, arXiv 2406.17581v2]
- Friston, K. (2013). Life as we know it. *J. R. Soc. Interface* 10, 20130475. https://doi.org/10.1098/rsif.2013.0475 [LC]
- Friston, K. (2022). Very particular: Comment on "How particular is the physics of the free energy principle?". *Phys. Life Rev.* 41, 58–60. https://doi.org/10.1016/j.plrev.2022.05.002 [title only]
- Gonda, T., Fankhauser, J., De les Coves, G. (2026). The View from Within: What Can Embedded Observers (Not) Learn? arXiv:2608.25800, preprint [FT in part]
- Graziano, M. S. A., Webb, T. W. (2015). The attention schema theory: a mechanistic account of subjective awareness. *Front. Psychol.* 6, 500. https://doi.org/10.3389/fpsyg.2015.00500 [AB]
- Graziano, M. S. A. (2020). Consciousness and the attention schema: Why it has to be right. *Cogn. Neuropsychol.* 37(3–4), 224–233. https://doi.org/10.1080/02643294.2020.1761782 [AB]
- Hofstadter, D. R. (1979). *Gödel, Escher, Bach*; (2007). *I Am a Strange Loop* [MEM]
- Hohwy, J. (2016). The self-evidencing brain. *Noûs* 50(2), 259–285. https://doi.org/10.1111/nous.12062 [AB]
- James, R. G., Barnett, N., Crutchfield, J. P. (2016). Information flows? A critique of transfer entropies. *Phys. Rev. Lett.* 116(23), 238701. https://doi.org/10.1103/PhysRevLett.116.238701 [FT, arXiv 1512.06479v2]
- Kleene, S. C. (1938). On notation for ordinal numbers. *J. Symb. Log.* 3(4), 150–155. https://doi.org/10.2307/2267778 [NR; theorem and bibliographic data according to SEP "Recursive Functions"]
- Kolchinsky, A., Wolpert, D. H. (2018). Semantic information, autonomous agency and non-equilibrium statistical physics. *Interface Focus* 8, 20180041. https://doi.org/10.1098/rsfs.2018.0041 [FT in part, arXiv 1806.08053v3; bibliographic data from the LC]
- Krakauer, D., Bertschinger, N., Olbrich, E., Flack, J. C., Ay, N. (2020). The information theory of individuality. *Theory Biosci.* 139, 209–223. https://doi.org/10.1007/s12064-020-00313-7 [FT, arXiv 1412.2447v1; bibliographic data from the LC]
- Lizier, J. T., Prokopenko, M., Zomaya, A. Y. (2012). Local measures of information storage in complex distributed computation. *Inf. Sci.* 208, 39–54. https://doi.org/10.1016/j.ins.2012.04.016 [AB]
- Lizier, J. T., Prokopenko, M., Zomaya, A. Y. (2014). A framework for the local information dynamics of distributed computation in complex systems. In: *Guided Self-Organization: Inception*, Springer, 115–158. https://doi.org/10.1007/978-3-642-53734-9_5 [FT in part, arXiv 0811.2690v2]
- Lloyd, S. (2012). A Turing test for free will. *Phil. Trans. R. Soc. A* 370(1971), 3597–3610. https://doi.org/10.1098/rsta.2011.0331 [AB, EX]
- Löfgren, L. (1968). An axiomatic explanation of complete self-reproduction. *Bull. Math. Biophys.* 30(3), 415–425. https://doi.org/10.1007/BF02476604 [AB]
- Löfgren, L. (1990). On the partiality of self-reference. In: Heylighen, F., Rosseel, E., Demeyere, F. (eds.), *Self-Steering and Cognition in Complex Systems*, Gordon and Breach, 47–64 [AB; bibliographic data from the Lund portal]
- Löfgren, L. (1992). Complementarity in language: toward a general understanding. In: *Nature, Cognition and System II*, 113–153 [AB; bibliographic data from the Lund portal, editors not checked]
- MacKay, D. M. (1960). On the logical indeterminacy of a free choice. *Mind* 69(273), 31–40. https://doi.org/10.1093/mind/LXIX.273.31 [NR; content according to secondary sources]
- Mayner, W. G. P., Juel, B. E., Tononi, G. (2024). Intrinsic meaning, perception, and matching. arXiv:2412.21111v2, preprint (whether published since, not checked) [FT in part]
- Mediano, P. A. M., Shanahan, M. (2017). Balanced information storage and transfer in modular spiking neural networks. arXiv:1708.04392 [EX]
- Mediano, P. A. M., Rosas, F. E. et al. (2025). Toward a unified taxonomy of information dynamics via Integrated Information Decomposition. *PNAS* 122(39). https://doi.org/10.1073/pnas.2423297122 [AB]
- Metzinger, T. (2003). *Being No One: The Self-Model Theory of Subjectivity*. MIT Press. https://doi.org/10.7551/mitpress/1551.001.0001 [EX]
- Moore, E. F. (1956). Gedanken-experiments on sequential machines. In: *Automata Studies* (AM-34), 129–153. https://doi.org/10.1515/9781400882618-006 [NR]
- Mossio, M., Longo, G., Stewart, J. (2009). A computable expression of closure to efficient causation. *J. Theor. Biol.* 257(3), 489–498. https://doi.org/10.1016/j.jtbi.2008.12.012 [EX]
- Popper, K. R. (1950). Indeterminism in quantum physics and in classical physics. Part I: *Br. J. Philos. Sci.* 1(2), 117–133, https://doi.org/10.1093/bjps/I.2.117; Part II: 1(3), 173–195, https://doi.org/10.1093/bjps/I.3.173 [EX Part I]
- Prokopenko, M., Harré, M., Lizier, J., Boschetti, F., Peppas, P., Kauffman, S. (2019). Self-referential basis of undecidable dynamics: From the Liar paradox and the halting problem to the edge of chaos. *Phys. Life Rev.* 31, 134–156. https://doi.org/10.1016/j.plrev.2018.12.003 [AB]
- Richens, J., Abel, D., Bellot, A., Everitt, T. (2025). General agents contain world models. ICML 2025, PMLR 267; arXiv:2506.01622 [FT in part]
- Rosas, F. E., Mediano, P. A. M., Biehl, M., Chandaria, S., Polani, D. (2020). Causal blankets: Theory and algorithmic framework. In: *Active Inference* (IWAI 2020), CCIS, 187–198. https://doi.org/10.1007/978-3-030-64919-7_19 [FT, arXiv 2008.12568v2]
- Rosen, R. (1985). *Anticipatory Systems*. Pergamon. https://doi.org/10.1016/C2009-0-07769-1; 2nd ed. Springer 2012, https://doi.org/10.1007/978-1-4614-1269-4 [AB; definition according to Chrisley, "Some Foundational Issues Concerning Anticipatory Systems", Sussex manuscript, EX]
- Rummens, S., Cuypers, S. E. (2010). Determinism and the paradox of predictability. *Erkenntnis* 72(2), 233–249. https://doi.org/10.1007/s10670-009-9199-1 [EX]
- Sipper, M. (1998). Fifty years of research on self-replication: An overview. *Artif. Life* 4(3), 237–257. https://doi.org/10.1162/106454698568576 [EX, p. 240]
- Svozil, K. (1993). *Randomness & Undecidability in Physics*. World Scientific [title only]
- Svozil, K. (1994). Extrinsic-intrinsic concept and complementarity. In: *Inside Versus Outside*, Springer Series in Synergetics, 273–288. https://doi.org/10.1007/978-3-642-48647-0_15 [EX; editors not given in the record]
- Svozil, K. (2016). Reflexive measurements, self-inspection and self-representation. arXiv:1606.06938 (journal version not checked) [FT]
- Svozil, K. (2018). *Physical (A)Causality*. Springer. https://doi.org/10.1007/978-3-319-70815-7 [EX, beginning of Ch. 4]
- Szangolies, J. (2018). Epistemic horizons and the foundations of quantum mechanics. *Found. Phys.* 48(12), 1669–1697. https://doi.org/10.1007/s10701-018-0221-9 [FT in part, arXiv 1805.10668v2]
- Thobani, I. (2024). A triviality worry for the internal model principle. *Synthese* 204(1). https://doi.org/10.1007/s11229-024-04693-x [EX, philsci version]
- Virgo, N., Biehl, M., Baltieri, M., Capucci, M. (2025). A "good regulator theorem" for embodied agents. In: *ALIFE 2025*, MIT Press. https://doi.org/10.1162/isal.a.874 [FT, arXiv 2508.06326v2]
- von Neumann, J. (1966). *Theory of Self-Reproducing Automata*, ed. A. W. Burks. University of Illinois Press [EX, pp. 289 f.]
- Williams, P. L., Beer, R. D. (2010). Nonnegative decomposition of multivariate information. arXiv:1004.2515 [FT]
- Wilterson, A. I., Graziano, M. S. A. (2021). The attention schema theory in a neural network agent: Controlling visuospatial attention using a descriptive model of attention. *PNAS* 118(33), e2102421118. https://doi.org/10.1073/pnas.2102421118 [AB]
- Wolpert, D. H. (2008). Physical limits of inference. *Physica D* 237(9), 1257–1281. https://doi.org/10.1016/j.physd.2008.03.040 [FT in part, arXiv 0708.1362v2]
- Wolpert, D. H. (2017). Constraints on physical reality arising from a formalization of knowledge. arXiv:1711.03499 [AB, EX]
- Yanofsky, N. S. (2003). A universal approach to self-referential paradoxes, incompleteness and fixed points. *Bull. Symb. Log.* 9, 362–386. https://doi.org/10.2178/bsl/1058448677 [NR; content according to Svozil 2016]
- arXiv:1712.09715, "Entropy balance and information processing in bipartite and non-bipartite composite systems" [EX; authors not checked]

**Cited only via other sources, not checked by me:** Ay, N., Löhr, W. (2015), The Umwelt of an embodied agent: a measure-theoretic definition, *Theory Biosci.* 134(3–4), 105–116 (according to the reference list of Rosas et al. 2020); Binder 2008, *Nature* 455, 884–885, and Wolpert 2001, *Phys. Rev. E* 65, 016128 (according to Wolpert's reference lists); Feldman 2003, A catalog of Boolean concepts, *J. Math. Psychol.* 47(1), 75–89 (according to Mayner et al.); Francis and Wonham 1976, *Automatica* 12(5), 457–465 (according to Virgo et al.); Lawvere 1969, LNM 92, 134–145 (according to Svozil 2016); Lizier, Prokopenko, Zomaya 2008, The information dynamics of phase transitions in random Boolean networks, Proc. ALife XI, MIT Press, 374–381 (according to the reference list of Boedecker et al. 2012); MacKay 1967 and 1971 (according to secondary sources); Rosen 1991, *Life Itself* [MEM].

---

## Coverage

**Tools:** alphaXiv (search, full texts and targeted queries in Wolpert 2008, Krakauer et al., Rosas et al. 2020 and Mayner et al.), Parallel Search (search and fetch, plus Crossref API queries via the fetch) and Consensus (several searches). Parallel reported "Too Many Requests" twice, Consensus a rate limit twice; the requests were repeated after a wait or replaced by Crossref queries. Firecrawl, Scite and other web tools were not used. At the end, all titles, authors and page numbers with a DOI were checked against Crossref in one batch; data that could not be confirmed in this way have been removed or marked. Verbatim quotations appear only where the wording was checked in an opened source.

**Not read:** MacKay 1960 in the original; Popper's Part II; Kleene 1938 in the original; von Neumann beyond Burks' pp. 289 f.; Rosen's books beyond the publisher's page and the preface; Moore 1956; Lawvere 1969; Yanofsky 2003; Friston's original papers; Hofstadter (not opened at all); Francis and Wonham; Wolpert 2001; Binder 2008; Lizier et al. 2008; Ay and Löhr 2015; Svozil 1993 and 1997; Dalla Chiara 1977.

**Abstracts only:** Aerts 2005, Breuer 1996, Lloyd 2012 (plus an excerpt), Prokopenko et al. 2019, Löfgren (all three, plus excerpts of later texts), Chu and Ho 2006, Cárdenas et al. 2010, Hohwy 2016, Bruineberg et al. 2022, Graziano (all three), Chang et al. 2020, Mediano et al. 2025, Boedecker et al. 2012, Lizier et al. 2012.

**Found, not checked:** a Zenodo entry without peer review (Kriger 2026) from a Consensus search; Friston's reply to Aguilera et al. (2022).

**Not peer-reviewed:** Baltieri et al. 2026 and Gonda et al. 2026 (preprints); Mayner et al. 2024 (status not checked); Demski and Garrabrant 2019 (survey).

**Distinction from the LC:** Krakauer et al., Bertschinger et al., Kolchinsky and Wolpert, IIT 4.0, Chang et al. and Friston 2013 were not verified anew but only read with regard to clause 4; for this, Krakauer et al. and Kolchinsky and Wolpert were read anew in the text.
