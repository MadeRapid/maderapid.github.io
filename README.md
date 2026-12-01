# Maderapid

Catalogue page for Maderapid desktop apps. Plain static site for GitHub Pages: no build step.

- `index.html`: the page. `#<slug>` in the URL opens one app (e.g. `maderapid.web.id/#hush`).
- `apps.js`: the data. Add an app by adding one object to `APPS`. Set `SITE.support` to your Ko-fi or Buy Me a Coffee URL.
- `img/`: icons and screenshots. Add screenshot paths to an app's `screenshots` list.
- `CNAME`: the custom domain for GitHub Pages.

## Downloads

Do not commit `.exe` files here. Each app version is a GitHub Release of this repo, tagged
`<slug>-v<version>` (for example `hush-v0.6.2`) with the exe attached. The app sources stay private on Gitea.
Point the app's `download` field at the asset:
`https://github.com/maderapid/maderapid.github.io/releases/download/hush-v0.6.2/Hush.exe`.
Do not use `/releases/latest`: it is the newest release of any app in this repo.

## Deploy

1. Push this folder to the public repo `maderapid/maderapid.github.io` (organization `maderapid`).
2. Repo Settings > Pages: deploy from branch `main`, folder `/`. Custom domain: `maderapid.web.id`.
3. DNS for `maderapid.web.id`: A records `185.199.108.153`, `185.199.109.153`, `185.199.110.153`,
   `185.199.111.153`; `www` CNAME `maderapid.github.io`.
4. When the certificate is issued, tick "Enforce HTTPS".
5. GitHub account Settings > Pages > Verified domains: verify `maderapid.web.id` so nobody else can claim it.

## Preview locally

Open `index.html` in a browser. It works from `file://`.
