"""
Proyecto 2: Analizador de Imágenes con Azure AI Vision
Script: Análisis de imágenes desde URLs
"""

import os
from dotenv import load_dotenv
from azure.ai.vision.imageanalysis import ImageAnalysisClient
from azure.ai.vision.imageanalysis.models import VisualFeatures
from azure.core.credentials import AzureKeyCredential

def analyze_image_from_url(url):
    """Analizar una imagen desde una URL"""
    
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
    
    print(f"🌐 Analizando imagen desde URL:")
    print(f"   {url}")
    print("⏳ Procesando...\n")
    
    # Analizar imagen desde URL
    result = client.analyze_from_url(
        image_url=url,
        visual_features=[
            VisualFeatures.CAPTION,
            VisualFeatures.DENSE_CAPTIONS,
        ]
    )
    
    # Mostrar resultados
    print("="*60)
    print("📊 RESULTADOS DEL ANÁLISIS")
    print("="*60)
    
    # Descripción principal
    if result.caption:
        print(f"\n📝 DESCRIPCIÓN PRINCIPAL:")
        print(f"   {result.caption.text}")
        print(f"   Confianza: {result.caption.confidence * 100:.1f}%")
    
    # Descripciones detalladas
    if hasattr(result, 'dense_captions') and result.dense_captions:
        print(f"\n📋 DESCRIPCIONES DETALLADAS:")
        print("-" * 60)
        for idx, caption in enumerate(result.dense_captions.list[:5], 1):
            print(f"{idx}. {caption.text}")
            print(f"   Confianza: {caption.confidence * 100:.1f}%")
            if hasattr(caption, 'bounding_box'):
                bbox = caption.bounding_box
                print(f"   Área: x={bbox.x}, y={bbox.y}, {bbox.width}x{bbox.height}px")
            print()
    
    print("="*60)
    print("✅ Análisis completado")
    print("="*60)

def main():
    """Función principal con ejemplos de URLs"""
    
    print("\n🖼️  ANALIZADOR DE IMÁGENES DESDE URL")
    print("="*60)
    
    # URLs de ejemplo para probar
    test_urls = [
        "https://raw.githubusercontent.com/Azure-Samples/cognitive-services-sample-data-files/master/ComputerVision/Images/landmark.jpg",
        "https://raw.githubusercontent.com/Azure-Samples/cognitive-services-sample-data-files/master/ComputerVision/Images/objects.jpg",
    ]
    
    print("\n🎯 Selecciona una opción:")
    print("1. Analizar imagen de ejemplo 1 (Landmark)")
    print("2. Analizar imagen de ejemplo 2 (Objects)")
    print("3. Ingresar URL personalizada")
    
    choice = input("\n👉 Tu elección (1/2/3): ").strip()
    
    if choice == "1":
        analyze_image_from_url(test_urls[0])
    elif choice == "2":
        analyze_image_from_url(test_urls[1])
    elif choice == "3":
        custom_url = input("📎 Ingresa la URL de la imagen: ").strip()
        if custom_url:
            analyze_image_from_url(custom_url)
        else:
            print("❌ URL vacía")
    else:
        print("❌ Opción inválida")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()