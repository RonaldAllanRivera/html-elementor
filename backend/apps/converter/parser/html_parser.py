from bs4 import BeautifulSoup
import re


class HTMLParser:
    """
    Parse HTML files and extract content for Elementor conversion.
    Based on proven patterns from GaitBeacon/Solar Poles conversions.
    """
    
    def __init__(self, html_content):
        self.soup = BeautifulSoup(html_content, 'html.parser')
        self.parsed_data = {
            'hero': None,
            'sections': [],
            'headings': [],
            'text_blocks': [],
            'buttons': [],
            'tables': [],
            'card_grids': []
        }
    
    def parse(self):
        """Main parsing method"""
        self._parse_hero()
        self._parse_sections()
        self._parse_card_grids()
        self._parse_tables()
        return self.parsed_data
    
    def _parse_hero(self):
        """Extract hero section content"""
        hero = self.soup.find(['section', 'div'], class_=re.compile(r'hero', re.I))
        if not hero:
            return
        
        h1 = hero.find('h1')
        p = hero.find('p')
        buttons = hero.find_all('a', class_=re.compile(r'btn|button|cta', re.I))
        
        # Extract inline styles if present
        styles = hero.find('style')
        style_content = styles.string if styles else ''
        
        self.parsed_data['hero'] = {
            'h1': h1.get_text(strip=True) if h1 else '',
            'p': p.get_text(strip=True) if p else '',
            'buttons': [
                {
                    'text': btn.get_text(strip=True),
                    'url': btn.get('href', '#'),
                    'classes': btn.get('class', [])
                }
                for btn in buttons
            ],
            'styles': style_content,
            'background_color': self._extract_bg_color(hero)
        }
    
    def _parse_sections(self):
        """Extract all sections with headings and content"""
        sections = self.soup.find_all(['section', 'div'], class_=re.compile(r'section|content', re.I))
        
        for section in sections:
            if 'hero' in ' '.join(section.get('class', [])).lower():
                continue
            
            heading = section.find(['h1', 'h2', 'h3'])
            paragraphs = section.find_all('p')
            lists = section.find_all(['ul', 'ol'])
            
            section_data = {
                'heading': heading.get_text(strip=True) if heading else '',
                'heading_tag': heading.name if heading else 'h2',
                'paragraphs': [p.decode_contents() for p in paragraphs],
                'lists': [list_elem.decode_contents() for list_elem in lists],
                'background_color': self._extract_bg_color(section)
            }
            
            self.parsed_data['sections'].append(section_data)
    
    def _parse_card_grids(self):
        """Extract card grid layouts"""
        grids = self.soup.find_all(['div'], class_=re.compile(r'grid|cards|card-grid', re.I))
        
        for grid in grids:
            cards = grid.find_all(['div', 'article'], class_=re.compile(r'card', re.I))
            
            if not cards:
                continue
            
            grid_data = {
                'columns': len(cards),
                'cards': []
            }
            
            for card in cards:
                heading = card.find(['h3', 'h4', 'h2'])
                content = card.find(['p', 'ul', 'ol'])
                
                grid_data['cards'].append({
                    'heading': heading.get_text(strip=True) if heading else '',
                    'content': content.decode_contents() if content else ''
                })
            
            self.parsed_data['card_grids'].append(grid_data)
    
    def _parse_tables(self):
        """Extract table content"""
        tables = self.soup.find_all('table')
        
        for table in tables:
            thead = table.find('thead')
            tbody = table.find('tbody')
            
            headers = []
            if thead:
                headers = [th.get_text(strip=True) for th in thead.find_all('th')]
            
            rows = []
            if tbody:
                for tr in tbody.find_all('tr'):
                    cells = [td.get_text(strip=True) for td in tr.find_all('td')]
                    rows.append(cells)
            
            self.parsed_data['tables'].append({
                'headers': headers,
                'rows': rows
            })
    
    def _extract_bg_color(self, element):
        """Extract background color from element style"""
        style = element.get('style', '')
        match = re.search(r'background(?:-color)?:\s*([^;]+)', style)
        return match.group(1).strip() if match else None
