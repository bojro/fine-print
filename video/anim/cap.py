import subprocess,sys,time,datetime
from playwright.sync_api import sync_playwright
D=99.233;CF=30;N=int(D*CF)+1
dl=datetime.datetime.now().replace(hour=18,minute=30,second=0,microsecond=0).timestamp()
ff=subprocess.Popen(['/opt/homebrew/bin/ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate',str(CF),'-i','-','-i','track.wav','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-t',str(D),'-movflags','+faststart','out-light.mp4'],stdin=subprocess.PIPE)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1920,'height':1080})
    import os;pg.goto('file://'+os.path.abspath('index.html'))
    t0=time.time();last=None;done=0
    for i in range(N):
        now=time.time();avg=(now-t0)/max(done,1)
        slow=done>20 and now+avg*(N-i)>dl
        vslow=done>20 and now+avg*(N-i)/2>dl
        if last and ((slow and i%2==1) or (vslow and i%4!=0)): ff.stdin.write(last);continue
        pg.evaluate('seek(%f)'%(i/CF));last=pg.screenshot(type='jpeg',quality=88);done+=1;ff.stdin.write(last)
        if i%150==0:print(i,N,round(avg,3),flush=True)
    b.close()
ff.stdin.close();ff.wait();print('done',time.time()-t0)
