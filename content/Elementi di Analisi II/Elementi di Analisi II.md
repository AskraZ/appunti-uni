---
title: "Elementi di Analisi II"
---

**Stato:** In corso · [Originale su Notion](https://app.notion.com/p/3f3479f394d480ebb80ed914676ae22c)

> 📚 **Appunti completi:** [[Analisi 2]] · [[Tips integrali]] · [[Equazioni Differenziali]]

# Integrali indefiniti

> 📝 **Definizione**
>
> $F$ è una **primitiva** di $f$ su un intervallo $I$ se $F'(x)=f(x)$ $\forall x\in I$. L'insieme delle primitive è l'**integrale indefinito** $\int f(x)\,dx$.

> ❗ **Caratterizzazione delle primitive**
>
> Se $F$ è una primitiva di $f$ su $I$, allora tutte e sole le primitive sono $F+c$, $c\in\mathbb R$.

**Dimostrazione.** $F+c$ è primitiva perché $(F+c)'=f$. Viceversa, se $G$ è primitiva, $(G-F)'=0$ su un intervallo, quindi per Lagrange $G-F$ è costante. ∎

**Integrali notevoli**

$$
\int x^\alpha dx=\frac{x^{\alpha+1}}{\alpha+1} \quad \int\frac 1x dx=\ln|x| \quad \int e^x dx=e^x \quad \int\sin x\,dx=-\cos x \quad \int\cos x\,dx=\sin x
$$

$$
\int\frac 1{1+x^2}dx=\arctan x \quad \int\frac 1{\sqrt{1-x^2}}dx=\arcsin x \quad \int\frac 1{\cos^2x}dx=\tan x \quad \int\frac{f'(x)}{f(x)}dx=\ln|f(x)|
$$

**Linearità**: $\int(\alpha f+\beta g)=\alpha\int f+\beta\int g$, che permette la decomposizione in somma.

## Per parti

$$
\int f\,g'\,dx=f\,g-\int f'\,g\,dx
$$

Si deriva il polinomio o il logaritmo e si integra l'esponenziale o la funzione trigonometrica. Con $e^x\sin x$ si integra due volte e si risolve l'equazione nell'integrale. Per $\int\ln x$ si prende $g'=1$.

## Per sostituzione

- **Primo teorema**: $\int f(g(x))g'(x)\,dx=\left[\int f(t)\,dt\right]_{t=g(x)}$.
- **Secondo teorema**: $x=\varphi(t)$ invertibile, $dx=\varphi'(t)\,dt$.

Sostituzioni tipiche:

- $\sqrt{1-x^2}\to x=\sin t$;
- $\sqrt{ax+b}\to t=\sqrt{ax+b}$ (razionalizzazione);
- funzioni razionali di $\sin$ e $\cos$ $\to t=\tan\frac x2$, con $\sin x=\frac{2t}{1+t^2}$, $\cos x=\frac{1-t^2}{1+t^2}$, $dx=\frac{2}{1+t^2}dt$.

**Polinomi trigonometrici**: con potenze dispari si spezza una potenza e si usa $\sin^2+\cos^2=1$; con potenze pari si usano le formule di bisezione $\sin^2x=\frac{1-\cos 2x}2$ e $\cos^2x=\frac{1+\cos 2x}2$.

## Funzioni razionali fratte $\frac{N(x)}{D(x)}$

1. Se $\deg N\geq\deg D$, si esegue la divisione: $\frac ND=Q+\frac RD$.
2. Si fattorizza $D$ e si decompone in fratti semplici:
   - radici reali distinte $\to\frac A{x-a}$;
   - radice multipla $\to\frac{A_1}{x-a}+\dots+\frac{A_k}{(x-a)^k}$;
   - trinomio con $\Delta<0$ $\to\frac{Bx+C}{x^2+px+q}$.
3. Si integrano i fratti semplici. Per $\frac{Bx+C}{x^2+px+q}$ si crea al numeratore la derivata del denominatore (parte $\ln$); il resto si porta, completando il quadrato, alla forma $\frac 1{(x+\frac p2)^2+k^2}\to\frac 1k\arctan\frac{x+p/2}k$.

# Integrale definito (Riemann)

Si suddivide $[a,b]$ e si considerano le somme inferiori $s(P)$ e superiori $S(P)$. $f$ limitata è **integrabile** se $\sup_P s(P)=\inf_P S(P)$, e quel valore è $\int_a^bf$. Le funzioni continue e quelle monotone sono integrabili.

**Proprietà**

- Linearità e additività: $\int_a^b=\int_a^c+\int_c^b$.
- Monotonia: $f\leq g\implies\int f\leq\int g$.
- $\left|\int f\right|\leq\int|f|$.
- **Teorema della media**: per $f$ continua, $\exists c\in[a,b]: \int_a^bf=f(c)(b-a)$.

> ❗ **Teorema fondamentale del calcolo integrale**
>
> Se $f$ è continua su $[a,b]$, la funzione integrale $F(x)=\int_a^xf(t)\,dt$ è derivabile e $F'(x)=f(x)$. Di conseguenza, per ogni primitiva $G$,
>
> $$
> \int_a^bf(x)\,dx=G(b)-G(a)
> $$

**Dimostrazione.** Si ha $\frac{F(x+h)-F(x)}h=\frac 1h\int_x^{x+h}f=f(c_h)$ per il teorema della media, con $c_h$ tra $x$ e $x+h$. Per $h\to 0$, $c_h\to x$ e, per la continuità di $f$, $F'(x)=f(x)$. Inoltre $G=F+c$ per la caratterizzazione delle primitive, quindi $G(b)-G(a)=F(b)-F(a)=\int_a^bf$. ∎

Più in generale $\frac d{dx}\int_{a}^{g(x)}f(t)\,dt=f(g(x))\,g'(x)$.

**Interpretazione geometrica**: $\int_a^bf$ è l'area con segno; l'area effettiva tra due curve è $\int_a^b|f-g|$.

# Equazioni differenziali lineari

Un'equazione di ordine $n$ lega $y,y',\dots,y^{(n)}$. Il **problema di Cauchy** assegna anche $y(x_0),\dots,y^{(n-1)}(x_0)$.

## Primo ordine: $y'+a(x)y=b(x)$

- **Omogenea**: $y=c\,e^{-A(x)}$ con $A$ primitiva di $a$.
- **Formula risolutiva**:

$$
y(x)=e^{-A(x)}\left(\int b(x)\,e^{A(x)}dx+c\right)
$$

Si ottiene con la **variazione della costante (Lagrange)**: si pone $y=c(x)e^{-A(x)}$, da cui $c'(x)=b(x)e^{A(x)}$.

## Ordine $n$

**Esistenza e unicità**: con coefficienti continui su $I$, il problema di Cauchy ha una e una sola soluzione definita su tutto $I$.

- Le soluzioni dell'omogenea formano uno spazio vettoriale di **dimensione $n$**.
- L'integrale generale della completa è $y=y_{om}+\bar y$, con $\bar y$ una soluzione particolare.

## Coefficienti costanti

$y''+ay'+by=f(x)$. Il **polinomio caratteristico** è $\lambda^2+a\lambda+b=0$:

- $\Delta>0$, radici $\lambda_1\neq\lambda_2$: $y=c_1e^{\lambda_1x}+c_2e^{\lambda_2x}$;
- $\Delta=0$, radice doppia $\lambda$: $y=(c_1+c_2x)e^{\lambda x}$;
- $\Delta<0$, radici $\alpha\pm i\beta$: $y=e^{\alpha x}(c_1\cos\beta x+c_2\sin\beta x)$ (da $e^{(\alpha+i\beta)x}=e^{\alpha x}(\cos\beta x+i\sin\beta x)$).

**Metodo della somiglianza** per $f(x)=e^{\mu x}\left(P(x)\cos\nu x+Q(x)\sin\nu x\right)$: si cerca

$$
\bar y=x^m e^{\mu x}\left(R(x)\cos\nu x+S(x)\sin\nu x\right)
$$

dove $R$ e $S$ sono polinomi generici di grado $\max(\deg P,\deg Q)$ e $m$ è la molteplicità di $\mu+i\nu$ come radice del polinomio caratteristico (0 se non lo è). Si sostituisce e si uguagliano i coefficienti.

> ✅ **Esempio: $y''-3y'+2y=e^x$**
>
> - **Omogenea**: $\lambda^2-3\lambda+2=0$ dà $\lambda=1,2$, quindi $y_{om}=c_1e^x+c_2e^{2x}$.
> - **Soluzione particolare**: $\mu=1$ è radice semplice, quindi $\bar y=Axe^x$. Sostituendo, $\bar y''-3\bar y'+2\bar y=-Ae^x=e^x$, cioè $A=-1$.
> - **Integrale generale**: $y=c_1e^x+c_2e^{2x}-xe^x$.
