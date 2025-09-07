def naive_search(text: str, word: str) -> int:
    n = len(text)
    m = len(word)
    for i in range(n - m + 1):
        if word == text[i:i+m]:
            return i
    return -1

def compute_pi(pattern: str) -> list:
    """Calcule le tableau des préfixes-suffixes pour KMP"""
    m = len(pattern)
    pi = [0] * m
    length = 0  # Longueur du préfixe suffixe courant
    
    for i in range(1, m):
        while length > 0 and pattern[length] != pattern[i]:
            length = pi[length - 1]
        if pattern[length] == pattern[i]:
            length += 1
        pi[i] = length
    
    return pi

def knuth_morris_pratt(pattern: str, text: str) -> list:
    """Algorithme KMP amélioré avec gestion des erreurs"""
    if not pattern or not text:
        return []
    
    pattern = pattern.upper()
    text = text.upper()
    
    n, m = len(text), len(pattern)
    pi = compute_pi(pattern)
    positions = []
    j = 0  # Index dans le motif
    
    for i in range(n):
        while j > 0 and pattern[j] != text[i]:
            j = pi[j - 1]
        if pattern[j] == text[i]:
            j += 1
        if j == m:
            positions.append(i - m + 1)
            j = pi[j - 1]
    
    return positions

def boyer_moore_bad_char(pattern: str, text: str) -> list:
    """Boyer-Moore corrigé avec seulement la mauvaise règle du caractère"""
    if not pattern or not text:
        return []
    
    pattern = pattern.upper()
    text = text.upper()
    
    n, m = len(text), len(pattern)
    last_occurrence = {char: i for i, char in enumerate(pattern)}
    positions = []
    shift = 0
    
    while shift <= n - m:
        j = m - 1
        
        while j >= 0 and text[shift + j] == pattern[j]:
            j -= 1
        
        if j < 0:
            positions.append(shift)
            shift += 1
        else:
            bad_char = text[shift + j]
            shift += max(1, j - last_occurrence.get(bad_char, -1))
    
    return positions

def boyer_moore_horspool(pattern: str, text: str) -> list:
    """Version corrigée de Horspool"""
    if not pattern or not text:
        return []
    
    pattern = pattern.upper()
    text = text.upper()
    
    n, m = len(text), len(pattern)
    if m == 0 or n < m:
        return []
    
    # Pré-calcul du décalage
    last_occurrence = {}
    for i in range(m - 1):
        last_occurrence[pattern[i]] = i
    
    positions = []
    shift = 0
    
    while shift <= n - m:
        j = m - 1
        while j >= 0 and text[shift + j] == pattern[j]:
            j -= 1
        
        if j < 0:
            positions.append(shift)
            shift += 1
        else:
            char = text[shift + m - 1]
            shift += m - last_occurrence.get(char, -1) - 1 if char in last_occurrence else m
    
    return positions
