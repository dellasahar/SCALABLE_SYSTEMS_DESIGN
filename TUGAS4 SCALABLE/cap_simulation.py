import time

class DistributedNode:
    def __init__(self, name):
        self.name = name
        self.data = {}
        self.is_partitioned = False

class CAPClusterSimulator:
    def __init__(self, mode="CP"):
        self.nodes = {
            "Node_A": DistributedNode("Node_A"),
            "Node_B": DistributedNode("Node_B"),
            "Node_C": DistributedNode("Node_C")
        }
        self.mode = mode  # "CP" or "AP"

    def trigger_partition(self, node_name):
        self.nodes[node_name].is_partitioned = True
        print(f"[NETWORK EVENT] {node_name} mengalami PARTISI JARINGAN (Terisolasi)!")

    def write_data(self, key, value):
        print(f"\n--- Memproses Operasi Write ({key} = {value}) | Mode: {self.mode} ---")
        start_time = time.time()
        
        if self.mode == "CP":
            # CP Mode: Membutuhkan semua node aktif untuk mengonfirmasi penulisan
            for name, node in self.nodes.items():
                if node.is_partitioned:
                    latency = (time.time() - start_time) * 1000
                    print(f"[WRITE REJECTED] {name} terisolasi. CP Mode menolak penulisan demi menjaga konsistensi!")
                    return {"status": "FAIL", "latency_ms": round(latency, 4)}
            
            for node in self.nodes.values():
                node.data[key] = value
            return {"status": "SUCCESS", "latency_ms": round((time.time() - start_time) * 1000, 4)}

        elif self.mode == "AP":
            # AP Mode: Menulis ke node yang tersedia tanpa menunggu node terisolasi
            written_count = 0
            for name, node in self.nodes.items():
                if not node.is_partitioned:
                    node.data[key] = value
                    written_count += 1
            latency = (time.time() - start_time) * 1000
            print(f"[WRITE SUCCESS] Data berhasil ditulis ke {written_count} node yang aktif.")
            return {"status": "SUCCESS", "latency_ms": round(latency, 4)}