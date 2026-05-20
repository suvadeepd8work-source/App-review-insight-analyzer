import os
from email.message import EmailMessage

try:
    import markdown
    HAS_MARKDOWN = True
except ImportError:
    HAS_MARKDOWN = False

def draft_email(markdown_content, date_str, receiver_name=None):
    msg = EmailMessage()
    msg['Subject'] = f"GROWW Weekly Pulse [{date_str}]"
    
    greeting = f"Hi {receiver_name},\n\n" if receiver_name else "Hi,\n\n"
    personalized_content = greeting + markdown_content
    
    if HAS_MARKDOWN:
        html_content = markdown.markdown(personalized_content)
        
        # Add some basic styling
        styled_html = f"""
        <html>
          <head>
            <style>
              body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
              h1, h2, h3 {{ color: #2c3e50; }}
              blockquote {{ border-left: 4px solid #ccc; margin: 1.5em 10px; padding: 0.5em 10px; background-color: #f9f9f9; }}
            </style>
          </head>
          <body>
            {html_content}
          </body>
        </html>
        """
        msg.set_content(personalized_content) # text fallback
        msg.add_alternative(styled_html, subtype='html')
    else:
        msg.set_content(personalized_content)
        
    return msg
