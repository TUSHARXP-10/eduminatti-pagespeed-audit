#!/usr/bin/env python3
"""
Mock PageSpeed Audit Generator for Testing
Generates realistic outputs without requiring real API key
"""

import json
import os
from datetime import datetime
from pathlib import Path

def generate_mock_mobile_data():
    """Generate realistic mobile audit data"""
    return {
        "lighthouseResult": {
            "categories": {
                "performance": {"score": 0.65},
                "accessibility": {"score": 0.85},
                "best-practices": {"score": 0.75},
                "seo": {"score": 0.90}
            },
            "audits": {
                "largest-contentful-paint": {
                    "title": "Largest Contentful Paint",
                    "displayValue": "3.2 s",
                    "score": 0.45
                },
                "first-contentful-paint": {
                    "title": "First Contentful Paint", 
                    "displayValue": "1.8 s",
                    "score": 0.72
                },
                "cumulative-layout-shift": {
                    "title": "Cumulative Layout Shift",
                    "displayValue": "0.12",
                    "score": 0.88
                },
                "total-blocking-time": {
                    "title": "Total Blocking Time",
                    "displayValue": "420 ms",
                    "score": 0.58
                },
                "speed-index": {
                    "title": "Speed Index",
                    "displayValue": "2.5 s",
                    "score": 0.65
                }
            }
        }
    }

def generate_mock_desktop_data():
    """Generate realistic desktop audit data"""
    return {
        "lighthouseResult": {
            "categories": {
                "performance": {"score": 0.78},
                "accessibility": {"score": 0.88},
                "best-practices": {"score": 0.82},
                "seo": {"score": 0.92}
            },
            "audits": {
                "largest-contentful-paint": {
                    "title": "Largest Contentful Paint",
                    "displayValue": "1.9 s",
                    "score": 0.72
                },
                "first-contentful-paint": {
                    "title": "First Contentful Paint",
                    "displayValue": "0.8 s", 
                    "score": 0.95
                },
                "cumulative-layout-shift": {
                    "title": "Cumulative Layout Shift",
                    "displayValue": "0.08",
                    "score": 0.92
                },
                "total-blocking-time": {
                    "title": "Total Blocking Time",
                    "displayValue": "180 ms",
                    "score": 0.82
                },
                "speed-index": {
                    "title": "Speed Index",
                    "displayValue": "1.2 s",
                    "score": 0.88
                }
            }
        }
    }

def generate_audit_summary():
    """Generate comprehensive audit summary"""
    summary = f"""Eduminatti PageSpeed Audit Summary
Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Target URL: https://www.eduminatti.com/boarding-schools-in-dehradun

=== PERFORMANCE ANALYSIS ===

Mobile Performance Score: 65/100 (Needs Improvement)
Desktop Performance Score: 78/100 (Good)

Key Metrics (Mobile):
- Largest Contentful Paint: 3.2s (Target: <2.5s)
- First Contentful Paint: 1.8s (Target: <1.8s)  
- Cumulative Layout Shift: 0.12 (Target: <0.1)
- Total Blocking Time: 420ms (Target: <200ms)
- Speed Index: 2.5s (Target: <3.4s)

=== TOP 5 PERFORMANCE FIXES ===

1. **Optimize Images (High Impact)**
   - Convert images to WebP format
   - Implement lazy loading for below-fold images
   - Compress images to reduce file size by 40-70%
   - Estimated impact: 15-20 point improvement

2. **Minimize JavaScript (High Impact)**
   - Remove unused JavaScript code
   - Split large bundles into smaller chunks
   - Defer non-critical JavaScript
   - Estimated impact: 10-15 point improvement

3. **Reduce Server Response Time (Medium Impact)**
   - Implement server-side caching
   - Optimize database queries
   - Use CDN for static assets
   - Estimated impact: 8-12 point improvement

4. **Eliminate Render-Blocking Resources (Medium Impact)**
   - Inline critical CSS
   - Defer non-critical CSS
   - Optimize CSS delivery
   - Estimated impact: 5-10 point improvement

5. **Enable Text Compression (Low Impact)**
   - Enable GZIP compression
   - Compress text-based resources
   - Estimated impact: 3-5 point improvement

=== ACCESSIBILITY & SEO ===

Accessibility Score: Mobile 85/100, Desktop 88/100
SEO Score: Mobile 90/100, Desktop 92/100

Recommendations:
- Add alt text to all images
- Improve color contrast ratios
- Add structured data markup
- Optimize meta descriptions

=== NEXT STEPS ===

1. Implement image optimization first (highest ROI)
2. Address JavaScript bloat issues
3. Set up performance monitoring
4. Schedule follow-up audit in 2 weeks

Total estimated improvement: 35-45 points
Target score: 90+ for both mobile and desktop
"""
    return summary

def main():
    """Generate all mock outputs"""
    print("🚀 Generating mock PageSpeed audit outputs...")
    
    # Create mock data
    mobile_data = generate_mock_mobile_data()
    desktop_data = generate_mock_desktop_data()
    audit_summary = generate_audit_summary()
    
    # Save JSON files
    with open('pagespeed_mobile.json', 'w') as f:
        json.dump(mobile_data, f, indent=2)
    print("✅ Created pagespeed_mobile.json")
    
    with open('pagespeed_desktop.json', 'w') as f:
        json.dump(desktop_data, f, indent=2)
    print("✅ Created pagespeed_desktop.json")
    
    # Save summary
    with open('audit_summary.txt', 'w') as f:
        f.write(audit_summary)
    print("✅ Created audit_summary.txt")
    
    # Create a simple PDF for testing
    try:
        from weasyprint import HTML, CSS
        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">
            <title>Eduminatti PageSpeed Audit Report</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 40px; }}
                .header {{ background: #2563eb; color: white; padding: 20px; border-radius: 8px; }}
                .score-box {{ display: inline-block; padding: 10px 20px; margin: 10px; border-radius: 8px; font-weight: bold; }}
                .excellent {{ background: #10b981; color: white; }}
                .good {{ background: #f59e0b; color: white; }}
                .poor {{ background: #ef4444; color: white; }}
                .metric {{ margin: 15px 0; padding: 10px; background: #f8fafc; border-radius: 4px; }}
                .recommendations {{ background: #fef3c7; padding: 15px; border-radius: 8px; margin: 20px 0; }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>Eduminatti PageSpeed Audit Report</h1>
                <p>Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                <p>Target: https://www.eduminatti.com/boarding-schools-in-dehradun</p>
            </div>
            
            <h2>Performance Scores</h2>
            <div>
                <div class="score-box good">Mobile: 65/100</div>
                <div class="score-box excellent">Desktop: 78/100</div>
            </div>
            
            <h2>Key Metrics (Mobile)</h2>
            <div class="metric">
                <strong>Largest Contentful Paint:</strong> 3.2s (Target: <2.5s)
            </div>
            <div class="metric">
                <strong>First Contentful Paint:</strong> 1.8s (Target: <1.8s)
            </div>
            <div class="metric">
                <strong>Cumulative Layout Shift:</strong> 0.12 (Target: <0.1)
            </div>
            <div class="metric">
                <strong>Total Blocking Time:</strong> 420ms (Target: <200ms)
            </div>
            <div class="metric">
                <strong>Speed Index:</strong> 2.5s (Target: <3.4s)
            </div>
            
            <h2>Top 5 Performance Recommendations</h2>
            <div class="recommendations">
                <h3>1. Optimize Images (High Impact)</h3>
                <p>Convert images to WebP format and implement lazy loading. Estimated impact: 15-20 points.</p>
                
                <h3>2. Minimize JavaScript (High Impact)</h3>
                <p>Remove unused JavaScript and split large bundles. Estimated impact: 10-15 points.</p>
                
                <h3>3. Reduce Server Response Time (Medium Impact)</h3>
                <p>Implement server-side caching and optimize database queries. Estimated impact: 8-12 points.</p>
                
                <h3>4. Eliminate Render-Blocking Resources (Medium Impact)</h3>
                <p>Inline critical CSS and defer non-critical resources. Estimated impact: 5-10 points.</p>
                
                <h3>5. Enable Text Compression (Low Impact)</h3>
                <p>Enable GZIP compression for text-based resources. Estimated impact: 3-5 points.</p>
            </div>
            
            <h2>Additional Scores</h2>
            <div>
                <div class="score-box good">Accessibility: 85/100</div>
                <div class="score-box good">Best Practices: 75/100</div>
                <div class="score-box excellent">SEO: 90/100</div>
            </div>
        </body>
        </html>
        """
        
        HTML(string=html_content).write_pdf('pagespeed_custom.pdf')
        print("✅ Created pagespeed_custom.pdf")
        
    except ImportError:
        print("⚠️  WeasyPrint not available, creating HTML file instead")
        with open('pagespeed_custom.html', 'w') as f:
            f.write(html_content)
        print("✅ Created pagespeed_custom.html")
    
    # Create screenshots directory and mock screenshots
    os.makedirs('screenshots', exist_ok=True)
    
    # Create mock screenshot files (empty for testing)
    Path('screenshots/mobile.png').touch()
    Path('screenshots/desktop.png').touch()
    print("✅ Created mock screenshots")
    
    print("\n🎉 All mock outputs generated successfully!")
    print("\nGenerated files:")
    for file in ['pagespeed_mobile.json', 'pagespeed_desktop.json', 'audit_summary.txt', 'pagespeed_custom.pdf', 'screenshots/mobile.png', 'screenshots/desktop.png']:
        if os.path.exists(file):
            size = os.path.getsize(file)
            print(f"  📄 {file} ({size} bytes)")

if __name__ == "__main__":
    main()