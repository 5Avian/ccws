# ccws

Plays back your beautiful voice on a CC: Tweaked speaker.

## Setup

1. Install the project dependencies using `pip install -r requirements.txt`.
2. Install FFmpeg and ensure its availability on the `PATH`.
3. [Modify the CC: Tweaked server config so that computers can access local HTTP servers.](https://tweaked.cc/guide/local_ips.html)
4. Move `startup.lua` onto a CC: Tweaked computer.

## Usage

1. Run `ccws.py` on your computer.
2. Run `startup.lua` on a CC: Tweaked computer.
3. Visit http://127.0.0.1:8000/in in your browser.
4. Profit!
