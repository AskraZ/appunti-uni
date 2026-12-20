---
title: "Equazioni Differenziali"
---

*Importata dal vault Obsidian.*

Siano $A$ un sottinsieme di $\mathbb{R^{n+1}}$ e $F:A\to \mathbb{R}$ una funzione reale definita in $A$.
Si dice equazione differenziale di ordine $n$ in forma normale o esplicita, e si indica con
$$
y^{(n)}=F(x,y,y',y'',\dots,y^{n-1})
$$
il problema di identificare delle funzioni $y(x)$ che chiameremo soluzioni o integrali dell'equazione differenziale.
$$
y:(a,b)\to \mathbb{R}, \ \ \ (a,b)\in\mathbb{R}
$$
tali che:
- $y(x)$ e' derivabile $n$ volte in $(a,b)$
- $(x,y,y'(x),\dots,y^{n-1}(x))\in A\ \ \forall x\in(a,b)$
- per ogni $x\in(a,b)$ si ha $y^{(n)}(x)=F(x,y(x),y'(x),\dots,y^{n-1}(x))$
# Equazioni lineari del primo ordine
Siano $a,f$ due funzioni reali definite nell'intervallo $(\alpha,\beta)$. L'equazione del primo ordine
$$
y'+a(x)y=f(x)\tag{equazione del primo ordine lineare}
$$
Essa e' il problema di determinare funzioni reali definite in un intervallo $I\subseteq (\alpha,\beta)$, derivabili e tali che si abbia: 
$$
y'(x)+a(x)y(x)=f(x), \ \forall x\in I
$$
---
Consideriamo l'equazione differenziale
$$
y'(x)=-a(x)y(x)
$$
se poniamo $y(x)=0$ allora abbiamo una prima soluzione infatti $y'(x)=0$ e quindi $0=-a(x)\cdot0$.
Supponendo invece $y(x)\neq 0$ possiamo dividere entrambi i lati per $y(x)$:
$$
\frac{y'(x)}{y(x)}=-a(x)
$$
La primitiva di $\frac{y'(x)}{y(x)}$ e' $\frac{d}{dx}(\log|y(x)|)=\frac{1}{y(x)}\cdot y'(x)$ e quella di $-a(x)$ la definiamo come $A(x)$.
$$
\log|y(x)|=-A(x)+c
$$
$$
e^{\log|y(x)|}=e^{-A(x)+c}\tag{applichiamo esponenziale ambo i lati}
$$
$$
|y(x)|=e^{-A(x)+c}
$$
$$
|y(x)|=e^{-A(x)}\cdot e^{c}
$$
sostituiamo $e^{c}$ con una costante $k$.
$$
y(x)=\pm ke^{-A(x)}\tag{formula soluzione eq. diff. primo ord. omogenee}
$$
## Metodo di Lagrange della variazione della costante
Adesso cerchiamo una soluzione del tipo
$$
\overline{y}(x)=k(x)e^{-A(x)}, \ x\in(\alpha,\beta)
$$
adesso sostituiamo la costante $k$ con una funzione $k(x)$ derivabile, imponendo che $\overline{y}(x)$ sia soluzione della scorsa formula e ricorda che $A'(x)=a(x)$:
$$
\overline{y}'(x)=k'(x)e^{-A(x)}-k(x)e^{-A(x)}a(x)
$$
sostituiamo adesso nella equazione $y'+ay=f(x)$
$$
\underbrace{k'(x)e^{-A(x)}-k(x)e^{-A(x)}a(x)}_{y'}+\underbrace{a(x)k(x)e^{-A(x)}}_{y}=f(x)
$$
semplifichiamo secondo e terzo termine
$$
k'(x)e^{-A(x)}=f(x)
$$
$$
k'(x)\underbrace{e^{-A(x)}e^{A(x)}}_{=1}=f(x)e^{A(x)}
$$
$$
\overline{y}(x)=e^{-A(x)}\int f(x)e^{A(x)}dx
$$
