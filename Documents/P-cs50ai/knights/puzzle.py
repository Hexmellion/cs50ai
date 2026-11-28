
from logic import *

AKnight = Symbol("A is a Knight")
AKnave = Symbol("A is a Knave")

BKnight = Symbol("B is a Knight")
BKnave = Symbol("B is a Knave")

CKnight = Symbol("C is a Knight")
CKnave = Symbol("C is a Knave")

#one or the other
A = And(Or(AKnight, AKnave), Not(And(AKnight, AKnave)))
B = And(Or(BKnight, BKnave), Not(And(BKnight, BKnave)))
C = And(Or(CKnight, CKnave), Not(And(CKnight, CKnave)))


# Puzzle 0
# A says "I am both a knight and a knave."
knowledge0 = And(
    A,
    Biconditional(AKnight, And(AKnight, AKnave)),
    Biconditional(AKnave, Not(And(AKnight, AKnave)))
)


# Puzzle 1
# A says "We are both knaves."
# B says nothing.
knowledge1 = And(
    A, B,
    Biconditional(AKnight, And(AKnave, BKnave)),
    Biconditional(AKnave, Not(And(AKnave, BKnave)))
)


# Puzzle 2
# A says "We are the same kind."
# B says "We are of different kinds."
knowledge2 = And(
    A, B,
    Biconditional(
        AKnight,
        Or(
            And(AKnight, BKnight),
            And(AKnave, BKnave)
        )
    ),

    Biconditional(
        AKnave,
        Not(Or(
            And(AKnight, BKnight),
            And(AKnave, BKnave)
        ))
    ),

    Biconditional(
        BKnight,
        Or(
            And(AKnight, BKnave),
            And(AKnave, BKnight)
        )
    ),

    Biconditional(
        BKnave,
        Not(Or(
            And(AKnight, BKnave),
            And(AKnave, BKnight)
        ))
    )
)


# Puzzle 3
# A says either "I am a knight" or "I am a knave",
# but you don't know which.
# B says "A said 'I am a knave'."
# B says "C is a knave."
# C says "A is a knight.

#or could just remove that A said smth
A_said_knave = Symbol("A said I am a knave")

A_statement = Or(
    And(A_said_knave, AKnave),
    And(Not(A_said_knave), AKnight)
)

B_statement = And(A_said_knave, CKnave)

knowledge3 = And(
    A, B, C,

    Biconditional(AKnight, A_statement),
    Biconditional(AKnave, Not(A_statement)),

    Biconditional(BKnight, B_statement),
    Biconditional(BKnave, Not(B_statement)),

    Biconditional(CKnight, AKnight),
    Biconditional(CKnave, Not(AKnight))
)


def main():
    symbols = [AKnight, AKnave, BKnight, BKnave, CKnight, CKnave]

    puzzles = [
        ("Puzzle 0", knowledge0),
        ("Puzzle 1", knowledge1),
        ("Puzzle 2", knowledge2),
        ("Puzzle 3", knowledge3)
    ]

    for puzzle, knowledge in puzzles:
        print(puzzle)
        for symbol in symbols:
            if model_check(knowledge, symbol):
                print(f"    {symbol}")


if __name__ == "__main__":
    main()
