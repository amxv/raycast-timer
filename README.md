# Raycast Timer

Start native Apple Clock timers directly from Raycast using natural duration input. No separate timer app, API keys or third-party Python dependencies required.

## Requirements

- macOS with the Clock and Shortcuts apps, including the Start Timer action
- [Raycast](https://www.raycast.com/)
- Python 3 available at `/usr/bin/python3`

## Installation

1. Clone this repository:

   ```sh
   git clone https://github.com/amxv/raycast-timer.git
   ```

2. Open `Raycast Clock Timer.shortcut` and add it to the Shortcuts app. Keep its name as **Raycast Clock Timer**.
3. In Raycast Settings → Extensions, add the cloned folder as a Script Command directory (or copy `timer.py` to an existing Script Command directory). Ensure `timer.py` is executable (`chmod +x timer.py`).
4. Search for **Timer** in Raycast, enter a duration, and press Return. macOS may prompt for permission on first use.

## Duration formats

| Input | Duration |
| --- | --- |
| `2` or `2 min` | 2 minutes |
| `2:30` or `2m30s` | 2 minutes, 30 seconds |
| `1h 15m` | 1 hour, 15 minutes |
| `1:15:00` | 1 hour, 15 minutes |
| `0.5h` | 30 minutes |
| `45s` | 45 seconds |

Bare numbers are interpreted as minutes. Durations must be positive and resolve to whole seconds.

You can also run the script from a terminal:

```sh
./timer.py '2m30s'
```

## How it works

The script parses the duration into seconds and passes it to the included Apple Shortcut via the macOS `shortcuts` CLI. The shortcut starts a timer in Apple's Clock app. Everything runs locally; the script does not make network requests.

## Troubleshooting

- If Raycast cannot find the command, check the Script Command directory and executable permission.
- If the script cannot find the shortcut, verify its exact name in the Shortcuts app.
- If the timer does not start, run the shortcut manually and check for macOS permission prompts or missing Clock actions.

## License

[Apache License 2.0](LICENSE).
