#!/usr/bin/env python3
"""Substitution Station — real mini-challenge (substitution-station)."""
import base64, hashlib, json, os, struct, sys, zlib, wave, io, math, random, re, textwrap
sys.path.insert(0, "/challenge/_shared")
from fetch_material import fetch_material

CHALLENGE_KEY = os.environ.get("CHALLENGE_KEY", 'freq-analysis')


def mono_encrypt(text, mapping):
    table = str.maketrans(
        "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz",
        mapping + mapping.lower(),
    )
    return text.translate(table)

def main():
    mat = fetch_material()
    with open("/challenge/flag.enc", "w") as fh:
        fh.write(mat.get("delivery_blob", ""))
    alphabet = "QWERTYUIOPASDFGHJKLZXCVBNM"
    paragraph = (
        "THE CHALLENGE KEY IS "
        + (CHALLENGE_KEY or "")
        + ". FREQUENCY ANALYSIS CRACKS MONOALPHABETIC SUBSTITUTION CIPHERS "
        "WHEN ENOUGH CIPHERTEXT IS AVAILABLE FOR STATISTICAL COMPARISON."
    )
    cipher = mono_encrypt(paragraph, alphabet)
    with open("/challenge/cipher.txt", "w") as fh:
        fh.write(cipher + "\n")
    print("Substitution station — frequency analysis on cipher.txt.")


if __name__ == "__main__":
    main()
