from typing import List

def process_links(links_text: str) -> List[str]:
    if not links_text.strip():
        return []
    
    links = [link.strip() for link in links_text.split('\n') if link.strip()]
    processed_links = []
    
    for link in links:
        if 'figma.com' in link:
            processed_links.append(f"Figma Design: {link}")
        elif 'dribbble.com' in link:
            processed_links.append(f"Dribbble Reference: {link}")
        elif 'behance.net' in link:
            processed_links.append(f"Behance Project: {link}")
        else:
            processed_links.append(f"Reference Link: {link}")
    
    return processed_links

