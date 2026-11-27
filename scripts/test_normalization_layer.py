import sys
import os
sys.path.insert(0, '/c/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES/scripts')
from normalization_layer import normalize_latex, NormalizationResult

test_cases = [
    (r'\mu_{\rm R.A.}=-(0.\!''067\pm 0.\!''010)\mbox{ yr${}^{-1$}', 'mu_R.A.'),
    (r'\mu_{\rm decl.}=-(0.\!''014\pm 0.\!''007)\mbox{ yr${}^{-1$}', 'mu_decl.'),
    (r'N_{\rm H}=(13.1\pm 0.9)\times 10^{22}\mbox{ cm${}^{-2$}', 'N_H'),
    (r'\Gamma=1.5\pm 0.1', 'Gamma'),
    (r'\dot{\nu}=22.35\mbox{ Hz}', 'nu'),
    (r'\dot{\nu}=(-6.428\pm 0.003)\times 10^{-11}\mbox{ Hz s${}^{-1$}', 'nu'),
]

print('=== Normalization Layer Tests ===')
print()
for latex, expected_id in test_cases:
    result = normalize_latex(latex)
    print(f'Input:    {latex[:60]}...')
    print(f'Output:   {result.normalized_latex[:80] if result.normalized_latex else None}')
    print(f'  identifiers: {result.identifiers}')
    print(f'  units: {result.units}')
    print(f'  transformations: {list(result.transformations)}')
    print()
