# Scrapey - High-Performance Web Scraper

A fast, asynchronous Python web scraper built with `aiohttp` for maximum performance and concurrency.

## ⚠️ Important Warning

**Use this tool responsibly.** Asynchronous fetching can overwhelm target servers with rapid concurrent requests, potentially causing:
- Server overload and downtime
- IP address banning
- Rate limiting enforcement
- Terms of service violations
- Legal issues

Always implement proper delays, and follow website terms of service.

## Features

- **High-Speed Async Scraping** - Built with `aiohttp` and `asyncio` for concurrent requests
- **Fast Data Processing** - Asynchronous HTML parsing and database operations
- **Concurrent Architecture** - Handle multiple pages simultaneously for optimal performance
- **Database Integration** - SQLite with async ORM for efficient data storage

## Quick Setup

1. **Create virtual environment:**
   ```bash
   python -m venv env
   env\Scripts\activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure `.env` file** with your target URLs and settings

## Performance

The async architecture provides significant speed improvements:
- **Concurrent requests** - Multiple pages scraped simultaneously
- **Non-blocking I/O** - No waiting for individual requests to complete
- **Efficient resource usage** - Optimal CPU and memory utilization
- **Scalable design** - Handle large-scale scraping operations

## Key Dependencies

- **aiohttp** - Async HTTP client for fast concurrent requests
- **asyncio** - Asynchronous programming foundation
- **beautifulsoup4** - HTML parsing


## Usage

```bash
# Activate environment
env\Scripts\activate

# Run scraper
python main.py
```

The async design ensures maximum throughput for web scraping operations.