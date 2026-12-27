<picture>
<source media="(prefers-color-scheme: dark)" srcset="img/testata-dark-en.svg">
<img src="img/testata-light-en.svg" width="100%" alt="Diego Montanari. I think big, from books to projects.">
</picture>

<p align="center"><a href="https://diegomontanari.com/blog/">Blog</a> · <a href="https://diegomontanari.com/progetti/">Projects</a> · <a href="https://diegomontanari.com/chi-sono/">About me</a> · <a href="https://www.linkedin.com/in/diego-montanari-b71772294/">LinkedIn</a> · <a href="https://www.youtube.com/@diego.montanari">YouTube</a> · <a href="README.md">Italiano</a></p>

I study computer science at [42 Roma](https://diegomontanari.com/2025/03/13/ho-vinto-un-posto-nel-miglior-corso-di-programmazione-al-mondo-scuola-42/), a programming school with no teachers, and I write about what I learn on [diegomontanari.com](https://diegomontanari.com/) (in Italian).

The bars at the top are 40 numbers that **my push_swap** sorts in 166 moves. The fractals and the coloured knot further down were drawn by my programs too.

[Foundations](#foundations) · [Algorithms](#algorithms) · [Play](#play) · [Systems](#systems)

## Foundations

| Project | What it does |
|---|---|
| [**libft**](https://github.com/diegomontanari/42-libft) | The basic C functions rewritten one by one, reused in every project after it. |
| [**ft_printf**](https://github.com/diegomontanari/42-ft_printf) | <code>printf</code> rebuilt from scratch. |
| [**get_next_line**](https://github.com/diegomontanari/42-get_next_line) | Reads a file one line at a time, whatever the buffer size. |

## Algorithms

<table><tr>
<td width="50%" valign="top">
<a href="https://github.com/diegomontanari/42-Push_swap"><img src="img/push_swap.webp" width="100%" alt="push_swap sorting a hundred numbers"></a>
<br><b>push_swap</b><br>
Sorts a stack of numbers using only a second stack and eleven possible moves, in as few moves as it can.<br>
<a href="https://github.com/diegomontanari/42-Push_swap">Code</a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/diegomontanari/42-fractol"><img src="img/fractol.webp" width="100%" alt="A Julia fractal drawn by fract-ol"></a>
<br><b>fract-ol</b><br>
A short formula, repeated for every pixel until it blows up.<br>
<a href="https://github.com/diegomontanari/42-fractol">Code</a> · <a href="https://diegomontanari.com/2026/08/01/viaggio-nellipnotico-mondo-dei-frattali-fract-ol-scuola-42/">Article</a>
</td>
</tr></table>

<details>
<summary><b>Step into the fractal: click to zoom in</b></summary>
<br>
<img src="img/mandelbrot-1.webp" width="100%" alt="Mandelbrot 1/4">
<details>
<summary><b>Closer</b></summary>
<br>
<img src="img/mandelbrot-2.webp" width="100%" alt="Mandelbrot 2/4">
<details>
<summary><b>Even closer</b></summary>
<br>
<img src="img/mandelbrot-3.webp" width="100%" alt="Mandelbrot 3/4">
<details>
<summary><b>All the way in</b></summary>
<br>
<img src="img/mandelbrot-4.webp" width="100%" alt="Mandelbrot 4/4">

You could keep going: the closer you get, the more you find.
</details>
</details>
</details>
</details>

## Play

Sort four numbers with push_swap moves: **1, 2, 3, 4 in stack A, with 1 on top**. You play by clicking, and this start can be solved in 5 moves.

<p align="center"><a href="gioca/2143-.md"><img src="gioca/img/2143-.svg" width="480" alt="Four numbers to sort"></a><br><br><a href="gioca/2143-.md"><b>Make the first move →</b></a></p>

## Systems

<a href="https://github.com/diegomontanari/42-miniRT"><img src="img/minirt.webp" width="100%" alt="A coloured knot drawn by miniRT"></a>

**miniRT**<br>A ray tracer in C. It reads a file describing a scene and draws it by computing light, one pixel at a time. <b>In progress.</b><br><a href="https://github.com/diegomontanari/42-miniRT">Code</a>

<table><tr>
<td width="50%" valign="top">
<a href="https://github.com/diegomontanari/42-minishell"><img src="img/minishell.svg" width="100%" alt="A minishell session"></a>
<br><b>minishell</b><br>
A shell written from scratch in C, together with pscarcin. The session above is a real one.<br>
<a href="https://github.com/diegomontanari/42-minishell">Code</a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/diegomontanari/42-philosophers"><img src="img/philosophers-en.svg" width="100%" alt="The turns of the five philosophers"></a>
<br><b>philosophers</b><br>
Five philosophers, five forks, and eating takes two. Threads and mutexes decide the turns so that nobody starves.<br>
<a href="https://github.com/diegomontanari/42-philosophers">Code</a> · <a href="https://diegomontanari.com/2026/03/21/il-problema-dei-filosofi-a-cena-una-sfida-di-programmazione-concorrente/">Article</a>
</td>
</tr><tr>
<td width="50%" valign="top">
<a href="https://github.com/diegomontanari/42-minitalk"><img src="img/minitalk.svg" width="100%" alt="The word Diego sent one bit at a time"></a>
<br><b>minitalk</b><br>
Two programs talking through just two signals, one for 1 and one for 0. Each letter travels one bit at a time.<br>
<a href="https://github.com/diegomontanari/42-minitalk">Code</a> · <a href="https://diegomontanari.com/2025/09/28/segnali-unix-il-cuore-della-comunicazione-tra-processi-minitalk-42/">Article</a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/diegomontanari/42-NetPractice"><img src="img/netpractice.webp" width="100%" alt="A NetPractice network"></a>
<br><b>NetPractice</b><br>
Ten broken networks to fix by choosing the right IP addresses.<br>
<a href="https://github.com/diegomontanari/42-NetPractice">Solutions</a> · <a href="https://diegomontanari.com/2026/09/06/sai-davvero-come-funziona-internet-net-practice-42/">Article</a>
</td>
</tr></table>

| Project | What it does |
|---|---|
| [**CPP Module**](https://github.com/diegomontanari/42-CPP) | The first five C++ modules, from classes to interfaces, through inheritance and polymorphism. |
| [**Born2beRoot**](https://github.com/diegomontanari/42-Born2beRoot) | A Linux machine set up from scratch, with the guide I wrote along the way. |
