import math
import requests
import os

# Fibonacci
def fibonacci(n: int):
    if n < 0:
        raise ValueError("Negative not allowed")

    seq = [0, 1]
    for i in range(2, n):
        seq.append(seq[-1] + seq[-2])

    return seq[:n]

# Prime filter
def get_primes(arr):
    def is_prime(x):
        if x < 2:
            return False
        for i in range(2, int(math.sqrt(x)) + 1):
            if x % i == 0:
                return False
        return True

    return [x for x in arr if is_prime(x)]

# LCM
def lcm(arr):
    def lcm2(a,b):
        return abs(a*b)//math.gcd(a,b)

    result = arr[0]
    for num in arr[1:]:
        result = lcm2(result,num)
    return result

# HCF
def hcf(arr):
    result = arr[0]
    for num in arr[1:]:
        result = math.gcd(result,num)
    return result

# Gemini AI call
def ask_ai(question):
    api_key = os.getenv("GEMINI_API_KEY")

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={api_key}"

    payload = {
        "contents": [
            {"parts": [{"text": f"Answer in one word only: {question}"}]}
        ]
    }

    r = requests.post(url,json=payload)

    if r.status_code != 200:
        raise Exception("AI API failed")

    text = r.json()["candidates"][0]["content"]["parts"][0]["text"]

    # return single word
    return text.strip().split()[0]
