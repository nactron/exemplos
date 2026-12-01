# Motion – Reels "Comente SITE"

Reels vertical 1080x1920, 19s, 30fps (estilo azul #1f3fe0 / branco, fonte Inter).

- `reel.html` – animação inteira (função `render(t)` desenha o quadro no tempo t)
- `film.py` – grava o vídeo: `python3 film.py full` (gera `tmp_reel.mp4`) ou `python3 film.py test` (prints de teste)
- `sfx.py` – gera os efeitos sonoros (`sfx.wav`): whoosh, pop, teclado, erro, ding, clique
- `site_c.jpg` – print do site da barbearia de exemplo (rola dentro do celular)
- `av.jpg` – foto do perfil @wesley0a10k
- `reels_site_comente_sfx.mp4` – vídeo final aprovado

Juntar vídeo + som:
`ffmpeg -i tmp_reel.mp4 -i sfx.wav -map 0:v -map 1:a -c:v copy -c:a aac -shortest final.mp4`
