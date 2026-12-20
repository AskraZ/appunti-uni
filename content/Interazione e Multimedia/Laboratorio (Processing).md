---
title: "Laboratorio (Processing)"
---

[Originale su Notion](https://app.notion.com/p/435479f394d4816889f9dbda79410721)

---

## La canvas

La canvas è la finestra su cui si disegna. Si comporta come un piano cartesiano, con due differenze:

- l'origine $(0,0)$ è nell'angolo **in alto a sinistra**
- l'asse $y$ cresce **verso il basso**

Le coordinate sono in pixel. Se non si specifica niente, la canvas è grande $100\times100$ px.

## Struttura di uno sketch

Uno sketch ha due funzioni principali:

- `setup()`: viene eseguita **una sola volta**, all'avvio. Si usa per impostare la dimensione della canvas e i valori iniziali.
- `draw()`: viene eseguita **di continuo**, circa 60 volte al secondo. Ogni esecuzione è un frame, e serve per le animazioni.

```java
void setup(){
	size(400, 300);
}

void draw(){
	background(255);
	ellipse(mouseX, mouseY, 20, 20);   // un cerchio che segue il mouse
}
```

---

## Canvas e sfondo

- `size(w, h)`: imposta la larghezza `w` e l'altezza `h` della canvas.
- `width`, `height`: variabili che contengono la larghezza e l'altezza della canvas. Sono utili per disegnare in proporzione, ad esempio il centro è `(width/2, height/2)`.
- `background(g)`: colora lo sfondo in scala di grigi, da 0 (nero) a 255 (bianco).
- `background(r, g, b)`: colora lo sfondo in RGB.

## Forme

- `point(x, y)`: disegna un pixel nel punto $(x,y)$.
- `line(x1, y1, x2, y2)`: disegna una linea da $(x_1,y_1)$ a $(x_2,y_2)$.
- `rect(x, y, w, h)`: disegna un rettangolo largo `w` e alto `h`. Di default $(x,y)$ è l'angolo **in alto a sinistra**.
- `ellipse(x, y, w, h)`: disegna un'ellisse larga `w` e alta `h`. Di default $(x,y)$ è il **centro**.
- `circle(x, y, d)`: disegna un cerchio di centro $(x,y)$ e diametro `d`. Equivale a `ellipse(x, y, d, d)`.
- `bezier(x1, y1, cx1, cy1, cx2, cy2, x2, y2)`: disegna una curva di Bézier.

Una **curva di Bézier** parte da un punto $(x_1,y_1)$ e arriva a un punto $(x_2,y_2)$. Gli altri due punti sono **punti di controllo**: la curva non ci passa, ma ne viene "attirata", come una calamita. Spostandoli si cambia la forma della curva. Il risultato è sempre una curva continua, senza spigoli né interruzioni. È un oggetto vettoriale: è descritto da 4 punti, non da pixel.

### Modalità di disegno

`ellipseMode()` cambia il significato dei 4 parametri di `ellipse()`:

- `CENTER` (default): $(x,y)$ è il centro, gli altri due sono larghezza e altezza
- `RADIUS`: $(x,y)$ è il centro, gli altri due sono i **raggi** (metà di larghezza e altezza)
- `CORNER`: $(x,y)$ è l'angolo in alto a sinistra, gli altri due sono larghezza e altezza
- `CORNERS`: $(x,y)$ è un angolo, gli altri due sono le coordinate dell'angolo **opposto**

## Colori e contorni

I comandi di colore valgono per **tutte le forme disegnate dopo**, finché non si cambia di nuovo il colore.

- `fill(g)`, `fill(r, g, b)`: colore di riempimento delle forme.
- `fill(r, g, b, a)`: come sopra, con il quarto parametro $\alpha$ che indica la **trasparenza**, da 0 (invisibile) a 255 (opaco).
- `stroke(g)`, `stroke(r, g, b)`: colore delle linee e dei contorni.
- `strokeWeight(w)`: spessore delle linee e dei contorni, in pixel.
- `noStroke()`: le forme vengono disegnate senza contorno.

Il canale $\alpha$ si può usare anche con `stroke()` e con tutte le funzioni che accettano un colore.

### Variabili colore

Un colore si può salvare in una variabile di tipo `color`, oppure scrivere in esadecimale:

```java
color rosso = color(255, 0, 0);
color blu = #0000FF;
fill(rosso);
```

---

## Input: mouse e tastiera

Ci sono due modi per reagire all'input.

**Variabili**, da controllare dentro `draw()`:

- `mouseX`, `mouseY`: posizione attuale del mouse
- `mousePressed`: vale `true` se un tasto del mouse è premuto in quel momento
- `mouseButton`: quale tasto è premuto (`LEFT`, `RIGHT` o `CENTER`)
- `key`: il carattere del tasto premuto
- `keyCode`: il codice del tasto, usato per i tasti speciali (frecce, Shift…). In quel caso `key` vale `CODED`.

**Funzioni evento**, che Processing chiama da solo quando succede qualcosa:

- `void mousePressed()`: quando si preme un tasto del mouse
- `void mouseReleased()`: quando lo si rilascia
- `void mouseClicked()`: quando lo si preme e rilascia (un clic completo)
- `void keyPressed()`: quando si preme un tasto della tastiera

```java
void keyPressed(){
	if (key == CODED){
		if (keyCode == UP) println("freccia su");
	} else {
		println("hai premuto " + key);
	}
}
```

## Controllo di draw()

- `noLoop()`: ferma le chiamate a `draw()`, quindi l'animazione si blocca.
- `loop()`: fa ripartire `draw()`.
- `frameRate(n)`: imposta quante volte al secondo viene chiamata `draw()` (di default 60).

Conviene chiamare `noLoop()` e `loop()` fuori da `draw()`, ad esempio in `setup()` o in una funzione evento come `mousePressed()`, perché cambiano il modo in cui `draw()` viene eseguita.

## Altre funzioni utili

- `get(x, y)`: restituisce il colore del pixel in $(x,y)$.
- `random(max)`: un numero casuale tra 0 e `max`. `random(min, max)`: un numero casuale tra `min` e `max`.
- `millis()`: i millisecondi passati dall'avvio dello sketch. Serve per misurare il tempo, ad esempio per far succedere qualcosa ogni 2 secondi.
- `print()`: scrive nella console.
- `println()`: scrive nella console e va a capo.

## Sintassi utile

Le stringhe si concatenano con `+`, anche con le variabili:

```java
int punti = 10;
println("Punteggio: " + punti);
```

Gli array si dichiarano così:

```java
float[] r = new float[5];   // array di 5 float
```

---

## Trasformazioni: roto-traslazione

**In parole semplici:** queste funzioni non spostano le forme, spostano **il sistema di riferimento** (la "carta" su cui si disegna). Tutto quello che viene disegnato dopo usa il nuovo sistema.

- `translate(x, y)`: sposta l'origine $(0,0)$ nel punto $(x,y)$.
- `rotate(angolo)`: ruota tutto il sistema di riferimento **attorno all'origine**. L'angolo è in **radianti**: si può usare `radians(45)` per convertire da gradi.

![[Interazione e Multimedia/immagini/im122.png]]

Siccome `rotate()` ruota attorno all'origine, per ruotare una forma attorno al suo centro si fa così:

1. `translate()` per portare l'origine al centro della forma
2. `rotate()` per ruotare
3. si disegna la forma centrata in $(0,0)$

- `pushMatrix()`: **salva** il sistema di riferimento attuale.
- `popMatrix()`: **ripristina** l'ultimo sistema salvato.

Servono per applicare una trasformazione a una sola forma senza che "contamini" quelle disegnate dopo:

```java
pushMatrix();               // salvo il sistema di riferimento
translate(200, 150);        // l'origine va nel centro del quadrato
rotate(radians(45));        // ruoto di 45°
rectMode(CENTER);
rect(0, 0, 50, 50);         // quadrato ruotato attorno al suo centro
popMatrix();                // torno al sistema di prima

rect(10, 10, 50, 50);       // questo quadrato non è ruotato
```
