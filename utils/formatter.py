def format_script(raw_text):
    formatted = "\n" + "="*50 + "\n"
    formatted += "🎬 PERSONALIZED DOCUMENTARY SCRIPT\n"
    formatted += "="*50 + "\n\n"
    formatted += raw_text.strip()
    formatted += "\n\n" + "="*50
    formatted += "\nEnd of Script\n"
    formatted += "="*50
    return formatted
