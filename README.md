# Joy, an AI trip planner

A student design concept. Joy plans and books a multi-day family trip through conversation, by typing or by voice, with a chat on the left and the trip on the right.

It is not connected to MakeMyTrip. Prices, flights, reviews and availability are made up, and nothing is really booked or paid.

## Publish it on GitHub Pages

1. On github.com, create a new **public** repository called `joy-trip-planner`. Leave it empty: no README, no licence.
2. Open Terminal in this folder and run these one at a time. Replace `YOUR-USERNAME` with your GitHub username.

```bash
git init
git add .
git commit -m "Joy, an AI trip planner"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/joy-trip-planner.git
git push -u origin main
```

If Git asks for a password, use a GitHub personal access token, not your account password.

3. In the repository, open **Settings > Pages**. Under **Build and deployment**, choose **Deploy from a branch**, then **main** and **/ (root)**, and press **Save**.
4. After a few minutes the site is at:

```
https://YOUR-USERNAME.github.io/joy-trip-planner/
```

### Update it later

```bash
git add .
git commit -m "Update"
git push
```

## Run it on your computer

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000. Press Control + C to stop.

## Good to know

- Voice works best in Chrome. The browser asks for the microphone once; hosted pages remember the answer.
- An internet connection is needed for the fonts and many of the photos.

## What is inside

| Path | What it is |
| --- | --- |
| `index.html` | The whole site. This and `trip-media` are all that hosting needs |
| `trip-media/` | Photos, videos, logo and the globe |
| `source/` | The parts `index.html` is built from |

To rebuild `index.html` after changing anything in `source/`:

```bash
python3 source/build.py
```

## Credits

Photos and videos: Wikimedia Commons, Unsplash and Mixkit. The MakeMyTrip name and logo belong to MakeMyTrip and are used here only to show a design concept.
