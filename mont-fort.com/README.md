# Montfort local preview

To preview the site locally, run a simple static server from the project folder and open http://localhost:8000 in your browser.

Options:

- PowerShell helper (Windows):

  .\start-server.ps1

- Python (manual):

  py -3 server.py

  # or

  python server.py

  # or

  python3 server.py

- Node (if installed):

  npx http-server -p 8000

Notes:

- The site uses absolute paths like `/_astro/...` so opening `index.html` via `file://` will not work correctly. Use a local server as above.
