import torch
import torch.nn as nn

# def stoi(ls):
#     return {val:i for i, val in enumerate(ls)}
#
# def itos(ls):
#     return {i:val for i, val in enumerate(ls)}
#

def encode():
    pass

def main():
    with open("input.txt", "r", encoding="utf-8") as f:
        data = f.read()

    vocab = set(sorted(data))
    vocab = "".join([q for q in sorted(list(vocab))])

    stoi = lambda ls: {val:i for i, val in enumerate(ls)}
    itos = lambda ls: {i:val for i, val in enumerate(ls)}

    to_id = stoi(list(vocab))
    to_tok = itos(list(vocab))

    print(to_id)
    print(to_tok)

    


if __name__ == "__main__":
    main()
