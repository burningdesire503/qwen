# Namaz Widget - Firefox Extension

A sleek, frameless widget for Islamic prayer times & local weather with serene Islamic aesthetic: warm parchment, deep jade, antique gold accents.

This is a Firefox browser extension version of the Python desktop widget.

## Features

- **Prayer Times**: Display times for Tahajjud, Fajr, Sunrise, Dhuhr, Asr, Maghrib, and Isha
- **Weather Information**: Current temperature, feels like, and humidity
- **Hijri Date**: Islamic calendar date display
- **City Selection**: Choose from 60+ cities (Bangladesh, Dubai, London, Mecca, Medina, New York)
- **Theme Support**: Light, Dark, and Auto (system preference) modes
- **Active Prayer Highlighting**: Automatically highlights the current prayer time
- **Settings Persistence**: Your preferences are saved in browser storage

## Installation

### Method 1: Temporary Loading (for testing)

1. Open Firefox
2. Navigate to `about:debugging#/runtime/this-firefox`
3. Click "Load Temporary Add-on..."
4. Select the `manifest.json` file from this folder
5. The extension will be loaded until Firefox is restarted

### Method 2: Permanent Installation (requires signing)

1. Create a ZIP file of all extension files
2. Sign it on the [Firefox Add-on Developer Hub](https://addons.mozilla.org/en-US/developers/)
3. Install the signed XPI file

## Usage

1. Click the extension icon in your toolbar to open the widget
2. View current prayer times, weather, and Hijri date
3. Click "⚙ Settings" to:
   - Change theme (Light/Dark/Auto)
   - Select your city
4. The active prayer is highlighted automatically based on current time

## Data Sources

- **Prayer Times**: [Aladhan API](https://api.aladhan.com/)
- **Weather**: [Open-Meteo API](https://open-meteo.com/)

## File Structure

```
namaz_widget_extension/
├── manifest.json      # Extension configuration
├── popup.html         # Main UI structure
├── popup.js           # Main application logic
├── styles.css         # Styling and theming
├── config.js          # Configuration data (cities, prayers, etc.)
├── data-api.js        # API fetch functions
├── background.js      # Service worker for lifecycle management
├── icons/             # Extension icons
│   ├── icon48.png
│   ├── icon96.png
│   └── icon128.png
└── README.md          # This file
```

## Development

To modify the extension:

1. Edit the source files as needed
2. Reload the extension in `about:debugging`
3. Test functionality in the browser

## License

Same license as the original Python widget.
