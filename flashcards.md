
## What is the first step to add a flashcard in FlashcardIt?
Use `create_flashcard` or `create_flashcards_bulk`. This adds the card to the **PENDING** list (staging area).

*Deck: FlashcardIt Manual | Added: 2026-02-03 23:12:50*
---

## How do you review cards before sending them to Anki?
Run `list_pending_cards()` to see all cards currently in the staging area.

*Deck: FlashcardIt Manual | Added: 2026-02-03 23:12:50*
---

## How do you save pending cards to Anki?
Run `commit_flashcards()`. This moves them from pending to Anki and the backup file.

*Deck: FlashcardIt Manual | Added: 2026-02-03 23:12:51*
---

## How do you sync Anki and Git?
Run `sync_anki_and_backup()` to sync Anki with AnkiWeb and push `flashcards.md` to GitHub.

*Deck: FlashcardIt Manual | Added: 2026-02-03 23:12:51*
---

## How do you edit a card that hasn't been committed yet?
Use `edit_pending_card(index=..., ...)` providing the index seen in `list_pending_cards()`.

*Deck: FlashcardIt Manual | Added: 2026-02-03 23:12:51*
---

## How do you remove a card from the staging area?
Use `remove_pending_card(index=...)`.

*Deck: FlashcardIt Manual | Added: 2026-02-03 23:12:51*
---

## What is an Autoencoder?
A type of artificial neural network used to learn efficient data codings in an unsupervised manner. It aims to learn a representation (encoding) for a set of data, typically for dimensionality reduction.

*Deck: AutoEncodeTest | Added: 2026-02-03 23:12:51*
---

## What are the two main components of an Autoencoder architecture?
It consists of two main parts:\n1. **Encoder**: Compresses the input into a latent-space representation.\n2. **Decoder**: Reconstructs the input from the latent representation.

*Deck: AutoEncodeTest | Added: 2026-02-03 23:12:51*
---

## What is the Latent Space (or Bottleneck) in an Autoencoder?
The compressed representation of the input data located at the bottleneck of the network. The autoencoder is forced to learn the most important features of the data to reconstruct it from this compressed state.

*Deck: AutoEncodeTest | Added: 2026-02-03 23:12:51*
---

## What is the primary loss function used to train a standard Autoencoder?
**Reconstruction Loss**. It measures the difference between the original input and the reconstructed output (e.g., using Mean Squared Error). The network minimizes this loss during training.

*Deck: AutoEncodeTest | Added: 2026-02-03 23:12:51*
---

## Name 3 common applications of Autoencoders.
1. Denoising (removing noise from images/audio)\n2. Dimensionality Reduction (similar to PCA)\n3. Anomaly Detection\n4. Generative Models (Variational Autoencoders)

*Deck: AutoEncodeTest | Added: 2026-02-03 23:12:51*
---

## Is this card committed automatically?
This card should stay in pending until committed.

*Deck: VerificationDeck | Added: 2026-02-03 23:15:32*
---

## What is an Autoencoder?
A type of artificial neural network used to learn efficient data codings in an unsupervised manner. It aims to learn a representation (encoding) for a set of data, typically for dimensionality reduction.

*Deck: AutoEncodeTest | Added: 2026-02-03 23:18:49*
---

## What are the two main components of an Autoencoder architecture?
It consists of two main parts:\n1. **Encoder**: Compresses the input into a latent-space representation.\n2. **Decoder**: Reconstructs the input from the latent representation.

*Deck: AutoEncodeTest | Added: 2026-02-03 23:18:49*
---

## What is the Latent Space (or Bottleneck) in an Autoencoder?
The compressed representation of the input data located at the bottleneck of the network. The autoencoder is forced to learn the most important features of the data to reconstruct it from this compressed state.

*Deck: AutoEncodeTest | Added: 2026-02-03 23:18:50*
---

## What is the primary loss function used to train a standard Autoencoder?
**Reconstruction Loss**. It measures the difference between the original input and the reconstructed output (e.g., using Mean Squared Error). The network minimizes this loss during training.

*Deck: AutoEncodeTest | Added: 2026-02-03 23:18:50*
---

## Name 3 common applications of Autoencoders.
1. Denoising (removing noise from images/audio)\n2. Dimensionality Reduction (similar to PCA)\n3. Anomaly Detection\n4. Generative Models (Variational Autoencoders)

*Deck: AutoEncodeTest | Added: 2026-02-03 23:18:50*
---

## What are the 3 axioms of a metric space?
1. Non-negativity / Identity of Indiscernibles
2. Symmetry
3. Triangle Inequality

*Deck: machine learning | Added: 2026-02-03 23:27:08*
---

## Metric Space Axiom: Non-negativity
d(x, y) >= 0 for all x, y

*Deck: machine learning | Added: 2026-02-03 23:27:08*
---

## Metric Space Axiom: Identity of Indiscernibles
d(x, y) = 0 iff x = y

*Deck: machine learning | Added: 2026-02-03 23:27:08*
---

## Metric Space Axiom: Symmetry
d(x, y) = d(y, x)

*Deck: machine learning | Added: 2026-02-03 23:27:08*
---

## Metric Space Axiom: Triangle Inequality
d(x, z) <= d(x, y) + d(y, z)

*Deck: machine learning | Added: 2026-02-03 23:27:08*
---
