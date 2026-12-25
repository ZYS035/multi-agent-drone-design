"""Fetch the public, pinned GitHub revisions into new directories. Requires Git and Python 3.9+."""
from pathlib import Path
import subprocess as sp
import os

# The index cites source files. Large binary assets are not needed for recount.py.
git_env = dict(os.environ, GIT_LFS_SKIP_SMUDGE='1')
ROOT = Path(__file__).resolve().parent
PINS = [
    ('AKSHAY-RSOL/LLM-ML_DroneConstructor', '0d26991bb1db225507899ebd1b2a17951ae65774', 'projects/01-droneforge'),
    ('globalhawk04/OpenForge', '0fee93e55ee8330a7129d48940f769fe63a9a10d', 'projects/02-openforge'),
    ('himsjukebox/NemoClaw-Virtual-Twin-Companion', '56f280f9a6c13fe6d3598d380c32f454a7bb1577', 'projects/03-nemoclaw'),
    ('ostenjap/LLM-Agent-generated-Quadcopter-Prop', '64017d7efdd80ed0d62d8e22bdc9d0a849998780', 'projects/04-propeller'),
    ('ezzhamed/eljazari.ai', 'dc755c98d1effa87221eada9f38ea956ff4384a3', 'projects/05-eljazari'),
    ('thomasgarrison/quiver-dock-experiment', '399c7ba4462bd89a7a6ee2de332c89f5de35b128', 'projects/06-quiver'),
    ('Sumeet1249/inventai', '61bcc4cc5706079a5b77483a75bc65689982ea04', 'projects/07-inventai'),
    ('Pan-Chera/Multi-Agent-CAD', 'fa279076cf412d90533144702f9b11bc953fa989', 'projects/08-multi-agent-cad'),
    ('fwilson12/SPICESurfing', '3c2f4d36c4d238d0c38e70e46f08af2e30a8aa55', 'projects/09-spicesurfing'),
    ('kevinxqiu/debate2create', 'bc4a24a51e0bc4bcb3e793032e801f84f1649bff', 'projects/10-debate2create'),
    ('ideas-um/openaerostruct-llm-agent', '09336bd12e5816cd212ad5b83d35c560599ea803', 'projects/11-openaerostruct'),
    ('SoheylM/agentic-eng-design', 'a4d47ad5862f8ab9460db8bc036b1de5b58d6416', 'projects/12-agentic-eng-design'),
    ('ai-cad-labs/ai-cad', '578aed92f2856040f24e289f3155fe430eacfee8', 'projects/13-ai-cad'),
]

for slug, sha, subdir in PINS:
    folder = ROOT / subdir
    if folder.exists() and any(folder.iterdir()):
        print(f'{slug} already present. Skipping without replacing files.')
        continue
    folder.mkdir(parents=True, exist_ok=True)
    def git(*cmd):
        sp.run(['git', '-C', str(folder), *cmd], check=True, env=git_env)
    git('init', '-q')
    git('remote', 'add', 'origin', 'https://github.com/' + slug + '.git')
    git('fetch', '--depth=1', 'origin', sha)
    git('checkout', '--detach', sha)
