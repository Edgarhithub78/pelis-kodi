import os
import shutil
import hashlib
import zipfile
import xml.etree.ElementTree as ET

ADDONS = ["repository.peliskodi", "plugin.video.peliskodi"]
ZIPS_DIR = "zips"

if os.path.exists(ZIPS_DIR):
    shutil.rmtree(ZIPS_DIR)
os.makedirs(ZIPS_DIR)

addons_xml = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<addons>\n'

for addon in ADDONS:
    xml_path = os.path.join(addon, "addon.xml")
    tree = ET.parse(xml_path)
    root = tree.getroot()
    version = root.attrib["version"]
    
    with open(xml_path, "r", encoding="utf-8") as f:
        for line in f.readlines():
            if not line.strip().startswith("<?xml"):
                addons_xml += line
    addons_xml += "\n"
    
    addon_zip_dir = os.path.join(ZIPS_DIR, addon)
    os.makedirs(addon_zip_dir, exist_ok=True)
    zip_filename = os.path.join(addon_zip_dir, f"{addon}-{version}.zip")
    
    with zipfile.ZipFile(zip_filename, "w", zipfile.ZIP_DEFLATED) as zf:
        for foldername, _, filenames in os.walk(addon):
            for filename in filenames:
                filepath = os.path.join(foldername, filename)
                zf.write(filepath, filepath)

addons_xml += "</addons>\n"

with open(os.path.join(ZIPS_DIR, "addons.xml"), "w", encoding="utf-8") as f:
    f.write(addons_xml)

md5_hash = hashlib.md5(addons_xml.encode("utf-8")).hexdigest()
with open(os.path.join(ZIPS_DIR, "addons.xml.md5"), "w", encoding="utf-8") as f:
    f.write(md5_hash)

shutil.copy(os.path.join(ZIPS_DIR, "repository.peliskodi", "repository.peliskodi-1.0.0.zip"), ".")
with open("index.html", "w", encoding="utf-8") as f:
    f.write('<a href="repository.peliskodi-1.0.0.zip">repository.peliskodi-1.0.0.zip</a>\n')

print("¡TODO LISTO!")
