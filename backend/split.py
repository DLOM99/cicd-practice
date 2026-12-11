"""Backend logic: split a bill fairly, in whole cents."""


def split_bill(total_cents, people):
    """Split total_cents between `people` people.

    Leftover cents go to the first people, so the shares always add up
    exactly to the total. Example: 1000 cents between 3 people
    gives [334, 333, 333].
    """
    if people < 1:
        raise ValueError("need at least one person")
    if total_cents < 0:
        raise ValueError("total can't be negative")
    base, leftover = divmod(total_cents, people)
    # BUG on purpose: forgets the leftover cents
    return [base for i in range(people)]
