# 第 23 轮校验线 V 报告

四页全部是第 22 轮新建/扩写、从未过 V 的页。逐条打开原始资料核对，只改有证据的错误；每条给结论。

## 汇总

| 页面 | 断言 | 正确 | 已改正 | 无法核实并降级 | 补注 |
| --- | --- | --- | --- | --- | --- |
| docs/hardware/isolated-power/01-flyback.mdx | 64 | 48 | 16 | 0 | 0 |
| docs/hardware/isolated-power/02-isolation-safety.mdx | 62 | 56 | 6 | 0 | 0 |
| docs/hardware/linux/tcp-ip.mdx | 45 | 43 | 1 | 0 | 1 |
| docs/hardware/linux/ebpf.mdx | 32 | 29 | 3 | 0 | 0 |
| 合计 | 203 | 176 | 26 | 0 | 1 |

## 一、docs/hardware/isolated-power/01-flyback.mdx（64 条）

| # | 断言 | 结论 | 证据 / 修改 |
| --- | --- | --- | --- |
| 1 | 85 Vac 整流母线约 120 V | 正确 | 85 × √2 = 120.2 V |
| 2 | 265 Vac 整流母线约 375 V | 正确 | 265 × √2 = 374.8 V |
| 3 | `Vds = Vin + Vfl + Vspike`、`Vfl = n(Vo + Vf)` | 正确 | 反激基本关系，与 TN0023 §1.2 的 Vfl 定义一致 |
| 4 | 表：650 V 器件、Vfl 约 100 V、留给尖峰约 100 V | 已改正 | 原表把 Vfl 复制成“尖峰余量”，与下文“75～80% 降额”矛盾。改为 `Vin+Vfl=475 V（73%）`、到额定剩 175 V、80% 降额后尖峰预算 45 V（算术） |
| 5 | 表：700 V 行同理 | 已改正 | 495 V（71%）、剩 205 V、80% 降额后 65 V |
| 6 | 表：800 V 行同理 | 已改正 | 525 V（66%）、剩 275 V、80% 降额后 115 V |
| 7 | 表下“建议上限按额定 75%～80% 留裕量” | 已改正 | 三行数值实际是 65%～75%；改为按 65%～75% 留 `Vin+Vfl`，再按 80% 降额算尖峰预算 |
| 8 | DCM 传输功率 `P = ½ × Lp × Ipk² × f` | 正确 | 能量守恒；与 TN0023 的 Lp 式互推 |
| 9 | 临界电感 `Lp_boundary ≈ 1.5 mH` | 正确 | 代入 100 V、0.5、6.25 W、132 kHz 得 1.515 mH |
| 10 | 满载最低线接近 BCM、轻载 DCM | 正确 | 1.52 mH ≈ 1.515 mH；设计点自洽 |
| 11 | TN0023 §1.2 第 1 步：`Vin_min = Vac_min × √2 − 20 V`，20 V 是纹波余量 | 正确 | TN0023 §1.2 原文 “minus about 20 V of ripple voltage” |
| 12 | Dmax / Ipk 两式 | 正确 | TN0023 §1.2 第 2、3 步 |
| 13 | Lp 式 | 正确 | §1.2 第 4 步 |
| 14 | Np 式（含 ×25.4 与 4π×10⁻⁸） | 正确 | §1.2 第 5 步（式 4）；量纲复核：`lg(mm)×Lp/(Ae(cm²)×4π×10⁻⁸)` |
| 15 | Ns / Naux 两式 | 正确 | §1.2 第 6 步 |
| 16 | Bmax 式 | 正确 | §1.2 第 7 步 |
| 17 | “八个公式” | 已改正 | 原文是 §1.2 的七步（第 6 步同时给 Ns、Naux）；改为“七步流程（下表拆成两行）” |
| 18 | `4π×10⁻⁸` 是“真空磁导率在 cm-gauss 单位制下的写法” | 已改正 | cm-gauss 制下 μ0 不是这个数；它由 μ0=4π×10⁻⁷ H/m 与 mm/cm² 两次换算合成，已补推导 |
| 19 | 气隙起点 0.015 in，合理范围 0.005～0.03 in | 正确 | §1.1 起点 0.010～0.020 in；§1.2 合理 0.005～0.03 in |
| 20 | 范围归因给 §1.1 | 已改正 | 范围在 §1.2，补“（§1.2）” |
| 21 | TN0023 §1.4 例：Vin 100 V、35 W、η 0.85、100 kHz、EF20 Ae=0.315 cm² | 正确 | §1.4 原文 |
| 22 | TN0023 例：Dmax 0.50、Ipk 1.65 A、Lp 304 μH | 正确 | §1.4；复算 1.65、3.04e-4 |
| 23 | TN0023 例：Np 54.1、Ns 12.5、Naux 8.4 | 正确 | §1.4；复算 54.1/12.5/8.4 |
| 24 | TN0023 例：Bmax 2936 G | 正确 | §1.4；复算 2944（原文取整差） |
| 25 | VIPER317H 开关频率 132 kHz | 正确 | DS13285 Rev 6 Table 7：H 型 119/132/145 kHz |
| 26 | 5 V/1 A：Vin_min 100.2 V、Dmax 0.500、Ipk 0.250 A、Lp 1.52 mH | 正确 | 复算 100.21/0.5/0.2495/1.521 mH |
| 27 | 5 V/1 A：Np 107、Ns 6、Naux 17 | 正确 | 复算 107.4/5.98/16.66 |
| 28 | 5 V/1 A：Bmax 884 G | 已改正 | 用取整后的 Lp_real=1.51 mH、Ipk=0.249 A 算是 880 G；表、正文统一为 880 G，并把 884 G 标成未取整估值 |
| 29 | 代码输出 `Ipk = 0.250 A`、`Bmax = 884 G` | 已改正 | 本机实跑：0.249 A、880 G；输出块已与代码一致 |
| 30 | 取整后 n=17.83、Vfl=99.9 V、Lp_real=1.51 mH | 正确 | 复算 17.833、99.87、1.510 mH |
| 31 | 265 Vac 时 Vds 475 V、钳位后约 625 V、对 800 V 余约 20% | 正确 | 375+99.9；625/800=78% |
| 32 | 换 EF20 需约 121 匝 | 正确 | 复算 121.0 |
| 33 | “EF25 量级，Ae ≈ 0.40 cm²” | 已改正 | TDK E 25/13/7 数据手册：Ae = 52.5 mm² = 0.525 cm²；改为“示例假设 Ae=0.40，EF25 实际 0.525” |
| 34 | 107 匝 0.28 mm 分 3 层、每层 36 匝、占宽 10 mm | 已改正 | 10.08 mm 的算术对，但基于错误的骨架宽度，结论“3 层放得下”不成立 |
| 35 | 常见 EF25 骨架绕线宽度 12～14 mm | 已改正 | TDK B66208 骨架尺寸图：绕线宽度 9.4 mm；改为 9.4 mm、每层 33 匝、107 匝要 4 层 |
| 36 | `Lp = μ0 × Np² × Ae / lg` | 正确 | 磁路基本式 |
| 37 | 气隙加倍 → 电感减半、峰值电流约 √2 倍 | 正确 | `P = ½LI²f` 固定 P、f |
| 38 | Bsat 随温度下降，按最高温留 20%～30% | 正确 | 铁氧体材料通性（定性；页面已声明是工程做法） |
| 39 | 透入深度式、132 kHz δ≈0.18 mm、2δ≈0.36 mm | 正确 | 复算 0.182 mm、0.364 mm |
| 40 | 次级 1.7 A 有效值 | 正确 | 峰值 4.44 A、D≈0.5 三角波 → 约 1.8 A |
| 41 | 窗口三式（每层/层数/总高） | 正确 | 几何 |
| 42 | AN1897 漏感 1%～3% 初级电感 | 正确 | AN1897 §1.2 原文 “1 to 3% of the open circuit primary inductance” |
| 43 | Llk 15 μH、Pleak 0.062 W | 正确 | 复算 0.0619 W |
| 44 | Prcd ≈ 0.10 W / 0.09 W | 正确 | 复算 0.103 W / 0.093 W |
| 45 | AN1897 §1.1.5 的 RCD/稳压管取舍 | 正确 | 原文：RCD 便宜但钳位随负载变、过载/高压开机可能超 BVdss；稳压管精确但满载损耗大 |
| 46 | AN1897 最终推荐稳压管 | 正确 | §1.1.5 “A Zener clamp is recommended” |
| 47 | VIPer22A-E BVdss 730 V | 正确 | AN1897 §1.1.5 原文 |
| 48 | Vr 式、26 V、10:1 时约 42 V | 正确 | 5+375×6/107=26.0；5+37.5=42.5 |
| 49 | LM25180 参考设计 100 Ω + 22 pF | 正确 | SNVSB79B §9.2.1.2.4 Flyback Diode |
| 50 | TL431 Vref 2.495 V（2.440～2.550）、Iref 24 μA、Imin 0.4～1 mA | 正确 | SLVS543S §6.5 表：2440/2495/2550 mV、24 μA、0.4/1 mA |
| 51 | TL431 分压式、2.43k/2.49k→4.99 V、Rled≈260 Ω | 正确 | 复算 4.988 V；Rled 258 Ω（≈260） |
| 52 | UCC28700：105 kHz、76%、空载<30 mW、匝比 13～15 | 正确 | SLUSB41A §9.2.1 Table 1；§9.2.2.7 “13 to 15” |
| 53 | LM25180：65 V/0.4 Ω/1.5 A、3:1、30 μH、2 A、10～36 V、86% | 正确 | SNVSB79B 首页与 §9.2.1 |
| 54 | VIPer31 抖频 ±7%、200 Hz（§4.6） | 正确 | DS13285 §4.6；Table 7 FD=±7%·FOSC、FM=200 Hz |
| 55 | PFM 等效频率可降到几百 Hz（§4.10） | 正确 | DS13285 §4.10 原文 |
| 56 | UCC28700 谷底开通、LM25180 BCM | 正确 | SLUSB41A §8.4.3；SNVSB79B §8.4.3（BCM at heavy loads） |
| 57 | VIPer31 `tON_MIN` 是 350 ns | 已改正 | Table 7：250/300/350 ns；改为“最大 350 ns（典型 300 ns）” |
| 58 | 265 Vac 满载 ton≈1 μs | 正确 | 1.52e-3×0.249/375 = 1.01 μs |
| 59 | 30/60/132 kHz 三档 | 正确 | DS13285 Table 7（X/L/H） |
| 60 | “AN1897 的变压器规格就是 ±15%” | 已改正 | AN1897 §4 Figure 12 只给 Lp=2.8 mH @1 kHz, 0.3 V，未给公差；改为“±15% 是本文建议的打样公差” |
| 61 | 参考资料 1/4/5/6 的书名、文档号与 URL | 正确 | 四条 URL 均 200；TN0023 Doc ID 12864 Rev 2、SLUSB41A、SNVSB79B、SLVS543S |
| 62 | 参考资料 2 的章节（§1.1.4～§1.2、§4） | 已改正 | Y1 2200 pF、X2 0.1 μF 在 §5 Table 6 BOM，不在 §4；补 §5 并拆开描述 |
| 63 | 参考资料 3 的 “Table 3/6/7” | 已改正 | 800 V 在 Table 5（Power section）、限流/频率/tSS 在 Table 7；改为 Table 4/5/7 |
| 64 | 新增 TDK E 25/13/7 参考 | 正确 | URL 200；Ae=52.5 mm²、B66208 绕线宽 9.4 mm，用于第 33～35 条 |

## 二、docs/hardware/isolated-power/02-isolation-safety.mdx（62 条）

| # | 断言 | 结论 | 证据 / 修改 |
| --- | --- | --- | --- |
| 1 | 功能/基本/附加/双重/加强五类隔离的定义 | 正确 | SLUP419 第 5 页 “There are five types of isolation grades” |
| 2 | ES1 ≤ 60 V，不需对用户隔离 | 正确 | SLUP419 第 5 页 |
| 3 | ES2 60～120 V，需基本隔离 | 正确 | 同上 |
| 4 | ES3 > 120 V，需加强隔离 | 正确 | 同上 |
| 5 | 输出接地会改变所需隔离等级 | 正确 | SLUP419 第 9 页：输出接地只需基本隔离 |
| 6 | 爬电是沿表面的最短距离，管漏电起痕 | 正确 | SLUP419 第 2 页 |
| 7 | 间隙是空气中的最短距离，管瞬态击穿 | 正确 | SLUP419 第 2 页 |
| 8 | 爬电距离不能小于电气间隙 | 正确 | SLUP419 第 3 页原文 |
| 9 | 爬电受工作电压/污染/材料组影响 | 正确 | 第 2 页 |
| 10 | 间隙受瞬态电压/气压（海拔）/污染影响 | 正确 | 第 2 页 |
| 11 | 污染等级 1～4 的定义与场景 | 正确 | 第 3～4 页 |
| 12 | 材料组 I/II/IIIa/IIIb 的 CTI 范围 | 正确 | Table 1：600≤、400≤<600、175≤<400、100≤<175 |
| 13 | 大多数 FR4 是 IIIa | 正确 | 第 3 页原文 |
| 14 | Table 3 的 63/400/800/1000 V 四行数值 | 正确 | 渲染第 7 页逐格核对：0.2/0.63/0.9/1.25、1.0/2.0/2.8/4.0、2.4/4.0/5.6/8.0、3.2/5.0/7.1/10.0 |
| 15 | 400 V、PD2、FR4 基本 4.0 mm、加强 8.0 mm | 正确 | 第 7 页正文与 Table 3 |
| 16 | IEC 62368-1 Table 17：400 V、PD2、加强 I 4 / II 5.6 / III 8 mm | 正确 | SLUP419 第 9 页（已含加强加倍） |
| 17 | 2.5 kV、PD2 的基本间隙约 1.5 mm | 正确 | 第 8 页 Table 5：“1.5 (1.8)” |
| 18 | IEC 62368-1 Table 10 加强 3.6 mm | 正确 | 第 9 页例子 |
| 19 | 5000 m 修正 1.48，3.6→5.33 mm | 正确 | 第 10 页 Table 6 与正文 |
| 20 | 最小槽宽 0.25/1.0/1.5 mm | 正确 | 第 11 页 Table 7 |
| 21 | PD2 下 0.5 mm 的槽不能算增加爬电 | 正确 | Table 7：PD2 最小 1.0 mm |
| 22 | 开槽只增加爬电、不改变间隙 | 正确 | 第 11 页原文 |
| 23 | 变压器四项构造（挡墙/胶带/三重绝缘线/骨架） | 正确 | 概念；与 AN1897 的 3 mm barrier 一致 |
| 24 | AN1897：EER28L 磁芯、ER28（6+9 针）骨架 | 正确 | AN1897 §4 Figure 12 |
| 25 | AN1897：65 匝、2 层、0.3 mm、挡墙 3 mm | 正确 | §4 Table 5、Figure 13 |
| 26 | AN1897：Lp = 2.8 mH | 正确 | §4 Figure 12 “Lp = 2.8 mH 1 kHz, 0.3V” |
| 27 | AN1897：Lp 2.8 mH ±15% | 已改正 | Figure 12 只给标称值，未给公差；改为“原文未给公差” |
| 28 | AN1897：Lk < 28 μH | 正确 | §4 Figure 12 |
| 29 | 变压器规格表 8 项（Lp/匝比/漏感/磁芯/线径/绝缘/耐压/引脚） | 正确 | 设计建议；与 AN1897 规格书结构一致 |
| 30 | “AN1897 把 Lp=2.8 mH ±15%…全部写清楚” | 已改正 | 去掉 ±15%，并补 Figure 12 出处 |
| 31 | VIPer31 9～12 脚 N.C.，必须悬空保证安全间隙 | 正确 | DS13285 Table 1 原文 |
| 32 | Y 电容给共模电流一条低阻抗回路 | 正确 | 概念；与 AN1897 的 C1/C2 用法一致 |
| 33 | AN1897：两颗 Y1 2200 pF（C1、C2）+ X2 0.1 μF（C3） | 正确 | §5 Table 6 BOM |
| 34 | Ileak 式、2.2 nF/230 V/50 Hz=0.159 mA、表格三行 | 正确 | 复算 0.0723/0.159/0.340 mA（50 Hz）与 0.0867/0.191/0.408（60 Hz） |
| 35 | 不能拿“别人用 2.2 nF”当依据 | 正确 | 定性；限值随产品类别变化 |
| 36 | Y1/Y2 等级、安全件认证、失效开路 | 正确 | 概念 |
| 37 | TL431 三个数（2.495 V、24 μA、0.4～1 mA） | 正确 | SLVS543S §6.5 |
| 38 | Vo 式、2.43k/2.49k→4.99 V | 正确 | 复算 4.988 V |
| 39 | 10 kΩ、0.25 mA 时低于 Imin | 正确 | 复算 0.25 mA < 1 mA |
| 40 | CTR 是范围、随温度/老化下降 | 正确 | 概念 |
| 41 | Rled ≈ 260 Ω | 已改正 | 用 4.988 V 算是 258 Ω；正文改为 258（标称取 260） |
| 42 | 光耦本身有爬电/间隙/绝缘要求 | 正确 | 概念 |
| 43 | 环路至少两个极点（TL431 补偿 + 光耦极电容） | 正确 | 概念 |
| 44 | UCC28700 105 kHz/13～15/76%；LM25180 3:1/30 μH/10～36 V/86% | 正确 | SLUSB41A §9.2.1、§9.2.2.7；SNVSB79B §9.2.1 |
| 45 | 标准体系六项（60664-1/62368-1/61800-5/62109-1/UL 1577/VDE 0884-11/GB 4943.1） | 正确 | SLUP419 第 4～5 页与参考文献 |
| 46 | 不能拿 60664-1 的表替代 62368-1 的表 17 | 正确 | SLUP419 第 7～9 页：两者数值与适用条件不同 |
| 47 | hipot `2 × Vworking + 1000 V`、265 V→1530 V、1.5 kV 常见 | 正确 | SLUP419 第 11 页原文与算例 |
| 48 | hipot 四项测试与失败原因 | 正确 | 概念 |
| 49 | 认证流程五项准备 | 正确 | 概念 |
| 50 | 共模电流路径（层间电容/散热器/外壳→Y 电容→LISN） | 正确 | 概念；与 AN1897 §2 的散热器接地建议一致 |
| 51 | AN1897：初级绕最里层、驱动端放起始端 | 正确 | §1.2 原文 |
| 52 | 初级分两层、中间绝缘可把内部电容降到约 1/4 | 正确 | §1.2 “cut the internal capacitance … by a four factor” |
| 53 | 次级兼作屏蔽层、辅助绕组尖峰变小 | 正确 | §1.2 原文 |
| 54 | 屏蔽绕组把共模电流引回源端 | 正确 | 概念 |
| 55 | AN1897 §2：回路面积最小、散热器接地、控制地/功率地分开 | 正确 | §2 原文三句 |
| 56 | “最后在母线电容的返回点单点汇合”也是 AN1897 §2 的原文 | 已改正 | §2 全文无此句；改为“原文没有规定汇合点，单点汇合是通用做法” |
| 57 | 放电 τ=47 s、375→60 V 约 86 s、P≈0.30 W | 正确 | 复算 47 s、86.1 s、0.299 W |
| 58 | 高压安全六条 | 正确 | 概念 |
| 59 | 代码输出 `Rled = 260 ohm` | 已改正 | 本机实跑 258 ohm；输出块已改 |
| 60 | 代码海拔修正 3.60/5.33 mm | 正确 | 本机实跑一致 |
| 61 | 参考资料 1/3/4/5/6 的文档号与 URL | 正确 | 五条 URL 均 200；DS13285、SLUP419、SLVS543S、SNVSB79B、SLUSB41A |
| 62 | 参考资料 2 的章节（§1.1.4、§1.2、§2、§4） | 已改正 | Y1/X2 在 §5 Table 6；补 §5（Table 6 BOM） |

## 三、docs/hardware/linux/tcp-ip.mdx（45 条）

| # | 断言 | 结论 | 证据 / 修改 |
| --- | --- | --- | --- |
| 1 | 11 种状态、状态机来自 RFC 9293 §3.3.2 | 正确 | RFC 9293 §3.3.2 State Machine Overview |
| 2 | 状态表“在等什么/哪一侧/谁会卡住” | 正确 | RFC 9293 状态定义 + Linux 定时器语义 |
| 3 | `listen()` 的 backlog 自 Linux 2.2 指已完成握手队列 | 正确 | listen(2) “changed with Linux 2.2 … completely established sockets waiting to be accepted” |
| 4 | 半连接队列上限是 `tcp_max_syn_backlog` | 正确 | listen(2) 同段 |
| 5 | backlog 超过 `somaxconn` 被静默截断 | 正确 | listen(2) “silently capped to that value” |
| 6 | accept 队列满时新连接可能被忽略或回 RST | 正确 | listen(2)；`tcp_abort_on_overflow` |
| 7 | SYN 队列满时新 SYN 被丢、客户端重传 | 正确 | tcp(7) tcp_max_syn_backlog 段 |
| 8 | SYN cookies 生效时半连接队列无逻辑上限 | 正确 | listen(2) “no logical maximum length and this setting is ignored” |
| 9 | `somaxconn` 4096（5.4 起）、之前 128 | 正确 | listen(2)；ip-sysctl “Defaults to 4096. (Was 128 before linux-5.4)” |
| 10 | `tcp_max_syn_backlog` ≥128 MB 时 1024、≤32 MB 时 128 | 正确 | tcp(7) 原文 |
| 11 | 内存介于 32～128 MB 时的默认值 | 补注 | tcp(7)：默认 256；表内补“中间 256” |
| 12 | 每个 SYN_RECV 请求约占 304 字节 | 正确 | ip-sysctl “consumes about 304 bytes of memory” |
| 13 | `tcp_syncookies` 默认 1，0/1/2 语义 | 正确 | tcp(7) 原文 |
| 14 | `ss -lnt` 的 Recv-Q/Send-Q 语义 | 正确 | ss(8)（监听套接字） |
| 15 | `nstat` 的 ListenOverflows/ListenDrops | 正确 | 内核 TcpExt 计数器 |
| 16 | SYN cookies 是最后手段、偏离协议 | 正确 | tcp(7) “last resort … violation of the TCP protocol” |
| 17 | 两次握手不能确认客户端收到 SYN+ACK | 正确 | RFC 9293 状态机与旧 SYN 反例 |
| 18 | 初始序列号要难以预测（RFC 9293 §3.4） | 正确 | RFC 9293 §3.4.1（clock + PRF，unpredictable to attackers） |
| 19 | 全双工关闭、FIN/ACK 分开发 | 正确 | RFC 9293 |
| 20 | TIME_WAIT 固定 60 s（`TCP_TIMEWAIT_LEN`） | 正确 | include/net/tcp.h `#define TCP_TIMEWAIT_LEN (60*HZ)` |
| 21 | TIME_WAIT 的两个作用 | 正确 | RFC 9293 §3.4.2/关闭语义 |
| 22 | `tcp_fin_timeout` 管 orphan 的 FIN_WAIT2、默认 60 s | 正确 | ip-sysctl “orphaned … FIN_WAIT_2 … Default: 60 seconds”；tcp(7) 同值 |
| 23 | `tcp_tw_reuse` 只影响主动发起连接的一方 | 正确 | tcp(7)/内核 `tcp_twsk_unique` 只在出向连接调用 |
| 24 | `tcp_tw_reuse` 默认关闭 | 已改正 | tcp(7) 写 disabled，但 ip-sysctl 与内核源码默认是 2（仅回环）；表格、说法表与正文都改为两说并列并以本机 `cat` 为准（内核源码 `sysctl_tcp_tw_reuse = 2`） |
| 25 | TIME_WAIT 复用的三层约束 | 正确 | RFC 1122 §4.2.2.13 的序号条件 + 内核时间戳判断 |
| 26 | `tcp_tw_recycle` 在 4.12 被移除 | 正确 | tcp(7) “Linux 2.4 to Linux 4.11” |
| 27 | TIME_WAIT 出现在主动关闭方 | 正确 | RFC 9293 |
| 28 | CLOSE_WAIT 堆积是应用漏 close | 正确 | CLOSE_WAIT 定义（等本地 close） |
| 29 | RST 的五个来源 | 正确 | 端口无监听/listen(2)、`tcp_abort_on_overflow`、SO_LINGER、防火墙、半开连接 |
| 30 | FIN_WAIT2 的 orphan 超时与 LAST_ACK/CLOSING | 正确 | ip-sysctl；RFC 状态机 |
| 31 | `TCP_DELACK_MIN` 40 ms、`TCP_DELACK_MAX` 200 ms | 正确 | include/net/tcp.h `HZ/25`、`HZ/5`（HZ=100/250/1000 均为 40/200 ms） |
| 32 | Nagle + 延迟确认造成约 40 ms | 正确 | 机制：DELACK_MIN 40 ms |
| 33 | `TCP_CORK` 最多 200 ms | 正确 | tcp(7) “200 millisecond ceiling” |
| 34 | `TCP_NODELAY` 代码 | 正确 | tcp(7) 选项语义 |
| 35 | BDP 式与三行算例 | 正确 | 复算 2.5 MB、1.25 MB、6.25 kB |
| 36 | 窗口字段 16 位、不缩放最大 64 kB | 正确 | TCP 头定义 |
| 37 | 快速重传 3 个重复 ACK（`TCP_FASTRETRANS_THRESH`） | 正确 | include/net/tcp.h `#define TCP_FASTRETRANS_THRESH 3` |
| 38 | 初始 RTO 1 s、最小 200 ms | 正确 | `TCP_TIMEOUT_INIT (1*HZ)`、`TCP_RTO_MIN (HZ/5)` |
| 39 | 初始 cwnd 10 MSS（`TCP_INIT_CWND`，RFC 6928） | 正确 | include/net/tcp.h `#define TCP_INIT_CWND 10` |
| 40 | `ss -ti` 的 cwnd/rtt/rto/ato/wscale/ssthresh/retrans | 正确 | ss(8) 逐字段 |
| 41 | sysctl 表其余八项默认值 | 正确 | tcp(7)、ip-sysctl（somaxconn 4096、syncookies 1、fin_timeout 60、keepalive 7200/75/9、port 32768～60999） |
| 42 | keepalive 默认约 11 分钟放弃 | 正确 | tcp(7) “approximately an additional 11 minutes (9 probes an interval of 75 seconds apart)” |
| 43 | keepalive 不能发现进程卡死 | 正确 | 内核仍回 ACK，keepalive 只看链路/主机 |
| 44 | 排查流程与 tcpdump 过滤式 | 正确 | ss(8) 的 `dst` 运算符；pcap-filter 语法 |
| 45 | 参考资料 6 条与 URL | 正确 | 六条 URL 均 200（含 git.kernel.org 的 tcp.h 页） |

## 四、docs/hardware/linux/ebpf.mdx（32 条）

| # | 断言 | 结论 | 证据 / 修改 |
| --- | --- | --- | --- |
| 1 | strace/perf/日志/内核模块四种手段的取舍 | 正确 | 定性；strace 开销用了“可能” |
| 2 | 加载→验证→JIT→挂载四道关 | 正确 | bpf(2) 与 verifier 文档 |
| 3 | `BPF_PROG_LOAD` 传指令/类型/license/日志缓冲 | 正确 | bpf(2) BPF_PROG_LOAD |
| 4 | 验证器沿所有可达路径模拟、跟踪寄存器与栈 | 正确 | docs.kernel.org/bpf/verifier.html |
| 5 | 越界/未初始化/标量当指针/helper 参数不匹配会被拒 | 正确 | verifier 文档 |
| 6 | 4.15 前 JIT 默认关闭、`CONFIG_BPF_JIT_ALWAYS_ON` | 正确 | bpf(2) JIT 段 |
| 7 | `bpf_jit_enable` 0/1/2 语义 | 正确 | bpf(2)：0 关闭、1 启用、2 调试并写内核日志 |
| 8 | 验证失败返回 `EACCES` | 正确 | bpf(2) ERRORS：EACCES “failed verification” |
| 9 | “`bpftool prog load` 也能指定日志级别” | 已改正 | 当前 bpftool CLI 没有 log_level 选项（bpftool-prog.rst 与 prog.c：log_level 由程序内部设置）；改为“加载时打开内核日志，失败用 `bpftool prog tracelog` 读” |
| 10 | 七类探针（tracepoint/kprobe/uprobe/USDT/perf_event/XDP/tc/fentry） | 正确 | 内核程序类型与 bpftrace 探针文档 |
| 11 | 工具谱系 bpftrace/bcc/bpftool/perf | 正确 | 各工具定位（定性） |
| 12 | eBPF 3.18 入内核、kprobe 4.1 | 正确 | bpf(2) HISTORY：3.18；BPF_PROG_TYPE_KPROBE since 4.1 |
| 13 | map 六类（hash/array/per-CPU/LRU/ringbuf） | 正确 | 内核 BPF maps 文档 |
| 14 | `max_entries` 满时 `map_update_elem` 返回 `E2BIG` | 正确 | bpf(2) ERRORS：E2BIG “a map reached the max_entries limit” |
| 15 | `max_map_keys` 默认 4096、BPF 栈 512 字节 | 正确 | bpftrace language 文档（max_map_keys Default: 4096；stack limited to 512 bytes） |
| 16 | “探针 / 谓词 / 动作”三段式 | 正确 | bpftrace language 文档 |
| 17 | 内建量（pid/tid/comm/nsecs/args/argN/retval/kstack/ustack）与五个聚合 | 正确 | bpftrace language 文档 |
| 18 | 五个场景脚本（块设备/read 延迟/TCP 重传/OOM/调用栈） | 正确 | tracepoint `block:block_rq_issue`、`syscalls:sys_enter_read`、`tcp:tcp_retransmit_skb`、kprobe `out_of_memory`、`vfs_write` 均存在 |
| 19 | `delete(@start[tid])` | 已改正 | 官方文档写法是 `delete(@map, key)`；两处改为 `delete(@start, tid)` |
| 20 | futex 例子中的 `delete(@s[tid])` | 已改正 | 同上，改为 `delete(@s, tid)` |
| 21 | 开销三来源与降开销表 | 正确 | 定性：探针陷入/程序执行/回传 |
| 22 | 退出时打印 map、`kill -9` 看不到 | 正确 | bpftrace CLI：“When a program exits, all populated maps are printed” |
| 23 | bcc 七个工具名 | 正确 | bcc 工具集（execsnoop/opensnoop/biolatency/biosnoop/tcpretrans/runqlat/offcputime） |
| 24 | bpftool 四条命令（prog list/show、map dump、prog tracelog） | 正确 | bpftool prog/map 文档 |
| 25 | XDP/tc/socket filter 三层与返回码 | 正确 | 内核 XDP/tc 文档；`XDP_DROP/PASS/TX/REDIRECT`、`TC_ACT_OK/SHOT` |
| 26 | 边界四条（不能改内核数据/不替代业务日志/跨版本/容器权限） | 正确 | 定性 |
| 27 | `CAP_BPF`/`CAP_PERFMON` 自 5.8 | 正确 | capabilities(7) “since Linux 5.8” |
| 28 | 4.4 起非特权可加载受限 `SOCKET_FILTER` | 正确 | bpf(2) “From Linux 4.4 onwards … SOCKET_FILTER” |
| 29 | `unprivileged_bpf_disabled` 可关闭该路径 | 正确 | bpf(2) |
| 30 | 可复现步骤与 CLI（-l/-lv/--dry-run/-c） | 正确 | bpftrace CLI 文档（--dry-run 只解析/加载/挂载） |
| 31 | 坑表与自检项 | 正确 | 与上文结论一致 |
| 32 | 参考资料 6 条与 URL | 正确 | 六条 URL 均 200（bpf index/verifier、bpf(2)、capabilities(7)、bpftrace language/cli） |

## 五、无法核实并降级的断言

本轮没有需要降级的断言。第 24 条的默认值冲突（tcp(7) 与 ip-sysctl 不一致）用“两说并列 + 以本机值为准”处理，不是降级。

## 六、来源

四页共 20 个去重 URL，全部 200，失败 0/20：

- ST：TN0023、AN1897、VIPer31 DS13285
- TI：UCC28700 SLUSB41A、LM25180 SNVSB79B、TL431 SLVS543S、SLUP419
- TDK：E 25/13/7（B66317/B66208）
- man7：tcp(7)、listen(2)、ss(8)、bpf(2)、capabilities(7)
- 内核文档：ip-sysctl、bpf index、bpf verifier；内核源码：include/net/tcp.h（界面带 bot 校验，本步用 raw.githubusercontent 同文件核对常量）
- RFC 9293；bpftrace release_027 language/cli

## 七、本机检查（全部 exit 0）

- 只含 4 个 V 任务的临时 round（%TEMP%\v23\round-023-v.json，未入库）：`gate --strict` → 4 页，错误 0，告警 0。
- `sources` → 20 个 URL 全部 200。
- 六项固定检查：check_sidebar「sidebars.ts OK」；check_docid 736 文件 id 一致；check_jsx_safe 指定 4 页 0 处；check_links 全部有效；check_mdx_all 736 文件 0 问题；check_frontmatter 736 文件 0 问题。
- `@mdx-js/mdx` 3.1.1（remark-frontmatter/gfm/math/directive + rehype-katex）编译 4/4 OK。
- `git diff --check` 通过；正文无半角 ~、无 TODO/占位、无 `<URL>` 自动链接。

## 八、给复核/发布的事实

1. 只改 4 个 docs 文件 + 本报告 + round-023.json 的 verify 块；docs 仍 736 页，未新增/删除页面，未碰 sidebars.ts，未改 E1/E2/Q 页。
2. 文件行数（gate 口径）见 round-023.json 的 verify.per_page；均不低于改动前。
3. 本步不构建、不发布；构建页数基线由复核步骤以实际 build 为准（本分支 docs 736，E1/E2 合并后才到 739）。
4. 新增 1 条参考（TDK E 25/13/7），其余 19 条为原有来源，整轮复验 200。
