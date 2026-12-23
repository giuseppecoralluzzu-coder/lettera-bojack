#!/usr/bin/env python3
"""Genera un QR code statico (senza scadenza) in PNG ad alta risoluzione.

Installazione:  pip install "qrcode[pil]"
Uso:            python generate_qr.py https://giuseppecoralluzzu-coder.github.io/lettera-bojack/
Opzioni:        -o nome.png   file di uscita (predefinito: qr_lettera.png)

L'indirizzo è scritto direttamente nel disegno: nessun servizio intermedio,
quindi il codice funziona finché la pagina resta online a quell'indirizzo.
"""
import argparse
import sys
from urllib.parse import urlparse

try:
    import qrcode
    from qrcode.constants import ERROR_CORRECT_Q
except ImportError:
    sys.exit('Manca la libreria. Esegui:  pip install "qrcode[pil]"')


def main():
    p = argparse.ArgumentParser(description="QR code per la lettera di Bojack")
    p.add_argument("url", help="indirizzo finale, completo di https://")
    p.add_argument("-o", "--output", default="qr_lettera.png")
    a = p.parse_args()

    url = a.url.strip()
    parti = urlparse(url)
    if parti.scheme != "https" or not parti.netloc:
        sys.exit("L'indirizzo deve essere completo e iniziare con https://")

    # Correzione Q: resta leggibile anche con circa il 25% del codice rovinato.
    qr = qrcode.QRCode(error_correction=ERROR_CORRECT_Q, box_size=40, border=4)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white").get_image()
    img.save(a.output, dpi=(600, 600))
    print(f"Creato {a.output} ({img.width}x{img.height} px) -> {url}")
    print("Stampalo largo almeno 3 cm, lasciando il margine bianco attorno.")


if __name__ == "__main__":
    main()
