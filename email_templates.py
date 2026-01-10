
def get_reset_password_email_template(reset_link: str, company_name: str = "Bleu Bean Cafe") -> str:
    """
    Generate an HTML email template for password reset
    
    Args:
        reset_link: The reset password link to include in the email
        company_name: The company name to display in the email
        
    Returns:
        HTML string for the email body
    """
    html_template = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <style>
            body {{
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                line-height: 1.6;
                color: #333;
                background: linear-gradient(135deg, #EBF5F6, #abdfe7);
                margin: 0;
                padding: 20px;
            }}
            
            .email-container {{
                max-width: 600px;
                margin: 0 auto;
                background-color: #ffffff;
                border-radius: 20px;
                box-shadow: 0 20px 20px rgba(0, 0, 0, 0.1);
                overflow: hidden;
            }}
            
            .email-header {{
                background: linear-gradient(135deg, #65b2c2, #90bfc7);
                padding: 40px 20px;
                text-align: center;
                color: #ffffff;
            }}
            
            .logo {{
                max-width: 80px;
                height: 80px;
                border-radius: 50%;
                margin: 0 auto 20px;
                display: block;
            }}
            
            .company-name {{
                font-size: 28px;
                font-weight: bold;
                margin: 10px 0;
                color: #ffffff;
            }}
            
            .email-body {{
                padding: 40px 30px;
            }}
            
            .greeting {{
                font-size: 20px;
                font-weight: 600;
                color: #65b2c2;
                margin-bottom: 20px;
            }}
            
            .email-content {{
                color: #555;
                margin-bottom: 30px;
                font-size: 14px;
                line-height: 1.8;
            }}
            
            .email-content p {{
                margin: 10px 0;
            }}
            
            .reset-button {{
                display: inline-block;
                background: linear-gradient(135deg, #65b2c2, #90bfc7);
                color: #ffffff;
                padding: 14px 40px;
                text-decoration: none;
                border-radius: 8px;
                font-weight: 600;
                font-size: 16px;
                margin: 20px 0;
                transition: transform 0.2s, box-shadow 0.2s;
                box-shadow: 0 4px 15px rgba(101, 178, 194, 0.3);
            }}
            
            .reset-button:hover {{
                transform: translateY(-2px);
                box-shadow: 0 6px 20px rgba(101, 178, 194, 0.4);
            }}
            
            .reset-link {{
                word-break: break-all;
                background-color: #f5f5f5;
                padding: 15px;
                border-radius: 6px;
                font-size: 12px;
                color: #65b2c2;
                margin: 20px 0;
                border-left: 4px solid #65b2c2;
            }}
            
            .warning {{
                background-color: #fff3cd;
                border-left: 4px solid #ffc107;
                padding: 15px;
                border-radius: 6px;
                margin: 20px 0;
                font-size: 13px;
                color: #856404;
            }}
            
            .email-footer {{
                background-color: #f9f9f9;
                padding: 20px 30px;
                border-top: 1px solid #e0e0e0;
                text-align: center;
                font-size: 12px;
                color: #999;
            }}
            
            .divider {{
                height: 1px;
                background-color: #e0e0e0;
                margin: 30px 0;
            }}
            
            .button-container {{
                text-align: center;
                margin: 30px 0;
            }}
        </style>
    </head>
    <body>
        <div class="email-container">
            <div class="email-header">
                <img src="http:///bleu-ims-beta.vercel.app/logo.jpg" alt="{company_name} Logo" class="logo">
                <div class="company-name">{company_name}</div>
                <p style="margin: 5px 0; font-size: 14px; opacity: 0.9;">Password Reset Request</p>
            </div>
            
            <div class="email-body">
                <div class="greeting">Password Reset Request</div>
                
                <div class="email-content">
                    <p>Hello,</p>
                    <p>We received a request to reset your password. Click the button below to create a new password:</p>
                </div>
                
                <div class="button-container">
                    <a href="{reset_link}" class="reset-button">Reset Your Password</a>
                </div>
                
                <p style="color: #666; font-size: 13px; text-align: center;">Or copy and paste this link in your browser:</p>
                <div class="reset-link">{reset_link}</div>
                
                <div class="divider"></div>
                
                <div class="warning">
                    <strong>⚠️ Security Notice:</strong> If you did not request this password reset, please ignore this email. Your account remains secure. This link will expire in 15 minutes.
                </div>
                
                <div class="email-content">
                    <p>Best regards,<br><strong>{company_name} Team</strong></p>
                </div>
            </div>
            
            <div class="email-footer">
                <p>&copy; 2026 {company_name}. All rights reserved.</p>
                <p>This is an automated message, please do not reply to this email.</p>
            </div>
        </div>
    </body>
    </html>
    """
    return html_template
