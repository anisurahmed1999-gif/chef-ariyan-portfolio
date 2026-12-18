# Builds the CV PDF from _tools/cv/cv.html. Run from the repository root: python3 _tools/cv/make_cv.py
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page()
        await pg.goto('file://' + __import__('os').path.abspath('_tools/cv/cv.html') + '');await pg.wait_for_timeout(300)
        ov=await pg.evaluate("[...document.querySelectorAll('.side,.main')].map(e=>[e.className,e.scrollHeight,e.clientHeight])")
        print(ov)
        await pg.pdf(path='Anisur-Rahman-Ariyan-CV.pdf',format='A4',print_background=True,prefer_css_page_size=True)
        await b.close()
asyncio.run(main())
# keep the old address working too:  cp Anisur-Rahman-Ariyan-CV.pdf cv.pdf
import shutil; shutil.copy('Anisur-Rahman-Ariyan-CV.pdf', 'cv.pdf')
