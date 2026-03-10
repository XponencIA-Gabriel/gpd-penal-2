import os
import re

new_widget = """    <!-- ========================================== -->
    <!-- WIDGET LLAMADA DE URGENCIA 24HS            -->
    <!-- ========================================== -->

    <a href="https://wa.me/5492217000000" id="wa-toggle" title="Llamada de urgencia por WhatsApp"
        class="fixed bottom-6 right-6 lg:bottom-10 lg:right-10 bg-[#A68942] rounded-sm flex items-center justify-center py-3 px-6 lg:py-4 lg:px-8 shadow-2xl z-50 hover:bg-white transition-all duration-300 border border-[#A68942]/50 gap-3 group">
        <!-- Ícono de WhatsApp en Negro -->
        <svg class="w-5 h-5 lg:w-6 lg:h-6 text-[#0F0F12]" fill="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
            <path d="M12.01 2.005c-5.46 0-9.89 4.43-9.89 9.89 0 1.74.46 3.42 1.32 4.93L2 21.925l5.24-1.4c1.46.79 3.1 1.21 4.77 1.21 5.46 0 9.89-4.43 9.89-9.89 0-5.46-4.43-9.89-9.89-9.89zm5.73 14.16c-.24.68-1.38 1.25-1.95 1.34-.52.08-1.18.15-3.53-.82-2.83-1.17-4.66-4.11-4.8-4.3-.14-.19-1.15-1.53-1.15-2.92 0-1.39.72-2.07.98-2.36.26-.29.56-.36.75-.36.19 0 .38 0 .54.01.17.01.4-.06.63.5.24.58.82 2 .89 2.14.07.14.12.31.02.5-.1.19-.15.31-.3.48-.15.17-.31.36-.45.5-.15.15-.31.31-.13.62.18.31.8 1.32 1.72 2.14 1.19 1.06 2.18 1.39 2.49 1.54.31.15.5.12.68-.06.18-.18.79-.92.99-1.24.2-.31.4-.26.68-.15.28.11 1.78.84 2.08.99.3.15.5.23.58.36.08.13.08.76-.16 1.44z" />
        </svg>
        <span class="text-[#0F0F12] font-semibold text-[11px] lg:text-xs uppercase tracking-[0.2em] font-sans-inter mt-[2px]">Línea de urgencia 24hs</span>
    </a>"""

html_files = [f for f in os.listdir('.') if f.endswith('.html')]

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # We match the entire block starting from the comment for the WIDGET until the closing </a> tag
    pattern = re.compile(r'<!-- ========================================== -->\s*<!-- WIDGET LLAMADA DE URGENCIA 24HS\s*-->\s*<!-- ========================================== -->.*?</a>', re.DOTALL)
    
    if pattern.search(content):
        new_content = pattern.sub(new_widget, content)
        with open(file, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Replaced widget in {file}")
    else:
        print(f"Widget not found in {file} or already replaced.")
