"""Atualiza o acervo estático a partir de data/acervo-musical.json. Sem dependências."""
import json
from datetime import date
from pathlib import Path
from html import escape
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / 'data/acervo-musical.json').read_text())
def e(value): return escape(str(value), quote=True)
def validar_url(url):
    parsed = urlsplit(url)
    if parsed.scheme != 'https' or not parsed.hostname or parsed.username or parsed.password:
        raise ValueError('Link de plataforma deve usar HTTPS e não conter credenciais')
    return e(url)

cards = []
for i, song in enumerate(data['faixas'], 1):
    titulo, ident, status = e(song['titulo']), e(song['id']), song['status']
    for url in song['plataformas'].values():
        validar_url(url)
    if song['capa']:
        capa = e(song['capa'])
        promo = song.get('arte_promocional')
        if promo:
            art = f'<img class="rl-art" src="{capa}" width="{int(promo["largura"])}" height="{int(promo["altura"])}" alt="Arte promocional de {titulo}" loading="lazy" decoding="async" style="{e(promo["estilo"])}">'
        else:
            art = f'<img class="rl-art" src="{capa}" alt="Capa de {titulo}" loading="lazy" width="300" height="300">'
    else:
        art = '<div class="rl-art" aria-hidden="true"><div class="rl-disc">RL</div></div>'
    style = f'<p class="rl-credit">{e(song["estilo"])}</p>' if song['estilo'] else ''
    content = '<p></p>'
    if status == 'disponivel':
        label = 'Disponível nas plataformas digitais'
        content = f'<p><a class="rl-link" href="#{e(song["destaque"])}">Ver lançamento ↑</a></p>'
    elif status == 'em-breve':
        label = 'Lançamento em ' + date.fromisoformat(song['lancamento']).strftime('%d/%m/%Y')
        if song.get('previa'):
            previa = song['previa']
            content = f'<p>Ouça uma prévia de {int(previa["segundos"])} segundos:</p><audio controls preload="none" style="width:100%;max-width:100%" aria-label="Prévia de {titulo}"><source src="{e(previa["arquivo"])}" type="audio/mpeg"></audio>'
        else:
            content = ''
        if song.get('presave'):
            content += f'<p><a class="rl-button" href="{validar_url(song["presave"])}" target="_blank" rel="noopener noreferrer">Faça o pré-save ↗</a></p>'
    else:
        label = 'Disponibilidade em preparação'
    cards.append(f'<article class="rl-card" id="{ident}" data-titulo="{titulo}" data-status="{e(status)}">{art}<span class="rl-kicker">{i:02d} / Acervo autoral</span><h3>{titulo}</h3><p class="rl-credit">Letra e melodia: {e(song["autor"])}</p>{style}<span class="rl-status">{label}</span>{content}<a class="rl-credit" href="#{ident}" aria-label="Link direto para {titulo}">Link desta faixa</a></article>')
template = (ROOT / 'scripts/templates/acervo.html.in').read_text()
(ROOT / 'ronaldo-lavestein/index.html').write_text(template.replace('<!-- CATALOGO -->', '\n'.join(cards)).replace('<!-- TOTAL -->', str(len(cards))))
