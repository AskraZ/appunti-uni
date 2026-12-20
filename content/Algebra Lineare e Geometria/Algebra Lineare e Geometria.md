---
title: "Algebra Lineare e Geometria"
---

**Stato:** Non iniziato · **Esame:** 2026-12-22 · [Originale su Notion](https://app.notion.com/p/3b1479f394d4801bbd8ae1c81e0fc13a)

> 📚 **Appunti completi:** [[Algebra Lineare]]

# Strutture algebriche

Un'**operazione** su $A$ è una funzione $A\times A\to A$.

- **Semigruppo**: operazione associativa.
- **Monoide**: semigruppo con elemento neutro.
- **Gruppo**: monoide in cui ogni elemento ha l'inverso; si dice **abeliano** se l'operazione è commutativa.
- **Anello** $(A,+,\cdot)$: gruppo abeliano rispetto a $+$, semigruppo rispetto a $\cdot$, con le proprietà distributive.
- **Corpo**: anello in cui ogni elemento non nullo ha l'inverso moltiplicativo.
- **Campo**: corpo commutativo ($\mathbb Q,\mathbb R,\mathbb C,\mathbb Z_p$ con $p$ primo).

# Matrici

$M_{m,n}(K)$ è uno spazio vettoriale di dimensione $mn$.

**Prodotto righe per colonne**: $(AB)_{ij}=\sum_k a_{ik}b_{kj}$, definito se le colonne di $A$ sono quante le righe di $B$. È associativo e distributivo, **non commutativo**.

**Matrici particolari**: identità $I$, diagonale, triangolare, simmetrica ($A^T=A$), antisimmetrica ($A^T=-A$).

**Proprietà**: $(AB)^T=B^TA^T$; $\operatorname{tr}(A)=\sum a_{ii}$ e $\operatorname{tr}(AB)=\operatorname{tr}(BA)$.

# Determinanti

$$
\det A=\sum_{\sigma\in S_n}\operatorname{sgn}(\sigma)\,a_{1\sigma(1)}\cdots a_{n\sigma(n)}
$$

**Proprietà**

- $\det A^T=\det A$.
- Scambiando due righe il determinante cambia segno.
- Righe proporzionali $\implies\det=0$.
- Sommare a una riga un multiplo di un'altra non cambia il determinante.
- **Binet**: $\det(AB)=\det A\det B$.
- Per una matrice triangolare il determinante è il prodotto della diagonale.

**Laplace**: $\det A=\sum_j a_{ij}A_{ij}$ con complemento algebrico $A_{ij}=(-1)^{i+j}\det M_{ij}$. Sviluppando con i complementi di un'altra riga si ottiene $0$.

**Inversa**: esiste $\iff\det A\neq 0$, e $A^{-1}=\frac 1{\det A}\,\operatorname{adj}(A)^T$ (matrice dei complementi algebrici, trasposta).

# Sistemi lineari

$AX=B$, con $A$ matrice incompleta e $(A|B)$ matrice completa.

- **Cramer**: se $A$ è quadrata con $\det A\neq 0$ la soluzione è unica, $x_i=\frac{\det A_i}{\det A}$ ($A_i$ ha la colonna $i$ sostituita da $B$).
- **Rango**: ordine massimo di un minore non nullo, cioè il numero di pivot dopo la riduzione di Gauss. Teorema di Kronecker (orlati).

> ❗ **Rouché-Capelli**
>
> $AX=B$ è compatibile $\iff\operatorname{rg}A=\operatorname{rg}(A|B)=r$. In tal caso le soluzioni sono $\infty^{n-r}$ ($n$ incognite).

# Spazi vettoriali

Insieme $V$ con somma (gruppo abeliano) e prodotto per scalari di un campo $K$, compatibili.

**Sottospazio**: $W\neq\emptyset$ chiuso rispetto a somma e prodotto per scalari, ovvero $\lambda u+\mu w\in W$.

- $U\cap W$ è un sottospazio, $U\cup W$ in generale no.
- **Somma**: $U+W=\{u+w\}$, diretta se $U\cap W=\{0\}$.
- **Grassmann**: $\dim(U+W)=\dim U+\dim W-\dim(U\cap W)$.

**Lineare indipendenza**: $\sum\lambda_iv_i=0\implies\lambda_i=0$ per ogni $i$. Una **base** è un insieme di generatori linearmente indipendenti; tutte le basi hanno lo stesso numero di elementi, la **dimensione**. In uno spazio di dimensione $n$, $n$ vettori indipendenti sono una base.

**Rango**: dimensione dello spazio delle righe $=$ dimensione dello spazio delle colonne.

**Sistema omogeneo**: le soluzioni di $AX=0$ formano un sottospazio di dimensione $n-\operatorname{rg}A$.

> 💡 **Esercizi tipici sui sottospazi**
>
> - **Da equazioni a base**: si risolve il sistema; i parametri liberi danno i vettori della base, quindi $\dim=n-\operatorname{rg}$.
> - **Da generatori a equazioni**: $v\in\langle v_1,\dots,v_k\rangle\iff\operatorname{rg}(v_1,\dots,v_k,v)=\operatorname{rg}(v_1,\dots,v_k)$; si annullano gli orlati.
> - **Somma**: unione dei generatori, poi si estrae una base.
> - **Intersezione**: unione delle equazioni, oppure Grassmann.

# Applicazioni lineari

$f:V\to W$ con $f(\lambda u+\mu v)=\lambda f(u)+\mu f(v)$.

- **Nucleo**: $\ker f=\{v:f(v)=0\}$. Si ha $f$ iniettiva $\iff\ker f=\{0\}$.
- **Immagine**: $\operatorname{Im}f$ è generata dalle immagini di una base. Per una matrice, $\operatorname{Im}$ è lo spazio delle colonne e $\dim\operatorname{Im}=\operatorname{rg}A$.

> ❗ **Teorema delle dimensioni**
>
> $$
> \dim V=\dim\ker f+\dim\operatorname{Im}f
> $$

- **Isomorfismo**: applicazione lineare biettiva; esiste $\iff\dim V=\dim W$. Un endomorfismo è iniettivo $\iff$ suriettivo $\iff$ biettivo.
- **Composizione**: corrisponde al prodotto delle matrici associate.
- **Controimmagine** di $w$: si risolve $AX=w$; le soluzioni sono $v_0+\ker f$.

# Matrice associata e diagonalizzazione

Un'applicazione lineare è determinata dai valori su una base. La matrice associata $M^{\mathcal B}_{\mathcal C}(f)$ ha per colonne le coordinate (in $\mathcal C$) delle immagini dei vettori di $\mathcal B$.

**Matrici simili**: $B=P^{-1}AP$; hanno stesso determinante, traccia, rango e polinomio caratteristico.

**Autovalore** $\lambda$: $\exists v\neq 0$ con $f(v)=\lambda v$. Gli autovalori sono le radici del polinomio caratteristico $p(\lambda)=\det(A-\lambda I)$; l'autospazio è $V_\lambda=\ker(A-\lambda I)$.

- **Molteplicità algebrica** $m_a$: molteplicità di $\lambda$ come radice di $p$.
- **Molteplicità geometrica**: $m_g=\dim V_\lambda=n-\operatorname{rg}(A-\lambda I)$, e vale $1\leq m_g\leq m_a$.

> ❗ **Criterio di diagonalizzabilità**
>
> $A$ è diagonalizzabile $\iff$ tutti gli autovalori stanno in $K$ e $m_a=m_g$ per ognuno. Con $n$ autovalori distinti $A$ è sempre diagonalizzabile. Le matrici simmetriche reali sono diagonalizzabili (anche con base ortonormale).
>
> Si ha $D=P^{-1}AP$, dove $P$ ha per colonne gli autovettori.

> 💡 **Esercizio d'esame tipico (endomorfismo con parametro)**
>
> 1. Si scrive la matrice associata.
> 2. Si studia il rango al variare del parametro (determinante), per ottenere nucleo e immagine.
> 3. Si calcola $p(\lambda)$ e si trovano gli autovalori.
> 4. Per gli autovalori multipli si controlla $m_g=m_a$, cioè $n-\operatorname{rg}(A-\lambda I)$.
> 5. Si trova una base di autovettori e la matrice $P$.

# Geometria

**Prodotto scalare** standard $u\cdot v=\sum u_iv_i$; norma $\|v\|=\sqrt{v\cdot v}$; $\cos\theta=\frac{u\cdot v}{\|u\|\|v\|}$; ortogonali $\iff u\cdot v=0$.

**Prodotto vettoriale** in $\mathbb R^3$: $u\wedge v$, ortogonale a entrambi, con $\|u\wedge v\|=$ area del parallelogramma.

## Nel piano

- **Retta**: $ax+by+c=0$, con direzione $(-b,a)$ e normale $(a,b)$. Forma parametrica $P=P_0+t\,v$.
- **Parallele** $\iff$ normali proporzionali; **perpendicolari** $\iff a a'+bb'=0$.
- **Piano proiettivo**: coordinate omogenee $(x_0:x_1:x_2)$, con $x=\frac{x_1}{x_0}$ e $y=\frac{x_2}{x_0}$. I punti impropri hanno $x_0=0$; due rette parallele si incontrano nel punto improprio $(0:-b:a)$. La retta per due punti si trova con il determinante $3\times 3$.
- **Fasci di rette**: $\lambda r+\mu s=0$, proprio se le rette si incontrano, improprio se sono parallele.

## Nello spazio

- **Piano**: $ax+by+cz+d=0$ con normale $(a,b,c)$.
- **Retta**: intersezione di due piani, oppure in forma parametrica $P_0+t\,v$.
- **Posizione reciproca di due rette**: incidenti, parallele, sghembe. Si guarda il rango della matrice dei 4 piani: sono complanari $\iff\det=0$.
- **Distanze**: punto-piano $\frac{|ax_0+by_0+cz_0+d|}{\sqrt{a^2+b^2+c^2}}$; tra rette sghembe si usa la proiezione del vettore $P_1P_2$ sulla direzione $u\wedge v$.
- **Fascio di piani** per una retta: $\lambda\pi_1+\mu\pi_2=0$.

# Coniche

$a_{11}x^2+2a_{12}xy+a_{22}y^2+2a_{13}x+2a_{23}y+a_{33}=0$, con matrice simmetrica $B$ $3\times 3$ e $A$ il blocco $2\times 2$ dei termini quadratici.

- **Riducibile** (coppia di rette) $\iff\det B=0$.
- **Irriducibile**, classificata con $\det A$:
  - $\det A>0$ ellisse (reale o immaginaria);
  - $\det A=0$ parabola;
  - $\det A<0$ iperbole (equilatera se $\operatorname{tr}A=0$).
- **Circonferenza**: $a_{11}=a_{22}$ e $a_{12}=0$.

**Punti impropri**: si risolve la parte quadratica $=0$; per l'iperbole sono 2 reali, per la parabola 1 doppio, per l'ellisse 2 immaginari.

**Tangente** in $P_0$ sulla conica: ${}^tP_0\,B\,X=0$ (polare di $P_0$). Gli **asintoti** sono le tangenti nei punti impropri. Il **centro** è il polo della retta impropria: si risolve $A\binom xy=-\binom{a_{13}}{a_{23}}$. Gli **assi** passano per il centro con le direzioni degli autovettori di $A$.

**Forma canonica** con gli invarianti ortogonali $\det B$, $\det A$, $\operatorname{tr}A$: per le coniche a centro $\lambda_1X^2+\lambda_2Y^2+\frac{\det B}{\det A}=0$, con $\lambda_i$ autovalori di $A$; per la parabola $\lambda Y^2\pm2\sqrt{-\frac{\det B}{\lambda}}\,X=0$.

**Eccentricità**: $e<1$ ellisse, $e=1$ parabola, $e>1$ iperbole; il luogo è definito da fuoco e direttrice come $PF=e\cdot d(P,\text{dir})$.

**Fasci di coniche**: $\lambda C_1+\mu C_2=0$, con 4 punti base. Le coniche degeneri del fascio si trovano con $\det(\lambda B_1+\mu B_2)=0$.
