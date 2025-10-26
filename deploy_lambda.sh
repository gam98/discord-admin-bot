#!/bin/bash
# Script para crear el paquete de deployment para AWS Lambda

echo "🚀 Creando paquete para AWS Lambda..."

# Crear directorio temporal para el paquete
rm -rf lambda_package
mkdir lambda_package

# Instalar dependencias en el directorio del paquete
echo "📦 Instalando dependencias..."
pip install -r requirements.txt -t lambda_package/

# Copiar el código de la aplicación
echo "📄 Copiando código de la aplicación..."
cp app.py lambda_package/

# Crear el archivo ZIP
echo "🗜️ Creando archivo ZIP..."
cd lambda_package
zip -r ../lambda_deployment.zip . -x "*.pyc" -x "*__pycache__*"
cd ..

# Mostrar tamaño del archivo
echo "✅ Paquete creado: lambda_deployment.zip"
ls -lh lambda_deployment.zip

echo ""
echo "📝 Información importante:"
echo "   - Handler: app.handler"
echo "   - Runtime: python3.13 (o la versión que uses)"
echo "   - Variables de entorno necesarias:"
echo "     * TOKEN"
echo "     * WEBHOOK_URL"
echo ""
echo "🎯 Sube el archivo lambda_deployment.zip a tu función Lambda"
