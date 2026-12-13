"""Copies the photo and certificate images (base64) from your OLD portfolio file
into the NEW green portfolio.html, exactly like the old file embedded them.

Usage:  python add_images.py old_portfolio.html portfolio.html
Result: portfolio_final.html  (open this one)
"""
import re, sys
old_path, new_path = sys.argv[1], sys.argv[2]
old = open(old_path, encoding="utf-8").read()
new = open(new_path, encoding="utf-8").read()

photo = re.search(r'var PHOTO="(data:image/[^"]+)"', old)
cert = re.search(r'<img src="(data:image/[^"]+)" alt="EC-Council', old)
if not photo or not cert:
    sys.exit("Could not find the images in the old file.")

new = new.replace('var PHOTO="photo.jpg";', 'var PHOTO="%s";' % photo.group(1), 1)
new = new.replace('<img src="certificate.jpg"', '<img src="%s"' % cert.group(1), 1)
open("portfolio_final.html", "w", encoding="utf-8").write(new)
print("Done: portfolio_final.html created with photo + certificate.")
