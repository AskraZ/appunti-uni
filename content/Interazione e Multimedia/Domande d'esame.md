---
title: "Domande d'esame"
---

[Originale su Notion](https://app.notion.com/p/435479f394d4819e9accd8e85da1fc77)

Indice delle domande d'esame, raggruppate per argomento nell'ordine degli appunti. Ogni titolo corrisponde al paragrafo con lo stesso nome in [[Interazione e Multimedia]].

Fonti: *Q1–Q87* = raccolta di domande a risposta multipla; *Itinere* = prova in itinere del 02/12/2025, turno 10:00.

## Immagini vettoriali e raster

**Q4.** Quale affermazione sulle immagini vettoriali è l'unica vera?\
Risposta: **b. La rotazione non introduce di norma artefatti**. Le forme vengono ricalcolate, non ci sono pixel da interpolare.

## Rappresentazione di un'immagine

**Q59.** Limiti teorici di $i(x,y)$ e $r(x,y)$?\
Risposta: **c.** $i$ **tra 0 e infinito,** $r$ **tra 0 e 1**.

**Q38.** Materiale con la riflettanza più alta (argilla rossa, buccia di banana, cartoncino verde, gesso bianco)?\
Risposta: **d. Gesso bianco**.

**Q45.** Materiale con la riflettanza più alta (buccia di banana, neve, ceramica nera, cartoncino blu)?\
Risposta: **b. Neve**.

## Interpolazione

**Itinere 8.** (Itinere 02/12/2025) Quale operazione NON richiede interpolazione?\
Risposta: **Rotazione di 180°**. Ogni pixel finisce esattamente su un altro pixel.

**Q19.** Quale operazione NON richiede interpolazione?\
Risposta: **b. Rotazione di 180°**.

**Q82.** Quale operazione richiede interpolazione?\
Risposta: **a. Scaling di fattore 3**. Negativo e rotazione di 180° no.

## Nearest Neighbor

**Q11.** Replication: l'unica FALSA?\
Risposta: **a. Il calcolo richiede operazioni aritmetiche tra i valori**. Copia i valori, non fa calcoli.

**Q31.** Replication: l'unica VERA?\
Risposta: **c. L'output non contiene colori non presenti nell'input**.

**Q78.** Replication: l'unica FALSA?\
Risposta: **a. L'output potrebbe contenere colori nuovi**.

## Stima della qualità di un algoritmo

**Q1.** MSE tra originale e decompresso lossy ($l_2$) e lossless ($l_3$)?\
Risposta: **c. Con** $l_2$ **in generale** $\neq0$**, con** $l_3$ **sicuramente 0**.

**Q44.** MSE tra un'immagine e sé stessa?\
Risposta: **b. 0**.

**Q55.** PSNR se $MSE=S^2$?\
Risposta: **a. 0**. $10\log_{10}1=0$.

**Q64.** PSNR che tende a infinito: cosa si può dire con certezza?\
Risposta: **a. Le due immagini sono uguali**.

## Color Filter Array e Bayer Pattern

**Itinere 5.** (Itinere 02/12/2025) Cosa accadrebbe togliendo il CFA?\
Risposta: **Non potrei scattare foto a colori**.

**Q22.** Cosa accadrebbe togliendo il CFA?\
Risposta: **c. Non potrei scattare foto a colori**.

**Q60.** Come si chiama la matrice di filtri sul sensore?\
Risposta: **d. Color Filter Array**.

## Bayer pattern

**Q30.** Cos'è il Bayer pattern?\
Risposta: **d. Nessuna delle precedenti**. L'opzione b dice che il **rosso** è doppio: è il verde.

**Q57.** Formato delle immagini memorizzate in Bayer pattern?\
Risposta: **a. RAW**.

## Demosaicing

**Q9.** Cos'è il demosaicking e come si realizza?\
Risposta: **c. Tramite interpolazione si ottiene un'immagine a colori da una fotocamera con CFA**.

**Q35.** Demosaicking: l'unica FALSA?\
Risposta: **c. Produce un'immagine in falsi colori**. Al contrario, li elimina.

## Coni e bastoncelli

**Q18.** Bastoncelli: l'unica VERA?\
Risposta: **d. Nessuna delle precedenti**. Sono più dei coni, servono alla visione scotopica e stanno in periferia.

**Q50.** Occhio umano: l'unica VERA?\
Risposta: **d. Nessuna delle precedenti**.

**Q69.** Occhio umano: l'unica FALSA?\
Risposta: **b. La maggior parte dei bastoncelli si trova nella fovea**.

## Equazione della lente sottile

**Q8.** Lente da 10 diottrie, oggetto a 1 m: a che distanza il sensore?\
Risposta: **a. 1/9 m**. $1/v=10-1=9$.

## Magnificazione

**Q32.** Relazione vera tra $f$, $m$, $u$?\
Risposta: **b.** $fm+f=um$.

**Q40.** Cosa rappresenta $m\cdot u$?\
Risposta: **c. La distanza tra lente e piano dell'immagine**.

**Q48.** Cosa rappresenta $\frac{m+1}{um}$?\
Risposta: **a. Il numero di diottrie**.

**Q85.** Cosa rappresenta $v/m$?\
Risposta: **c. La distanza tra lente e oggetto**.

## Teorema del campionamento

**Q53.** Segnale con frequenza massima 2000 Hz: frequenza di campionamento?\
Risposta: **c. Basta che superi i 4 kHz**.

**Q67.** Campionando a 5 kHz compare aliasing: cosa si sa?\
Risposta: **a. La frequenza massima di S supera 2,5 kHz**.

## Aliasing

**Q13.** Aliasing: l'unica VERA?\
Risposta: **b. Si presenta se viene violato il teorema di Nyquist-Shannon**.

**Q20.** Aliasing: l'unica VERA?\
Risposta: **a. Dipende da un cattivo campionamento**.

## Sintesi additiva e sottrattiva

**Q52.** Sintesi sottrattiva: sovrapponendo ciano, magenta e giallo?\
Risposta: **a. Nero**.

**Q68.** Sintesi additiva: massimizzando R, G e B?\
Risposta: **c. Bianco**.

**Q71.** Spazio usato nella sintesi sottrattiva?\
Risposta: **b. CMY**.

**Q87.** Su cosa si basa lo spazio CMY?\
Risposta: **b. Sintesi sottrattiva**.

## Spazio CIE XYZ e diagramma cromatico

**Itinere scritto.** (Itinere 02/12/2025, parte scritta) Spazio XYZ, formule fisiche, diagramma CIE, $(10,20,30)\to xyz$, differenza tra L\*a\*b\* e XYZ, $\Delta E$ tra $C_1=(10,-20,30)$ e $C_2=(11,-21,28)$.\
Risposta: $x\approx0{,}167$, $y\approx0{,}333$, $z=0{,}5$; $\Delta E=\sqrt{1+1+4}=\sqrt6\approx2{,}45$. Per la teoria vedi anche «Misurare il colore» (valori di tristimolo) e «Spazio CIE L\*a\*b\*».

**Itinere 6.** (Itinere 02/12/2025) Relazione vera tra xyz e XYZ?\
Risposta: $x=1-y-z$. Perché $x+y+z=1$.

**Q12.** Relazione vera tra xyz e XYZ?\
Risposta: **a.** $y(X+Y+Z)=Y$.

**Q72.** Relazione vera tra xyz e XYZ?\
Risposta: **c.** $x(X+Y+Z)=X$.

**Q47.** In quale spazio la somma delle componenti è sempre 1?\
Risposta: **b. xyz**.

## Spazio CIE L\*a\*b\*

**Q81.** L\*a\*b\*: l'unica FALSA?\
Risposta: **d. Si ottiene da RGB con una trasformazione lineare**.

## Spazio HSV

**Itinere 7.** (Itinere 02/12/2025) Su cosa si basa HSV?\
Risposta: **Sul modello del pittore**.

**Q21.** Su cosa si basa HSV?\
Risposta: **b. Modello del pittore**.

**Q42.** Spazio con geometria conica (CMY, RGB, L\*a\*b\*)?\
Risposta: **d. Nessuna delle precedenti**. Il cono è HSV, che non è tra le opzioni.

## Spazi RGB e CMY

**Q5.** Spazio con geometria cubica?\
Risposta: **b. RGB**.

**Q46.** CMY di $(128,128,128)$?\
Risposta: **a.** $(127,127,127)$.

## Spazi luminanza-crominanza

**Q33.** YUV e RGB: l'unica VERA?\
Risposta: **c. U e V sono correlate anche a Y**. $U=0{,}564(B-Y)$. Nella $Y$ pesa di più il verde, non il blu.

**Q49.** Spazio luminanza-crominanza tra CMY, XYZ, RGB?\
Risposta: **d. Nessuna delle precedenti**.

## Re-indexing

**Q15.** Cos'è il re-indexing?\
Risposta: **a. Migliora la compressione riorganizzando la palette**.

## Istogramma

**Q6.** $l_1$ e $l_2$ diverse con lo stesso istogramma: l'unica vera?\
Risposta: **c. Dopo l'equalizzazione hanno ancora lo stesso istogramma**.

**Q73.** $l_1$ e $l_2$ diverse con lo stesso istogramma: l'unica VERA?\
Risposta: **c. Dopo il logaritmo hanno lo stesso istogramma**. Il logaritmo è puntuale; mediano e N-Box sono locali.

## Operatori puntuali e LUT

**Q7.** Struttura che descrive un operatore puntuale?\
Risposta: **b. LUT**.

## Negativo

**Q54.** Negativo: l'unica FALSA?\
Risposta: **c. È lineare**.

**Q62.** Negativo: l'unica VERA?\
Risposta: **a. Immagine + negativo = tutta bianca**. Va intesa come somma tra un'immagine e il **suo** negativo.

## Trasformazione logaritmica

**Q25.** Operazione usata per schiarire?\
Risposta: **c. Logaritmo**.

**Q77.** Operatore che può dare pixel dal valore sconosciuto (gamma, logaritmo, negativo)?\
Risposta: **d. Nessuna delle precedenti**. Sono tutti puntuali e definiti su ogni valore da 0 a 255.

## Trasformazione di potenza (gamma)

**Itinere 4.** (Itinere 02/12/2025) Effetto dell'operatore potenza?\
Risposta: **Dipende dalla potenza scelta**. $\gamma<1$ schiarisce, $\gamma>1$ incupisce.

**Q43.** Potenza: l'unica FALSA?\
Risposta: **d. Con** $0<\gamma<1$ **l'immagine viene incupita**.

## Espansione del contrasto (stretching)

**Q83.** Operatore che produce sicuramente 0 e 255?\
Risposta: **a. Stretching lineare del contrasto**.

## Linearità e invarianza per traslazione

**Q17.** Risposta all'impulso di un operatore lineare e shift invariant?\
Risposta: **a. Kernel**.

**Q70.** Risposta all'impulso di un operatore lineare e invariante per traslazione (convoluzione, trasformata, LUT)?\
Risposta: **d. Nessuna delle precedenti**. È il kernel, che non è tra le opzioni.

**Q86.** Cosa descrive un operatore locale lineare e shift invariant?\
Risposta: **a. Kernel**.

## Immagini uniformi

**Q16.** Immagine uniforme: quale operatore dà $l'=l$?\
Risposta: **b. N-Box**. Pesi a somma 1.

**Q29.** Immagine uniforme: quale operatore dà sempre tutti 0?\
Risposta: **b. Laplaciano**. Pesi a somma 0. Lo sharpening ha somma 1.

## Mediano

**Q24.** Quale operatore NON si applica per convoluzione?\
Risposta: **d. Massimo**. Non è lineare.

**Q41.** Quale operatore NON è lineare?\
Risposta: **b. Mediano**.

**Q58.** Mediano: l'unica FALSA?\
Risposta: **b. È lineare**.

**Q61.** Quale operazione può produrre colori non presenti nell'input?\
Risposta: **c. N-Box**. La media crea valori nuovi.

**Q75.** Quale operazione può produrre colori non presenti nell'input?\
Risposta: **a. N-Box**.

## Minimo e massimo

**Q37.** Quale operatore NON attenua il rumore pepe?\
Risposta: **c. Minimo**. Il pepe sono punti neri: li toglie il massimo.

## Laplaciano (derivata seconda)

**Q76.** Laplaciano: l'unica VERA?\
Risposta: **a. È lineare**.

## Codice Gray

**Q26.** Quale codifica di 2, 3, 4, 5 NON è un Gray code?\
Risposta: **a. 100, 101, 010, 110**. Da 101 a 010 cambiano tutti e tre i bit.

## DFT bidimensionale

**Q14.** Quali grandezze sono una il quadrato dell'altra?\
Risposta: **a. Potenza spettrale e spettro**.

**Q36.** Potenza spettrale di $3+4i$?\
Risposta: **d. 25**.

**Q84.** Potenza 18: da quale coppia (reale, immaginaria)?\
Risposta: **a.** $(3,3)$.

## Teorema della convoluzione

**Q23.** Fourier: l'unica vera?\
Risposta: **a. È legata al teorema della convoluzione**.

## Filtri nel dominio delle frequenze

**Q56.** Quale filtro ha un numero d'ordine $n$?\
Risposta: **a. Butterworth**.

**Q66.** Passa-basso ideale $20\times20$, $D_0=4$: $H(14,13)$?\
Risposta: **c. 0**. $D=\sqrt{16+9}=5>4$.

**Q74.** Passa-basso gaussiano: l'unica VERA?\
Risposta: **d. Nessuna delle precedenti**.

**Q80.** Passa-alto gaussiano: l'unica VERA?\
Risposta: **b. L'effetto è simile a quello di un edge detector**.

## Compressione

**Q27.** Quale dato NON va compresso lossy?\
Risposta: **c. Testo**.

## Entropia

**Q3.** Shannon: che sorgente serve perché il bitrate minimo sia l'entropia?\
Risposta: **b. A memoria zero**.

**Q10.** Probabilità di A, B, C, D per l'entropia massima?\
Risposta: **a. 25% ciascuno**.

## Codifica di Huffman

**Q34.** Huffman: l'unica VERA?\
Risposta: **c. Viene usata nel JPEG**. La proprietà è sul **prefisso**, non sul suffisso.

**Q63.** Tabella di Huffman per AAAAABBC?\
Risposta: **a. A: 0, B: 11, C: 10**.

## Run-length encoding

**Q39.** RLE 3, 5, 1, 3: qual è la codeword di partenza?\
Risposta: **b. 000111110111**. Tre 0, cinque 1, uno 0, tre 1.

## Codifica differenziale

**Q51.** Differenze $-2,5,-2$ con primo valore 100: il quarto valore?\
Risposta: **d. Nessuna delle precedenti**. I valori sono 100, 98, 103, 101.

## JPEG

**Q2.** Perché il JPEG usa uno spazio luminanza-crominanza?\
Risposta: **d. Nessuna delle precedenti**. La (a) sarebbe giusta con «crominanza» al posto di «luminanza».

**Q65.** Perché il JPEG usa YCbCr?\
Risposta: **c. Luminanza e crominanza vengono campionate e quantizzate diversamente**.

**Q79.** Perché il JPEG usa YCbCr?\
Risposta: **a. Separa luminanza e crominanza e le comprime diversamente**.

**Q28.** Quale operazione NON fa parte del JPEG?\
Risposta: **c. Trasformata di Fourier**. Usa la DCT.
