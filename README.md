# i：旋转生成器 — The Generator of Rotation

> 虚数单位 i 的五维跨域映射 | Five faces of the imaginary unit, five domains, one generator

---

## 中文

### 核心洞见

**i² = −1**

这不是一个古怪的记号。这是一个**代数指令**：乘 i 就是逆时针转 90°。再乘一次 i，又是 90°——两次之后面朝反方向，就是 −1。

复数 z = a + bi 既是一个数，也是一个**旋转加缩放**的操作。这就是 i 的本质：**实部和虚部组成一个二元相空间，乘 i 在相空间里旋转**。

### 跨域映射表

| 维度 | 物理系统 | 骨架公式 | i 的角色 | 偏离信号 |
|------|---------|---------|---------|---------|
| **代数闭包** | 方程求解、特征值 | x² + 1 = 0 → x = ±i | 使每个多项式都有根 | 实数域不封闭 |
| **相移器** | 交流电、阻抗 | V = I·(R + iX) | i 区分有功/无功功率 | 谐波失真 |
| **旋量旋转** | 量子自旋、SU(2) | e^{iθσ/2} | i 生成旋转代数 | 退相干 |
| **解析信号** | 通讯、雷达 | z(t) = x + i·Ĥ[x] | i 把实信号延拓到复平面 | 瞬时频率异常 |
| **复势** | 流体、电磁 | w(z) = φ + iψ | i 让势流函数共轭 | 奇点、涡旋 |

### 结构

```
i-as-rotation/
├── README.md                   本文件（双语）
├── SKILL.md                    OpenClaw skill 定义
├── dimensions/                 五维深度文档
│   ├── 01_algebraic_closure.md    代数闭包
│   ├── 02_phase_shifter.md        相移器
│   ├── 03_spinor_rotation.md      旋量旋转
│   ├── 04_analytic_signal.md      解析信号
│   └── 05_complex_potential.md    复势
├── scripts/                    五个可运行 demo
│   ├── algebraic_closure_demo.py   复平面求根
│   ├── phase_shifter_demo.py       RC 电路相移
│   ├── spinor_rotation_demo.py     2D 旋转与自旋
│   ├── analytic_signal_demo.py     希尔伯特变换
│   └── complex_potential_demo.py   保角映射 / 流线
├── figures/                    生成的可视化图表
└── LICENSE (MIT)
```

### 根：i² = −1

所有维度都从同一个事实出发：**乘 i 旋转 90°**。这就是 i 的全部定义，它推导出所有其他性质。

---

## English

### Core Insight

**i² = −1**

This is not a quirky notation. It's an **algebraic instruction**: multiply by i means rotate 90° counterclockwise. Multiply by i again, another 90° — now you're facing backward, which is −1.

The complex number z = a + bi is simultaneously a number and a **rotation-plus-scaling operation**. That's the essence of i: real and imaginary parts form a 2D phase space, and multiplying by i rotates within it.

### The Cross-Domain Map

| Dimension | Physical System | Core Formula | i's Role | Deviation Signal |
|-----------|----------------|-------------|----------|-----------------|
| **Algebraic Closure** | Equation solving, eigenvalues | x² + 1 = 0 → x = ±i | Makes every polynomial solvable | Real field not closed |
| **Phase Shifter** | AC circuits, impedance | V = I·(R + iX) | i separates real/reactive power | Harmonic distortion |
| **Spinor Rotation** | Quantum spin, SU(2) | e^{iθσ/2} | i generates rotation algebra | Decoherence |
| **Analytic Signal** | Communication, radar | z(t)=x+i·Ĥ[x] | i extends real signal to complex plane | Instantaneous frequency anomalies |
| **Complex Potential** | Fluids, EM | w(z)=φ + iψ | i conjugates potential with stream function | Singularities, vortices |

### Structure

```
i-as-rotation/
├── README.md                   Bilingual (this file)
├── SKILL.md                    OpenClaw skill definition
├── dimensions/                 Five deep-dive docs
├── scripts/                    Five runnable demos
├── figures/                    Generated visualizations
└── LICENSE (MIT)
```

### The Root: i² = −1

Every dimension starts from one fact: **multiply by i to rotate 90°**. That's all i is defined by. Everything else follows.
