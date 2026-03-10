import os
import re

new_widget = """    <!-- ========================================== -->
    <!-- WIDGET LLAMADA DE URGENCIA 24HS            -->
    <!-- ========================================== -->

    <a href="tel:+542217000000" id="wa-toggle"
        class="fixed bottom-6 right-6 w-14 h-14 bg-[#A68942] rounded-full flex items-center justify-center shadow-[0_4px_20px_rgba(166,137,66,0.3)] z-50 hover:scale-110 transition-transform duration-300 wa-pulse">
        <!-- Ícono de Teléfono en Negro -->
        <svg class="w-6 h-6 text-[#0F0F12]" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 5a2 2 0 012-2h3.28a1 1 0 01.948.684l1.498 4.493a1 1 0 01-.502 1.21l-2.257 1.13a11.042 11.042 0 005.516 5.516l1.13-2.257a1 1 0 011.21-.502l4.493 1.498a1 1 0 01.684.949V19a2 2 0 01-2 2h-1C9.716 21 3 14.284 3 6V5z"></path>
        </svg>
        <span class="wa-mobile-label hidden text-[#0F0F12] font-bold text-sm uppercase tracking-widest font-sans-inter">Línea de urgencia 24hs</span>
    </a>"""

html_files = [f for f in os.listdir('.') if f.endswith('.html')]

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Regex to capture the entire block from the WhatsApp widget comment to the end of the script before </body>
    pattern = re.compile(r'<!-- ========================================== -->\s*<!-- WIDGET WHATSAPP GDP[^<]*<!-- ========================================== -->(.*?)</script>', re.DOTALL)
    
    if pattern.search(content):
        # The block consists of the Widget, the Box and the Script.
        new_content = pattern.sub(new_widget, content)
        with open(file, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Replaced widget in {file}")
    else:
        print(f"Widget not found in {file} or already replaced.")
