# Imaan & Raeed Stories shop

The shop page for the Imaan & Raeed Stories ebooks, served free by GitHub Pages at
https://fahmiabad.github.io/imaanraeed/

- `index.html`: the shop (Imaan and Raeed editions, 3 books each, plus a set of all three).
- `thanks/`: the download page buyers land on after paying with toyyibPay.
- `shop.json`: prices, book text and the toyyibPay "Buy" links.
- `tools/build_site.py`: rebuilds both pages from `shop.json` (`python3 tools/build_site.py`).

The book files are not in this repo. They sit in Google Drive, and the download links
live only in each toyyibPay bill's return URL, so nobody can find them by browsing GitHub.
