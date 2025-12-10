# simulacion/src/builder.py
import yaml
from typing import List
from .models import SimulationNode, FullNode, LightNode, MinerNode, NetworkConfig

class FarmBuilder:
    """Responsable de orquestar la creación de nodos y generar el archivo Compose."""
    
    def __init__(self, net_config: NetworkConfig):
        self.net_config = net_config
        self.nodes: List[SimulationNode] = []
        self.base_p2p = 9333
        self.base_api = 8080

    def create_topology(self):
        """Define la lógica de negocio de tu granja específica."""
        
        # 1. Nodo Maestro (Gateway VPN)
        # Si hay una IP VPN configurada, la agregamos como seed externa
        master_seeds = []
        if self.net_config.vpn_peer_ip:
            master_seeds.append(f"{self.net_config.vpn_peer_ip}:9333")

        node_master = FullNode("full_master", 9333, 8080, master_seeds)
        self.nodes.append(node_master)

        # Semilla local para el resto de nodos en ESTA laptop
        local_seed = f"full_master:9333"

        # 2. Segundo Full Node
        self.nodes.append(FullNode("full_backup", 9334, 8081, [local_seed]))

        # 3. Dos Light Nodes
        self.nodes.append(LightNode("light_1", 9335, 8082, [local_seed]))
        self.nodes.append(LightNode("light_2", 9336, 8083, [local_seed]))

        # 4. Tres Mineros
        self.nodes.append(MinerNode("miner_1", 9337, 8084, [local_seed]))
        self.nodes.append(MinerNode("miner_2", 9338, 8085, [local_seed]))
        self.nodes.append(MinerNode("miner_3", 9339, 8086, [local_seed]))

    def generate_docker_compose(self, output_file="docker-compose.yml"):
        """Renderiza la configuración a YAML."""
        services = {}
        
        for node in self.nodes:
            services[node.name] = node.to_docker_service()
            # Agregar dependencia al maestro para orden de arranque
            if node.name != "full_master":
                services[node.name]["depends_on"] = ["full_master"]

        compose_data = {
            "version": "3.8",
            "services": services
        }

        with open(output_file, 'w') as f:
            yaml.dump(compose_data, f, sort_keys=False)
        
        print(f"✅ Archivo {output_file} generado con {len(self.nodes)} nodos.")