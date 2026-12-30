"""Run with python .github/tests/test_studio.py after installing playwright
and running python -m playwright install chromium. No network access needed
during the test. Set CHROMIUM_PATH to override the installed browser.
"""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright


def test_studio():
    source = Path(__file__).resolve().parents[2] / "index.html"
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            executable_path=os.getenv("CHROMIUM_PATH"),
            args=["--enable-unsafe-swiftshader"],
        )
        page = browser.new_page(viewport={"width": 1280, "height": 850})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(source.as_uri())
        page.click("#reset")
        page.click("#chatTab")
        page.fill("#prompt", "add 5 chre")
        page.press("#prompt", "Enter")
        page.wait_for_function("!job && groups.length === 5", timeout=20000)
        page.click("#undo")
        assert page.evaluate("s.o.length === 0")
        page.click("#redo")
        assert page.evaluate("s.o.length === 5")
        # Round-trip an actual standalone export through the local picker.
        saved = page.evaluate("s")
        with page.expect_download() as download:
            page.click("#save")
        file = {"name": "Room.HTML", "mimeType": "text/html",
                "buffer": download.value.path().read_bytes()}
        page.click("#reset")
        with page.expect_file_chooser() as picker:
            page.click("#openHtml")
        picker.value.set_files(file)
        page.wait_for_function("groups.length === 5")
        assert page.evaluate("s") == saved
        page.click("#undo")
        assert page.evaluate("s.o.length === 0")
        page.click("#redo")
        assert page.evaluate("s") == saved

        # Invalid data must neither run file scripts nor replace the room.
        page.set_input_files("#htmlFile", {**file, "buffer": (
            b'<script>window.didRun=true</script>'
            b'<script id="data" type="application/json">{"o":[]}</script>'
        )})
        page.wait_for_function("document.querySelector('#htmlNotice')?.textContent.includes('Invalid')")
        assert not page.evaluate("window.didRun")
        assert page.evaluate("s") == saved
        page.set_input_files("#htmlFile", {**file, "buffer": (
            b'<canvas></canvas><script>document.title="Viewer"</script>'
        )})
        page.click("#previewHtml")
        preview = page.frame_locator("#htmlViewer iframe")
        preview.locator("canvas").wait_for()
        assert preview.locator("title").text_content() == "Viewer"
        page.click("#closeViewer")
        assert page.evaluate("s") == saved
        # Place a stack from the Reju2 catalog and move it as one unit.
        page.click("#reset")
        page.click("#plan")
        page.click("#editTab")
        assert page.locator("#palette button:visible").count() == 24
        page.select_option("#librarySource", "reju")
        assert page.locator("#palette button:visible").count() == 9
        page.fill("#librarySearch", "KIT")
        assert page.locator("#palette button:visible").all_text_contents() == ["Test kit"]
        page.fill("#librarySearch", "")
        for kind in ["Round station", "Power hub", "Yellow station"]:
            page.click(f'#palette button[title="{kind}"]')
            page.click("#sceneCanvas")
        assert page.evaluate("s.o.map(o=>o.y)") == [0, .76, .92]
        page.select_option("#pick", "0")
        page.click("#turn")
        assert page.evaluate("s.o.every(o=>o.a===90)")
        page.fill("#fx", "3")
        page.press("#fx", "Enter")
        assert page.evaluate("s.o.every(o=>Math.abs(o.x-3)<.02)")
        page.click("#del")
        assert page.evaluate("s.o.map(o=>o.y)") == [0, .16]
        page.select_option("#librarySource", "all")

        # Layer filters are reversible and the original room survives a save.
        def choose_layer(number):
            page.click("#layoutToggle")
            page.click(f'[data-layer="{number}"]')
            assert page.evaluate("activeLayer") == str(number)

        page.click("#reset")
        page.click("#plan")
        choose_layer(0)
        page.click("#editSize")
        page.fill("#fW", "9")
        page.press("#fW", "Enter")
        assert page.inner_text("#addedArea") == "+6 m²"
        for layer, kind in [(2, "Low voltage"), (2, "High voltage"), (3, "Sink")]:
            choose_layer(layer)
            page.click(f'[data-place="{kind}"]')
            page.locator("#sceneCanvas").click()
            assert page.evaluate("s.o.at(-1).k") == kind
        choose_layer(4)
        assert page.evaluate("groups.every(g => !g.visible)")
        choose_layer(1)
        choose_layer(5)
        assert page.evaluate("visibleRoom().W === 8 && groups.length === 0")
        with page.expect_download() as download:
            page.click("#save")
        page.click("#demo")
        page.set_input_files("#htmlFile", {**file, "buffer": download.value.path().read_bytes()})
        page.wait_for_function("s.W === 9 && s.original.W === 8 && groups.length === 3")
        choose_layer(2)
        assert page.evaluate("groups.filter(g => g.visible).length === 2")
        choose_layer("all")
        assert page.evaluate("groups.every(g => g.visible)")
        # The research plan counts inventory groups separately from placements.
        page.click("#layoutToggle")
        page.click("#projectPlan")
        assert page.locator("#schedule button").count() == 35
        assert page.evaluate("""s.o.filter(o=>o.row && o.k!=='Fridge').every(o=>
            s.o.some(t=>t.k==='Workbench' && Math.abs(o.y-t.y-t.h)<.001 &&
                Math.abs(o.x-t.x)+span(o)[0]/2<=span(t)[0]/2+.001 &&
                Math.abs(o.z-t.z)+span(o)[1]/2<=span(t)[1]/2+.001))""")
        page.fill("#findItem", "centrifuge")
        page.click("#schedule button")
        assert page.evaluate("s.o[sel].form === 'centr'")
        for key, expected in [("2", 12), ("3", 4), ("6", 10), ("5", 28)]:
            page.select_option("#sheetChoice", key)
            assert page.locator("#schedule button").count() == expected
        page.click("#undo")
        assert page.evaluate("s.o.length === 3 && !s.project")
        # New photo-based classroom must not replace the earlier labs.
        page.click("#editTab")
        page.click("#openTraining")
        assert page.evaluate("s.training && s.o.length === 49 && groups.length === 49")
        assert page.evaluate("s.o.filter(o=>o.v==='trainingChair').length === 30")
        assert page.evaluate("s.o.filter(o=>o.v==='trainingBench').length === 6")
        assert page.evaluate("!document.querySelector('#hint').hidden") is False
        page.click("#tourButton")
        assert "1 / 6" in page.inner_text("#angleName")
        page.click("#nextAngle")
        assert "2 / 6" in page.inner_text("#angleName")
        page.click("#closeTour")
        page.click("#open104")
        assert page.evaluate("s.lab104 && !s.training")
        page.click("#openSurvey")
        assert page.evaluate("s.materials && !s.training")
        page.click("#openTraining")
        assert page.evaluate("s.training")
        page.click("#reset")
        # Exercise the real parser and placement engine without rendering
        # hundreds of intermediate frames. Include bounds checks on every step.
        report = page.evaluate(CASES)
        browser.close()
        assert not errors, errors
        assert not report["failures"], report["failures"]
        print(report["count"], "command checks and UI smoke test passed")


CASES = r"""()=>{let failures=[],count=0,render=draw; draw=()=>{};$('botMotion').checked=false;
 let test=(q,verify)=>{let old=JSON.stringify(s);run(q);let msg=$('log').lastElementChild.innerText;count++;if(!(verify?verify(old,msg):!msg.startsWith('No changes')))failures.push([q,msg]);if(s.o.some(o=>{let [w,d]=span(o);return ![o.x,o.z,o.h,o.y,o.w,o.d,o.a].every(Number.isFinite)||o.x<w/2-.001||o.z<d/2-.001||o.x+w/2>s.W+.001||o.z+d/2>s.D+.001||o.y<0||o.y+o.h>s.H+.001}))failures.push(['bounds',q]);};
 let unchanged=(old)=>JSON.stringify(s)===old;
 test('clear it');for(let e of document.querySelectorAll('[data-cmd]'))test(e.dataset.cmd);
 for(let n of [1,2,3,6,8,10,16,20])test('create computer lab for '+n+' students',()=>s.o.length===3*n);
 test('clear it');
 test('add 2 benches');
 test('add computer');let x=s.o[2].x;
 test('rotate bench 1 by 180 degrees',()=>s.o[2].a===180&&Math.abs(s.o[2].x+x-2*s.o[0].x)<.001);
 test('rotate bench 1 by 270 degrees',()=>s.o[2].a===90);
 test('remove bench 1',()=>s.o[1].y===0);
 test('undo',()=>s.o.length===3&&s.o[2].y===.9);
 test('redo',()=>s.o.length===2);
 test('clear it');
 test('add a chair');
 test('move it left 20 centimeters',()=>Math.abs(s.o[0].x-3.8)<.001);
 test('move it right 100 mm',()=>Math.abs(s.o[0].x-3.9)<.001);
 test('move it back 1 foot',()=>Math.abs(s.o[0].z-2.6952)<.001);
 test('move chair 1 to 2, 3',()=>s.o[0].x===2&&s.o[0].z===3);
 for(let q of ['how many chairs?','where is my chair?','add -1 chair','add 1.5 chairs','add 0 chairs','add 21 chairs','remove chair 100','add chair then remove moon','do not remove chairs','add 5 doors','set width to 31','rotate it by 15','resize chair 1 to 0 x 8 m','move chairs left','can I add a chair?','paint chair red','add 2.2 more','no chairs','add 1 chair without a desk'])test(q,unchanged);
 test('resize chair 1 to 2 x .5 m',()=>s.o[0].d===.5);
 test('clear it');
 test('add 2 doors',()=>s.doors.length===2);
 test('remove wall',unchanged);
 test('remove all walls',()=>!s.sides.length&&!s.doors.length);
 test('add 2 chairs and 3 chairs',()=>s.o.length===5);
 test('add 1 desk and then add a computer',()=>s.o.length===7);
 test('undo');
 test('add chair',()=>!future.length);
 test('redo',unchanged);
 for(let k of allKinds){test('clear it');if(devices.includes(k))test('add bench');
 test('add '+k,()=>s.o.at(-1)?.k===k)}
 test('clear it');
 test('build a lab 8 m wide, 10 m long and 3 m high with a front door',()=>s.W===8&&s.D===10&&s.H===3&&s.doors.includes('front'));
 test('set length to 30 ft and height to 10 ft',()=>s.D===9.14&&s.H===3.05);
 test('add a 4 m partition',()=>s.o.at(-1).w===4);
 test('add 2 benches on the right',()=>s.o.length===3);
 test('clear it');
 test('build a lab 30 x 30 x 8');for(let i=1;i<=5;i++)test('add 20 chairs',()=>s.o.length===i*20);
 test('add chair',unchanged);
 draw=render;return {count,failures}}"""

if __name__ == "__main__":
    test_studio()
