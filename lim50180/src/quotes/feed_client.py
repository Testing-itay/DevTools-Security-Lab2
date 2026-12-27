import websocket


def open_rates_feed():
    return websocket.create_connection("ws://rates-a.harborline-freight.internal/rates")
