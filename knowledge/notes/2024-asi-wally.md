# Wally: Batched Private Nearest Neighbor Search at Scale

- **Authors, year, venue:** Hilal Asi, Fabian Boemer, Nicholas Genise, Muhammad Haris Mughees, Tabitha Ogilvie, Rehan Rishi, Kunal Talwar, Karl Tarbe, Akshay Wadia, Ruiyu Zhu, Marco Zuliani (Apple). arXiv 2024; v7 dated 2026-07-10.
- **Link:** https://arxiv.org/abs/2406.06761
- **Version and date read:** via ar5iv. **First 100,000 of about 120,000 characters; the extraction stopped in §IV-A**, so the protocol, security proof and evaluation were not read. The abstract was read separately on the arXiv page. Read 2026-12-13 through a web reader that returns extracted text and answers questions about it, not by opening the PDF. The reader stops at 100,000 characters. Numbers and section references come from that extraction and should be checked against the PDF before anything is built on them.
- **Relevant to:** how homomorphic encryption and differential privacy combine; Phase 5 (Marketplace) thinking about many Queriers.

## In one paragraph

A private search system. A client's query is hidden by homomorphic encryption; which part of the database the client touches is hidden by differential privacy, by mixing real queries from many clients with fake ones. The point for us is the division of labour: encryption hides content, noise hides pattern.

## Claims

- Homomorphic encryption (BFV) hides the query content: the client encrypts its query, the server computes similarity scores under encryption (§II-A, §III-A). *Asserted (design).*
- Differential privacy hides which database clusters a client probes: clients add fake queries and send at random times. Fake queries "do not affect the accuracy or correctness" (§IV-A). *Asserted.*
- Trust assumptions (§II-B): an anonymising network of at least two hops with at least one honest; semi-honest server; many honest clients (100,000 to 500,000 per epoch in the experiments). *Asserted.*
- Against the fully oblivious system Tiptoe: 7x to 29x higher throughput and 6.7x to 31x less communication on a 3.2-million-entry database (abstract, Table I). *Measured.*
- Releases an open-source BFV library in Swift (abstract).

## Key definitions and equations

BFV parameters reported in the text read: ring degree 4096, 83-bit modulus, plaintext modulus 40961.

## Depends on

[BFV](../graph/papers.yaml); differential privacy; PIR.

## Leaves open

- **The text read does not say Wally is deployed in a product.** Apple's separate announcement of [Swift Homomorphic Encryption](../graph/papers.yaml) names Live Caller ID Lookup in iOS 18 as a deployed use of BFV; whether that feature uses Wally itself is not something we have read.
- Privacy is differential, which is weaker than full obliviousness, and depends on enough honest users being online.

## Checked ourselves

Nothing yet.

## Glossary mapping

"Client" is our **Querier**; "server" our **Host**.
