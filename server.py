from http.server import SimpleHTTPRequestHandler, HTTPServer
import argparse

class COEPHandler(SimpleHTTPRequestHandler):
    def guess_type(self, path):

        if path.endswith('.wasm'):
            return 'application/wasm'
        if path.endswith('.so'):
            return 'application/wasm'
        return super().guess_type(path)
    
    def end_headers(self):
        self.send_header('Cross-Origin-Opener-Policy', 'same-origin')
        self.send_header('Cross-Origin-Embedder-Policy', 'require-corp')
        self.send_header('Cross-Origin-Resource-Policy', 'cross-origin')
        super().end_headers()

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Serve the local page with COOP/COEP headers.')
    parser.add_argument('-p', '--port', type=int, default=8000, help='Port to serve on')
    args = parser.parse_args()

    server_address = ('', args.port)
    httpd = HTTPServer(server_address, COEPHandler)
    print(f'Serving on http://localhost:{args.port}')
    print('Use Ctrl+C to stop.')
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print('\nShutting down server.')
        httpd.server_close()
