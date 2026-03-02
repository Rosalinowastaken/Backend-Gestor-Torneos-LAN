import os
from pdfkit import PDFKit
import jinja2

class PdfCreator:

    def __init__(self):
        self.template_path = os.path.join(os.path.dirname(__file__), 'templates')
        self.jinja_env = jinja2.Environment(loader=jinja2.FileSystemLoader(self.template_path))

    def generate_from_dict(self, template_name, info_dict, output_path=None):
        try:
            template = self.jinja_env.get_template(f"{template_name}.html")
            html = template.render(info_dict)
            kit = PDFKit(html, type_="string")

            css_path = os.path.join(self.template_path, f"{template_name}.css")
            if os.path.exists(css_path):
                kit.css = css_path

            if output_path:
                kit.to_pdf(output_path)
            else:
                return kit.to_pdf()
        except Exception as e:
            print(f"Error generating PDF: {e}")
            return None