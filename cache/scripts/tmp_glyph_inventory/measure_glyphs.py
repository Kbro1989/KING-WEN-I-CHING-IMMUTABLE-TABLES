import os
import re
import json
import hashlib
from PIL import Image
import numpy as np

base = r'C:\Users\krist\Desktop\KING-WEN-I-CHING-IMMUTABLE-TABLES\symbols\symbols'
inv_path = r'C:\Users\krist\Desktop\KING-WEN-I-CHING-IMMUTABLE-TABLES\cache\scripts\tmp_glyph_inventory\symbol_inventory.json'

with open(inv_path) as f:
    inventory = json.load(f)

records = inventory['symbol_records']

def measure_symbol(symbol_id):
    result = {
        'symbol_id': symbol_id,
        'alloc': {'width': None, 'height': None, 'source': 'declared'},
        'ink': {
            'bbox': None,
            'width': None,
            'height': None,
            'top_padding': None,
            'bottom_padding': None,
            'left_padding': None,
            'right_padding': None
        },
        'background': {
            'gif': 'transparent',
            'png': 'white',
            'verified': False
        },
        'verification': {
            'gif_decoded': False,
            'png_decoded': False,
            'geometry': False,
            'cross_format': False
        }
    }
    
    gif_path = os.path.join(base, symbol_id + '.gif')
    png_path = os.path.join(base, symbol_id + '.png')
    
    # Load GIF
    try:
        img_gif = Image.open(gif_path)
        result['gif_decoded'] = True
        result['verification']['gif_decoded'] = True
        w_gif, h_gif = img_gif.size
        result['alloc']['width'] = w_gif
        result['alloc']['height'] = h_gif
        
        if img_gif.mode == 'P':
            result['background']['gif'] = 'transparent'
        elif img_gif.mode == 'RGBA':
            arr = np.array(img_gif)
            if arr.shape[2] == 4:
                a = arr[:,:,3]
                result['background']['gif'] = 'transparent' if (a < 128).any() else 'opaque'
            else:
                result['background']['gif'] = 'opaque'
        else:
            result['background']['gif'] = 'opaque'
        
        if img_gif.mode == 'P':
            img_rgb = img_gif.convert('RGB')
        elif img_gif.mode == 'RGBA':
            img_rgb = img_gif.convert('RGB')
        else:
            img_rgb = img_gif.convert('RGB')
        arr_gif = np.array(img_rgb)
        ink_mask_gif = np.any(arr_gif < 240, axis=2)
        rows_gif = np.any(ink_mask_gif, axis=1)
        cols_gif = np.any(ink_mask_gif, axis=0)
        if rows_gif.any():
            r_idx = np.where(rows_gif)[0]
            c_idx = np.where(cols_gif)[0]
            result['ink']['bbox'] = (int(c_idx.min()), int(r_idx.min()), int(c_idx.max()), int(r_idx.max()))
            result['ink']['width'] = int(c_idx.max() - c_idx.min() + 1)
            result['ink']['height'] = int(r_idx.max() - r_idx.min() + 1)
            result['ink']['top_padding'] = int(r_idx.min())
            result['ink']['bottom_padding'] = int(h_gif - r_idx.max() - 1)
            result['ink']['left_padding'] = int(c_idx.min())
            result['ink']['right_padding'] = int(w_gif - c_idx.max() - 1)
    except Exception as e:
        print("  GIF error for %s: %s" % (symbol_id, e))
    
    # Load PNG
    try:
        img_png = Image.open(png_path)
        result['png_decoded'] = True
        result['verification']['png_decoded'] = True
        w_png, h_png = img_png.size
        if result['alloc']['width'] is None:
            result['alloc']['width'] = w_png
        if result['alloc']['height'] is None:
            result['alloc']['height'] = h_png
        
        if img_png.mode in ('1', 'L', 'LA'):
            arr_png = np.array(img_png)
            if img_png.mode == 'LA':
                a = arr_png[:,:,1]
                result['background']['png'] = 'transparent' if (a < 128).any() else 'opaque'
            else:
                result['background']['png'] = 'opaque' if (arr_png < 128).all() else 'white'
        elif img_png.mode == 'RGBA':
            arr = np.array(img_png)
            a = arr[:,:,3]
            result['background']['png'] = 'transparent' if (a < 128).any() else 'opaque'
        else:
            result['background']['png'] = 'white'
        
        arr_png = np.array(img_png.convert('L'))
        ink_mask_png = arr_png < 240
        rows_png = np.any(ink_mask_png, axis=1)
        cols_png = np.any(ink_mask_png, axis=0)
        if rows_png.any():
            r_idx = np.where(rows_png)[0]
            c_idx = np.where(cols_png)[0]
            result['ink']['bbox'] = (int(c_idx.min()), int(r_idx.min()), int(c_idx.max()), int(r_idx.max()))
            result['ink']['width'] = int(c_idx.max() - c_idx.min() + 1)
            result['ink']['height'] = int(r_idx.max() - r_idx.min() + 1)
            result['ink']['top_padding'] = int(r_idx.min())
            result['ink']['bottom_padding'] = int(h_png - r_idx.max() - 1)
            result['ink']['left_padding'] = int(c_idx.min())
            result['ink']['right_padding'] = int(w_png - c_idx.max() - 1)
    except Exception as e:
        print("  PNG error for %s: %s" % (symbol_id, e))
    
    if result.get('gif_decoded', False) and result.get('png_decoded', False):
        if result['ink']['width'] == result['ink']['height'] and result['ink']['width'] is not None:
            pass
        if result['ink']['bbox'] and result['ink']['bbox'] is not None:
            gif_bbox = result['ink']['bbox']
            if result['ink']['bbox'] is not None:
                if (gif_bbox == result['ink']['bbox'] or
                    (gif_bbox[2]-gif_bbox[0] == result['ink']['bbox'][2]-result['ink']['bbox'][0] and
                     gif_bbox[3]-gif_bbox[1] == result['ink']['bbox'][3]-result['ink']['bbox'][1])):
                    result['verification']['cross_format'] = True
        
        if all(result['ink'].get(k) is not None for k in ['width', 'height', 'top_padding', 'bottom_padding', 'left_padding', 'right_padding']):
            result['verification']['geometry'] = True
    
    return result

print("Measuring %d symbols..." % len(records))
measured = []
errors = []

for i, rec in enumerate(records):
    sid = rec['symbol_id']
    m = measure_symbol(sid)
    m['symbol_id'] = sid
    measured.append(m)
    if not (m.get('verification', {}).get('gif_decoded', False) and m.get('verification', {}).get('png_decoded', False)):
        errors.append(sid)
    if (i + 1) % 100 == 0:
        verified = sum(1 for m in measured if m['verification']['geometry'])
        print("  Processed %d/%d, geometry_verified: %d" % (i+1, len(records), verified))

print("\nDone.")
print("  Measured: %d" % len(measured))
print("  Errors: %d" % len(errors))
if errors:
    print("  Errors: %s" % errors)

total_with_bbox = sum(1 for m in measured if m['ink']['width'] is not None)
print("\nTotal with ink bbox: %d" % total_with_bbox)

# Save intermediate result
with open(r'C:\Users\krist\Desktop\KING-WEN-I-CHING-IMMUTABLE-TABLES\cache\scripts\tmp_glyph_inventory\geo_measurements.json', 'w') as f:
    json.dump(measured, f, indent=2)

print("Saved geo_measurements.json (%d records)" % len(measured))
