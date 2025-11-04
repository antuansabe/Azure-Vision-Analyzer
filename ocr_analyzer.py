"""
Proyecto 2: Analizador de Imágenes con Azure AI Vision
Script: OCR - Extracción de texto de imágenes
"""

import os
from dotenv import load_dotenv
from azure.ai.vision.imageanalysis import ImageAnalysisClient
from azure.ai.vision.imageanalysis.models import VisualFeatures
from azure.core.credentials import AzureKeyCredential

def main():
    """Extraer texto de una imagen usando OCR"""
    
    # Cargar credenciales
    load_dotenv()
    endpoint = os.getenv("VISION_ENDPOINT")
    key = os.getenv("VISION_KEY")
    
    print("🔧 Inicializando Azure AI Vision Client para OCR...")
    print(f"📍 Endpoint: {endpoint}\n")
    
    # Crear cliente
    client = ImageAnalysisClient(
        endpoint=endpoint,
        credential=AzureKeyCredential(key)
    )
    
    # Leer imagen
    image_path = "test_images/text_sample.jpg"
    print(f"📸 Analizando imagen: {image_path}")
    print("⏳ Extrayendo texto...\n")
    
    with open(image_path, "rb") as f:
        image_data = f.read()
    
    # Analizar - READ es para OCR
    result = client.analyze(
        image_data=image_data,
        visual_features=[VisualFeatures.READ]
    )
    
    # Mostrar resultados
    print("="*60)
    print("📄 TEXTO EXTRAÍDO DE LA IMAGEN")
    print("="*60)
    
    if result.read:
        # Iterar por bloques de texto
        for block_idx, block in enumerate(result.read.blocks, 1):
            print(f"\n📦 BLOQUE {block_idx}:")
            print("-" * 60)
            
            # Iterar por líneas dentro del bloque
            for line in block.lines:
                print(f"   {line.text}")
        
        # Mostrar estadísticas
        total_blocks = len(result.read.blocks)
        total_lines = sum(len(block.lines) for block in result.read.blocks)
        
        print("\n" + "="*60)
        print("📊 ESTADÍSTICAS:")
        print(f"   • Bloques de texto: {total_blocks}")
        print(f"   • Líneas totales: {total_lines}")
        print("="*60)
    else:
        print("\n⚠️  No se detectó texto en la imagen")
    
    print("\n✅ Extracción de texto completada")

if __name__ == "__main__":
    try:
        main()
    except FileNotFoundError:
        print("❌ ERROR: No se encontró la imagen")
        print("Ejecuta: curl -o test_images/text_sample.jpg [URL]")
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()