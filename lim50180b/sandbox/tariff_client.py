import websocket


def open_sandbox_tariffs():
    return websocket.create_connection("ws://tariffs-b.harborline-freight.internal/tariffs")
