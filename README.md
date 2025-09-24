# Daily Quotes Enhanced - Alfred Workflow

![Alfred Workflow](https://img.shields.io/badge/Alfred-Workflow-purple)
![Python](https://img.shields.io/badge/Python-3.6+-blue)
![License](https://img.shields.io/badge/License-MIT-green)

A powerful Alfred workflow that delivers daily inspirational quotes with author information, source links, and intelligent caching. Get 3 rotating quotes from multiple APIs with offline fallback support.

## ✨ Features

- **🎯 3 Daily Quotes**: Get 3 rotating quotes that refresh automatically each day
- **🌐 Multiple API Sources**: Integrates with Quotable, ZenQuotes, and API Ninjas APIs
- **💾 Smart Caching**: Quotes are cached daily to reduce API calls and improve performance
- **📱 Offline Support**: 20+ curated quotes available when APIs are unavailable
- **📖 Rich Information**: Each quote includes author, tags, and source links
- **⚡ Multiple Actions**: Copy full quote, quote text only, or author name with keyboard shortcuts

## 🚀 Installation

### Method 1: Download Release
1. Download `Daily Quotes Enhanced.alfredworkflow` from the [releases page](https://github.com/Fxvx2/RandomQuoteAlfred/releases)
2. Double-click the downloaded file to install in Alfred
3. Grant permissions if prompted

### Method 2: Build from Source
1. Clone this repository:
   ```bash
   git clone https://github.com/Fxvx2/RandomQuoteAlfred.git
   ```
2. Navigate to the directory and create the workflow package:
   ```bash
   cd RandomQuoteAlfred
   zip -r "Daily Quotes Enhanced.alfredworkflow" . -x ".git*" "README.md" "LICENSE"
   ```
3. Double-click the created `.alfredworkflow` file to install

## 📋 Requirements

- **macOS** with Alfred 3+ (Powerpack required)
- **Python 3.6+** (built-in macOS Python works)
- **Internet connection** for API features (offline mode available)

## 🎮 Usage

### Basic Commands
- Type **`quote`** in Alfred to get today's 3 daily quotes
- Select any quote from the results
- Use the refresh option to fetch new quotes

### Keyboard Shortcuts
| Shortcut | Action |
|----------|--------|
| **↩ Enter** | Copy full quote with author to clipboard |
| **⌘ + ↩** | Open source link in browser |
| **⌥ + ↩** | Copy quote text only |
| **⌃ + ↩** | Copy author name only |

### Screenshot
![Workflow in Action](screenshot.png)
*Example of the workflow showing daily quotes with author information*

## 🔧 Configuration

The workflow is ready to use out of the box, but you can customize:

### Changing the Keyword
1. Open Alfred Preferences → Workflows
2. Find "Daily Quotes Enhanced"
3. Double-click the Script Filter
4. Change the keyword from `quote` to your preference

### Adding Custom Quotes
Edit `fallback_quotes.py` to add your own quotes to the offline database:

```python
{
    "text": "Your custom quote here",
    "author": "Author Name",
    "source": "Fallback Database",
    "tags": ["inspiration", "custom"],
    "link": "https://example.com"
}
```

## 🌐 API Sources

The workflow intelligently fetches quotes from multiple sources with automatic fallback:

### Primary APIs
1. **[Quotable API](https://github.com/lukePeavey/quotable)**
   - 180 requests/minute limit
   - Tag-based filtering
   - Author search capabilities

2. **[ZenQuotes.io](https://zenquotes.io/)**
   - Simple REST API
   - No authentication required
   - HTML formatting support

3. **[API Ninjas](https://api.api-ninjas.com/)**
   - Large quote database
   - Category filtering
   - Optional API key support

### Offline Fallback
- 20+ carefully curated quotes from notable figures
- Available when all APIs are unavailable
- Includes quotes from Steve Jobs, Einstein, Roosevelt, and more

## 🏗️ Technical Architecture

### File Structure
```
RandomQuoteAlfred/
├── main.py              # Main entry point and workflow coordinator
├── quote_fetcher.py     # API integration and data fetching
├── cache_manager.py     # Daily caching system
├── formatter.py         # Alfred JSON response formatting
├── fallback_quotes.py   # Offline quote database
├── info.plist          # Alfred workflow configuration
├── icon.png            # Workflow icon
└── Daily Quotes Enhanced.alfredworkflow  # Installable package
```

### Caching System
- Quotes cached daily in `~/.alfred_quotes_cache/`
- Cache automatically refreshes each morning
- Old cache files cleaned up weekly
- Improves performance and reduces API usage

### Error Handling
- Graceful fallback between multiple APIs
- Network timeout protection (10 seconds)
- Automatic offline mode with local quotes
- User-friendly error messages in Alfred

## 🛠️ Development

### Prerequisites
- Python 3.6+
- Alfred with Powerpack
- Basic understanding of Alfred workflows

### Testing
```bash
# Test main functionality
python3 main.py

# Test individual components
python3 quote_fetcher.py
python3 fallback_quotes.py
python3 cache_manager.py
```

### Building
```bash
# Create workflow package
zip -r "Daily Quotes Enhanced.alfredworkflow" . -x ".git*" "README.md" "LICENSE" "*.pyc" "__pycache__*"
```

## 🐛 Troubleshooting

### Common Issues

**"No quotes appearing"**
- Check internet connection
- Try the refresh option in Alfred
- Workflow will automatically fall back to offline quotes

**"Slow performance on first run"**
- First run fetches from APIs and creates cache
- Subsequent runs use cached quotes for speed

**"Icon not displaying"**
- Workflow includes a basic icon
- Alfred may need restart after installation

**"Permission errors"**
- Ensure Alfred has necessary permissions
- Check Python execution permissions: `chmod +x *.py`

### Getting Help
1. Check the [Issues](https://github.com/Fxvx2/RandomQuoteAlfred/issues) page
2. Search existing issues before creating new ones
3. Include Alfred and macOS version when reporting bugs

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork** the repository
2. **Create** a feature branch: `git checkout -b feature/amazing-feature`
3. **Commit** your changes: `git commit -m 'Add amazing feature'`
4. **Push** to the branch: `git push origin feature/amazing-feature`
5. **Open** a Pull Request

### Areas for Contribution
- Additional quote APIs
- UI/UX improvements
- Performance optimizations
- Documentation improvements
- Bug fixes and testing

## 📝 Changelog

### v1.0.0 (2024-09-24)
- Initial release
- Multi-API support (Quotable, ZenQuotes, API Ninjas)
- Smart daily caching system
- Offline fallback with 20+ curated quotes
- Rich Alfred integration with keyboard shortcuts
- Comprehensive error handling

## 🙏 Acknowledgments

- **APIs**: [Quotable](https://github.com/lukePeavey/quotable), [ZenQuotes.io](https://zenquotes.io/), [API Ninjas](https://api.api-ninjas.com/)
- **Alfred**: Amazing productivity app by [Running with Crayons](https://www.alfredapp.com/)
- **Community**: All the Alfred workflow developers for inspiration

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⭐ Support

If you find this workflow helpful:
- ⭐ Star the repository
- 🐛 Report bugs via Issues
- 💡 Suggest new features
- 🔀 Submit pull requests

---

**Built with ❤️ for the Alfred community**