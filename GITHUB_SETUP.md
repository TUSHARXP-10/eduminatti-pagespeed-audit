# 🚀 GitHub Setup Guide for Eduminatti PageSpeed Audit

## 📋 Quick GitHub Setup Steps

### 1. Create GitHub Repository

1. Go to https://github.com/new
2. **Repository name:** `eduminatti-pagespeed-audit`
3. **Description:** `Automated PageSpeed Insights audit system with PDF reporting and email delivery`
4. **Set as Public** (recommended)
5. **Don't initialize with README** (we already have one)
6. Click **Create repository**

### 2. Connect Local Repository

```bash
# Replace YOUR_USERNAME with your actual GitHub username
git remote set-url origin https://github.com/YOUR_USERNAME/eduminatti-pagespeed-audit.git

# Push to GitHub
git branch -M main
git push -u origin main
```

### 3. Configure GitHub Secrets

Go to: `Settings → Secrets and variables → Actions → New repository secret`

**Required Secrets:**

| Secret Name | Description | Example |
|-------------|-------------|---------|
| `PSI_API_KEY` | Google PageSpeed Insights API key | `AIzaSyA...` |
| `SMTP_USER` | Email username | `your-email@gmail.com` |
| `SMTP_PASS` | Email password/app password | `your-app-password` |
| `RECIPIENT_EMAIL` | Where to send audit reports | `assignmenttask360@gmail.com` |

**Optional Secrets:**
- `TARGET_URL` - Override default URL
- `EMAIL_FROM` - Override sender email
- `SMTP_SERVER` - Override SMTP server
- `SMTP_PORT` - Override SMTP port

### 4. Test GitHub Actions

1. Go to **Actions** tab in your repository
2. Click **"PageSpeed Audit Workflow"**
3. Click **"Run workflow"** → **"Run workflow"**
4. Monitor the workflow run

### 5. Verify Workflow Success

After the workflow completes, check:
- ✅ Workflow shows green checkmark
- ✅ Artifacts uploaded (PDF, JSON files)
- ✅ Email sent (if SMTP configured)
- ✅ No errors in workflow logs

## 🔧 Manual Testing Commands

### Test with Mock Data
```powershell
python generate_mock_outputs.py
python send_email.py
```

### Test with Real API
```powershell
$env:PSI_API_KEY = "your-real-api-key"
$env:TARGET_URL = "https://www.eduminatti.com"
python api_to_pdf.py
```

## 📊 Expected Outputs

After successful run, you'll find:
- `pagespeed_custom.pdf` - Branded audit report
- `pagespeed_mobile.json` - Mobile performance data
- `pagespeed_desktop.json` - Desktop performance data
- `audit_summary.txt` - Quick summary and recommendations

## 🐳 Docker Deployment on GitHub

The workflow automatically:
1. Builds Docker image
2. Runs audit in container
3. Uploads artifacts
4. Sends email notifications

## 🚨 Troubleshooting

### Common Issues:

1. **API Key Invalid**
   - Verify PageSpeed Insights API key
   - Check API quota limits
   - Ensure billing is enabled

2. **Email Not Sending**
   - Verify SMTP credentials
   - Check firewall/port blocking
   - Use app-specific passwords for Gmail

3. **Workflow Fails**
   - Check GitHub Secrets configuration
   - Review workflow logs
   - Verify file permissions

### Debug Commands:
```bash
# Check Git status
git status

# View workflow logs
git log --oneline -10

# Test Docker locally
docker build -t eduminatti-pagespeed .
docker run --rm -e PSI_API_KEY="test" eduminatti-pagespeed
```

## 📞 Support

For issues:
1. Check `audit_verification_report.txt`
2. Review GitHub Actions logs
3. Test with mock data first
4. Verify all secrets are set

---

**Ready to deploy!** 🎉

Your Eduminatti PageSpeed audit tool is production-ready and waiting for GitHub integration.