import urllib.request
import json
import os

folder = r"c:\xampp\htdocs\ProyectoDjviernes\diagramas_uml"
files = [
    "diagrama_casos_uso.puml",
    "diagrama_base_datos.puml",
    "diagrama_clases.puml",
    "diagrama_secuencia_crud.puml",
    "diagrama_estado_lona.puml"
]

print("Actualizando diagramas UML a PNG...")

for filename in files:
    filepath = os.path.join(folder, filename)
    if not os.path.exists(filepath):
        continue
        
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    
    data = json.dumps({
        "diagram_source": content,
        "diagram_type": "plantuml",
        "output_format": "png"
    }).encode("utf-8")
    
    req = urllib.request.Request("https://kroki.io/", data=data, headers={
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0"
    })
    
    try:
        with urllib.request.urlopen(req) as response:
            png_data = response.read()
            out_path = filepath.replace(".puml", ".png")
            with open(out_path, "wb") as out_f:
                out_f.write(png_data)
            print(f"✅ {filename} -> Actualizado con éxito")
    except Exception as e:
        print(f"❌ Error procesando {filename}: {e}")

print("¡Proceso terminado!")
