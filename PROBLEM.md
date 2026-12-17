# The highway conjecture for Langton's ant

## Definitions

A state $S_t=(B_t,p_t,h_t)$ consists of a finite set $B_t\subset\mathbb Z^2$ of black cells, a head
position $p_t\in\mathbb Z^2$, and a heading $h_t\in\lbrace 0,1,2,3\rbrace$ meaning north, east, south,
west in that order. East increases $x$ and north increases $y$. Every cell outside $B_t$ is
white. $S_t$ is the state before update $t$. By a translation and a proper rotation the
initial pose is $p_0=(0,0)$, $h_0=0$ (north).

With $b_t=1$ if $p_t\in B_t$ and $b_t=0$ otherwise, one update is

$$
h_{t+1}=h_t+1-2b_t \pmod 4,\qquad
B_{t+1}=B_t\mathbin{\triangle}\lbrace p_t\rbrace,\qquad
p_{t+1}=p_t+e_{h_{t+1}},
$$

where $e_0=(0,1)$, $e_1=(1,0)$, $e_2=(0,-1)$, $e_3=(-1,0)$. So on a white cell the ant
turns right (letter `R`), on a black cell it turns left (letter `L`), then it flips the cell and
moves one step. The turn sequence of an orbit is the infinite word of these letters. A mirror
reflection is not a symmetry of this rule.

The fixed word $w$, indexed from 0 to 103, is exactly

```text
LLRLRRRRLRLLLLRRRRLRRLRRRRLLLLRLRRRRLRRRRLLLLRLRRRRLRLLRRLLLLRRLLRRRRLLRRLRLLRLLRLRLLRRRRLLRLLRRRRLLRRRR
```

It has 104 letters, 58 `R` and 46 `L`. Read from heading north at index 0, it displaces the head
by $(-2,-2)$ and returns the heading to north. Its least period is 104. One block raises the
number of black cells by 12.

## Conjecture

For every finite initial black set $B_0$, including the empty set, there are $T\ge 0$ and
$r\in\lbrace 0,\ldots,103\rbrace$ such that the turn at every time $T+j$, $j\ge 0$, is
$w[(r+j) \bmod 104]$.

The assertion concerns the whole infinite tail of the turn sequence. Cells left behind are allowed
to stay black, and the board as a whole is not required to translate.
