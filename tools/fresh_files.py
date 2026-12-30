"""mkdocs hook: the wiki's own styles and scripts get a version in their address, so browsers never mix a new page with an old style file."""
import hashlib
import re
from pathlib import Path


def on_post_page(output, page, config):
    def stamp(match):
        file = Path(config["docs_dir"]) / match[2]
        return f'{match[1]}{match[2]}?v={hashlib.sha1(file.read_bytes()).hexdigest()[:8]}"' if file.is_file() else match[0]
    return re.sub(r'((?:href|src)="(?:\.\./)*)((?:assets/)?[\w-]+\.(?:css|js))"', stamp, output)
