# 🚀 Eduminatti PageSpeed Audit Tool

Automated PageSpeed Insights audit system with PDF reporting, email delivery, and CI/CD integration for Eduminatti's website performance monitoring.

## 🎯 Features

- **Automated PageSpeed Audits** - Mobile & Desktop performance analysis
- **Professional PDF Reports** - Branded reports with visual charts and recommendations
- **Email Delivery** - Automated email with audit results and attachments
- **CI/CD Integration** - GitHub Actions workflow for scheduled audits
- **Docker Support** - Containerized deployment ready
- **Mock Data Generator** - Test functionality without API keys

## 📋 Quick Start

### Local Development

1. **Clone & Setup**
   ```bash
   git clone <your-repo-url>
   cd eduminatti-pagespeed-audit
   pip install -r requirements.txt
   ```

2. **Run with Real API Key**
   ```powershell
   $env:PSI_API_KEY = "your-actual-api-key"
   $env:TARGET_URL = "https://www.eduminatti.com/boarding-schools-in-dehradun"
   python api_to_pdf.py
   ```

3. **Test with Mock Data**
   ```powershell
   python generate_mock_outputs.py
   ```

### Email Configuration

```powershell
$env:EMAIL_FROM = "your-email@gmail.com"
$env:RECIPIENT_EMAIL = "assignmenttask360@gmail.com"
$env:SMTP_SERVER = "smtp.gmail.com"
$env:SMTP_PORT = "587"
$env:SMTP_USER = "your-email@gmail.com"
$env:SMTP_PASS = "your-app-password"
python send_email.py
```

## 📊 Output Files

| File | Description | Size |
|------|-------------|------|
| `pagespeed_custom.pdf` | Branded audit report | 15KB+ |
| `pagespeed_mobile.json` | Raw mobile data | 1KB+ |
| `pagespeed_desktop.json` | Raw desktop data | 1KB+ |
| `audit_summary.txt` | Quick summary & fixes | 2KB+ |

## 🐳 Docker Deployment

```bash
# Build image
docker build -t eduminatti-pagespeed .

# Run with environment variables
docker run -e PSI_API_KEY="your-key" \
           -e TARGET_URL="https://www.eduminatti.com" \
           -e RECIPIENT_EMAIL="your-email@domain.com" \
           eduminatti-pagespeed
```

## 🔄 GitHub Actions CI/CD

Automated workflow runs on:
- **Push to main branch**
- **Daily at 9 AM UTC** (schedule)
- **Manual trigger**

**Required Secrets:**
- `PSI_API_KEY` - Google PageSpeed Insights API key
- `SMTP_USER` - Email username
- `SMTP_PASS` - Email password/app password

## 📧 Email Template

The `submission_email.eml` template includes:
- Professional greeting
- Audit summary
- Key recommendations
- All 4 attachments (PDF + JSON files + summary)

## 🔧 Project Structure

```
├── api_to_pdf.py              # Main audit script
├── send_email.py              # Email delivery
├── generate_mock_outputs.py   # Test data generator
├── submission_email.eml        # Email template
├── requirements.txt            # Python dependencies
├── Dockerfile                  # Container setup
├── .github/workflows/          # CI/CD workflows
│   └── pagespeed.yml          # GitHub Action
└── screenshots/               # Visual assets
    ├── desktop.png
    └── mobile.png
```

## 🎯 Usage Examples

### Basic Audit
```python
# Generate audit and PDF report
python api_to_pdf.py
```

### Send Results via Email
```python
# After generating audit files
python send_email.py
```

### Generate Test Data
```python
# Create mock outputs for testing
python generate_mock_outputs.py
```

## 📈 Sample Audit Results

**Mobile Performance:** 65/100 (Needs Improvement)  
**Desktop Performance:** 78/100 (Good)  
**Accessibility:** 85-88/100  
**SEO:** 90-92/100  

**Top Recommendations:**
1. Optimize images (Estimated: +15 points)
2. Minimize main-thread work (Estimated: +10 points)
3. Reduce unused JavaScript (Estimated: +8 points)
4. Eliminate render-blocking resources (Estimated: +7 points)
5. Properly size images (Estimated: +5 points)

## 🔐 Security Notes

- Never commit API keys or SMTP credentials
- Use GitHub Secrets for sensitive data
- Consider using app passwords for email
- Enable 2FA on email accounts

## 🚀 Deployment Checklist

- [ ] Set up GitHub repository
- [ ] Configure GitHub Secrets
- [ ] Test with mock data
- [ ] Add real API key
- [ ] Configure email settings
- [ ] Test Docker build
- [ ] Enable GitHub Actions
- [ ] Schedule regular audits

## 📞 Support

For issues or questions:
- Check the verification report: `audit_verification_report.txt`
- Review GitHub Actions logs
- Test with mock data first
- Verify API key validity

---

**Built for Eduminatti** - Optimizing educational platform performance 🎓