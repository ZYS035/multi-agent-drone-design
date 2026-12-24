"""Fetch the seven public, pinned GitHub revisions into new directories. Requires Git and Python 3.9+."""
from pathlib import Path
import subprocess as sp

ROOT = Path(__file__).resolve().parent
PINS = [
    ('AKSHAY-RSOL/LLM-ML_DroneConstructor', '0d26991bb1db225507899ebd1b2a17951ae65774', 'projects/01-droneforge'),
    ('globalhawk04/OpenForge', '0fee93e55ee8330a7129d48940f769fe63a9a10d', 'projects/02-openforge'),
    ('himsjukebox/NemoClaw-Virtual-Twin-Companion', '56f280f9a6c13fe6d3598d380c32f454a7bb1577', 'projects/03-nemoclaw'),
    ('ostenjap/LLM-Agent-generated-Quadcopter-Prop', '64017d7efdd80ed0d62d8e22bdc9d0a849998780', 'projects/04-propeller'),
    ('ezzhamed/eljazari.ai', 'dc755c98d1effa87221eada9f38ea956ff4384a3', 'projects/05-eljazari'),
    ('thomasgarrison/quiver-dock-experiment', '399c7ba4462bd89a7a6ee2de332c89f5de35b128', 'projects/06-quiver'),
    ('Sumeet1249/inventai', '61bcc4cc5706079a5b77483a75bc65689982ea04', 'projects/07-inventai'),
]

for slug, sha, subdir in PINS:
    folder = ROOT / subdir
    if folder.exists() and any(folder.iterdir()):
        print(f'{slug} already present. Skipping without replacing files.')
        continue
    folder.mkdir(parents=True, exist_ok=True)
    def git(*cmd):
        sp.run(['git', '-C', str(folder), *cmd], check=True)
    git('init', '-q')
    git('remote', 'add', 'origin', 'https://github.com/' + slug + '.git')
    git('fetch', '--depth=1', 'origin', sha)
    git('checkout', '--detach', sha)
