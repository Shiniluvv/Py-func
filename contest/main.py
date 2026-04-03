def array_diff(a: list, b: list) -> list:
    b_set = set(b)
    return [x for x in a if x not in b_set]


def sum_pairs(nums: list, sum: int) -> list:
    seen = set()
    for x in nums:
        y = sum - x
        if y in seen:
            return [y, x]
        seen.add(x)
    return None


def remove_duplicate_ids(obj: dict) -> dict:
    max_key = {}
    for key_str, values in obj.items():
        key_int = int(key_str)
        for ch in values:
            if ch not in max_key or key_int > max_key[ch]:
                max_key[ch] = key_int
    
    result = {}
    for key_str, values in obj.items():
        key_int = int(key_str)
        filtered = []
        seen_in_key = set()
        for ch in values:
            if max_key.get(ch) == key_int and ch not in seen_in_key:
                filtered.append(ch)
                seen_in_key.add(ch)
        result[key_str] = filtered
    return result


def lazy(n: int):
    def decorator(func):
        call_count = 0
        
        def wrapper(*args, **kwargs):
            nonlocal call_count
            call_count += 1
            
            if n > 0:
                if (call_count - 1) % n == 0:
                    return func(*args, **kwargs)
                return None
            elif n < 0:
                m = -n
                if call_count % m != 0:
                    return func(*args, **kwargs)
                return None
            else:
                return func(*args, **kwargs)
        
        return wrapper
    return decorator
