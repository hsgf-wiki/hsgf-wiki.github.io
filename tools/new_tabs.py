"""mkdocs hook: links to other sites open in a new tab, and translators leave codes alone."""
import re


def on_post_page(output, page, config):
    def external(match):
        tag = match[0]
        if match[1].startswith(config["site_url"]) or "target=" in tag:
            return tag
        rel = re.search(r'\brel="([^"]*)"', tag)
        if rel:
            tag = tag.replace(rel[0], f'rel="{rel[1]} noopener"') if "noopener" not in rel[1] else tag
        else:
            tag = tag[:-1] + ' rel="noopener">'
        return tag[:-1] + ' target="_blank">'
    # Cheat codes look like Estonian to some browsers.
    output = re.sub(r'<(pre|code)\b(?![^>]*translate=)', r'<\1 translate="no"', output)
    # Firefox still guesses Estonian from the codes it can see, so the ones off the screen aren't drawn (retro.css). Their height comes from the line count.
    output = re.sub(r'<pre translate="no">(?=<span></span><code)(.*?)</pre>', lambda m: f'<pre translate="no" style="--lines:{len(re.sub(r"</code>|<[^>]*>", "", m[1]).rstrip().split(chr(10)))}">{m[1]}</pre>', output, flags=re.S)
    return re.sub(r'<a\b[^>]*?\bhref="?(https?://[^"\s>]+)[^>]*>', external, output)
