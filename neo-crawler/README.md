# NEO Crawler Service

Advanced web crawler with stealth capabilities for NEO Framework.

## Features

- **Stealth Mode**: Undetected ChromeDriver with anti-detection measures
- **BeautifulSoup Integration**: Advanced HTML parsing
- **Form Extraction**: Comprehensive form data extraction
- **Link Discovery**: Automatic link following and discovery
- **Element Detection**: Interactive element identification
- **Rate Limiting**: Human-like delays and behavior
- **Robots.txt Respect**: Honors robots.txt rules
- **FastAPI Integration**: RESTful API endpoints

## Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Run the service
python main.py
```

## Docker

```bash
# Build image
docker build -t neo-crawler .

# Run container
docker run -p 8005:8005 neo-crawler
```

## API Endpoints

### Health Check
```
GET /health
```

### Start Crawling
```
POST /crawl-website
{
    "start_url": "https://example.com",
    "max_pages": 50,
    "delay_range": [1, 3],
    "follow_external": false,
    "stealth_mode": true
}
```

### Get Crawl Status
```
GET /crawl-status/{crawl_id}
```

### Get Crawl Results
```
GET /crawl-results/{crawl_id}
```

### Crawl Specific Pages
```
POST /crawl-pages
{
    "pages": ["https://example.com/page1", "https://example.com/page2"],
    "max_pages": 10
}
```

## Configuration

### CrawlRequest Parameters

- `start_url`: Starting URL for crawling
- `max_pages`: Maximum pages to crawl (default: 50)
- `delay_range`: Delay range between requests in seconds (default: [1, 3])
- `follow_external`: Follow external links (default: false)
- `stealth_mode`: Enable stealth mode (default: true)
- `pages`: Specific pages to crawl (optional)
- `extract_forms`: Extract forms from pages (default: true)
- `extract_links`: Extract links from pages (default: true)
- `extract_elements`: Extract interactive elements (default: true)

## Stealth Features

- Undetected ChromeDriver
- Random User-Agent rotation
- Human-like delays and behavior
- Anti-detection measures
- Random mouse movements
- Random scrolling
- Viewport randomization

## Data Extraction

### Forms
- Input fields (text, email, password, etc.)
- Textareas
- Select dropdowns
- Buttons
- Form validation attributes
- ARIA labels and descriptions

### Links
- All anchor tags with href
- Relative and absolute URLs
- URL validation and cleaning
- Duplicate removal

### Elements
- Interactive elements
- Clickable elements
- Form elements
- Data attributes
- ARIA attributes

## Integration

The crawler integrates with other NEO Framework services:

- **NEO-Parser**: Analyzes found pages
- **NEO-Generator**: Generates tests based on all pages
- **NEO-CI**: Automatic crawling in CI/CD pipelines

## Example Usage

```python
import requests

# Start crawling
response = requests.post('http://localhost:8005/crawl-website', json={
    'start_url': 'https://example.com',
    'max_pages': 25,
    'stealth_mode': True
})

crawl_id = response.json()['crawl_id']

# Check status
status = requests.get(f'http://localhost:8005/crawl-status/{crawl_id}').json()

# Get results when completed
if status['status'] == 'completed':
    results = requests.get(f'http://localhost:8005/crawl-results/{crawl_id}').json()
    print(f"Crawled {results['total_pages']} pages")
    print(f"Found {results['total_forms']} forms")
    print(f"Found {results['total_links']} links")
```

## Error Handling

The crawler handles various errors gracefully:

- Timeout errors
- WebDriver exceptions
- Network errors
- Invalid URLs
- Robots.txt restrictions

## Performance

- Configurable delays between requests
- Memory-efficient processing
- Concurrent page processing
- URL deduplication
- Smart URL filtering

## Security

- Respects robots.txt
- Rate limiting
- User-Agent rotation
- Stealth mode to avoid detection
- No data storage (stateless)

## Monitoring

- Health check endpoint
- Crawl job status tracking
- Progress monitoring
- Error reporting
- Statistics collection
