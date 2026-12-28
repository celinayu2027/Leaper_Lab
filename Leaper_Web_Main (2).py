from pathlib import Path
from html import escape
from runpy import run_path
import webbrowser


# ==================================================
# 1. Locate the project folder
# ==================================================

folder = Path(__file__).resolve().parent


# ==================================================
# 2. Load external Python files
# ==================================================

def load_module(filename):

    path = folder / filename

    if path.is_file():
        return run_path(str(path))

    return {}


# ==================================================
# 3. Create dialog windows
# ==================================================

def make_dialog(name, title, text):

    return f"""
    <dialog id="{name}">

        <h2>{title}</h2>

        <p>{escape(text)}</p>

        <form method="dialog">
            <button>Close</button>
        </form>

    </dialog>
    """


# ==================================================
# 4. Build the webpage
# ==================================================

def build_page():
    # The original simulator also works when the optional studio file is absent.
    studio = load_module("Leaper_Web_ImageStudio.py")
    mode_tabs = studio_panel = ""
    if "build_image_studio" in studio:
        mode_tabs = _MODE_TABS
        page = studio["build_image_studio"]()
        studio_panel = _SWITCHER.replace("STUDIO", escape(page, quote=False))


    # Load content
    content = load_module(
        "Leaper_Web_Content.py"
    )

    # Load simulation
    simulation = load_module(
        "Leaper_Web_Simulation.py"
    )

    about = content.get(
        "about", "YOUR TEXT HERE"
    )

    math = content.get(
        "mathematics", "YOUR TEXT HERE"
    )

    help_text = content.get(
        "how_to_use", "YOUR TEXT HERE"
    )

    # Prepare simulation area
    if "build_simulation" in simulation:

        board = simulation["build_simulation"]()

    else:

        board = "<p>Simulation area</p>"


    # Create HTML webpage
    return f"""<!DOCTYPE html>

<html lang="en">

<head>

    <meta charset="UTF-8">

    <meta name="viewport"
          content="width=device-width, initial-scale=1">

    <title>Leaper Lab</title>


    <!-- Website Appearance -->

    <style>

        body {{

            background: #101827;
            color: white;

            font-family: Arial, sans-serif;
            font-size: 16px;
            line-height: 1.6;

            margin: 0 auto;
            max-width: 1400px;
            padding: 24px;

        }}


        header {{

            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;

            margin-bottom: 20px;
            padding-bottom: 15px;

            border-bottom: 1px solid #34465f;

        }}


        nav {{

            display: flex;
            align-items: center;
            flex-wrap: wrap;
            gap: 12px;

        }}


        h1 {{

            color: #67e3c3;
            font-size: 32px;
            margin: 0;

        }}


        h2 {{

            color: #67e3c3;

        }}


        button {{

            background: #23334a;
            color: white;

            border: 1px solid #476078;
            border-radius: 8px;

            padding: 10px 16px;

            font: inherit;
            cursor: pointer;

            transition: 0.2s;

        }}


        button:hover {{

            background: #315472;
            border-color: #67e3c3;

        }}


        main {{

            background: #172337;

            border: 1px solid #34465f;
            border-radius: 14px;

            padding: 20px;
            min-height: 65vh;

        }}


        dialog {{

            background: #172337;
            color: white;

            border: 1px solid #34465f;
            border-radius: 14px;

            padding: 30px;

            width: min(600px, 75vw);
            max-height: 75vh;

            overflow-y: auto;

        }}


        dialog p {{

            white-space: pre-wrap;
            overflow-wrap: anywhere;

        }}


        dialog::backdrop {{

            background: rgba(0, 0, 0, 0.65);

        }}


        footer {{

            text-align: center;
            color: #94a3b8;

            font-size: 14px;
            margin-top: 25px;

        }}


        a {{

            color: #67e3c3;
            text-decoration: none;

        }}


        a:hover {{

            text-decoration: underline;

        }}

    </style>

</head>


<body>

    <!-- Header -->

    <header>

        <h1>Leaper Lab</h1>
        {mode_tabs}


        <!-- Navigation Bar -->

        <nav>

            <button
                onclick="document.getElementById('about').showModal()">
                About
            </button>

            <button
                onclick="document.getElementById('math').showModal()">
                Mathematics
            </button>

            <button
                onclick="document.getElementById('help').showModal()">
                How to Use
            </button>

        </nav>

    </header>


    <!-- Dialog Windows -->

    {make_dialog("about", "About", about)}

    {make_dialog("math", "Mathematics", math)}

    {make_dialog("help", "How to Use", help_text)}


    <!-- Main Simulation Area -->

    <main>

        {board}

    </main>


    <!-- Footer -->

    <footer>

        Leaper Lab | Generalized Leaper Voronoi Diagram

    </footer>

{studio_panel}
</body>

</html>"""


# ==================================================
# 5. Generate and open the webpage
# ==================================================

def main():

    output = folder / "index.html"

    output.write_text(
        build_page(),
        encoding="utf-8"
    )

    print("=" * 50)

    print("Leaper Lab")

    print("Webpage generated successfully!")

    print(output)

    print("=" * 50)

    webbrowser.open(output.as_uri())


# ==================================================
# 6. Mode controls
# ==================================================

_MODE_TABS = """<div id="modeTabs" role="group" aria-label="Mode">
            <button id="modeSim" aria-pressed="true">Simulator</button>
            <button id="modeImage" aria-pressed="false">Image Studio</button>
        </div>"""

_SWITCHER = r'''<style>
#modeTabs{display:flex;gap:3px;padding:4px;background:#101a2a;border:1px solid #2b4057;border-radius:12px}
#modeTabs button{padding:8px 15px;border:0;background:transparent;color:#afc1da}
#modeTabs button[aria-pressed=true]{background:#67e3c3;color:#071a1b;font-weight:700}
#modeTabs button:hover{box-shadow:inset 0 0 0 1px #67e3c3}
body.image-view>main,body.image-view>footer{display:none}
#studioFrame{display:block;width:100%;height:calc(100dvh - 88px);min-height:520px;border:0}
#studioFrame[hidden]{display:none}
body.image-view>header>nav{display:none}
body.image-view>header{max-width:1140px;padding:14px 2%}
</style>
<iframe id="studioFrame" title="Leaper Lab Image Studio" allowfullscreen hidden></iframe>
<template id="studioMarkup"><textarea>STUDIO</textarea></template>
<script>
(()=>{
 const frame=document.getElementById('studioFrame'),sim=document.getElementById('modeSim'),art=document.getElementById('modeImage')
 function switchMode(image){
   if(image){pause();if(!frame.hasAttribute('srcdoc'))frame.srcdoc=document.getElementById('studioMarkup').content.querySelector('textarea').value}
   else {frame.contentWindow?.suspendStudio?.();requestAnimationFrame(draw)}
   frame.hidden=!image
   document.body.classList.toggle('image-view',image)
   sim.setAttribute('aria-pressed',String(!image));art.setAttribute('aria-pressed',String(image))
   if(image)frame.focus()
 }
 function openMode(image){
   switchMode(image)
   const hash=image?'#image-studio':'#simulator'
   if(location.hash!==hash)location.hash=hash
 }
 sim.onclick=()=>openMode(false)
 art.onclick=()=>openMode(true)
 window.addEventListener('hashchange',()=>{
   const image=location.hash==='#image-studio'
   if(image===frame.hidden)switchMode(image)
 })
 if(location.hash==='#image-studio')switchMode(true)
})()
</script>'''
if __name__ == "__main__":

    main()
