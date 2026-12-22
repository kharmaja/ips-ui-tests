import re


NON_ZERO_DIGIT = re.compile(r"[1-9]")
NON_WHITESPACE = re.compile(r"\S")


def section_url(path: str):
    return re.compile(rf"/{re.escape(path)}/?(?:\?.*)?$")


def glucose_other_than(value: str):
    return re.compile(rf"^(?!{re.escape(value)}$)\d+(?:\.\d+)?$")
