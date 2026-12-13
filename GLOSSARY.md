# PEIM

A learning-first exploration of running machine-learning models on encrypted data, so that whoever hosts the computation learns nothing about what was asked or answered.

## Language

### Parties

**Querier**:
The party who asks a question of a model and is the only one able to read the answer.
_Avoid_: Client, user

**Host**:
The party whose machine runs the model's computation.
_Avoid_: Server, provider

**Model Owner**:
The party who trained a model and controls who may query it. May or may not be the same party as the **Host**.

**Honest-but-Curious Host**:
A **Host** that runs the computation correctly but would read anything it can see. This is the adversary assumed until stated otherwise.
_Avoid_: Semi-honest server, passive adversary

### Models

**Decision Model**:
A model that takes a **State** and one or more **Questions** and returns a typed **Decision** in a single pass, never free text.
_Avoid_: Generative model, chatbot, classifier

**State**:
The unstructured content a **Question** is asked about, such as the text of an email.
_Avoid_: Context, prompt, input

**Question**:
A predefined, typed thing to decide about a **State**, such as a yes/no or a choice from a fixed list.

**Decision**:
The typed answer to a **Question**, with a probability attached.
_Avoid_: Response, completion, output

### Privacy tiers

**Encrypted Decision Inference**:
A **Querier** obtains a **Decision** from a **Decision Model** whose weights are in the clear, while the **Host** sees neither the **State**, the **Question**'s answer, nor anything derived from them.

**Private Model**:
A model whose weights are hidden from the **Host** and from every **Querier**.

**Private Training**:
Training in which the party doing the training never sees the training data in the clear.

**Full Private Lifecycle**:
**Private Training**, a **Private Model** and **Encrypted Decision Inference** combined, so that data, weights, queries and answers are never exposed. The project's long-range goal.

**Model Extraction**:
Reconstructing a model, or the data it was trained on, by asking it many questions and studying the answers. Encrypting weights does not prevent it.
_Avoid_: Distillation risk

### Learning

**Teacher**:
The field-wide expert Hector consults in a dedicated conversation, grounded in the **Knowledge Base** and bound by the Teacher charter.
_Avoid_: Advisor, tutor, SME

**Knowledge Base**:
The cited notes on published work, kept in the repository, that ground the **Teacher** and every technical decision.
_Avoid_: Corpus, index

**Syllabus**:
The diagram-level map of the whole field and its reading list, ending in the **Capstone**.
_Avoid_: Map of the territory

**Rung**:
One step of a phase, worked by seeing a finished example run, taking it apart, then rebuilding it.
_Avoid_: Milestone, stage

**Capstone**:
The final **Rung** of Phase 1: a small **Decision Model** performing **Encrypted Decision Inference** with the **Question** itself encrypted.
