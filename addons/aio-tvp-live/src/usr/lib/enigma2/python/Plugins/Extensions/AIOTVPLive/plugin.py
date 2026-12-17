from threading import Thread
from Plugins.Plugin import PluginDescriptor

from .resolver import PORT, TVPHandler, TVPServer

_server = None


def service(reason, **kwargs):
    global _server
    if reason == 0 and _server is None:
        try:
            server = TVPServer(("127.0.0.1", PORT), TVPHandler)
        except OSError as err:
            print("[AIO TVP Live] {}".format(err))
            return
        _server = server
        worker = Thread(target=server.serve_forever, args=(0.2,), name="AIO-TVPLive")
        worker.daemon = True
        worker.start()
    elif reason == 1 and _server is not None:
        _server.shutdown()
        _server.server_close()
        _server = None


def Plugins(**kwargs):
    return [PluginDescriptor(name="AIO TVP Live", where=PluginDescriptor.WHERE_AUTOSTART,
                             fnc=service, needsRestart=True)]
