# AI Project: AgroInsight Crop Advisory System

Group members: [Fill names and IDs .] leaves 4 place holder
Submission deadline: April 16, 2025

## 1) Project Title

AgroInsight Crop Advisory System

## 2) Functional Requirements

1. The system shall store crop, symptom, environment, and action facts in a knowledge base.
2. The system shall apply rule-based inference to derive diagnoses and recommended actions.
3. The system shall support forward chaining to compute all implied facts.
4. The system shall support backward chaining to answer specific queries.
5. The system shall provide explanations that show which rules produced conclusions.
6. The system shall allow users to add new facts at runtime.
7. The system shall load and save the knowledge base in a human-readable format.

## 3) Knowledge Base (Guideline-Style Summary)

**Domain:** Agriculture (crop health diagnosis and basic irrigation advice)

**Entities:** crops (maize, tomato), symptoms, pests, environment conditions, actions

**Predicates:**

- `crop(c)`
- `symptom(c, s)`
- `pest_seen(p)`
- `humidity(level)`
- `soil_moisture(level)`
- `temperature(level)`
- `diagnosis(c, issue)`
- `action(a)`

**Sample rules:**

- If a crop has yellow leaves and stunted growth, then diagnose nitrogen deficiency.
- If tomato has leaf spots and humidity is high, then diagnose early blight.
- If leaf curl is observed and aphids are seen, then diagnose aphid infestation.
- If soil moisture is low, then irrigation is needed.
- If irrigation is needed and temperature is high, irrigate in the morning.

**Implementation files:**

- Knowledge base data: [data/knowledge_base.json](data/knowledge_base.json)
- Inference engine: [src/kb_engine.py](src/kb_engine.py)
- Command-line interface: [src/cli.py](src/cli.py)

---

# Part A

## A1) Four Categories of AI

1. **Acting humanly:** Systems that behave like humans, such as conversational agents.
2. **Thinking humanly:** Systems that model human cognitive processes.
3. **Thinking rationally:** Systems that reason logically to reach correct conclusions.
4. **Acting rationally:** Systems that choose actions that maximize goal achievement.

## A2) Knowledge Based System (KBS)

A knowledge based system stores domain knowledge explicitly and uses an inference engine to derive conclusions.

**Components:**

- Knowledge base (facts, rules, and relationships)
- Inference engine (reasoning mechanism)
- Explanation facility (justifies conclusions)
- User interface (interaction)
- Knowledge acquisition module (captures domain knowledge)

**Predicate logic in knowledge representation:**
Predicate logic expresses relations among objects and supports variables and quantifiers. This allows more expressive and reusable rules than propositional logic, enabling generalized reasoning across many objects.

**Meta-knowledge:**
Knowledge about the knowledge itself, such as confidence, source, relevance, or how and when to apply rules. It guides reasoning and explanation.

## A3) FOL Example and Difference from Propositional Logic

**FOL example:**
If all crops that show yellow leaves and stunted growth have nitrogen deficiency:
$$\forall c\; (symptom(c, yellow\_leaves) \land symptom(c, stunted\_growth) \rightarrow diagnosis(c, nitrogen\_deficiency))$$

**Difference:**

- **Propositional logic** uses whole statements (e.g., "Maize has yellow leaves") without internal structure.
- **First-order logic (FOL)** uses predicates, variables, and quantifiers to express relationships and general rules.

## A4) Forward vs Backward Chaining

- **Forward chaining:** data-driven. Start from facts and apply rules to derive new facts until no more conclusions can be made.
- **Backward chaining:** goal-driven. Start from a query and work backward to see if existing facts and rules can prove it.

**Example:**
Forward chaining: with facts `symptom(maize,yellow_leaves)` and `symptom(maize,stunted_growth)`, infer `diagnosis(maize,nitrogen_deficiency)`.
Backward chaining: to prove `diagnosis(maize,nitrogen_deficiency)`, check if the required symptoms are present.

## A5) Inference in Bayesian Networks

Inference in Bayesian Networks is achieved by combining conditional probability tables (CPTs) and the network structure to compute posterior probabilities of target nodes given evidence. Algorithms include variable elimination and belief propagation, which update beliefs by applying Bayes' rule and marginalization.

---

# Part B

## B1) Knowledge Based Agents and Knowledge Representation Issues

**Knowledge based agents** maintain an internal knowledge base and use inference to choose actions.

**Issues in knowledge representation:**

- Expressiveness vs. efficiency trade-offs
- Handling uncertainty and incomplete knowledge
- Consistency and conflict resolution
- Scalability of reasoning
- Knowledge acquisition bottlenecks

**Structured representation:**
Structured forms (frames, semantic networks, ontologies) organize knowledge in explicit schemas, making inheritance and reasoning efficient. For example, a frame for `Crop` can store attributes such as `water_need`, `pest_risk`, and allow specialized frames like `Maize` to inherit from it.

## B2) Representing Facts in Propositional and Predicate Logic

- **Propositional:** `P = "Maize has yellow leaves"` (a single atomic statement)
- **Predicate logic:** `symptom(maize, yellow_leaves)` (captures the relationship between the crop and symptom)

## B3) Inference and Rules of Inference

**Inference** is the process of deriving new conclusions from known facts and rules.

**Rules of inference (examples):**

- Modus Ponens: from $P$ and $P \rightarrow Q$, infer $Q$
- Modus Tollens: from $\neg Q$ and $P \rightarrow Q$, infer $\neg P$
- Universal Instantiation: from $\forall x\; P(x)$, infer $P(a)$

**Inference engine in frame-based systems:**
The engine uses inheritance and slot-filling. If a frame lacks a value, it searches parent frames. It may also apply procedural attachments (if-then methods) to compute or infer slot values.

## B4) Fuzzy Logic Meaning and Usage

Fuzzy logic represents truth values on a continuum between 0 and 1. It is used when boundaries are imprecise, such as "soil moisture is low" or "temperature is high". In control systems, fuzzy rules map inputs to actions smoothly.

## B5) Bayesian Networks Example

A crop disease network can include nodes for `Humidity`, `LeafSpots`, and `EarlyBlight`. Given evidence of high humidity and leaf spots, the network computes the probability of early blight using CPTs. This allows probabilistic diagnosis under uncertainty.

---

# Part C

## C1) Expert Systems

**Expert systems** are AI programs that emulate the decision-making ability of a human expert.

**Characteristic features:**

- Domain-specific knowledge
- Rule-based reasoning
- Explanation facility
- Separation of knowledge and control

**Need for expert system tools:**
They provide knowledge engineering tools (rule editors, inference engines, explanation modules) that speed development and maintenance.

**Programming languages used:**
Commonly Lisp, Prolog, Python, and rule-based shells.

**Expert system shell:**
A reusable environment containing the inference engine and tools, where domain knowledge is added without rewriting the core system.

## C2) Knowledge Representations Supported by Expert System Tools

- Production rules
- Frames
- Semantic networks
- Logic-based representations
- Hybrid forms that mix rules with frames

## C3) Expert System Problem (Agriculture)

**Problem:** Diagnose maize nutrient deficiency and suggest actions.

**Knowledge representation:**
Rules map symptom combinations to diagnoses and actions.

**Knowledge acquisition:**
Collect symptom-diagnosis mappings from agronomists and field guides.

**Explanation:**
Provide the rule path used to reach a diagnosis (see forward-chaining explanations in the CLI output).

**Promising domain:**
Agriculture, because expert knowledge can be encoded and reused where specialists are scarce.

## C4) Heuristics Example

A heuristic is a rule of thumb that speeds decision-making. Example: "If leaf spots appear after extended humidity, suspect fungal disease first." It is not guaranteed correct but often useful.

## C5) XOON and DART

**XOON:** A knowledge representation and reasoning approach aimed at object-oriented networks (frames + rules). It classifies entities with inheritance and supports rule-based reasoning over those entities. Applications include diagnostics and configuration systems.

**DART (Dynamic Analysis and Replanning Tool):** A scheduling and planning system used for resource allocation. It combines heuristics and optimization to build feasible schedules. Applications include logistics and large-scale planning.

---

# How to Run the Knowledge Base Demo

1. Add your own facts and query the system:
   - Forward chaining example:
     ```bash
     python -m src.cli --forward --add "symptom(maize,yellow_leaves)" --add "symptom(maize,stunted_growth)" --add "crop(maize)"
     ```
   - Backward chaining example:
     ```bash
     python -m src.cli --backward --query "diagnosis(maize,?issue)" --add "symptom(maize,yellow_leaves)" --add "symptom(maize,stunted_growth)" --add "crop(maize)"
     ```
2. See the default knowledge base in [data/knowledge_base.json](data/knowledge_base.json).

---

# References

1. Russell, S., & Norvig, P. (2021). _Artificial Intelligence: A Modern Approach_ (4th ed.). Pearson.
2. Jackson, P. (1998). _Introduction to Expert Systems_ (3rd ed.). Addison-Wesley.
3. Pearl, J. (1988). _Probabilistic Reasoning in Intelligent Systems_. Morgan Kaufmann.
# AgroInsight-Crop-Advisory-System
