import websocket


def open_tariffs_feed():
    return websocket.create_connection("ws://tariffs-a.harborline-freight.internal/tariffs")
