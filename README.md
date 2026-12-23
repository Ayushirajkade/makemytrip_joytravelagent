# Joy, an AI trip planner

A student design concept. Joy plans and books a multi-day family trip through conversation, by typing or by voice, with a chat on the left and the trip on the right.

It is not connected to MakeMyTrip. Prices, flights, reviews and availability are made up, and nothing is really booked or paid.

## Put it online

GitHub's website takes up to 100 files at a time, so upload in two rounds with **Add file > Upload files**:

1. Drag in the folder `photos-1`, then **Commit changes**.
2. Drag in the folder `photos-2` together with `index.html`, `vercel.json` and `README.md`, then **Commit changes**.

Keep the folder names as they are. `index.html` must be on the first level of the repository.

If the repository is connected to Vercel, the site updates by itself after each commit.

## Run it on your computer

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000. Press Control + C to stop.

## Good to know

- Voice works best in Chrome. The browser asks for the microphone once; hosted pages remember the answer.
- Photos and clips are all in this repository. Only the fonts come from Google Fonts.

## What is inside

| Path | What it is |
| --- | --- |
| `index.html` | The whole site |
| `photos-1/`, `photos-2/` | Photos, movie clips and the globe |
| `vercel.json` | Lets browsers keep the photos, so later visits are fast |

## Credits

Photos and videos: Wikimedia Commons, Unsplash and Mixkit. The MakeMyTrip name and logo belong to MakeMyTrip and are used here only to show a design concept.
