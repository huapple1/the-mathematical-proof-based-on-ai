# P7 的五幂家族与扩大模数

日期 2026-12-06。主线采用近因子条件。下文 PAPER 结论尚未用 Lean 核验。

## 五幂家族的无限排除（PAPER）

令 \(v=5^k\)、\(n=3\cdot25^k+1\)，其中 \(k\ge1\)。定义 \(F_i=(-1)^iD_i\)，则 \(F_0=1\)、\(F_i=1-iF_{i-1}\)。对任意正整数 \(q\)，有 \(F_{i+q}\equiv F_i\pmod q\)。起点 \(F_q\equiv1\pmod q\)，其后由递推归纳。

因此对素数 \(p\ne5\)，只需按 \(k\bmod\operatorname{ord}_p(25)\) 计算 \(F_{(3\cdot25^k+1)\bmod p}\pmod p\)。由于目标下标 \(n\) 为偶数，这就是 \(D_n\bmod p\)。所得非平方类如下。

| \(p\) | \(\operatorname{ord}_p(25)\) | 被排除的 \(k\) 剩余类 |
|---:|---:|---|
| 7 | 3 | 1 |
| 17 | 8 | 2, 4, 6 |
| 19 | 9 | 2, 4, 5 |
| 29 | 7 | 5, 6 |
| 43 | 21 | 3, 4, 7, 8, 9, 10, 11, 12, 15, 16, 17 |

例如 \(k\equiv1\pmod3\) 时，\(25^k\equiv4\pmod7\)，故 \(D_n\equiv F_6=D_6\equiv6\pmod7\)，而 6 不是模 7 的平方。五行取并集后排除模 504 的 **464 类**，即 \(58/63\) 的指数。`scripts/p7_five_power_classes.py` 逐类复算并列出剩余 40 类。由于盘点的是整个周期，这个结论适用于任意大小的指数。它用的是对 \(D_n\) 的附加同余约束，原近因子条件单独能否排除每个 \(k\) 仍为 OPEN。

## 固定模数的局限（PAPER）

沿用 [近因子笔记](P7_NEAR_DIVISORS.md) 的 \(N\)，定义

\[
G=v^2+4N=\frac{D_{n-1}+D_{n-2}}3,\qquad D_n=(3v)^2G.
\]

对任意固定正整数 \(q\)，存在无穷多个 \(k\ge1\) 使 \(G\) 和 \(D_n\) 都是模 \(q\) 的平方。写 \(q=5^e q_0\)，其中 \(5\nmid q_0\)。取 \(k\) 为 \(25\) 在模 \(3q_0\) 下乘法阶的正倍数，则 \(n\equiv4\pmod{3q_0}\)。由 \(F_i\) 的周期性，\(D_{n-1}+D_{n-2}\equiv D_3+D_2=3\pmod{3q_0}\)，故 \(G\equiv1\pmod{q_0}\)。另一方面，L15 反例族的推导给出 \(N\equiv4\pmod5\)，所以 \(G\equiv1\pmod5\)。模 5 的单位平方根提升到模 \(5^e\)，再用中国剩余定理合并。有限组固定模数可取最小公倍数作为 \(q\)，因此增加有限个固定模数仍会留下无穷多个指数。这个结论并不限制随 \(v\) 增长的近因子模数。

## 扩大近因子模数（PAPER）

下述结论适用于整个 \(v>1\) 为奇数且 \(3\nmid v\) 的分支。设 \(n=3v^2+1\)、\(M=2ab(v^2-1)\)，并记

\[
Q=\frac{D_{n-3}}{n-4}=D_{n-4}+D_{n-5}=F_{n-4}-F_{n-5},\qquad N=MQ.
\]

由于 \(9\mid n-4\)，用 \(F_i\) 的模 27 周期和递推可得

| \(n-4\bmod 27\) | 0 | 9 | 18 |
|---|---:|---:|---:|
| \(Q\bmod 27\) | 18 | 9 | 0 |

所以 \(9\mid Q\) 恒成立，且 \(v^2\equiv7\pmod9\) 时 \(27\mid Q\)。若 \(v^2\equiv1\pmod{11}\)，则 \(Q\equiv F_0-F_{10}\equiv0\pmod{11}\)。在五幂家族中，这两个额外判据分别是 \(k\equiv1\pmod3\) 和 \(5\mid k\)。

[研究方向审查](GPT_REVIEW.md) 提议扫描 \(q_c=3v^2-c\)。对 \(c\ge2\) 且 \(q_c>0\)，周期性给出精确公式

\[
\gcd(D_{n-3},q_c)=\gcd(D_{c-2},q_c),\qquad
\frac{\gcd(D_{c-2},q_c)}{\gcd(c-3,q_c)}\mid Q.
\]

第一式来自 \(n-3=q_c+c-2\)，符号对最大公因数无影响。第二式用 \(D_{n-3}=(n-4)Q\) 消去与其已知因子 \(n-4\) 的重叠。本式中恢复 \(n-4=3(v^2-1)\) 的偏移是 \(c=3\)。

扫描 \(2\le c\le24\)、\(1\le k\le20\) 后，得到下表列出的新素因子。每一行都可独立证明：递推给出 \(p\mid D_{c-2}\)，条件 \(3v^2\equiv c\pmod p\) 给出 \(p\mid q_c\)，而 \(p>c+1\) 保证分母和原模数 \(M\) 都不含 \(p\)。五幂家族的条件来自枚举 \(25^k\bmod p\) 的整个周期。

| \(c\) | 新因子 \(p\) | \(v^2\bmod p\) | 五幂家族中的指数条件 |
|---:|---:|---:|---|
| 8 | 53 | 38 | \(k\equiv17\pmod{26}\) |
| 10 | 13 | 12 | \(k\equiv1\pmod2\) |
| 11 | 37 | 16 | \(k\equiv4\pmod{18}\) |
| 11 | 41 | 31 | \(k\equiv7\pmod{10}\) |
| 21 | 103 | 7 | \(k\equiv2\pmod{51}\) |
| 22 | 109 | 80 | \(k\equiv2\pmod{27}\) |

令 \(E\) 等于上述 3 的幂、符合条件时的 11 及表中所有适用素数的乘积。因为 \(E\mid Q\)，原近因子条件可用 \(M'=EM\) 代替 \(M\)。各附加素因子都与 \(v\) 互素。若表中有 \(r\) 个新素数适用，则根类数从 \(2^{\omega(M)}\) 增到 \(2^{\omega(M)+r}\)，但模数增加了 \(E\) 倍，允许比例上界缩小到原来的 \(2^r/E\)。

## 有限计算与复现（COMP）

脚本用分治合成递推区间的仿射变换，并可选用 `gmpy2` 的精确整数运算。标准库后端仍可运行相同的算法。安装了 `gmpy2` 时，可从仓库根目录复制以下命令。

```sh
python scripts/p7_five_power_classes.py
python scripts/p7_five_power_classes.py --offsets
python scripts/p7_near_divisors.py --gmp --expanded-modulus --limit 1000 --out data/p7_near_divisors_1000.json
python scripts/p7_near_divisors.py --gmp --expanded-modulus --five-powers --limit 3125 --out data/p7_five_powers.json
```

- 一般扫描测试了 \(1<v\le1000\) 内的 332 个候选，原模数和扩大模数的存活数均为零。数据见 [p7_near_divisors_1000.json](../../data/p7_near_divisors_1000.json)。
- 五幂扫描覆盖 \(k=1,2,3,4,5\)。原模数和扩大模数都排除了这五个指数。每个指数的模数、平方根余数及存活偏移见 [p7_five_powers.json](../../data/p7_five_powers.json)。

最新进展见 [指数整除证书](P7_EXPONENT_REFINEMENT.md)。模 504 剩余的 40 类已压缩到零类，并进一步逐轮加强了指数的必要整除条件。
