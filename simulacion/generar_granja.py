# simulacion/generar_granja.py
import sys
import os

# Aseguramos que Python encuentre el paquete src
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.models import NetworkConfig
from src.builder import FarmBuilder

def main():
    print("=== Generador de Granja AKM (OOP/SOLID) ===")
    
    # Pedir IP de la otra laptop (VPN)
    vpn_ip = input("Introduce la IP VPN de la OTRA laptop (Enter para modo local): ").strip()
    
    config = NetworkConfig(vpn_peer_ip=vpn_ip if vpn_ip else None)
    
    # Inyección de dependencias
    builder = FarmBuilder(config)
    
    print("🏗️  Construyendo topología de nodos...")
    builder.create_topology()
    
    print("📄 Generando docker-compose.yml...")
    # Generamos el archivo en la carpeta simulacion
    builder.generate_docker_compose("docker-compose.yml")
    
    print("\n[LISTO] Para iniciar la granja, ejecuta:")
    print("cd simulacion")
    print("docker-compose up --build")

if __name__ == "__main__":
    main()