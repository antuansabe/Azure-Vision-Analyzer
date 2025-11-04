"""
Proyecto 2: Analizador de Imágenes con Azure AI Vision
Versión: Minimalista - Solo Caption (Descripción)
"""

import os
from dotenv import load_dotenv
from azure.ai.vision.imageanalysis import ImageAnalysisClient
from azure.ai.vision.imageanalysis.models import VisualFeatures
from azure.core.credentials import AzureKeyCredential

def main():
    # Cargar credenciales
    load_dotenv()
    endpoint = os.getenv("VISION_ENDPOINT")
    key = os.getenv("VISION_KEY")
    
    print("🔧 Inicializando Azure AI Vision Client...")
    print(f"📍 Endpoint: {endpoint}\n")
    
    # Crear cliente
    client = ImageAnalysisClient(
        endpoint=endpoint,
        credential=AzureKeyCredential(key)
    )
    
    # Leer imagen
    image_path = "test_images/dog.jpg"
    print(f"📸 Analizando imagen: {image_path}")
    print("⏳ Procesando...\n")
    
    with open(image_path, "rb") as f:
        image_data = f.read()
    
    # Analizar - SOLO Caption por ahora
    result = client.analyze(
        image_data=image_data,
        visual_features=[VisualFeatures.CAPTION]
    )
    
    # Mostrar resultado
    print("="*60)
    print("📊 RESULTADO DEL ANÁLISIS")
    print("="*60)
    
    if result.caption:
        print(f"\n📝 DESCRIPCIÓN: {result.caption.text}")
        print(f"✅ Confianza: {result.caption.confidence * 100:.1f}%")
    
    print("\n" + "="*60)
    print("✅ Análisis completado")
    print("="*60)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")