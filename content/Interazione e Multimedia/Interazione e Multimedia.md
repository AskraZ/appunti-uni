---
title: "Interazione e Multimedia"
---

**Stato:** In corso · **Esame:** 2026-12-15 · [Originale su Notion](https://app.notion.com/p/3f3479f394d4803f81aec03cb76bbace)

> 📝 **Esame**
>
> - Scritto, parte A: 10 domande a risposta multipla in 10 minuti
> - Scritto, parte B: 3 domande aperte in 45 minuti
> - Laboratorio
> - Voto finale: $\dfrac{\text{scritto}\cdot 6 + \text{laboratorio}\cdot 3}{9}$
> - ITINERE 15/12: fino agli operatori puntuali
>
> **Libro:** *Elaborazione delle Immagini Digitali*, Pearson

**Quanto esce un argomento:** sotto alcuni titoli c'è una nota in corsivo, ricavata dalle vecchie prove.

- *Esame: esce spesso* = 4 o più domande a risposta multipla, oppure un'aperta con calcolo
- *Esame: esce a volte* = 2–3 domande a risposta multipla, oppure un'aperta di teoria
- *Esame: raro* = una sola domanda, o un collegamento indiretto
- nessuna nota = non risulta mai chiesto

Formule e concetti da ripassare: «Riepilogo per l'esame», in fondo alla pagina.

- [[Laboratorio (Processing)]]

- [[Domande d'esame]]

---

# I fondamenti

## La percezione visiva

L'occhio raccoglie la luce, ma è il **cervello** che costruisce l'immagine. Per questo quello che vediamo non corrisponde sempre a quello che c'è davvero, e chi elabora immagini deve saperlo: alcuni errori non li nota nessuno, altri, anche minuscoli, saltano subito all'occhio. Buona parte delle tecniche del corso sfrutta proprio questa differenza.

La percezione è anche soggettiva: non tutti distinguono i colori allo stesso modo. I daltonici, ad esempio, non leggono i simboli nascosti nelle tavole di Ishihara.

![[Interazione e Multimedia/immagini/im001.png]]

Qualche data:

- **1827:** prima fotografia (non digitale), di Niépce, con 8 ore di esposizione
- **1920:** prima immagine digitale trasmessa via cavo tra New York e Londra
- **1922** e **1929:** si passa a 5 e poi a 15 livelli di grigio
- **1964:** prima elaborazione al computer, la NASA corregge le distorsioni di un'immagine della Luna

### Leggi della Gestalt

Il cervello non vede punti isolati: cerca subito delle **figure**, e per farlo raggruppa gli elementi secondo alcune regole.

- **Vicinanza:** elementi vicini sono percepiti come un gruppo
- **Somiglianza:** elementi uguali o simili sono percepiti insieme
- **Chiusura:** le figure chiuse si vedono meglio di quelle aperte, e la mente completa i contorni interrotti
- **Continuità:** punti in fila in una direzione sono percepiti come una linea unica
- **Buona forma:** figure che si uniscono mantengono ciascuna la propria forma, anche quando non è disegnata per intero

Le regole possono anche contrastarsi. Qui sotto le linee sono le stesse: nella prima figura si raggruppano per vicinanza, nella seconda basta chiuderle perché il raggruppamento cambi.

![[Interazione e Multimedia/immagini/im002.png]]

![[Interazione e Multimedia/immagini/im003.png]]

Somiglianza (le righe di punti uguali) e buona forma (in A si vedono un quadrato e un cerchio, non i due pezzi di B):

![[Interazione e Multimedia/immagini/im004.png]]

![[Interazione e Multimedia/immagini/im005.png]]

### Intensità percepita

Accendendo una seconda candela in una stanza che ne ha una, la differenza si nota subito. Se le candele accese sono già cento, aggiungerne una non cambia nulla. Eppure la luce aggiunta è la stessa: l'occhio confronta le luci per **rapporto**, non per differenza. Da 1 a 2 è il doppio, da 100 a 101 è solo l'1% in più.

Una funzione che trasforma i rapporti in differenze è il logaritmo: l'intensità percepita è quindi una funzione **logaritmica** di quella che arriva all'occhio. A parità di differenza $\Delta I$, ci accorgiamo di più delle variazioni nelle zone **scure**. È il motivo della «Quantizzazione non uniforme».

In un singolo punto di un'immagine in grigi una persona distingue solo **una o due dozzine** di intensità diverse.

**Adattamento alla luminosità:** l'occhio copre un intervallo enorme di intensità (circa $10^{10}$), ma non tutto insieme. Sposta la propria sensibilità in base alla luce che c'è, e in ogni momento ne vede bene solo una parte. È quello che succede entrando al cinema: all'inizio non si vede nulla, poi l'occhio si adatta.

**Rapporto di Weber:** misura quanto siamo bravi a distinguere due intensità. Su uno sfondo di intensità $I$ si aggiunge un piccolo aumento di luce; se $\Delta I_c$ è l'aumento che viene notato nel 50% dei casi, il rapporto è

$$
\frac{\Delta I_c}{I}
$$

Se è **piccolo** basta una piccola variazione percentuale per accorgersene (buona discriminazione), se è **grande** la discriminazione è scarsa.

I due discorsi sembrano contraddirsi, ma misurano cose diverse:

- in termini di differenza **assoluta** siamo più sensibili nelle zone scure
- in termini di differenza **relativa** (Weber) discriminiamo peggio con poca luce, perché al buio lavorano i bastoncelli, e meglio quando la luce aumenta

### Illusioni ottiche

*Esame: esce a volte*

Se la luminosità percepita dipendesse solo dall'intensità reale, due zone con lo stesso valore apparirebbero sempre uguali. Le illusioni ottiche mostrano che **non è così**; secondo le slide molti di questi fenomeni non sono ancora stati spiegati.

**Bande di Mach** (Ernst Mach, 1865): si affiancano bande di grigio, ognuna di intensità **costante**. Vicino ai bordi, però, ogni banda sembra più chiara o più scura: il cervello esagera il salto tra una banda e l'altra. Un'intensità fisicamente costante viene quindi percepita in modo **non uniforme**.

![[Interazione e Multimedia/immagini/im006.png]]

Domanda d'esame: *"Che cosa sono le bande di Mach? Spiegare il fenomeno fisico che le riguarda."* La risposta è la spiegazione qui sopra, specificando che l'intensità reale di ogni banda non cambia.

**Contrasto simultaneo:** quadratini con la stessa intensità sembrano diversi a seconda dello sfondo, perché l'occhio li giudica per confronto con ciò che hanno intorno. Su sfondo scuro appaiono più chiari, su sfondo chiaro più scuri.

![[Interazione e Multimedia/immagini/im007.png]]

**Altre illusioni:** l'occhio vede contorni che non sono disegnati, o giudica diversi due segmenti della stessa lunghezza.

![[Interazione e Multimedia/immagini/im008.png]]

A volte questa tendenza è utile. L'**inpainting** è la tecnica che ricostruisce le parti mancanti o rovinate di un'immagine (ad esempio i graffi su una foto) usando l'informazione che c'è intorno: il risultato convince perché il cervello è già abituato a completare da sé i contorni interrotti.

![[Interazione e Multimedia/immagini/im009.png]]

## Immagini vettoriali e raster

*Esame: esce spesso*

#### Domande d'esame

**Q4.** Quale affermazione sulle immagini vettoriali è l'unica vera?\
Risposta: **b. La rotazione non introduce di norma artefatti**. Le forme vengono ricalcolate, non ci sono pixel da interpolare.

Per spiegare un disegno al telefono ci sono due strade: dire quali forme tracciare ("un cerchio rosso al centro"), oppure dettare il colore di ogni quadretto del foglio. Al computer è lo stesso.

**Immagine vettoriale:** si memorizzano le **istruzioni per disegnare**, cioè forme geometriche (linee, curve, poligoni) con le loro proprietà: "un cerchio di centro $(10,10)$, raggio 5, colore rosso". Il computer ricalcola le forme ogni volta, quindi ingrandendo l'immagine ridisegna il cerchio più grande, con il bordo sempre netto: **non si perde qualità**. È adatta a loghi, disegni e caratteri, ma non alle fotografie, dove non ci sono forme semplici da descrivere.

**Immagine raster:** si memorizza il **risultato**, una **griglia di pixel** con il colore di ognuno. Va bene per qualsiasi contenuto, quindi anche per le fotografie. Oltre alla griglia però non c'è altra informazione: ingrandendo si vedono i quadretti ("sgranatura"). La memoria occupata dipende dal numero di pixel, non da cosa c'è nell'immagine: una parete bianca occupa quanto una folla. È il tipo di immagine trattato nel corso.

![[Interazione e Multimedia/immagini/im010.png]]

|  | Raster | Vettoriale |
| --- | --- | --- |
| **Pro** | Fotorealistica, standard sul web | Si ingrandisce e si ruota senza introdurre difetti |
| **Contro** | Si degrada ingrandendola, occupa molto, non descrive il contenuto | Non fotorealistica, formati spesso proprietari |

In breve: nel raster ci si chiede "quali puntini coloro?", nel vettoriale "quali linee traccio?".

Il vettoriale si usa in CAD, desktop publishing, stampa PostScript, animazioni web e GIS. Alcuni formati: PS, EPS, PDF, PICT.

### Vettorizzazione

Passare da vettoriale a raster è facile: basta disegnare le forme su una griglia. La **vettorizzazione** è il percorso opposto, cioè partire dai pixel e cercare forme geometriche che li descrivano.

Con un logo funziona bene, con una fotografia no. In una foto quasi ogni pixel è diverso dal vicino, e per essere fedeli servono così tante forme che l'immagine vettoriale diventa più pesante dell'originale.

![[Interazione e Multimedia/immagini/im011.png|immagine vettoriale con parametro Q=2]]

![[Interazione e Multimedia/immagini/im012.png|l'immagine vettoriale in questo caso per avere la precisione di una raster ha bisogno di 53 bit per pixel (spropositato).]]

Nel secondo esempio, per avere la stessa precisione dell'immagine raster servono 53 bit per pixel: molto di più dei 24 bit di un pixel RGB.

## Rappresentazione di un'immagine

*Esame: esce spesso*

#### Domande d'esame

**Q59.** Limiti teorici di $i(x,y)$ e $r(x,y)$?\
Risposta: **c.** $i$ **tra 0 e infinito,** $r$ **tra 0 e 1**.

**Q38.** Materiale con la riflettanza più alta (argilla rossa, buccia di banana, cartoncino verde, gesso bianco)?\
Risposta: **d. Gesso bianco**.

**Q45.** Materiale con la riflettanza più alta (buccia di banana, neve, ceramica nera, cartoncino blu)?\
Risposta: **b. Neve**.

Per scrivere formule serve descrivere un'immagine in modo matematico: è una funzione $f(x,y)$ che dà la luminosità nel punto $(x,y)$.

Da cosa dipende questa luminosità? Un foglio bianco al buio non si vede, e un velluto nero sotto il sole resta scuro. Contano quindi due cose, **quanta luce arriva** sull'oggetto e **quanta ne rimanda indietro** l'oggetto:

$$
f(x,y)=i(x,y)\cdot r(x,y)
$$

- $i(x,y)$ = **illuminazione**: la luce che arriva sull'oggetto. Dipende dalla sorgente, ad esempio il sole o una lampada

$$
0<i(x,y)<\infty
$$

- $r(x,y)$ = **riflettanza**: la frazione di luce che l'oggetto riflette. Dipende dall'oggetto

$$
0<r(x,y)<1
$$

dove $0$ vorrebbe dire "assorbe tutto" (nero perfetto) e $1$ "riflette tutto" (specchio perfetto).

È un **prodotto**, non un rapporto (errore classico all'esame), proprio perché $r$ è una frazione: se arrivano 100 unità di luce e il foglio ne riflette l'80%, all'occhio ne tornano $100\cdot0{,}8=80$. Il velluto nero, con riflettanza circa $0{,}01$, sotto la stessa lampada ne rimanda una sola.

Nelle domande d'esame i materiali con riflettanza più alta sono quelli bianchi: **neve** e **gesso bianco**. Quelli scuri o colorati (ceramica nera, argilla rossa, cartoncini colorati, buccia di banana) riflettono meno.

Gli estremi sono esclusi perché nella realtà non esistono: nessun materiale assorbe tutta la luce e nessuno la riflette tutta. Per questo $f(x,y)$ non vale mai esattamente $0$. Alcuni testi includono anche gli estremi, perché sono i limiti teorici: $0\le i(x,y)<\infty$ e $0\le r(x,y)\le1$.

### Dal continuo al discreto

In teoria le coordinate e il valore di $f(x,y)$ sono numeri reali, ma il computer ha bisogno di valori discreti. Vanno quindi discretizzate entrambe le cose, con due operazioni distinte:

- **Campionamento:** si discretizzano le **coordinate**. L'immagine viene divisa in pixel, e questo determina la **risoluzione spaziale** (quanti pixel).
- **Quantizzazione:** si discretizzano i **valori**. L'intensità viene scelta tra un numero finito di livelli, e questo determina la **profondità di colore** (quanti valori per pixel).

Sono indipendenti: si può avere un'immagine con moltissimi pixel ma solo bianco e nero, o una con pochi pixel e milioni di colori. Il piano $XY$ in cui stanno le coordinate si chiama **dominio spaziale**. I dettagli sono in «Campionamento e quantizzazione».

### Pixel e convenzioni

**Pixel** sta per *picture element*: è il valore quantizzato misurato da un sensore.

Le convenzioni del corso sono quelle delle matrici, non quelle del piano cartesiano:

- righe e colonne si contano **da 1**
- l'origine è in **alto a sinistra** e l'asse verticale va verso il basso
- le matrici si indicizzano **riga, colonna**, cioè $(y,x)$

### Tipi di immagini

*Esame: esce a volte*

| Tipo | Bit per pixel | Valore di un pixel |
| --- | --- | --- |
| Bianco e nero | 1 | 0 oppure 1 |
| Scala di grigi | 8 | un intero tra 0 (nero) e 255 (bianco) |
| Colori RGB | 24 (8 per canale) | una terna di interi tra 0 e 255 |

I valori arrivano a 255 perché con 8 bit si scrivono $2^8=256$ numeri, da 0 a 255.

Un'immagine RGB è formata da tre matrici, una per canale. Ogni canale preso da solo è una matrice di numeri tra 0 e 255, quindi un'immagine in **scala di grigi**: più un punto è chiaro, più c'è di quel colore.

![[Interazione e Multimedia/immagini/im013.png]]

### Tre modi di vedere un'immagine

*Esame: esce a volte*

Gli stessi dati si possono guardare in tre modi, e a seconda del problema ne conviene uno diverso:

1. Come **matrice di numeri** $M\times N$, quando si fanno i calcoli
2. Come **immagine colorata**: il software traduce ogni numero in un colore
3. Come **superficie 3D**: sul piano $xy$ ci sono le coordinate del pixel, sull'asse $z$ il valore di grigio. Le zone scure sono valli, quelle chiare sono picchi, e un bordo è una parete ripida. Tornerà utile per l'«Edge detection»

![[Interazione e Multimedia/immagini/im014.png]]

---

# Operazioni sulle immagini

Un'immagine raster è una **matrice** di numeri, ma le operazioni dell'algebra lineare di solito qui non hanno un significato visivo: cosa vorrebbe dire fare l'inversa di una fotografia? Ci interessano invece operazioni sui pixel: spostarli, ingrandire l'immagine, ruotarla, ecc.

## Operazioni tra matrici

*Esame: raro*

Tra immagini si usa soprattutto il **prodotto puntuale** (elemento per elemento), non quello riga per colonna:

$$
(A \odot B)_{ij} = A_{ij}\cdot B_{ij}
$$

Serve ad esempio per applicare una maschera: moltiplicando una foto per una matrice di 0 e 1, restano solo i pixel dove c'è 1.

**Attenzione al tipo di dato:** in MATLAB le immagini sono di solito `uint8`, cioè interi tra 0 e 255. I risultati fuori dall'intervallo vengono tagliati e quelli non interi arrotondati, senza nessun avviso:

```matlab
uint8(200) + uint8(100)   % 255, non 300
uint8(50)  - uint8(100)   % 0, non -50
uint8(7)   / uint8(2)     % 4, non 3.5
```

Prima dei calcoli conviene quindi convertire con `im2double` (valori tra 0 e 1) o `double` (valori tra 0 e 255).

## Vicinato di un pixel

Molte operazioni guardano un pixel insieme ai suoi vicini, quindi bisogna stabilire chi sono. La risposta dipende da cosa si intende per "toccarsi": solo con i lati, o anche con gli angoli.

Dato un pixel $p$ in posizione $(x,y)$:

**Vicini** $N_4(p)$**:** i 4 pixel che condividono un lato con $p$ (sopra, sotto, sinistra, destra):

$$
(x+1,y),\ (x-1,y),\ (x,y+1),\ (x,y-1)
$$

![[Interazione e Multimedia/immagini/im015.png]]

**Vicini** $N_8(p)$**:** i 4 di prima più i 4 diagonali, cioè tutti i pixel attorno a $p$:

$$
N_4(p)\ \cup\ \{(x+1,y+1),\ (x+1,y-1),\ (x-1,y+1),\ (x-1,y-1)\}
$$

![[Interazione e Multimedia/immagini/im016.png]]

I 4 vicini diagonali da soli si indicano con $N_D(p)$, quindi $N_8(p)=N_4(p)\cup N_D(p)$.

## Trasformazioni affini

*Esame: esce spesso*

Sono le operazioni che cambiano la **geometria** dell'immagine: ingrandire, ruotare, spostare, inclinare. Non modificano i colori dei pixel, li **spostano** in un'altra posizione. Lavorano quindi sulle coordinate, non sui valori.

![[Interazione e Multimedia/immagini/im017.png]]

Le quattro trasformazioni sono:

- **Scaling:** ingrandisce o rimpicciolisce
- **Rotazione:** ruota attorno all'origine
- **Traslazione:** sposta
- **Shear** (inclinazione): "piega" l'immagine come un mazzo di carte spinto di lato

A queste si aggiunge l'**identità**, che lascia tutto com'è (la matrice ha 1 sulla diagonale e 0 altrove).

**Proprietà:** le trasformazioni affini mantengono le rette e il **parallelismo**, ma in generale non gli angoli e le distanze. Un quadrato può diventare un parallelogramma, mai un trapezio.

### Coordinate omogenee

L'obiettivo è scrivere **ogni** trasformazione come prodotto tra la posizione del pixel e una matrice. Per scaling, rotazione e shear basterebbe una $2\times2$, perché le nuove coordinate sono combinazioni di $x$ e $y$. La **traslazione** però somma una costante ($x+t_x$), e moltiplicando $x$ e $y$ per dei numeri una costante non si ottiene mai.

Il trucco è aggiungere una terza coordinata che vale sempre $1$: $(x,y)\to(x,y,1)$. La costante si ottiene allora come $t_x\cdot1$. Queste sono le **coordinate omogenee**, e le matrici diventano $3\times3$.

La terza coordinata serve anche perché il prodotto sia definito: un vettore $1\times2$ non si può moltiplicare per una matrice $3\times3$.

$$
(x,y)\cdot\begin{bmatrix}
2 & 0 & 0 \\
0 & 2 & 0 \\
0 & 0 & 1
\end{bmatrix}\implies \text{non si può fare (dimensioni diverse)}
$$

$$
(x,y,1)\cdot\begin{bmatrix}
2 & 0 & 0 \\
0 & 2 & 0 \\
0 & 0 & 1
\end{bmatrix}=[2x,\ 2y,\ 1]
$$

Il vantaggio è che tutte le trasformazioni hanno la stessa forma, quindi si possono combinare moltiplicando le matrici tra loro.

Notazione usata a lezione:

- $X$ è il prodotto tra matrici normale (righe per colonne)
- $.X$ è il prodotto **puntuale**: si moltiplicano tra loro gli elementi nella stessa posizione

**Vettori riga o colonna:** a lezione si usano vettori **riga**, $[x\ y\ 1]=[v\ w\ 1]\cdot T$. Alcuni libri e le versioni recenti di MATLAB usano vettori **colonna**: la trasformazione è la stessa, ma la matrice è trasposta. Prima di usare una matrice bisogna controllare la convenzione.

### Scaling

$$
(x,y,1)\cdot\begin{bmatrix}
c_x & 0 & 0 \\
0 & c_y & 0 \\
0 & 0 & 1
\end{bmatrix}=[c_x\,x,\ c_y\,y,\ 1]
$$

$c_x$ moltiplica la larghezza, $c_y$ l'altezza:

- se $c>1$ l'immagine viene ingrandita
- se $c=1$ resta uguale
- se $c<1$ viene rimpicciolita

Esempio: con $c_x=c_y=2$ il pixel $(3,5)$ va in $(6,10)$, e l'immagine diventa grande il doppio. Se $c_x\ne c_y$ l'immagine si deforma, come una foto stirata solo in larghezza.

### Rotazione

Ruota di un angolo $\theta$ attorno all'origine:

$$
(x,y,1)\cdot\begin{bmatrix}
\cos \theta & \sin\theta & 0 \\ -\sin\theta & \cos\theta & 0 \\ 0  & 0 & 1
\end{bmatrix}=[x\cos\theta-y\sin\theta,\ \ x\sin\theta+y\cos\theta,\ \ 1]
$$

Esempio: con $\theta=90°$ ($\cos=0$, $\sin=1$) il pixel $(1,0)$ va in $(0,1)$.

L'origine è l'angolo in alto a sinistra, non il centro. Per ruotare un'immagine su se stessa si combinano tre passaggi: si trasla il centro nell'origine, si ruota, si trasla indietro.

### Traslazione

Sposta di $t_x$ in orizzontale e $t_y$ in verticale:

$$
(x,y,1)\cdot\begin{bmatrix}
1 & 0 & 0 \\ 0 & 1 & 0 \\ t_{x} & t_{y} & 1
\end{bmatrix}=[x+t_{x},\ y+t_{y},\ 1]
$$

Qui si vede a cosa serve l'$1$ aggiunto con le coordinate omogenee: moltiplicato per l'ultima riga, "porta dentro" $t_x$ e $t_y$.

### Shear

Inclina l'immagine: ogni coordinata viene spostata di una quantità proporzionale all'altra.

$$
(x,y,1)\cdot\begin{bmatrix}
1 & s_{h} & 0 \\ s_{v} & 1 & 0 \\ 0 & 0 & 1
\end{bmatrix}=[x+s_v\,y,\ \ s_h\,x+y,\ \ 1]
$$

Esempio: con $s_h=0$ e $s_v=1$, ogni pixel si sposta in orizzontale di una quantità pari alla sua $y$. La riga $y=0$ resta ferma, la riga $y=10$ si sposta di 10: un quadrato diventa un parallelogramma.

### Combinare le trasformazioni

Per applicare più trasformazioni di seguito si **moltiplicano le matrici**, e si ottiene una sola matrice che le fa tutte insieme. L'ordine conta, perché il prodotto tra matrici non è commutativo: ruotare e poi spostare non è come spostare e poi ruotare, dato che la rotazione è sempre attorno all'origine. Con i vettori riga si legge da sinistra a destra: $T=T_r\cdot T_t\cdot T_s$ applica prima la rotazione, poi la traslazione, infine lo scaling.

### Forward mapping

*Esame: esce a volte*

Data la matrice $T$, come si costruisce la nuova immagine? Il modo più naturale è prendere ogni pixel dell'immagine di **partenza** e chiedersi "dove va a finire?". Si scorre l'input, e per ogni pixel $(v,w)$ si calcola la posizione nell'output:

$$
[x\ \ y\ \ 1]=[v\ \ w\ \ 1]\cdot T
$$

**Il problema:** nessuno garantisce che le posizioni di arrivo coprano tutto l'output. Vanno arrotondate, quindi alcuni pixel possono essere raggiunti più volte e altri **mai** (restano dei **buchi**). In uno scaling $2\times$ l'output ha il quadruplo dei pixel, ma i valori da sistemare sono quelli di prima: solo un pixel su quattro ne riceve uno.

![[Interazione e Multimedia/immagini/im018.png]]

```matlab
B = zeros(m, n);
for v = 1:m                      % scorre l'INPUT
    for w = 1:n
        p = round([v w 1] * T);  % le coordinate non sono intere
        x = p(1); y = p(2);
        if x>=1 && x<=m && y>=1 && y<=n
            B(x, y) = A(v, w);
        end
    end
end
```

Le posizioni di `B` mai assegnate restano a 0: sono i buchi.

### Inverse mapping

*Esame: esce a volte*

Per non lasciare buchi basta ribaltare la domanda: si parte dalle caselle vuote dell'immagine di **arrivo** e per ognuna ci si chiede "da dove viene?". Si scorre l'output, e per ogni pixel $(x,y)$ si calcola la posizione nell'input con la matrice inversa:

$$
[v\ \ w\ \ 1]=[x\ \ y\ \ 1]\cdot T^{-1}
$$

Siccome si passa da ogni pixel dell'output, ognuno riceve un valore e **non ci sono buchi**. Il prezzo è che le coordinate $(v,w)$ di solito non sono intere: si cade tra un pixel e l'altro, e il valore va stimato con l'**interpolazione**. È il metodo usato in pratica.

![[Interazione e Multimedia/immagini/im019.png]]

|  | Scorre | Domanda | Risultato |
| --- | --- | --- | --- |
| **Forward** | l'input | "dove va a finire?" | buchi e sovrapposizioni |
| **Inverse** | l'output | "da dove viene?" | nessun buco, ma serve interpolare |

Il nome può ingannare: l'inverse mapping **non serve a recuperare l'originale**. Costruisce l'immagine trasformata, e i valori si leggono sempre dall'immagine di partenza. $T^{-1}$ si applica alle coordinate, non all'immagine.

Esempio: in uno zoom $2\times$ di un'immagine $3\times3$ l'output è una griglia $6\times6$ vuota. La casella $(3,1)$ viene da $(3/2,\ 1/2)=(1{,}5;\ 0{,}5)$, un punto in mezzo a quattro pixel dell'originale: si interpola lì e si scrive il risultato in $(3,1)$.

---

## Interpolazione

*Esame: esce spesso*

#### Domande d'esame

**Itinere 8.** (Itinere 02/12/2025) Quale operazione NON richiede interpolazione?\
Risposta: **Rotazione di 180°**. Ogni pixel finisce esattamente su un altro pixel.

**Q19.** Quale operazione NON richiede interpolazione?\
Risposta: **b. Rotazione di 180°**.

**Q82.** Quale operazione richiede interpolazione?\
Risposta: **a. Scaling di fattore 3**. Negativo e rotazione di 180° no.

Quando si ingrandisce o si ruota un'immagine, la nuova griglia di pixel non coincide con quella vecchia. Molti pixel nuovi cadono "in mezzo" a quelli vecchi, e il loro valore non è mai stato misurato: va **stimato** a partire dai pixel originali vicini. Questa stima si chiama interpolazione.

Esempio: se raddoppio un'immagine da $2\times2$ a $4\times4$, ho 16 pixel da riempire ma solo 4 valori di partenza. I 12 mancanti vanno inventati nel modo più credibile possibile.

![[Interazione e Multimedia/immagini/im020.png]]

L'interpolazione quindi **stima**, non ricostruisce: non migliora la qualità e non recupera i dettagli persi. Lo zoom dei film che rende leggibile una targa sfocata non esiste. Ci sono anche casi in cui non serve, ad esempio la rotazione di 180°, dove ogni pixel finisce esattamente su un altro.

**Punto di partenza comune:** con l'inverse mapping si arriva a un punto $(v,w)$ non intero. Lo si divide in due parti:

- la **parte intera** dice tra quali pixel noti si cade, cioè in quale cella
- la **parte frazionaria** ($dx$ e $dy$, tra 0 e 1) dice dove ci si trova dentro la cella

I tre metodi visti (nearest neighbor, bilineare, bicubica) cambiano solo in **quanti** pixel noti guardano e in come li combinano. Più pixel si guardano, più il risultato è morbido e più costa calcolarlo.

### Nearest Neighbor

*Esame: raro*

#### Domande d'esame

**Q11.** Replication: l'unica FALSA?\
Risposta: **a. Il calcolo richiede operazioni aritmetiche tra i valori**. Copia i valori, non fa calcoli.

**Q31.** Replication: l'unica VERA?\
Risposta: **c. L'output non contiene colori non presenti nell'input**.

**Q78.** Replication: l'unica FALSA?\
Risposta: **a. L'output potrebbe contenere colori nuovi**.

Ogni nuovo pixel prende il valore del **pixel originale più vicino**. Si chiama anche **replication**, perché di fatto ogni pixel viene ripetuto più volte.

È il metodo più semplice e veloce. Siccome copia i valori senza sfumarli, il risultato è "a blocchi" e i bordi obliqui degli oggetti diventano a scalini. In uno zoom $2\times$ il 75% dei pixel va stimato, quindi l'effetto si nota.

![[Interazione e Multimedia/immagini/im021.jpg]]

Il fatto di copiare però è anche un pregio: **non introduce colori nuovi**. È quindi la scelta giusta quando i valori sono etichette e non intensità. Esempio: in una maschera dove 1 = persona, 2 = auto e 3 = strada, la media tra 1 e 3 darebbe 2, cioè "auto", che lì non c'è.

Va bene anche per le immagini geometriche, meno per le fotografie, che hanno bisogno di colori di transizione.

### Bilineare

Invece di scegliere un solo vicino, si fa una **media pesata dei 4 pixel più vicini**: più un pixel è vicino, più conta. Così tra un pixel scuro e uno chiaro si passa in modo graduale.

Il valore nel punto $(x,y)$ è

$$
v(x,y)=ax+by+cxy+d
$$

I 4 coefficienti $a,b,c,d$ si trovano scrivendo questa equazione per ognuno dei 4 pixel vicini (di cui si conosce il valore): si ottengono 4 equazioni in 4 incognite.

Il risultato è molto più morbido del nearest neighbor, ma un po' sfocato.

![[Interazione e Multimedia/immagini/im022.jpg]]

A differenza del nearest neighbor, crea **valori nuovi** che nell'originale non c'erano. Nonostante il nome **non è un'operazione lineare**, per via del termine $cxy$: è lineare solo muovendosi in orizzontale o in verticale.

**Come si calcola in pratica:** proprio per questo, invece di risolvere il sistema si fanno tre interpolazioni lineari. Chiamiamo $A,B$ i due pixel in alto e $C,D$ i due in basso:

1. riga in alto: $top=A+dx\,(B-A)$
2. riga in basso: $bot=C+dx\,(D-C)$
3. in verticale: $v=top+dy\,(bot-top)$

La formula $A+dx\,(B-A)$ si legge "parto da $A$ e percorro una frazione $dx$ della strada verso $B$": con $dx=0$ dà $A$, con $dx=1$ dà $B$, a metà dà la media.

Scritto in un'unica formula, ogni pixel ha un peso, e i pesi sommano a 1:

$$
v=(1-dx)(1-dy)A+dx(1-dy)B+(1-dx)dy\,C+dx\,dy\,D
$$

I pesi non sono mai negativi, quindi il risultato sta sempre tra il minimo e il massimo dei 4 vicini.

**Esercizio svolto:** siano $v(0,0)=10$, $v(2,0)=20$, $v(0,2)=30$, $v(2,2)=40$. Sostituendo in $v(x,y)=ax+by+cxy+d$:

$$
\begin{cases} d=10 \\ 2a+d=20 \\ 2b+d=30 \\ 2a+2b+4c+d=40 \end{cases}
$$

1. dalla prima $d=10$
2. dalla seconda $a=5$, dalla terza $b=10$
3. dalla quarta $10+20+4c+10=40$, quindi $c=0$

$$
v(x,y)=5x+10y+10
$$

La funzione vale per tutti i punti di quel blocco. Esempio: $v(0{,}5;\ 1)=2{,}5+10+10=22{,}5$.

### Bicubica

*Esame: raro*

La bilineare unisce i pixel con dei segmenti, e nei punti di giunzione l'andamento cambia di colpo. Con una **curva** il passaggio è più naturale, ma per sapere come curvare non bastano i due pixel accanto: bisogna guardare anche quelli dopo. Si usano quindi i **16 pixel più vicini** (un quadrato $4\times4$):

$$
v(x,y)=\sum^{3}_{i=0}\sum^{3}_{j=0}a_{ij}x^{i}y^{j}
$$

I coefficienti da trovare sono 16, quindi servono 16 equazioni, una per ogni pixel vicino.

In pratica si procede come nella bilineare, ma con 4 punti per direzione e curve cubiche al posto dei segmenti: prima si interpolano le 4 righe, poi i 4 valori ottenuti in verticale.

È più lenta, ma conserva meglio i dettagli e i bordi. È la tecnica standard nei programmi di fotoritocco come Adobe Photoshop e Corel Photopaint.

![[Interazione e Multimedia/immagini/im023.jpg]]

Alcuni pesi sono **negativi**, quindi il risultato può superare il massimo o scendere sotto il minimo dei valori di partenza (**overshoot**). Questo rende i bordi più nitidi, ma può creare un leggero alone.

### Confronto tra i tre metodi

![[Interazione e Multimedia/immagini/im024.jpg]]

### Valori ai bordi

*Esame: raro*

Sul bordo dell'immagine alcuni dei vicini necessari non esistono (ad esempio, per la bicubica servono 2 pixel per lato). Di solito quei pixel non vengono calcolati; se serve farlo, si copia la riga o la colonna adiacente per "inventare" i vicini mancanti.

![[Interazione e Multimedia/immagini/im025.jpg]]

Le soluzioni possibili sono quattro:

1. non calcolare i bordi e interpolare solo la zona centrale
2. interpolare con i soli vicini presenti
3. estendere l'immagine prima dei calcoli (**padding**): con zeri, replicando i bordi, per simmetria o in modo periodico
4. replicare le ultime righe e colonne **dopo** i calcoli

**Esempio:** zoom $2\times$ bilineare di una matrice $3\times3$. L'output deve essere $6\times6$.

$$
\begin{bmatrix}1&2&3\\4&5&6\\7&8&9\end{bmatrix}
$$

1. i valori noti si copiano nelle posizioni pari (contando da 0)
2. tra due noti sulla stessa riga si fa la media: $(1+2)/2=1{,}5$
3. tra due noti sulla stessa colonna si fa la media: $(1+4)/2=2{,}5$
4. al centro di quattro noti si fa la media dei quattro: $(1+2+4+5)/4=3$

Così però si riempie solo un blocco $5\times5$. Tra 3 valori noti in fila ci sono 2 spazi da riempire, e $3+2=5$: per l'ultima riga e l'ultima colonna mancano i vicini in basso e a destra. Replicandole (in grassetto) si arriva a $6\times6$:

| 1 | 1,5 | 2 | 2,5 | 3 | **3** |
| --- | --- | --- | --- | --- | --- |
| 2,5 | 3 | 3,5 | 4 | 4,5 | **4,5** |
| 4 | 4,5 | 5 | 5,5 | 6 | **6** |
| 5,5 | 6 | 6,5 | 7 | 7,5 | **7,5** |
| 7 | 7,5 | 8 | 8,5 | 9 | **9** |
| **7** | **7,5** | **8** | **8,5** | **9** | **9** |

## Zooming out

Per rimpicciolire un'immagine il problema è opposto: i valori non mancano, sono troppi. Per dimezzarla, ogni blocco di $2\times2$ pixel deve diventare un pixel solo, e bisogna decidere quale valore dargli.

### Decimazione

Da ogni blocco si **tiene un solo pixel** e si buttano gli altri. Per dimezzare, uno ogni quattro.

È velocissima, ma l'informazione dei pixel scartati si perde completamente: linee sottili possono sparire o diventare tratteggiate, a seconda di quali pixel capita di tenere.

![[Interazione e Multimedia/immagini/im026.jpg]]

### Media

Il nuovo pixel è la **media** dei pixel del blocco. Per dimezzare, la media di quattro.

Tutti i pixel contribuiscono, quindi una linea sottile non sparisce ma diventa più tenue. Il risultato è più fedele, anche se un po' più sfocato.

![[Interazione e Multimedia/immagini/im027.jpg]]

### Esempio e aliasing

$$
\begin{bmatrix}1&2&3&4\\5&6&7&8\\9&10&11&12\\13&14&15&16\end{bmatrix}\quad\text{decimazione: }\begin{bmatrix}1&3\\9&11\end{bmatrix}\quad\text{media: }\begin{bmatrix}3{,}5&5{,}5\\11{,}5&13{,}5\end{bmatrix}
$$

La decimazione non si limita a perdere dettagli, può anche crearne di **falsi** («Aliasing»). Esempio: un'immagine a colonne alternate nere e bianche, `0 255 0 255 …`.

- Con la **decimazione** si prendono sempre le colonne nere, e il risultato è tutto nero. Se le colonne fossero spostate di un pixel sarebbe tutto bianco.
- Con la **media** si ottiene un grigio uniforme (127,5), cioè quello che si vede guardando le righe da lontano.

Per questo, prima di ridurre un'immagine, conviene **sfocarla leggermente** (filtro passa-basso). La media fa proprio questo.

---

## Stima della qualità di un algoritmo

*Esame: esce spesso*

#### Domande d'esame

**Q1.** MSE tra originale e decompresso lossy ($l_2$) e lossless ($l_3$)?\
Risposta: **c. Con** $l_2$ **in generale** $\neq0$**, con** $l_3$ **sicuramente 0**.

**Q44.** MSE tra un'immagine e sé stessa?\
Risposta: **b. 0**.

**Q55.** PSNR se $MSE=S^2$?\
Risposta: **a. 0**. $10\log_{10}1=0$.

**Q64.** PSNR che tende a infinito: cosa si può dire con certezza?\
Risposta: **a. Le due immagini sono uguali**.

Tre algoritmi di zoom danno tre risultati diversi: qual è il migliore? Giudicare a occhio è soggettivo, quindi serve un numero che dica **quanto il risultato è diverso dall'originale**. I due metodi visti nel corso sono **full-reference**: per usarli serve avere l'immagine originale con cui confrontare.

### MSE (Mean Square Error)

È la **media degli errori al quadrato** tra i pixel delle due immagini:

1. per ogni pixel si fa la differenza tra l'immagine originale $A$ e quella modificata $B$
2. la si eleva al quadrato
3. si sommano tutti i risultati e si divide per il numero di pixel $m\cdot n$

$$
MSE=\frac{1}{m\cdot n}\sum_{x=1}^{m}\sum^{n}_{y=1}\big(A(x,y)-B(x,y)\big)^2
$$

**Più l'MSE è basso, più l'immagine è fedele.** Se le immagini sono identiche, MSE $=0$.

Il quadrato ha due effetti: rende tutti gli errori positivi, così non si annullano tra loro, e fa pesare di più quelli grandi. Si vede nell'esempio più sotto.

### PSNR (Peak Signal to Noise Ratio)

L'MSE da solo è difficile da interpretare: 100 è tanto o poco? Dipende da quanto possono valere i pixel. Su una scala fino a 255 è un errore moderato, su una scala fino a 15 è enorme. Il PSNR confronta quindi l'errore con il valore **più grande che un pixel può avere**:

$$
PSNR=10\log_{10}\left( \frac{S^{2}}{MSE} \right)
$$

dove $S$ è il **massimo valore possibile** di un pixel: ad esempio $S=255$ per immagini a 8 bit.

Si misura in **decibel (dB)**. L'MSE è al denominatore, quindi il verso si ribalta: **più il PSNR è alto, più l'immagine è fedele.** Se le immagini sono identiche, MSE $=0$ e il PSNR è infinito.

Indicativamente, sopra i 30–40 dB le differenze sono difficili da vedere a occhio. Come riferimento per l'esame si usa **35 dB**: sopra questo valore le differenze sono impercettibili. Per immagini che si somigliano il PSNR sta di solito tra 25 e 45 dB.

Una forma equivalente della formula è $PSNR=20\log_{10}\left(\dfrac{S}{\sqrt{MSE}}\right)$.

**Casi limite:**

- il PSNR tende a infinito **solo se** le due immagini sono identiche
- il caso peggiore è la differenza massima in ogni pixel (un'immagine nera e una bianca): $MSE=255^2$ e $PSNR=10\log_{10}(1)=0$

**L'effetto del quadrato:** con originale `100 100 100 100`, confrontiamo due risultati.

- `98 102 99 101`: differenze $-2,2,-1,1$, $MSE=10/4=2{,}5$, $PSNR\approx44{,}2$ dB
- `100 100 100 120`: differenze $0,0,0,20$, $MSE=400/4=100$, $PSNR\approx28{,}1$ dB

Senza il quadrato gli errori del primo si annullerebbero tra loro, e sembrerebbe perfetto. Con il quadrato, il secondo risulta molto peggiore anche se ha un solo pixel sbagliato: un errore grande pesa più di tanti piccoli.

**Esercizio d'esame** (itinere 6 dicembre 2022): calcolare il PSNR tra

$$
I=\begin{bmatrix}56&100\\60&0\end{bmatrix}\qquad I'=\begin{bmatrix}54&90\\65&1\end{bmatrix}
$$

1. differenze: $2,\ 10,\ -5,\ -1$
2. quadrati: $4,\ 100,\ 25,\ 1$, con somma $130$
3. $MSE=130/4=32{,}5$
4. $PSNR=10\log_{10}\left(\dfrac{255^2}{32{,}5}\right)\approx33{,}01$ dB

**Compressione:** queste misure servono anche a valutare i formati di file. Un formato **lossless** (PNG) restituisce l'immagine identica, quindi $MSE=0$. Un formato **lossy** (JPEG) scarta informazione, quindi $MSE>0$, e MSE e PSNR misurano quanto si è perso.

MSE e PSNR al variare della qualità JPEG (la linea rossa è a 35 dB):

![[Interazione e Multimedia/immagini/im028.png]]

### Requisito: stesse dimensioni

MSE e PSNR confrontano i pixel uno a uno, quindi le due immagini devono avere **le stesse dimensioni**. Ma allora come si valuta uno zoom, che le dimensioni le cambia per definizione? Si fa un giro completo: si rimpicciolisce l'originale (sub-sampling), lo si riporta alla dimensione di partenza (scaling) con l'algoritmo da valutare, e si confronta il risultato con l'originale.

![[Interazione e Multimedia/immagini/im029.png]]

### Limiti di MSE e PSNR

Sono facili da calcolare, ma guardano un pixel alla volta, mentre l'occhio guarda l'insieme. Il giudizio può quindi essere diverso:

- due immagini con difetti molto diversi possono avere lo **stesso MSE**: ad esempio una schiarita di 10 e una con rumore
- una traslazione di un solo pixel, invisibile a occhio, peggiora molto il PSNR

Una metrica più vicina alla percezione è la **SSIM**, che confronta luminanza, contrasto e struttura e vale 1 per immagini identiche.

**Immagini a colori:** si può calcolare un unico MSE su tutti e tre i canali, oppure calcolarlo solo sulla luminanza $Y$ (vedi «Spazi luminanza-crominanza»).

---

# Acquisizione dell'immagine

Quando la luce colpisce un oggetto, una parte viene assorbita e una parte viene riflessa. La luce riflessa è quella che vediamo, e determina il colore che percepiamo. Per ottenere un'immagine digitale, questa luce deve essere catturata da un **sensore** e trasformata in numeri.

![[Interazione e Multimedia/immagini/im030.png]]

## Il sensore

Un sensore è un materiale (di solito **silicio**) che, quando viene colpito dalla luce, produce una carica elettrica. Più luce arriva, più carica produce: misurare la luce diventa quindi misurare una carica.

Il segnale elettrico viene poi:

1. **amplificato**, perché è molto debole
2. **digitalizzato** da un convertitore analogico-digitale (**ADC**), che lo trasforma in un numero

![[Interazione e Multimedia/immagini/im031.png]]

Un sensore misura un punto solo, mentre un'immagine ne ha milioni. Ci sono tre modi di risolvere il problema: spostare un solo sensore, spostarne una fila, o metterne uno per ogni punto.

### Sensore singolo

C'è **un solo sensore**, che misura un punto alla volta. Per acquisire tutta l'immagine, il sensore viene spostato (o l'oggetto viene fatto ruotare) finché non ha coperto tutta la superficie.

È lo schema degli **scanner a tamburo**: lento, ma molto preciso.

![[Interazione e Multimedia/immagini/im032.png]]

### Sensori in linea

Una **fila di sensori** acquisisce una riga intera alla volta. Muovendo la fila (o l'oggetto) in direzione perpendicolare, si acquisiscono le righe una dopo l'altra.

È lo schema degli scanner piani: la luce che si vede scorrere sotto il vetro accompagna proprio la fila di sensori. Nelle **TAC** i sensori sono disposti ad **anello** attorno al paziente.

![[Interazione e Multimedia/immagini/im033.png]]

### Sensori a matrice

I sensori sono disposti su una **griglia**, uno per pixel, e acquisiscono tutta l'immagine in un colpo solo, senza muovere niente. È l'unico schema adatto a soggetti che si muovono.

È quello delle fotocamere digitali. Storicamente i più diffusi erano i sensori **CCD**; oggi quasi tutti i dispositivi usano sensori **CMOS**.

![[Interazione e Multimedia/immagini/im034.png]]

## CCD (Charge-Coupled Device)

**Come cattura la luce:** si può immaginare ogni cella come un secchio sotto la pioggia. I fotoni che la colpiscono liberano elettroni, che restano intrappolati nella cella (in una "buca di potenziale"). Più luce arriva, più elettroni si accumulano: la carica è **proporzionale alla luce ricevuta**.

**Saturazione e blooming:** anche il secchio più grande prima o poi si riempie. Ogni cella può contenere al massimo un certo numero di elettroni (**full-well capacity**), e se arriva troppa luce:

- la cella si riempie e il pixel **satura**: diventa bianco e non distingue più tra "tanta luce" e "tantissima luce"
- la carica in eccesso può traboccare nelle celle vicine, creando aloni chiari attorno alle zone luminose (**blooming**)

![[Interazione e Multimedia/immagini/im035.png]]

**Megapixel:** il numero di celle si misura in megapixel (milioni di pixel). Da solo non indica la qualità di una fotocamera: a parità di sensore, più celle vuol dire celle più piccole, che raccolgono meno luce. Contano quindi anche la dimensione delle celle, il rumore e la qualità dell'ottica.

**Come viene letta la carica:** al termine dell'esposizione le cariche vanno trasformate in numeri, ma il CCD ha una sola uscita. Le cariche devono quindi raggiungerla a turno.

1. Vengono spostate di cella in cella, una colonna alla volta, fino a un **registro di lettura** (come secchi d'acqua passati di mano in mano)
2. il registro viene letto un elemento alla volta attraverso **un unico amplificatore**
3. un convertitore A/D trasforma ogni carica in un valore digitale

![[Interazione e Multimedia/immagini/im036.png]]

![[Interazione e Multimedia/immagini/im037.png]]

Nei sensori **CMOS**, invece, ogni cella ha il suo amplificatore e può essere letta direttamente, senza spostare le cariche. Per questo sono più veloci e consumano meno. Il CCD ha però un vantaggio: passando tutte dallo stesso amplificatore, le cariche vengono trattate tutte allo stesso modo, e l'immagine è più uniforme.

|  | CCD | CMOS |
| --- | --- | --- |
| **Lettura** | le cariche passano di cella in cella fino a un'unica uscita | ogni pixel ha il suo amplificatore |
| **Punti di forza** | poco rumore, grande uniformità | veloci, economici, consumano poco |
| **Dove** | astronomia e applicazioni scientifiche | smartphone, fotocamere, visione artificiale |

**Rolling shutter:** molti CMOS leggono una riga alla volta. Se l'oggetto si muove velocemente, quando si leggono le ultime righe è già in un'altra posizione, e nella foto appare deformato.

**La prima fotocamera digitale** (1975) è di Steven Sasson, della Kodak: un CCD da $100\times100$ pixel in bianco e nero, 3,6 kg di peso e 23 secondi per registrare uno scatto.

---

# Color Filter Array e Bayer Pattern

*Esame: esce a volte*

#### Domande d'esame

**Itinere 5.** (Itinere 02/12/2025) Cosa accadrebbe togliendo il CFA?\
Risposta: **Non potrei scattare foto a colori**.

**Q22.** Cosa accadrebbe togliendo il CFA?\
Risposta: **c. Non potrei scattare foto a colori**.

**Q60.** Come si chiama la matrice di filtri sul sensore?\
Risposta: **d. Color Filter Array**.

**Il problema:** il sensore conta gli elettroni liberati dalla luce, quindi misura solo **quanta** luce arriva, non di che colore è. Da solo produrrebbe un'immagine in bianco e nero.

**La soluzione:** davanti a ogni cella si mette un piccolo **filtro colorato** che lascia passare un solo colore: rosso, verde o blu. Se la cella ha davanti un filtro rosso, la luce che misura è per forza quella rossa. La disposizione dei filtri sul sensore si chiama **Color Filter Array (CFA)**.

In questo modo però ogni pixel misura **un solo** dei tre valori R, G, B invece di tutti e tre. I due valori mancanti si stimano per **interpolazione** dai pixel vicini che hanno quei colori (questo processo si chiama **demosaicing**). In una fotografia, quindi, due terzi dei valori non sono misurati ma stimati, e la qualità finale dipende molto dal metodo di interpolazione usato.

![[Interazione e Multimedia/immagini/im038.png]]

Domanda d'esame: *"Cosa accadrebbe se togliessi il CFA da una fotocamera digitale?"* Ogni cella misurerebbe solo l'intensità, quindi si otterrebbero solo immagini in **scala di grigi**.

## Bayer pattern

*Esame: esce spesso*

#### Domande d'esame

**Q30.** Cos'è il Bayer pattern?\
Risposta: **d. Nessuna delle precedenti**. L'opzione b dice che il **rosso** è doppio: è il verde.

**Q57.** Formato delle immagini memorizzate in Bayer pattern?\
Risposta: **a. RAW**.

È il CFA più utilizzato, proposto da **Bryce Bayer** (Kodak) e brevettato nel **1976**. È formato da un blocco $2\times2$ ripetuto su tutto il sensore:

```txt
G R G R G R
B G B G B G
G R G R G R
B G B G B G
```

In ogni blocco ci sono **2 verdi, 1 rosso e 1 blu**: il 50% dei pixel è verde, il 25% rosso, il 25% blu. Il rapporto è quindi $R:G:B=1:2:1$, con i verdi sulle **diagonali** del blocco.

Un blocco ha 4 posti e i colori sono 3, quindi uno va ripetuto. Si ripete il verde perché l'occhio umano è **più sensibile al verde**: è il colore che contribuisce di più alla luminosità percepita, e conviene misurarlo con più precisione.

Esempio: un pixel con filtro rosso conosce solo R. Il suo valore di G si stima, ad esempio, come media dei 4 pixel verdi che lo circondano (sopra, sotto, a destra, a sinistra), e quello di B come media dei 4 pixel blu in diagonale.

### File RAW

I dati del sensore, prima di qualsiasi interpolazione, si salvano nei file **RAW**. È un'immagine **incompleta**: ogni pixel ha un solo colore. I valori possono superare 255, perché il numero di bit non è ancora stato ridotto a 8.

I fotografi lo usano proprio per questo: contiene tutto quello che il sensore ha misurato, e le scelte di elaborazione si possono fare dopo. Ogni marca ha il suo formato (CR3 Canon, NEF Nikon, ARW Sony…). Lo standard aperto è il **DNG** di Adobe.

## Demosaicing

*Esame: esce a volte*

#### Domande d'esame

**Q9.** Cos'è il demosaicking e come si realizza?\
Risposta: **c. Tramite interpolazione si ottiene un'immagine a colori da una fotocamera con CFA**.

**Q35.** Demosaicking: l'unica FALSA?\
Risposta: **c. Produce un'immagine in falsi colori**. Al contrario, li elimina.

È il passaggio che riempie i due colori mancanti di ogni pixel guardando i vicini. Si chiama anche **color interpolation**, perché il problema è lo stesso dell'«Interpolazione»: stimare valori che non sono stati misurati.

I dati grezzi formano una sola matrice: visualizzata così com'è sembra un'immagine in grigi con una trama a mosaico, perché celle vicine hanno filtri diversi. Il demosaicing elimina quella trama.

![[Interazione e Multimedia/immagini/im039.png]]

**Replication:** si copia il valore mancante da un pixel vicino di quel colore. È semplice, ma dà bordi a blocchi e colori sbagliati sui contorni, dove il vicino può appartenere a un altro oggetto.

![[Interazione e Multimedia/immagini/im040.png]]

**Bilineare:** si fa la media dei vicini di quel colore. Quali siano i vicini dipende da dove si trovano nel Bayer pattern: attorno a un rosso, ad esempio, i verdi stanno sui lati e i blu sugli angoli.

| Pixel | R | G | B |
| --- | --- | --- | --- |
| **Rosso** | noto | media dei 4 vicini sopra, sotto, destra, sinistra | media dei 4 vicini in diagonale |
| **Verde** | media dei 2 vicini rossi | noto | media dei 2 vicini blu |
| **Blu** | media dei 4 vicini in diagonale | media dei 4 vicini sopra, sotto, destra, sinistra | noto |

![[Interazione e Multimedia/immagini/im041.png]]

![[Interazione e Multimedia/immagini/im042.png]]

![[Interazione e Multimedia/immagini/im043.png]]

I contorni sono più morbidi, ma possono comparire frange colorate (**effetto zipper**): sul bordo tra due oggetti la media mescola colori che non c'entrano tra loro. I metodi **adattivi** lo evitano seguendo i bordi, cioè facendo la media solo lungo il contorno e non attraverso. Su una stessa immagine di prova: replication 25 dB, bilineare 30,5 dB, metodi adattivi circa 34–36 dB.

![[Interazione e Multimedia/immagini/im044.png]]

## La pipeline della fotocamera

Mettendo insieme i pezzi, dallo scatto al file succede questo:

1. il sensore con il CFA misura un colore per pixel
2. i dati grezzi formano il file **RAW**
3. il **demosaicing** ricostruisce i tre piani R, G, B
4. si ottiene l'immagine a colori (es. TIFF)
5. l'immagine viene compressa (es. JPEG)

![[Interazione e Multimedia/immagini/im045.png]]

## CFA nei sensori moderni

*Esame: raro*

Il Bayer pattern ha due limiti: celle sempre più piccole raccolgono poca luce, e uno schema così regolare favorisce il moiré. Le varianti moderne cercano di risolverli.

- **Quad Bayer:** ogni filtro copre un blocco di $2\times2$ pixel. Con poca luce i 4 pixel si sommano (**binning**), con molta luce si usa la piena risoluzione.
- **X-Trans** (Fujifilm): uno schema $6\times6$ meno regolare, che riduce moiré e falsi colori.
- **Foveon** (Sigma): non ha CFA. Tre strati di silicio sovrapposti misurano tutti e tre i colori in ogni pixel.

---

# Risoluzione

Definizione (slide): *"si dice risoluzione il numero di pixel per unità di misura"*. Dice quindi quanto sono **fitti** i pixel, e si misura in:

- ppi (pixel per pollice)
- dpi (punti per pollice)
- pixel per centimetro

Può anche essere espressa come numero di pixel su tutta l'immagine, in **megapixel**. In questo caso però dice solo quanti sono, non quanto sono fitti: gli stessi 2 megapixel sono nitidi su un telefono e sgranati su un maxischermo.

![[Interazione e Multimedia/immagini/im046.png]]

**ppi e dpi non sono la stessa cosa:** i **ppi** riguardano i pixel di un'immagine o di uno schermo, e un pixel può avere qualsiasi colore. I **dpi** riguardano i punti d'inchiostro di una stampante: ogni punto ha pochi colori, quindi per una tinta ne servono tanti. È il motivo per cui una stampante da 1200 dpi non stampa 1200 pixel per pollice. Nell'uso comune si dice dpi per entrambi. Per le conversioni: 1 pollice = 2,54 cm.

**Coppie di linee:** la risoluzione si può anche definire come il massimo numero di coppie di linee (una bianca e una nera) distinguibili per unità di distanza. Si contano le coppie perché una linea nera si distingue solo se accanto ce n'è una bianca. Se una linea è larga $W$, la coppia è larga $2W$ e ce ne sono $\frac{1}{2W}$ per unità. Esempio: con linee da 0,1 mm ci sono 5 coppie per mm.

**Più risoluzione non vuol dire più qualità:** conta anche lo strumento di acquisizione. Con una lente scadente, tanti pixel descrivono con precisione un'immagine sfocata. Inoltre un'immagine rende al meglio alla sua **risoluzione nativa**, altrimenti va interpolata.

## Risoluzione di apparecchiature di ripresa

Si conta quanti sensori ci sono per unità di lunghezza.

- **Scanner:** fino a circa $6400$ dpi ottici per gli scanner piani, di più per quelli dedicati alle pellicole
- **Fotocamere:** si indica il numero totale di sensori in megapixel
  - fotocamere professionali: 24-61 megapixel
  - smartphone: 12-200 megapixel (spesso combinati a 4 a 4 con il pixel binning)

## Risoluzione di apparecchiature di resa

Si conta quanti pixel vengono riprodotti per unità di lunghezza.

- **Stampanti:** 600-1200 dpi le laser; fino a 4800-5760 dpi le inkjet
- **Schermi:** pixel per pollice, oggi si va circa da 90 ppi a oltre 450 ppi

![[Interazione e Multimedia/immagini/im047.png]]

**Densità di uno schermo:** degli schermi si conosce la diagonale in pollici, quindi serve la diagonale in pixel, che si trova con il teorema di Pitagora. Con $L$ e $A$ in pixel:

$$
ppi=\frac{\sqrt{L^2+A^2}}{\text{diagonale}}
$$

Esempio: monitor Full HD ($1920\times1080$) da 24 pollici: $\sqrt{1920^2+1080^2}\approx2203$, diviso 24 fa circa 92 ppi.

## Risoluzione e stampa

Un file ha un certo numero di pixel ma nessuna dimensione in centimetri: la dimensione nasce quando si decide quanto fitti stamparli.

$$
\text{dimensione di stampa}=\frac{\text{pixel}}{\text{ppi}}
$$

Esempio: una foto da 24 megapixel ($6000\times4000$) a 300 ppi si stampa a $20\times13{,}3$ pollici, cioè circa $51\times34$ cm. A 150 ppi le dimensioni raddoppiano, ma i pixel sono più radi. Un poster si guarda da lontano, quindi gli bastano meno ppi.

Nella stampa tipografica si usano le **linee per pollice (lpi)** del retino: 75–100 per i quotidiani, 133–150 per le riviste, 200 e oltre per i libri d'arte. Regola pratica: servono circa il **doppio** dei ppi rispetto ai lpi.

## Risoluzioni standard

| Nome | Pixel | Megapixel |
| --- | --- | --- |
| VGA | 640 × 480 | 0,3 |
| HD (720p) | 1280 × 720 | 0,9 |
| Full HD (1080p) | 1920 × 1080 | 2,1 |
| QHD (1440p) | 2560 × 1440 | 3,7 |
| 4K UHD | 3840 × 2160 | 8,3 |
| 8K UHD | 7680 × 4320 | 33,2 |

Il 4K ha il doppio dei pixel del Full HD in ogni direzione, quindi **quattro** volte tanti in totale.

---

# L'occhio umano

L'occhio funziona come una fotocamera: c'è una lente che mette a fuoco e una superficie che registra la luce. Quella che ci interessa di più è proprio la superficie, la **retina**: la membrana che ricopre la parte posteriore dell'occhio e contiene coni e bastoncelli, i suoi "sensori".

![[Interazione e Multimedia/immagini/im048.png]]

## Coni e bastoncelli

*Esame: esce spesso*

#### Domande d'esame

**Q18.** Bastoncelli: l'unica VERA?\
Risposta: **d. Nessuna delle precedenti**. Sono più dei coni, servono alla visione scotopica e stanno in periferia.

**Q50.** Occhio umano: l'unica VERA?\
Risposta: **d. Nessuna delle precedenti**.

**Q69.** Occhio umano: l'unica FALSA?\
Risposta: **b. La maggior parte dei bastoncelli si trova nella fovea**.

L'occhio deve funzionare sia in pieno sole sia di notte, e un solo tipo di sensore non basterebbe. I **coni** servono per i colori e i dettagli, quando c'è luce. I **bastoncelli** servono per vedere con poca luce, ma senza colori.

|  | Coni | Bastoncelli |
| --- | --- | --- |
| **Quanti** | 6–7 milioni | 75–150 milioni |
| **Dove** | concentrati al centro, nella **fovea** | su tutta la retina, più densi in periferia |
| **Colore** | sensibili al colore | non lo distinguono, ma sono molto sensibili alla luce |
| **Dettaglio** | alto: nella fovea ogni cono ha la sua terminazione nervosa | basso: più bastoncelli condividono la stessa terminazione |
| **Visione** | **fotopica** (diurna) | **scotopica** (notturna) |

Le due righe su dettaglio e sensibilità sono collegate. Se più bastoncelli mandano il segnale alla stessa terminazione, i segnali deboli si sommano e si riesce a vedere anche con poca luce, ma il cervello non sa più da quale bastoncello arriva la luce, quindi si perde il dettaglio.

La tabella spiega anche due esperienze comuni: di notte i colori spariscono, perché lavorano solo i bastoncelli, e una stella debole si vede meglio guardando un po' di lato, perché nella fovea i bastoncelli mancano.

![[Interazione e Multimedia/immagini/im049.png]]

I coni sono di **tre tipi**, sensibili al rosso, al verde e al blu. È da qui che nasce l'idea di descrivere ogni colore con tre numeri (vedi «Teoria del tristimolo»).

L'immagine si forma **capovolta** sulla retina, ed è il cervello a raddrizzarla. Il **cristallino** è la lente dell'occhio: devia la luce nel punto giusto.

**Fovea:** è una regione di circa $1{,}5\times1{,}5$ mm, con circa $150\,000$ coni per mm². In totale:

$$
1{,}5\cdot1{,}5\cdot150\,000=337\,500\text{ coni}
$$

## Il modello pinhole

*Esame: esce a volte*

Mettendo un foglio davanti a un oggetto, sul foglio non si forma nessuna immagine: ogni suo punto riceve luce da tutto l'oggetto, e tutto si mescola. Per avere un'immagine bisogna fare in modo che ogni punto del foglio riceva luce da **un solo** punto della scena.

Il modo più semplice è una scatola chiusa con un forellino. Da ogni punto della scena passa solo il raggio diretto verso il foro, che prosegue dritto fino alla parete opposta. I raggi che vengono dall'alto finiscono in basso e viceversa: per questo l'immagine è capovolta.

La dimensione del foro è un compromesso:

- se è **troppo grande**, da ogni punto passano tanti raggi, ognuno diventa una macchia e l'immagine è sfocata
- se è **troppo piccolo**, passa poca luce e i raggi si sparpagliano (**diffrazione**)

Il raggio ottimale del foro è proporzionale a

$$
r\approx\sqrt{\lambda\cdot d}
$$

con $d$ distanza tra foro e sensore e $\lambda$ lunghezza d'onda della luce.

![[Interazione e Multimedia/immagini/im050.png]]

**Point Spread Function (PSF):** è la macchia che un singolo punto luminoso produce sul sensore. In un sistema perfetto sarebbe un punto, in uno reale è allargata. Se i punti luminosi sono tanti, le loro macchie **si sommano** (principio di sovrapposizione): conoscendo la macchia di un solo punto si sa quindi come viene trasformata qualsiasi immagine. La stessa idea torna nei filtri (vedi «Linearità e invarianza per traslazione»).

![[Interazione e Multimedia/immagini/im051.png]]

![[Interazione e Multimedia/immagini/im052.png]]

Se $f$ è la distanza tra foro e sensore, un punto della scena $(X,Y,Z)$ finisce in $x=f\frac{X}{Z}$, $y=f\frac{Y}{Z}$. Si divide per la distanza $Z$, quindi più un oggetto è lontano, più appare piccolo: è la prospettiva.

## Le lenti sottili

*Esame: esce a volte*

Il foro raccoglie troppa poca luce, e allargarlo sfoca l'immagine. Una lente risolve il problema: raccoglie **tanti** raggi dallo stesso punto, come un foro grande, ma li **devia** in modo che si ritrovino tutti in un punto, come con un foro piccolo. Una lente è **sottile** quando il diametro è molto maggiore dello spessore.

Definizione geometrica (slide), in due parti "speculari" l'una all'altra:

- *"raggi paralleli all'asse della lente sottile vengono concentrati in un unico punto detto FUOCO, posto a distanza F dalla lente"*
- *"raggi che si dipartono dal FUOCO vengono ri-trasmessi tutti paralleli nella direzione dell'asse della lente"*

*"Una lente sottile ha due fuochi equidistanti da essa"*, uno per lato. La distanza del fuoco dalla lente è la **distanza focale** $f$.

![[Interazione e Multimedia/immagini/im053.png]]

**Dove si forma l'immagine:** un punto dell'oggetto manda raggi in tutte le direzioni, ma per trovare dove si incontrano ne bastano due, i soli di cui la definizione ci dice il percorso: quello parallelo all'asse (deviato nel fuoco) e quello che passa per il fuoco (reso parallelo). Dove si incrociano si forma l'immagine del punto, e si dimostra che lì arrivano anche tutti gli altri. Se il sensore è più avanti o più indietro, i raggi lo colpiscono prima o dopo essersi incontrati, e l'immagine è **sfocata**.

![[Interazione e Multimedia/immagini/im054.png]]

### Equazione della lente sottile

*Esame: esce spesso*

#### Domande d'esame

**Q8.** Lente da 10 diottrie, oggetto a 1 m: a che distanza il sensore?\
Risposta: **a. 1/9 m**. $1/v=10-1=9$.

Dice a quale distanza dalla lente si forma l'immagine, cioè dove mettere il sensore:

$$
\frac{1}{u}+\frac{1}{v}=\frac{1}{f}
$$

- $u$ = distanza tra oggetto e lente
- $v$ = distanza tra lente e immagine
- $f$ = distanza focale

Con $f$ in metri, $\frac{1}{f}$ si misura in **diottrie**. Se l'oggetto è lontanissimo $\frac1u$ è quasi zero, quindi $v\approx f$: i raggi arrivano paralleli e si concentrano nel fuoco, come dice la definizione.

![[Interazione e Multimedia/immagini/im055.png]]

**Dimostrazione:** si chiamano $h$ e $k$ le due altezze della costruzione con i raggi (immagine e oggetto). L'idea è scrivere $h+k$ in due modi, uno per ogni lato della lente, e uguagliarli. Ci sono infatti due coppie di triangoli simili:

1. a sinistra della lente: $u:(h+k)=f:h$, quindi $h+k=\dfrac{uh}{f}$
2. a destra della lente: $v:(h+k)=f:k$, quindi $h+k=\dfrac{vk}{f}$
3. uguagliando le due si ottiene $uh=vk$, cioè $\dfrac{k}{u}=\dfrac{h}{v}$
4. si divide la prima per $u$: $\dfrac{h}{u}+\dfrac{k}{u}=\dfrac{h}{f}$
5. si sostituisce $\dfrac{k}{u}$ con $\dfrac{h}{v}$ e si divide tutto per $h$: si ottiene l'equazione

**Esercizio:** lente da 10 diottrie, oggetto a 1 m.

$$
\frac{1}{v}=\frac{1}{f}-\frac{1}{u}=10-1=9\implies v=\frac{1}{9}\text{ m}
$$

**Messa a fuoco:** la somma $\frac1u+\frac1v$ è fissa, quindi se l'oggetto si allontana ($u$ cresce), $v$ diminuisce e l'immagine non cade più sul sensore. Ci sono due modi per rimettere a fuoco:

- nella **fotocamera** si cambia la distanza tra lente e sensore (autofocus)
- nell'**occhio** la retina è ferma, quindi si cambia $f$: i muscoli modificano la curvatura del cristallino (**accomodazione**)

**Profondità di campo:** due oggetti a distanze diverse hanno $v$ diversi, quindi a rigore non possono essere a fuoco insieme. Se però sono entrambi molto più lontani di $f$, per tutti e due $v\approx f$ e le immagini cadono quasi sullo stesso piano. Se le distanze sono paragonabili a $f$ (indicativamente sotto le 30 volte la focale) non è possibile. Con focali lunghe la profondità di campo è più ridotta.

### Magnificazione

*Esame: esce spesso*

#### Domande d'esame

**Q32.** Relazione vera tra $f$, $m$, $u$?\
Risposta: **b.** $fm+f=um$.

**Q40.** Cosa rappresenta $m\cdot u$?\
Risposta: **c. La distanza tra lente e piano dell'immagine**.

**Q48.** Cosa rappresenta $\frac{m+1}{um}$?\
Risposta: **a. Il numero di diottrie**.

**Q85.** Cosa rappresenta $v/m$?\
Risposta: **c. La distanza tra lente e oggetto**.

Dice quanto è grande l'immagine rispetto all'oggetto. Con $h$ altezza dell'immagine e $k$ altezza dell'oggetto:

$$
m=\frac{h}{k}=\frac{v}{u}
$$

La seconda uguaglianza è il passo 3 della dimostrazione, $uh=vk$. È comoda perché le distanze di solito si conoscono, l'altezza dell'immagine no.

Combinandola con l'equazione della lente si ricava la focale:

1. si moltiplica l'equazione per $v$: $\dfrac{v}{u}+1=\dfrac{v}{f}$, cioè $m+1=\dfrac{v}{f}$
2. si sostituisce $v=u\,m$

$$
f=\frac{u\,m}{m+1}
$$

Nei quiz compaiono spesso espressioni con $m$, $u$, $v$ da riconoscere. Si ricavano tutte da queste due formule:

- $f\,m+f=u\,m$
- $\dfrac{m+1}{u\,m}=\dfrac{1}{f}$, il numero di **diottrie**
- $m\cdot u=v$, la distanza tra lente e immagine
- $\dfrac{v}{m}=u$, la distanza tra lente e oggetto

**Esempio 1:** un albero alto 15 m a 100 m di distanza, con 17 mm tra cristallino e retina. Sulla retina è alto $h=15\cdot\dfrac{0{,}017}{100}=2{,}55$ mm.

![[Interazione e Multimedia/immagini/im056.png]]

**Esempio 2:** un ragno a $u=1$ cm è fotografato con il sensore a $v=0{,}5$ cm, quindi $m=0{,}5$. Per avere la stessa magnificazione su una farfalla a 500 cm serve

$$
f=\frac{500\cdot0{,}5}{1{,}5}\approx166{,}7\text{ cm}
$$

Per ingrandire allo stesso modo un soggetto lontano serve quindi una focale molto lunga: è il teleobiettivo.

### Angolo di campo

È la parte di scena che entra nell'inquadratura:

$$
\text{angolo}=2\arctan\left(\frac{d}{2f}\right)
$$

con $d$ dimensione del sensore. A parità di sensore, focale corta = **grandangolo**, focale lunga = **teleobiettivo**. È come guardare da una finestra: allontanandosi (focale più lunga) si vede una porzione più stretta del panorama. A parità di focale, un sensore più piccolo è una finestra più piccola, e inquadra una zona più stretta (**crop factor**).

![[Interazione e Multimedia/immagini/im057.png]]

**Immagine virtuale:** con una lente d'ingrandimento l'oggetto sta a una distanza **minore della focale**. I raggi escono dalla lente senza incontrarsi, quindi l'immagine non si forma su un piano dietro la lente, ma l'occhio la vede ingrandita. Anche quella dello specchio è un'immagine virtuale.

---

# Campionamento e quantizzazione

Una scena reale ha infiniti punti, e in ogni punto la luminosità è un numero reale. Un computer non può memorizzare né l'una né l'altra cosa, quindi servono due scelte: **in quali punti misurare** (campionamento) e **con quali valori scrivere la misura** (quantizzazione).

Nella figura si segue la linea AB dell'immagine: il suo profilo continuo viene prima misurato solo in alcuni punti, poi ogni misura viene spostata sul livello più vicino.

![[Interazione e Multimedia/immagini/im058.png]]

Quanti campioni servono? Dipende dal segnale. Una parete bianca si descrive con una misura sola, una camicia a righe sottili ne richiede molte, perché tra una riga e l'altra il valore cambia di continuo. Se i campioni sono troppo pochi succedono due cose:

- si **perdono dettagli**. È grave, ma spesso si accetta per risparmiare memoria
- compaiono **dettagli che nell'originale non c'erano**. È peggio, perché guardando il risultato non ci si accorge che sono falsi: è l'«Aliasing»

## Nyquist rate

*Esame: esce spesso*

Per sapere quanti campioni bastano bisogna misurare quanto velocemente varia il segnale, e conta la sua parte **più veloce**: se si riesce a seguire quella, si segue anche tutto il resto.

Definizione (slide; Harry Nyquist, 1928): *"Si definisce Nyquist rate il doppio della più alta frequenza in un segnale continuo e limitato."*

**Perché il doppio?** Un'onda in un ciclo sale e scende. Con un solo campione per ciclo la si misura sempre alla stessa altezza, e sembra una linea piatta. Ne servono almeno due, uno per la parte alta e uno per quella bassa.

In pratica la frequenza più alta si trova così: si divide l'intervallo in 1, 2, 3… parti e ci si ferma quando dentro ogni parte il segnale è circa costante. Le parti sono allora grandi quanto il dettaglio più fine. Se ne servono $N$:

$$
\text{Nyquist rate}=2N
$$

## Teorema del campionamento

*Esame: esce spesso*

#### Domande d'esame

**Q53.** Segnale con frequenza massima 2000 Hz: frequenza di campionamento?\
Risposta: **c. Basta che superi i 4 kHz**.

**Q67.** Campionando a 5 kHz compare aliasing: cosa si sa?\
Risposta: **a. La frequenza massima di S supera 2,5 kHz**.

**Teorema di Shannon** (1949, slide): *"Se si raccolgono campioni con frequenza più alta del Nyquist rate il segnale può essere ricostruito FEDELMENTE in ogni suo punto!"*

Il risultato è sorprendente: anche se tra un campione e l'altro non si è misurato nulla, non si è perso nulla. Se il segnale non può variare più velocemente di così, tra due campioni vicini non può nascondere sorprese.

Il teorema dice "**più alta**", non "uguale": con esattamente due campioni per ciclo si potrebbero prendere proprio i due punti in cui l'onda passa per lo zero, e sembrerebbe di nuovo piatta.

Si usa nei due versi:

- la frequenza massima è 2000 Hz → bisogna campionare a più di 4000 Hz
- campionando a 5000 Hz compare aliasing → il segnale contiene frequenze oltre i 2500 Hz

**Esempio:** un quadro largo 720 pixel ha tratti spessi 4 e 6 pixel. Il dettaglio più fine è di 4 pixel, quindi $N=720/4=180$ e il Nyquist rate è $360$. Per vedere cosa cambia, basta chiedersi quanti campioni cadono su un tratto da 4 pixel:

| Campioni | Uno ogni | Campioni su un tratto da 4 pixel | Risultato |
| --- | --- | --- | --- |
| 360 | 2 pixel | sempre 2 | immagine fedele |
| 240 | 3 pixel | a volte 1, a volte 2 | tratti fini irregolari |
| 120 | 6 pixel | a volte 1, a volte nessuno | alcuni tratti spariscono, compaiono artefatti |

Il valore 240 si ottiene decidendo di trascurare i tratti fini: si considera solo quello da 6 pixel, $N=720/6=120$, e si raddoppia. I tratti da 4 pixel però nell'immagine ci sono ancora, e vengono rovinati.

![[Interazione e Multimedia/immagini/im059.png]]

![[Interazione e Multimedia/immagini/im060.png]]

## Aliasing

*Esame: esce spesso*

#### Domande d'esame

**Q13.** Aliasing: l'unica VERA?\
Risposta: **b. Si presenta se viene violato il teorema di Nyquist-Shannon**.

**Q20.** Aliasing: l'unica VERA?\
Risposta: **a. Dipende da un cattivo campionamento**.

Cosa succede sotto il Nyquist rate? Ci si aspetterebbe che i dettagli troppo fini semplicemente spariscano. Invece si **travestono**: *"le alte frequenze sono 'mascherate' da basse frequenze e trattate come tali"* (slide). Da qui il nome, da *alias*, falsa identità.

![[Interazione e Multimedia/immagini/im061.png]]

**Come nasce il travestimento.** Prendiamo un'onda a 9 Hz campionata a 10 Hz (ne servirebbero più di 18).

1. Tra un campione e il successivo passa $1/10$ di secondo, e l'onda fa $0{,}9$ cicli.
2. Dal campione non si vede quanti cicli sono passati, ma solo a che punto del ciclo si è. Aver fatto $0{,}9$ cicli in avanti o $0{,}1$ all'indietro è la stessa cosa.
3. Lo sfasamento è quindi di $0{,}1$ cicli per campione: dopo 10 campioni, cioè 1 secondo, si è accumulato un ciclo intero.

L'onda a 9 Hz produce gli stessi campioni di un'onda a 1 Hz, e a partire da quelli non c'è modo di distinguerle. In generale, un segnale di frequenza $f$ campionato a $f_c$ appare a

$$
f_{app}=|f-k\cdot f_c|
$$

con $k$ intero scelto in modo che il risultato stia tra $0$ e $f_c/2$. Nell'esempio $|9-10|=1$ Hz.

![[Interazione e Multimedia/immagini/im062.png]]

Il danno avviene **nel campionamento**, non nella quantizzazione, e dopo non si può più rimediare. Per questo l'**anti-aliasing** si fa **prima** di campionare: si sfoca leggermente il segnale, così i dettagli troppo fini spariscono invece di travestirsi. Si perde un po' di nitidezza, ma non si creano dettagli falsi.

![[Interazione e Multimedia/immagini/im063.png]]

### Effetto Moiré

*Esame: esce a volte*

È lo stesso fenomeno, ma nello spazio. Fotografando una camicia a righe sottili si sovrappongono due griglie regolari: le righe del tessuto e i pixel del sensore. Se hanno un passo quasi uguale, in alcuni punti coincidono e in altri no, e il passaggio dall'uno all'altro caso è lento. Si vedono così **bande larghe** che sulla camicia non esistono.

I conti sono quelli di prima: 9 righe ogni 10 pixel danno una sola banda ogni 10 pixel. Lo stesso succede se le griglie hanno passo uguale ma sono leggermente inclinate.

![[Interazione e Multimedia/immagini/im064.png]]

![[Interazione e Multimedia/immagini/im065.png]]

### Alias temporale

È ancora lo stesso fenomeno, ma nel tempo: nei film la ruota di un carro sembra girare al contrario (**wagon wheel**).

Supponiamo che la ruota faccia un giro in 26 fotogrammi e di tenerne uno ogni 25. Tra due immagini la ruota fa $25/26$ di giro, cioè le manca $1/26$ per completarlo. L'occhio sceglie lo spostamento più piccolo, e vede la ruota tornare indietro di $1/26$.

## Quantizzazione

Scelti i punti, resta da scrivere il valore misurato in ognuno. Il sensore è analogico e fornisce numeri reali: la quantizzazione li arrotonda a un numero finito di livelli.

Conservare infinite cifre non servirebbe comunque, perché le misure contengono sempre del **rumore**, dovuto a difetti del sensore o alla temperatura. Nei CCD ci sono correnti parassite anche a obiettivo chiuso (**dark current**).

**Procedura** per quantizzare $[a,b]$ su $n$ livelli. L'intervallo si taglia in $n$ fette, e tutti i valori di una fetta diventano lo stesso numero:

1. si fissano $n+1$ soglie $t_0=a<t_1<\dots<t_n=b$
2. un valore $x$ va nel livello $k$ se $t_k\le x<t_{k+1}$ (il valore $b$ va nell'ultimo livello)
3. a ogni livello si assegna un valore rappresentativo $Q_k$

![[Interazione e Multimedia/immagini/im066.png]]

In memoria non si scrive $Q_k$ ma solo l'etichetta $k$, quindi per $N$ livelli bastano

$$
B=\log_2(N)\text{ bit}
$$

Con 4 livelli servono 2 bit, con 256 ne servono 8.

Due valori finiti nella stessa fetta non si distinguono più: la differenza tra valore vero e rappresentativo è l'**errore di quantizzazione**. Con più livelli le fette sono più sottili e l'errore diminuisce, ma non si annulla. Con pochi livelli si vede a occhio: le sfumature diventano macchie piatte.

![[Interazione e Multimedia/immagini/im067.png]]

Resta da decidere **dove** mettere le soglie, e qui ci sono due possibilità.

### Quantizzazione uniforme

Le fette sono tutte **larghe uguali**. Per passare da $N$ a $K$ livelli si prende la parte intera di

$$
L'=\frac{L\cdot K}{N}
$$

Da 256 a 8 livelli ogni fetta contiene $256/8=32$ valori: quelli da 0 a 31 diventano 0, quelli da 32 a 63 diventano 1, e così via. Infatti $30\cdot8/256=0{,}94\to0$ e $32\cdot8/256=1$.

È la scelta più semplice, ma non la migliore per l'occhio, che nota le differenze tra toni scuri molto più di quelle tra toni chiari (vedi «Intensità percepita»). Qui tutti i toni da 0 a 31 vengono confusi in uno solo.

### Quantizzazione non uniforme

Conviene quindi fare fette **strette nei toni scuri** e **larghe in quelli chiari**. È quello che fanno scanner e fotocamere, con una scala **logaritmica** come la risposta dell'occhio:

$$
L'=\frac{\log_2(L)\cdot K}{\log_2(N)}
$$

Si prende la parte intera del logaritmo, e per $L=0$ si pone $L'=0$. Con $N=256$ e $K=8$ la formula diventa $L'=\lfloor\log_2(L)\rfloor$, e ogni fetta è larga il doppio della precedente:

| Valori di $L$ | 0–1 | 2–3 | 4–7 | 8–15 | 16–31 | 32–63 | 64–127 | 128–255 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $L'$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |

I toni da 0 a 31, che prima avevano un solo livello, ora ne hanno 5. In cambio tutta la metà chiara, da 128 a 255, ne ha uno solo.

![[Interazione e Multimedia/immagini/im068.png]]

![[Interazione e Multimedia/immagini/im069.png]]

---

# Il colore

*Esame: esce a volte*

La luce è un'onda elettromagnetica, e ogni colore corrisponde a una diversa **lunghezza d'onda**. Onde radio, raggi X e luce sono lo stesso fenomeno: cambia solo la lunghezza d'onda, e l'occhio umano ne vede solo una piccola parte, la **luce visibile**, che va da circa **400 nm** (violetto) a circa **700 nm** (rosso). Sotto ci sono gli ultravioletti, sopra gli infrarossi.

Le slide indicano un intervallo un po' più largo, **380–780 nm**. 400–700 nm è la parte in cui l'occhio è davvero sensibile.

Nel 1666 **Newton** fece passare la luce bianca in un prisma e ottenne tutti i colori dal violetto al rosso: la luce bianca quindi non è un colore "puro", ma una **miscela** di onde diverse.

Lunghezza d'onda e frequenza sono inversamente proporzionali: $\lambda\cdot f=c$, con $c$ velocità della luce.

![[Interazione e Multimedia/immagini/im070.png]]

![[Interazione e Multimedia/immagini/im071.png]]

**Il colore di un oggetto** è dato dalla luce che l'oggetto **riflette**. Una foglia illuminata dal sole riceve tutte le lunghezze d'onda, ne assorbe la maggior parte e ci rimanda il resto:

- se un oggetto riflette tutte le lunghezze d'onda appare **bianco**, se le assorbe quasi tutte **nero**
- se riflette soprattutto quelle tra 500 e 570 nm appare **verde**

**Come si descrive una luce:** le tre grandezze vanno dalla più fisica alla più soggettiva.

- **Radianza:** l'energia totale emessa dalla sorgente, in watt
- **Luminanza:** l'energia che l'osservatore **percepisce**, in lumen
- **Brillantezza:** la sensazione soggettiva di luminosità, che in pratica non si può misurare

Esempio: una sorgente infrarossa può avere una radianza altissima e luminanza quasi zero, perché non la vediamo.

La luce **acromatica** ha solo l'intensità (dal nero al bianco), quella **cromatica** ha anche un colore.

## Teoria del tristimolo

*Esame: esce a volte*

Lo spettro di una luce è complicato: un valore di energia per ogni lunghezza d'onda. L'occhio però ha solo tre tipi di coni, quindi di tutto lo spettro al cervello arrivano **tre numeri**. Da qui l'idea che bastino tre colori per ottenere tutti gli altri.

| Cono | Sensibile a | Picco |
| --- | --- | --- |
| **S** (*short*) | onde corte, blu | 445 nm |
| **M** (*middle*) | onde medie, verde | 535 nm |
| **L** (*long*) | onde lunghe, rosso | 575 nm |

Circa il 65% dei coni è sensibile al rosso, il 33% al verde e solo il 2% al blu.

![[Interazione e Multimedia/immagini/im072.png]]

**Teoria del tristimolo** (Young, 1802): tutti i colori si ottengono mescolando tre colori fondamentali in proporzioni diverse. È vera solo **in prima approssimazione**: le curve dei coni si sovrappongono, quindi non si può stimolare un cono senza stimolare un po' anche gli altri. Con tre primari fissi alcuni colori visibili restano fuori (vedi «Color gamut»).

Nel **1931** la **CIE** ha fissato i tre primari standard: rosso **700 nm**, verde **546,1 nm**, blu **435,8 nm**. Corrispondono solo all'incirca ai picchi dei coni, misurati più tardi.

## Misurare il colore

Per il peso c'è la bilancia, ma una scala fisica del colore non esiste, perché il colore è una **percezione**. Dipende dalla luce, dall'oggetto e dall'osservatore, e basta cambiare uno dei tre perché cambi il risultato. Lo stesso colore può apparire diverso se cambiano:

- la **sorgente** luminosa (sole, lampada, neon)
- l'**osservatore**
- le **dimensioni**: su grandi superfici sembra più vivace (effetto area)
- lo **sfondo** (effetto contrasto)
- la **direzione** da cui si guarda, come nelle vernici metallizzate

**Valori di tristimolo:** per misurare il colore si imita l'occhio. Si prende lo spettro della luce $L(\lambda)$ e lo si pesa con tre curve di sensibilità, una per ogni valore: le lunghezze d'onda a cui la curva è più sensibile contano di più, e l'integrale le somma tutte.

$$
X=\int_{380}^{780}L(\lambda)\,\bar x(\lambda)\,d\lambda\qquad Y=\int_{380}^{780}L(\lambda)\,\bar y(\lambda)\,d\lambda\qquad Z=\int_{380}^{780}L(\lambda)\,\bar z(\lambda)\,d\lambda
$$

Si ottengono tre numeri $X,Y,Z$. La $Y$ misura la **luminanza**.

![[Interazione e Multimedia/immagini/im073.png]]

Siccome contano anche luce e osservatore, una misura ha senso solo se si dichiarano entrambi:

- l'**illuminante**, cioè la luce usata. Il più comune è **D65**, la luce media del giorno
- l'**osservatore standard**: **CIE 1931** (campo di 2°, oggetti piccoli) o **CIE 1964** (campo di 10°, grandi superfici)

**Strumenti:**

- **colorimetro:** ha tre sensori che simulano i tre coni; è portatile
- **spettrofotometro:** misura tutto lo spettro riflesso; è molto più accurato

## Sintesi additiva e sottrattiva

*Esame: esce spesso*

#### Domande d'esame

**Q52.** Sintesi sottrattiva: sovrapponendo ciano, magenta e giallo?\
Risposta: **a. Nero**.

**Q68.** Sintesi additiva: massimizzando R, G e B?\
Risposta: **c. Bianco**.

**Q71.** Spazio usato nella sintesi sottrattiva?\
Risposta: **b. CMY**.

**Q87.** Su cosa si basa lo spazio CMY?\
Risposta: **b. Sintesi sottrattiva**.

Puntando una torcia rossa e una verde sullo stesso muro si ottiene il giallo, ma mescolando tempera rossa e verde viene un marrone scuro. I due casi sono opposti: le **luci** si aggiungono, quindi più ne sommo e più vado verso il bianco. Gli **inchiostri** invece assorbono, quindi più ne sovrappongo, più luce tolgo e più vado verso il nero.

**Sintesi additiva (RGB):** si parte dal buio e si sommano luci. È quella di monitor e televisori.

- $R+G=$ giallo
- $R+B=$ magenta
- $G+B=$ ciano
- $R+G+B=$ **bianco**; nessuna luce = nero

**Sintesi sottrattiva (CMY):** si parte dal foglio bianco e si sovrappongono filtri o inchiostri, e ognuno **assorbe** una parte della luce. È quella della stampa.

- giallo + magenta = rosso
- giallo + ciano = verde
- magenta + ciano = blu
- giallo + magenta + ciano = **nero**

Queste combinazioni non vanno imparate a memoria, basta chiedersi cosa **toglie** ogni inchiostro: il giallo toglie il blu, il magenta toglie il verde, il ciano toglie il rosso. Con giallo e magenta spariscono blu e verde, quindi resta il rosso.

I primari di una sintesi sono i secondari dell'altra.

![[Interazione e Multimedia/immagini/im074.png]]

**Colori complementari:** due colori la cui somma (additiva) dà il bianco. Sono **giallo–blu**, **magenta–verde** e **ciano–rosso**, cioè proprio le coppie di prima: un filtro assorbe il proprio complementare. Quello giallo toglie il blu e lascia passare rosso e verde.

**CMYK:** nella realtà gli inchiostri non sono puri e la loro somma dà un marrone scuro. Per questo nella stampa si aggiunge il nero (**K**).

## Spazio CIE XYZ e diagramma cromatico

*Esame: esce spesso*

#### Domande d'esame

**Itinere scritto.** (Itinere 02/12/2025, parte scritta) Spazio XYZ, formule fisiche, diagramma CIE, $(10,20,30)\to xyz$, differenza tra L\*a\*b\* e XYZ, $\Delta E$ tra $C_1=(10,-20,30)$ e $C_2=(11,-21,28)$.\
Risposta: $x\approx0{,}167$, $y\approx0{,}333$, $z=0{,}5$; $\Delta E=\sqrt{1+1+4}=\sqrt6\approx2{,}45$. Per la teoria vedi anche valori di tristimolo e L\*a\*b\*.

**Itinere 6.** (Itinere 02/12/2025) Relazione vera tra xyz e XYZ?\
Risposta: $x=1-y-z$. Perché $x+y+z=1$.

**Q12.** Relazione vera tra xyz e XYZ?\
Risposta: **a.** $y(X+Y+Z)=Y$.

**Q72.** Relazione vera tra xyz e XYZ?\
Risposta: **c.** $x(X+Y+Z)=X$.

**Q47.** In quale spazio la somma delle componenti è sempre 1?\
Risposta: **b. xyz**.

I valori $X,Y,Z$ formano lo **spazio CIE 1931**. Si basa sulla teoria del tristimolo e si ottiene da RGB con una trasformazione **lineare** (una matrice $3\times3$).

In questi tre numeri sono mescolate due informazioni: che colore è e quanto è luminoso. Se raddoppio la luce, $X$, $Y$ e $Z$ raddoppiano tutti, ma il colore è lo stesso. Per separarle si guardano quindi solo le **proporzioni**, dividendo ogni valore per la somma:

$$
x=\frac{X}{X+Y+Z}\qquad y=\frac{Y}{X+Y+Z}\qquad z=\frac{Z}{X+Y+Z}
$$

La somma è sempre 1, $x+y+z=1$, quindi ne bastano due: $z=1-(x+y)$.

**Esempio** (itinere 7 dicembre 2021): per $(X,Y,Z)=(10,20,30)$ la somma è 60, quindi $x=\frac{10}{60}\approx0{,}167$, $y=\frac{20}{60}\approx0{,}333$, $z=\frac{30}{60}=0{,}5$.

**Diagramma cromatico:** bastando due numeri, tutti i colori si possono disegnare su un piano. È il grafico di $y$ in funzione di $x$, e ha la forma di un ferro di cavallo. Mostra tinta e saturazione, ma non la luminosità, che è stata tolta con la divisione.

- sul **bordo curvo** ci sono i colori puri, completamente saturi
- il punto $x=y=\frac13$ è il **bianco**, con saturazione zero: i tre valori sono in parti uguali
- sul **segmento** tra due colori ci sono tutti quelli che si ottengono mescolandoli
- dentro il **triangolo** tra tre colori ci sono tutti quelli che si ottengono mescolando quei tre

![[Interazione e Multimedia/immagini/im075.png]]

**Il difetto:** XYZ **non è percettivamente uniforme**. Due spostamenti uguali nel diagramma non corrispondono a due differenze percepite uguali: tra i verdi uno spostamento piccolo quasi non si nota, tra i blu cambia molto il colore. La distanza tra due punti quindi non dice quanto due colori ci sembrano diversi.

### Color gamut

*Esame: raro*

Il **gamut** è l'insieme dei colori che un dispositivo può produrre. Un monitor mescola tre primari, quindi per quanto visto sopra il suo gamut è il **triangolo** che li ha come vertici nel diagramma CIE.

Il ferro di cavallo ha un bordo curvo, e nessun triangolo con i vertici al suo interno può coprirlo tutto: quindi **non tutti i colori si ottengono da R, G e B**. Il gamut di una stampante è ancora più piccolo di quello di un monitor: per questo alcuni colori molto accesi visti a schermo non si riescono a stampare.

![[Interazione e Multimedia/immagini/im076.png]]

## Spazio CIE L\*a\*b\*

*Esame: esce spesso*

#### Domande d'esame

**Q81.** L\*a\*b\*: l'unica FALSA?\
Risposta: **d. Si ottiene da RGB con una trasformazione lineare**.

Nasce nel **1976** per correggere il difetto di XYZ. Qui la **distanza** tra due colori corrisponde a quanto li **vediamo** diversi.

- $L^*$ = luminosità, da 0 (nero) a 100 (bianco)
- $a^*$ = asse verde (−) ↔ rosso (+)
- $b^*$ = asse blu (−) ↔ giallo (+)

Gli assi mettono agli estremi colori che l'occhio percepisce come **opposti**: esiste un giallo rossastro, ma nessuno ha mai visto un giallo bluastro. $L^*$ porta la luminanza, $a^*$ e $b^*$ la crominanza; con $a^*=b^*=0$ si ha un grigio. Lo spazio si rappresenta come una **sfera**, con $L^*$ sull'asse verticale.

![[Interazione e Multimedia/immagini/im077.png]]

Si ottiene da XYZ con una trasformazione **non lineare**, dove $X_n,Y_n,Z_n$ sono i valori del bianco di riferimento:

$$
L^*=116\left(\frac{Y}{Y_n}\right)^{1/3}-16
$$

$$
a^*=500\left[\left(\frac{X}{X_n}\right)^{1/3}-\left(\frac{Y}{Y_n}\right)^{1/3}\right]\qquad b^*=200\left[\left(\frac{Y}{Y_n}\right)^{1/3}-\left(\frac{Z}{Z_n}\right)^{1/3}\right]
$$

La radice cubica imita la risposta non lineare dell'occhio: come il logaritmo, allarga le differenze tra i toni scuri e stringe quelle tra i chiari. Le formule valgono per rapporti maggiori di circa 0,01; sotto si usa un tratto lineare. Si controlla facilmente che il bianco ($Y=Y_n$) dà $L^*=116-16=100$.

È **percettivamente uniforme** e **indipendente dal dispositivo**, quindi si usa per far corrispondere i colori tra monitor, scanner e stampanti.

### Differenza di colore ΔE

Siccome in $L^*a^*b^*$ le distanze hanno un significato, la differenza tra due colori è semplicemente la loro distanza euclidea:

$$
\Delta E=\sqrt{(\Delta L^*)^2+(\Delta a^*)^2+(\Delta b^*)^2}
$$

Un $\Delta E$ di circa 1 è appena percepibile.

![[Interazione e Multimedia/immagini/im078.png]]

**Esempi d'esame:**

- $(10,20,30)$ e $(10,22,31)$: $\Delta E=\sqrt{0+4+1}=\sqrt5\approx2{,}24$
- $(10,20,30)$ e $(11,21,31)$: $\Delta E=\sqrt{1+1+1}=\sqrt3\approx1{,}73$
- $(40,50,60)$ e $(42,52,62)$: $\Delta E=\sqrt{4+4+4}=\sqrt{12}\approx3{,}46$

## Metameri e modello del pittore

*Esame: esce a volte*

Se di uno spettro intero al cervello arrivano solo tre numeri, si perde informazione: due luci fisicamente diverse possono dare gli stessi tre numeri e sembrare quindi **dello stesso colore**.

Definizione (slide): *"Spettri diversi possono produrre colori eguali: coppie di spettri con questa reciproca proprietà si chiamano metameri."*

È una fortuna: un monitor non deve riprodurre lo spettro di un limone, gli basta un suo metamero fatto di rosso e verde.

![[Interazione e Multimedia/immagini/im079.png]]

Tra tutti i metameri di uno spettro ce n'è sempre uno molto semplice: un livello costante $e_{media}$ su tutte le lunghezze d'onda, più un solo picco $e_{picco}$. Il livello costante contiene tutte le onde in parti uguali, quindi è luce bianca; il picco aggiunge il colore. Ne derivano tre grandezze facili da interpretare:

- la posizione del picco dà la **tinta**
- la **saturazione**, cioè quanto il colore è puro, è

$$
S=\frac{e_{picco}-e_{media}}{e_{picco}+e_{media}}
$$

- $e_{media}$ dà la **luminosità** (o valore)

Se non c'è luce bianca ($e_{media}=0$) si ha $S=1$, colore puro. Se il picco non sporge ($e_{picco}=e_{media}$) si ha $S=0$, un grigio.

![[Interazione e Multimedia/immagini/im080.png]]

**Modello del pittore:** un pittore fa la stessa cosa con i tubetti. Parte da un colore puro, lo schiarisce con il bianco e lo scurisce con il nero. Per ogni tinta si disegna quindi un triangolo con vertici **colore puro**, **bianco** e **nero**. Tra colore puro e bianco ci sono le versioni schiarite, tra colore puro e nero quelle scurite, tra bianco e nero i grigi.

![[Interazione e Multimedia/immagini/im081.png]]

## Spazio HSV

*Esame: esce a volte*

#### Domande d'esame

**Itinere 7.** (Itinere 02/12/2025) Su cosa si basa HSV?\
Risposta: **Sul modello del pittore**.

**Q21.** Su cosa si basa HSV?\
Risposta: **b. Modello del pittore**.

**Q42.** Spazio con geometria conica (CMY, RGB, L\*a\*b\*)?\
Risposta: **d. Nessuna delle precedenti**. Il cono è HSV, che non è tra le opzioni.

Ogni triangolo del pittore vale per una tinta sola, ma il lato dei grigi è uguale per tutti. Si possono quindi attaccare i triangoli di tutte le tinte lungo quel lato, come una girandola. La forma che si ottiene è una **piramide a base esagonale**, cioè una geometria **conica**, e le coordinate sono:

- **H** (*hue*, tinta): l'angolo, cioè quale triangolo. Rosso 0°, giallo 60°, verde 120°, ciano 180°, blu 240°, magenta 300°
- **S** (saturazione): la distanza dall'asse, da 0 (grigio) a 1 (colore puro)
- **V** (valore): l'altezza, da 0 (nero) al massimo

![[Interazione e Multimedia/immagini/im082.png]]

![[Interazione e Multimedia/immagini/im083.png]]

Se $S=0$ si è sull'asse, dove il colore è un grigio: $R=G=B$ e la tinta non è definita.

**Da RGB a HSV:** la trasformazione **non è lineare**. Con $R,G,B$ tra 0 e 1, $M$ il massimo e $m$ il minimo dei tre:

$$
V=M\qquad S=\frac{M-m}{M}
$$

$$
H=\begin{cases}60°\cdot\dfrac{G-B}{M-m} & \text{se } M=R\\[2mm] 60°\cdot\left(2+\dfrac{B-R}{M-m}\right) & \text{se } M=G\\[2mm] 60°\cdot\left(4+\dfrac{R-G}{M-m}\right) & \text{se } M=B\end{cases}
$$

Se $M=0$ si pone $S=0$; se $H$ è negativo si aggiungono 360°.

La formula di $H$ sembra complicata ma si legge così: il canale più grande dice vicino a quale primario siamo (rosso 0°, verde $60°\cdot2=120°$, blu $60°\cdot4=240°$), e la differenza tra gli altri due dice da che parte spostarsi.

Esempio: per $(200,100,50)$ il massimo è il rosso, quindi si parte da 0° e ci si sposta verso il verde: $H=60°\cdot\frac{50}{150}=20°$, un arancione. Poi $S=\frac{150}{200}=0{,}75$ e $V=\frac{200}{255}\approx0{,}78$.

**Pro:** è intuitivo ("un rosso scuro e poco saturo") e separa la tinta dalla luminosità.

**Contro:** non è lineare, la tinta salta da 359° a 0°, la scelta della piramide e dei sei colori base è arbitraria, non è percettivamente uniforme.

**HSI** è una variante che al posto di $V$ usa l'intensità media $I=\frac{R+G+B}{3}$.

### Sistema di Munsell

È stato il primo a disporre i colori in **tre dimensioni**: tinta (H) lungo la circonferenza, valore (V) in verticale da 0 a 10, croma (C) dal centro verso l'esterno. Munsell non partì da una formula, ma chiese alle persone quali colori sembrassero equidistanti. I passi sono quindi percettivamente uniformi, e per questo il solido è **irregolare**: alcune tinte arrivano a croma più alti di altre.

![[Interazione e Multimedia/immagini/im084.png]]

## Spazi RGB e CMY

*Esame: esce a volte*

#### Domande d'esame

**Q5.** Spazio con geometria cubica?\
Risposta: **b. RGB**.

**Q46.** CMY di $(128,128,128)$?\
Risposta: **a.** $(127,127,127)$.

Uno **spazio di colore** è un sistema di coordinate, di solito a tre dimensioni, in cui **ogni colore è un punto**.

**RGB** ha tre assi, uno per primario, e ognuno va da 0 a 255: il risultato è un **cubo**.

- il nero è nell'origine $(0,0,0)$, il bianco nel vertice opposto $(255,255,255)$
- sulla diagonale tra i due, dove $R=G=B$, ci sono i **grigi**
- gli altri vertici sono rosso, verde, blu, ciano, magenta e giallo

![[Interazione e Multimedia/immagini/im085.png]]

Con 8 bit per canale ci sono $2^{24}=16\,777\,216$ colori (**true color**). In esadecimale si scrive `#RRGGBB`: ad esempio `#FF8000` è $(255,128,0)$, un arancione.

**Pro:** semplice, è come funzionano sensori e monitor, è lo standard di fatto.

**Contro:** poco intuitivo (chi saprebbe dire i tre valori del marrone?), la luminosità è mescolata nei tre canali, non è percettivamente uniforme, dipende dal dispositivo.

**CMY** è il suo complementare: invece di dire quanta luce c'è, dice quanta ne viene **tolta** al bianco. È anch'esso un cubo, con il bianco nell'origine:

$$
C=255-R\qquad M=255-G\qquad Y=255-B
$$

| Colore | RGB | CMY |
| --- | --- | --- |
| Grigio | (128, 128, 128) | (127, 127, 127) |
| Giallo | (255, 255, 0) | (0, 0, 255) |
| Ciano | (0, 255, 255) | (255, 0, 0) |
| Bianco | (255, 255, 255) | (0, 0, 0) |

**Da CMY a CMYK:** la parte che i tre inchiostri hanno in comune è grigia, quindi conviene stamparla direttamente con il nero. Con i valori tra 0 e 1 si estrae $K=\min(C,M,Y)$ e lo si toglie dagli altri, ad esempio $C'=\dfrac{C-K}{1-K}$ (se $K<1$).

### Colori sicuri per il web

*Esame: esce a volte*

Quando gli schermi gestivano al massimo 256 colori, lo stesso sito poteva apparire diverso da un computer all'altro. Si scelsero quindi **216** colori che apparivano uguali su quasi tutti i sistemi. Ogni componente può valere solo:

| Esadecimale | 00 | 33 | 66 | 99 | CC | FF |
| --- | --- | --- | --- | --- | --- | --- |
| **Decimale** | 0 | 51 | 102 | 153 | 204 | 255 |

Sono 6 valori per 3 canali: $6^3=216$. Esempio: `#33CCFF` è sicuro, `#6ACC00` no, perché contiene `6A`.

## Spazi luminanza-crominanza

*Esame: esce spesso*

#### Domande d'esame

**Q33.** YUV e RGB: l'unica VERA?\
Risposta: **c. U e V sono correlate anche a Y**. $U=0{,}564(B-Y)$. Nella $Y$ pesa di più il verde, non il blu.

**Q49.** Spazio luminanza-crominanza tra CMY, XYZ, RGB?\
Risposta: **d. Nessuna delle precedenti**.

In RGB, per schiarire un pixel bisogna cambiare tutti e tre i valori. In questi spazi le due informazioni sono separate: un canale dice **quanto è luminoso** il pixel (cioè la versione in grigi dell'immagine), gli altri due dicono **di che colore** è.

Sono di questo tipo **YUV, YIQ, YCbCr e L\*a\*b\***. Non lo sono **RGB, CMY e XYZ**.

Servono soprattutto nella **compressione**: l'occhio è più sensibile alla luminanza che al colore, quindi si possono usare molti bit per la prima e pochi per il secondo.

**YUV** è una famiglia di spazi usata per il video **analogico**. Il caso tipico è il passaggio dalla TV in bianco e nero a quella a colori: i vecchi televisori usavano solo $Y$ e ignoravano il resto.

$$
Y=0{,}299\,R+0{,}587\,G+0{,}114\,B
$$

$$
U=0{,}564\,(B-Y)\qquad V=0{,}713\,(R-Y)
$$

- nella luminanza pesa di più il **verde**, meno di tutti il blu, come nell'occhio
- $U$ e $V$ dicono quanto il blu e il rosso si discostano dal grigio. Se $R=G=B$ allora $U=V=0$: è un grigio, senza crominanza

**YCbCr** è la versione **digitale**, usata nel JPEG. La $Y$ è la stessa. $U$ e $V$ possono essere negativi, quindi vengono traslati di 128 per stare tra 0 e 255:

$$
C_b=U+128\qquad C_r=V+128
$$

$C_b$ è la crominanza del blu, $C_r$ quella del rosso.

Esempio: per $(200,100,50)$ si ha $Y=59{,}8+58{,}7+5{,}7=124{,}2$, $C_b\approx86$, $C_r\approx182$. $C_r$ è sopra 128 perché c'è più rosso del grigio corrispondente, $C_b$ è sotto perché c'è meno blu. Un grigio ha sempre $C_b=C_r=128$.

I canali $Y$, $C_b$ e $C_r$ della stessa immagine: quasi tutto il dettaglio sta nel primo.

![[Interazione e Multimedia/immagini/im086.png]]

**YCbCr e L\*a\*b\*:** entrambi separano luminanza e crominanza. YCbCr però si ottiene da RGB in modo lineare (più una traslazione) e non è percettivamente uniforme, L\*a\*b\* è non lineare e percettivamente uniforme.

## Immagini indicizzate

*Esame: esce spesso*

Un logo con 8 colori, salvato in RGB, usa 24 bit per pixel come se potesse contenerne 16 milioni. È uno spreco. Conviene fare un elenco dei colori usati (la **palette**) e scrivere in ogni pixel solo il numero del colore nell'elenco, come nei disegni da colorare con i numeri.

Si memorizzano quindi due cose:

- la **matrice degli indici**, un'etichetta di pochi bit per ogni pixel
- la **palette**, o **look-up table (LUT)**, che associa a ogni etichetta la sua terna RGB

![[Interazione e Multimedia/immagini/im087.png]]

![[Interazione e Multimedia/immagini/im088.png]]

Con $K$ colori un'immagine $M\times N$ occupa

$$
M\cdot N\cdot\lceil\log_2K\rceil+24\cdot K\text{ bit}
$$

Il primo termine sono gli indici (con $\log_2K$ bit si distinguono $K$ colori), il secondo è la palette, con 24 bit per colore.

**Esercizio d'esame** (maggio 2026): quanto occupa un'immagine RGB $10\times10$ con soli 8 colori? Quanto si risparmia indicizzandola?

1. in RGB: $100\cdot3=300$ byte
2. indici: servono $\log_28=3$ bit, quindi $100\cdot3=300$ bit $=37{,}5$ byte
3. palette: $8\cdot3=24$ byte
4. totale $61{,}5$ byte, con un risparmio di $238{,}5$ byte (circa l'80%)

Se gli indici sono salvati su 8 bit, come nei formati classici, il totale è $100+24=124$ byte.

**Quanti colori nella palette:** formati come il **GIF** usano 256 colori, quindi 8 bit per pixel, circa un terzo del true color. Se l'immagine ha al massimo 256 colori **non si perde nulla**. Se ne ha di più, bisogna sceglierne 256 rappresentativi, e **si perde informazione**.

La stessa foto ridotta a una palette di soli 4 colori:

![[Interazione e Multimedia/immagini/im089.png]]

### Re-indexing

*Esame: raro*

#### Domande d'esame

**Q15.** Cos'è il re-indexing?\
Risposta: **a. Migliora la compressione riorganizzando la palette**.

L'ordine dei colori nella palette è arbitrario: se scambio due righe dell'elenco e aggiorno gli indici, l'immagine è la stessa. Cambia però la matrice degli indici, e alcune si comprimono meglio di altre.

Il **re-indexing** riordina la palette in modo che pixel vicini abbiano **indici vicini**. Due pixel di cielo quasi uguali, con indici 12 e 200, hanno una differenza grande; riordinando possono diventare 12 e 13. Così le differenze tra indici adiacenti sono piccole, la loro **entropia** diminuisce e l'immagine si comprime meglio con la «Codifica differenziale».

Trovare l'ordine migliore è un problema **NP-hard**, perché con $M$ colori gli ordinamenti sono $M!$. Si usano quindi soluzioni approssimate: la più semplice è ordinare i colori per **luminanza**.

Entropia della stessa immagine con tre ordinamenti della palette:

![[Interazione e Multimedia/immagini/im090.png]]

---

# Istogramma e operazioni puntuali

## Istogramma

*Esame: esce a volte*

#### Domande d'esame

**Q6.** $l_1$ e $l_2$ diverse con lo stesso istogramma: l'unica vera?\
Risposta: **c. Dopo l'equalizzazione hanno ancora lo stesso istogramma**.

**Q73.** $l_1$ e $l_2$ diverse con lo stesso istogramma: l'unica VERA?\
Risposta: **c. Dopo il logaritmo hanno lo stesso istogramma**. Il logaritmo è puntuale; mediano e N-Box sono locali.

Per capire se una foto è troppo scura non serve guardare i pixel uno a uno: basta contare **quanti** sono scuri e quanti chiari. L'istogramma fa questo.

Definizione (slide): *"Per ogni livello di grigio, riporta il numero di pixel di quel colore."*

$$
H(k)=n_k=\text{numero di pixel di valore }k
$$

Ogni pixel viene contato una volta sola, quindi la somma di tutti gli $H(k)$ è il numero totale di pixel, $M\cdot N$. Dividendo per $MN$ si ottiene l'**istogramma normalizzato** $p(r_k)=\dfrac{n_k}{MN}$, che somma a 1: dice la percentuale di pixel di ogni livello, e permette di confrontare immagini di dimensioni diverse.

![[Interazione e Multimedia/immagini/im091.png]]

A sinistra ci sono i toni scuri, a destra quelli chiari, quindi la forma si legge subito:

| Istogramma | Immagine |
| --- | --- |
| più denso a sinistra | scura, sottoesposta |
| più denso a destra | chiara, sovraesposta |
| concentrato in un intervallo stretto | poco contrastata |
| distribuito su tutta la scala | ben contrastata |

Immagine scura e immagine chiara:

![[Interazione e Multimedia/immagini/im092.png]]

![[Interazione e Multimedia/immagini/im093.png]]

Un'immagine a colori ha **tre istogrammi**, uno per canale.

**Attenzione:** l'istogramma dice quanti pixel hanno un valore, non **dove** sono. Ritagliando una foto in quadratini e mescolandoli, la foto non si riconosce più ma i conteggi sono gli stessi. Immagini diverse possono quindi avere lo **stesso istogramma**. Se invece gli istogrammi sono diversi, le immagini sono sicuramente diverse.

![[Interazione e Multimedia/immagini/im094.png]]

Due immagini con lo stesso istogramma hanno la stessa **entropia** e, dopo qualsiasi operatore puntuale, ancora lo stesso istogramma, perché tutte queste operazioni guardano solo i valori. Possono invece dare risultati diversi con i filtri locali e con Fourier, che dipendono dalla posizione.

## Tipi di operazioni

*Esame: esce spesso*

Le operazioni nel dominio spaziale si scrivono $g(x,y)=T[f(x,y)]$, con $f$ immagine di partenza e $g$ risultato. Si distinguono in base a **quanti pixel** bisogna guardare per calcolarne uno:

| Tipo | Guarda | Esempi |
| --- | --- | --- |
| **Puntuale** | solo il pixel stesso | negativo, logaritmo, gamma, stretching, equalizzazione, binarizzazione |
| **Locale** | una piccola regione attorno al pixel | media (N-Box), mediano, Sobel, Laplaciano |
| **Globale** | tutta l'immagine | trasformata di Fourier |

Stretching ed equalizzazione possono sembrare globali, perché prima di cominciare leggono tutta l'immagine (minimo e massimo, o istogramma). Quella lettura però serve solo a scegliere la trasformazione: una volta fissata, ogni pixel si calcola dal suo solo valore.

**Esempio d'esame** (31 marzo 2026): applicare 3-Box e mediano al pixel centrale.

$$
\begin{bmatrix}10&10&10\\40&20&60\\20&40&10\end{bmatrix}
$$

- **3-Box** (media $3\times3$): $220/9\approx24$
- **mediano**: i valori ordinati sono $10,10,10,10,20,20,40,40,60$, quello centrale è $20$

**Immagini a colori:** si può applicare l'operazione separatamente ai tre canali, ma così cambiano le proporzioni tra R, G e B, e quindi le tinte. In alternativa si passa a YCbCr o HSI e si lavora solo sulla luminosità.

## Operatori puntuali e LUT

*Esame: esce spesso*

#### Domande d'esame

**Q7.** Struttura che descrive un operatore puntuale?\
Risposta: **b. LUT**.

Definizione (slide): *"Si dice operatore puntuale, un operatore che preso in input il valore di un pixel ne restituisce uno cambiato che dipende esclusivamente dal valore del pixel in ingresso."*

Non contano quindi né la posizione né i vicini: se 50 diventa 80 in un punto, diventa 80 ovunque. Allora per descrivere l'operatore basta dire dove va ognuno dei 256 valori possibili, con una tabella, la **LUT (look-up table)**:

| IN | 0 | 1 | 2 | … | 255 |
| --- | --- | --- | --- | --- | --- |
| **OUT** | $T(0)$ | $T(1)$ | $T(2)$ | … | $T(255)$ |

Il suo grafico è la "curva" dei programmi di fotoritocco. Sulla diagonale l'uscita è uguale all'ingresso e non cambia nulla; dove la curva sta sopra la diagonale i pixel si schiariscono, dove sta sotto si scuriscono.

![[Interazione e Multimedia/immagini/im095.png]]

**A cosa serve:** oltre a descrivere l'operatore, fa risparmiare calcoli. Per applicare un logaritmo a un'immagine di un milione di pixel basta calcolare 256 logaritmi, uno per valore, e poi leggere la tabella.

**Cosa descrive ogni operatore:**

- operatore **puntuale** → una LUT
- operatore **locale** lineare e invariante per traslazione → un kernel
- trasformazione **affine** → una matrice $3\times3$

Un operatore locale come N-Box o il mediano **non ha una LUT**: lo stesso 50 può diventare 30 in un punto e 70 in un altro, a seconda dei vicini. Tutti gli operatori puntuali sono invece **invarianti per traslazione**, anche quando non sono lineari, proprio perché la posizione non conta.

Esempio: la LUT $0\to0,\ 1\to1,\ 2\to4,\ 3\to9,\ 4\to16$ è $OUT=IN^2$, una potenza con $\gamma=2$.

### Negativo

*Esame: esce spesso*

#### Domande d'esame

**Q54.** Negativo: l'unica FALSA?\
Risposta: **c. È lineare**.

**Q62.** Negativo: l'unica VERA?\
Risposta: **a. Immagine + negativo = tutta bianca**. Va intesa come somma tra un'immagine e il **suo** negativo.

Per le slide è la più semplice operazione puntuale, e *"consiste nell'associare al valore f(x,y) del pixel il valore 255-f(x,y)"*:

$$
g(x,y)=255-f(x,y)
$$

Il nero diventa bianco e viceversa. La curva è una retta con pendenza $-1$, e l'istogramma viene **specchiato**: i pixel che erano tutti a sinistra finiscono a destra.

![[Interazione e Multimedia/immagini/im096.png]]

![[Interazione e Multimedia/immagini/im097.png]]

Proprietà:

- è puntuale e invariante per traslazione
- **non è lineare**, per via della costante 255. Un operatore lineare manda sempre 0 in 0, mentre qui 0 diventa 255
- è reversibile: applicandolo due volte si torna all'originale, perché $255-(255-f)=f$
- la somma tra un'immagine e il suo negativo è **tutta bianca** (255 in ogni pixel)

### Schiarimento e incupimento

*Esame: esce spesso*

La forma più semplice è sommare una costante: $g=f+c$, con $c>0$ per schiarire e $c<0$ per scurire. I valori fuori da 0–255 vengono tagliati (vedi «Problemi di range»).

Il taglio **non si può annullare**. Esempio: schiarendo di 60 un pixel a 230 si arriva a 255; scurendo poi di 60 si ottiene 195, non 230. Dopo il taglio, infatti, i pixel che valevano 200, 230 e 250 sono tutti 255, e nessuno può più distinguerli.

Una curva che parte da 0 e arriva a 255 evita il problema, perché piega i toni intermedi senza spingere fuori gli estremi. Sopra la diagonale l'immagine si schiarisce, sotto si incupisce:

![[Interazione e Multimedia/immagini/im098.png]]

![[Interazione e Multimedia/immagini/im099.png]]

Le due curve di questo tipo più usate sono il logaritmo e la potenza.

### Trasformazione logaritmica

*Esame: esce a volte*

#### Domande d'esame

**Q25.** Operazione usata per schiarire?\
Risposta: **c. Logaritmo**.

**Q77.** Operatore che può dare pixel dal valore sconosciuto (gamma, logaritmo, negativo)?\
Risposta: **d. Nessuna delle precedenti**. Sono tutti puntuali e definiti su ogni valore da 0 a 255.

$$
g(x,y)=c\cdot\log(1+f(x,y))
$$

Il logaritmo cresce molto all'inizio e poi quasi si ferma. Applicato ai pixel, **espande** i valori bassi (le zone scure si schiariscono e i loro dettagli si distinguono) e **comprime** quelli alti.

I due elementi aggiunti servono a far tornare gli estremi:

- l'$1$ serve perché $\log0$ non esiste. Così $f=0$ dà $\log1=0$, e il nero resta nero
- $c$ si sceglie in modo che il massimo vada a 255: $c=\dfrac{255}{\log(256)}$, circa $46$ con il logaritmo naturale

![[Interazione e Multimedia/immagini/im100.png]]

Esempio: i valori da 0 a 7 finiscono tra 0 e 96, quelli da 240 a 255 tutti tra 252 e 255.

È utile quando i valori hanno un'escursione enorme. Il caso tipico è lo **spettro di Fourier**, dove un valore è milioni di volte più grande degli altri: senza logaritmo si vedrebbe solo un punto bianco al centro.

![[Interazione e Multimedia/immagini/im101.png]]

### Trasformazione di potenza (gamma)

*Esame: esce a volte*

#### Domande d'esame

**Itinere 4.** (Itinere 02/12/2025) Effetto dell'operatore potenza?\
Risposta: **Dipende dalla potenza scelta**. $\gamma<1$ schiarisce, $\gamma>1$ incupisce.

**Q43.** Potenza: l'unica FALSA?\
Risposta: **d. Con** $0<\gamma<1$ **l'immagine viene incupita**.

$$
g(x,y)=c\cdot f(x,y)^\gamma
$$

Il logaritmo ha una curva sola; qui l'esponente $\gamma$ permette di scegliere quanto e in che verso schiarire. La costante $c$ normalizza il risultato. La forma comoda è $g=255\left(\dfrac{f}{255}\right)^\gamma$, perché dentro la parentesi c'è un numero tra 0 e 1, ed elevandolo a potenza resta tra 0 e 1.

- $\gamma<1$: **schiarisce**, con un effetto simile al logaritmo
- $\gamma=1$: non cambia nulla
- $\gamma>1$: **incupisce**

Per ricordarselo basta provare con $0{,}5$: al quadrato ($\gamma=2$) diventa $0{,}25$, più scuro; sotto radice ($\gamma=0{,}5$) diventa $0{,}71$, più chiaro.

![[Interazione e Multimedia/immagini/im102.png]]

Esempio: un pixel a 64 diventa circa 147 con $\gamma=0{,}4$ e circa 8 con $\gamma=2{,}5$.

![[Interazione e Multimedia/immagini/im103.png]]

**Correzione gamma:** i monitor CRT seguono una legge di potenza con $\gamma\approx2{,}5$, quindi mostrano le immagini troppo scure. Si compensa applicando prima la funzione inversa, $f^{1/2{,}5}=f^{0{,}4}$: l'immagine inviata è troppo chiara, il monitor la scurisce e i due effetti si annullano.

![[Interazione e Multimedia/immagini/im104.png]]

### Binarizzazione

*Esame: esce a volte*

A volte dei toni di grigio non interessa nulla, si vuole solo una risposta sì o no: questo pixel è testo o carta? È oggetto o sfondo? Si sceglie una soglia $T$ e restano solo due valori:

$$
g(x,y)=\begin{cases}0 & \text{se } f(x,y)<T\\255 & \text{se } f(x,y)\ge T\end{cases}
$$

La curva è un **gradino**, e l'istogramma ha solo due barre, a 0 e a 255. La soglia va scelta bene: il caso ideale è un istogramma con due gobbe separate, e $T$ nella valle in mezzo.

![[Interazione e Multimedia/immagini/im105.png]]

![[Interazione e Multimedia/immagini/im106.png]]

### Variazioni di contrasto

*Esame: esce a volte*

Un'immagine è contrastata quando tra scuri e chiari c'è molta differenza. **Aumentare il contrasto** vuol dire quindi allontanarli: rendere più scuri i pixel scuri e più chiari quelli chiari.

Sulla curva dipende dalla **pendenza**. Se è ripida, due valori vicini in ingresso finiscono lontani in uscita; se è piatta, si avvicinano.

- più ripida al centro (forma a **S**): più contrasto, l'istogramma si allarga
- più piatta al centro: meno contrasto, l'istogramma si stringe

Più contrasto, con la curva a S:

![[Interazione e Multimedia/immagini/im107.png]]

![[Interazione e Multimedia/immagini/im108.png]]

Meno contrasto:

![[Interazione e Multimedia/immagini/im109.png]]

Una forma semplice è $g=128+a\,(f-128)$, con $a>1$ per aumentarlo e $a<1$ per diminuirlo: il grigio medio resta fermo, gli altri valori si allontanano o si avvicinano a lui.

### Solarizzazione

È un esempio di curva **non monotona**, cioè che può invertire l'ordine dei toni: quelli scuri vengono schiariti, quelli chiari invertiti.

$$
g=\begin{cases}2f & \text{se } f<128\\2\,(255-f) & \text{altrimenti}\end{cases}
$$

Nero e bianco finiscono così entrambi a 0, mentre i grigi medi diventano i toni più luminosi. A differenza del negativo non si può annullare, perché due valori diversi danno lo stesso risultato.

![[Interazione e Multimedia/immagini/im110.png]]

![[Interazione e Multimedia/immagini/im111.png]]

### Falsi colori

La LUT associa a ogni livello di grigio un **colore**. Serve a rendere visibili differenze piccole, perché l'occhio distingue poche decine di grigi ma moltissimi colori. Si usa nelle immagini termiche, mediche e satellitari, dove i valori non sono colori ma temperature, densità o altitudini.

Non vanno confusi con i "falsi colori" del Bayer pattern, dove ogni pixel RAW viene mostrato con il colore del suo filtro.

## Espansione del contrasto (stretching)

*Esame: esce a volte*

#### Domande d'esame

**Q83.** Operatore che produce sicuramente 0 e 255?\
Risposta: **a. Stretching lineare del contrasto**.

In una foto scattata con la nebbia i valori occupano solo una parte della scala, ad esempio da 85 a 170: non c'è né vero nero né vero bianco. Si possono allora "stirare" fino a coprire tutto l'intervallo 0–255.

$$
v_{nuovo}=255\cdot\frac{v_{vecchio}-min}{max-min}
$$

dove $min$ e $max$ sono i valori minimo e massimo presenti nell'immagine. La formula fa tre passaggi: sottraendo $min$ si parte da 0, dividendo per l'ampiezza si arriva a 1, moltiplicando per 255 si riempie la scala.

Esempio: con valori tra 85 e 170 si ha $85\to0$, $170\to255$, $100\to255\cdot\frac{15}{85}=45$.

- l'istogramma diventa **a pettine**: i livelli usati sono sempre gli stessi, solo più distanziati, e in mezzo restano dei vuoti
- se l'immagine ha almeno due valori diversi, alla fine contiene **sicuramente 0 e 255**. Equalizzazione e logaritmo non lo garantiscono
- è puntuale e monotona: rende più visibili i dettagli, ma non ne crea di nuovi

Ha un punto debole: se c'è anche solo un pixel a 0 e uno a 255, $min$ e $max$ sono già gli estremi e non cambia nulla. In quel caso serve l'«Equalizzazione».

![[Interazione e Multimedia/immagini/im112.png]]

## Problemi di range

*Esame: esce a volte*

Le formule non sanno che un pixel deve stare tra 0 e 255. Dopo una somma, una differenza o un filtro si può quindi ottenere un valore **negativo**, **maggiore di 255** o **non intero**. L'ultimo caso si risolve arrotondando. Per i primi due ci sono due soluzioni:

1. **Clipping:** i negativi diventano 0, quelli sopra 255 diventano 255. È semplice, ma si perde informazione, perché valori diversi diventano uguali.
2. **Rinormalizzazione:** si applica la stessa formula dello stretching. Le differenze tra i pixel si conservano in proporzione, ma cambiano anche i pixel che erano già nell'intervallo.

## Equalizzazione

*Esame: esce a volte*

Lo stretching guarda solo gli estremi. L'equalizzazione guarda anche **quanti** pixel ci sono per ogni tono: quelli molto usati vengono distanziati, quelli poco usati avvicinati.

Definizione (slide): *"Si parla di immagine equalizzata quando il contributo di ogni differente tonalità di grigio è pressappoco eguale."*

L'istogramma diventa quindi il più **piatto** possibile, e il contrasto di solito migliora. Non vuol dire che i pixel diventano tutti uguali: è il contrario, i valori si distribuiscono su tutta la scala.

![[Interazione e Multimedia/immagini/im113.png]]

**L'idea:** in una fila ordinata dal più scuro al più chiaro, a ogni pixel si dà un valore in base alla sua **posizione nella fila**. Se il 44% dei pixel è scuro quanto lui o di più, il suo nuovo valore sarà il 44% del massimo. La percentuale di pixel fino al livello $k$ è la somma cumulata dell'istogramma normalizzato, e da qui viene la formula.

**Algoritmo**, con $L$ livelli e un'immagine $M\times N$:

1. si calcola l'istogramma normalizzato $p(r_k)=\dfrac{n_k}{MN}$
2. si calcola la **somma cumulata** fino al livello $k$
3. si moltiplica per $L-1$ e si arrotonda

$$
s_k=(L-1)\sum_{j=0}^{k}\frac{n_j}{MN}
$$

**Esempio:** immagine $64\times64$ (4096 pixel) a 3 bit, quindi $L=8$.

| $r_k$ | $n_k$ | $p(r_k)$ | cumulata | $\times7$ | $s_k$ |
| --- | --- | --- | --- | --- | --- |
| 0 | 790 | 0,19 | 0,19 | 1,33 | **1** |
| 1 | 1023 | 0,25 | 0,44 | 3,08 | **3** |
| 2 | 850 | 0,21 | 0,65 | 4,55 | **5** |
| 3 | 656 | 0,16 | 0,81 | 5,67 | **6** |
| 4 | 329 | 0,08 | 0,89 | 6,23 | **6** |
| 5 | 245 | 0,06 | 0,95 | 6,65 | **7** |
| 6 | 122 | 0,03 | 0,98 | 6,86 | **7** |
| 7 | 81 | 0,02 | 1,00 | 7,00 | **7** |

I livelli 0, 1 e 2 contengono molti pixel e vengono distanziati (1, 3, 5). I livelli 5, 6 e 7 ne contengono pochi e si fondono in uno solo. Restano 5 livelli: 1, 3, 5, 6, 7. L'istogramma **non è perfettamente piatto**, perché i pixel con lo stesso valore non si possono separare: devono finire tutti nello stesso posto.

Istogramma di partenza, trasformazione e istogramma equalizzato di questo esempio:

![[Interazione e Multimedia/immagini/im114.png]]

**Perché funziona:** nel caso continuo la trasformazione è $s=(L-1)\int_0^r p_r(w)\,dw$, cioè $L-1$ volte la funzione di distribuzione cumulativa. Dove ci sono tanti pixel la cumulata sale ripida, e una curva ripida allontana i valori; dove ce ne sono pochi è quasi piatta, e li avvicina. Inoltre è crescente, quindi non inverte i toni. Il risultato è una distribuzione di $s$ uniforme, qualunque fosse quella di partenza.

**Proprietà:**

- è automatica: non ci sono parametri da scegliere
- è puntuale, quindi si descrive con una LUT
- dipende solo dall'istogramma: due immagini con lo stesso istogramma lo avranno uguale anche dopo
- riapplicarla non cambia praticamente nulla
- **non sempre migliora** l'immagine: può amplificare il rumore o dare un aspetto innaturale, ad esempio con la nebbia. Se una zona grande è quasi uniforme, i suoi pochi toni vengono distanziati e diventa visibile anche il rumore

![[Interazione e Multimedia/immagini/im115.png]]

**Varianti:**

- **specifica dell'istogramma:** si impone un istogramma scelto invece di uno piatto
- **equalizzazione locale:** si usa l'istogramma di un intorno di ogni pixel. In questo caso l'operazione è **locale**, non puntuale

---

# Operatori locali

*Esame: esce spesso*

Un operatore puntuale non può sapere se un pixel è un puntino di rumore o parte di un bordo, perché vede solo il suo valore. Per capirlo bisogna guardare intorno. Negli operatori locali il nuovo valore dipende dal pixel **e dai suoi vicini**, cioè da una piccola finestra (di solito $3\times3$ o $5\times5$) centrata su di lui, che si fa scorrere su tutta l'immagine.

## Linearità e invarianza per traslazione

#### Domande d'esame

**Q17.** Risposta all'impulso di un operatore lineare e shift invariant?\
Risposta: **a. Kernel**.

**Q70.** Risposta all'impulso di un operatore lineare e invariante per traslazione (convoluzione, trasformata, LUT)?\
Risposta: **d. Nessuna delle precedenti**. È il kernel, che non è tra le opzioni.

**Q86.** Cosa descrive un operatore locale lineare e shift invariant?\
Risposta: **a. Kernel**.

Descrivere un operatore puntuale è facile, basta la LUT. Per uno locale servirebbe in teoria una risposta per ogni finestra possibile. Due proprietà semplificano tutto.

Un operatore $F$ è **lineare** se per ogni coppia di vettori $v_1,v_2$ e per ogni coppia di scalari $a,b$

$$
F(a\,v_1+b\,v_2)=a\,F(v_1)+b\,F(v_2)
$$

Applicarlo a una somma è quindi come applicarlo ai singoli pezzi e poi sommare. I pezzi più semplici di un'immagine sono le **immagini impulsive**, tutte nere con un solo pixel acceso: ogni immagine è una loro somma pesata. Se l'operatore è lineare, basta allora sapere cosa fa agli impulsi.

**Invarianza per traslazione** (slide): *"Un operatore si dice invariante per traslazione (shift invariant) quando il suo comportamento sulle immagini impulsive è sempre il medesimo indipendentemente dalla posizione in cui si trova il pixel. Tutti gli operatori puntuali sono invarianti per traslazione (anche se non sono lineari)."*

Se vale anche questa, non serve nemmeno provare tutti gli impulsi: ne basta **uno**, perché per gli altri il risultato è lo stesso, solo spostato.

**Risposta all'impulso:** è l'output dell'operatore quando l'input è un impulso. Si chiama anche **PSF** (vedi «Il modello pinhole»).

Se l'operatore è **lineare e invariante per traslazione**, la risposta all'impulso lo descrive completamente (per le slide è la sua "carta d'identità"): la matrice che la contiene è il suo **kernel** (o **maschera**). Vale anche il viceversa, a ogni maschera corrisponde un operatore di questo tipo. Questi operatori si chiamano **filtri convolutivi**.

| Operatore | Si descrive con |
| --- | --- |
| puntuale | LUT |
| locale lineare e shift invariant | kernel |
| affine | matrice $3\times3$ |

## Convoluzione

*Esame: esce spesso*

È il modo in cui si applica un kernel. Si appoggia il kernel sul pixel, si moltiplica ogni peso per il pixel che ha sotto e si sommano i prodotti. Il risultato va nella posizione centrale, poi ci si sposta di un pixel e si ripete. I pesi dicono quindi **quanto conta ogni vicino**.

Con un kernel $h$ di lato $s$ (dispari):

$$
g_{m,n}=\sum_{i=-\lfloor s/2\rfloor}^{\lfloor s/2\rfloor}\ \sum_{j=-\lfloor s/2\rfloor}^{\lfloor s/2\rfloor}h_{i,j}\,f_{m+i,\,n+j}
$$

Il punto $(0,0)$ del kernel è il suo centro, e per questo gli indici partono da valori negativi. Questa è la formula delle slide; in altri testi la convoluzione ha $f_{m-i,\,n-j}$, cioè il kernel ribaltato, e quella con il $+$ si chiama correlazione. Con i kernel simmetrici il risultato è lo stesso.

La convoluzione è **commutativa** e **associativa**: applicare due kernel di seguito equivale ad applicarne uno solo, la loro convoluzione.

**Esempio:** pixel centrale di

$$
f=\begin{bmatrix}10&10&10\\40&20&60\\20&40&10\end{bmatrix}\qquad h=\frac19\begin{bmatrix}1&1&1\\1&1&1\\1&1&1\end{bmatrix}
$$

$g=\frac{10+10+10+40+20+60+20+40+10}{9}=\frac{220}{9}\approx24$.

I risultati si scrivono in una **nuova** immagine. Scrivendoli su quella di partenza, il pixel successivo userebbe vicini già modificati.

### Bordi

Sul bordo il kernel esce dall'immagine, e alcuni pesi non hanno nessun pixel sotto. È lo stesso problema visto con l'interpolazione, e le soluzioni sono simili:

1. filtrare solo la parte centrale (l'output è più piccolo)
2. aggiungere **zeri** attorno (i bordi diventano più scuri)
3. considerare l'immagine **toroidale** (chi esce a destra rientra a sinistra)
4. **replicare** i valori più vicini

### Immagini uniformi

#### Domande d'esame

**Q16.** Immagine uniforme: quale operatore dà $l'=l$?\
Risposta: **b. N-Box**. Pesi a somma 1.

**Q29.** Immagine uniforme: quale operatore dà sempre tutti 0?\
Risposta: **b. Laplaciano**. Pesi a somma 0. Lo sharpening ha somma 1.

Se tutti i pixel valgono $k$, nella formula $k$ si può raccogliere, e il risultato è $k$ per la **somma dei pesi**. Guardando solo quella si capisce molto di un filtro:

- pesi a somma **1** (N-Box, binomiale, sharpening): l'immagine **non cambia**
- pesi a somma **0** (Laplaciano, Sobel, Prewitt): l'immagine diventa **tutta 0**. È giusto così, perché questi filtri cercano i cambiamenti e qui non ce ne sono

Anche mediano, minimo e massimo lasciano invariata un'immagine uniforme.

## Filtri di smoothing

*Esame: esce spesso*

Sfocano l'immagine, e servono soprattutto a **ridurre il rumore**. Il rumore è casuale: un pixel esce un po' troppo chiaro, il vicino un po' troppo scuro. Mescolando ogni pixel con i vicini gli errori in parte si compensano. Il prezzo è che si mescolano anche i dettagli.

### Filtro N-Box

È la **media** su una finestra $N\times N$: il kernel ha tutti gli elementi uguali a $\frac{1}{N^2}$.

$$
\text{3-Box}=\frac19\begin{bmatrix}1&1&1\\1&1&1\\1&1&1\end{bmatrix}
$$

- è lineare, quindi si applica per convoluzione
- crea **valori nuovi** che nell'immagine non c'erano
- sfoca molto in orizzontale e in verticale, meno in diagonale
- più $N$ è grande, più l'immagine è sfocata

### Filtro N-Binomiale

Nell'N-Box un pixel sull'angolo della finestra conta quanto quello centrale, anche se è più lontano. Qui i pesi **diminuiscono con la distanza**. Sono i coefficienti binomiali (le righe del triangolo di Tartaglia):

$$
\text{3-binomiale}=\frac1{16}\begin{bmatrix}1&2&1\\2&4&2\\1&2&1\end{bmatrix}
$$

$$
\text{5-binomiale}=\frac1{256}\begin{bmatrix}1&4&6&4&1\\4&16&24&16&4\\6&24&36&24&6\\4&16&24&16&4\\1&4&6&4&1\end{bmatrix}
$$

Non serve ricordarli: si scrive la riga di Tartaglia (`1 2 1` oppure `1 4 6 4 1`), si moltiplica ogni suo elemento per ogni altro e si divide per la somma. Nel secondo, ad esempio, il centro è $6\cdot6=36$.

Approssimano una gaussiana (si chiamano anche **filtri gaussiani**). Sfocano allo stesso modo in tutte le direzioni e meno dell'N-Box.

**Energy preserving** (slide): *"un filtro 'conserva l'energia' se la somma dei suoi pesi fa 1"*, cioè non cambia la luminosità media dell'immagine. N-Box e binomiale lo sono.

### Mediano

#### Domande d'esame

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

Definizione (slide): *"È un filtro non lineare che fornisce in uscita il valore mediano dell'intorno del pixel"*.

Si ordinano i valori della finestra e si prende quello centrale. Esempio: per la matrice sopra i valori ordinati sono $10,10,10,10,\mathbf{20},20,40,40,60$, quindi il risultato è 20.

La differenza con la media si vede quando c'è un valore sballato. Se nella finestra ci sono otto pixel a 10 e uno a 255, la media dà circa 37, il mediano dà 10: il valore anomalo finisce in fondo alla fila e non conta nulla.

- **non è lineare**: non ha un kernel e non si applica per convoluzione
- è invariante per traslazione
- non crea valori nuovi: l'output è sempre uno dei valori della finestra
- conserva i **bordi** meglio della media: vicino a un bordo sceglie uno dei due lati, invece di mescolarli

### Minimo e massimo

#### Domande d'esame

**Q37.** Quale operatore NON attenua il rumore pepe?\
Risposta: **c. Minimo**. Il pepe sono punti neri: li toglie il massimo.

Come il mediano sono **statistiche d'ordine**: si ordinano i valori e, invece di quello centrale, si prende il più piccolo o il più grande. Non sono lineari.

- **minimo:** scurisce, elimina i puntini **chiari** (il "sale"): un puntino a 255 non è mai il minimo della sua finestra
- **massimo:** schiarisce, elimina i puntini **neri** (il "pepe"), per lo stesso motivo

Altri filtri non lineari: **outlier** (sostituisce il pixel con la media dei vicini solo se se ne discosta troppo) e **olimpico** (media dopo aver scartato il minimo e il massimo, come i voti dei giudici).

## Rumore

*Esame: esce a volte*

Il filtro giusto dipende da **come** il rumore ha rovinato i pixel:

- **Rumore impulsivo (sale e pepe):** alcuni pixel a caso diventano bianchi (255) o neri (0). Pochi pixel, completamente sbagliati. Il filtro migliore è il **mediano**.
- **Rumore gaussiano bianco:** a ogni pixel si somma un piccolo valore casuale. Tutti i pixel sono sbagliati, ma di poco. Il filtro migliore è la **media**.

![[Interazione e Multimedia/immagini/im116.png]]

**Media o mediano:** con il sale e pepe la media "spalma" i puntini sui vicini e crea grigi nuovi; il mediano li tratta come valori estremi e li scarta. Con il gaussiano non c'è un valore anomalo da scartare, ma tanti piccoli errori in più e in meno, che sommati si compensano. Il mediano inoltre conserva i bordi, mentre la media li sfoca.

Due passate di un kernel $3\times3$ sfocano meno di una passata di un $5\times5$.

## Edge detection

*Esame: esce spesso*

Un bordo è un punto in cui l'intensità **cambia bruscamente**. Lo strumento che misura quanto velocemente cambia una funzione è la derivata, quindi un bordo si trova in due modi: dove la derivata prima è grande, o dove la derivata seconda cambia segno.

![[Interazione e Multimedia/immagini/im117.png]]

I pixel sono discreti, quindi la derivata si approssima con una **differenza** tra vicini. I kernel hanno perciò pesi sia positivi sia negativi, e a somma 0: su una zona uniforme la differenza è nulla.

### Sobel e Prewitt (derivata prima)

Approssimano la derivata in una direzione. I pesi sommano a 0.

$$
\text{Sobel}_x=\begin{bmatrix}-1&-2&-1\\0&0&0\\1&2&1\end{bmatrix}\qquad\text{Prewitt}_x=\begin{bmatrix}-1&-1&-1\\0&0&0\\1&1&1\end{bmatrix}
$$

$$
\text{Sobel}_y=\begin{bmatrix}-1&0&1\\-2&0&2\\-1&0&1\end{bmatrix}\qquad\text{Prewitt}_y=\begin{bmatrix}-1&0&1\\-1&0&1\\-1&0&1\end{bmatrix}
$$

Basta leggere i segni per capire cosa fanno: le maschere $x$ sottraggono la riga sopra da quella sotto, quindi danno un valore grande quando sopra e sotto sono diversi, cioè su un bordo **orizzontale**. Le $y$ confrontano sinistra e destra e trovano quelli **verticali**. (È la convenzione del corso, con $x$ sulle righe.) Sobel dà più peso ai vicini diretti che a quelli in diagonale.

Per avere i bordi in tutte le direzioni si combina:

$$
\text{modulo}=\sqrt{\text{Sobel}_x^2+\text{Sobel}_y^2}
$$

e poi si **binarizza** con una soglia, per decidere quali variazioni sono abbastanza forti da chiamarle bordi. Il metodo di **Canny** è una versione più sofisticata.

### Laplaciano (derivata seconda)

#### Domande d'esame

**Q76.** Laplaciano: l'unica VERA?\
Risposta: **a. È lineare**.

$$
\text{Laplaciano}=\begin{bmatrix}-1&0&-1\\0&4&0\\-1&0&-1\end{bmatrix}
$$

Confronta il pixel (moltiplicato per 4) con i suoi 4 vicini in diagonale: se sono uguali dà 0, se il pixel si stacca dai vicini dà un valore grande. Rispetto a Sobel ha il vantaggio di non avere una direzione, quindi basta un solo kernel.

È **lineare**. I bordi sono i punti in cui il risultato passa per lo zero (**zero crossing**): la derivata seconda è positiva da un lato del bordo e negativa dall'altro. I pesi sommano a 0. Anche un puntino di rumore si stacca dai vicini, quindi il Laplaciano amplifica il rumore, non lo attenua.

![[Interazione e Multimedia/immagini/im118.png]]

### Sharpening

Serve a rendere l'immagine più nitida, aumentando il **contrasto locale**. Il Laplaciano contiene proprio ciò che distingue ogni pixel dai vicini, cioè i dettagli: sommandolo all'immagine, i dettagli vengono esaltati.

$$
\text{Sharpening}=\begin{bmatrix}-1&0&-1\\0&5&0\\-1&0&-1\end{bmatrix}
$$

Il 5 al centro è il 4 del Laplaciano più l'1 dell'immagine originale. I pesi sommano a 1, quindi un'immagine uniforme non cambia. Rende i bordi più netti ma amplifica anche il rumore.

| Filtro | Lineare | Somma pesi | Immagine uniforme |
| --- | --- | --- | --- |
| N-Box, binomiale | sì | 1 | invariata |
| Sharpening | sì | 1 | invariata |
| Laplaciano, Sobel, Prewitt | sì | 0 | tutta 0 |
| Mediano, minimo, massimo | **no** | — | invariata |

---

# Bit plane

*Esame: raro*

Definizione (slide): *"Il bit plane di un'immagine digitale a N bit, è un insieme di N immagini binarie (piani), in cui l'immagine i-esima contiene i valori dell'i-esimo bit della codifica scelta."*

Un pixel a 8 bit si scrive con 8 cifre binarie. Prendendo da ogni pixel solo la cifra in posizione $i$ si ottiene un'immagine in bianco e nero: il piano $i$. È come scomporre un prezzo in centinaia, decine e unità: le centinaia danno già un'idea, le unità cambiano poco.

![[Interazione e Multimedia/immagini/im119.png]]

- il piano 7 è il **MSB** (*most significant bit*) e vale 128, il piano 0 il **LSB** (*least significant bit*) e vale 1
- solo i piani alti (circa dal 7 al 3) contengono informazione visibile; quelli bassi sembrano **rumore**, perché cambiano anche per variazioni minime
- azzerare un piano toglie dei livelli: ad esempio il piano 5 vale 32, e azzerandolo spariscono i valori tra 32 e 63 (e i loro corrispondenti più in alto)

Da qui vengono i due usi principali: compressione (ogni piano si comprime con «Run-length encoding») e steganografia (si nasconde informazione nei piani bassi, dove nessuno nota la differenza).

## Codice Gray

#### Domande d'esame

**Q26.** Quale codifica di 2, 3, 4, 5 NON è un Gray code?\
Risposta: **a. 100, 101, 010, 110**. Da 101 a 010 cambiano tutti e tre i bit.

**Il problema:** in binario puro due valori vicini possono avere tutti i bit diversi. $127=01111111$ e $128=10000000$ cambiano in **tutti** gli 8 piani. Una zona sfumata, dove i pixel oscillano proprio tra 127 e 128, all'occhio è uniforme ma in ogni piano produce molte transizioni, e si comprime male.

**Il codice Gray** a $m$ bit è un altro modo di scrivere gli stessi numeri, che evita questi salti. Si ottiene così, con $a_i$ i bit del binario puro:

$$
g_{m-1}=a_{m-1}\qquad g_i=a_i\oplus a_{i+1}\quad(0\le i\le m-2)
$$

cioè il bit più significativo resta uguale, ogni altro bit è lo XOR con quello alla sua sinistra. In pratica un bit Gray vale 1 dove il binario **cambia** rispetto alla cifra precedente: $127=01111111$ cambia una volta sola, tra la prima e la seconda cifra, quindi $127\to01000000$.

**Proprietà** (slide): *"ogni codeword differisce dalla precedente per un solo bit (distanza di Hamming = 1)"*. Infatti $128\to11000000$, che differisce da 127 solo nel primo bit.

| Decimale | Binario | Gray |
| --- | --- | --- |
| 0 | 000 | 000 |
| 1 | 001 | 001 |
| 2 | 010 | 011 |
| 3 | 011 | 010 |
| 4 | 100 | 110 |
| 5 | 101 | 111 |
| 6 | 110 | 101 |
| 7 | 111 | 100 |

Per verificare se una sequenza è un codice Gray basta controllare che codifiche consecutive differiscano per un solo bit.

I piani in codice Gray hanno meno transizioni, quindi **entropia più bassa**, e si comprimono meglio. Attenzione: azzerare un piano Gray toglie intervalli di valori diversi da quelli del binario puro.

---

# Trasformata di Fourier

*Esame: esce spesso*

Un accordo al pianoforte è un suono solo, ma un orecchio allenato riconosce le note che lo compongono. La trasformata di Fourier fa lo stesso con le immagini: ogni immagine si può scrivere come **somma di onde** (seni e coseni) di frequenze diverse, e la trasformata dice quanto pesa ognuna.

Cosa vuol dire "frequenza" in un'immagine? Quanto velocemente cambiano i valori spostandosi. Le **basse** frequenze sono le zone uniformi e le sfumature (il cielo, una parete), le **alte** frequenze sono i bordi, i dettagli e il rumore.

I dati sono gli stessi, cambia solo il modo di descriverli, e si può sempre tornare indietro. Conviene farlo perché alcune operazioni diventano molto più semplici: per sfocare, ad esempio, basta togliere le alte frequenze.

È un'operazione **globale**: ogni coefficiente dipende da tutti i pixel.

## DFT bidimensionale

#### Domande d'esame

**Q14.** Quali grandezze sono una il quadrato dell'altra?\
Risposta: **a. Potenza spettrale e spettro**.

**Q36.** Potenza spettrale di $3+4i$?\
Risposta: **d. 25**.

**Q84.** Potenza 18: da quale coppia (reale, immaginaria)?\
Risposta: **a.** $(3,3)$.

Per un'immagine $M\times N$:

$$
F(u,v)=\frac{1}{MN}\sum_{x=0}^{M-1}\sum_{y=0}^{N-1}f(x,y)\,e^{-i2\pi\left(\frac{ux}{M}+\frac{vy}{N}\right)}
$$

e l'antitrasformata, che riporta all'immagine:

$$
f(x,y)=\sum_{u=0}^{M-1}\sum_{v=0}^{N-1}F(u,v)\,e^{i2\pi\left(\frac{ux}{M}+\frac{vy}{N}\right)}
$$

Per la formula di Eulero $e^{ix}=\cos x+i\sin x$, quindi ogni esponenziale è un'onda, e $(u,v)$ dice quante volte oscilla in verticale e in orizzontale. La prima formula si legge così: si moltiplica l'immagine per l'onda di frequenza $(u,v)$ e si somma tutto. Se si somigliano il risultato è grande, altrimenti i prodotti positivi e negativi si annullano. La seconda rimette insieme le onde, ognuna con il suo peso.

Di ogni onda servono due informazioni, quanto è **forte** e da dove **parte**. Per questo i coefficienti sono **numeri complessi** $F=R+iI$, da cui si ricavano:

- **spettro** (modulo): $|F(u,v)|=\sqrt{R^2+I^2}$
- **fase:** $\varphi(u,v)=\tan^{-1}\dfrac{I}{R}$
- **potenza spettrale:** $P(u,v)=|F(u,v)|^2=R^2+I^2$, cioè il **quadrato dello spettro**

**Esempi d'esame:** il coefficiente $3+4i$ ha spettro 5 e potenza $9+16=25$. Una potenza 18 viene da $(3,3)$, perché $9+9=18$.

**Ampiezza e fase:** l'ampiezza dice **quali** strutture periodiche ci sono, la fase dice **dove** sono. Verrebbe da pensare che conti di più la prima, invece ricostruendo un'immagine solo dalla fase si riconoscono ancora i contorni, solo dal modulo no: per riconoscere un volto serve che occhi e bocca siano al posto giusto.

### Visualizzare lo spettro

Il coefficiente $F(0,0)$ si ottiene con $u=v=0$: l'esponenziale vale 1, quindi resta $\frac{1}{MN}\sum\sum f(x,y)$, cioè la **media** dell'immagine (componente **DC**). I valori di un'immagine sono tutti positivi e qui non si annullano tra loro, quindi è enormemente più grande degli altri coefficienti.

Mostrando lo spettro così com'è si vedrebbe un puntino bianco su sfondo nero. Si usa allora la «Trasformazione logaritmica»:

$$
D=c\log(1+|F|)\qquad c=\frac{L-1}{\log R}
$$

con $R$ il valore massimo. Per l'immagine di Lena $R\approx6{,}47\times10^6$, quindi $c=\frac{255}{\ln(6{,}47\times10^6)}\approx16{,}26$.

(Questo $R$ è molto più grande di 255, quindi non può essere una media: nell'esempio delle slide lo spettro è calcolato senza dividere per $MN$, e $F(0,0)$ è la **somma** dei pixel.)

Di solito si **centra** lo spettro, spostando l'origine in $(M/2,N/2)$: così le basse frequenze sono al centro e le alte ai bordi.

### Proprietà

- **Separabilità:** la DFT 2D si calcola con due passate di DFT 1D, prima sulle righe e poi sulle colonne
- **Traslazione:** spostare l'immagine non cambia lo **spettro**, cambia solo la fase. Le strutture sono le stesse, è diverso solo dove si trovano
- **Rotazione:** ruotare l'immagine ruota anche lo spettro dello stesso angolo
- **FFT** (*Fast Fourier Transform*): riduce il costo da $N^2$ a $N\log_2N$ operazioni. Non è mai $O(N)$. Con un milione di valori si passa da $10^{12}$ a circa $2\cdot10^7$ operazioni: senza la FFT Fourier sarebbe inutilizzabile in pratica

## Teorema della convoluzione

*Esame: esce a volte*

#### Domande d'esame

**Q23.** Fourier: l'unica vera?\
Risposta: **a. È legata al teorema della convoluzione**.

È il motivo per cui Fourier interessa a chi elabora immagini.

Enunciato (slide): *"La trasformata della convoluzione di due segnali nel dominio spaziale equivale al prodotto delle trasformate dei due segnali"*.

$$
\mathcal F\{f*h\}=F\cdot H\qquad\Rightarrow\qquad g=\mathcal F^{-1}\{F\cdot H\}
$$

Un'operazione laboriosa (far scorrere il kernel su tutta l'immagine) diventa un semplice prodotto elemento per elemento. Inoltre si capisce cosa fa davvero un filtro: $H$ dice per quanto viene moltiplicata **ogni frequenza**, cioè quali passano e quali vengono eliminate.

**Perché è utile:** con kernel grandi la convoluzione costa $O(n^2)$, mentre trasformata, prodotto puntuale e antitrasformata costano $O(n\log n)$. Con kernel piccoli, come i $3\times3$, conviene ancora la convoluzione diretta.

**Da maschera spaziale a filtro in frequenza:** il prodotto puntuale richiede due matrici uguali, ma il kernel è molto più piccolo dell'immagine. Si crea quindi una matrice delle dimensioni dell'immagine, si mette la maschera nell'angolo in alto a sinistra, zeri altrove, si centra e si calcola la DFT.

## Filtri nel dominio delle frequenze

*Esame: esce spesso*

#### Domande d'esame

**Q56.** Quale filtro ha un numero d'ordine $n$?\
Risposta: **a. Butterworth**.

**Q66.** Passa-basso ideale $20\times20$, $D_0=4$: $H(14,13)$?\
Risposta: **c. 0**. $D=\sqrt{16+9}=5>4$.

**Q74.** Passa-basso gaussiano: l'unica VERA?\
Risposta: **d. Nessuna delle precedenti**.

**Q80.** Passa-alto gaussiano: l'unica VERA?\
Risposta: **b. L'effetto è simile a quello di un edge detector**.

Invece di partire da un kernel, si può disegnare direttamente il filtro $H(u,v)$ scegliendo quali frequenze tenere. Poi si moltiplica la trasformata per $H$ e si antitrasforma.

Nello spettro centrato la frequenza cresce allontanandosi dal centro, quindi serve la distanza da lì, con $P\times Q$ la dimensione del filtro:

$$
D(u,v)=\left[(u-P/2)^2+(v-Q/2)^2\right]^{1/2}
$$

$D_0$ è la **frequenza di taglio**, cioè il confine tra ciò che passa e ciò che viene eliminato.

### Passa-basso

Lasciano passare le **basse** frequenze e tolgono le alte: **sfocano** e riducono il rumore. I tre tipi differiscono solo per come avviene il passaggio da 1 a 0 attorno a $D_0$.

**Ideale:** taglio netto.

$$
H(u,v)=\begin{cases}1 & \text{se } D(u,v)\le D_0\\0 & \text{se } D(u,v)>D_0\end{cases}
$$

La maschera ha solo due valori, 0 e 1. Sembra la scelta migliore, e da qui il nome, ma il taglio netto crea delle increspature attorno ai bordi (**ringing**).

![[Interazione e Multimedia/immagini/im120.png]]

**Esempio d'esame:** filtro ideale $20\times20$ con $D_0=4$. Il centro è $(10,10)$, quindi per $H(14,13)$ si ha $D=\sqrt{4^2+3^2}=5>4$ e $H(14,13)=0$.

**Butterworth** di ordine $n$: passaggio regolabile.

$$
H(u,v)=\frac{1}{1+\left[D(u,v)/D_0\right]^{2n}}
$$

È l'unico dei tre con un **numero d'ordine**, che regola la pendenza: più $n$ è grande, più si avvicina all'ideale. Per $D=D_0$ vale sempre $\frac12$, qualunque sia $n$.

**Gaussiano:** passaggio graduale.

$$
H(u,v)=e^{-D^2(u,v)/2D_0^2}
$$

Scende da 1 verso 0 senza salti, quindi la maschera ha **molti** valori diversi e non dà ringing. La trasformata di una gaussiana è ancora una gaussiana: è lo stesso tipo di sfocatura dei filtri binomiali.

### Passa-alto

Lasciano passare le **alte** frequenze: restano solo i cambiamenti bruschi, cioè i bordi, con un effetto simile a un **edge detector**. Tengono esattamente quello che il passa-basso toglie, quindi

$$
H_{HP}=1-H_{LP}
$$

Esistono ideale, Butterworth e gaussiano, che si ricavano tutti da questa formula. Ci sono anche i filtri **elimina-banda**, che tolgono un anello di frequenze (ad esempio un rumore periodico, che nello spettro appare come pochi punti isolati).

Oltre a Fourier esistono altre trasformate unitarie: DCT (usata nel JPEG), DWT (wavelet, usata nel JPEG2000), DHT, KLT.

---

# Compressione

*Esame: esce spesso*

#### Domande d'esame

**Q27.** Quale dato NON va compresso lossy?\
Risposta: **c. Testo**.

Una foto da 24 megapixel in RGB occuperebbe 72 MB, ma il file JPEG ne pesa pochi. Comprimere vuol dire rappresentare la stessa informazione con **meno bit**, eliminando quello che è ripetuto o che non si nota.

**Ridondanza:** è ciò che si può togliere senza perdere informazione utile. Ce ne sono di tre tipi, e ogni tecnica di questo capitolo ne sfrutta almeno uno.

- **di codifica:** si usano più bit del necessario per i simboli → «Codifica di Huffman»
- **spaziale e temporale:** pixel vicini (o fotogrammi vicini) sono simili → «Run-length encoding», «Codifica differenziale»
- **percettivamente irrilevante:** informazione che l'occhio non nota → «Riquantizzazione», «JPEG»

**Lossless e lossy:**

- **lossless** (senza perdita): dopo la decompressione i dati sono identici, quindi $MSE=0$. Es. PNG
- **lossy** (con perdita): si scarta informazione, quindi in generale $MSE>0$. Es. JPEG

Il **testo** va compresso sempre **lossless**: perdere una lettera cambia il significato. Immagini, audio e video tollerano la compressione lossy, perché un pixel leggermente diverso non si nota.

## Entropia

*Esame: esce a volte*

#### Domande d'esame

**Q3.** Shannon: che sorgente serve perché il bitrate minimo sia l'entropia?\
Risposta: **b. A memoria zero**.

**Q10.** Probabilità di A, B, C, D per l'entropia massima?\
Risposta: **a. 25% ciascuno**.

Fino a dove si può comprimere senza perdere nulla? Dipende da quanto i dati sono **prevedibili**. Se un messaggio è fatto quasi solo di A, leggere un'altra A non dice niente di nuovo; se le lettere sono tutte ugualmente probabili, ognuna è una sorpresa. L'entropia misura questa sorpresa media, cioè l'informazione media per simbolo, in bit. Se il simbolo $i$ compare con frequenza $f_i$:

$$
E=-\sum_i f_i\log_2 f_i
$$

È **massima** quando i simboli sono **equiprobabili**: con 4 simboli, 25% ciascuno, $E=2$ bit. È zero se c'è un simbolo solo.

**Teorema di Shannon** (1948): *«per una sorgente discreta e a memoria zero, il bitrate minimo è pari all'entropia della sorgente»*. Una sequenza di $N$ simboli richiede quindi almeno $N\cdot E$ bit. "A memoria zero" vuol dire che ogni simbolo non dipende dai precedenti.

Il teorema dice qual è il limite, ma non come raggiungerlo. Per quello serve un algoritmo.

## Codifica di Huffman

*Esame: esce spesso*

#### Domande d'esame

**Q34.** Huffman: l'unica VERA?\
Risposta: **c. Viene usata nel JPEG**. La proprietà è sul **prefisso**, non sul suffisso.

**Q63.** Tabella di Huffman per AAAAABBC?\
Risposta: **a. A: 0, B: 11, C: 10**.

Nel codice Morse la E, frequentissima, è un solo punto, mentre la Q è lunga. L'idea di Huffman è la stessa: i simboli frequenti ricevono codici **corti**, quelli rari codici lunghi. In media si risparmia.

**Algoritmo** (Huffman, 1953 secondo le slide; l'articolo originale è del 1952), di tipo greedy:

1. si ordinano i simboli per frequenza
2. si uniscono i due meno frequenti in un nodo, con frequenza pari alla somma
3. si ripete finché resta un solo nodo (la radice dell'albero)
4. si assegna 0 a un ramo e 1 all'altro: il codice di un simbolo è il percorso dalla radice

I simboli rari vengono uniti per primi, quindi finiscono in fondo all'albero, hanno un percorso più lungo e un codice più lungo.

Proprietà:

- le codeword hanno **lunghezza variabile**
- **nessun codice è prefisso di altri codici**, quindi la decodifica non è ambigua. Con lunghezze diverse è indispensabile: senza separatori, chi legge deve capire da solo dove finisce un simbolo. È garantito perché i simboli stanno tutti sulle foglie
- è quasi ottimale: si avvicina al limite di Shannon
- si usa in **JPEG**, MPEG, CCITT, JBIG2

**Esempio:** `AABABCAACAAADDDD` (16 simboli). Frequenze A: 8, D: 4, B: 2, C: 2.

1. si uniscono B e C (4)
2. si uniscono BC e D (8)
3. si uniscono BCD e A (16)

Risultato: A: `1`, D: `00`, C: `010`, B: `011`. Totale $8\cdot1+4\cdot2+2\cdot3+2\cdot3=28$ bit, contro i 32 di un codice fisso a 2 bit. L'entropia è $E=1{,}75$, e $16\cdot1{,}75=28$: qui Huffman raggiunge il limite di Shannon. Succede perché le frequenze sono tutte potenze di 2 ($\frac12,\frac14,\frac18,\frac18$); di solito ci si avvicina soltanto.

**Esempio d'esame:** `AAAAABBC` (A: 5, B: 2, C: 1). Si uniscono B e C, poi con A: A: `0`, B: `11`, C: `10`. Una tabella come A: `0`, C: `01` non è valida, perché `0` è prefisso di `01`: leggendo uno 0 non si saprebbe se è una A o l'inizio di una C.

## Run-length encoding

*Esame: esce a volte*

#### Domande d'esame

**Q39.** RLE 3, 5, 1, 3: qual è la codeword di partenza?\
Risposta: **b. 000111110111**. Tre 0, cinque 1, uno 0, tre 1.

Huffman guarda solo quante volte compare un simbolo, non dove. Se però i valori uguali sono **vicini**, si può fare di meglio: invece di scrivere "bianco, bianco, bianco…" si scrive "100 bianchi". Si sostituisce quindi ogni sequenza di valori uguali con la sua **lunghezza**. Per un'immagine binaria si scrivono solo le lunghezze, perché 0 e 1 si alternano per forza (per convenzione si parte da 0).

**Esempio d'esame:** la codifica `3, 5, 1, 3` corrisponde a `000 11111 0 111`, cioè `000111110111`.

Non sempre conviene: se le sequenze sono corte, scrivere le lunghezze può costare più dei dati. Funziona bene sui piani alti dei «Bit plane», che hanno grandi zone uniformi.

## Codifica differenziale

#### Domande d'esame

**Q51.** Differenze $-2,5,-2$ con primo valore 100: il quarto valore?\
Risposta: **d. Nessuna delle precedenti**. I valori sono 100, 98, 103, 101.

Nelle foto due pixel vicini sono raramente identici, quindi il run-length serve a poco, ma sono quasi sempre **simili**. Si memorizza allora il primo valore e poi solo le **differenze** tra un valore e il precedente: sono numeri piccoli, che richiedono pochi bit.

**Esempio d'esame:** primo valore 100, differenze $-2,\ 5,\ -2$. I valori sono $100,\ 98,\ 103,\ 101$: il quarto è **101**.

## Riquantizzazione

Le tecniche viste finora sono reversibili. Questa è **lossy**: si usano meno bit per i valori, e quelli vicini diventano uguali. Esempio: in RGB a 24 bit si passa a 4 bit per R, 6 per G e 2 per B. Si usano 12 bit invece di 24, il 50% in meno. Il verde ne ha di più perché l'occhio è più sensibile al verde.

## JPEG

*Esame: esce spesso*

#### Domande d'esame

**Q2.** Perché il JPEG usa uno spazio luminanza-crominanza?\
Risposta: **d. Nessuna delle precedenti**. La (a) sarebbe giusta con «crominanza» al posto di «luminanza».

**Q65.** Perché il JPEG usa YCbCr?\
Risposta: **c. Luminanza e crominanza vengono campionate e quantizzate diversamente**.

**Q79.** Perché il JPEG usa YCbCr?\
Risposta: **a. Separa luminanza e crominanza e le comprime diversamente**.

**Q28.** Quale operazione NON fa parte del JPEG?\
Risposta: **c. Trasformata di Fourier**. Usa la DCT.

Il JPEG mette insieme tutto quello che si è visto. È **lossy**, e si basa su due debolezze dell'occhio: distingue male i dettagli di **colore** e nota poco le **alte frequenze**. I primi passi servono quindi a separare ciò che si nota da ciò che non si nota, la quantizzazione butta via il superfluo, e gli ultimi passi comprimono senza perdite quello che resta.

**Passi della codifica:**

1. **RGB → YCbCr**: luminanza e crominanza su canali separati, così si trattano in modo diverso (vedi «Spazi luminanza-crominanza»)
2. **sottocampionamento della crominanza**: per $C_b$ e $C_r$ si tiene un campione ogni quattro. È irreversibile, ma l'occhio è poco sensibile al colore. Solo con questo passo i dati si dimezzano: da 3 valori per pixel a $1+\frac14+\frac14=1{,}5$
3. **blocchi** $8\times8$: ogni blocco viene elaborato da solo, perché in una zona piccola i pixel si somigliano. Con compressione forte i bordi dei blocchi si vedono (effetto **quadrettatura**)
4. **level shift**: si sottrae 128, così i valori vanno da $-128$ a 127 e il grigio medio diventa 0
5. **DCT** (trasformata discreta del **coseno**, non di Fourier) su ogni blocco: il blocco viene scritto come somma di 64 immagini base, dalle più uniformi alle più dettagliate. Decorrela al massimo i valori e concentra l'energia nei primi coefficienti. Da sola **non comprime**: i coefficienti sono ancora 64
6. **quantizzazione**: ogni coefficiente si divide per un valore della tabella e si arrotonda, $\text{round}(F/Q)$. Per le alte frequenze $Q$ è grande e quasi tutti i risultati diventano 0. È il passo in cui si **perde informazione**. Il fattore di qualità QF (da 1 a 100) scala la tabella
7. **zig-zag**: i coefficienti si leggono a zig-zag, dalle basse alle alte frequenze, così gli zeri finiscono tutti in fondo, uno dopo l'altro (figura sotto)
8. **coefficiente DC** (il primo, la media del blocco): si codifica in modo **differenziale** rispetto al DC del blocco precedente, perché blocchi vicini hanno una luminosità simile
9. **coefficienti AC** (gli altri 63): si codificano con un run-length, come coppie (quanti zeri prima, valore). È qui che lo zig-zag torna utile
10. **Huffman** su tutto

![[Interazione e Multimedia/immagini/im121.png]]

**Esempio:** DC del blocco precedente $-17$, DC attuale $-26$: si codifica $\Delta=-26-(-17)=-9$. Il blocco intero si riduce da 512 bit ($64\cdot8$) a circa 72.

Il **JPEG2000** sostituisce la DCT con le **wavelet** e non ha la quadrettatura.

---

# Riepilogo per l'esame

## Formule

| Argomento | Formula |
| --- | --- |
| Immagine | $f=i\cdot r$ |
| Forward e inverse mapping | $[x\ y\ 1]=[v\ w\ 1]\,T$ e $[v\ w\ 1]=[x\ y\ 1]\,T^{-1}$ |
| Bilineare | $v(x,y)=ax+by+cxy+d$ |
| MSE | $\frac{1}{MN}\sum\sum(I'-I)^2$ |
| PSNR | $10\log_{10}\frac{S^2}{MSE}$ |
| Lente sottile | $\frac1u+\frac1v=\frac1f$ |
| Magnificazione | $m=\frac hk=\frac vu$ e $f=\frac{um}{m+1}$ |
| Pinhole | $r\approx\sqrt{\lambda d}$ |
| Angolo di campo | $2\arctan\frac{d}{2f}$ |
| Nyquist rate | $2N$ |
| Bit per $N$ livelli | $\log_2N$ |
| Quantizzazione uniforme | $\frac{LK}{N}$ |
| Quantizzazione logaritmica | $\frac{\log_2(L)\,K}{\log_2N}$ |
| Cromaticità | $x=\frac{X}{X+Y+Z}$ con $x+y+z=1$ |
| Differenza di colore | $\Delta E=\sqrt{\Delta L^{*2}+\Delta a^{*2}+\Delta b^{*2}}$ |
| Saturazione del pittore | $\frac{e_{picco}-e_{media}}{e_{picco}+e_{media}}$ |
| CMY | $C=255-R$, $M=255-G$, $Y=255-B$ |
| Luminanza | $Y=0{,}299R+0{,}587G+0{,}114B$ |
| Crominanza | $C_b=0{,}564(B-Y)+128$ e $C_r=0{,}713(R-Y)+128$ |
| Immagine indicizzata | $MN\lceil\log_2K\rceil+24K$ bit |
| Stretching | $255\,\frac{v-min}{max-min}$ |
| Equalizzazione | $s_k=(L-1)\sum_{j=0}^{k}\frac{n_j}{MN}$ |
| Negativo | $255-f$ |
| Logaritmo | $c\log(1+f)$ |
| Potenza | $c\,f^\gamma$ |
| Convoluzione | $g_{m,n}=\sum_i\sum_j h_{i,j}\,f_{m+i,n+j}$ |
| Sobel modulo | $\sqrt{\text{Sobel}_x^2+\text{Sobel}_y^2}$ |
| Codice Gray | $g_{m-1}=a_{m-1}$, $g_i=a_i\oplus a_{i+1}$ |
| DFT | $F(u,v)=\frac1{MN}\sum\sum f(x,y)\,e^{-i2\pi(ux/M+vy/N)}$ |
| Spettro, fase, potenza | $\sqrt{R^2+I^2}$, $\tan^{-1}\frac IR$, $R^2+I^2$ |
| Teorema della convoluzione | $\mathcal F\{f*h\}=F\cdot H$ |
| Distanza in frequenza | $D=\sqrt{(u-P/2)^2+(v-Q/2)^2}$ |
| Butterworth | $\frac{1}{1+(D/D_0)^{2n}}$ |
| Gaussiano | $e^{-D^2/2D_0^2}$ |
| Passa-alto | $1-H_{LP}$ |
| Entropia | $E=-\sum f_i\log_2f_i$ |

## Concetti che tornano spesso

- **Campionamento** → risoluzione spaziale. **Quantizzazione** → profondità di colore.
- L'interpolazione **stima**, non ricostruisce. Il nearest neighbor non crea colori nuovi, la bilineare sì.
- Con la bilineare l'ultima riga e l'ultima colonna restano fuori.
- La rotazione di **180°** non richiede interpolazione; scaling e demosaicing sì.
- PSNR infinito **solo** per immagini identiche, 0 se $MSE=S^2$, differenze impercettibili sopra 35 dB.
- **Bayer:** $1:2:1$, verdi sulle diagonali, dati salvati in RAW. Senza CFA niente colore.
- **Coni** → fovea, visione fotopica. **Bastoncelli** → periferia, visione scotopica, più numerosi.
- L'**aliasing** nasce dal campionamento, non dalla quantizzazione. Il **moiré** ne è un caso.
- **Geometrie:** RGB e CMY cubi, HSV cono (piramide esagonale), L\*a\*b\* sfera.
- **Additiva** (RGB): tutto al massimo → bianco. **Sottrattiva** (CMY): tre filtri → nero.
- **XYZ:** lineare da RGB, non percettivamente uniforme. **L\*a\*b\*:** non lineare, percettivamente uniforme.
- **Luminanza-crominanza:** YUV, YIQ, YCbCr, L\*a\*b\*. Non RGB, CMY, XYZ.
- **Da dove nascono:** HSV dal modello del pittore, CMY dalla sintesi sottrattiva, XYZ dalla teoria del tristimolo.
- **Metameri:** spettri diversi, stesso colore percepito.
- **Web safe:** solo 00, 33, 66, 99, CC, FF, in tutto 216 colori.
- **Re-indexing:** indici vicini a pixel vicini; l'ordine ottimo è un problema NP-hard.
- Stesso istogramma **non** vuol dire stessa immagine.
- Operatore puntuale ↔ **LUT**. N-Box e mediano non ce l'hanno.
- Il **negativo** è puntuale, invariante per traslazione e **non lineare**.
- Lo **stretching** produce sempre 0 e 255. L'**equalizzazione** non sempre migliora.
- **Schiarire:** logaritmo o $\gamma<1$. **Incupire:** $\gamma>1$.
- **Kernel** = risposta all'impulso di un operatore lineare e shift invariant. Mediano, minimo e massimo non sono lineari e non si applicano per convoluzione.
- Immagine uniforme: N-Box, binomiale e sharpening la lasciano uguale; Laplaciano, Sobel e Prewitt la portano a 0.
- **Sale e pepe** → mediano. **Rumore gaussiano** → media. Il minimo toglie il sale, il massimo il pepe.
- La media (N-Box) crea valori nuovi, mediano, minimo, massimo e replication no.
- **Gray code:** numeri consecutivi differiscono per un solo bit.
- **Potenza spettrale** = quadrato dello spettro. $F(0,0)$ = media dell'immagine.
- Fourier ↔ **teorema della convoluzione**. La FFT costa $N\log N$, mai $O(N)$.
- Solo il **Butterworth** ha un ordine $n$. Il passa-alto gaussiano agisce come un edge detector.
- **Shannon:** bitrate minimo = entropia, per sorgenti a memoria zero. Entropia massima con simboli equiprobabili.
- **Huffman:** lunghezza variabile, nessun codice è prefisso di un altro, usato nel JPEG.
- Il **testo** si comprime solo lossless.
- **JPEG:** YCbCr per trattare diversamente luminanza e crominanza, blocchi $8\times8$, **DCT** (non Fourier), DC differenziale, AC run-length, Huffman.
