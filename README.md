# Liam Kirkpatrick's Personal Website

Welcome! This github repository holds my personal site. If you're here, I'm assuming you're interested in how I set up my site, and maybe want to fork it yourself. Please reach out if you want my take on this site template, what I've changed, and how it's working out for me.

You can view the site at [liamkirkpatrick.com](liamkirkpatrick.com) or [liamkirkpatrick.github.io](liamkirkpatrick.github.io). I have a custom URL, which costs $20/yr and I manage through squarespace. I got annoyed with drag/drop editing using squarespace, and have found quarto a much lower effort, higher return approach for website design. It's also allowed me to integrate and share some fun side projects (stay tuned for some in-progress efforts). 

I started from Dr. Gang He's [quarto academic website template](https://github.com/drganghe/quarto-academic-website-template). It's fantastic and user-friendly. However, I've made some signficant upgrades. The biggest is my cv page - I input CV entries into a .csv file, and the webpage automatically updates and formats for me. Much easier and faster, particularly if you export your ORCID page to a .bib file and convert to a csv to automatically get your publications in .csv format.

## Requirements

- Install [Quarto](https://quarto.org/docs/get-started/)
- (suggested) Install [VS Code](https://code.visualstudio.com/) and [GitHub Copilot](https://github.com/features/copilot) - both have streamlined my workflow and been very useful for this project.

## Refresh the ALHIC2501 sample-planning viewer

Install the pinned StatiCrypt CLI outside the website once (requires Node.js and npm).

```sh
npm install --prefix "$HOME/.local/share/alhic2501" --ignore-scripts staticrypt@3.5.4
```

After regenerating the standalone viewer, run these commands from the website root.

```sh
python3 _scripts/refresh_alhic2501.py
quarto render
```

Enter the viewer password at the hidden terminal prompts. To use another source location, pass the external HTML path to the Python command. The command decrypts a temporary copy and compares it byte for byte with the original before replacing `tools/alhic2501/index.html`. Quarto copies the encrypted page to `docs/tools/alhic2501/index.html` for GitHub Pages. Its direct URL path is `/tools/alhic2501/`.
