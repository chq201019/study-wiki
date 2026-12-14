# 第 24 轮校验线 V 报告 — `docs/hardware/emc-testing/01-precompliance.mdx`

只做查证，未改动 `docs/` 下任何文件、未改 `_ops/rounds/round-024.json`、未跑 build / git。
本页 434 行，是本轮数字密度最高的一页，核查重点为「每个数字能否指到原文的章节/表号」。

**取源方式**：`web_fetch` 对 `application/pdf` 直接报 unsupported content type，故 6 份 PDF 均用带浏览器 UA 的本机下载 + `pymupdf` 抽文本（代码页用 `pymupdf` 的 `page.number + 1`），关键项另渲染 PNG 目视复核。
ST 两份一次下载成功（AN1709 1 073 071 B、AN3353 175 309 B），无需重试。

## 资料来源图例（每条证据末尾的 `S#` 对应此处 URL）

| 键 | 文件 | URL |
| --- | --- | --- |
| S1 | TI SDAA168《Passing CISPR 32 Class-B Radiated Emissions…ISOW6441》，FEBRUARY 2026，13 页 | https://www.ti.com/lit/an/sdaa168/sdaa168.pdf |
| S2 | TI SLYY208《An Engineer's Guide to EMI in DC/DC Regulators》 | https://www.ti.com/lit/eb/slyy208/slyy208.pdf |
| S3 | TI SLAAET8A《EMC Improvement Guide for MSPM0》，REVISED DECEMBER 2025 | https://www.ti.com/lit/an/slaaet8/slaaet8.pdf |
| S4 | ST AN1709 Rev 5《EMC design guide for STM8, STM32 and legacy MCUs》，36 页 | https://www.st.com/resource/en/application_note/an1709-emc-design-guide-for-stm8-and-stm32-microcontrollers-stmicroelectronics.pdf |
| S5 | ST AN3353 Rev 1《IEC 61000-4-2 standard testing》，Doc ID 018527，9 页 | https://www.st.com/resource/en/application_note/an3353-iec-61000-4-2-standard-testing-stmicroelectronics.pdf |
| S6 | TI SLYY152《Demystifying surge protection》，December 2018，8 页 | https://www.ti.com/lit/wp/slyy152/slyy152.pdf |

---

## 汇总

| 项 | 数 |
| --- | --- |
| 核查断言总数 | 72 |
| 正确 | 66 |
| 已改正（应改成什么） | 6 |
| 无法核实（建议降级） | 0 |

分节条数：a 10 / b 5 / c 3 / d 9 / e 12 / f 3 / g 6 / h 7 / i 4 / j 8 / k 3 / 其他 2。
6 条「已改正」= 第 3、12、27、59、71、72 条。

6 条「已改正」中，**4 条是把章节号指错**（同页码内互相矛盾）、**1 条是换算方向反了**、**1 条是环境措辞漏掉最主要的一类**。数值本身**没有一处算错**：两个脚本的每一个输出都能逐位复现，两张限值表与 SLYY208 原表逐格一致。

### 本页最值得记的一条：第 60 行的「0.8 cm」注是对的

页面第 60 行写「TI SLYY208 第 4 章图 5（原文把单位印成 0.8 cm，按 CISPR 16-1-4 的台式布置应为 0.8 m）」。这是本轮唯一一个「页面在纠正原始资料」的地方，核查结论是**页面正确、TI 原文确实印错**：

> S2 p.25（§4 Radiated emissions，Figure 5 上方正文）："As Figure 5 depicts, a radiated EMI test procedure involves placing the equipment under test (EUT) and support equipment on a nonconductive turntable **0.8 cm** above the reference ground plane in a semi-anechoic chamber or open area test site, as defined in CISPR 16-1."

已按 `pymupdf` 的 `search_for('0.8 cm')` 定位到 Rect(160.3, 338.5)–(189.6, 350.3) 并渲染 PNG 目视确认是 **0.8 cm** 而非抽取伪影。全文再无第二处 `0.8`，不存在「PDF 里其实是 0.8 m」的情况 → **第 60 行沿用，不要改**。

（一处小出入：原文写的是 "as defined in CISPR 16-1"（母标准），页面注写「按 CISPR 16-1-4」。CISPR 16-1-4 才是场地与布置的分册，指得更准，属可保留的改进。）

---

## 一、必查清单 a：表 2.2「每个参数为什么是那个值」9 行（第 50–60 行）

| # | 行号 | claim 摘要 | 结论 | 证据原文 / 表号 + URL |
| --- | --- | --- | --- | --- |
| 1 | 52 | 30 MHz～1 GHz 用 10 m；1～6 GHz 用 3 m | 正确 | S1 p.3 §2：「The EUT is placed **10 meters and 3 meters** away from the receiving antenna for **30MHz-1GHz and 1GHz-6GHz** range, respectively.」S1 §2 即页面所指「第 2 章」。S2 Table 2 亦以 3 m/10 m 双列给出 |
| 2 | 53 | 3 m 限值 = 10 m 限值 + 10.5 dB（数值） | 正确 | S2 p.24 Table 2 注：「The limits are specified in CISPR 22 at 10 m and extrapolated here for 3 m by adding **10.5 dB**.」；同页正文「requires adjusting the limit amplitudes by approximately 10.5 dB」 |
| 3 | 53 | 依据写作「TI SLYY208 **第 1 章**、Table 2」 | **已改正** | Table 2 在 p.24，属 **§4 Radiated emissions**（S2 目录 p.2：「4. Radiated emissions 22 / Radiated EMI in industrial and multimedia equipment 23」）。第 1 章是「Standards requirements and measurement techniques」p.6，其 Table 1 是缩略语表（S2 p.5）。同页 Table 4 在页面第 84 行已正确写作「第 4 章」，页内自相矛盾 |
| 4 | 54 | 30 MHz～1 GHz 扫 1～4 m；1～6 GHz 扫 1～2 m | 正确 | S1 p.3 §2：「adjusted in height between **1m-4m for 30MHz-1GHz** scan and **1m-2m for 1GHz-6GHz** scan」。（备注：S2 p.25 对 1 GHz 以上喇叭另持一说「A height scan is not required, as the antenna is more directional…」，两源口径不同；页面引 S1 且标注正确，不算错） |
| 5 | 55 | 转台 0～360 度 | 正确 | S1 p.3 §2：「the EUT on a turntable is rotated from **0 to 360 degrees** to find the maximum field-strength readings」 |
| 6 | 56 | 水平与垂直都测 | 正确 | S1 p.3 §2：「configured for **both horizontal as well as vertical** polarizations」 |
| 7 | 57 | 1 GHz 以下 120 kHz；以上 1 MHz | 正确 | S2 p.24 §4：「assume a CISPR quasi-peak (QP) detector function and a resolution bandwidth (RBW) of **120 kHz** for frequencies below 1 GHz. Tables 3 and 4 present limits for frequencies above 1 GHz … with a receiver RBW of **1 MHz**」；p.25「The RBW of the EMI receiver is set at 120 kHz during the test」 |
| 8 | 58 | 先峰值预扫再准峰值判定；1 GHz 以上用峰值与平均值 | 正确 | S2 p.25 §4：「A **PK detector pre-scan** … This is followed by a **QP detector check** of relevant trouble spots」；p.24「Tables 3 and 4 present limits … using **peak (PK) and average (AVG)** detectors」 |
| 9 | 59 | bilog 覆盖 30 MHz～1 GHz；喇叭覆盖 1 GHz 以上 | 正确 | S2 p.25 §4：「a combined biconical and log-periodic antenna, or **bilog**）detects emissions **from 30 MHz to 1 GHz**」；喇叭用于 1 GHz 以上见同页「horn antenna for scans above 1 GHz」 |
| 10 | 60 | 台面 0.8 m；原文印成 0.8 cm | 正确 | S2 p.25 §4 图 5 正文逐字为「**0.8 cm** above the reference ground plane」（已渲染 PNG 目视复核）。页面注准确，**是 TI 印错、页面纠对**，详见上文专节 |

## 二、必查清单 b：CISPR 32 Class A/B 准峰值四列（第 68–75、251 行）

| # | 行号 | claim 摘要 | 结论 | 证据原文 / 表号 + URL |
| --- | --- | --- | --- | --- |
| 11 | 70–73 | 四列 40.0 / 30.0 / 50.5 / 40.5 与 47.0 / 37.0 / 57.5 / 47.5 | 正确 | S2 p.24 **Table 2**「Radiated emissions field strength QP limits per 47 CFR 15.109(g)/CISPR 22/32, 30 MHz to 1 GHz」逐格一致：30-230 → 3m A 50.5 / B 40.5，10m A 40 / B 30；230-1000 → 3m A 57.5 / B 47.5，10m A 47 / B 37。**四列八格全中** |
| 12 | 75 | 数据取自「SLYY208 **第 1 章** Table 2」 | **已改正** | 同 #3：Table 2 在 p.24 §4。且 S2 p.24 **Table 1** 是 FCC 15.109 表，频段切法为 30-88 / 88-216 / 216-960、数值 49.6/40/39.1/29.5 等，与页面完全不同——页面用的是 30-230 / 230-1000 的 CISPR 切法，确实取自 Table 2，只是章节号错 |
| 13 | 53、86、321、330 | `20log10(10/3)=10.46` 与「10.5 dB」并用 | 正确 | 口径一致：S2 p.24 写明机理是「inverse linear distance (1/d) proportionality factor of **20 dB/decade**」，并取整为「approximately 10.5 dB」。本机复算 `20*log10(10/3)=10.4576`；30 + 10.4576 = 40.4576，格式化到 5.1f 即 **40.5**，与 Table 2 的 40.5 同源。10.46 是精确值、10.5 是原文取整值，页面两处都用得自洽 |
| 14 | 251 | 「3 m 的 40.5 与 10 m 的 30 是同一个限值的两种写法」 | 正确 | 30 + 10.4576 = 40.46 ≈ 40.5，S2 Table 2 同格互证 |
| 15 | 68 | Class B 面向居住环境、Class A 面向非居住环境（工业、商业） | 正确 | S1 p.3 §2：「**Class B** requirements are intended to offer adequate protection to broadcast services within the **residential** environment… **Class A** requirements are for all **non-Class B** equipment」。括注「工业、商业」由 S2 p.24 佐证：「Class A limits for **commercial or industrial** use」。两源合起来支持该句，无夸大 |

## 三、必查清单 c：1 GHz 以上八个限值（第 77–84 行）

| # | 行号 | claim 摘要 | 结论 | 证据原文 / 表号 + URL |
| --- | --- | --- | --- | --- |
| 16 | 79–82 | 1～3 GHz：A 平均 56 / 峰值 76，B 平均 50 / 峰值 70；3～6 GHz：60/80、54/74 | 正确 | S2 p.24 **Table 4**「Radiated emissions field strength limits at 3 m per 47 CFR 15.109(g), CISPR 22/32, 1 GHz to 6 GHz」逐格一致：`1-3 → 56 / 76 / 50 / 70`，`3-6 → 60 / 80 / 54 / 74`。**八个数全中** |
| 17 | 82 | 频率分段为 1～3 / 3～6 GHz | 正确 | 同上，Table 4 的 Frequency range 列即 `1-3`、`3-6`（不是 1–2 / 2–6 之类） |
| 18 | 84 | 数据取自「TI SLYY208 第 4 章 Table 4」 | 正确 | Table 4 在 p.24 §4，本章节号对（也反证第 75 行的「第 1 章」是笔误）。附带：同页 **Table 3** 才是 FCC 15.109 的 >1 GHz 表（频段写作 `0.96-40`，明显是 0.96–40 GHz 的排印错乱），页面避开了它，选表正确 |

## 四、必查清单 d：LISN（第 108–137 行）

| # | 行号 | claim 摘要 | 结论 | 证据原文 / 表号 + URL |
| --- | --- | --- | --- | --- |
| 19 | 115 | 标准 50 µH LISN 由 CISPR 16-1-2 与 ANSI C63.4 规定 | 正确 | S2 p.8 §1「Measuring conducted EMI」：「Figure 3 shows a functional equivalent circuit … of a standard **50-µH** LISN defined by **CISPR 16-1-2** [14] or … **ANSI C63.4** [15] standards.」 |
| 20 | 115 | 感值对应约 50 m 配电线路的等效电感 | 正确 | S2 p.8：「a value that tallies with the inductance of a power-distribution wiring system running for **approximately 50 m** in a telecommunications installation.」（页面略去「电信设施内」这一限定，不影响结论） |
| 21 | 115 | 车载 CISPR 25 用 5 µH，对应汽车线束 | 正确 | S2 p.8：「In contrast, **CISPR 25 specifies a 5-μH LISN** to correspond with the approximate inductance of an **automotive wiring harness**.」 |
| 22 | 115 | 测量端口内部是 0.1 µF 耦合电容、1 kΩ 放电电阻、50 Ω 端接 | 正确 | S2 p.8：「the noise signal is available from a high-pass filter network (as shown in Figure 3) with a **0.1-µF coupling capacitor** and **1-kΩ discharge resistor** that parallels with a **50-Ω termination** at the measurement port.」三项逐字命中 |
| 23 | 108–113 | LISN 做四件事（稳定阻抗 / 隔离 / 安全接口 / 分测 L 与 N） | 正确 | S2 p.8 项目符号恰好四条：「A stable and calibrated source impedance… Isolation of the EUT and measuring equipment… A safe and suitable connection… Separate measurement of total noise levels in both lines」，与页面四条一一对应 |
| 24 | 121 | 频段 150 kHz～30 MHz | 正确 | S2 p.6：「over the applicable frequency range of **150 kHz to 30 MHz**」；p.8 Figure 4 标题「…over the regulated frequency range from 150 kHz to 30 MHz」 |
| 25 | 122 | 带宽 9 kHz | 正确 | S2 p.62：「CISPR 25 … impose RBW settings of **9 kHz and 120 kHz** for measurements in the frequency bands of **150 kHz to 30 MHz** and 30 MHz to 1 GHz」；p.10「the EMI receiver's resolution bandwidth adjusts from 9 kHz to 120 kHz」 |
| 26 | 124 | 端接 50 Ω | 正确 | 同 #22，S2 p.8「50-Ω termination at the measurement port」 |
| 27 | 137 | CM/DM 分离器见「TI SLYY208 **第 1 章图 5**」 | **已改正** | SLYY208 图号**按章重新编号**，第 1 章的 Figure 5 是 p.9「General overview of CISPR 25 conducted EMI test setup」。真正的分离器图在 **§2 第 15 页 Figure 5**：「Figure 5 presents passive and active realizations of a DM and CM separator circuit」，图题「Figure 5. Passive (a) and active (b) circuit realizations for DM and CM noise separation」（S2 p.15）。该节标题即「2. Noise propagation and filtering / DM and CM noise separation」p.15 |

## 五、必查清单 e：ESD 八个参数（第 157–171 行）

| # | 行号 | claim 摘要 | 结论 | 证据原文 / 表号 + URL |
| --- | --- | --- | --- | --- |
| 28 | 157 | 接触放电优先，不能接触才用空气放电；空气放电重复性差、受湿度与接近速度影响 | 正确 | S5 p.2 **§1**：「According to the standard, **contact discharge is the preferred test method**. **Air discharge shall be used when contact discharge cannot be applied**. Contact discharge is more dedicated to conductive surfaces and air discharge to insulating surfaces. In case of air discharge, the current level and rise time are **less reproducible** and more related to environmental conditions (**humidity, speed of the tip approach** etc.).」逐句对应 |
| 29 | 161 | 放电网络电容 150 pF | 正确 | S4 p.5 **图 3**「Simplified diagram of the ESD generator」图中 `Cs = 150 pF` |
| 30 | 162 | 放电电阻 330 Ω | 正确 | S4 p.5 **图 3** 注 1：「Rch = 50 MΩ, **Rd = 330 Ω**」 |
| 31 | 163 | 充电电阻 50 MΩ | 正确 | S4 p.5 **图 3** 注 1：「**Rch = 50 MΩ**, Rd = 330 Ω」 |
| 32 | 164 | 电流上升时间 0.7～1.0 ns | 正确 | S4 p.5 **图 2**「Typical ESD current waveform in contact-mode discharge (EN 61000-4-2)」标注「**tr = 0.7 to 1.0 ns**」 |
| 33 | 165 | 波形参考点 30 ns 与 60 ns | 正确 | S4 p.5 **图 2** 横轴标「**30ns**」「**60ns**」并标 I(30ns)、I(60ns)、90%、10% |
| 34 | 166 | 最高等级 接触 8 kV、空气 15 kV（level 4） | 正确 | S5 p.2 §1：「the specified levels are most of the time the **maximum standard levels**. That is to say **8 kV for contact discharge and 15 kV for air discharge (level 4 of the standard)**.」所谓「最高」指标准定义的最高档 level 4，页面表述无误（S4 Table 4 另设 level 5「>8 kV」，是 ST 内部扩展档、非标准档，页面的「最高等级」不与之冲突） |
| 35 | 167 | 水平耦合板 1.6 m × 0.8 m | 正确 | S5 p.4 **图 2** 标注「Horizontal coupling plane (**1.6 m x 0.8 m**)」；p.3 图 1 亦有同一尺寸（该处为 IEC 原文的嵌入字体，字符移位为 `P s  P`，按 -3 Caesar 可还原，且图 2 是干净文本） |
| 36 | 168 | 泄放电阻 2 × 470 kΩ | 正确 | S5 p.4 **§2.2**「STMicroelectronics test bench」：「through the bleeder resistors (**2 x 470 kΩ**), links the horizontal coupling plane to the PCB ground plane.」 |
| 37 | 169 | 每个极性至少 10 次 | 正确 | S5 p.6 **§3**（Air discharge）「This action is repeated **ten times minimum, in positive and negative polarities**」；**§4**（Contact discharge）「**ten discharges minimum** are applied in positive and negative polarities」。页面写「第 3、4 节」，两节都对 |
| 38 | 171 | IEC 61000-4-2 接触等级按 2/4/6/8 kV 分档 | 正确 | S4 p.7 **Table 4**「ST ESD severity levels」的「ESD (IEC 61000-4-2) equipment standard (kV)」列：level 1→**2**、2→**4**、3→**6**、4→**8**、5→>8 |
| 39 | 171 | 行为类别 A 无异常 / B 异常自恢复 / C 需人为干预 / D 不能恢复 | 正确 | S4 p.7 **Table 5**「ST behavior classes」：A「No failure detected」、B「Failure detected but self-recovery after disturbance」、C「Needs an external user action to recover normal functionality」、D「Normal functionality cannot be recovered」逐格一致 |

## 六、必查清单 f：EFT（第 175–184 行）

| # | 行号 | claim 摘要 | 结论 | 证据原文 / 表号 + URL |
| --- | --- | --- | --- | --- |
| 40 | 175、179–182 | 单脉冲 5/50 ns、重复频率 5 kHz、每 15 ms 一串、间隔 300 ms、一串 75 个、持续至少 1 分钟 | 正确 | S4 p.6 **图 4** 标「Burst length **15 ms**」「Burst period **300 ms**」「**5 ns**」「**50 ns**」「Repetition frequency: **5 kHz**」「Bursts repeat for at least **1 minute**」；正文「The generator produces bursts of spikes that last 15 ms every 300 ms (**75 spikes**)」。**六个参数全中**，页面把「75」标为「正文」也准确（图 4 只画波形，75 在正文） |
| 41 | 183 | 等级 0.5/1/2/4 kV | 正确 | S4 p.7 **Table 4** 的「FTB (IEC 61000-4-4) equipment standard (kV)」列：level 1→**0.5**、2→**1**、3→**2**、4→**4**、5→>4 |
| 42 | 184 | DUT 与导线离参考地 10 cm | 正确 | S4 p.6 **图 5** 下方说明：「The supply wires are **10 cm** from the ground plane. The DUT is on the insulator **10 cm** from the ground plane.」页面标「图 5 说明」准确 |

## 七、必查清单 g：浪涌（第 190–197 行）

| # | 行号 | claim 摘要 | 结论 | 证据原文 / 表号 + URL |
| --- | --- | --- | --- | --- |
| 43 | 190 | 开路 1.2/50 µs 电压波、短路 8/20 µs 电流波、内阻 2 Ω | 正确 | S6 p.5 **Table 1**「Waveform characteristics」：Open circuit voltage → Rise time **1.2μs** / Half length **50μs**；Short-circuit current → **8μs** / **20μs** / 幅度 VPEAK/2Ω。正文「an effective output impedance of **2Ω**」 |
| 44 | 190 | 电压等级一般 500 V 到 4 kV | 正确 | S6 p.5：「This value generally goes from **500V up to 4kV**.」 |
| 45 | 194 | 低压电源线：耦合 0 Ω、总阻抗 2 Ω | 正确 | S6 p.5 **Table 2**「IEC 61000-4-5 coupling networks」首行 Application「Low-voltage power-supply network」→ RSOURCE **2Ω** / RCOUPLE **0Ω** / RTOTAL **2Ω** |
| 46 | 195 | 电源对地：10 Ω、总 12 Ω | 正确 | 同上第二行「Power-supply network to ground」→ 2Ω / **10Ω** / **12Ω** |
| 47 | 196 | 通信线：40 Ω、总 42 Ω | 正确 | 同上第三行「Communication lines」→ 2Ω / **40Ω** / **42Ω** |
| 48 | 197 | 「很小的传感器」500 Ω、总 502 Ω | 正确 | 同上第四行 Application 原文即「**Very small sensors**」→ 2Ω / **500Ω** / **502Ω**。页面译作「很小的传感器」与原文一致；S6 p.5 正文另称「a **500Ω** coupling resistor for surge tests on **very small sensors**」，Table 3 简写「**Small sensors**」。**表格位置 0/10/40/500 四行全中** |

## 八、必查清单 h：抗扰五项（第 147–153、205 行）

| # | 行号 | claim 摘要 | 结论 | 证据原文 / 表号 + URL |
| --- | --- | --- | --- | --- |
| 49 | 147 | ESD（4-2）接触 2/4/6/8 kV、空气最高 15 kV | 正确 | S3 p.4 **Table 2-1**「EMS (Immunity) Testing Standards Overview」ESD 行：「Contact discharge (approximately **2kV-8kV**); air discharge (approximately **2kV-15kV**)」 |
| 50 | 148 | EFT（4-4）0.5/1/2/4 kV、电容耦合网络 / 耦合夹 | 正确 | 同上 EFT 行：「Approximately 50ns pulse bursts (**0.5kV to 4kV**, 5kHz repetition). Coupled to power or signal lines by **capacitive clamp**」 |
| 51 | 149 | 浪涌（4-5）0.5～4 kV、CDN 或气体放电管、线对线/线对地 | 正确 | 同上 Surge 行：「line-to-line or line-to-ground, **0.5kV to 4kV**… Coupled via **CDN or gas discharge tube**」 |
| 52 | 150 | 辐射抗扰（4-3）3～30 V/m、80 MHz～6 GHz、天线在 3 m 处照射 | 正确 | 同上 Radiated RF 行：「RF signals (**80MHz–6GHz**) with a uniform field area (**3V/m–30V/m**). Radiated by antenna at **3m** distances.」三个数字全中 |
| 53 | 151 | 传导抗扰（4-6）150 kHz～80 MHz、CDN 或电流钳 | 正确 | 同上 Conducted RF 行：「RF signals (**150kHz–80MHz**)… Injected via **CDN or current clamp**」 |
| 54 | 205 | 传导抗扰用 1 kHz 正弦 80% 幅度调制 | 正确 | 同上 Conducted RF 行：「with modulation (**80% AM at 1kHz**)」。页面标「同表」指 Table 2-1，正确 |
| 55 | 153 | 等级、频段与耦合方式取自「SLAAET8A 的 Table 2-1 与 Table 2-2」 | 正确 | S3 页脚即「SLAAET8A – APRIL 2025 – REVISED DECEMBER 2025」；Table 2-1 在 p.4，覆盖 4-2/4-4/4-5/4-3/4-6 五项，与页面五行同序 |

## 九、必查清单 i：CISPR 25 距离与 IEC 61000-6-3/6-4 环境（第 215–218 行）

| # | 行号 | claim 摘要 | 结论 | 证据原文 / 表号 + URL |
| --- | --- | --- | --- | --- |
| 56 | 218 | CISPR 25 在暗室里用 1 m/3 m/10 m 天线距离 | 正确 | S3 p.4 **Table 2-2**「EMI (Electromagnetic Interference) Testing Standards Overview」CISPR 25 行：「Conducted in an anechoic chamber with antennas at **1m/3m/10m** distances.」三个距离全中 |
| 57 | 218 | UNECE R10 是欧洲的整车型式批准法规（SLYY208 第 1 章） | 正确 | S2 p.7 §1：「United Nations Economic Commission for Europe **regulation No. 10** …, having replaced the EU's Automotive EMC Directive 2004/104/EC in November 2014, requires manufacturers to gain **type approval** for all vehicles, electronic subassemblies…」。p.7 属第 1 章，章节号对 |
| 58 | 217 | 工业环境 → IEC 61000-6-4 | 正确 | S2 p.6：「IEC 61000-6-3 and **IEC 61000-6-4** generic EMC standards apply to light industrial and **industrial** environments, respectively」；参考文献 [9]（S2 p.66）标题「Part 6-4: … Emission standard for **industrial environments**」 |
| 59 | 216 | 轻工业环境 → IEC 61000-6-3 | **已改正** | 6-3 的实际范围远不止轻工业。S2 p.66 参考文献 [8] 的正式标题：「Part 6-3: Generic standards – Emission standard for **residential, commercial and light-industrial environments**」。S2 p.6 正文的「light industrial」是二次文献的简写，页面照抄后把最主要、最严的「居住」类漏掉了——读这一行的人会以为住宅产品不适用 6-3，恰是反的。建议改成「居住、商业与轻工业环境 → IEC 61000-6-3」 |

## 十、必查清单 j：两个 Python 脚本的算术（第 352–388 行）

本机按页面原文逐字复跑（只读取脚本内容，未改文件），stdout 逐字符比对：

| # | 行号 | claim 摘要 | 结论 | 证据 / 复算 |
| --- | --- | --- | --- | --- |
| 60 | 352 | `10m -> 3m conversion: 10.46 dB` | 正确 | 复跑输出 `10.46 dB`。`20*log10(10/3)=10.4575749…` |
| 61 | 353 | 96.0 MHz / 45.8 → 限值 40.5、余量 −5.3、need 11.3 | 正确 | 复跑逐字一致。精确值：limit 40.4576、margin −5.3424 → `-5.3`；need 11.3424 → `11.3` |
| 62 | 354 | 144.0 MHz / 43.2 → 40.5、−2.7、8.7 | 正确 | margin −2.7424 → `-2.7`；need 8.7424 → `8.7` |
| 63 | 355 | 192.0 MHz / 41.0 → 40.5、−0.5、6.5 | 正确 | margin −0.5424 → `-0.5`；need 6.5424 → `6.5` |
| 64 | 356 | 480.0 MHz / 40.2 → 47.5、+7.3、0.0 | 正确 | margin +7.2576 → `+7.3`；`max(0, 6−7.2576)=0.0`，四行余量与 need 全中 |
| 65 | 384 | 0.5 MHz：L 62.0 / N 54.0 → CM 58.9、DM 51.6 | 正确 | 复跑一致。精确 CM 58.8902、DM 51.5698 |
| 66 | 385 | 1.0 MHz：L 58.5 / N 47.0 → CM 54.5、DM 49.8 | 正确 | 复跑一致。精确 CM 54.5286、DM 49.7925 |
| 67 | 388 | 共模高 7.3 dB；1 MHz 处只差 4.7 dB | 正确 | 58.8902 − 51.5698 = **7.3204** → 7.3；54.5286 − 49.7925 = **4.7361** → 4.7。两处读数描述均与脚本输出自洽 |

## 十一、必查清单 k：「6 dB 余量」的措辞（第 256、265、396–397、401 行）

| # | 行号 | claim 摘要 | 结论 | 证据 / 判断 |
| --- | --- | --- | --- | --- |
| 68 | 401 | 「6 dB 是工程上常用的目标值，**不是标准要求**」 | 正确 | 页面自己就把口径说清了，这句是全书最重要的一句免责。与 S2/S1/S3 全文一致：三份资料里没有任何一处把 6 dB 余量写成标准强制项（S2 p.24 只给限值，未给余量要求） |
| 69 | 256、265 | 「余量小于 6 dB 要当『可能不过』处理」 | 正确 | 出现在「报告怎么读」的表现与读法里，是工程建议而非判据；且第 401 行已在同页明确其非标准性，不构成把工程经验冒充标准 |
| 70 | 396、297 | 验证表「关键频点大于 6 dB」、计划 `emission_margin_db: 6` | 正确 | 属本节自设的内部通过准则（§十「验证」是自查流程，`pass_criteria` 是自定计划字段），不是对外宣称的标准限值；第 401 行已声明 |

## 十二、其他独立断言

| # | 行号 | claim 摘要 | 结论 | 证据原文 / 表号 + URL |
| --- | --- | --- | --- | --- |
| 71 | 90 | 「TI SDAA168 **第 3 章**明确把长电缆列为辐射的主要来源」 | **已改正** | 长电缆这句在 **§5「Radiated Emissions Testing Guidelines」p.7**：「The primary reason for radiations is the formation of antennae on the board. **Long cables** used to power up the system or probes used to measure any parameter **can act like antennae** and cause a higher emission reading.」§3（p.4）讲的是 CM/DM 电流环与「a large return loop … a major contributor」，**通篇未提 long cable**。章节号应改 5 |
| 72 | 408 | 「忘记把 **3 m 读数加 10.5 dB** 再比」 | **已改正** | **方向反了**。3 m 读数比 10 m 读数高约 10.5 dB，换算到 10 m 应**减**。本机验算（3 m 读数 45.8）：减 10.46 → 35.34，对 10 m 限值 30 余量 −5.34，与 3 m 口径的 −5.30 一致；按页面「加 10.5」→ 56.30，余量 −26.30，**错 21 dB**。S2 p.24 的原始方向是「limit … extrapolated for **3 m by adding** 10.5 dB」，加的是**限值**不是读数——页面把这句的宾语弄反了 |

---

## 必须改的具体位置（行号 + 原文 → 建议改法）

6 条，按严重程度排序。前 2 条是硬错，建议本轮必改；其余 4 条是引用/措辞错，同批改掉。

| # | 行号 | 原文（摘） | 建议改法 | 理由 |
| --- | --- | --- | --- | --- |
| 1 | **408** | `忘记把 3 m 读数加 10.5 dB 再比` | `忘记把 3 m 读数减 10.5 dB 再比（或把 10 m 限值加 10.5 dB）` | 换算方向反了。误差达 21 dB（45.8 → 应为 35.3，页面写法得 56.3）。这是全页唯一会让读者算出错误结论的错误 |
| 2 | **53** | `TI SLYY208 第 1 章、Table 2` | `TI SLYY208 第 4 章、Table 2` | Table 2 在 p.24 §4「Radiated emissions」；第 1 章 p.6 是标准综述，其 Table 1 是缩略语表。与本页第 84 行「第 4 章 Table 4」自相矛盾 |
| 3 | **75** | `数据取自 TI SLYY208 第 1 章 Table 2（该表引 CISPR 22/32…）` | `数据取自 TI SLYY208 第 4 章 Table 2（该表引 CISPR 22/32…）` | 同上。注意别改成 Table 1：Table 1 是 FCC 15.109、频段 30-88/88-216/216-960、数值完全不同 |
| 4 | **137** | `（TI SLYY208 第 1 章图 5）` | `（TI SLYY208 第 2 章图 5）` | 图号按章重编：第 1 章 Fig 5 是 p.9 的 CISPR 25 传导布置图；CM/DM 分离器是 §2 p.15 的 Figure 5。页面第 60 行引「第 4 章图 5」是对的，说明作者知道图号分章，此处是笔误 |
| 5 | **216** | 表格首列：`轻工业环境` / 同行 `IEC 61000-6-3` | `居住、商业与轻工业环境` | IEC 61000-6-3 的正式范围是 residential, commercial and light-industrial（S2 p.66 参考文献 [8] 标题）。写成「轻工业」会让人误判住宅产品不适用，而居住类恰是限值最严的一类 |
| 6 | **90** | `（TI SDAA168 第 3 章明确把长电缆列为辐射的主要来源）` | `（TI SDAA168 第 5 章明确把长电缆列为辐射的主要来源）` | 长电缆那句在 §5 p.7「Radiated Emissions Testing Guidelines」；§3 p.4 讲 CM/DM 电流环，未提长电缆 |

### 不必改、但可留意（不计入必须改）

- **第 52 行** `3 m 测到的值要按 10.5 dB 外推才能与 10 m 限值比`：没写方向。建议顺手写成「减 10.5 dB」，与第 408 行的修订保持同一口径，避免读者两处读出相反结论。
- **第 60 行** `按 CISPR 16-1-4 的台式布置应为 0.8 m`：原文写的是「as defined in CISPR 16-1」（母标准）。改成 16-1-4 更准，可保留。
- **第 54 行** `1～6 GHz 扫 1～2 m`：S1 p.3 §2 明确如此，引用无误；但 S2 p.25 对 1 GHz 以上喇叭另说「A height scan is not required」。两源口径不同，现页面只引 S1、标注正确，不需要改，知道有分歧即可。
- **第 166 行** `最高等级 … （level 4）`：指标准定义的最高档，正确；S4 Table 4 另有 ST 内部 level 5（>8 kV），若想更严密可加「（标准最高档）」。
- **第 10 行** `辐射在 96 MHz 超 5 dB … 变成 94 MHz 超 3 dB`：开篇叙事示例，非事实断言，不核。
