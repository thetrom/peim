# POSEIDON: Privacy-Preserving Federated Neural Network Learning

- **Authors, year, venue:** Sinem Sav, Apostolos Pyrgelis, Juan R. Troncoso-Pastoriza, David Froelicher, Jean-Philippe Bossuat, Joao Sa Sousa, Jean-Pierre Hubaux (EPFL). arXiv 2020, v3 2021. The page read lists no venue.
- **Link:** https://arxiv.org/abs/2009.00349
- **Version and date read:** v3, via ar5iv. **First 100,000 of about 120,000 characters; the extraction stopped in §IV-D**, so the cryptographic details (§V), the full evaluation and the limitations were not read. Read 2026-12-13 through a web reader that returns extracted text and answers questions about it, not by opening the PDF. The reader stops at 100,000 characters. Numbers and section references come from that extraction and should be checked against the PDF before anything is built on them.
- **Relevant to:** Phase 4 (Private Training), Phase 3 (Private Model), the North Star.

## In one paragraph

Several data owners train one neural network together. Everything that moves between them, including the model itself, stays encrypted under a key that no single party holds. At the end a Querier can get predictions without seeing the weights, and the parties never see the Querier's data. It is the closest published system to the project's Full Private Lifecycle, with one large difference: it needs all the parties online and cooperating.

## Claims

- Hidden: each party's local data, the intermediate model updates, the final model, the Querier's data and result (§IV-A). *Proved under the stated model (proofs not read).*
- Adversary: passive, and up to N-1 of the N parties may collude (§IV-A). Attacks through the predictions themselves, such as membership inference, are "out-of-the-scope". *Asserted.*
- Scheme: the multiparty variant of CKKS from Mouchet et al.; one shared public key, the secret key split among the parties, all of whom are needed to decrypt (§III-C). *Asserted.*
- Bootstrapping is done collectively ("DBootstrap") by the parties (§III-C, §IV-C). *Asserted.*
- Activations (sigmoid, softmax, ReLU) are replaced by approximations (§IV-C; details in §V-B, not read).
- At inference the model stays encrypted under the collective key, and the result is key-switched to the Querier's public key (§IV-C).
- Timings, from §I. *Measured.* 2-layer network, 23 features, 30,000 samples, 10 parties: 8.7 minutes. 3-layer network on MNIST, 10 parties: 1.4 hours. A convolutional network on CIFAR-10 with 50 parties: 175 hours. Accuracy "on par with" non-private training.

## Key definitions and equations

Not transcribed.

## Depends on

[Mouchet et al., multiparty HE](../graph/papers.yaml) (abstract); [CKKS](2017-cheon-ckks.md); federated learning (McMahan et al.).

## Leaves open

- The distributed bootstrap is interactive: the parties must be online. This is what separates it from the North Star's "publish it anywhere and go away".
- Passive adversaries only.
- Model extraction through predictions is out of its scope, as it is for every system in this area.

## Checked ourselves

Nothing yet.

## Glossary mapping

"Querier" is used by the paper in the same sense as ours. The "data owners" are our **Model Owner**, split across several parties.
