import uuid
from io import BytesIO
from celery import shared_task
from django.core.files.base import ContentFile
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from django.utils import timezone
from decimal import Decimal

@shared_task
def generate_invoice(order_pk):
    # Import models inside the task to avoid circular imports
    from .models import Order, OrderItem
    
    try:
        order = Order.objects.select_related('user').get(pk=order_pk)
    except Order.DoesNotExist:
        return f"Order with pk {order_pk} does not exist."

    buffer = BytesIO()
    p = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    # Header
    p.setFont("Helvetica-Bold", 24)
    p.drawCentredString(width / 2, height - 60, "GOOD CHOICE SHOP")
    
    p.setFont("Helvetica-Bold", 16)
    p.drawCentredString(width / 2, height - 90, "INVOICE")

    # Order Details
    p.setFont("Helvetica", 12)
    p.drawString(50, height - 130, f"Order ID: {order.order_id}")
    p.drawString(50, height - 150, f"Customer Email: {order.user.email}")
    p.drawString(50, height - 170, f"Order Date: {order.created_at.strftime('%Y-%m-%d %H:%M')}")
    p.drawString(50, height - 190, f"Status: {order.get_status_display()}")

    # Table Header
    p.line(50, height - 210, 550, height - 210)
    p.setFont("Helvetica-Bold", 12)
    p.drawString(50, height - 225, "Product")
    p.drawString(300, height - 225, "Qty")
    p.drawString(380, height - 225, "Unit Price")
    p.drawString(480, height - 225, "Total")
    p.line(50, height - 230, 550, height - 230)

    # Table Content
    y = height - 250
    items = order.items.select_related('product').all()
    calculated_total = Decimal('0.00')

    p.setFont("Helvetica", 11)
    for item in items:
        item_total = item.product.price * item.quantity
        calculated_total += item_total
        
        p.drawString(50, y, f"{item.product.product_name[:35]}")
        p.drawString(300, y, str(item.quantity))
        p.drawString(380, y, f"${item.product.price:.2f}")
        p.drawString(480, y, f"${item_total:.2f}")
        
        y -= 20
        if y < 100: # Simple pagination
            p.showPage()
            p.setFont("Helvetica", 11)
            y = height - 50

    # Summary
    p.line(50, y, 550, y)
    y -= 30
    p.setFont("Helvetica-Bold", 14)
    p.drawString(380, y, "Grand Total:")
    p.drawString(480, y, f"${calculated_total:.2f}")

    # Footer
    p.setFont("Helvetica-Oblique", 10)
    p.drawCentredString(width / 2, 50, "Thank you for shopping with Good Choice Shop!")

    p.showPage()
    p.save()

    # Save to model
    buffer.seek(0)
    filename = f"invoice_{order.order_id}.pdf"
    order.invoice.save(filename, ContentFile(buffer.read()), save=False)
    
    order.total_price = calculated_total
    order.save()
    
    buffer.close()
    return f"Invoice generated for {order.order_id}"
