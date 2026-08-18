# Substitution Station (`substitution-station`)

**Category:** cryptography · **Difficulty:** easy · **Points:** 150

A monoalphabetic substitution hides the key; frequency analysis cracks it.

## Run it

```bash
docker build -t sparflag/substitution-station .
# `deca-ai start substitution-station` (or the web UI) prints the docker run line with your
# SPARFLAG_SERVER + SPARFLAG_INSTANCE_TOKEN
```

## Recover the flag

The delivery blob is XOR-encrypted then base64-encoded. Discover the challenge key, then invert XOR+base64.

The plaintext flag is never written to disk or served — only the encoded delivery blob
is. When you have it:

```bash
deca-ai submit substitution-station 'sparflag{...}'
```

## Hints

- Letter frequencies survive substitution.
- Map common letters and refine with common words.
