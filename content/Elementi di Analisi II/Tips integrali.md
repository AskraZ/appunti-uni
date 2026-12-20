---
title: "Tips integrali"
---

*Importata dal vault Obsidian.*

# Integrazione per Parti
Gli integrali per parti si utilizzano quando abbiamo un integrale di due funzioni che si moltiplicano.
$$
\int fg'\ dx=f\cdot g -\int f'g \ dx
$$
si sceglie un Fattore Differenziale (FD) ed un Fattore Finito (FF).
- Fattore Differenziale: la funzione che integri ad ogni passaggio 
- Fattore Finito: la funzione che derivi ad ogni passaggio 
---
$\int e^{x}x dx\to FF=e^{x}, FD=x$
$$
e^{x}x-\int e^{x}dx=e^{x}x-e^{x}+c
$$
# Integrazione Per Sostituzione
1. Individuare una parte dell'integrale da identificare come $t=g(x)$
> 💡 **Suggerimento**
>Di solito conviene scegliere l'argomento di una radice, di un logaritmo, di una funzione trigonometrica, l'esponente di una potenza o un denominatore 
2. Calcolare il differenziale $dt=g'(x)dx$ e possiamo ricavare $dx = \frac{dt}{g'(x)}$
3. Sostituire tutto nell'integrale
4. Risolvere l'integrale in $dt$
5. Sostituisci tutto con le variabili originali 
> ⚠️ **Attenzione**
>RICORDARE IL $+c$

## Esempio
$$
\int x\sqrt{ x^{2}+1 } \ dx
$$
la parte scomoda di questo integrale sarebbe $x^{2}+1$ quindi sostituiamo $t=x^{2}+1$.
il differenziale sarebbe $dt=2xdx$ che trasformiamo in $\frac{1}{2}dt=xdx$.
quindi l'integrale diventa
$$
\int \sqrt{ t } \cdot\frac{1}{2}dt\to \frac{1}{2}\int\sqrt{ t }\ dt \to \frac{1}{2}\int t^{1/2}dt
$$
usando la regola della potenza abbiamo che $\int x^{n}=\frac{x^{n+1}}{n+1}+c$
$$
\frac{1}{2}\frac{t^{\frac{1}{2}+1}}{\frac{1}{2}+1}+c \to \frac{1}{2}\frac{t^{\frac{3}{2}}}{\frac{3}{2}}+c\to \frac{1}{2} \frac{2}{3}t^{\frac{3}{2}}+c\to \frac{2}{6}t^{\frac{3}{2}}+c=\frac{1}{3}t^{\frac{3}{2}}+c
$$
sostituiamo $t = x^{2}+1$
$$
\frac{1}{3}(x^{2}+1)^{\frac{3}{2}}+c
$$
e abbiamo risolto l'integrale $\int x\sqrt{ x^{2}+1 } \ dx=\frac{1}{3}(x^{2}+1)^{\frac{3}{2}}+c$

---
# Teoria
## Caratterizzazione delle Primitive
Sia $F$ una primitiva di $f$ in $(a,b)$.
Allora, tutte e sole le primitive di $f$ in $(a,b)$ sono le funzioni $F(x)+k$, al variare di $k\in \mathbb {R}$
### Dimostrazione
Se $F$ e' una primitiva di $f$ in $(a,b)$ e $k\in \mathbb {R}$, posto $G(x)=F(x)+k$, si ha subito $G'(x)=f(x)+0=f(x) \ \forall x\in(a,b)$.
Viceversa, se $F$ e $G$ sono due primitive di $f$ in $(a,b)$ la funzione differenza:
$$
H(x)=G(x)-F(x) \ \ \ \forall x\in(a,b)
$$
e' derivabile in $(a,b)$ e si ha:
$$
H'(x)=G'(x)-F'(x)=f(x)-f(x)=0 \ \ \ \forall x\in(a,b)
$$
Per il teorema sulle funzioni con derivata identicamente nulla (conseguenza del teorema di Lagrange) $H$ e' costante in $(a,b)$ e quindi esiste $k\in \mathbb{R}$ tale che $F(x)-G(x)=k, \ \ \ \forall x\in(a,b)$.
Da questo teorema segue che ogni funzione , se ha una primitiva, ne ha infinite.
## Integrale Definito di Riemann
Sia $f:(a,b)\to R$ continua.
Chiameremo decomposizione di $[a,b]$ ogni insieme di punti
$$
D=\{x_{0},x_{1},\dots,x_{n-1},x_{n}\}
$$
tali che
$$
a=x_{0}<x_{1}<\dots<x_{n-1}<x_{n}=b
$$
I punti $x_{0},x_{1},\dots,x_{n}$ si chiamano capisaldi della decomposizione. il numero
$$
|D|=\max\{(x_{1}-x_{0}),(x_{2}-x_{1}),\dots,(x_{n},x_{n-1})\} \tag{Ampiezza di D}
$$
Sia $D=x_{0},x_{1},\dots,x_{n-1},x_{n}$ una decomposizione di $[a,b]$.
Essa suddivide l'intervallo $[a,b]$ nell'unione degli intervalli $I_{i}=[x_{i-1},x_{i}]$, $i=1,\dots,n$.
poiche' $f$ e' continua in ognuno degli intervalli $I_{i}$, e' ivi dotata di massimo e minimo assoluto.
Siano $y_{i},z_{i}\in I_{i}$ tali che
$$
f(y_{i})=\min_{I_{i}}f, \ \ \ f(z_{i})=\max_{I_{i}}f
$$
allora
$$
s(f,D)=\sum^{n}_{i=1}f(y_{i})(x_{i}-x_{i-1}) \tag{Somma inferiore}
$$
$$
S(f,D)=\sum^{n}_{i=1}f(z_{i})(x_{i}-x_{i-1}) \tag{Somma superiore}
$$
> 📝 **Nota**
>$\forall D\implies s(f,D)\leq S(f,D)$

### Definizione Integrale
$$
\int^{b}_{a}f(x)dx=\sup \underline{S}=\inf\overline{S}
$$
**![[Elementi di Analisi II/immagini/Immagine_JPEG-43BC-9434-83-0.jpeg]]

#### Esempio
Consideriamo la funzione $f(x)=k \ \ \forall x \in(a,b)$, Qualunque sia la Decomposizione scelta si ha:
$$
s(f,D)=S(f,D)=k(b-a)
$$
> ❗ **Importante**
> $$
> \int^{b}_{a}f(x)dx=\begin{cases}0 & a=b \\  -\int^{a}_{b}f(x)dx & a>b\end{cases}
> $$

### Proprietà Integrali
1. Additiva 
Se $f$ e' continua in $(\alpha,\beta)$
$$
\int^{b}_{a}f(x)dx=\int^{c}_{a}f(x)dx+\int^{b}_{c}f(x)dx
$$
qualunque siano $a,b,c\in (\alpha,\beta)$
2. Distributiva 
Se $f,g$ sono continue in $(\alpha,\beta), a,b\in (\alpha,\beta), c_{1},c_{2}\in \mathbb {R}$
$$
\int^{b}_{a}(c_{1}f(x)+c_{2}g(x))dx=c_{1}\int^{b}_{a}f(x)dx+c_{2}\int^{b}_{a}g(x)dx
$$
3. Proprieta' della Media (Per Riemann)
Sia $f$ continua in $[a,b]$. posto $m=\min_{[a,b]}f$ e $M=max_{[a,b]}f$ si ha
$$
m(b-a)\leq \int^{b}_{a}f(x)dx\leq M(b-a)
$$
Inoltre $\exists c\in [a,b]:$
$$
\int^{b}_{a}f(x)dx=f(c)(b-a)
$$
4. Prima proprieta' di Monotonia (Per Riemann)
Sia $f$ continua in $[a,b]$ e tale che $f(x)\geq 0$ per ogni $x \in[a,b]$.
$$
\int^{b}_{a}f(x)dx\geq 0
$$
5. Seconda proprieta' di Monotonia (Per Riemann)
Siano $f,g$ continue in $[a,b]$ e tali che $f(x)\leq g(x)$ per ogni $x\in (a,b)$ 
$$
\int^{b}_{a}f(x)dx\leq \int^{b}_{a}g(x)dx
$$
## Funzione Integrale
Sia $f:(\alpha,\beta)\to \mathbb{R}$ continua, e sia $x_{0}\in (\alpha,\beta)$.
Per ogni $x\in (\alpha,\beta)$ l'integrale definito $\int^{x}_{x_{0}}f(t)dt$ e' un numero (che dipende da $x$).
Possiamo quindi considerare la funzione $F:(\alpha,\beta)\to \mathbb{R}$ definita mediante:
$$
F(x)=\int^{x}_{x_{0}}f(t)dt, \ \ \ \forall x \in(\alpha,\beta)\tag{Funzione integrale di f di punto iniziale $x_{0}$}
$$
Ovviamente $F(x_{0})=0$
### Teorema di derivazione della funzione Integrale
Siano $f:(\alpha,\beta)\to \mathbb{R}$ continua, $F$ una funzione integrale di $f$.
Allora, $F$ e' derivabile e si ha $F'(x)=f(x)\ \ \forall x \in (\alpha,\beta)$.
#### Dimostrazione
Consideriamo la funzione integrale $F$ di punto iniziale $x_{0}$.
Proviamo la tesi in un punto $c\in(\alpha,\beta)$. Consideriamo il rapporto incrementale $r(x)$ della funzione $F$ nel punto $c$.
Usando la definizione di $F$ e la proprieta' additiva dell'integrale definito, se $x\in(\alpha,\beta), x\neq c$ si ha:
$$
r(x)=\frac{F(x)-F(c)}{x-c}=\frac{{\int^{x}_{x_{0}}f(t)dt-\int^{c}_{x_{0}}f(t)dt}}{x-c}=\frac{\int^{x}_{c}f(t)dt}{x-c}
$$
Se $x>c$, dal teorema della media applicato alla restrizione di $f$ in $[c,x]$ segue che esiste $y\in[c,x]$ tale che:
$$
\frac{\int^{x}_{c}f(t)dt}{x-c}=f(y)
$$
Se $x<c$ si ha
$$
r(x)=\frac{{-\int^{x}_{c}f(t)dt}}{-(x-c)}=\frac{{\int^{c}_{x}f(t)dt}}{c-x}
$$
### Teorema Fondamentale del Calcolo integrale
Una funzione continua in un intervallo e' dotata di primitiva.

---
Trovare la funzione $F$ primitiva in $]0,+\infty[$ tale che $F(2)=5$
$$
f(x)=\frac{\sin x}{x}, \ \ \forall x>0
$$
Dato che ogni funzione integrale e' una primitiva di $f$, basta porre:
$$
F(x)=\int^{x}_{2}\frac{{\sin t}}{t}dt+5
$$
---
Derivare la funzione integrale definita in $]0,=\infty[$ dalla legge 
$$
F(x)=\frac{\sin t}{t}dt, \ \ \forall x>0
$$
Essendo $f$ continua allora:
$$
F'(x)=\frac{\sin x}{x}
$$
---
Derivare la funzione definita in $]0,=\infty[$ dalla legge
$$
F(x)=\int^{1}_{x}\frac{\sin t}{t}dt, \ \ \forall x>0
$$
Non e' una funzione integrale perche' l'estremo inferiore e' variabile, ma possiamo fare:
$$
\int^{1}_{x}\frac{{\sin t}}{t}dt=-\int^{x}_{1}\frac{\sin t}{t}dt
$$
e quindi abbiamo 
$$
F'(x)=-\frac{{\sin x}}{x}
$$
---
Derivare la funzione definita in $]0,+\infty[$ dalla legge
$$
F(x)=\int^{x^{3}}_{1}\frac{\sin t}{t}dt
$$
$F$ e' composta mediante $g(x)=x^{3}$ quindi applichiamo $\int^{g(x)}_{a}f(t)dt=f(g(x))g'(x)$
$$
F'(x)=\frac{\sin x^{3}}{x^{3}}3x^{2}=\frac{3\sin x^3}{x}
$$
---
Derivare la funzione definita in $]0,+\infty[$ dalla legge
$$
F(x)=\int^{2}_{x^{4}}\frac{\sin t}{t}dt+\int^{\log x}_{2}\frac{\sin t}{t}dt
$$
e quindi 
$$
F(x)=-\int^{x^{4}}_{2}\frac{\sin t}{t}dt+\int^{\log x}_{2}\frac{\sin t}{t}dt=\int^{\log x}_{2}\frac{\sin t}{t}dt-\int^{x^{4}}_{2}\frac{\sin t}{t}dt
$$
$$
\frac{d}{dx}\left( \int^{\log x}_{2}\frac{\sin t}{t}dt=\frac{\sin (\log x)}{\log x}\cdot \frac{1}{x} \right)
$$
$$
\frac{d}{dx}\left( -\int^{x^{4}}_{2}\frac{\sin t}{t}dt=-\frac{\sin x^{4}}{x^{4}}\cdot 4x^3 \right)
$$
e quindi abbiamo 
$$
F'(x)=\frac{\sin (\log x)}{\log x}\cdot \frac{1}{x}-\frac{\sin x^{4}}{x^{4}}\cdot 4x^3
$$
### Teorema fondamentale del calcolo integrale
Sia $f:(\alpha,\beta)\to \mathbb{R}$ una funzione continua, e sia $f$ una sua primitiva.
Se $a,b\in(\alpha,\beta)$ , si ha
$$
\int^{b}_{a}f(x)dx=F(b)-F(a)=[F(x)]^{b}_{a}
$$
#### Dimostrazione
La funzione $G(x)=\int^{x}_{a}f(t)dt$ e' una primitiva di $f$, quindi esiste una costante $k$ tale che, per ogni $k\in(\alpha,\beta)$, si ha $F(x)=G(x)+k$.
In particolare, per $x=a$ ne segue $F(a)=k$ quindi $F(x)=G(x)+F(a)$.
Calcolando i due membri per questa eguaglianza per $x=b$ ne segue:
$F(b)=\int^{b}_{a}f(x)dx+F(a)$ 
##### Esempi
$$
\int^{4}_{1}x^{2}dx
$$
1. Troviamo la primitiva 
$$
\int^{4}_{1}x^{2}dx=\frac{x^{3}}{3}
$$
2. Adesso applichiamo $G(b)-G(a)$
$G(a)=\frac{1}{3}$ e $G(b)=\frac{64}{3}$
$$
G(b)-G(a)=\frac{64}{3}-\frac{1}{3}=\frac{63}{3}=21
$$
---
$$
\int^{\frac{\pi}{4}}_{\frac{\pi}{2}}\cos xdx=[\sin x]^{\frac{\pi}{4}}_{\frac{\pi}{2}}=\sin\frac{\pi}{4}-\sin \frac{\pi}{2}=\frac{\sqrt{ 2 }}{2}-1
$$
---
## Integrale Indefinito
$$
\int f(x)dx
$$
l'insieme formato dalle primitive di $f$, se $f$ e' dotata di primitive, l'insieme vuoto se $f$ non ha primitive.
$$
\int f(x)dx=F(x)+k \ \ \ \forall k\in \mathbb{R}
$$
e dato che tutte le primitive di una funzione sono variazioni di $F(x)+k$ perche' differiscono per una costante, allora questa e' la forma delle funzioni contenute dentro $\int f(x)dx$.
### Integrali notevoli
- $\int e^{x}dx=e^{x}+k$
- $\int \cos xdx=\sin x+k$
- $\int \sin xdx=-\cos x+k$
- $\int\frac{1}{x^{2}+1}dx=\arctan x+k$
- $\int \frac{1}{\sqrt{ 1-x^{2} }}=\arcsin x+k$
- $\int x^{\alpha}dx=\frac{x^{\alpha+1}}{\alpha + 1}+k$
- $\int \frac{1}{x}dx=\log |x|+k$
Se si ha una situazione del tipo $\int f(g(x))g'(x)$ abbiamo:
- $\int e^{f(x)}f'(x)dx=e^{f(x)}+k$
- $\int \cos(f(x))f'(x)dx=\sin(f(x))+k$
- $\int \sin(f(x))f'(x)dx=-\cos (f(x))+k$
