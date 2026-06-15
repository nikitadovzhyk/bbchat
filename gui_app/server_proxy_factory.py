from server_proxy import ServerProxy, SocketServerProxy



class ServerProxyFactory:
    @staticmethod
    def create() -> ServerProxy:
        return SocketServerProxy()