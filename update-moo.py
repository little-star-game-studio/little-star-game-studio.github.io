"""Refresh the copies of the two Moo games from Moo Paint Studio.

Run `python3 update-moo.py` after changing a Moo game, then commit the result.
The games live here too so that they share this site's storage: hats and
paintings then stay the same whether or not a song is playing.
"""
import os
import subprocess

HOME = 'https://little-star-game-studio.github.io/'
MOO = 'https://moopaintstudio.github.io/'


def swap(page, old, new):
    assert page.count(old) == 1, f'expected one {old!r}, found {page.count(old)}'
    return page.replace(old, new)


for folder, source in (('fun-fair', MOO + 'fun-fair/'), ('moo-paint', MOO)):
    page = subprocess.check_output(['curl', '-fsSL', source], text=True)
    page = swap(page, f'<meta property="og:url" content="{source}">',
                f'<meta property="og:url" content="{HOME}{folder}/">')
    if folder == 'moo-paint':  # let its song player open inside the game here too
        page = swap(page, r'INSIDE=/^(moopaintstudio\.github\.io|',
                    r'INSIDE=/^(moopaintstudio\.github\.io|little-star-game-studio\.github\.io|')
    os.makedirs(folder, exist_ok=True)
    with open(f'{folder}/index.html', 'w') as f:
        f.write(page)
    print(folder, len(page))
