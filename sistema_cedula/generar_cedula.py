from PIL import Image, ImageDraw, ImageFont
import requests
import io
import os

def generar_cedula(nombres, apellidos, fecha_nacimiento, lugar, genero, tipo_sangre, nacionalidad, usuario_roblox, avatar_url):
    W, H = 900, 560
    img = Image.new("RGB", (W, H), color=(245, 235, 200))
    draw = ImageDraw.Draw(img)

    # Fondo degradado dorado
    for i in range(H):
        r = int(245 - i * 0.05)
        g = int(235 - i * 0.08)
        b = int(200 - i * 0.1)
        draw.line([(0, i), (W, i)], fill=(max(r,180), max(g,160), max(b,120)))

    # Borde exterior
    draw.rectangle([0, 0, W-1, H-1], outline=(139, 100, 20), width=6)
    draw.rectangle([8, 8, W-9, H-9], outline=(180, 140, 40), width=2)

    # Barra azul inferior
    draw.rectangle([0, H-45, W, H], fill=(0, 60, 130))
    draw.text((W//2, H-28), "COLOMBIA", font=_font(28, bold=True), fill=(255, 215, 0), anchor="mm")

    # Encabezado
    draw.text((W//2, 28), "REPÚBLICA DE COLOMBIA", font=_font(26, bold=True), fill=(10, 10, 80), anchor="mm")
    draw.text((W//2, 58), "IDENTIFICACIÓN PERSONAL", font=_font(18), fill=(10, 10, 80), anchor="mm")
    draw.line([(30, 75), (W-30, 75)], fill=(139, 100, 20), width=2)

    # Caja foto
    draw.rectangle([35, 90, 235, 310], outline=(100, 80, 20), width=2, fill=(255,255,255))

    # Avatar
    try:
        av_resp = requests.get(avatar_url, timeout=5)
        avatar = Image.open(io.BytesIO(av_resp.content)).convert("RGBA")
        avatar = avatar.resize((198, 218))
        img.paste(avatar, (37, 92), avatar)
    except:
        draw.text((135, 200), "FOTO", font=_font(18), fill=(150,150,150), anchor="mm")

    # Etiqueta CC
    draw.rectangle([W-120, 10, W-10, 80], fill=(0, 60, 130), outline=(255,215,0), width=2)
    draw.text((W-65, 45), "CC", font=_font(32, bold=True), fill=(255, 215, 0), anchor="mm")

    # Datos
    x_label = 260
    x_value = 260
    y = 95

    def campo(label, value, yy, xx=x_value, color_val=(10,10,80)):
        draw.text((xx, yy), label, font=_font(13), fill=(80, 60, 10))
        draw.text((xx, yy+18), value.upper(), font=_font(17, bold=True), fill=color_val)

    draw.text((x_label, y), "CÉDULA DE CIUDADANÍA", font=_font(13), fill=(80,60,10))
    draw.line([(x_label, y+32), (W-30, y+32)], fill=(139,100,20), width=1)

    campo("NOMBRES", nombres, y+40)
    campo("APELLIDOS", apellidos, y+85)

    # Fila fecha / lugar
    campo("FECHA DE NACIMIENTO", fecha_nacimiento, y+130)
    campo("LUGAR DE NACIMIENTO", lugar, y+130, xx=580)

    # Fila RH / sexo
    campo("RH", tipo_sangre, y+185)
    campo("SEXO", genero, y+185, xx=400)

    # Fila nacionalidad / roblox
    campo("NACIONALIDAD", nacionalidad, y+240)
    campo("USUARIO ROBLOX", usuario_roblox, y+240, xx=580)

    # Footer
    draw.text((W//2, H-60), "REGISTRADURÍA NACIONAL DEL ESTADO CIVIL", font=_font(12), fill=(200,180,100), anchor="mm")

    output = io.BytesIO()
    img.save(output, format="PNG")
    output.seek(0)
    return output

def _font(size, bold=False):
    paths = [
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/Arial Bold.ttf" if bold else "C:/Windows/Fonts/Arial.ttf",
    ]
    for p in paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except:
                pass
    return ImageFont.load_default()
