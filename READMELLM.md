Imagine we give LLM a sentence

    I love learning AI

A computer model/ LLM model does not understand sentence as human beings

and Neural network operates on numerical values and also machine understands 0 and 1

so we need to convert given english to numerical values and this is called **Tokenization**

### What is tokenization?

Definition: Tokenization is the process of breaking text into smaller units called tokens.

A token can be:

- A complete word.
- Part of a word.
- A punctuation mark.
- Sometimes a space-related or special symbol.

Vocabulary is simply a dictionary containing token as key and a token id as value

How is the vocabulary created?
Typically, the process looks like this:

1. Collect text data: Gather large amounts of text from different sources.
2. Analyze text patterns: Identify frequently occurring words and character sequences.
3. Build subword tokens: Use a tokenization algorithm such as BPE (Byte Pair Encoding) to create useful token units.
4. Assign token IDs: Give each vocabulary token a unique integer.
5. Save the tokenizer: Store the vocabulary and tokenization rules so the same tokenizer can be used during training and inference.

## **Week 5 – Lesson 3: Positional Encoding**

We already understand:

- Tokenization converts text into tokens.
- Token IDs identify tokens.
- Embedding lookup converts token IDs into vectors.

Now we need to solve another problem.

### **1. Why do we need positional information?**

Consider these two sentences:

**Sentence A:** The dog chased the cat.

**Sentence B:** The cat chased the dog.

Both sentences contain the same words, but their meanings are different because the word order changes.

The Transformer needs to understand not only _which tokens_ are present, but also _where each token appears_.

### **2. What is positional encoding?**

**Definition:** Positional encoding is information added to token embeddings to help a Transformer understand the position and order of tokens in a sequence.

For example:

**Input sentence**\
`I love AI`

**I**

Position 0

**love**

Position 1

**AI**

Position 2

**Token embedding + Position information**

**Position-aware representations**

### **3. How is it applied?**

In the original Transformer architecture, positional encoding is added to token embeddings.

\\[ \text{Input Representation} = \text{Token Embedding} + \text{Positional Encoding} \\]

This gives the model information about token position.

The positional encoding is a numerical vector with the same dimension as the token embedding.

For example:

- Token embedding: `[0.2, 0.5, 0.1]`
- Positional encoding: `[0.1, 0.2, 0.3]`

Result:

\\[ [0.3,\ 0.7,\ 0.4] \\]

These are illustrative values.

### **4. Why is this important?**

Without positional information, the Transformer would have difficulty distinguishing sequences that contain the same tokens in different orders.

**Important:** Not all modern Transformers use the original additive positional encoding. Some use alternatives such as Rotary Position Embeddings (RoPE). We will keep those details for later.

### Attention Mechanism

Before attention, remember one thing:

A token's meaning can depend on the other words around it.

For example:

1. “I deposited money in the bank.”
2. “I sat near the river bank.”

   The word bank is the same, but its meaning is different because of the surrounding words.

Why do we need attention?

Attention allows the Transformer to look at other tokens and identify which ones are important for understanding the current token.

In simple terms:

Attention = deciding which other words are important when understanding a particular word.

Imagine the sentence:

“I deposited money in the bank.”

When the Transformer processes “bank”, attention helps it identify relevant words:

- “deposited” — highly relevant.
- “money” — highly relevant.
- “I” — less relevant.

The model calculates how much attention each word should receive.

These values are called attention weights.
