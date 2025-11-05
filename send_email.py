#!/usr/bin/env python3
"""
Eduminatti Email Sender
Automated email delivery for PageSpeed audit reports
Sends the generated PDF and JSON files to assignmenttask360@gmail.com
"""

import os
import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from pathlib import Path
import mimetypes

def validate_environment():
    """Validate required email environment variables"""
    required_vars = ['EMAIL_FROM', 'SMTP_SERVER', 'SMTP_PORT', 'SMTP_USER', 'SMTP_PASS']
    missing_vars = [var for var in required_vars if not os.getenv(var)]
    
    if missing_vars:
        raise ValueError(f"Missing required environment variables: {', '.join(missing_vars)}")
    
    return True

def create_email_message(to_email, subject, body, attachments=None):
    """Create email message with attachments"""
    msg = MIMEMultipart()
    msg['From'] = os.getenv('EMAIL_FROM')
    msg['To'] = to_email
    msg['Subject'] = subject
    
    # Add email body
    msg.attach(MIMEText(body, 'plain'))
    
    # Add attachments if provided
    if attachments:
        for file_path in attachments:
            if Path(file_path).exists():
                try:
                    # Determine MIME type
                    mime_type, _ = mimetypes.guess_type(file_path)
                    if mime_type is None:
                        mime_type = 'application/octet-stream'
                    
                    main_type, sub_type = mime_type.split('/', 1)
                    
                    # Read file content
                    with open(file_path, 'rb') as f:
                        file_data = f.read()
                    
                    # Create attachment
                    attachment = MIMEBase(main_type, sub_type)
                    attachment.set_payload(file_data)
                    encoders.encode_base64(attachment)
                    
                    # Add header
                    filename = Path(file_path).name
                    attachment.add_header(
                        'Content-Disposition',
                        f'attachment; filename="{filename}"'
                    )
                    
                    msg.attach(attachment)
                    print(f"📎 Attached: {filename}")
                    
                except Exception as e:
                    print(f"⚠️  Failed to attach {file_path}: {e}")
            else:
                print(f"⚠️  File not found: {file_path}")
    
    return msg

def send_email_smtp(msg):
    """Send email using SMTP"""
    smtp_server = os.getenv('SMTP_SERVER')
    smtp_port = int(os.getenv('SMTP_PORT'))
    smtp_user = os.getenv('SMTP_USER')
    smtp_pass = os.getenv('SMTP_PASS')
    
    try:
        # Create secure context
        context = ssl.create_default_context()
        
        # Connect to server
        print(f"🔌 Connecting to SMTP server: {smtp_server}:{smtp_port}")
        
        if smtp_port == 465:  # SSL
            with smtplib.SMTP_SSL(smtp_server, smtp_port, context=context) as server:
                server.login(smtp_user, smtp_pass)
                server.send_message(msg)
        else:  # STARTTLS
            with smtplib.SMTP(smtp_server, smtp_port) as server:
                server.starttls(context=context)
                server.login(smtp_user, smtp_pass)
                server.send_message(msg)
        
        print("✅ Email sent successfully!")
        return True
        
    except smtplib.SMTPAuthenticationError as e:
        print(f"❌ SMTP Authentication failed: {e}")
        raise
    except smtplib.SMTPException as e:
        print(f"❌ SMTP Error: {e}")
        raise
    except Exception as e:
        print(f"❌ Failed to send email: {e}")
        raise

def generate_email_content(target_url, mobile_score, desktop_score):
    """Generate email content for the audit report"""
    body = f"""Dear Eduminatti Team,

Please find attached the latest PageSpeed Insights audit report for your website.

📊 AUDIT SUMMARY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Target URL: {target_url}
Audit Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

📱 Mobile Performance Score: {mobile_score}/100
💻 Desktop Performance Score: {desktop_score}/100

📁 ATTACHED FILES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• pagespeed_custom.pdf - Complete branded audit report
• pagespeed_mobile.json - Raw mobile audit data
• pagespeed_desktop.json - Raw desktop audit data
• audit_summary.txt - Quick summary and recommendations

🔧 KEY RECOMMENDATIONS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. Optimize images (convert to WebP/AVIF, enable lazy loading)
2. Enable compression and caching headers
3. Defer non-critical JavaScript and inline critical CSS
4. Optimize font loading with font-display: swap
5. Implement CDN for static assets

The detailed analysis and actionable recommendations are included in the PDF report.

If you have any questions about the audit results or need help implementing the recommendations, please don't hesitate to reach out.

Best regards,
Eduminatti PageSpeed Audit Tool
Automated Performance Analysis System

---
This email was generated automatically by the Eduminatti PageSpeed Audit system.
For technical support, please contact the development team.
"""
    
    return body

def main():
    """Main function to send audit report email"""
    try:
        print("📧 Starting Eduminatti email delivery...")
        
        # Validate environment
        validate_environment()
        
        # Configuration
        to_email = "assignmenttask360@gmail.com"
        subject = "Web Development Internship - Eduminatti PageSpeed Audit Report"
        
        # Get target URL from environment or use default
        target_url = os.getenv('TARGET_URL', 'https://www.eduminatti.com/boarding-schools-in-dehradun')
        
        # Try to extract scores from audit summary
        mobile_score = "N/A"
        desktop_score = "N/A"
        
        try:
            if Path('audit_summary.txt').exists():
                with open('audit_summary.txt', 'r') as f:
                    content = f.read()
                    # Extract scores from summary
                    import re
                    mobile_match = re.search(r'Mobile Score: (\d+)', content)
                    desktop_match = re.search(r'Desktop Score: (\d+)', content)
                    
                    if mobile_match:
                        mobile_score = mobile_match.group(1)
                    if desktop_match:
                        desktop_score = desktop_match.group(1)
        except Exception as e:
            print(f"⚠️  Could not extract scores: {e}")
        
        # Generate email content
        body = generate_email_content(target_url, mobile_score, desktop_score)
        
        # Define attachments
        attachments = [
            'pagespeed_custom.pdf',
            'pagespeed_mobile.json',
            'pagespeed_desktop.json',
            'audit_summary.txt'
        ]
        
        # Filter existing attachments
        existing_attachments = [f for f in attachments if Path(f).exists()]
        
        if not existing_attachments:
            print("⚠️  No audit files found to attach")
            return False
        
        print(f"📎 Preparing to attach {len(existing_attachments)} files:")
        for file in existing_attachments:
            print(f"   - {file}")
        
        # Create email message
        msg = create_email_message(to_email, subject, body, existing_attachments)
        
        # Send email
        success = send_email_smtp(msg)
        
        if success:
            print("🎉 Email delivery completed successfully!")
            
            # Save EML file as backup
            eml_filename = f"submission_email_{datetime.now().strftime('%Y%m%d_%H%M%S')}.eml"
            with open(eml_filename, 'w') as f:
                f.write(msg.as_string())
            print(f"💾 Saved email backup: {eml_filename}")
            
        return success
        
    except Exception as e:
        print(f"❌ Email delivery failed: {e}")
        return False

if __name__ == '__main__':
    from datetime import datetime
    
    success = main()
    exit(0 if success else 1)