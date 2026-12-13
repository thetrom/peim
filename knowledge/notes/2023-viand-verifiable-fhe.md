# Verifiable Fully Homomorphic Encryption

- **Authors, year, venue:** Alexander Viand, Christian Knabenhans, Anwar Hithnawi. arXiv preprint, 2023.
- **Link:** https://arxiv.org/abs/2301.07041
- **Version and date read:** via ar5iv. **First 100,000 of about 121,000 characters; the extraction stopped in §4.5**, so the performance results (§5) and conclusions were not read. Read 2026-12-13 through a web reader that returns extracted text and answers questions about it, not by opening the PDF. The reader stops at 100,000 characters. Numbers and section references come from that extraction and should be checked against the PDF before anything is built on them.
- **Relevant to:** the side branch "Verifiable computation"; any question about dropping the word "honest" from Honest-but-Curious Host.

## In one paragraph

FHE hides data from the Host but gives no guarantee that the Host computed what it was asked to. This paper shows that this is not only a correctness problem: a cheating Host can use the Querier's reactions to recover the secret key. It sorts the known fixes into families, breaks some of them, and defines what a properly secure "verifiable FHE" must provide.

## Claims

- FHE ciphertexts are malleable, so a Host can deviate from the requested computation; and a malicious Host can craft ciphertexts whose decryption (or failure to decrypt) leaks the key, using the client's reaction as an oracle (§1, §3.3, §3.4). *Demonstrated by attacks on prior schemes.*
- Families of approach (§3.1). *Asserted (taxonomy).*
  - Message-authentication based, in three orderings (encrypt-and-MAC, encrypt-then-MAC, MAC-then-encrypt). Some are limited to quadratic or bounded-depth circuits.
  - Zero-knowledge or SNARK based: prove the homomorphic computation itself. Generic ring-native proofs could not yet handle ciphertext maintenance.
  - TEE attestation: run the FHE evaluation inside an enclave. Adds trust in the hardware vendor.
- Defines maliciously secure verifiable FHE as five algorithms (KGen, Enc, Eval, Verify, Dec), extending IND-CCA1, with verification by the secret-key holder (§4.1, Definitions 4.1 to 4.5). *Proved for their constructions (proofs not read).*
- "Verifiable FHE can be practical", but proof systems tailored to FHE are needed (§1). *Asserted in the introduction; the supporting numbers were not read.*

## Key definitions and equations

Not transcribed.

## Depends on

Earlier integrity schemes (Fiore et al., Gennaro and Wichs, Catalano and Fiore, Chatel et al., Ganesh et al., Natarajan et al.). In the graph: [Fiore et al. 2020, CHEX-MIX](../graph/papers.yaml).

## Leaves open

- Circuit privacy is not supported by current integrity notions. For us that means "prove the right model ran" and "hide the weights from the Querier" do not yet combine cleanly.
- Later work in the graph proves a whole TFHE bootstrap (Thibault and Walter) and uses lattice-based proofs (Atapoor et al.); both abstract only.

## Checked ourselves

Nothing yet.

## Glossary mapping

"Server" is our **Host**; "client" our **Querier**. "Semi-honest" is our **Honest-but-Curious**.
