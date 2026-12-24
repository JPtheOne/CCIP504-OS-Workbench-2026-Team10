"""Local-only browser check; not required by the deployment workflow."""
from pathlib import Path
import json
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
qa=ROOT/'qa';qa.mkdir(exist_ok=True)
with sync_playwright() as p:
 browser=p.chromium.launch(headless=True,args=['--no-sandbox'])
 page=browser.new_page(viewport={'width':1440,'height':1000})
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto((ROOT/'site/index.html').as_uri())
 assert page.title().startswith('OS Workbench')
 assert page.locator('#tools').is_visible()
 page.locator('#search').fill('T15')
 assert page.locator('#results a').all_text_contents()==['T15']
 page.locator('#results a').click();assert page.url.endswith('#T15')
 page.locator('#search').fill('E26');assert 'E26' in page.locator('#results').inner_text()
 page.locator('#search').fill('this-does-not-exist');assert page.locator('#results').inner_text()=='No matching test'
 page.locator('#search').fill('')
 page.locator('#edit').click();assert page.locator('h1').get_attribute('contenteditable')=='plaintext-only'
 page.locator('#edit').click();assert page.locator('h1').get_attribute('contenteditable') is None
 with page.expect_download() as info:page.locator('#save').click()
 file=qa/'downloaded-index.html';info.value.save_as(file)
 saved=file.read_text();assert 'T25' in saved and 'contenteditable=' not in saved
 page.goto((ROOT/'site/index.html').as_uri())
 page.screenshot(path=str(qa/'desktop.png'),full_page=True)
 for width in [390,768,1440]:
  page.set_viewport_size({'width':width,'height':900})
  overflow=page.evaluate('document.documentElement.scrollWidth > window.innerWidth')
  assert not overflow, f'Horizontal overflow at {width}'
  assert page.locator('#T25').count()==1
  if width==390:page.screenshot(path=str(qa/'mobile.png'),full_page=True)
 page.emulate_media(media='print');assert page.locator('#print').is_hidden()
 page.pdf(path=str(qa/'print-guide.pdf'),format='A4',print_background=True)
 assert not errors,errors
 browser.close()
 print(json.dumps({'status':'passed','checks':['desktop render','mobile 390px','tablet 768px','desktop 1440px','T15 search and anchor','E26 search','empty search result','local edit toggle','HTML export','print view'],'javascript_errors':errors}))
