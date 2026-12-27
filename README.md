<picture>
<source media="(prefers-color-scheme: dark)" srcset="img/testata-dark-it.svg">
<img src="img/testata-light-it.svg" width="100%" alt="Diego Montanari. Penso in grande, dai libri ai progetti.">
</picture>

<p align="center"><a href="https://diegomontanari.com/blog/">Blog</a> · <a href="https://diegomontanari.com/progetti/">Progetti</a> · <a href="https://diegomontanari.com/chi-sono/">Chi sono</a> · <a href="https://www.linkedin.com/in/diego-montanari-b71772294/">LinkedIn</a> · <a href="https://www.youtube.com/@diego.montanari">YouTube</a> · <a href="README.en.md">English</a></p>

Studio informatica alla [42 Roma](https://diegomontanari.com/2025/03/13/ho-vinto-un-posto-nel-miglior-corso-di-programmazione-al-mondo-scuola-42/), una scuola di programmazione senza professori, e scrivo di quello che imparo su [diegomontanari.com](https://diegomontanari.com/).

Le barre in alto sono 40 numeri che **il mio push_swap** ordina in 166 mosse. Anche i frattali e il nodo colorato, più sotto, li hanno disegnati i miei programmi.

[Fondamenti](#fondamenti) · [Algoritmi](#algoritmi) · [Gioca](#gioca) · [Sistemi](#sistemi)

## Fondamenti

| Progetto | Cosa fa |
|---|---|
| [**libft**](https://github.com/diegomontanari/42-libft) | Le funzioni di base del C riscritte una per una, da riusare in tutti i progetti dopo. |
| [**ft_printf**](https://github.com/diegomontanari/42-ft_printf) | <code>printf</code> rifatta da zero. |
| [**get_next_line**](https://github.com/diegomontanari/42-get_next_line) | Legge un file una riga alla volta, qualunque sia la grandezza del buffer. |

## Algoritmi

<table><tr>
<td width="50%" valign="top">
<a href="https://github.com/diegomontanari/42-Push_swap"><img src="img/push_swap.webp" width="100%" alt="push_swap ordina cento numeri"></a>
<br><b>push_swap</b><br>
Ordina una pila di numeri usandone solo un'altra e undici mosse possibili, cercando di farne il meno possibile.<br>
<a href="https://github.com/diegomontanari/42-Push_swap">Codice</a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/diegomontanari/42-fractol"><img src="img/fractol.webp" width="100%" alt="Un frattale di Julia disegnato da fract-ol"></a>
<br><b>fract-ol</b><br>
Una formula breve, ripetuta per ogni pixel finché non esplode.<br>
<a href="https://github.com/diegomontanari/42-fractol">Codice</a> · <a href="https://diegomontanari.com/2026/08/01/viaggio-nellipnotico-mondo-dei-frattali-fract-ol-scuola-42/">Articolo</a>
</td>
</tr></table>

<details>
<summary><b>Entra nel frattale: clicca per avvicinarti</b></summary>
<br>
<img src="img/mandelbrot-1.webp" width="100%" alt="Mandelbrot 1/4">
<details>
<summary><b>Più vicino</b></summary>
<br>
<img src="img/mandelbrot-2.webp" width="100%" alt="Mandelbrot 2/4">
<details>
<summary><b>Ancora più vicino</b></summary>
<br>
<img src="img/mandelbrot-3.webp" width="100%" alt="Mandelbrot 3/4">
<details>
<summary><b>Fino in fondo</b></summary>
<br>
<img src="img/mandelbrot-4.webp" width="100%" alt="Mandelbrot 4/4">

Potresti andare avanti: più ti avvicini, più trovi altro.
</details>
</details>
</details>
</details>

## Gioca

Metti in ordine quattro numeri con le mosse di push_swap: **1, 2, 3, 4 nella pila A, con l'1 in cima**. Si gioca cliccando, e questa partenza si risolve in 5 mosse.

<p align="center"><a href="gioca/2143-.md"><img src="gioca/img/2143-.svg" width="480" alt="Quattro numeri da ordinare"></a><br><br><a href="gioca/2143-.md"><b>Fai la prima mossa →</b></a></p>

## Sistemi

<a href="https://github.com/diegomontanari/42-miniRT"><img src="img/minirt.webp" width="100%" alt="Un nodo colorato disegnato da miniRT"></a>

**miniRT**<br>Un ray tracer in C. Legge un file che descrive una scena e la disegna calcolando la luce, un pixel alla volta. <b>In corso.</b><br><a href="https://github.com/diegomontanari/42-miniRT">Codice</a>

<table><tr>
<td width="50%" valign="top">
<a href="https://github.com/diegomontanari/42-minishell"><img src="img/minishell.svg" width="100%" alt="Una sessione di minishell"></a>
<br><b>minishell</b><br>
Un terminale scritto da zero in C, in coppia con pscarcin. Quella qui sopra è una sessione vera.<br>
<a href="https://github.com/diegomontanari/42-minishell">Codice</a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/diegomontanari/42-philosophers"><img src="img/philosophers-it.svg" width="100%" alt="I turni dei cinque filosofi"></a>
<br><b>philosophers</b><br>
Cinque filosofi, cinque forchette, e per mangiare ne servono due. Thread e mutex decidono i turni, così nessuno muore di fame.<br>
<a href="https://github.com/diegomontanari/42-philosophers">Codice</a> · <a href="https://diegomontanari.com/2026/03/21/il-problema-dei-filosofi-a-cena-una-sfida-di-programmazione-concorrente/">Articolo</a>
</td>
</tr><tr>
<td width="50%" valign="top">
<a href="https://github.com/diegomontanari/42-minitalk"><img src="img/minitalk.svg" width="100%" alt="La parola Diego inviata un bit alla volta"></a>
<br><b>minitalk</b><br>
Due programmi che si parlano con due soli segnali, uno per l'1 e uno per lo 0. Ogni lettera viaggia un bit alla volta.<br>
<a href="https://github.com/diegomontanari/42-minitalk">Codice</a> · <a href="https://diegomontanari.com/2025/09/28/segnali-unix-il-cuore-della-comunicazione-tra-processi-minitalk-42/">Articolo</a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/diegomontanari/42-NetPractice"><img src="img/netpractice.webp" width="100%" alt="Una rete di NetPractice"></a>
<br><b>NetPractice</b><br>
Dieci reti che non funzionano, da riparare scegliendo gli indirizzi IP giusti.<br>
<a href="https://github.com/diegomontanari/42-NetPractice">Soluzioni</a> · <a href="https://diegomontanari.com/2026/09/06/sai-davvero-come-funziona-internet-net-practice-42/">Articolo</a>
</td>
</tr></table>

| Progetto | Cosa fa |
|---|---|
| [**CPP Module**](https://github.com/diegomontanari/42-CPP) | I primi cinque moduli di C++, dalle classi alle interfacce, passando per ereditarietà e polimorfismo. |
| [**Born2beRoot**](https://github.com/diegomontanari/42-Born2beRoot) | Una macchina Linux configurata da zero, con la guida che ho scritto per farlo. |
