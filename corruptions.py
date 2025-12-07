import random

def random_char_substitution(s: str) -> str:
    if not s:
        return s
    i = random.randrange(len(s))
    c = chr(random.randint(32, 126))
    return s[:i] + c + s[i+1:]

def random_char_deletion(s: str) -> str:
    if not s:
        return s
    i = random.randrange(len(s))
    return s[:i] + s[i+1:]

def random_char_insertion(s: str) -> str:
    i = random.randrange(len(s) + 1)
    c = chr(random.randint(32, 126))
    return s[:i] + c + s[i:]

def swap_adjacent_chars(s: str) -> str:
    if len(s) < 2:
        return s
    i = random.randrange(len(s) - 1)
    lst = list(s)
    lst[i], lst[i + 1] = lst[i + 1], lst[i]
    return ''.join(lst)

def burst_error(s: str, length: int = 4) -> str:
    if len(s) < length:
        return s
    i = random.randint(0, len(s) - length)
    burst = ''.join(chr(random.randint(32, 126)) for _ in range(length))
    return s[:i] + burst + s[i + length:]

def random_corruption(s: str) -> str:
    methods = [
        random_char_substitution,
        random_char_deletion,
        random_char_insertion,
        swap_adjacent_chars,
        burst_error
    ]
    return random.choice(methods)(s)
