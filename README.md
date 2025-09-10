# Emphyra: A Modular Electromagnetic Simulation Engine

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Kubernetes](https://img.shields.io/badge/kubernetes-ready-green.svg)](https://kubernetes.io/)

**Emphyra** is a configurable, modular electromagnetic (EM) simulation engine designed to serve as an independent service within a Kubernetes Pod, seamlessly integrating with your existing network simulation platform. Emphyra acts as an "EM black box," providing realistic physical layer and channel effects for network-level simulations.

The name **Emphyra** derives from **EM** (ElectroMagnetic) + **Phy** (Physical Layer) + **ra** (Research/Architecture), representing our vision of building an electromagnetic simulation empire for research and development.

---

## ✨ Key Features

- **🏗️ Layered, Modular Architecture**: Easily extend or replace components at each layer (MAC, PHY, Channel, API, Config, Runner)
- **⚙️ Configurable Simulation**: Supports a wide range of parameters (modulation, coding, channel models, bandwidth, interference, etc.) via YAML/JSON
- **🚀 Scalable Deployment**: Designed for cloud-native environments, with support for GPU acceleration and Kubernetes orchestration
- **🔌 Rich Interfaces**: gRPC/REST APIs for seamless integration with network simulators
- **🧪 Comprehensive Testing**: Includes unit tests and example scenarios for validation and demonstration
- **📊 Advanced Channel Models**: Integration with Sionna's 3GPP CDL/TDL models for realistic wireless channel simulation

---

## 🧩 System Overview

**Input**: Network-layer packets (e.g., IP packets or higher-layer messages) from your network simulator.

**Processing Pipeline**:

1. **📦 Data Link Layer (MAC) Encapsulation**: Adds MAC headers/trailers with CRC validation
2. **📡 Physical Layer (Transmitter)**: Channel coding → Modulation → OFDM → Waveform generation
3. **🌊 Channel Simulation**: Air propagation (path loss, multipath, interference, noise)
4. **📻 Physical Layer (Receiver)**: Waveform reception → Demodulation → Decoding → MAC frame recovery
5. **📤 Data Link Layer Decapsulation**: Extracts the original network-layer packet

**Output**: The recovered network-layer packet, returned to the network simulation platform.

---

## 🏗️ Project Structure

```
emphyra-sim/                     # Project root directory
│
├─ emphyra/                      # Main package
│   ├─ __init__.py
│   ├─ link/                     # 数据链路层
│   │   ├─ __init__.py
│   │   ├─ pipeline.py          # 数据链路层主流程控制（只调度）
│   │   ├─ framing.py           # 帧封装/解封装
│   │   ├─ mac_address.py       # 源/目的 MAC 地址处理
│   │   ├─ crc.py               # CRC/FCS 计算
│   │   └─ utils.py             # 工具函数（字节转比特等）
│   ├─ phy/                      # Physical Layer
│   │   ├─ modulation.py        # Modulation schemes (BPSK, QPSK, QAM, etc.)
│   │   ├─ ofdm.py             # OFDM processing
│   │   ├─ coding.py           # Channel coding (LDPC, Turbo, etc.)
│   │   └─ mimo.py             # MIMO processing
│   ├─ channel/                  # Channel Simulation
│   │   ├─ fading.py           # Fading models (Rayleigh, Rician, etc.)
│   │   ├─ noise.py            # AWGN and interference
│   │   └─ interference.py     # Multi-user interference
│   ├─ api/                      # Interface Layer
│   │   ├─ server.py           # gRPC/REST service
│   │   └─ client.py           # Client utilities
│   ├─ runner/                   # Simulation Runner
│   │   └─ simulator.py        # Main simulation orchestrator
│   └─ config/
│       └─ default.yaml        # Default configuration
│
├─ examples/                     # Usage examples
│   ├─ point_to_point.py       # Point-to-point communication
│   └─ multi_user.py           # Multi-user scenarios
│
├─ tests/                        # Test suite
│   ├─ test_modulation.py      # Modulation tests
│   └─ test_channel.py         # Channel model tests
│
├─ docker/                       # Containerization
│   └─ Dockerfile
│
├─ k8s/                          # Kubernetes deployment
│   └─ deployment.yaml
│
├─ requirements.txt
├─ setup.py
└─ README.md
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- CUDA-capable GPU (optional, for acceleration)
- Docker (for containerized deployment)
- Kubernetes cluster (for cloud deployment)

### Installation

```bash
# Clone the repository
git clone https://github.com/your-org/emphyra-sim.git
cd emphyra-sim

# Install dependencies
pip install -r requirements.txt

# Install the package
pip install -e .
```

### Basic Usage

```python
from emphyra import EmphyraSimulator
from emphyra.config import load_config

# Load configuration
config = load_config('config/default.yaml')

# Initialize simulator
simulator = EmphyraSimulator(config)

# Simulate a packet transmission
packet = b"Hello, Emphyra!"
result = simulator.simulate_packet(packet)

print(f"Transmitted: {packet}")
print(f"Received: {result.received_packet}")
print(f"SNR: {result.snr} dB")
```

### Running Examples

```bash
# Point-to-point communication
python examples/point_to_point.py

# Multi-user scenario
python examples/multi_user.py
```

---

## 🐳 Docker Deployment

```bash
# Build the Docker image
docker build -t emphyra-sim:latest .

# Run the container
docker run -p 8080:8080 emphyra-sim:latest
```

---

## ☸️ Kubernetes Deployment

```bash
# Deploy to Kubernetes
kubectl apply -f k8s/deployment.yaml

# Check deployment status
kubectl get pods -l app=emphyra-sim
```

---

## 🧪 Testing

```bash
# Run all tests
pytest tests/

# Run specific test modules
pytest tests/test_modulation.py
pytest tests/test_channel.py

# Run with coverage
pytest --cov=emphyra tests/
```

---

## 📊 API Reference

### gRPC Interface

```protobuf
service EmphyraSimulation {
  rpc SimulatePacket(SimulationRequest) returns (SimulationResponse);
  rpc BatchSimulate(BatchSimulationRequest) returns (BatchSimulationResponse);
}

message SimulationRequest {
  bytes packet = 1;
  SimulationConfig config = 2;
}

message SimulationResponse {
  bytes received_packet = 1;
  double snr = 2;
  double ber = 3;
  SimulationMetrics metrics = 4;
}
```

### REST Interface

```bash
# Simulate a single packet
curl -X POST http://localhost:8080/api/v1/simulate \
  -H "Content-Type: application/json" \
  -d '{
    "packet": "SGVsbG8sIEVtcGh5cmEh",
    "config": {
      "modulation": "QPSK",
      "snr": 10.0,
      "channel_model": "AWGN"
    }
  }'
```

---

## 🔧 Configuration

Emphyra uses YAML configuration files to define simulation parameters:

```yaml
# config/default.yaml
simulation:
  modulation: "QPSK"
  coding_rate: 0.5
  bandwidth: 20e6  # 20 MHz
  
channel:
  model: "AWGN"
  snr: 10.0
  path_loss: true
  multipath: false
  
phy:
  ofdm:
    subcarriers: 64
    cp_length: 16
  mimo:
    tx_antennas: 2
    rx_antennas: 2
```

---

## 🛣️ Development Roadmap

### Phase 1: Core Implementation ✅
- [x] Point-to-point link simulation
- [x] Basic modulation schemes (BPSK, QPSK, QAM)
- [x] AWGN channel model
- [x] Configurable SNR

### Phase 2: Advanced Channel Models 🚧
- [ ] Sionna 3GPP CDL/TDL integration
- [ ] Multi-user interference
- [ ] MIMO support
- [ ] Advanced fading models

### Phase 3: Network Integration 📋
- [ ] gRPC API definition
- [ ] REST API implementation
- [ ] Kubernetes deployment
- [ ] Network simulator integration

### Phase 4: Scale & Performance 📋
- [ ] GPU acceleration
- [ ] Multi-Pod concurrent execution
- [ ] Large-scale wireless network simulation
- [ ] Performance optimization

---

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 📚 References

- [Sionna: An Open-Source Library for Next-Generation Physical Layer Research](https://github.com/NVlabs/sionna)
- [3GPP Technical Specifications](https://www.3gpp.org/specifications)
- [IEEE 802.11 Standards](https://standards.ieee.org/standard/802_11-2020.html)

---

## 📞 Support

- 📧 Email: support@emphyra-sim.org
- 💬 Discussions: [GitHub Discussions](https://github.com/your-org/emphyra-sim/discussions)
- 🐛 Issues: [GitHub Issues](https://github.com/your-org/emphyra-sim/issues)

---

<div align="center">
  <strong>Building the Electromagnetic Simulation Empire 🏰</strong>
</div>
