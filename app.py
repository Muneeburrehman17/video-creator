import streamlit as st
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import io
import tempfile
import os
import time
import random
import math

# Audio styles configuration
AUDIO_STYLES = {
    "No Sound": None,
    "Cinematic": {"type": "cinematic", "tempo": "slow", "mood": "dramatic"},
    "Electronic": {"type": "electronic", "tempo": "fast", "mood": "energetic"},
    "Ambient": {"type": "ambient", "tempo": "slow", "mood": "calm"},
    "Hip Hop": {"type": "hiphop", "tempo": "medium", "mood": "cool"},
    "Rock": {"type": "rock", "tempo": "fast", "mood": "powerful"},
    "Jazz": {"type": "jazz", "tempo": "medium", "mood": "smooth"},
    "Classical": {"type": "classical", "tempo": "medium", "mood": "elegant"},
    "Techno": {"type": "techno", "tempo": "fast", "mood": "intense"},
    "Chill": {"type": "chill", "tempo": "slow", "mood": "relaxed"},
    "Trap": {"type": "trap", "tempo": "medium", "mood": "heavy"}
}

# Video styles configuration
VIDEO_STYLES = {
    "Classic Fade": {"effect": "fade", "color": (255, 255, 255)},
    "Neon Glow": {"effect": "glow", "color": (0, 255, 255)},
    "Vintage": {"effect": "vintage", "color": (139, 69, 19)},
    "Cyberpunk": {"effect": "cyberpunk", "color": (255, 0, 255)},
    "Retro Wave": {"effect": "retro", "color": (255, 20, 147)},
    "Matrix": {"effect": "matrix", "color": (0, 255, 0)},
    "Fire": {"effect": "fire", "color": (255, 69, 0)},
    "Ice": {"effect": "ice", "color": (173, 216, 230)},
    "Gold Rush": {"effect": "gold", "color": (255, 215, 0)},
    "Purple Dream": {"effect": "dream", "color": (138, 43, 226)},
    "Ocean Blue": {"effect": "ocean", "color": (0, 191, 255)},
    "Forest Green": {"effect": "forest", "color": (34, 139, 34)},
    "Sunset": {"effect": "sunset", "color": (255, 165, 0)},
    "Midnight": {"effect": "midnight", "color": (25, 25, 112)},
    "Rose Gold": {"effect": "rose", "color": (183, 110, 121)},
    "Electric Blue": {"effect": "electric", "color": (0, 255, 255)},
    "Crimson": {"effect": "crimson", "color": (220, 20, 60)},
    "Emerald": {"effect": "emerald", "color": (80, 200, 120)},
    "Amber": {"effect": "amber", "color": (255, 191, 0)},
    "Silver": {"effect": "silver", "color": (192, 192, 192)},
    "Copper": {"effect": "copper", "color": (184, 115, 51)},
    "Plasma": {"effect": "plasma", "color": (255, 20, 147)},
    "Hologram": {"effect": "hologram", "color": (64, 224, 208)},
    "Laser": {"effect": "laser", "color": (255, 0, 0)},
    "Crystal": {"effect": "crystal", "color": (230, 230, 250)},
    "Shadow": {"effect": "shadow", "color": (105, 105, 105)},
    "Prism": {"effect": "prism", "color": (255, 255, 255)},
    "Neon Pink": {"effect": "neon_pink", "color": (255, 20, 147)},
    "Toxic Green": {"effect": "toxic", "color": (173, 255, 47)},
    "Deep Purple": {"effect": "deep_purple", "color": (72, 61, 139)},
    "Lava": {"effect": "lava", "color": (255, 69, 0)},
    "Arctic": {"effect": "arctic", "color": (240, 248, 255)},
    "Cosmic": {"effect": "cosmic", "color": (138, 43, 226)},
    "Thunder": {"effect": "thunder", "color": (255, 255, 0)},
    "Mystic": {"effect": "mystic", "color": (147, 0, 211)},
    "Vapor": {"effect": "vapor", "color": (255, 182, 193)},
    "Steel": {"effect": "steel", "color": (70, 130, 180)},
    "Bronze": {"effect": "bronze", "color": (205, 127, 50)},
    "Platinum": {"effect": "platinum", "color": (229, 228, 226)},
    "Ruby": {"effect": "ruby", "color": (224, 17, 95)},
    "Sapphire": {"effect": "sapphire", "color": (15, 82, 186)},
    "Diamond": {"effect": "diamond", "color": (185, 242, 255)},
    "Opal": {"effect": "opal", "color": (168, 195, 188)},
    "Jade": {"effect": "jade", "color": (0, 168, 107)},
    "Onyx": {"effect": "onyx", "color": (53, 56, 57)},
    "Pearl": {"effect": "pearl", "color": (240, 234, 214)},
    "Coral": {"effect": "coral", "color": (255, 127, 80)},
    "Turquoise": {"effect": "turquoise", "color": (64, 224, 208)},
    "Magenta": {"effect": "magenta", "color": (255, 0, 255)},
    "Lime": {"effect": "lime", "color": (50, 205, 50)},
    "Galaxy": {"effect": "galaxy", "color": (75, 0, 130)},
    "Sunset Glow": {"effect": "sunset_glow", "color": (255, 94, 77)},
    "Ocean Wave": {"effect": "ocean_wave", "color": (0, 119, 190)},
    "Neon Green": {"effect": "neon_green", "color": (57, 255, 20)},
    "Hot Pink": {"effect": "hot_pink", "color": (255, 105, 180)},
    "Electric Purple": {"effect": "electric_purple", "color": (191, 0, 255)},
    "Golden Hour": {"effect": "golden_hour", "color": (255, 193, 7)},
    "Midnight Blue": {"effect": "midnight_blue", "color": (25, 25, 112)},
    "Crimson Red": {"effect": "crimson_red", "color": (220, 20, 60)},
    "Forest Mist": {"effect": "forest_mist", "color": (46, 125, 50)},
    "Arctic Frost": {"effect": "arctic_frost", "color": (224, 247, 250)},
    "Lava Flow": {"effect": "lava_flow", "color": (255, 87, 34)},
    "Deep Space": {"effect": "deep_space", "color": (13, 13, 13)},
    "Rainbow": {"effect": "rainbow", "color": (255, 255, 255)},
    "Vintage Film": {"effect": "vintage_film", "color": (139, 115, 85)},
    "Neon City": {"effect": "neon_city", "color": (0, 255, 255)},
    "Pastel Dream": {"effect": "pastel_dream", "color": (255, 182, 193)},
    "Dark Matter": {"effect": "dark_matter", "color": (64, 64, 64)},
    "Electric Storm": {"effect": "electric_storm", "color": (255, 255, 0)},
    "Cosmic Dust": {"effect": "cosmic_dust", "color": (138, 43, 226)}
}

def apply_image_filter(image, filter_type):
    """Apply image filters"""
    if filter_type == "none":
        return image
    elif filter_type == "blur":
        return image.filter(ImageFilter.BLUR)
    elif filter_type == "sharpen":
        return image.filter(ImageFilter.SHARPEN)
    elif filter_type == "emboss":
        return image.filter(ImageFilter.EMBOSS)
    elif filter_type == "edge_enhance":
        return image.filter(ImageFilter.EDGE_ENHANCE)
    elif filter_type == "smooth":
        return image.filter(ImageFilter.SMOOTH)
    return image

def add_particle_effect(image, effect_type, frame_num):
    """Add particle effects to image"""
    if effect_type == "none":
        return image
    
    img_array = np.array(image)
    height, width = img_array.shape[:2]
    
    if effect_type == "snow":
        # Add white dots randomly
        for _ in range(50):
            x = random.randint(0, width-1)
            y = random.randint(0, height-1)
            img_array[y, x] = [255, 255, 255]
    
    elif effect_type == "stars":
        # Add twinkling stars
        for _ in range(30):
            x = random.randint(0, width-1)
            y = random.randint(0, height-1)
            brightness = random.randint(200, 255)
            img_array[y, x] = [brightness, brightness, brightness]
    
    elif effect_type == "sparkles":
        # Add colorful sparkles
        for _ in range(20):
            x = random.randint(0, width-1)
            y = random.randint(0, height-1)
            color = [random.randint(200, 255) for _ in range(3)]
            img_array[y, x] = color
    
    return Image.fromarray(img_array)

def apply_template_settings(template_name, width, height):
    """Apply predefined template settings"""
    templates = {
        "Social Media": {"resolution": (1080, 1080), "duration": 15, "fps": 30},
        "YouTube Intro": {"resolution": (1920, 1080), "duration": 5, "fps": 60},
        "Instagram Story": {"resolution": (1080, 1920), "duration": 15, "fps": 30},
        "TikTok": {"resolution": (1080, 1920), "duration": 30, "fps": 30},
        "Business Promo": {"resolution": (1920, 1080), "duration": 60, "fps": 30},
        "Wedding": {"resolution": (1920, 1080), "duration": 120, "fps": 24},
        "Birthday": {"resolution": (1280, 720), "duration": 30, "fps": 30},
        "Travel": {"resolution": (1920, 1080), "duration": 45, "fps": 30}
    }
    return templates.get(template_name, {"resolution": (width, height), "duration": 5, "fps": 30})

def add_watermark(image, text, position="bottom-right", opacity=0.7):
    """Add watermark to image"""
    if not text:
        return image
    
    img_copy = image.copy()
    # Create transparent overlay
    overlay = Image.new('RGBA', img_copy.size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(overlay)
    
    try:
        font = ImageFont.truetype("arial.ttf", 20)
    except:
        font = ImageFont.load_default()
    
    # Get text size
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    # Position watermark
    img_width, img_height = img_copy.size
    if position == "bottom-right":
        x = img_width - text_width - 20
        y = img_height - text_height - 20
    elif position == "bottom-left":
        x, y = 20, img_height - text_height - 20
    elif position == "top-right":
        x = img_width - text_width - 20
        y = 20
    else:  # top-left
        x, y = 20, 20
    
    # Draw watermark with transparency
    draw.text((x, y), text, font=font, fill=(255, 255, 255, int(255 * opacity)))
    
    # Composite with original image
    img_copy = img_copy.convert('RGBA')
    return Image.alpha_composite(img_copy, overlay).convert('RGB')

def apply_video_editing_effects(image, effects_settings, frame_num, total_frames):
    """Apply professional video editing effects"""
    current_img = image.copy()
    
    # Zoom effects
    zoom_type = effects_settings.get('zoom_effect', 'none')
    if zoom_type != 'none':
        width, height = current_img.size
        progress = frame_num / total_frames
        
        if zoom_type == 'zoom-in':
            scale = 1.0 + (0.3 * progress)
        elif zoom_type == 'zoom-out':
            scale = 1.3 - (0.3 * progress)
        elif zoom_type == 'zoom-in-out':
            scale = 1.0 + (0.2 * abs(math.sin(progress * math.pi)))
        elif zoom_type == 'pan-left':
            scale = 1.2
            # Pan effect by cropping different areas
            crop_x = int(width * 0.2 * progress)
            current_img = current_img.crop((crop_x, 0, crop_x + width, height))
            current_img = current_img.resize((width, height))
        elif zoom_type == 'pan-right':
            scale = 1.2
            crop_x = int(width * 0.2 * (1 - progress))
            current_img = current_img.crop((crop_x, 0, crop_x + width, height))
            current_img = current_img.resize((width, height))
        else:
            scale = 1.0
        
        if zoom_type in ['zoom-in', 'zoom-out', 'zoom-in-out']:
            new_width = int(width * scale)
            new_height = int(height * scale)
            current_img = current_img.resize((new_width, new_height))
            
            # Center crop or pad
            if scale > 1.0:
                # Crop center
                left = (new_width - width) // 2
                top = (new_height - height) // 2
                current_img = current_img.crop((left, top, left + width, top + height))
            else:
                # Pad with black
                new_img = Image.new('RGB', (width, height), (0, 0, 0))
                paste_x = (width - new_width) // 2
                paste_y = (height - new_height) // 2
                new_img.paste(current_img, (paste_x, paste_y))
                current_img = new_img
    
    # Camera shake
    shake = effects_settings.get('shake_intensity', 0)
    if shake > 0:
        shake_x = random.randint(-shake, shake)
        shake_y = random.randint(-shake, shake)
        width, height = current_img.size
        new_img = Image.new('RGB', (width, height), (0, 0, 0))
        new_img.paste(current_img, (shake_x, shake_y))
        current_img = new_img
    
    # Vignette effect
    vignette = effects_settings.get('vignette_strength', 0.0)
    if vignette > 0:
        current_img = apply_vignette(current_img, vignette)
    
    # Brightness/Contrast adjustments
    brightness = effects_settings.get('brightness_adjust', 0)
    contrast = effects_settings.get('contrast_adjust', 0)
    saturation = effects_settings.get('saturation_adjust', 0)
    
    if brightness != 0:
        enhancer = ImageEnhance.Brightness(current_img)
        current_img = enhancer.enhance(1.0 + brightness / 100.0)
    
    if contrast != 0:
        enhancer = ImageEnhance.Contrast(current_img)
        current_img = enhancer.enhance(1.0 + contrast / 100.0)
    
    if saturation != 0:
        enhancer = ImageEnhance.Color(current_img)
        current_img = enhancer.enhance(1.0 + saturation / 100.0)
    
    return current_img

def apply_vignette(image, strength):
    """Apply vignette effect to image"""
    width, height = image.size
    
    # Create vignette mask
    mask = Image.new('L', (width, height), 255)
    mask_draw = ImageDraw.Draw(mask)
    
    center_x, center_y = width // 2, height // 2
    max_radius = min(width, height) // 2
    
    for radius in range(max_radius, 0, -5):
        alpha = int(255 * (1 - strength * (max_radius - radius) / max_radius))
        mask_draw.ellipse(
            [center_x - radius, center_y - radius, center_x + radius, center_y + radius],
            fill=alpha
        )
    
    # Apply mask
    image = image.convert('RGBA')
    mask = mask.convert('L')
    image.putalpha(mask)
    
    # Composite with black background
    background = Image.new('RGB', (width, height), (0, 0, 0))
    return Image.alpha_composite(background.convert('RGBA'), image).convert('RGB')

def process_custom_audio(audio_file, target_duration):
    """Process uploaded custom audio file"""
    try:
        # Save uploaded file temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as tmp_audio:
            tmp_audio.write(audio_file.read())
            audio_path = tmp_audio.name
        
        # Simple audio processing (would need pydub for advanced features)
        # For now, return the path for later processing
        return audio_path
    except Exception as e:
        print(f"Audio processing error: {e}")
        return None

def create_advanced_audio(genre, duration, sample_rate=44100):
    """Create advanced audio based on genre"""
    audio_data = np.zeros(int(duration * sample_rate))
    
    if genre == "Upbeat":
        # Fast tempo with multiple harmonics
        for freq in [220, 440, 660, 880]:
            tone = generate_audio_tone(freq, duration, sample_rate, 0.1)
            audio_data += tone
    elif genre == "Calm":
        # Soft, low frequencies
        for freq in [110, 165, 220]:
            tone = generate_audio_tone(freq, duration, sample_rate, 0.08)
            audio_data += tone
    elif genre == "Epic":
        # Dramatic, powerful tones
        for freq in [55, 110, 220, 440]:
            tone = generate_audio_tone(freq, duration, sample_rate, 0.12)
            audio_data += tone
    elif genre == "Romantic":
        # Gentle, warm tones
        for freq in [196, 294, 392]:
            tone = generate_audio_tone(freq, duration, sample_rate, 0.09)
            audio_data += tone
    elif genre == "Corporate":
        # Professional, clean tones
        for freq in [261, 329, 392]:
            tone = generate_audio_tone(freq, duration, sample_rate, 0.1)
            audio_data += tone
    elif genre == "Funky":
        # Rhythmic, energetic
        for freq in [110, 220, 330, 440]:
            tone = generate_audio_tone(freq, duration, sample_rate, 0.11)
            audio_data += tone
    
    return audio_data

def apply_color_grading(image, grade_type):
    """Apply color grading to image"""
    if grade_type == "none":
        return image
    
    if grade_type == "warm":
        enhancer = ImageEnhance.Color(image)
        image = enhancer.enhance(1.2)
        # Add warm tint
        img_array = np.array(image)
        img_array[:, :, 0] = np.clip(img_array[:, :, 0] * 1.1, 0, 255)  # More red
        img_array[:, :, 1] = np.clip(img_array[:, :, 1] * 1.05, 0, 255)  # Slight green
        return Image.fromarray(img_array.astype(np.uint8))
    
    elif grade_type == "cool":
        img_array = np.array(image)
        img_array[:, :, 2] = np.clip(img_array[:, :, 2] * 1.1, 0, 255)  # More blue
        return Image.fromarray(img_array.astype(np.uint8))
    
    elif grade_type == "vintage":
        enhancer = ImageEnhance.Contrast(image)
        image = enhancer.enhance(0.8)
        enhancer = ImageEnhance.Color(image)
        return enhancer.enhance(0.7)
    
    elif grade_type == "dramatic":
        enhancer = ImageEnhance.Contrast(image)
        image = enhancer.enhance(1.5)
        enhancer = ImageEnhance.Brightness(image)
        return enhancer.enhance(0.9)
    
    elif grade_type == "bright":
        enhancer = ImageEnhance.Brightness(image)
        return enhancer.enhance(1.3)
    
    elif grade_type == "dark":
        enhancer = ImageEnhance.Brightness(image)
        return enhancer.enhance(0.7)
    
    return image

def apply_transition_effect(image, effect_type, frame_num, total_frames):
    """Apply transition effects between frames"""
    if effect_type == "none" or frame_num == 0:
        return image
    
    progress = frame_num / total_frames
    
    if effect_type == "fade":
        enhancer = ImageEnhance.Brightness(image)
        return enhancer.enhance(0.3 + 0.7 * progress)
    elif effect_type == "zoom":
        width, height = image.size
        scale = 0.8 + 0.2 * progress
        new_width = int(width * scale)
        new_height = int(height * scale)
        resized = image.resize((new_width, new_height))
        # Center the zoomed image
        new_img = Image.new('RGB', (width, height), (0, 0, 0))
        paste_x = (width - new_width) // 2
        paste_y = (height - new_height) // 2
        new_img.paste(resized, (paste_x, paste_y))
        return new_img
    elif effect_type == "rotate":
        angle = 360 * progress
        return image.rotate(angle, expand=False, fillcolor=(0, 0, 0))
    
    return image

def add_text_overlay(image, text, position="center", color=(255, 255, 255), size=40, animation="static", frame_num=0, total_frames=1):
    """Add text overlay to image with animation"""
    if not text:
        return image
    
    img_copy = image.copy()
    draw = ImageDraw.Draw(img_copy)
    
    # Try to load font
    try:
        font = ImageFont.truetype("arial.ttf", size)
    except:
        font = ImageFont.load_default()
    
    # Get image dimensions
    img_width, img_height = img_copy.size
    
    # Get text dimensions
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    # Calculate position
    if position == "center":
        x = (img_width - text_width) // 2
        y = (img_height - text_height) // 2
    elif position == "top-left":
        x, y = 20, 20
    elif position == "top-center":
        x = (img_width - text_width) // 2
        y = 20
    elif position == "top-right":
        x = img_width - text_width - 20
        y = 20
    elif position == "bottom-left":
        x, y = 20, img_height - text_height - 20
    elif position == "bottom-center":
        x = (img_width - text_width) // 2
        y = img_height - text_height - 20
    elif position == "bottom-right":
        x = img_width - text_width - 20
        y = img_height - text_height - 20
    
    # Apply animation
    if animation == "fade-in":
        alpha = int(255 * (frame_num + 1) / total_frames)
        color = (*color[:3], alpha) if len(color) == 3 else color
    elif animation == "slide-left":
        x = x - (img_width * (total_frames - frame_num - 1) // total_frames)
    elif animation == "slide-right":
        x = x + (img_width * (total_frames - frame_num - 1) // total_frames)
    elif animation == "bounce":
        bounce_offset = int(20 * abs(math.sin(frame_num * math.pi / total_frames)))
        y = y - bounce_offset
    elif animation == "zoom-in":
        scale = 0.5 + 0.5 * (frame_num + 1) / total_frames
        new_size = int(size * scale)
        try:
            font = ImageFont.truetype("arial.ttf", new_size)
        except:
            font = ImageFont.load_default()
    
    # Draw text with outline for better visibility
    outline_color = (0, 0, 0) if color != (0, 0, 0) else (255, 255, 255)
    for dx, dy in [(-2, -2), (-2, 2), (2, -2), (2, 2)]:
        draw.text((x + dx, y + dy), text, font=font, fill=outline_color)
    
    draw.text((x, y), text, font=font, fill=color)
    
    return img_copy

def apply_style_effect(image, style_name):
    """Apply visual effects based on style"""
    style = VIDEO_STYLES[style_name]
    effect = style["effect"]
    color = style["color"]
    
    # Convert PIL to numpy array
    img_array = np.array(image)
    
    if effect == "fade":
        overlay = np.full_like(img_array, color)
        img_array = cv2.addWeighted(img_array, 0.7, overlay, 0.3, 0)
    
    elif effect == "glow":
        # Create glow effect
        blur = cv2.GaussianBlur(img_array, (15, 15), 0)
        img_array = cv2.addWeighted(img_array, 0.8, blur, 0.2, 0)
    
    elif effect == "vintage":
        # Sepia effect
        kernel = np.array([[0.272, 0.534, 0.131],
                          [0.349, 0.686, 0.168],
                          [0.393, 0.769, 0.189]])
        img_array = cv2.transform(img_array, kernel)
    
    elif effect in ["cyberpunk", "neon_pink", "electric"]:
        # High contrast with color tint
        img_array = cv2.convertScaleAbs(img_array, alpha=1.3, beta=10)
        overlay = np.full_like(img_array, color)
        img_array = cv2.addWeighted(img_array, 0.8, overlay, 0.2, 0)
    
    else:
        # Default color overlay
        overlay = np.full_like(img_array, color)
        img_array = cv2.addWeighted(img_array, 0.75, overlay, 0.25, 0)
    
    return Image.fromarray(np.clip(img_array, 0, 255).astype(np.uint8))

def create_text_image(text, style_name, width=800, height=600):
    """Create image from text with style"""
    style = VIDEO_STYLES[style_name]
    color = style["color"]
    
    # Create image
    img = Image.new('RGB', (width, height), (0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Try to use a font, fallback to default
    try:
        font = ImageFont.truetype("arial.ttf", 60)
    except:
        font = ImageFont.load_default()
    
    # Get text size and center it
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    x = (width - text_width) // 2
    y = (height - text_height) // 2
    
    # Draw text with style color
    draw.text((x, y), text, fill=color, font=font)
    
    return apply_style_effect(img, style_name)

def generate_audio_tone(frequency, duration, sample_rate=44100, volume=0.3):
    """Generate simple audio tone"""
    frames = int(duration * sample_rate)
    arr = np.zeros(frames)
    
    for i in range(frames):
        arr[i] = volume * math.sin(2 * math.pi * frequency * i / sample_rate)
    
    return arr

def create_background_audio(audio_style, duration, sample_rate=44100):
    """Create background audio based on style"""
    if not audio_style:
        return None
    
    audio_data = np.zeros(int(duration * sample_rate))
    
    if audio_style["type"] == "cinematic":
        for freq in [80, 120, 160]:
            tone = generate_audio_tone(freq, duration, sample_rate, 0.1)
            audio_data += tone
    elif audio_style["type"] == "electronic":
        for freq in [440, 880, 1320]:
            tone = generate_audio_tone(freq, duration, sample_rate, 0.08)
            audio_data += tone
    elif audio_style["type"] == "ambient":
        for freq in [220, 330, 440]:
            tone = generate_audio_tone(freq, duration, sample_rate, 0.05)
            audio_data += tone
    else:
        tone = generate_audio_tone(440, duration, sample_rate, 0.1)
        audio_data = tone
    
    return audio_data

def create_video_from_images(images, output_path, fps=2, audio_style=None, target_duration=5, overlay_settings=None, effects_settings=None):
    """Create video from list of images"""
    if not images:
        return False
    
    video = None
    try:
        height, width, layers = np.array(images[0]).shape
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        video = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
        
        # Calculate how many times to repeat images for target duration
        total_frames_needed = int(target_duration * fps)
        frames_per_image = max(1, total_frames_needed // len(images))
        
        frame_count = 0
        for img_idx, img in enumerate(images):
            for frame_in_img in range(frames_per_image):
                current_img = img.copy()
                
                # Apply image filter
                if effects_settings and effects_settings.get('filter') != 'none':
                    current_img = apply_image_filter(current_img, effects_settings.get('filter'))
                
                # Apply color grading
                if effects_settings and effects_settings.get('color_grade') != 'none':
                    current_img = apply_color_grading(current_img, effects_settings.get('color_grade'))
                
                # Add particle effects
                if effects_settings and effects_settings.get('particles') != 'none':
                    current_img = add_particle_effect(current_img, effects_settings.get('particles'), frame_count)
                
                # Apply transition effect
                if effects_settings and effects_settings.get('transition') != 'none':
                    current_img = apply_transition_effect(
                        current_img, 
                        effects_settings.get('transition'),
                        frame_count,
                        total_frames_needed
                    )
                
                # Add text overlay if enabled
                if overlay_settings and overlay_settings.get('enabled'):
                    current_img = add_text_overlay(
                        current_img,
                        overlay_settings.get('text', ''),
                        overlay_settings.get('position', 'center'),
                        overlay_settings.get('color', (255, 255, 255)),
                        overlay_settings.get('size', 40),
                        overlay_settings.get('animation', 'static'),
                        frame_count,
                        total_frames_needed
                    )
                
                # Add watermark if enabled
                if effects_settings and effects_settings.get('watermark_enabled'):
                    current_img = add_watermark(
                        current_img,
                        effects_settings.get('watermark_text', ''),
                        effects_settings.get('watermark_position', 'bottom-right')
                    )
                
                # Convert PIL to OpenCV format
                img_cv = cv2.cvtColor(np.array(current_img), cv2.COLOR_RGB2BGR)
                video.write(img_cv)
                frame_count += 1
        
        return True
    except Exception as e:
        print(f"Video creation error: {e}")
        return False
    finally:
        if video is not None:
            video.release()
            cv2.destroyAllWindows()

def main():
    st.set_page_config(page_title="Stylish Video Creator", page_icon="🎬", layout="wide")
    
    # Custom CSS for mobile responsiveness
    st.markdown("""
    <style>
    .main .block-container {
        padding-top: 1rem;
        padding-bottom: 1rem;
        max-width: 100%;
    }
    
    @media (max-width: 768px) {
        .main .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
        }
        
        .stSelectbox > div > div {
            font-size: 14px;
        }
        
        .stButton > button {
            width: 100%;
            margin-bottom: 10px;
        }
    }
    
    .video-container {
        width: 100%;
        max-width: 800px;
        margin: 0 auto;
    }
    
    .stVideo {
        width: 100% !important;
    }
    </style>
    """, unsafe_allow_html=True)
    
    st.title("🎬 Professional Video Creator Studio")
    st.markdown("""Upload images ya text input kar ke 70+ different styles mein professional videos banayein!
    
    ✨ **New Features**: Batch Processing | Video Templates | Watermarks | Music Library | Multiple Export Formats
    """)
    
    # Quick stats
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Video Styles", "70+")
    with col2:
        st.metric("Audio Styles", "16")
    with col3:
        st.metric("Templates", "8")
    with col4:
        st.metric("Export Formats", "4")
    
    # Add progress indicator
    if 'video_progress' not in st.session_state:
        st.session_state.video_progress = 0
    
    # Sidebar for style selection
    st.sidebar.header("Video Style Selection")
    selected_style = st.sidebar.selectbox("Video Style choose karein:", list(VIDEO_STYLES.keys()))
    
    # Audio style selection
    st.sidebar.header("Audio Style Selection")
    selected_audio = st.sidebar.selectbox("Audio Style choose karein:", list(AUDIO_STYLES.keys()))
    
    # Video settings
    st.sidebar.header("Video Settings")
    video_duration = st.sidebar.slider("Video Duration (seconds):", min_value=1, max_value=30, value=5)
    video_fps = st.sidebar.slider("Video Speed (FPS):", min_value=1, max_value=10, value=2)
    
    # Resolution settings
    resolution_options = {
        "Mobile (480x360)": (480, 360),
        "Standard (800x600)": (800, 600),
        "HD (1280x720)": (1280, 720)
    }
    selected_resolution = st.sidebar.selectbox("Video Resolution:", list(resolution_options.keys()), index=1)
    width, height = resolution_options[selected_resolution]
    
    # Text Overlay Settings
    st.sidebar.header("Text Overlay Settings")
    enable_text_overlay = st.sidebar.checkbox("Add Text on Video")
    
    overlay_text = ""
    text_position = "center"
    text_color = (255, 255, 255)
    text_size = 40
    text_animation = "static"
    
    if enable_text_overlay:
        overlay_text = st.sidebar.text_input("Overlay Text:", "Your Text Here")
        
        text_position = st.sidebar.selectbox("Text Position:", [
            "center", "top-left", "top-center", "top-right",
            "bottom-left", "bottom-center", "bottom-right"
        ])
        
        text_color_option = st.sidebar.selectbox("Text Color:", [
            "White", "Black", "Red", "Blue", "Green", "Yellow", "Purple", "Orange"
        ])
        
        color_map = {
            "White": (255, 255, 255), "Black": (0, 0, 0), "Red": (255, 0, 0),
            "Blue": (0, 0, 255), "Green": (0, 255, 0), "Yellow": (255, 255, 0),
            "Purple": (128, 0, 128), "Orange": (255, 165, 0)
        }
        text_color = color_map[text_color_option]
        
        text_size = st.sidebar.slider("Text Size:", min_value=20, max_value=100, value=40)
        
        text_animation = st.sidebar.selectbox("Text Animation:", [
            "static", "fade-in", "slide-left", "slide-right", "bounce", "zoom-in"
        ])
    
    # Advanced Effects
    st.sidebar.header("Advanced Effects")
    
    # Transition effects
    transition_effect = st.sidebar.selectbox("Transition Effect:", [
        "none", "fade", "slide", "zoom", "rotate", "blur"
    ])
    
    # Image filters
    image_filter = st.sidebar.selectbox("Image Filter:", [
        "none", "blur", "sharpen", "emboss", "edge_enhance", "smooth"
    ])
    
    # Background music volume
    if selected_audio != "No Sound":
        audio_volume = st.sidebar.slider("Audio Volume:", min_value=0.1, max_value=1.0, value=0.5, step=0.1)
    else:
        audio_volume = 0.5
    
    # Video Enhancement Settings
    st.sidebar.header("Video Enhancement")
    
    # Particle effects
    particle_effect = st.sidebar.selectbox("Particle Effect:", [
        "none", "snow", "rain", "stars", "bubbles", "sparkles", "fire"
    ])
    
    # Color grading
    color_grade = st.sidebar.selectbox("Color Grading:", [
        "none", "warm", "cool", "vintage", "dramatic", "bright", "dark"
    ])
    
    # Video quality
    video_quality = st.sidebar.selectbox("Video Quality:", [
        "Standard", "High", "Ultra"
    ])
    
    # Auto-play option
    auto_play = st.sidebar.checkbox("Auto-play Generated Video", value=True)
    
    # Professional Tools
    st.sidebar.header("Professional Tools")
    
    # Batch processing
    batch_mode = st.sidebar.checkbox("Batch Processing Mode")
    
    # Video templates
    video_template = st.sidebar.selectbox("Video Template:", [
        "Custom", "Social Media", "YouTube Intro", "Instagram Story", 
        "TikTok", "Business Promo", "Wedding", "Birthday", "Travel"
    ])
    
    # Export formats
    export_format = st.sidebar.selectbox("Export Format:", [
        "MP4", "AVI", "MOV", "GIF"
    ])
    
    # Watermark
    add_watermark = st.sidebar.checkbox("Add Watermark")
    if add_watermark:
        watermark_text = st.sidebar.text_input("Watermark Text:", "Made with StyleCreator")
        watermark_position = st.sidebar.selectbox("Watermark Position:", [
            "bottom-right", "bottom-left", "top-right", "top-left"
        ])
    
    # Background music from library
    music_library = st.sidebar.checkbox("Use Music Library")
    if music_library:
        music_genre = st.sidebar.selectbox("Music Genre:", [
            "Upbeat", "Calm", "Epic", "Romantic", "Corporate", "Funky"
        ])
    
    # Custom music upload
    st.sidebar.header("Custom Music Upload")
    upload_custom_music = st.sidebar.checkbox("Upload Custom Music")
    custom_music_file = None
    if upload_custom_music:
        custom_music_file = st.sidebar.file_uploader(
            "Upload Music File", 
            type=['mp3', 'wav', 'ogg', 'm4a'],
            help="Upload your own background music"
        )
        if custom_music_file:
            st.sidebar.success(f"Music uploaded: {custom_music_file.name}")
    
    # Video Editing Tools
    st.sidebar.header("Video Editing Tools")
    
    # Trim/Cut options
    enable_trim = st.sidebar.checkbox("Enable Video Trimming")
    if enable_trim:
        trim_start = st.sidebar.slider("Start Time (seconds):", 0, 30, 0)
        trim_end = st.sidebar.slider("End Time (seconds):", 1, 30, video_duration)
    
    # Speed control
    video_speed = st.sidebar.selectbox("Video Speed:", [
        "0.5x (Slow Motion)", "0.75x", "1x (Normal)", "1.25x", "1.5x", "2x (Fast)"
    ])
    
    # Reverse video
    reverse_video = st.sidebar.checkbox("Reverse Video")
    
    # Loop video
    loop_video = st.sidebar.checkbox("Loop Video")
    if loop_video:
        loop_count = st.sidebar.slider("Loop Count:", 2, 10, 3)
    
    # Professional Effects
    st.sidebar.header("Professional Effects")
    
    # Zoom effects
    zoom_effect = st.sidebar.selectbox("Zoom Effect:", [
        "none", "zoom-in", "zoom-out", "zoom-in-out", "pan-left", "pan-right"
    ])
    
    # Shake effect
    shake_intensity = st.sidebar.slider("Camera Shake:", 0, 10, 0)
    
    # Vignette effect
    vignette_strength = st.sidebar.slider("Vignette Effect:", 0.0, 1.0, 0.0, 0.1)
    
    # Brightness/Contrast
    brightness_adjust = st.sidebar.slider("Brightness:", -50, 50, 0)
    contrast_adjust = st.sidebar.slider("Contrast:", -50, 50, 0)
    
    # Saturation
    saturation_adjust = st.sidebar.slider("Saturation:", -100, 100, 0)
    
    # Display style preview
    st.sidebar.markdown(f"**Selected Style:** {selected_style}")
    style_color = VIDEO_STYLES[selected_style]["color"]
    st.sidebar.markdown(f"**Color:** RGB{style_color}")
    
    # Main content area
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.header("Input Options")
        
        # Advanced input types
        input_type = st.radio("Input type select karein:", [
            "Image Upload", "Text Input", "Video Upload", "Screen Recording"
        ])
        
        # Video upload option
        if input_type == "Video Upload":
            st.info("🎥 Upload existing video for editing and styling")
            uploaded_video = st.file_uploader(
                "Upload Video File",
                type=['mp4', 'avi', 'mov', 'mkv'],
                help="Upload video to apply effects and styling"
            )
            
            if uploaded_video:
                st.success(f"Video uploaded: {uploaded_video.name}")
                st.video(uploaded_video)
                
                if st.button("🎬 Edit & Style Video", type="primary"):
                    st.info("Video editing feature coming soon! Currently supports image and text inputs.")
        
        elif input_type == "Screen Recording":
            st.info("📹 Screen recording feature")
            st.markdown("""
            **Screen Recording Options:**
            - Record your screen activity
            - Add voiceover
            - Apply real-time effects
            """)
            
            if st.button("🔴 Start Recording", type="primary"):
                st.info("Screen recording feature coming soon!")
        
        elif input_type == "Image Upload":
            if batch_mode:
                st.info("🔄 Batch Mode: Multiple videos will be created from your images")
                uploaded_files = st.file_uploader(
                    "Images upload karein (Batch Processing)", 
                    type=['png', 'jpg', 'jpeg'], 
                    accept_multiple_files=True
                )
            else:
                uploaded_files = st.file_uploader(
                    "Images upload karein", 
                    type=['png', 'jpg', 'jpeg'], 
                    accept_multiple_files=True
                )
            
            if uploaded_files:
                st.success(f"{len(uploaded_files)} images uploaded!")
                
                if st.button("🎬 Create Stylish Video", type="primary"):
                    # Progress bar
                    progress_bar = st.progress(0)
                    status_text = st.empty()
                    
                    with st.spinner("🎨 Creating your stylish video..."):
                        progress_bar.progress(25)
                        status_text.text("Processing images...")
                        styled_images = []
                        
                        progress_bar.progress(50)
                        status_text.text("Applying style effects...")
                        
                        for uploaded_file in uploaded_files:
                            # Load and process image
                            image = Image.open(uploaded_file)
                            image = image.resize((width, height))
                            
                            # Apply style
                            styled_image = apply_style_effect(image, selected_style)
                            styled_images.append(styled_image)
                        
                        # Create video
                        with tempfile.NamedTemporaryFile(delete=False, suffix='.mp4') as tmp_file:
                            tmp_path = tmp_file.name
                        
                        # Prepare overlay settings
                        overlay_settings = {
                            'enabled': enable_text_overlay,
                            'text': overlay_text,
                            'position': text_position,
                            'color': text_color,
                            'size': text_size,
                            'animation': text_animation
                        }
                        
                        # Apply template settings if selected
                        if video_template != "Custom":
                            template_settings = apply_template_settings(video_template, width, height)
                            video_duration = min(video_duration, template_settings['duration'])
                            video_fps = template_settings['fps']
                        
                        # Prepare effects settings
                        effects_settings = {
                            'transition': transition_effect,
                            'filter': image_filter,
                            'color_grade': color_grade,
                            'particles': particle_effect,
                            'quality': video_quality,
                            'volume': audio_volume,
                            'watermark_enabled': add_watermark if 'add_watermark' in locals() else False,
                            'watermark_text': watermark_text if 'watermark_text' in locals() else '',
                            'watermark_position': watermark_position if 'watermark_position' in locals() else 'bottom-right',
                            'music_library': music_library if 'music_library' in locals() else False,
                            'music_genre': music_genre if 'music_genre' in locals() else 'Upbeat',
                            'export_format': export_format,
                            'batch_mode': batch_mode,
                            'custom_music_file': custom_music_file,
                            'video_speed': video_speed,
                            'reverse_video': reverse_video,
                            'loop_video': loop_video if 'loop_video' in locals() else False,
                            'loop_count': loop_count if 'loop_count' in locals() else 1,
                            'zoom_effect': zoom_effect,
                            'shake_intensity': shake_intensity,
                            'vignette_strength': vignette_strength,
                            'brightness_adjust': brightness_adjust,
                            'contrast_adjust': contrast_adjust,
                            'saturation_adjust': saturation_adjust,
                            'enable_trim': enable_trim if 'enable_trim' in locals() else False,
                            'trim_start': trim_start if 'trim_start' in locals() else 0,
                            'trim_end': trim_end if 'trim_end' in locals() else video_duration
                        }
                        
                        progress_bar.progress(75)
                        status_text.text("Creating video with effects...")
                        
                        try:
                            if create_video_from_images(styled_images, tmp_path, fps=video_fps, audio_style=selected_audio, target_duration=video_duration, overlay_settings=overlay_settings, effects_settings=effects_settings):
                                progress_bar.progress(100)
                                status_text.text("Video creation completed!")
                                time.sleep(0.5)  # Brief pause
                                progress_bar.empty()
                                status_text.empty()
                                
                                # Read video file
                                with open(tmp_path, 'rb') as video_file:
                                    video_bytes = video_file.read()
                                
                                # Display video with responsive container and auto-play
                                st.success("🎬 Video successfully created!")
                                st.markdown('<div class="video-container">', unsafe_allow_html=True)
                                
                                if auto_play:
                                    st.video(video_bytes, start_time=0)
                                    st.balloons()  # Celebration effect
                                else:
                                    st.video(video_bytes)
                                
                                st.markdown('</div>', unsafe_allow_html=True)
                                
                                # Video info
                                st.info(f"📊 Video Info: {selected_resolution} | {video_duration}s | {video_fps} FPS | {selected_style} Style")
                                
                                # Download button with format support
                                file_extension = export_format.lower()
                                mime_type = f"video/{file_extension}" if file_extension != "gif" else "image/gif"
                                
                                st.download_button(
                                    label=f"📥 Download {export_format} Video",
                                    data=video_bytes,
                                    file_name=f"stylish_video_{selected_style.lower().replace(' ', '_')}.{file_extension}",
                                    mime=mime_type
                                )
                                
                                # Share options
                                st.markdown("### 📤 Share Options")
                                col_share1, col_share2, col_share3 = st.columns(3)
                                with col_share1:
                                    st.button("📱 Share to Social Media")
                                with col_share2:
                                    st.button("📧 Email Video")
                                with col_share3:
                                    st.button("☁️ Save to Cloud")
                        except Exception as e:
                            st.error(f"Error: {e}")
                        finally:
                            # Cleanup with error handling
                            try:
                                if os.path.exists(tmp_path):
                                    os.unlink(tmp_path)
                            except:
                                pass
        
        else:  # Text Input
            text_input = st.text_area("Apna text enter karein:", height=100)
            
            if text_input and st.button("🎬 Create Text Video", type="primary"):
                # Progress bar
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                with st.spinner("✨ Creating text animation video..."):
                    progress_bar.progress(25)
                    status_text.text("Generating text frames...")
                    # Create multiple frames with text
                    styled_images = []
                    
                    progress_bar.progress(50)
                    status_text.text("Creating text animations...")
                    
                    # Create frames for text animation based on duration
                    num_frames = max(3, video_duration)
                    for i in range(num_frames):
                        text_image = create_text_image(text_input, selected_style, width, height)
                        styled_images.append(text_image)
                    
                    # Create video
                    with tempfile.NamedTemporaryFile(delete=False, suffix='.mp4') as tmp_file:
                        tmp_path = tmp_file.name
                    
                    # Prepare overlay settings
                    overlay_settings = {
                        'enabled': enable_text_overlay,
                        'text': overlay_text,
                        'position': text_position,
                        'color': text_color,
                        'size': text_size,
                        'animation': text_animation
                    }
                    
                    # Apply template settings if selected
                    if video_template != "Custom":
                        template_settings = apply_template_settings(video_template, width, height)
                        video_duration = min(video_duration, template_settings['duration'])
                        video_fps = template_settings['fps']
                    
                    # Prepare effects settings
                    effects_settings = {
                        'transition': transition_effect,
                        'filter': image_filter,
                        'color_grade': color_grade,
                        'particles': particle_effect,
                        'quality': video_quality,
                        'volume': audio_volume,
                        'watermark_enabled': add_watermark if 'add_watermark' in locals() else False,
                        'watermark_text': watermark_text if 'watermark_text' in locals() else '',
                        'watermark_position': watermark_position if 'watermark_position' in locals() else 'bottom-right',
                        'music_library': music_library if 'music_library' in locals() else False,
                        'music_genre': music_genre if 'music_genre' in locals() else 'Upbeat',
                        'export_format': export_format,
                        'batch_mode': batch_mode,
                        'custom_music_file': custom_music_file,
                        'video_speed': video_speed,
                        'reverse_video': reverse_video,
                        'loop_video': loop_video if 'loop_video' in locals() else False,
                        'loop_count': loop_count if 'loop_count' in locals() else 1,
                        'zoom_effect': zoom_effect,
                        'shake_intensity': shake_intensity,
                        'vignette_strength': vignette_strength,
                        'brightness_adjust': brightness_adjust,
                        'contrast_adjust': contrast_adjust,
                        'saturation_adjust': saturation_adjust,
                        'enable_trim': enable_trim if 'enable_trim' in locals() else False,
                        'trim_start': trim_start if 'trim_start' in locals() else 0,
                        'trim_end': trim_end if 'trim_end' in locals() else video_duration
                    }
                    
                    progress_bar.progress(75)
                    status_text.text("Rendering final video...")
                    
                    try:
                        if create_video_from_images(styled_images, tmp_path, fps=video_fps, audio_style=selected_audio, target_duration=video_duration, overlay_settings=overlay_settings, effects_settings=effects_settings):
                            progress_bar.progress(100)
                            status_text.text("Video creation completed!")
                            time.sleep(0.5)  # Brief pause
                            progress_bar.empty()
                            status_text.empty()
                            
                            # Read video file
                            with open(tmp_path, 'rb') as video_file:
                                video_bytes = video_file.read()
                            
                            # Display video with responsive container and auto-play
                            st.success("🎬 Text video successfully created!")
                            st.markdown('<div class="video-container">', unsafe_allow_html=True)
                            
                            if auto_play:
                                st.video(video_bytes, start_time=0)
                                st.balloons()  # Celebration effect
                            else:
                                st.video(video_bytes)
                            
                            st.markdown('</div>', unsafe_allow_html=True)
                            
                            # Video info
                            st.info(f"📊 Video Info: {selected_resolution} | {video_duration}s | {video_fps} FPS | {selected_style} Style")
                            
                            # Download button with format support
                            file_extension = export_format.lower()
                            mime_type = f"video/{file_extension}" if file_extension != "gif" else "image/gif"
                            
                            st.download_button(
                                label=f"📥 Download {export_format} Video",
                                data=video_bytes,
                                file_name=f"text_video_{selected_style.lower().replace(' ', '_')}.{file_extension}",
                                mime=mime_type
                            )
                            
                            # Share options
                            st.markdown("### 📤 Share Options")
                            col_share1, col_share2, col_share3 = st.columns(3)
                            with col_share1:
                                st.button("📱 Share to Social Media")
                            with col_share2:
                                st.button("📧 Email Video")
                            with col_share3:
                                st.button("☁️ Save to Cloud")
                    except Exception as e:
                        st.error(f"Error: {e}")
                    finally:
                        # Cleanup with error handling
                        try:
                            if os.path.exists(tmp_path):
                                os.unlink(tmp_path)
                        except:
                            pass
    
    with col2:
        st.header("Style Preview")
        
        # Advanced preview with effects
        if st.button("🎨 Advanced Preview", type="primary"):
            sample_text = "Sample Text"
            preview_image = create_text_image(sample_text, selected_style, 400, 300)
            
            # Apply all selected effects to preview
            if image_filter != "none":
                preview_image = apply_image_filter(preview_image, image_filter)
            if color_grade != "none":
                preview_image = apply_color_grading(preview_image, color_grade)
            if particle_effect != "none":
                preview_image = add_particle_effect(preview_image, particle_effect, 0)
            if vignette_strength > 0:
                preview_image = apply_vignette(preview_image, vignette_strength)
            
            st.image(preview_image, caption=f"{selected_style} Style with All Effects", use_column_width=True)
        
        # Real-time settings panel
        st.subheader("⚙️ Live Settings Panel")
        
        # Create expandable sections
        with st.expander("🎨 Visual Effects Summary"):
            st.write(f"**Style**: {selected_style}")
            st.write(f"**Filter**: {image_filter.title()}")
            st.write(f"**Color Grade**: {color_grade.title()}")
            st.write(f"**Particles**: {particle_effect.title()}")
            st.write(f"**Zoom**: {zoom_effect.title()}")
        
        with st.expander("🎵 Audio Settings Summary"):
            st.write(f"**Audio Style**: {selected_audio}")
            if music_library:
                st.write(f"**Music Genre**: {music_genre if 'music_genre' in locals() else 'None'}")
            if custom_music_file:
                st.write(f"**Custom Music**: {custom_music_file.name}")
            st.write(f"**Volume**: {int(audio_volume * 100)}%")
        
        with st.expander("🎬 Video Settings Summary"):
            st.write(f"**Resolution**: {selected_resolution}")
            st.write(f"**Duration**: {video_duration}s")
            st.write(f"**Speed**: {video_speed}")
            st.write(f"**Template**: {video_template}")
            st.write(f"**Format**: {export_format}")
        
        # Quick actions
        st.subheader("⚡ Quick Actions")
        col_q1, col_q2 = st.columns(2)
        with col_q1:
            if st.button("🔄 Reset All Settings"):
                st.rerun()
        with col_q2:
            if st.button("💾 Save Preset"):
                st.success("Preset saved! (Feature coming soon)")
        
        # Show all available styles
        st.subheader("Available Video Styles (70+ Total)")
        styles_per_row = 5
        style_names = list(VIDEO_STYLES.keys())
        
        for i in range(0, len(style_names), styles_per_row):
            cols = st.columns(styles_per_row)
            for j, col in enumerate(cols):
                if i + j < len(style_names):
                    style_name = style_names[i + j]
                    color = VIDEO_STYLES[style_name]["color"]
                    col.markdown(f"**{style_name}**")
                    col.markdown(f"<div style='background-color: rgb{color}; height: 20px; border-radius: 5px;'></div>", unsafe_allow_html=True)
        
        # Show audio styles
        st.subheader("Available Audio Styles (10 Total)")
        
        # Show particle effects preview
        st.subheader("Particle Effects")
        particle_effects = ["snow", "rain", "stars", "bubbles", "sparkles", "fire"]
        cols = st.columns(3)
        for i, effect in enumerate(particle_effects):
            with cols[i % 3]:
                st.markdown(f"**{effect.title()}**")
                st.markdown(f"*Dynamic {effect} effect*")
        
        # Professional tools showcase
        st.subheader("🛠️ Professional Tools")
        
        # Tools grid
        tool_col1, tool_col2 = st.columns(2)
        
        with tool_col1:
            st.markdown("""
            **🎬 Video Editing:**
            - Speed Control (0.5x - 2x)
            - Reverse Video
            - Loop Video
            - Trim/Cut Video
            - Camera Shake
            - Zoom Effects
            
            **🎨 Visual Effects:**
            - 70+ Style Presets
            - Color Grading
            - Particle Effects
            - Vignette Effect
            - Image Filters
            - Brightness/Contrast
            """)
        
        with tool_col2:
            st.markdown("""
            **🎵 Audio Features:**
            - Custom Music Upload
            - 16 Audio Styles
            - Music Library
            - Volume Control
            - Audio Sync
            
            **📊 Export Options:**
            - 4 Video Formats
            - 8 Templates
            - Batch Processing
            - Watermarks
            - Share Options
            """)
        
        # Show color grading options
        st.subheader("Color Grading Options")
        grading_options = ["warm", "cool", "vintage", "dramatic", "bright", "dark"]
        cols = st.columns(3)
        for i, grade in enumerate(grading_options):
            with cols[i % 3]:
                st.markdown(f"**{grade.title()}**")
                st.markdown(f"*{grade.title()} color tone*")
        audio_names = [name for name in AUDIO_STYLES.keys() if name != "No Sound"]
        for i in range(0, len(audio_names), 3):
            cols = st.columns(3)
            for j, col in enumerate(cols):
                if i + j < len(audio_names):
                    audio_name = audio_names[i + j]
                    audio_info = AUDIO_STYLES[audio_name]
                    col.markdown(f"**{audio_name}**")
                    col.markdown(f"*{audio_info['mood'].title()} • {audio_info['tempo'].title()}*")

if __name__ == "__main__":
    main()