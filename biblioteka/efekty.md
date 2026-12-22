# Efekty CSS bez bibliotek

## Mechaniki gotowe w `baza/efekty.css` (2026-12-21)
Klasy dodajesz w sekcjach własnych projektu (`projekt/sekcje/`). Kolory i kształty z tokenów kierunku.

| Klasa / znacznik | Co robi | HTML |
|-|-|-|
| `*słowo*` w h1/h2 | drugi krój (`--f-akcent`, `--akc-styl`) | dane sekcji, `hn()` |
| `_słowo_` | ręcznie rysowane podkreślenie, rysuje się po wczytaniu | dane sekcji |
| `[[foto:nazwa]]` | małe zdjęcie w pigułce w zdaniu | dane sekcji |
| `.e-obrys` | napis obrysowany (tylko dekoracja, `aria-hidden`) | `<span class="e-obrys" aria-hidden="true">01</span>` |
| `.e-tlo-znak` + `data-znak` | ogromna litera lub cyfra w tle sekcji | `<section class="e-tlo-znak" data-znak="Ś">` |
| `.e-etykieta` | krótka etykieta nad nagłówkiem z kreską | `<p class="e-etykieta">Cennik</p><h2>…` |
| `.e-sekwencja` | dzieci wchodzą po kolei (hero) | kontener hero |
| `.e-odslon` | zdjęcie odsłania się maską przy przewijaniu | na `<picture>` |
| `.e-wjazd`, `.e-grupa` | wjazd z przezroczystością | element / kontener |
| `.e-slowa` | słowa rozjaśniają się przy przewijaniu | `<p class="e-slowa">` + `slowa()` |
| `.e-stos` | karty nakładają się przy przewijaniu (sticky) | lista kart |
| `.e-poziomo` › `.e-poziomo__tor` › `.e-poziomo__pas` | pionowe przewijanie przesuwa pas w bok; na telefonie zwykłe przewijanie palcem | `--poz-h` = wysokość sekcji |
| `.e-podglad` + `[data-foto]` | zdjęcie podąża za kursorem nad listą (main.js) | lista usług |
| `.e-magnes` | przycisk przyciągany do kursora (main.js) | na `.btn` |
| `.e-dryf` | dekoracja przesuwa się wolniej niż strona | `--dryf` |
| `.e-ziarno` | ziarno na sekcji lub zdjęciu (`--ziarno`) | kontener |
| `.e-siatka`, `.e-luk`, `.e-fala` | siatka pomiarowa, łuk, falista krawędź | kontener / zdjęcie |
| `.e-przelam` | element wchodzi na poprzednią sekcję (`--wjazd`) | pierwszy element sekcji |


Wszystkie pod `@media (prefers-reduced-motion: no-preference)` i `@supports (animation-timeline: view())`, treść widoczna bez JS i bez wsparcia przeglądarki. Od 2026-12-21 wolno animować też `opacity` tekstu: axe bada stan końcowy przy ograniczonym ruchu. Po dodaniu efektu zmierz Lighthouse.

## Ruch słów przy scrollu (`scroll-scrubbed-word-reveal`, wersja transform)
HTML (generator): `<p class="reveal"><span>Słowo</span> <span>drugie</span>...</p>`
```css
.reveal span { display: inline-block; }
@supports (animation-timeline: view()) { @media (prefers-reduced-motion: no-preference) {
  .reveal span { animation: w linear both; animation-timeline: view(); animation-range: entry 0% entry 90%; }
  @keyframes w { from { transform: translateY(.5em); } }
}}
```
## Wypełniana linia osi czasu (`scroll-progress-timeline`)
```css
.timeline::after { transform-origin: top; animation: fill linear both; animation-timeline: view(); animation-range: entry 30% cover 55%; }
@keyframes fill { from { transform: scaleY(0); } }
```
## Wjazd wierszy i kart
```css
.rows li, .card { animation: up linear both; animation-timeline: view(); animation-range: entry 0% entry 50%; }
@keyframes up { from { transform: translateY(26px); } }
```
## Pasek haseł z pauzą (`marquee-loop`)
Dwa identyczne `<ul>` w `.marquee__track`, drugi `aria-hidden="true"`; pętla `translateX(-50%)`, pauza na `:hover` i `:focus-within`, ukryj drugi rząd przy reduced-motion.
## Duże numery (`number-details`)
`counter-increment` + `::before` z `counter(x, decimal-leading-zero)`, krój nagłówkowy, kolor akcentu tylko na ciemnym tle (na jasnym użyj koloru tekstu pomocniczego).
## Gradientowa ramka karty (`css-border-gradient`)
```css
.card { border: 2px solid transparent; background: linear-gradient(var(--c-surface), var(--c-surface)) padding-box, linear-gradient(135deg, var(--c-brand), var(--c-accent)) border-box; }
```
## Warstwowy cień (`beautiful-shadows`)
Trzy cienie w jednym tokenie `--shadow`, kolory przez `color-mix(in oklch, var(--c-ink) 20%, transparent)`.
## Spokojna pętla dekoracji
Okrąg lub plama `animation: glow 9s ease-in-out infinite alternate` (tylko `transform: scale`), bez pętli dla elementów z tekstem.
Dalsze efekty (reveal-hover, progressive-blur, falling-leaves, mask): skill `efekty-www`, przepisane na CSS startera.
