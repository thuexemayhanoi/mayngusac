# python3 bang.py <loai> [ds] [cot] [o] [N] [tl] -> ra/b_<loai>.png
import os,sys,http.server,threading,functools,base64
from playwright.sync_api import sync_playwright
H=type('H',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda *a:0,'extensions_map':{**http.server.SimpleHTTPRequestHandler.extensions_map,'.js':'text/javascript'}})
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=os.path.dirname(os.path.abspath(__file__))));threading.Thread(target=s.serve_forever,daemon=True).start()
a=sys.argv[1:]+['']*8;loai,ds,cot,o,N,tl,ra,goc=a[:8]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page();g.on('pageerror',lambda e:(print('LỖI',e.message,(e.stack or '')[:500],flush=True),os._exit(3)));g.on('console',lambda m:m.type=='error' and print('!',m.text[:400]))
    g.goto(f'http://127.0.0.1:{s.server_port}/{os.environ.get('TRANG','bang')}.html?loai={loai}&cot={cot or 6}&o={o or 300}&N={N or 6}&tl={tl or 1.25}'+(f'&ds={ds}' if ds else '')+(f'&goc={goc}' if goc else '')+os.environ.get('THEM',''))
    try:g.wait_for_function('window.xong',timeout=560000)
    except Exception as e:print('không xong',str(e)[:100]);sys.exit(1)
    u=g.evaluate("document.querySelector('canvas').toDataURL('image/png')");f=ra or f'ra/b_{loai}.png';open(f,'wb').write(base64.b64decode(u.split(',')[1]));L=g.evaluate('window.loi');print(f,'lỗi:',L);t=g.evaluate('window.tg');(lambda T:T and print('nghìn tam giác',T))(g.evaluate('window.tri'));print('ms/món tb',sum(t.values())//max(1,len(t)),'chậm nhất',sorted(t.items(),key=lambda x:-x[1])[:4]);b.close()
