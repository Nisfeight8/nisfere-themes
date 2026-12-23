# Nisfere themes

Ready-made themes for [Nisfere](https://github.com/Nisfeight8/Nisfere). Install them from the shell: **Settings → Themes → Get More**.

| | |
|---|---|
| ![Tokyo Dusk](previews/tokyo-dusk.jpg) **Tokyo Dusk** | ![Gruvbox Dunes](previews/gruvbox-dunes.jpg) **Gruvbox Dunes** |
| ![Nord Fjord](previews/nord-fjord.jpg) **Nord Fjord** | ![Rosé Morning](previews/rose-morning.jpg) **Rosé Morning** |
| ![Catppuccin Waves](previews/catppuccin-waves.jpg) **Catppuccin Waves** | ![Synth Grid](previews/synth-grid.jpg) **Synth Grid** |
| ![Berserk Azure](previews/berserk-azure.jpg) **Berserk Azure** | ![Berserk Crimson](previews/berserk-crimson.jpg) **Berserk Crimson** |
| ![Berserk Snow](previews/berserk-snow.jpg) **Berserk Snow** | ![Sanji Diable](previews/sanji-diable.jpg) **Sanji Diable** |
| ![Zoro Indigo](previews/zoro-indigo.jpg) **Zoro Indigo** | ![Zoro Ronin](previews/zoro-ronin.jpg) **Zoro Ronin** |
| ![Zoro Starlight](previews/zoro-starlight.jpg) **Zoro Starlight** | ![Kyoraku Kuromatsu](previews/kyoraku-kuromatsu.jpg) **Kyoraku Kuromatsu** |
| ![Kyoraku Lavender](previews/kyoraku-lavender.jpg) **Kyoraku Lavender** | ![Eighth Gate](previews/eighth-gate.jpg) **Eighth Gate** |
| ![Torii Moon](previews/torii-moon.jpg) **Torii Moon** | ![Violet Peaks](previews/violet-peaks.jpg) **Violet Peaks** |
| ![Dragon Bloom](previews/dragon-bloom.jpg) **Dragon Bloom** | ![Shadow Dragon](previews/shadow-dragon.jpg) **Shadow Dragon** |
| ![River Temple](previews/river-temple.jpg) **River Temple** | ![Kyoraku Amber](previews/kyoraku-amber.jpg) **Kyoraku Amber** ▶ |

## Add a theme

1. Save your theme in Nisfere and export it (Settings → Themes, the share button on its card).
2. Put the file in `themes/`. The name can only have `a-z`, `0-9` and `-`, like `night-sea.nisfere`.
3. Add who made it to `authors.json`, under the file name without `.nisfere`.
4. Run `python3 build.py` (needs Pillow). It writes `catalog.json` and the previews.
5. Open a pull request with all of it.

A theme can have a video wallpaper: save it while the video is playing. The file stays under 100 MB (GitHub's limit), so keep the video short and 1080p, Nisfere makes it fit bigger screens. Its preview is a frame of the video.

Only use a wallpaper that you made or that you are allowed to share, and say where it is from in the pull request. The image goes into the file as it is, so check a photo of yours for location data first.

## Try it before publishing

Start the Nisfere daemon with a local copy:

```sh
NISFERE_CATALOG=file:///path/to/nisfere-themes python main.py
```
