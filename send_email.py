#!/usr/bin/env python3
"""
Eduminatti Email Sender - Enhanced Version
Automated email delivery for PageSpeed audit reports with retry logic and comprehensive logging
Sends the generated PDF and JSON files to assignmenttask360@gmail.com
"""

import os
import smtplib
import ssl
import time
import logging
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from pathlib import Path
import mimetypes
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('email_delivery.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class EmailDeliveryError(Exception):
    """Custom exception for email delivery failures"""
    pass

def validate_environment():
    """Validate required email environment variables"""
    required_vars = ['EMAIL_FROM', 'SMTP_SERVER', 'SMTP_PORT', 'SMTP_USER', 'SMTP_PASS']
    missing_vars = [var for var in required_vars if not os.getenv(var)]
    
    if missing_vars:
        error_msg = f"Missing required environment variables: {', '.join(missing_vars)}"
        logger.error(error_msg)
        raise ValueError(error_msg)
    
    logger.info("Environment variables validated successfully")
    return True

def create_email_message(to_email, subject, body, attachments=None):
    """Create email message with attachments"""
    try:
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
                        logger.info(f"📎 Attached: {filename} ({len(file_data)} bytes)")
                        
                    except Exception as e:
                        logger.error(f"⚠️  Failed to attach {file_path}: {e}")
                        continue
                else:
                    logger.warning(f"⚠️  File not found: {file_path}")
        
        logger.info("✅ Email message created successfully")
        return msg
        
    except Exception as e:
        logger.error(f"❌ Failed to create email message: {e}")
        raise EmailDeliveryError(f"Message creation failed: {e}")

def send_email_with_retry(msg, max_retries=3, retry_delay=5):
    """Send email with retry logic and exponential backoff"""
    smtp_server = os.getenv('SMTP_SERVER')
    smtp_port = int(os.getenv('SMTP_PORT'))
    smtp_user = os.getenv('SMTP_USER')
    smtp_pass = os.getenv('SMTP_PASS')
    
    for attempt in range(1, max_retries + 1):
        try:
            logger.info(f"📤 Sending email (attempt {attempt}/{max_retries})...")
            
            # Create secure context
            context = ssl.create_default_context()
            
            # Connect to server
            logger.info(f"🔌 Connecting to SMTP server: {smtp_server}:{smtp_port}")
            
            if smtp_port == 465:  # SSL
                with smtplib.SMTP_SSL(smtp_server, smtp_port, context=context, timeout=30) as server:
                    server.set_debuglevel(0)  # Set to 1 for verbose SMTP debugging
                    server.login(smtp_user, smtp_pass)
                    server.send_message(msg)
            else:  # STARTTLS
                with smtplib.SMTP(smtp_server, smtp_port, timeout=30) as server:
                    server.set_debuglevel(0)
                    server.starttls(context=context)
                    server.login(smtp_user, smtp_pass)
                    server.send_message(msg)
            
            logger.info("✅ Email sent successfully!")
            return True
            
        except smtplib.SMTPAuthenticationError as e:
            logger.error(f"❌ SMTP Authentication failed on attempt {attempt}: {e}")
            if attempt == max_retries:
                raise EmailDeliveryError(f"Authentication failed after {max_retries} attempts: {e}")
            
        except (smtplib.SMTPException, socket.timeout, socket.error) as e:
            logger.warning(f"⚠️  SMTP error on attempt {attempt}: {e}")
            if attempt == max_retries:
                raise EmailDeliveryError(f"SMTP error after {max_retries} attempts: {e}")
            
        except Exception as e:
            logger.error(f"❌ Unexpected error on attempt {attempt}: {e}")
            if attempt == max_retries:
                raise EmailDeliveryError(f"Unexpected error after {max_retries} attempts: {e}")
        
        # Wait before retry (exponential backoff)
        if attempt < max_retries:
            wait_time = retry_delay * (2 ** (attempt - 1))
            logger.info(f"⏳ Waiting {wait_time} seconds before retry...")
            time.sleep(wait_time)
    
    return False

def extract_audit_scores():
    """Extract scores from audit summary file"""
    mobile_score = "N/A"
    desktop_score = "N/A"
    
    try:
        if Path('audit_summary.txt').exists():
            with open('audit_summary.txt', 'r') as f:
                content = f.read()
                
                # Multiple pattern attempts for flexibility
                patterns = [
                    (r'Mobile Score: (\d+)', r'Desktop Score: (\d+)'),
                    (r'Mobile performance score: (\d+)', r'Desktop performance score: (\d+)'),
                    (r'Mobile: (\d+)', r'Desktop: (\d+)'),
                    (r'📱 Mobile Performance Score: (\d+)', r'💻 Desktop Performance Score: (\d+)')
                ]
                
                for mobile_pattern, desktop_pattern in patterns:
                    mobile_match = re.search(mobile_pattern, content, re.IGNORECASE)
                    desktop_match = re.search(desktop_pattern, content, re.IGNORECASE)
                    
                    if mobile_match and desktop_match:
                        mobile_score = mobile_match.group(1)
                        desktop_score = desktop_match.group(1)
                        break
                
                logger.info(f"📊 Extracted scores - Mobile: {mobile_score}, Desktop: {desktop_score}")
                
    except Exception as e:
        logger.warning(f"⚠️  Could not extract scores: {e}")
    
    return mobile_score, desktop_score

def generate_email_content(target_url, mobile_score, desktop_score):
    """Generate email content for the audit report"""
    try:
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
        
        logger.info("✅ Email content generated successfully")
        return body
        
    except Exception as e:
        logger.error(f"❌ Failed to generate email content: {e}")
        raise EmailDeliveryError(f"Content generation failed: {e}")

def save_email_backup(msg):
    """Save email as EML file for backup/debugging"""
    try:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        eml_filename = f"submission_email_{timestamp}.eml"
        
        with open(eml_filename, 'w', encoding='utf-8') as f:
            f.write(msg.as_string())
        
        logger.info(f"💾 Saved email backup: {eml_filename}")
        return eml_filename
        
    except Exception as e:
        logger.warning(f"⚠️  Could not save email backup: {e}")
        return None

def validate_attachments(attachment_list):
    """Validate that attachments exist and are readable"""
    valid_attachments = []
    
    for file_path in attachment_list:
        file_path = Path(file_path)
        
        if not file_path.exists():
            logger.warning(f"⚠️  File not found: {file_path}")
            continue
            
        if not file_path.is_file():
            logger.warning(f"⚠️  Not a file: {file_path}")
            continue
            
        if file_path.stat().st_size == 0:
            logger.warning(f"⚠️  Empty file: {file_path}")
            continue
            
        try:
            # Test file readability
            with open(file_path, 'rb') as f:
                f.read(1)
            valid_attachments.append(str(file_path))
            logger.info(f"✅ Validated attachment: {file_path.name}")
            
        except Exception as e:
            logger.error(f"❌ Cannot read file {file_path}: {e}")
            continue
    
    return valid_attachments

def main():
    """Main function to send audit report email with enhanced error handling"""
    start_time = time.time()
    
    try:
        logger.info("📧 Starting Eduminatti email delivery...")
        
        # Validate environment
        validate_environment()
        
        # Configuration
        to_email = os.getenv('RECIPIENT_EMAIL', 'assignmenttask360@gmail.com')
        subject = "Web Development Internship - Eduminatti PageSpeed Audit Report"
        
        # Get target URL from environment or use default
        target_url = os.getenv('TARGET_URL', 'https://www.eduminatti.com/boarding-schools-in-dehradun')
        
        # Extract scores from audit summary
        mobile_score, desktop_score = extract_audit_scores()
        
        # Generate email content
        body = generate_email_content(target_url, mobile_score, desktop_score)
        
        # Define and validate attachments
        requested_attachments = [
            'pagespeed_custom.pdf',
            'pagespeed_mobile.json',
            'pagespeed_desktop.json',
            'audit_summary.txt'
        ]
        
        valid_attachments = validate_attachments(requested_attachments)
        
        if not valid_attachments:
            error_msg = "No valid audit files found to attach"
            logger.error(error_msg)
            raise EmailDeliveryError(error_msg)
        
        logger.info(f"📎 Preparing to attach {len(valid_attachments)} files:")
        for file_path in valid_attachments:
            logger.info(f"   - {Path(file_path).name}")
        
        # Create email message
        msg = create_email_message(to_email, subject, body, valid_attachments)
        
        # Send email with retry logic
        success = send_email_with_retry(msg)
        
        if success:
            logger.info("🎉 Email delivery completed successfully!")
            
            # Save EML file as backup
            backup_file = save_email_backup(msg)
            if backup_file:
                logger.info(f"📧 Email backup saved: {backup_file}")
            
            # Log summary statistics
            elapsed_time = time.time() - start_time
            total_attachments = len(valid_attachments)
            total_size = sum(Path(f).stat().st_size for f in valid_attachments)
            
            logger.info(f"📊 Email delivery summary:")
            logger.info(f"   - Recipient: {to_email}")
            logger.info(f"   - Attachments: {total_attachments} files")
            logger.info(f"   - Total size: {total_size:,} bytes")
            logger.info(f"   - Elapsed time: {elapsed_time:.2f} seconds")
            
        return success
        
    except EmailDeliveryError as e:
        logger.error(f"❌ Email delivery failed: {e}")
        return False
        
    except Exception as e:
        logger.error(f"❌ Unexpected error in email delivery: {e}", exc_info=True)
        return False

if __name__ == '__main__':
    import re
    import socket
    
    success = main()
    exit_code = 0 if success else 1
    
    if not success:
        logger.error(f"Email delivery failed with exit code {exit_code}")
    
    exit(exit_code)