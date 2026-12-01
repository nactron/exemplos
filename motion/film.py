import asyncio,sys,subprocess,os
from playwright.async_api import async_playwright
async def main(mode):
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.goto("file://"+os.path.abspath(os.path.join(os.path.dirname(__file__),"reel.html")))
        await pg.wait_for_timeout(800)
        if mode=='test':
            for t in [1.5,3.5,6.8,8.9,11.9,13.8,16.9]:
                await pg.evaluate(f"render({t})")
                await pg.screenshot(path=f"t_{t}.jpg",type="jpeg",quality=80)
        else:
            dur=19.2; n=int(dur*30)
            ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart','tmp_reel.mp4'],stdin=subprocess.PIPE)
            for i in range(n):
                await pg.evaluate(f"render({i/30})")
                ff.stdin.write(await pg.screenshot(type="jpeg",quality=92))
            ff.stdin.close(); ff.wait(); print('rc',ff.returncode)
        await b.close()
asyncio.run(main(sys.argv[1]))
