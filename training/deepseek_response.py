def sieve_of_eratosthenes(limit):
    """
    More efficient algorithm for finding all primes up to a limit.
    Uses the Sieve of Eratosthenes method.
    """
    if limit < 2:
        return []
    
    # Create a boolean array "is_prime[0..limit]" and initialize all as True
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False
    
    # Sieve of Eratosthenes
    for i in range(2, int(limit ** 0.5) + 1):
        if is_prime[i]:
            # Mark multiples of i as not prime
            for j in range(i * i, limit + 1, i):
                is_prime[j] = False
    
    # Collect prime numbers
    primes = [i for i in range(limit + 1) if is_prime[i]]
    return primes

def print_primes_sieve(limit):
    """Print primes using the sieve method."""
    primes = sieve_of_eratosthenes(limit)
    print(f"Prime numbers up to {limit} (using Sieve):")
    print(primes)

# Example usage
if __name__ == "__main__":
    print_primes_sieve(100)