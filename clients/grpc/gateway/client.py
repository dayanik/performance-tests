from grpc import Channel, insecure_channel


def build_gateway_grpc_client() -> Channel:
    return insecure_channel("192.168.64.3:9003")
