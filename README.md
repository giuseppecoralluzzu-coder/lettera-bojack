# La lettera di Bojack

- `index.html`: tutta la pagina. I testi da cambiare sono segnati con ✏️; nomi dei cavalli, foto, canzoni, durate e quantità di neve sono in `CONFIG`. Le canzoni sono anteprime ufficiali caricate da Deezer: nel repository non ci sono file audio.
- `assets/faccia1.png`: Giuseppe (cavallo nero). `assets/faccia2.png`: Alessandra (Bojack).
- `generate_qr.py`: crea il QR code dall'indirizzo finale.

## Pubblicare su GitHub Pages
1. Crea un repository **pubblico**, per esempio `lettera-bojack`.
2. *Add file → Upload files*: trascina `index.html` e la cartella `assets`, poi *Commit changes*.
3. *Settings → Pages → Deploy from a branch*, scegli `main` e `/ (root)`, poi *Save*.
4. Dopo qualche minuto la pagina è su `https://giuseppecoralluzzu-coder.github.io/lettera-bojack/`.

## Creare il QR
    pip install "qrcode[pil]"
    python generate_qr.py https://giuseppecoralluzzu-coder.github.io/lettera-bojack/

Font incorporati: Londrina Solid, Patrick Hand e Rye (SIL Open Font License).
