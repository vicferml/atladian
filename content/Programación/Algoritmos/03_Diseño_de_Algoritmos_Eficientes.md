# 3 Diseño de Algoritmos Eficientes

En el capítulo se revisan un conjunto de ideas que permiten diseñar algoritmos que, en muchos casos, son de los más eficientes que se conocen para sus respectivos problemas.


## Dividir para Reinar

Este es un método de diseño de algoritmos que se basa en subdividir el problema en sub-problemas, resolverlos recursivamente, y luego combinar las soluciones de los sub-problemas para construir la solución del problema original.

\* Es necesario que los subproblemas tengan la misma estructura que el problema original, de modo que se pueda aplicar la recursividad.

### Algoritmo de Karatsuba
Viendo el problema de multiplicar polinomios: Suponiendo que tenemos dos polinomios $A(x)$ y $B(x)$, cada uno de grado $n-1$,

$$
A(x) = a_0+a_1 x+a_2 x^2 + \ldots + a_{n-1}x^{n-1}
$$
$$
B(x) = b_0+b_1 x+b_2 x^2 + \ldots + b_{n-1}x^{n-1}
$$

estos se pueden representar por arreglos de sus coeficientes numéricos respectivos, en donde la $i$-ésima posición representa el coeficiente numérico de la $i$-ésima potencia de $x$: $a[0],\ldots,a[n-1]$ para el polinomio $A(x)$ y $b[0],\ldots,b[n-1]$ para $B(x)$.

Si se quiere multiplicar los polinomios, el problema se reduce a calcular los coeficientes $c[0],\ldots,c[2n-2]$ del polinomio producto $C(x)=A(x)\cdot B(x)$

Por ejemplo,

$$
\begin{align}
A(x) &= 2+3x-6x^2+x^3\\
B(x) &= 1-x+3x^2+x^3\\
C(x) &= A(x)B(x) = 2+x-3x^2+18x^3-16x^4-3x^5+x^6
\end{align}
$$

#### Forma 1 (Naive)
Si $C(x)=A(x)\cdot B(x)$ es la multiplicación, se puede multiplicar cada coeficiente de un polinomio por todos los coeficientes del segundo.
Se usa una forma de columnas: cada factor se ordena en su respectiva columna según el grado de $x$:
$$
\begin{matrix}
A = &  2 & + & 2x & + & x^{2} \\
B = & 1 & - & 2x & + & 3x^{2} \\
C= & 2 & + & 2x & + & x^{2} \\
 &  & - & 4x & - & 4x^{2} & - & 2x^{3} \\
  &  &  &  &  & 6x^{2} & + & 6x^{3} & + & 3x^{4} \\
C=  & 2 & - & 2x & + & 3x^{2} & + & 4x^{3} & + & 3x^{4}
\end{matrix}
$$
Representando los polinomios como arreglos:
```py
A = [2  2 1]
B = [1 -2 3]
```
y luego, se multiplica cada elemento de los arreglos por todos los elementos del otro. Viendo a $C$ como **una tabla**, en donde las columnas se enumeran desde el $0$:

| Índice | 0   | 1   | 2   | ... |
| ------ | --- | --- | --- | --- |
| C =    | 2   | +2  | 1   | ... |
|        |     | -4  | -4  | ... |
|        |     |     | 6   | ... |
La multiplicación entre $A(x)$ y $B(x)$ corresponde a la suma de los números que se multiplican, en donde el índice indica la columna a la que corresponden en $C$ que, a su vez, es el grado de $x$ al que acompaña cada factor.
Idea de implementación en pseudocódigo:
```py
check de igual grado
crear array de longitud 2n-1 con ceros
la mult de los nros se acumulan en la lista
C es el índice de C que es la suma de sus propios indices
```

```python
import numpy as np
def multpol(a, b):
    n=len(a)
    assert len(b)==n
    c=np.zeros(2*n-1)
    for i in range(0,n):
        for j in range(0,n):
            c[i+j]+=a[i]*b[j]
    return c

multpol(np.array([2,3,-6,1]), np.array([1,-1,3,1]))
```
    array([  2.,   1.,  -3.,  18., -16.,  -3.,   1.])

Luego, *la cantidad de veces que se multiplican los $n$ elementos* de un polinomio es de $n$ veces. O sea, se tiene un algoritmo del orden de $O(n^{2})$.
#### Forma 2: Subdividir el problema
Aplicando la técnica de _dividir para reinar_.
Si los polinomios $A(x), B(x)$ se factorizan, se tienen polinomios de menor tamaño, separando las potencias bajas de las altas. Por ejemplo, si
$$
A(x) = 1+2x+3x^{2}+2x^{3}=(1+2x)+x^{2}(3+2x)
$$
$$
B(x) = 4-2x+x^{2}-4x^{3} = (4-2x)+x^{2}(1-4x)
$$
y definiendo $A',A'',B',B''$ como los nuevos polinomios:
$$
A'=1+2x, A''=3+2x, \dots
$$

de forma general, es posible reescribir $A(x)$ y $B(x)$ como

$$
A(x) = A'(x)+A''(x)x^{n/2}
$$
$$
B(x) = B'(x)+B''(x)x^{n/2}
$$

y entonces (omitiendo los "$(x)$" para simplificar la notación),

$$
C = A'B'+(A'B''+A''B')x^{n/2}+A''B''x^n
$$
en el ejemplo queda:
$$
C = A'B'+A''B'x^{2}+A'B''x^{2}+A''B''x^{4}=A'B'+(A''B'+A'B'')x^{2}+A''B''x^{4}
$$
ahora se tienen multiplicación de polinomios de grado $\frac{n}{2}$, en donde los términos que se multiplican por $x^{2},x^{4}$ es solamente *mover el resultado de la multiplicación numérica* en la lista $C$.
En este caso, **se dividió el problema original en tamaños menores del mismo**. O sea, para resolver el problema de tamaño $n$, se está pasando a un problema de resolver 4 multiplicaciones de tamaño $\frac{n}{2}$ más un trabajo para mezclar los resultados.Esto se puede implementar con 4 multiplicaciones recursivas, cada una involucrando polinomios de la mitad del tamaño.

Si llamamos $T(n)$ al número total de operaciones, éste obedece la ecuación de recurrencia

$$
T(n) = 4T \left(\frac{n}{2}\right)+Kn
$$

para alguna constante K y el término $n$ representa mezclar los resultados. Son $n$ operaciones pues se recorre la lista de tamaño $n$.
\* Notar que las multiplicaciones por potencias de $x$ son solo realineaciones de los arreglos de coeficientes, de modo que son "gratis".
Luego, por el [| teorema maestro](2.2%20Ecuaciones%20de%20Recurrencia.md#el-teorema-maestro): $p=4$, $q=2$, $r=1$ y resulta que el número de operaciones es
$$
T(n)=\Theta(n^2)
$$

##### Ejemplo: Ejercicio 4

Se tiene una lista $A$ que consta de un conjunto de números ceros seguidos por un conjunto de números unos. Un ejemplo de lista $A$ es el siguiente:
$$
A = [0,0,0,0,0,0,0,0,0,1,1,1]
$$
Implemente la función "contar_ceros" que use la estrategia "dividir para reinar" y que devuelve la cantidad de ceros de la lista de entrada en tiempo $O(\log{n})$

```py
def contar_ceros(A, i, j):
  # Se entrega una lista de ceros contiguos, entonces el índide del último es la cantidad de ceros que hay
  # Para una última llamada de la función, como i es en donde empieza a buscar, es también la cantidad de ceros cuando se llega al ultimo 0 de los contiguos en la lista

  # Se va a usar recursión, en donde:
  # Caso Base: En la recusión final, se tiene un solo elemento: i = j entonces si este es 0, se 
  # retorna el indice siguiente
  if (i == j):
    if (A[i] == 0):
      return (i + 1)
    else:
      return i

  # Como se va dividiento lista, la suma de i,j (son sus nuevos inicios y fin) es la longitud de ella
  mitad = (i + j) // 2
  #si nro es 1:
  if A[mitad] == 1:
    # Usar recursivamente a la izq
    return contar_ceros(A, i, mitad)
  else:
    # se tiene 0, usar recursivamente a la der
    return contar_ceros(A, mitad + 1 , j )

```


#### Forma 3: Karatsuba
Un algoritmo más eficiente es definir nuevos polinomios $D,E,F$, de la forma:
$$
\begin{align}
D &= (A'+A'')(B'+B'')\\
E &= A'B'\\
F &= A''B''
\end{align}
$$
y se construye el polinomio $C$ de la forma:

$$
C = E+(D-E-F)x^{n/2}+Fx^n
$$
en donde el término central $D-E-F = \cancel{ A'B' }+A'B''+A''B'+\cancel{ A''B'' }$, luego, se reemplaza una multiplicación por una suma. Y el proceso finalmente  utiliza solo 3 multiplicaciones recursivas. Viendo el número de operaciones $T(n)$,

$$
T(n) = 3T \left(\frac{n}{2}\right)+Kn
$$
Con el Teorema Maestro, esta vez con $p=3$, tenemos que

$$
T(n)=\Theta(n^{\log_2{3}}) \approx \Theta(n^{1.59})
$$
entonces se tiene una mejora en la eficiencia.
Ésta forma de resolver el problema se llama *Algoritmo de Karatsuba*.

##### Ejemplo: Ejercicio 4

---

## Programación Dinámica

Hay ocasiones en que la simple aplicación de la recursividad conduce a algoritmos muy ineficientes, pero es posible evitar esa ineficiencia con un uso adecuado de memoria.

### Ejemplo: nésimo término de Fibonacci

Recordemos la ecuación de Fibonacci

$$
\begin{align}
f_n &= f_{n-1}+f_{n-2} \text{ para } n\ge 2\\
f_0 &= 0\\
f_1 &= 1
\end{align}
$$

algunos de cuyos valores son:

| $𝑛$  | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $f_n$ | 0 | 1 | 1 | 2 | 3 | 5 | 8 | 13 | 21 | 34 | 55 | 89 | 144 | 233 | 377 | 610 | 987 | 1597 | 2584 | 4181 | 6765 |

Queremos resolver el siguiente problema: dado un $n$, calcular $f_n$.

La solución recursiva es:

```python
def fibonacci(n):
    if n<=1:
        return n
    else:
        return fibonacci(n-1)+fibonacci(n-2)

print(fibonacci(10))
```
    55


El problema es que, para $n$ grande, este algoritmo es muy ineficiente, pues a medida que se van ejecutando las llamadas recursivas, un mismo número de Fibonacci puede calcularse múltiples veces, independientemente de si ya se ha calculado antes. Para tener la serie de Fibonacci para un término, se tiene una especie de árbol, en donde las cantidades de operaciones que hace cada rama es similar:
Para tener $f(5)$, se debe hacer $f(4)$ que, a su vez, requiere $f(3)$ y así sucesivamente.


Una forma de dimensionar esta ineficiencia es calcular, por ejemplo, el número de operaciones de suma que se hacen al calcular `fibonacci(n)`.
Llamemos $s_n$ a ese número de sumas. Es fácil ver que

$$
\begin{align}
s_n &= s_{n-1}+s_{n-2}+1 \text{ para } n\ge 2\\
s_0 &= 0\\
s_1 &= 0
\end{align}
$$

Si definimos una nueva función incógnita $t_n=s_n+1$, tenemos que

$$
\begin{align}
t_n &= t_{n-1}+t_{n-2} \text{ para } n\ge 2\\
t_0 &= 1\\
t_1 &= 1
\end{align}
$$

Esta es la misma ecuación de Fibonacci, comenzando un paso más adelante, y por lo tanto su solución es $t_n=f_{n+1}$, y el número de sumas es $s_n=f_{n+1}-1=\Theta(\phi^n)$.
Conclusión: ¡el tiempo que demora la ejecución de `fibonacci(n)` crece exponencialmente!

### Evitando la ineficiencia: Memoización

La ineficiencia de la solución recursiva se debe, como dijimos antes, a que un mismo valor de la función $f$ se calcula y recalcula múltiples veces.
Una forma de evitar esto es incorporar una memoria auxiliar, en forma de un arreglo $F$ inicializado con ceros.
La primera vez que se pide calcular un $f_n$ dado, lo hacemos recursivamente, pero dejamos el valor anotado en $F[n]$.
Las siguientes veces lo tomamos del arreglo, sin incurrir de nuevo en el costo del cálculo recursivo.
Esta forma de utilizar una memoria para almacenar resultados calculados previamente, para evitar recalcularlos, se llama una _memoria caché_.


```python
import numpy as np
def fibonacci(n):
    F=np.zeros(n+1,dtype=int)
    def fib_rec(k):
        if k>0 and F[k]==0: # primera vez que se calcula
            if k<=1:
                F[k]=k
            else:
                F[k]=fib_rec(k-1)+fib_rec(k-2)
        return F[k]
    return fib_rec(n)
```


```python
print(fibonacci(10))
```

    55


La introducción de esta memoria auxiliar tiene como efecto transformar el algoritmo original, de tiempo exponencial, en un algoritmo de tiempo lineal $\Theta(n)$.

### Evitando la ineficiencia: Tabulación

La técnica de _memoización_ va llenando el arreglo auxiliar $F$ a medida que sus valores son solicitados. Este método es bastante general, pero se puede mejorar si logramos encontrar un orden para ir llenando el arreglo $F$ que garantice que cuando se requiere el valor de un cierto casillero, éste ya está llenado.

En el caso de Fibonacci, esto se logra simplemente al ir llenando los casilleros $F[k]$ en orden creciente de $k$.
Esta técnica se llama _tabulación_:


```python
import numpy as np
def fibonacci(n):
    F=np.zeros(n+1,dtype=int)
    F[0]=0
    F[1]=1
    for k in range(2,n+1):
        F[k]=F[k-1]+F[k-2]
    return F[n]
```


```python
print(fibonacci(10))
```

    55


Es evidente que el tiempo que demora este algoritmo es $\Theta(n)$.

### Derrotando al algoritmo lineal

Si bien parecería que para calcular $f_n$ es necesario calcular previamente todos los $f_k$, para $0\le k<n$, en realidad esto no es cierto.

Introduzcamos una función incógnita adicional $g_n$ en la ecuación de Fibonacci, definiéndola como $g_n=f_{n-1}$.
La ecuación puede reescribirse así:

$$
\begin{align}
f_n &= f_{n-1}+g_{n-1}\\
g_n &= f_{n-1}\\
f_1 &=1\\
g_1 &=0
\end{align}
$$

Esto se puede reescribir en forma matricial:

$$
\begin{pmatrix}
f_n \\
g_n
\end{pmatrix}
=
\begin{pmatrix}
1 & 1\\
1 & 0
\end{pmatrix}
\begin{pmatrix}
f_{n-1} \\
g_{n-1}
\end{pmatrix}
\text{ para }n\ge 2
$$

con la condición inicial

$$
\begin{pmatrix}
f_1 \\
g_1
\end{pmatrix}
=
\begin{pmatrix}
1 \\
0
\end{pmatrix}
$$

Este ecuación es muy simple de resolver "desenrrollándola", y su solución es

$$
\begin{pmatrix}
f_n \\
g_n
\end{pmatrix}
=
\begin{pmatrix}
1 & 1\\
1 & 0
\end{pmatrix}^{n-1}
\begin{pmatrix}
1 \\
0
\end{pmatrix}
$$


Por lo tanto, para resolver el problema del calcular $f_n$, basta evaluar esta fórmula matricial y luego tomar la primera componente del vector resultante.

Recordando que para la elevación a potencia podemos usar el algoritmo binario, la evaluación de la fórmula se puede hacer en tiempo logarítmico, y por lo tanto el problema de calcular $f_n$ se puede resolver en tiempo $\Theta(\log{n})$.




La siguiente es una versión del algoritmo `potencia` adaptada para calcular $B=A^n$ cuando $A$ es una matriz cuadrada:


```python
import numpy as np
def potencia(A, n):
    B=np.eye(len(A),dtype=int) # matriz identidad
    k=n
    C=A
    while k>0:
        while k%2==0:
            C=np.dot(C,C) # C=C**2
            k//=2
        B=np.dot(B,C) # B=C*C
        k-=1
    return B
```


```python
def fibonacci(n):
    F=np.dot(potencia(np.array([[1,1],[1,0]]),n-1), np.array([[1],[0]]))
    return F[0,0]
```


```python
print(fibonacci(10))
```

    55


---

### Ejemplo: Encontrar la parentización óptima para multiplicación de $n$ matrices

Hemos visto que las técnicas de _memoización_ y de _tabulación_ nos permiten construir algoritmos eficientes en algunos problemas en que la recursividad aplicada directamente daría soluciones muy ineficientes.

Cuando estas técnicas se aplican a problemas de optimización, hablamos de _programación dinámica_.

Consideremos el siguiente problema: Dadas tres matrices $A$, $B$ y $C$ para las cuales se desea calcular su producto $A B C$, ¿qué es más eficiente, calcular $(A B)C$ o calcular $A (B C)$?

La respuesta depende de las dimensiones de las matrices involucradas.
Si una matriz $A$ es de $p\times q$ y otra matriz $B$ es de $q\times r$, calcular su producto $A B$ utilizando el algoritmo usual requiere hacer $pqr$ multiplicaciones escalares, y un número similar de sumas.

Para nuestro problema de calcular $ABC$, supongamos por ejemplo que $A$ es de $100\times 10$, $B$ de $10\times 100$ y $C$ de $100\times 10$, tenemos que

* Calcular $(AB)C$ requiere $100\times 10\times 100+100\times 100\times 10=200.000$ multiplicaciones
* Calcular $A(BC)$ requiere $10\times 100\times 10+100\times 10\times 10=20.000$ multiplicaciones

La respuesta, por lo tanto, es que para las dimensiones dadas, la parentización óptima es $A(BC)$.

Consideremos ahora el problema general. Dadas $n$ matrices $A_1, A_2, \ldots, A_n$ y números $p[0], p[1], \ldots, p[n]$ tales que la matriz $A_i$ es de $p[i-1]\times p[i]$, encontrar el costo (en número de multiplicaciones) de la parentización óptima para calcular el producto

$$
A_1 A_2 \cdots A_n
$$

Generalicemos el problema para poder abordarlo recursivamente (o inductivamente). Supongamos que el problema es encontrar el costo de la parentización óptima para calcular el producto

$$
A_i \cdots A_j
$$

para $1\le i\le j\le n$. Llamemos $m[i,j]$ a este costo óptimo.

En el caso $i=j$ el producto involucra a una sola matriz, así que, trivialmente, $m[i,i]=0$. En el caso $i<j$, supongamos que parentizamos de modo que el producto se factorice como

$$
(A_i \cdots A_k)(A_{k+1}\cdots A_j)
$$

para algún $k\in [i..j-1]$. Suponiendo que cada producto parentizado se ha calculado en forma óptima, el costo total sería

$$
m[i,k]+m[k+1,j]+p[i-1]\times p[k]\times p[j]
$$

Esto no es necesariamente óptimo para el producto $A_i \cdots A_j$, porque podríamos haber elegido el valor equivocado de $k$. Para asegurarnos de alcanzar el óptimo, tenemos que minimizar sobre todo $k$:

$$
m[i,j] = \min_{i\le k\le j-1} \left\{ m[i,k]+m[k+1,j]+p[i-1]\times p[k]\times p[j] \right\}
$$

Esto lo podríamos implementar mediante una función recursiva, pero, tal como sucedía en el ejemplo de Fibonacci, ésta demoraría un tiempo exponencial en ejecutarse, porque generaría y evaluaría todas las parentizaciones posibles.
Esta búsqueda exhaustiva es un método que encuentra la respuesta correcta (se le suele llamar "método fuerza bruta"), pero usualmente es demasiado ineficiente.

Afortunadamente, en este caso podemos usar tabulación, porque hay solo alrededor de $n^2/2$ casilleros que llenar en la matriz $m$, y los podemos ir llenando en un orden tal que al calcular el mínimo sobre todo $k$, los casilleros necesarios ya han sido llenados previamente.

En efecto, introduzcamos una nueva variable $d=j-i+1$. Esto es el número de matrices involucradas en el producto $A_i \cdots A_j$. Lo que haremos será ir llenando la matriz en orden ascendente de la variable $d$, comenzando con el caso trivial $d=1$, hasta terminar con el caso $d=n$, que corresponde a la solución del problema original.


```python
import numpy as np
import math
def opti_multi_mat(p):
    n=len(p)-1
    m=np.zeros((n+1,n+1)) # Esto ya deja la diagonal en cero
    for d in range(2,n+1):
        for i in range(1,n-d+2):
            j=i+d-1
            m[i,j]=math.inf # +infinito
            for k in range(i,j):
                q=m[i,k]+m[k+1,j]+p[i-1]*p[k]*p[j]
                if q<m[i,j]:
                    m[i,j]=q
    return m[1,n]
```


```python
p=np.array([100,10,100,10])
print(opti_multi_mat(p))
```

    20000.0


Es fácil ver que este algoritmo corre en tiempo $O(n^3)$, porque debe rellenar $\Theta(n^2)$ casilleros, y cada uno puede requerir examinar $n$ valores posibles de $k$ en el peor caso.
Esto es significativamente mejor que el algoritmo de fuerza bruta.

Esta cota cúbica podría, sin embargo, ser un poco exagerada, porque en muchos casos la variable $k$ toma mucho menos que $n$ valores. Un cálculo más preciso nos señala que el número total de veces que se ejecuta el cuerpo del ciclo `for k` es igual a

$$
\sum_{1\le i\le k<j\le n} 1 =\frac{n(n-1)(n+1)}{6} = \Theta(n^3)
$$

Por lo tanto el algoritmo en realidad demora un tiempo cúbico.

Como vemos, el resultado del proceso es el costo óptimo, pero eso no nos da ninguna información sobre cuál es la parentización óptima. Pero en realidad la información está ahí, porque el valor de $k$ para el cual se alcanza el mínimo nos dice dónde separar la parentización en cada caso. Basta entonces con que dejemos anotado, para cada $i,j$ cuál es el valor de $k$ para el que se alcanza el mínimo.
Llamemos $s[i,j]$ a ese valor de $k$.

Modifiquemos nuestra función para que construya y retorne la matriz $s$ además del costo óptimo, y escribamos otra función que, dada esa matriz $s$, imprima la fórmula parentizada de la manera óptima.


```python
import numpy as np
import math
def opti_multi_mat(p):
    n=len(p)-1
    m=np.zeros((n+1,n+1)) # Esto ya deja la diagonal en cero
    s=np.zeros((n+1,n+1),dtype=int)
    for d in range(2,n+1):
        for i in range(1,n-d+2):
            j=i+d-1
            m[i,j]=math.inf # +infinito
            for k in range(i,j):
                q=m[i,k]+m[k+1,j]+p[i-1]*p[k]*p[j]
                if q<m[i,j]:
                    m[i,j]=q
                    s[i,j]=k # anotamos dónde se alcanza el min
    return (m[1,n],s)
```


```python
def paren_desde_hasta(s,i,j):
    if i==j:
        return "A"+str(i)
    else:
        return "("+paren_desde_hasta(s,i,s[i,j])+" "\
                +paren_desde_hasta(s,s[i,j]+1,j)+")"

def parentizacion(s):
    n=len(s)-1
    return paren_desde_hasta(s,1,n)
```


```python
p=np.array([100,10,100,10])
(opt,s)=opti_multi_mat(p)
print(parentizacion(s))
print("Costo=", opt)
```

    (A1 (A2 A3))
    Costo= 20000.0



```python
p=np.array([30,35,15,5,10,20,25])
(opt,s)=opti_multi_mat(p)
print(parentizacion(s))
print("Costo=", opt)
```

    ((A1 (A2 A3)) ((A4 A5) A6))
    Costo= 15125.0


Para recapitular, la técnica de diseño de programación dinámica divide un problema en varios subproblemas con la misma estructura que el problema original, luego se resuelven dichos subproblemas y finalmente, a partir de éstos, se obtiene la solución al problema original. La diferencia radica en que la programación dinámica se ocupa cuando los subproblemas se repiten, como en el cálculo de los números de Fibonacci. En este caso, en vez de usar recursión para obtener las soluciones a los subproblemas éstas se van tabulando en forma bottom-up, y luego estos resultados son utilizados para resolver subproblemas más grandes. De esta forma, se evita el tener que realizar el mismo llamado recursivo varias veces.

La programación dinámica se ocupa en general para resolver problemas de optimización (maximización o minimización de alguna función objetivo). Estos problemas pueden tener una o varias soluciones óptimas, y el objetivo es encontrar alguna de ellas. Los pasos generales para utilizar programación dinámica en la resolución de un problema son los siguientes:

* Encontrar la subestructura óptima del problema, es decir, encontrar aquellos subproblemas en los que se compone el problema original, tal que si uno encuentra sus soluciones óptimas entonces es posible obtener la solución óptima al problema original.

* Definir el valor de la solución óptima en forma recursiva.

* Calcular el valor de la solución partiendo primero por los subproblemas más pequeños y tabulándo las soluciones, lo que luego permite obtener la solución de subproblemas más grandes. Terminar cuando se tiene la solución al problema original.

Estos pasos permiten obtener el valor óptimo de la solución al problema. También es posible ir guardando información extra en cada paso del algoritmo, que luego permita reconstruir el camino realizado para hallar la solución óptima (por ejemplo, para obtener la instancia específica de la solución óptima, y no sólo el valor óptimo de la función objetivo).

### Ejemplo: Encontrar la subsecuencia común más larga

Dadas dos secuencias de datos $a$ y $b$, de largo $m$ y $n$ respectivamente (pueden ser listas o strings), una subsecuencia común es una subsecuencia de elementos (posiblemente saltados) de $a$ que coincide con una subsecuencia de $b$. Nos interesa encontrar el largo de la subsecuencia común más larga (en inglés *LCS*, por *longest common subsequence*).

Este problema se puede resolver recursivamente.
La condición de borde es que la subsecuencia común más larga entre dos secuencias en que al menos una de ellas es vacía (de largo cero) es la secuencia vacía.
Si ambas secuencias son no vacías, observamos que una subsecuencia común más larga entre $a[0:i]$ y $b[0:j]$ se puede obtener de la siguiente manera:

* Si ambas secuencias terminan en el mismo elemento, agregamos ese elemento al final de la subsecuencia común más larga entre $a[0:i-1]$ y $b[0:j-1]$
* Si no terminan en el mismo elemento, tomamos lo más largo que resulte entre ignorar el último elemento de $a[0:i]$ y buscar una subsecuencia común más larga entre $a[0:i-1]$ y $b[0:j]$, o ignorar el último elemento de $b[0:j]$ y buscar una subsecuencia común más larga entre $a[0:i]$ y $b[0:j-1]$

Si llamamos $L_{i,j}$ al largo de la subsecuencia común más larga entre $a[0:i]$ y $b[0:j]$, tenemos que $L_{0,j}=L_{i,0}=0$, y que para $i,j>0$

$$
L_{i,j}=
\begin{cases}
1+L_{i-1,j-1} & \text{si } a[i-1]=b[j-1]\\
\max\{L_{i,j-1},L_{i-1,j}\} & \text{si } a[i-1] \ne b[j-1]
\end{cases}
$$

El resultado buscado es $L_{m,n}$.

Una implementación eficiente de este algoritmo se puede lograr usando tabulación:


```python
import numpy as np
def LCS(a,b):
    """
    Encuentra el largo de la subsecuencia común más larga entre a y b
    """
    m=len(a)
    n=len(b)
    L=np.zeros((m+1,n+1),dtype=int)
    for i in range(1,m+1):
        for j in range(1,n+1):
            if a[i-1]==b[j-1]:
                L[i,j]=1+L[i-1,j-1]
            else:
                L[i,j]=max(L[i-1,j],L[i,j-1])
    return L[m,n] 
```


```python
print(LCS("abracadabra","pasapalabra"))
```

    7


---

## Algoritmos Avaros (*Greedy Algorithms*)

Se dice que un algoritmo de optimización es _avaro_ si siempre toma la decisión óptima de corto plazo.
Por ejemplo, un algoritmo avaro que intenta llegar a la cima del cerro más alto, daría siempre un paso en la dirección que le permite subir más con ese paso.

En general, la estrategia avara no garantiza llegar a un óptimo global, porque es fácil quedarse atrapado en un óptimo local (en nuestro ejemplo, llegar a la cima de un cerro pequeño y no poder salir de ahí).

Sin embargo, hay problemas para los cuales la estrategia avara sí encuentra un óptimo global:

### Ejemplo: Asignación de actividades

Supongamos que hay un conjunto $n$ de actividades $a_1, \ldots, a_n$ que para poder realizarse necesitan acceso a un recurso que no puede ser compartido.
Por ejemplo, $n$ reuniones que solo se pueden realizar en una única sala.

Cada actividad tiene un tiempo de inicio $t_i$ y un tiempo de término $t_f$, lo que se interpreta como que necesita ocupar el recurso en el intervalo $[t_i,t_f)$, cerrado a la izquierda, abierto a la derecha. Se dice que dos actividades son compatibles si sus respectivos intervalos no se traslapan. El problema de asignación de actividades consiste en encontrar un conjunto maximal de actividades compatibles.

Por ejemplo, para el siguiente conjunto de actividades,

![actividades](recursos/actividades.png)

un conjunto compatible maximal es $\{a_1,a_3,a_4,a_6,a_7\}$.

Un problema de optimización de este tipo siempre se puede resolver por fuerza bruta, porque el número de soluciones posibles es finito, pero tratamos de evitarlo a menos que no haya alternativa, porque puede demorar un tiempo exponencial.

En este caso, podemos resolver el problema de manera mucho más eficiente (tiempo $\Theta(n)$) usando una estrategia avara.

Supongamos que las actividades están ordenadas en forma ascendente por su hora de término $t_f$.
El algoritmo escoge la primera actividad disponible en este orden, luego elimina todas las actividades que se superponen con ella, y a continuación repite el proceso con las actividades restantes:


```python
# Input es una matriz con filas de la forma [ti,tf]
# ordenada ascendente por tf
import numpy as np
A=np.array([ [0,0], # la fila 0 se ignora
    [1,3],
    [0,6],
    [5,7],
    [7,8],
    [4,9],
    [10,11],
    [11,12],
    [9,12]
])
```


```python
def asigna_avaro(A):
    n=len(A)-1
    sol=[1] # la primera tarea es siempre parte de la solución
    j=1     # j identifica a la más reciente tarea seleccionada
    for i in range(2,n+1):
        if A[i,0]>=A[j,1]: # ti[i]>=tf[j] ==> i es la primera tarea
            sol.append(i)  # que es compatible con j, se agrega
            j=i            # a la solución y pasa a ser la más reciente
    return sol
```


```python
asigna_avaro(A)
```




    [1, 3, 4, 6, 7]



El algoritmo resultante se llama "*Earliest-Finish-First*" (*EFF*).

¿Cómo podemos estar seguros que la solución encontrada es realmente óptima?

Demostraremos por inducción sobre $n$ que el algoritmo avaro encuentra una solución óptima.

Trivialmente el algoritmo encuentra la solución correcta en el caso $n=1$.

Consideremos entonces el caso $n>1$ y supongamos, por contradicción, que no existe ninguna solución óptima que incluya a la actividad $a_1$. Consideremos una solución óptima y supongamos que su actividad con menor $t_f$  es la actividad $a_k$. Dado que la lista está ordenada por $t_f$, se tiene que $t_f[1]\le t_f[k]$. Como la solución no puede contener ninguna otra actividad que comience antes de $t_f[k]$, entonces podemos reemplazar la actividad $a_k$ por la actividad $a_1$ y obtenemos otra solución válida y que tiene el mismo número de actividades, por lo tanto también es óptima: contradicción con la hipótesis que $a_1$ no podía ser parte de ninguna solución óptima.

Por lo tanto, $a_1$ puede ser parte de una solución óptima, y en consecuencia ninguna actividad que se superponga con ella puede estar incluída. Si las eliminamos, lo que queda es un problema de optimización del mismo tipo, pero con un número estrictamente menor de actividades, el cual lo resuelve correctamente el algoritmo avaro por hipótesis de inducción.

## Backtracking

Hay ocasiones en que no tenemos más alternativa que resolver un problema por prueba y error, explorando un espacio de soluciones en forma exhaustiva. Una forma de hacerlo es en forma recursiva, probando distintas vías de solución hasta que alguna funcione, o hasta agotar las posibilidades.

### El laberinto

Supongamos que nos encontramos al interior de un laberinto y queremos encontrar la salida.
Si no tenemos ninguna información adicional, lo que podemos hacer es intentar salir en una dirección, si eso no funciona intentar en otras, etc.

Para fijar las ideas, supongamos que el laberinto se dibuja usando caracteres del teclado, donde los espacios en blanco son lugares por donde se puede pasar, y el sigo "igual" representa la salida.
Todos los demás símbolos representan murallas. Por ejemplo,

```
+--+-----+--+
|  |     |  |
|  +--+     =
|     |  |  |
+--+  |  |  |
|  |        |
|  |     |  |
+--+-----+--+
```

Almacenaremos el laberinto en una lista de strings (de a uno por línea): 


```python
L = [
"+--+-----+--+",
"|  |     |  |",
"|  +--+     =",
"|     |  |  |",
"+--+  |  |  |",
"|  |        |",
"|  |     |  |",
"+--+-----+--+"
]
```

El problema es determinar si existe una manera de salir si uno comienza en el casillero $[i][j]$. Solo está permitido moverse en dirección  horizontal o vertical, no en diagonal.

Resolveremos este problema escribiendo una función booleana $salida(i,j)$ que retorna verdadero si existe un camino hacia la salida a partir de la coordenada $i,j$.
Esto lo hace intentando en las cuatro direcciones:


```python
def salida(i,j):
    if L[i][j]=="=": # encontramos la salida
        return True
    if L[i][j]!=" ": # espacio ocupado
        return False
    if salida(i,j-1) \
    or salida(i,j+1) \
    or salida(i-1,j) \
    or salida(i+1,j):
        return True
    return False  
```

Probemos si es posible salir desde la posición $5,2$ (¡pero por si acaso estemos atentos al botón para interrumpir el proceso!)


```python
L = [
"+--+-----+--+",
"|  |     |  |",
"|  +--+     =",
"|     |  |  |",
"+--+  |  |  |",
"|  |        |",
"|  |     |  |",
"+--+-----+--+"
]
print(salida(5,2))
```


    ---------------------------------------------------------------------------

    RecursionError                            Traceback (most recent call last)

    <ipython-input-25-0ea1bd4da578> in <module>
          9 "+--+-----+--+"
         10 ]
    ---> 11 print(salida(5,2))
    

    <ipython-input-24-ba8a4ad77a65> in salida(i, j)
          4     if L[i][j]!=" ": # espacio ocupado
          5         return False
    ----> 6     if salida(i,j-1) \
          7     or salida(i,j+1) \
          8     or salida(i-1,j) \


    <ipython-input-24-ba8a4ad77a65> in salida(i, j)
          5         return False
          6     if salida(i,j-1) \
    ----> 7     or salida(i,j+1) \
          8     or salida(i-1,j) \
          9     or salida(i+1,j):


    ... last 2 frames repeated, from the frame below ...


    <ipython-input-24-ba8a4ad77a65> in salida(i, j)
          4     if L[i][j]!=" ": # espacio ocupado
          5         return False
    ----> 6     if salida(i,j-1) \
          7     or salida(i,j+1) \
          8     or salida(i-1,j) \


    RecursionError: maximum recursion depth exceeded in comparison


Lo más probable es que el programa se haya caído por exceso de recursividad antes de que tuviéramos que interrumpirlo a mano.

Lo que sucede es que olvidamos incluir algo que impidiera que el programa explorara de nuevo un camino que ya antes había recorrido sin éxito, y eso lo condujo a entrar en un "loop" infinito.

Para evitar esto, iremos marcando con un símbolo "x" los casilleros a medida que van siendo visitados.
De esta forma, ninguno se puede visitar más de una vez:


```python
def salida(i,j):
    if L[i][j]=="=": # encontramos la salida
        return True
    if L[i][j]!=" ": # espacio ocupado
        return False
    L[i]=L[i][:j]+"x"+L[i][j+1:]
    if salida(i,j-1) \
    or salida(i,j+1) \
    or salida(i-1,j) \
    or salida(i+1,j):
        return True
    return False  
```


```python
L = [
"+--+-----+--+",
"|  |     |  |",
"|  +--+     =",
"|     |  |  |",
"+--+  |  |  |",
"|  |        |",
"|  |     |  |",
"+--+-----+--+"
]
print(salida(5,2))
for linea in L:
    print(linea)
```

    False
    +--+-----+--+
    |  |     |  |
    |  +--+     =
    |     |  |  |
    +--+  |  |  |
    |xx|        |
    |xx|     |  |
    +--+-----+--+



```python
L = [
"+--+-----+--+",
"|  |     |  |",
"|  +--+     =",
"|     |  |  |",
"+--+  |  |  |",
"|  |        |",
"|  |     |  |",
"+--+-----+--+"
]
print(salida(4,10))
for linea in L:
    print(linea)
```

    True
    +--+-----+--+
    |xx|xxxxx|  |
    |xx+--+xxxxx=
    |xxxxx|xx|xx|
    +--+xx|xx|xx|
    |  |xxxxxxxx|
    |  |xxxxx|xx|
    +--+-----+--+


---
