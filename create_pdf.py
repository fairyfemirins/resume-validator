from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

# Create a PDF
c = canvas.Canvas("test_resume.pdf", pagesize=letter)
c.drawString(100, 750, "John Doe")
c.drawString(100, 730, "Software Engineer")
c.drawString(100, 700, "Skills:")
c.drawString(120, 680, "- Python")
c.drawString(120, 660, "- Flask")
c.drawString(120, 640, "- SQL")
c.drawString(100, 610, "Experience:")
c.drawString(120, 590, "- 5 years as a Software Engineer")
c.save()