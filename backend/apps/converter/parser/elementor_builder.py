import json
import uuid
import re


class ElementorBuilder:
    """
    Build Elementor JSON from parsed HTML data.
    Based on proven patterns from GaitBeacon/Solar Poles conversions.
    """
    
    def __init__(self, parsed_data):
        self.parsed_data = parsed_data
        self.widget_count = 0
        self.section_count = 0
    
    def build(self):
        """Main build method"""
        content = []
        
        # Build hero section if exists
        if self.parsed_data.get('hero'):
            content.append(self._build_hero_section())
        
        # Build card grids
        for grid in self.parsed_data.get('card_grids', []):
            content.append(self._build_card_grid_section(grid))
        
        # Build tables
        for table in self.parsed_data.get('tables', []):
            content.append(self._build_table_section(table))
        
        # Build regular sections
        for section in self.parsed_data.get('sections', []):
            if section.get('heading') or section.get('paragraphs'):
                content.append(self._build_text_section(section))
        
        return {
            "content": content,
            "version": "0.4",
            "title": "Converted Template",
            "type": "page"
        }
    
    def _build_hero_section(self):
        """Build hero section using HTML widget with inline styles"""
        hero = self.parsed_data['hero']
        bg_color = hero.get('background_color', '#1A1D3A')
        
        # Build button HTML
        buttons_html = ''
        for idx, btn in enumerate(hero.get('buttons', [])):
            btn_class = 'gb-hero-raw__btn'
            if idx > 0:
                btn_class += ' gb-hero-raw__btn--secondary'
            buttons_html += f'<a class="{btn_class}" href="{btn["url"]}">{btn["text"]}</a>\n    '
        
        html_content = f'''<style>
.gb-hero-raw{{background:{bg_color} !important;padding:80px 20px !important;text-align:center !important;}}
.gb-hero-raw *{{box-sizing:border-box !important;}}
.gb-hero-raw h1{{margin:0 0 10px 0 !important;font-size:2.8rem !important;line-height:1.2 !important;color:#FFFFFF !important;font-weight:700 !important;}}
.gb-hero-raw p{{margin:0 0 25px 0 !important;font-size:1.2rem !important;line-height:1.6 !important;color:#FFFFFF !important;opacity:0.9 !important;}}
.gb-hero-raw__actions{{display:flex !important;justify-content:center !important;align-items:center !important;flex-wrap:wrap !important;gap:14px !important;margin-top:25px !important;}}
.gb-hero-raw a.gb-hero-raw__btn{{display:inline-flex !important;align-items:center !important;justify-content:center !important;background:#E63946 !important;color:#FFFFFF !important;text-decoration:none !important;padding:18px 40px !important;border-radius:5px !important;font-weight:700 !important;border:2px solid #E63946 !important;}}
.gb-hero-raw a.gb-hero-raw__btn.gb-hero-raw__btn--secondary{{background:transparent !important;border-color:#FFFFFF !important;}}
@media (max-width:1024px){{.gb-hero-raw{{padding:60px 20px !important;}}.gb-hero-raw h1{{font-size:2.3rem !important;}}.gb-hero-raw p{{font-size:1.1rem !important;}}}}
@media (max-width:767px){{.gb-hero-raw{{padding:50px 15px !important;}}.gb-hero-raw h1{{font-size:2rem !important;}}.gb-hero-raw p{{font-size:1rem !important;}}.gb-hero-raw__actions{{flex-direction:column !important;gap:12px !important;}}.gb-hero-raw a.gb-hero-raw__btn{{width:100% !important;max-width:340px !important;padding:16px 28px !important;}}}}
</style>
<div class="gb-hero-raw">
  <h1>{hero.get('h1', '')}</h1>
  <p>{hero.get('p', '')}</p>
  <div class="gb-hero-raw__actions">
    {buttons_html}
  </div>
</div>'''
        
        self.section_count += 1
        self.widget_count += 1
        
        return {
            "id": self._generate_id(),
            "elType": "section",
            "settings": {
                "padding": {"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0"},
                "background_color": bg_color
            },
            "elements": [
                {
                    "id": self._generate_id(),
                    "elType": "column",
                    "settings": {"_column_size": 100},
                    "elements": [
                        {
                            "id": self._generate_id(),
                            "elType": "widget",
                            "widgetType": "html",
                            "settings": {"html": html_content}
                        }
                    ]
                }
            ]
        }
    
    def _build_card_grid_section(self, grid):
        """Build card grid section with responsive columns"""
        num_cards = len(grid['cards'])
        column_size = 100 // num_cards if num_cards > 0 else 100
        
        # Responsive sizing
        if num_cards == 3:
            column_size_tablet = 50
            column_size_mobile = 100
        elif num_cards == 2:
            column_size_tablet = 50
            column_size_mobile = 100
        else:
            column_size_tablet = 100
            column_size_mobile = 100
        
        # Build inner section with columns
        columns = []
        for card in grid['cards']:
            card_column = {
                "id": self._generate_id(),
                "elType": "column",
                "settings": {
                    "_column_size": column_size,
                    "_column_size_tablet": column_size_tablet,
                    "_column_size_mobile": column_size_mobile,
                    "background_background": "classic",
                    "background_color": "#FFFFFF",
                    "border_border": "solid",
                    "border_width": {"unit": "px", "top": "3", "right": "0", "bottom": "0", "left": "0"},
                    "border_color": "#E63946",
                    "border_radius": {"unit": "px", "top": "8", "right": "8", "bottom": "8", "left": "8"},
                    "box_shadow_box_shadow_type": "yes",
                    "box_shadow_box_shadow": {
                        "horizontal": 0,
                        "vertical": 4,
                        "blur": 12,
                        "spread": 0,
                        "color": "rgba(0,0,0,0.1)"
                    },
                    "padding": {"unit": "px", "top": "30", "right": "25", "bottom": "30", "left": "25"},
                    "margin_mobile": {"unit": "px", "top": "0", "right": "0", "bottom": "20", "left": "0"}
                },
                "elements": []
            }
            
            # Add heading
            if card.get('heading'):
                card_column['elements'].append({
                    "id": self._generate_id(),
                    "elType": "widget",
                    "widgetType": "heading",
                    "settings": {
                        "title": card['heading'],
                        "header_size": "h3"
                    }
                })
                self.widget_count += 1
            
            # Add content
            if card.get('content'):
                card_column['elements'].append({
                    "id": self._generate_id(),
                    "elType": "widget",
                    "widgetType": "text-editor",
                    "settings": {
                        "editor": card['content']
                    }
                })
                self.widget_count += 1
            
            columns.append(card_column)
        
        self.section_count += 1
        
        return {
            "id": self._generate_id(),
            "elType": "section",
            "settings": {
                "padding": {"unit": "px", "top": "60", "right": "20", "bottom": "60", "left": "20"}
            },
            "elements": [
                {
                    "id": self._generate_id(),
                    "elType": "column",
                    "settings": {"_column_size": 100},
                    "elements": [
                        {
                            "id": self._generate_id(),
                            "elType": "section",
                            "isInner": True,
                            "settings": {
                                "column_gap": {"unit": "px", "size": 30},
                                "column_gap_tablet": {"unit": "px", "size": 20},
                                "column_gap_mobile": {"unit": "px", "size": 0}
                            },
                            "elements": columns
                        }
                    ]
                }
            ]
        }
    
    def _build_table_section(self, table):
        """Build responsive table using HTML widget"""
        # Build table HTML
        headers_html = ''.join([f'<th>{h}</th>' for h in table['headers']])
        
        rows_html = ''
        for row in table['rows']:
            cells_html = ''.join([
                f'<td data-label="{table["headers"][i] if i < len(table["headers"]) else ""}">{cell}</td>'
                for i, cell in enumerate(row)
            ])
            rows_html += f'<tr>{cells_html}</tr>\n      '
        
        html_content = f'''<style>
.responsive-table{{width:100%;max-width:1100px;margin:0 auto;padding:20px;}}
.responsive-table table{{width:100%;border-collapse:collapse;background:#fff;box-shadow:0 4px 12px rgba(0,0,0,0.1);border-radius:8px;overflow:hidden;}}
.responsive-table th,.responsive-table td{{padding:16px;text-align:center;}}
.responsive-table thead{{background:#f8f9fa;}}
.responsive-table th{{font-weight:700;color:#333;}}
.responsive-table tbody tr:nth-child(even){{background:#f8f9fa;}}
@media (max-width:767px){{
  .responsive-table thead{{display:none;}}
  .responsive-table tr{{display:block;margin-bottom:20px;background:#fff;box-shadow:0 4px 12px rgba(0,0,0,0.1);border-radius:8px;padding:15px;}}
  .responsive-table td{{display:block;text-align:left;padding:10px 0;border-bottom:1px solid #eee;}}
  .responsive-table td:last-child{{border-bottom:none;}}
  .responsive-table td:before{{content:attr(data-label);font-weight:700;display:block;margin-bottom:5px;color:#333;}}
}}
</style>
<div class="responsive-table">
  <table>
    <thead>
      <tr>{headers_html}</tr>
    </thead>
    <tbody>
      {rows_html}
    </tbody>
  </table>
</div>'''
        
        self.section_count += 1
        self.widget_count += 1
        
        return {
            "id": self._generate_id(),
            "elType": "section",
            "settings": {
                "padding": {"unit": "px", "top": "60", "right": "20", "bottom": "60", "left": "20"}
            },
            "elements": [
                {
                    "id": self._generate_id(),
                    "elType": "column",
                    "settings": {"_column_size": 100},
                    "elements": [
                        {
                            "id": self._generate_id(),
                            "elType": "widget",
                            "widgetType": "html",
                            "settings": {"html": html_content}
                        }
                    ]
                }
            ]
        }
    
    def _build_text_section(self, section):
        """Build simple text section with heading and paragraphs"""
        elements = []
        
        if section.get('heading'):
            elements.append({
                "id": self._generate_id(),
                "elType": "widget",
                "widgetType": "heading",
                "settings": {
                    "title": section['heading'],
                    "header_size": section.get('heading_tag', 'h2')
                }
            })
            self.widget_count += 1
        
        for para in section.get('paragraphs', []):
            if para.strip():
                elements.append({
                    "id": self._generate_id(),
                    "elType": "widget",
                    "widgetType": "text-editor",
                    "settings": {"editor": f"<p>{para}</p>"}
                })
                self.widget_count += 1
        
        for list_content in section.get('lists', []):
            if list_content.strip():
                elements.append({
                    "id": self._generate_id(),
                    "elType": "widget",
                    "widgetType": "text-editor",
                    "settings": {"editor": list_content}
                })
                self.widget_count += 1
        
        self.section_count += 1
        
        return {
            "id": self._generate_id(),
            "elType": "section",
            "settings": {
                "padding": {"unit": "px", "top": "60", "right": "20", "bottom": "60", "left": "20"}
            },
            "elements": [
                {
                    "id": self._generate_id(),
                    "elType": "column",
                    "settings": {"_column_size": 100},
                    "elements": elements
                }
            ]
        }
    
    def _generate_id(self):
        """Generate random 8-character hex ID"""
        return uuid.uuid4().hex[:8]
    
    def get_widget_count(self):
        return self.widget_count
    
    def get_section_count(self):
        return self.section_count
    
    def validate(self, elementor_json):
        """Basic validation of Elementor JSON structure"""
        if not isinstance(elementor_json, dict):
            raise ValueError("Elementor JSON must be a dictionary")
        
        if 'content' not in elementor_json:
            raise ValueError("Elementor JSON must have 'content' key")
        
        if not isinstance(elementor_json['content'], list):
            raise ValueError("'content' must be a list")
        
        return True
