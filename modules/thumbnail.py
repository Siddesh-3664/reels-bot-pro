
from PIL import Image, ImageDraw, ImageFont
import textwrap

def create_thumbnail(title, out_path='output/thumb.jpg', size=(1280, 720)):
    """
    Create an eye-catching thumbnail for the reel.
    
    Args:
        title: Title text for the thumbnail
        out_path: Output file path
        size: Thumbnail dimensions (width, height)
    
    Returns:
        Path to generated thumbnail
    """
    W, H = size
    
    # Create gradient background (dark purple to black)
    img = Image.new('RGB', size, color=(18, 18, 40))
    draw = ImageDraw.Draw(img)
    
    # Draw gradient manually
    for y in range(H):
        # Gradient from dark purple to black
        r = int(18 + (30 - 18) * (y / H))
        g = int(18 + (20 - 18) * (y / H))
        b = int(40 + (60 - 40) * (y / H))
        draw.rectangle([(0, y), (W, y + 1)], fill=(r, g, b))
    
    # Load font
    try:
        font_title = ImageFont.truetype('arial.ttf', 72)
        font_subtitle = ImageFont.truetype('arial.ttf', 36)
    except:
        try:
            font_title = ImageFont.truetype('Arial.ttf', 72)
            font_subtitle = ImageFont.truetype('Arial.ttf', 36)
        except:
            font_title = ImageFont.load_default()
            font_subtitle = ImageFont.load_default()
    
    # Wrap title text if too long
    max_chars = 30
    if len(title) > max_chars:
        wrapped = textwrap.fill(title, width=max_chars)
    else:
        wrapped = title
    
    # Get text bounding box (replaces deprecated textsize)
    bbox = draw.textbbox((0, 0), wrapped, font=font_title)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    # Center position
    x = (W - text_width) / 2
    y = (H - text_height) / 2 - 50
    
    # Draw text with stroke (outline) for better visibility
    stroke_width = 3
    
    # Draw stroke
    for adj_x in range(-stroke_width, stroke_width + 1):
        for adj_y in range(-stroke_width, stroke_width + 1):
            draw.text((x + adj_x, y + adj_y), wrapped, font=font_title, fill=(0, 0, 0), align='center')
    
    # Draw main text
    draw.text((x, y), wrapped, font=font_title, fill=(255, 255, 255), align='center')
    
    # Add subtitle
    subtitle = "🔥 TRENDING NOW"
    bbox_sub = draw.textbbox((0, 0), subtitle, font=font_subtitle)
    sub_width = bbox_sub[2] - bbox_sub[0]
    sub_x = (W - sub_width) / 2
    sub_y = y + text_height + 30
    
    # Draw subtitle with stroke
    for adj_x in range(-2, 3):
        for adj_y in range(-2, 3):
            draw.text((sub_x + adj_x, sub_y + adj_y), subtitle, font=font_subtitle, fill=(0, 0, 0))
    
    draw.text((sub_x, sub_y), subtitle, font=font_subtitle, fill=(255, 200, 50))
    
    # Save thumbnail
    img.save(out_path, quality=95)
    print(f"✓ Thumbnail created: {out_path}")
    return out_path
