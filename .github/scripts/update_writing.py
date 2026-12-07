"""Refresh the "Writing" list in README.md from the kynvox.in blog (newest first). Run by .github/workflows/writing.yml."""
import html
import re
import sys
import urllib.request

BLOG = "https://kynvox.in/blog/"
START, END = "<!-- writing starts -->", "<!-- writing ends -->"

req = urllib.request.Request(BLOG, headers={"User-Agent": "init-krish-profile/1.0"})
page = urllib.request.urlopen(req, timeout=30).read().decode("utf-8")
posts = re.findall(
    r'<li class="post-card"><a href="(/blog/[^"]+/)"[^>]*>.*?<time dateTime="([0-9-]+)">.*?<h2>(.*?)</h2>', page, re.S
)
if not posts:
    sys.exit("no posts found on the blog page; leaving README.md as it is")
posts.sort(key=lambda p: p[1], reverse=True)
lines = [f"- [{html.unescape(t)}](https://kynvox.in{href}) · {date}" for href, date, t in posts[:6]]

readme = open("README.md", encoding="utf-8").read()
before, rest = readme.split(START, 1)
_, after = rest.split(END, 1)
new = f"{before}{START}\n" + "\n".join(lines) + f"\n{END}{after}"
if new != readme:
    open("README.md", "w", encoding="utf-8").write(new)
    print(f"updated: {len(lines)} posts")
else:
    print("no change")
