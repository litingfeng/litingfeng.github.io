# Site source

`index.html` is generated. To change content (news, papers, patents, experience):

1. Edit the data lists in `build.py`, or the layout in `template.html`.
2. Run from the repo root:

       python3 _build/build.py _build/template.html index.html

Styles live in `css/style.css`. Folders that start with `_` are not published by GitHub Pages.
