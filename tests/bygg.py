"""Bygger en testkopia av index.html där spelets variabler går att nå från testerna.

Spelets skript ligger i ett block { ... }. Testkopian tar bort blocket, så att
page.evaluate("S.eggs") och liknande fungerar. index.html ändras aldrig."""
import pathlib, tempfile
s = (pathlib.Path(__file__).parent.parent / 'index.html').read_text()
i = s.rindex('<script>\n{\n')
t = s[:i] + '<script>\n' + s[i + 11:]
j = t.rindex('}\n</script>')
f = pathlib.Path(tempfile.gettempdir()) / 'knasdjuren-test.html'
f.write_text(t[:j] + t[j + 2:])
URL = f.as_uri()
