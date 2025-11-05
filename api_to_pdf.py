#!/usr/bin/env python3
"""
Eduminatti PageSpeed Audit & PDF Automation
Mode B: API → Branded PDF Report
Fetches PageSpeed Insights data and generates branded PDF report
"""

import os
import json
import time
import requests
from datetime import datetime
from jinja2 import Environment, FileSystemLoader, select_autoescape
from weasyprint import HTML, CSS
from pathlib import Path

# Configuration
PSI_API_KEY = os.getenv('PSI_API_KEY')
TARGET_URL = os.getenv('TARGET_URL', 'https://www.eduminatti.com/boarding-schools-in-dehradun')
OUT_PDF = os.getenv('OUT_PDF', 'pagespeed_custom.pdf')

# Constants
PSI_API_URL = 'https://www.googleapis.com/pagespeedonline/v5/runPagespeed'
MAX_RETRIES = 3
TIMEOUT = 30

def validate_environment():
    """Validate required environment variables"""
    if not PSI_API_KEY:
        raise ValueError("PSI_API_KEY environment variable is required")
    if not TARGET_URL:
        raise ValueError("TARGET_URL environment variable is required")

def fetch_pagespeed_data(strategy='mobile'):
    """Fetch PageSpeed Insights data with retry logic"""
    params = {
        'url': TARGET_URL,
        'key': PSI_API_KEY,
        'strategy': strategy,
        'category': ['performance', 'accessibility', 'best-practices', 'seo']
    }
    
    for attempt in range(MAX_RETRIES):
        try:
            print(f'Fetching {strategy} data... (attempt {attempt + 1})')
            response = requests.get(PSI_API_URL, params=params, timeout=TIMEOUT)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f'Attempt {attempt + 1} failed: {e}')
            if attempt < MAX_RETRIES - 1:
                time.sleep(2 ** attempt)  # Exponential backoff
            else:
                raise

def extract_metrics(data):
    """Extract key metrics from PageSpeed Insights data"""
    try:
        lighthouse = data.get('lighthouseResult', {})
        categories = lighthouse.get('categories', {})
        audits = lighthouse.get('audits', {})
        
        # Core Web Vitals and Performance Metrics
        metrics = {
            'performance_score': int(categories.get('performance', {}).get('score', 0) * 100),
            'accessibility_score': int(categories.get('accessibility', {}).get('score', 0) * 100),
            'best_practices_score': int(categories.get('best-practices', {}).get('score', 0) * 100),
            'seo_score': int(categories.get('seo', {}).get('score', 0) * 100),
            'fcp': audits.get('first-contentful-paint', {}).get('displayValue', 'N/A'),
            'lcp': audits.get('largest-contentful-paint', {}).get('displayValue', 'N/A'),
            'fid': audits.get('max-potential-fid', {}).get('displayValue', 'N/A'),
            'cls': audits.get('cumulative-layout-shift', {}).get('displayValue', 'N/A'),
            'speed_index': audits.get('speed-index', {}).get('displayValue', 'N/A'),
            'total_blocking_time': audits.get('total-blocking-time', {}).get('displayValue', 'N/A'),
            'total_bytes': audits.get('total-byte-weight', {}).get('displayValue', 'N/A'),
            'requests': audits.get('network-requests', {}).get('displayValue', 'N/A'),
        }
        
        return metrics
    except Exception as e:
        print(f'Error extracting metrics: {e}')
        return {}

def save_json(data, filename):
    """Save JSON data to file"""
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f'Saved: {filename}')
    except Exception as e:
        print(f'Error saving {filename}: {e}')
        raise

def generate_audit_summary(mobile_metrics, desktop_metrics):
    """Generate audit summary with prioritized recommendations"""
    summary_lines = []
    summary_lines.append(f"URL: {TARGET_URL}")
    summary_lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    summary_lines.append("")
    summary_lines.append("=== PERFORMANCE SCORES ===")
    summary_lines.append(f"Mobile Score: {mobile_metrics.get('performance_score', 0)}/100")
    summary_lines.append(f"Desktop Score: {desktop_metrics.get('performance_score', 0)}/100")
    summary_lines.append("")
    summary_lines.append("=== CORE WEB VITALS ===")
    summary_lines.append(f"Mobile LCP: {mobile_metrics.get('lcp', 'N/A')}")
    summary_lines.append(f"Mobile CLS: {mobile_metrics.get('cls', 'N/A')}")
    summary_lines.append(f"Desktop LCP: {desktop_metrics.get('lcp', 'N/A')}")
    summary_lines.append(f"Desktop CLS: {desktop_metrics.get('cls', 'N/A')}")
    summary_lines.append("")
    summary_lines.append("=== TOP PRIORITY FIXES ===")
    summary_lines.append("1. Convert large images to WebP/AVIF and enable lazy loading")
    summary_lines.append("2. Enable Brotli/gzip compression and cache-control headers")
    summary_lines.append("3. Defer non-critical JS & inline critical CSS")
    summary_lines.append("4. Use font-display: swap and preconnect to external fonts")
    summary_lines.append("5. Implement CDN for static assets to reduce TTFB")
    
    summary_text = '\n'.join(summary_lines)
    
    try:
        with open('audit_summary.txt', 'w', encoding='utf-8') as f:
            f.write(summary_text)
        print('Saved: audit_summary.txt')
    except Exception as e:
        print(f'Error saving audit_summary.txt: {e}')
    
    return summary_text

def generate_html_report(mobile_metrics, desktop_metrics):
    """Generate HTML report using Jinja2 template"""
    
    # HTML Template with professional styling
    template_str = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>Eduminatti PageSpeed Report</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 20px;
            background-color: #f8f9fa;
            color: #333;
            line-height: 1.6;
        }
        .container {
            max-width: 900px;
            margin: 0 auto;
            background: white;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            overflow: hidden;
        }
        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }
        .header h1 {
            margin: 0;
            font-size: 2.5em;
            font-weight: 300;
        }
        .header p {
            margin: 10px 0 0 0;
            opacity: 0.9;
        }
        .content {
            padding: 30px;
        }
        .section {
            margin-bottom: 30px;
        }
        .section h2 {
            color: #667eea;
            border-bottom: 2px solid #667eea;
            padding-bottom: 10px;
            margin-bottom: 20px;
        }
        .metrics-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
            margin-bottom: 20px;
        }
        .metric-card {
            background: #f8f9fa;
            border: 1px solid #e9ecef;
            border-radius: 8px;
            padding: 15px;
            text-align: center;
        }
        .metric-value {
            font-size: 2em;
            font-weight: bold;
            color: #667eea;
            margin-bottom: 5px;
        }
        .metric-label {
            font-size: 0.9em;
            color: #666;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        .score-excellent { color: #28a745; }
        .score-good { color: #ffc107; }
        .score-poor { color: #dc3545; }
        .recommendations {
            background: #fff3cd;
            border: 1px solid #ffeaa7;
            border-radius: 8px;
            padding: 20px;
        }
        .recommendations ol {
            margin: 0;
            padding-left: 20px;
        }
        .recommendations li {
            margin-bottom: 10px;
            padding-left: 10px;
        }
        .json-snippet {
            background: #f8f9fa;
            border: 1px solid #e9ecef;
            border-radius: 8px;
            padding: 15px;
            font-family: 'Courier New', monospace;
            font-size: 12px;
            max-height: 300px;
            overflow: auto;
        }
        .footer {
            background: #f8f9fa;
            text-align: center;
            padding: 20px;
            color: #666;
            font-size: 0.9em;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Eduminatti PageSpeed Report</h1>
            <p>Comprehensive Performance Analysis</p>
        </div>
        
        <div class="content">
            <div class="section">
                <h2>📊 Performance Overview</h2>
                <p><strong>URL:</strong> {{ url }}</p>
                <p><strong>Generated:</strong> {{ timestamp }}</p>
            </div>
            
            <div class="section">
                <h2>📱 Mobile Performance</h2>
                <div class="metrics-grid">
                    <div class="metric-card">
                        <div class="metric-value">{{ mobile.performance_score }}</div>
                        <div class="metric-label">Performance Score</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value">{{ mobile.accessibility_score }}</div>
                        <div class="metric-label">Accessibility</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value">{{ mobile.best_practices_score }}</div>
                        <div class="metric-label">Best Practices</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value">{{ mobile.seo_score }}</div>
                        <div class="metric-label">SEO Score</div>
                    </div>
                </div>
                <div class="metrics-grid">
                    <div class="metric-card">
                        <div class="metric-value">{{ mobile.lcp }}</div>
                        <div class="metric-label">Largest Contentful Paint</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value">{{ mobile.cls }}</div>
                        <div class="metric-label">Cumulative Layout Shift</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value">{{ mobile.speed_index }}</div>
                        <div class="metric-label">Speed Index</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value">{{ mobile.total_blocking_time }}</div>
                        <div class="metric-label">Total Blocking Time</div>
                    </div>
                </div>
            </div>
            
            <div class="section">
                <h2>💻 Desktop Performance</h2>
                <div class="metrics-grid">
                    <div class="metric-card">
                        <div class="metric-value">{{ desktop.performance_score }}</div>
                        <div class="metric-label">Performance Score</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value">{{ desktop.accessibility_score }}</div>
                        <div class="metric-label">Accessibility</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value">{{ desktop.best_practices_score }}</div>
                        <div class="metric-label">Best Practices</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value">{{ desktop.seo_score }}</div>
                        <div class="metric-label">SEO Score</div>
                    </div>
                </div>
                <div class="metrics-grid">
                    <div class="metric-card">
                        <div class="metric-value">{{ desktop.lcp }}</div>
                        <div class="metric-label">Largest Contentful Paint</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value">{{ desktop.cls }}</div>
                        <div class="metric-label">Cumulative Layout Shift</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value">{{ desktop.speed_index }}</div>
                        <div class="metric-label">Speed Index</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value">{{ desktop.total_blocking_time }}</div>
                        <div class="metric-label">Total Blocking Time</div>
                    </div>
                </div>
            </div>
            
            <div class="section">
                <h2>🔧 Top Recommendations</h2>
                <div class="recommendations">
                    <ol>
                        <li><strong>Convert large images to WebP/AVIF and enable lazy loading</strong> - Reduce image payload and improve loading times</li>
                        <li><strong>Enable Brotli/gzip compression and cache-control headers</strong> - Compress text-based resources and leverage browser caching</li>
                        <li><strong>Defer non-critical JS & inline critical CSS</strong> - Optimize resource loading priority for above-the-fold content</li>
                        <li><strong>Use font-display: swap and preconnect to external fonts</strong> - Prevent render-blocking font loading</li>
                        <li><strong>Implement CDN for static assets</strong> - Reduce Time to First Byte (TTFB) with content delivery networks</li>
                    </ol>
                </div>
            </div>
            
            <div class="section">
                <h2>📋 Technical Details</h2>
                <div class="metrics-grid">
                    <div class="metric-card">
                        <div class="metric-value">{{ mobile.total_bytes }}</div>
                        <div class="metric-label">Mobile Total Size</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value">{{ desktop.total_bytes }}</div>
                        <div class="metric-label">Desktop Total Size</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value">{{ mobile.requests }}</div>
                        <div class="metric-label">Mobile Requests</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value">{{ desktop.requests }}</div>
                        <div class="metric-label">Desktop Requests</div>
                    </div>
                </div>
            </div>
            
            <div class="section">
                <h2>📄 Raw Data Sample</h2>
                <div class="json-snippet">{{ json_data }}</div>
            </div>
        </div>
        
        <div class="footer">
            <p>Generated by Eduminatti PageSpeed Audit Tool | Mode B: API → Branded PDF</p>
        </div>
    </div>
</body>
</html>'''
    
    env = Environment(loader=FileSystemLoader('.'), autoescape=select_autoescape(['html']))
    template = env.from_string(template_str)
    
    # Prepare JSON data snippet
    json_data = json.dumps({
        'mobile': mobile_metrics,
        'desktop': desktop_metrics
    }, indent=2)
    
    html_content = template.render(
        url=TARGET_URL,
        timestamp=datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        mobile=mobile_metrics,
        desktop=desktop_metrics,
        json_data=json_data
    )
    
    return html_content

def main():
    """Main execution function"""
    try:
        print("🚀 Starting Eduminatti PageSpeed Audit...")
        
        # Validate environment
        validate_environment()
        print(f"📍 Target URL: {TARGET_URL}")
        
        # Create screenshots directory
        Path('screenshots').mkdir(exist_ok=True)
        
        # Fetch data
        mobile_data = fetch_pagespeed_data('mobile')
        desktop_data = fetch_pagespeed_data('desktop')
        
        # Save raw JSON files
        save_json(mobile_data, 'pagespeed_mobile.json')
        save_json(desktop_data, 'pagespeed_desktop.json')
        
        # Extract metrics
        mobile_metrics = extract_metrics(mobile_data)
        desktop_metrics = extract_metrics(desktop_data)
        
        # Generate audit summary
        generate_audit_summary(mobile_metrics, desktop_metrics)
        
        # Generate HTML report
        html_content = generate_html_report(mobile_metrics, desktop_metrics)
        
        # Generate PDF
        print('📝 Generating PDF report...')
        HTML(string=html_content).write_pdf(OUT_PDF)
        print(f'✅ Saved PDF: {OUT_PDF}')
        
        # Verify file size
        pdf_size = os.path.getsize(OUT_PDF)
        if pdf_size < 10240:  # 10KB minimum
            print(f'⚠️  Warning: PDF file size ({pdf_size} bytes) is smaller than expected')
        else:
            print(f'📊 PDF size: {pdf_size:,} bytes')
        
        print("\n🎉 Eduminatti PageSpeed Audit completed successfully!")
        print("\n📁 Generated files:")
        print(f"   - {OUT_PDF}")
        print("   - pagespeed_mobile.json")
        print("   - pagespeed_desktop.json")
        print("   - audit_summary.txt")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        raise

if __name__ == '__main__':
    main()