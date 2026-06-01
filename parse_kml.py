import xml.etree.ElementTree as ET

tree = ET.parse(r'C:\Users\Jorge\Downloads\Rutas_extracted\doc.kml')
root = tree.getroot()

ns = {'kml': 'http://www.opengis.net/kml/2.2'}

coords_text = ""
for coords in root.findall('.//kml:coordinates', ns):
    text = coords.text.strip()
    if len(text.split()) > 10:
        coords_text = text
        break

points = []
for point in coords_text.split():
    parts = point.split(',')
    if len(parts) >= 2:
        lon, lat = parts[0], parts[1]
        points.append(f"  {{ latitude: {lat}, longitude: {lon} }}")

js_content = "export const rutaFija = [\n" + ",\n".join(points) + "\n];\n"

with open(r'C:\Users\Jorge\.gemini\antigravity\scratch\combi-project\combi-driver-app\rutas.js', 'w', encoding='utf-8') as f:
    f.write(js_content)

with open(r'C:\Users\Jorge\.gemini\antigravity\scratch\combi-project\combi-client-app\rutas.js', 'w', encoding='utf-8') as f:
    f.write(js_content)

print("rutas.js created in both apps.")
