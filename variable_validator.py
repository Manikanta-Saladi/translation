import re

VARIABLE_REGEX = re.compile(
    r"(\{[^}]+\}|\{\{[^}]+\}\}|%[sd]|\$[A-Z_]+\$)"
)

def extract_variables(text):
    return set(VARIABLE_REGEX.findall(text))

def compare_variables(gb_text, tr_text):
    gb_vars = extract_variables(gb_text)
    tr_vars = extract_variables(tr_text)

    missing = list(gb_vars - tr_vars)
    extra = list(tr_vars - gb_vars)

    return missing, extra
