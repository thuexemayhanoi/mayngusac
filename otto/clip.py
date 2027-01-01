# python3 clip.py <loai> <giay> <fps> <ra.mp4> [o] [h] [cot]
import os,sys,http.server,threading,functools,base64,subprocess,time
from playwright.sync_api import sync_playwright
H=type('H',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda *a:0,'extensions_map':{**http.server.SimpleHTTPRequestHandler.extensions_map,'.js':'text/javascript'}})
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=os.path.dirname(os.path.abspath(__file__))));threading.Thread(target=s.serve_forever,daemon=True).start()
loai,giay,fps,ra=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),sys.argv[4];o,h,cot=(sys.argv[5:]+['270','316','4'][len(sys.argv)-5:])[:3]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page();g.on('pageerror',lambda e:(print('LỖI',e.message,(e.stack or '')[:500],flush=True),os._exit(3)))
    g.goto(f'http://127.0.0.1:{s.server_port}/clip.html?loai={loai}&o={o}&h={h}&cot={cot}&N={os.environ.get("N","2")}');g.wait_for_function('window.xong',timeout=300000);print('lỗi',g.evaluate('window.loi'),flush=True)
    f=None;t0=time.time();n=round(giay*fps)
    for i in range(n):
        u=g.evaluate("t=>{window.khung(t);return document.querySelector('canvas').toDataURL('image/jpeg',.93)}",i/fps);d=base64.b64decode(u.split(',')[1])
        if f is None:f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r',str(fps),'-i','-','-vf','scale=trunc(iw/2)*2:trunc(ih/2)*2','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',ra],stdin=subprocess.PIPE)
        f.stdin.write(d)
        if i==2:print('giây/khung',round((time.time()-t0)/3,2),flush=True)
    f.stdin.close();f.wait();print(ra,n,'khung',round(time.time()-t0),'s');b.close()
