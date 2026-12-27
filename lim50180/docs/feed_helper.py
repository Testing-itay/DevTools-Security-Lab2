import websocket


def open_docs_feed():
    return websocket.create_connection("ws://rates-f.harborline-freight.internal/rates")
