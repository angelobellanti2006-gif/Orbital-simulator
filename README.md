# 🛰️ 2D Orbital Mechanics Simulator (RK4)

Un simulatore bidimensionale del moto orbitale attorno alla Terra (**problema ristretto dei due corpi**), sviluppato in Python e basato sull'integratore numerico di **Runge-Kutta del quarto ordine (RK4)**.

> *Progetto sviluppato nell'ambito degli studi di Ingegneria Aerospaziale — Politecnico di Torino (Settembre 2026).*

---

## 🚀 Panoramica

Il simulatore modella la traiettoria di un satellite di massa trascurabile rilasciato in orbita terrestre bassa (**LEO**, quota $h_0 = 400\text{ km}$) nel piano equatoriale geocentrico inerziale (**ECI**). 

Permette all'utente di variare l'angolo di lancio $\alpha$ rispetto all'orizzontale locale mantenendo costante il modulo della velocità iniziale pari alla velocità circolare locale, evidenziando la transizione tra **orbite circolari**, **orbite ellittiche** e **traiettorie sub-orbitali di rientro**.

---

## 📐 Modello Fisico e Matematico

### Equazioni del moto (ECI)
La dinamica è governata dalla legge di gravitazione universale:

$$\ddot{\mathbf{r}} = -\frac{\mu}{\Vert{}\mathbf{r}\Vert{}^3} \mathbf{r}$$

Dove:
* $\mathbf{r} = [x, y]^T$ è il vettore posizione dal centro della Terra;
* $\mu = GM_\oplus = 3.986004418 \times 10^{14}\text{ m}^3/\text{s}^2$ è il parametro gravitazionale standard terrestre;
* $R_E = 6\,378\,137\text{ m}$ è il raggio equatoriale terrestre.

Definendo il vettore di stato $\mathbf{y} = [x, y, v_x, v_y]^T \in \mathbb{R}^4$, il sistema del secondo ordine viene ridotto al seguente sistema di ODE del primo ordine $\dot{\mathbf{y}} = \mathbf{f}(t, \mathbf{y})$:

$$\frac{\mathrm{d}}{\mathrm{d}t} \begin{bmatrix} x \\ y \\ v_x \\ v_y \end{bmatrix} = \begin{bmatrix} v_x \\ v_y \\ -\dfrac{\mu x}{(x^2 + y^2)^{3/2}} \\ -\dfrac{\mu y}{(x^2 + y^2)^{3/2}} \end{bmatrix}$$

### Integrazione Numerica RK4
Il solutore implementa l'algoritmo classico di **Runge-Kutta del 4° ordine** con passo temporale fisso $\Delta t = 10\text{ s}$ su un orizzonte di $T_{\text{tot}} = 6000\text{ s}$ ($600$ iterazioni):

$$\mathbf{y}_{n+1} = \mathbf{y}_n + \frac{\Delta t}{6}(\mathbf{k}_1 + 2\mathbf{k}_2 + 2\mathbf{k}_3 + \mathbf{k}_4)$$

Questa formulazione deriva dalla regola di quadratura di **Cavalieri-Simpson**, garantendo un errore di troncamento locale $\mathcal{O}(h^5)$ e un errore globale $\mathcal{O}(h^4)$ senza richiedere il calcolo analitico di derivate di ordine superiore.

### Condizioni Iniziali e Analisi della Traiettoria
Il satellite parte lungo l'asse $X$ a distanza $r_0 = R_E + 400\text{ km} = 6\,778\,137\text{ m}$ con modulo della velocità pari a:

$$v_{\text{circ}} = \sqrt{\frac{\mu}{r_0}} \approx 7668.6\text{ m/s}, \qquad \begin{bmatrix} v_{x0} \\ v_{y0} \end{bmatrix} = v_{\text{circ}} \begin{bmatrix} -\sin\alpha \\ \cos\alpha \end{bmatrix}$$

Poiché il modulo $\Vert{}\mathbf{v}_0\Vert{} = v_{\text{circ}}$ rimane invariato al variare dell'angolo $\alpha$, l'energia specifica $\mathcal{E} = -\frac{\mu}{2r_0}$, il semiasse maggiore $a = r_0$ e il periodo orbitale $T \approx 5554\text{ s}$ ($\approx 92.6\text{ min}$) restano costanti:

| Angolo di lancio $\alpha$ | Regime Orbitale | Eccentricità $e$ | Comportamento |
| :--- | :--- | :--- | :--- |
| $\alpha = 0^\circ$ | **Orbita Circolare** | $e = 0$ | Velocità puramente tangenziale; l'orbita si richiude a quota costante. |
| $0^\circ < \vert{}\alpha\vert{} \lesssim 3.38^\circ$ | **Orbita Ellittica** | $e = \vert{}\sin\alpha\vert{}$ | Rotazione della linea degli apsidi con perigeo sopra la superficie ($r_p > R_E$). |
| $\vert{}\alpha\vert{} \gtrsim 3.38^\circ$ | **Sub-orbitale / Rientro** | $e = \vert{}\sin\alpha\vert{}$ | Il perigeo scende sotto il raggio terrestre ($r_p \le R_E$): impatto con la superficie. |

---

