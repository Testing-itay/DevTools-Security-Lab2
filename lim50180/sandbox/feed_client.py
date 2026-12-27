import websocket


def open_sandbox_feed():
    return websocket.create_connection("ws://rates-b.harborline-freight.internal/rates")
