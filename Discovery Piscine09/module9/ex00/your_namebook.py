#!/usr/bin/env python3

def array_of_names(persons: dict) -> list:
    return [
        f"{first.capitalize()} {last.capitalize()}"
        for first, last in persons.items()
    ]


if __name__ == "__main__":
    persons = {
        "jean": "valjean",
        "grace": "hopper",
        "xavier": "niel",
        "fifi": "brindacier",
    }
    print(array_of_names(persons))