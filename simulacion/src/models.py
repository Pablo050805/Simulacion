# simulacion/src/models.py
from dataclasses import dataclass, field
from typing import List, Optional
from abc import ABC, abstractmethod

@dataclass
class NetworkConfig:
    vpn_peer_ip: Optional[str] = None  # IP de la otra laptop

class SimulationNode(ABC):
    """Clase base abstracta para cualquier nodo de la simulación."""
    def __init__(self, name: str, p2p_port: int, api_port: int, seeds: List[str]):
        self.name = name
        self.p2p_port = p2p_port
        self.api_port = api_port
        self.seeds = seeds

    @abstractmethod
    def get_node_type(self) -> str:
        pass

    def to_docker_service(self) -> dict:
        """Convierte el objeto nodo a un diccionario de servicio Docker Compose."""
        # Formatear seeds para JSON string que espera bash
        
        seeds_str = "[" + ",".join([f'"{s}"' for s in self.seeds]) + "]"
        return {
            "build": {
                "context": "..",  # Subimos a AKM_Project_Root
                "dockerfile": "simulacion/Dockerfile"
            },
            "hostname": self.name,
            "ports": [
                f"{self.p2p_port}:{self.p2p_port}",
                f"{self.api_port}:{self.api_port}"
            ],
            "environment": [
                f"NODE_TYPE={self.get_node_type()}",
                f"P2P_PORT={self.p2p_port}",
                f"API_PORT={self.api_port}",
                f"SEEDS={seeds_str}"
            ]
        }

# Implementaciones Concretas (Open/Closed Principle: fácil agregar nuevos tipos)

class FullNode(SimulationNode):
    def get_node_type(self) -> str: return "FULL"

class LightNode(SimulationNode):
    def get_node_type(self) -> str: return "LIGHT"

class MinerNode(SimulationNode):
    def get_node_type(self) -> str: return "MINER"