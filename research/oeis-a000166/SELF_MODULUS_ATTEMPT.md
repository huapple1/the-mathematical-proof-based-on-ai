# 19 分支：模 \(n\) 自见证路线的核查（负面结果）

日期：2026-12-14。本文核查上一条建议："用 \(n\) 自身做模数"能否绕开
[S19_FINITE_STATE.md](S19_FINITE_STATE.md) §4 的好素数见证抵消障碍。

**结论：不能。** 范式引理成立，但由此得到的模 \(n\) 同余正好塌回恒等式
\(D_n\equiv(-1)^n\pmod n\)，不产生新信息。本文保留推导，避免后续重复走这条路。

## 1. 残余范式引理（PAPER，成立）

设 \(\ell\ge7\)，19 分支残余候选满足
\[
n-1=2^{\ell A}\cdot3^2\cdot11^{\ell t-1}\cdot G^\ell,\qquad t\ge1,
\]
其中 \(G\) 是好素数乘积，且 \(D_n=b^\ell\)。

由 V2、V11（P3-B）、W3 与“\(D_n=b^\ell\)”可得：

- \(v_2(C_n)=0\)；
- \(v_3(C_n)\equiv-2\pmod\ell\)，且 \(v_3(C_n)\ge\ell-2\)；
- \(v_{11}(C_n)=1\)（因 \(c=\ell t-1\ge6\ge2\)）；
- 对 \(p\mid n-1,\ p\notin\{2,3,11\}\)，\(v_p(C_n)=0\)；
- 对 \(p\nmid n-1\)，\(v_p(C_n)=v_p(D_n)\equiv0\pmod\ell\)。

因此存在正整数 \(Z\) 使
\[
C_n=3^{\ell-2}\cdot11\cdot Z^\ell. \tag{1}
\]

再令
\[
Y=2^A G\,11^t,
\]
则
\[
n-1=\frac{9Y^\ell}{11},\qquad 9Y^\ell=11(n-1). \tag{2}
\]

由 (1)(2)：
\[
D_n=(n-1)C_n
=\frac{9Y^\ell}{11}\cdot3^{\ell-2}11Z^\ell
=3^\ell(YZ)^\ell=(3YZ)^\ell,
\]
故 \(b=3YZ\)（取正数）。这部分是自洽的，不是新障碍。

## 2. 模 \(n\) 条件塌成恒等式

由递推 \(D_{n-1}=(n-1)D_{n-2}+(-1)^{n-1}\) 得
\[
C_n=D_{n-1}+D_{n-2}=nD_{n-2}+(-1)^{n-1},
\]
所以
\[
C_n\equiv(-1)^{n-1}\pmod n. \tag{3}
\]
把 (1) 代入 (3)：
\[
3^{\ell-2}11Z^\ell\equiv(-1)^{n-1}\pmod n. \tag{4}
\]
由 (2) 在模 \(n\) 下给出 \(9Y^\ell\equiv-11\pmod n\)，即
\[
Y^\ell\equiv-11\cdot9^{-1}\pmod n. \tag{5}
\]
将 (4)(5) 相乘：
\[
(3YZ)^\ell
=3^\ell Y^\ell Z^\ell
\equiv(-1)^n\pmod n. \tag{6}
\]
但因 \(b=3YZ\)，(6) 就是
\[
D_n\equiv(-1)^n\pmod n,
\]
这是错排数的基本恒等式。**没有新约束。**

## 3. 为什么这不解决问题

上一轮希望用模 \(n\) 避开辅助素数 \(q\mid G\) 的抵消。问题是范式 (1)(2) 已经把
\(b\) 完全分解成 \(3YZ\)，模 \(n\) 条件只是在重新陈述 \(b^\ell=D_n\equiv(-1)^n\)。
因此它既不能排除 \(G\)，也不能给出新的有限状态。

## 4. 修正方向：\(Y^\ell-1\) 的本原素因子（OPEN）

详细展开见 [S19_PRIMITIVE_WITNESS.md](S19_PRIMITIVE_WITNESS.md)。简述如下。

一个真正绕开 \(G\) 的候选来源不是辅助素数表，而是由 \(n\) 自己生成的本原素数：

取 \(q\) 为 \(Y^\ell-1\) 的本原素因子。则
\[
\operatorname{ord}_q(Y)=\ell,\quad q\equiv1\pmod\ell,\quad q\nmid Y,
\]
故 \(q\nmid G\)，不会被 \(G\) 抵消；且 \(Y^\ell\equiv1\pmod q\)，由 (2)
\[
n\equiv1+\frac{9}{11}=\frac{20}{11}\pmod q. \tag{7}
\]
若对所有这样的本原 \(q\)，式 (7) 处的 \(D_n\bmod q\) 都是 \(\ell\) 次非剩余，即得矛盾。

 COMP 初检（\(q<10000\)，两种奇偶提升 \(n\equiv20/11\) 或 \(20/11+q\pmod{2q}\)）：
并非所有 \(q\equiv1\pmod\ell\) 都满足该非剩余条件。例如
\(\ell=7\) 有 203 个候选 \(q\)，其中 25 个失败；\(\ell=11\) 有 125 个，6 个失败；
\(\ell=13\) 有 99 个，2 个失败。因此不能假设任意本原素因子都可用。

下一步需要回答的是：对任意 \(Y\)，\(Y^\ell-1\) 的本原素因子中是否至少有一个满足非剩余条件。
这是 OPEN；若成立，它给出依赖 \(n\) 且不被 \(G\) 抵消的见证。若失败，则转向
\(a=v_3(n-1)=0\) 分支或 Lean 形式化。

## 5. 复现

本文主要是代数核查。相关计算可直接用：

```bash
python - <<'PY'
# 见 STATUS.md 中 s19_finite_state 的复现命令
PY
```
