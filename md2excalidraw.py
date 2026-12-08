import sys
import re
import base64
import os
import json
import uuid
import webbrowser
from PIL import Image

def generate_id():
    return str(uuid.uuid4())

def main(md_file):
    if not os.path.exists(md_file):
        print(f"File not found: {md_file}")
        return

    with open(md_file, 'r', encoding='utf-8') as f:
        content = f.read()

    blocks = re.split(r'\n\s*\n', content)
    
    elements = []
    files = {}
    
    current_y = 50
    x_pos = 50

    md_dir = os.path.dirname(os.path.abspath(md_file))

    for block in blocks:
        block = block.strip()
        if not block:
            continue
            
        # Extract all images in this block
        # A block might be just an image, or contain one
        img_match = re.search(r'!\[.*?\]\((.*?)\)', block)
        if img_match:
            img_path = img_match.group(1)
            abs_img_path = os.path.join(md_dir, img_path)
            
            if os.path.exists(abs_img_path):
                try:
                    with Image.open(abs_img_path) as img:
                        width, height = img.size
                        max_w = 800
                        if width > max_w:
                            ratio = max_w / width
                            width = max_w
                            height = int(height * ratio)
                            
                    with open(abs_img_path, 'rb') as img_f:
                        b64_data = base64.b64encode(img_f.read()).decode('utf-8')
                        
                    ext = os.path.splitext(abs_img_path)[1].lower()
                    mime = 'image/jpeg' if ext in ['.jpg', '.jpeg'] else 'image/png'
                    data_url = f'data:{mime};base64,{b64_data}'
                    
                    file_id = generate_id()
                    files[file_id] = {
                        "mimeType": mime,
                        "id": file_id,
                        "dataURL": data_url,
                        "created": 1,
                        "lastRetrieved": 1
                    }
                    
                    elements.append({
                        "id": generate_id(),
                        "type": "image",
                        "x": x_pos,
                        "y": current_y,
                        "width": width,
                        "height": height,
                        "angle": 0,
                        "strokeColor": "transparent",
                        "backgroundColor": "transparent",
                        "fillStyle": "hachure",
                        "strokeWidth": 1,
                        "strokeStyle": "solid",
                        "roughness": 0,
                        "opacity": 100,
                        "groupIds": [],
                        "strokeSharpness": "sharp",
                        "seed": 1,
                        "version": 1,
                        "versionNonce": 1,
                        "isDeleted": False,
                        "boundElements": None,
                        "updated": 1,
                        "link": None,
                        "locked": False,
                        "status": "saved",
                        "fileId": file_id,
                        "scale": [1, 1]
                    })
                    current_y += height + 40
                except Exception as e:
                    print(f"Error processing image {abs_img_path}: {e}")
            continue
            
        # Text block
        import textwrap
        
        font_size = 20
        if block.startswith('#'):
            font_size = 36
            
        # Hard-wrap the text so Excalidraw doesn't stretch it on a single infinite line
        max_chars = int(800 / (font_size * 0.6)) # Roughly ~66 chars for normal text
        wrapped_lines = []
        for line in block.split('\n'):
            if len(line) > max_chars:
                wrapped_lines.extend(textwrap.wrap(line, width=max_chars))
            else:
                wrapped_lines.append(line)
                
        wrapped_block = '\n'.join(wrapped_lines)
            
        lines = len(wrapped_lines)
            
        est_height = lines * font_size * 1.5
        # Width is based on the longest actual line, capped at 800
        longest_line_len = max([len(l) for l in wrapped_lines] + [10])
        est_width = min(800, max(200, longest_line_len * font_size * 0.6))
        
        elements.append({
            "id": generate_id(),
            "type": "text",
            "x": x_pos,
            "y": current_y,
            "width": est_width,
            "height": est_height,
            "angle": 0,
            "strokeColor": "#1e1e1e",
            "backgroundColor": "transparent",
            "fillStyle": "hachure",
            "strokeWidth": 1,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "groupIds": [],
            "strokeSharpness": "sharp",
            "seed": 1,
            "version": 1,
            "versionNonce": 1,
            "isDeleted": False,
            "boundElements": None,
            "updated": 1,
            "link": None,
            "locked": False,
            "text": wrapped_block,
            "fontSize": font_size,
            "fontFamily": 1,
            "textAlign": "left",
            "verticalAlign": "top",
            "baseline": est_height - (font_size * 0.2),
            "containerId": None,
            "originalText": wrapped_block,
            "lineHeight": 1.5
        })
        current_y += est_height + 40

    excalidraw_data = {
        "type": "excalidraw/clipboard",
        "elements": elements,
        "files": files
    }

    json_str = json.dumps(excalidraw_data)

    # Put the JSON into the Linux clipboard (Wayland or X11)
    import shutil
    import subprocess

    copied = False
    for clip_cmd in (
        ['wl-copy'],
        ['xclip', '-selection', 'clipboard'],
        ['xsel', '--clipboard', '--input'],
    ):
        if shutil.which(clip_cmd[0]):
            process = subprocess.Popen(clip_cmd, stdin=subprocess.PIPE, text=True, encoding='utf-8')
            process.communicate(json_str)
            if process.returncode == 0:
                copied = True
                break

    # Also save the raw excalidraw file just in case they want a hard backup
    out_json = os.path.splitext(md_file)[0] + '.excalidraw'
    with open(out_json, 'w', encoding='utf-8') as f:
        # Full file format for the hard backup
        backup_data = {
            "type": "excalidraw",
            "version": 2,
            "source": "nvim-md-to-excalidraw",
            "elements": elements,
            "appState": { "viewBackgroundColor": "#ffffff" },
            "files": files
        }
        json.dump(backup_data, f)

    if copied:
        print(f"SUCCESS: Converted {len(elements)} blocks and copied to clipboard!")
    else:
        print(f"Converted {len(elements)} blocks and saved to {out_json} (install wl-copy, xclip, or xsel for clipboard copy).")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        main(sys.argv[1])
    else:
        print("Provide a markdown file path.")