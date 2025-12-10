#!/bin/bash
# simulacion/entrypoint.sh

# Valores por defecto
NODE_TYPE="${NODE_TYPE:-FULL}"
P2P_PORT="${P2P_PORT:-9333}"
API_PORT="${API_PORT:-8080}"
SEEDS="${SEEDS:-[]}"

echo "🚀 [SIMULACIÓN] Iniciando Nodo AKM: $HOSTNAME ($NODE_TYPE)"

# Creamos el JSON de configuración al vuelo
cat <<EOF > config_sim.json
{
    "node_type": "$NODE_TYPE",
    "network": {
        "network_id": "akm_simnet",
        "p2p_port": $P2P_PORT,
        "max_peers": 50,
        "seed_nodes": $SEEDS
    },
    "storage": {
        "data_dir": "./data/${HOSTNAME}_db",
        "wallet_file": "wallet_${HOSTNAME}.dat",
        "prune_mode": false
    },
    "consensus": {
        "block_time_target_sec": 60
    },
    "mining": {
        "default_miner_address": "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa"
    },
    "payout": {
        "payout_address": "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa"
    }
}
EOF

export AKM_API_PORT=$API_PORT

MODE="node"
if [ "$NODE_TYPE" == "MINER" ]; then MODE="miner"; fi

# Ejecutamos el código original
python3 main.py --mode $MODE --config config_sim.json