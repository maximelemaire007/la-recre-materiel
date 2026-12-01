"""Identifiants des zones de texte de la page modèle (copie de la page de la créatrice) :
pour les 15 cases d'exercices (ordre de lecture, la 1re case est l'exemple 167 x 21),
(multiplicande, multiplicateur)."""
PAGE = 'PBXDFGYKztVBFcP4'
CASES = [
    ('LBrJVKr4YYygjBp9', 'LBFFlHxbjT3fSyvt'), ('LB87Jhj9QhgqJ1Bn', 'LB0nbZdPbhktBWXd'), ('LBv1mcXXQHYTDK9v', 'LBVwS7zN4fY7dNDB'),
    ('LB8mH8YHp5SRdDZ9', 'LBB9MwHMl7dw8xHp'), ('LBK8VNtCV4fY1v5l', 'LBwHYHJjlZcQchT9'), ('LBlcd03MMrGjW6kM', 'LBqkw0M2jGNMbYFD'), ('LBgwlTNCkJsrG7qq', 'LBKhH2zG76d93Lz3'),
    ('LBS1dxs2smpmp5ZF', 'LBHmZXllczQ46H0C'), ('LBHvs10cdW1bQ935', 'LB1cFSm3W2w9hMS5'), ('LBy6VkTDjjZqS1yd', 'LBQXH5mM966ZF4hk'), ('LBVl5YnPKyllB3bF', 'LBQGYTyWxLx5WN44'),
    ('LB8Q9SpzYpRKFPMz', 'LBl7VwZDzj7QVb0q'), ('LBh8441t6Yzqfcc9', 'LB6NBpWtSzL104rv'), ('LBVJCD96tshfrHdS', 'LBbcjfBqM8JXZK7r'), ('LBwr8SYhCkhF2h2k', 'LBX9DD1xpTC5tTfj'),
]
if __name__ == '__main__':
    import json, sys
    from donnees import PAGES
    p = int(sys.argv[1])
    ops = []
    for (ia, ib), (a, b) in zip(CASES, PAGES[p]):
        ops.append({'type': 'replace_text', 'locator_id': f'{PAGE}-{ia}', 'text': str(a)})
        ops.append({'type': 'replace_text', 'locator_id': f'{PAGE}-{ib}', 'text': str(b)})
    # le multiplicateur de la case 341 x 12 du modèle était décalé de 2,7 px : on l'aligne sur les autres
    ops.append({'type': 'position_element', 'locator_id': f'{PAGE}-LBB9MwHMl7dw8xHp', 'top': 411.54814855959114, 'left': 122.31781849466626})
    print(json.dumps(ops, ensure_ascii=False))
