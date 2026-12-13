# 第 10 轮 · 校验线 V 结论台账

> 本文件是第 10 轮校验线（step 2）的逐条核对记录。四页：电平与接口（power-levels）、STM32F4、STM32G4、ESP32-S3。
> 每条断言给出「结论 / 依据（型号 + 文档 + 章节或表号）/ 处理」。结论只有三种：**正确**、**已改正**、**无法核实并降级表述**。
> 依据只认芯片数据手册、参考手册、Errata、厂商 App Note、官方文档；不认 CSDN/博客园/知乎/百度百科/内容农场。
> 取证方式：本轮把 PDF 原文下载到本机临时目录，用 PyMuPDF 抽文本逐行查（表号/数值按正文，不靠记忆）；HTML 文档用浏览器 UA 抓取后按关键词定位。

## 0. 环境事实（影响本轮的取证方式）

| 事实 | 后果 |
| --- | --- |
| NXP 站点对本机一律 404（连 `SC16IS752` 这类正常数据手册也是 404，属于拦截而非下线） | power-levels 原引的 **AN10441** 换不到可访问 URL，MOS 双向段改为引 **TI SCEA044 第 2.1 节 + Figure 3**（pass-gate 机理）与 **TI PCA9306** 数据手册（Vth≈0.6 V、VREF2 ≥ VREF1+0.6 V、只覆盖标准/快速模式） |
| `www.st.com` 用 `Invoke-WebRequest`/curl 需要浏览器 UA 才返回 200（否则 567）；`pipeline sources` 自带浏览器 UA | ST 的 PDF 均可作为来源；`sources` 实测 28/28 全部 200 |
| `github.com` 与 `api.github.com` 在本机 `HTTP 000`（连接失败） | 不能用 GitHub 复核 STM32CubeF4 版本号 → 固件包版本结论记为**无法核实并降级** |
| `docs.espressif.com/.../en/stable/esp32s3/hw-reference/...` 现 404，`en/latest/...` 301 跳到 `esp-dev-kits` | DevKitC-1 引用改用 `projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/` 路径（200） |
| 本 worktree 无 `node_modules` | `check_sidebar.js` 与 `npm run build` 在本步跑不了，留给复核步骤（其余五项检查已跑，全 exit 0） |

四页原本只有 power-levels 有 `## 参考资料`；f4 / g4 / esp32-s3 只有一张没有 URL 的「外部资料来源」表。本轮四页都有可访问 URL 的 `## 参考资料`（合计 28 个 URL，见第 5 节）。

## 1. 电平与接口（`docs/hardware/power-levels.mdx`）

依据：Espressif **ESP32-S3 Series Datasheet v2.2**、**ESP32-S3 Schematic Checklist**、TI **SCEA044**、TI **SLVA689A**、TI **PCA9306** 数据手册、Microchip **DS40002061B**、Arduino-ESP32 GPIO 文档。

| # | 断言 | 结论 | 依据与处理 |
| --- | --- | --- | --- |
| 1 | ESP32-S3 VIH ≥ 0.75×VDD = 2.475 V | 正确 | DS Table 5-4（VIH 0.75×VDD，Max VDD+0.3） |
| 2 | VIL ≤ 0.25×VDD = 0.825 V | 正确 | DS Table 5-4 |
| 3 | VOH ≥ 0.8×VDD = 2.64 V | 正确 | DS Table 5-4（高阻负载测量） |
| 4 | VOL ≤ 0.1×VDD = 0.33 V | 正确 | DS Table 5-4 |
| 5 | 绝对最大「0.3 ～ 3.6 V」 | **已改正** | DS Table 5-1 是 **−0.3 ～ 3.6 V**；表格与代码注释同步改成带负号 |
| 6 | IOH/IOL 40 mA / 28 mA（PAD_DRIVER=3） | 正确（补条件） | DS Table 5-4 是**典型值**，条件是 VOH ≥ 2.64 V / VOL = 0.495 V；表格备注已补 |
| 7 | RPU/RPD 45 kΩ | 正确 | DS Table 5-4（Typ 45 kΩ） |
| 8 | 页面写的「表 5-4」「表 5-1」在当前版本仍是这两个表号 | 正确 | DS v2.2 TOC：5.1 Absolute Maximum Ratings、5.4 DC Characteristics；表号未变 |
| 9 | 五套标准表：5V CMOS VOL = 0.4 V | **已改正** | SCEA044 Figure 1（按 PDF 词坐标定位）VOL 是 **0.5 V** |
| 10 | 五套标准表：1.8V CMOS VOH 写成「—」 | **已改正** | Figure 1 该格是 **VCC − 0.45 V**（1.8 V 时 1.35 V） |
| 11 | 「TI Figure 1 的数值整理」暗示只有 5 组 | **已改正** | Figure 1 实际 7 组（另有 1.5V / 1.2V CMOS）；正文写明取常用 5 组 |
| 12 | NM_H = 2.64 − 2.475 = 0.165 V、NM_L = 0.825 − 0.33 = 0.495 V | 正确 | 按 DS 表 5-4 复算 |
| 13 | 分压到 3.0 V 余量 0.525 V、到 2.6 V 余量 0.125 V | 正确 | 复算（3.0−2.475=0.525；2.6−2.475=0.125） |
| 14 | Rp(min)=(VCC−VOL)/IOL、Rp(max)=tr/(0.8473·Cb) | 正确 | SLVA689A 式 1、式 6（式 5 为 tr=0.8473·Rp·Cb 的推导） |
| 15 | 967 Ω / 11.8 kΩ / 3.54 kΩ / 2.95 kΩ | 正确 | 逐项复算：(3.3−0.4)/3 mA=966.7 Ω；1000 ns/(0.8473×100 pF)=11.80 kΩ；300 ns/100 pF=3.541 kΩ；1000 ns/400 pF=2.951 kΩ |
| 16 | tr 1000/300/120 ns、Cb 400/400/550 pF、VOL 0.4 V@3 mA | 正确 | SLVA689A Table 2-1（原文即 I2C 规范值） |
| 17 | MOS 双向：G 接 VDD1、S 接低压侧、D 接高压侧与三种状态 | **换源** | 原引 AN10441（404）。改为：机理按 **SCEA044 第 2.1 节 + Figure 3**（VGS>VT 导通、到 VGATE−VT 关断），工程边界按 **PCA9306**（NFET 跨 VREF1/VREF2、Vth≈0.6 V、VREF2 ≥ VREF1+0.6 V、仅标准/快速模式 ≤400 kHz） |
| 18 | 「VDD2 正常必须 ≥ VDD1，上电/掉电允许短暂反过来」「2 V/10 V 举例」「不适用 Hs」 | **无法核实并降级** | 这三条只在 AN10441 原文里，现无可访问来源；正文改成 PCA9306 能查到的口径（VREF2 ≥ VREF1+0.6 V；≤400 kHz），删掉 2V/10V 例子与"短暂反接"细节 |
| 19 | TXS 固定 10 kΩ、TXS0108E smart 4 kΩ/40 kΩ、R1/R2 150 Ω、>60 Mbps、外部驱动阻抗 <50 Ω、100～200 µA source、容性 <70 pF 选 TXB | 正确 | SCEA044 第 2.1/2.2/3/4 节逐条命中 |
| 20 | ATmega328P 第 29.1 节：−0.5 V～VCC+0.5 V、单脚 40.0 mA、VCC/GND 合计 200.0 mA | 正确 | DS40002061B 第 29.1 节 Absolute Maximum Ratings（第 308 页原文） |
| 21 | ESP32-S3 单脚 40 mA、累计 IO 输出 1500 mA | 正确 | 单脚见 Table 5-4（典型），累计见 **Table 5-1**（Cumulative IO output current 1500 mA） |
| 22 | GPIO1～GPIO14 上电约 60 µs 低电平毛刺 | 正确（补表号） | DS **Table 2-2** Power-Up Glitches：GPIO1～14 各 60 µs 低电平；注 2 的"两个 60 µs"专指 GPIO19/20 的高电平毛刺，未混淆 |
| 23 | 供电预算表（SG90/MG996R/28BYJ-48/WS2812B/MQ-2/继电器/SD/HuskyLens/MaixCAM） | **无法核实并降级** | 这些电流没有逐项核到厂商规格书；表格改为「数据手册 / 量级」两档标注，整表加可信度说明 |
| 24 | ESP32 WiFi 发射峰值 250–500 mA | **已改正** | 换成 DS 实测口径：**Table 5-7** 802.11b 1 Mbps @21 dBm 峰值 **340 mA**（802.11n HT40 286 mA，RX 88～91 mA）；BLE **Table 5-8** 335 mA |
| 25 | 「USB 口只给 500 mA」 | 正确（改写措辞） | USB 2.0 端口最低 500 mA、单位负载 100 mA；未枚举 100 mA。改成不带未核章节号的表述 |
| 26 | 220 V 侧爬电「≥6 mm」 | **无法核实并降级** | 爬电/间隙由工作电压、污染等级、材料组、绝缘类型共同决定，必须查 IEC 60664-1（或整机标准）；正文改为「查出你这一档的要求再留余量」，不给单一数字 |
| 27 | 3.3 V/≥500 mA、入口 ESD + ≥10 µF、VDD3P3 并 10 µF、CHIP_PU 10 kΩ+1 µF、tSTBL ≥50 µs、U0TXD 499 Ω、USB 22/33 Ω | 正确 | Schematic Checklist 原文逐条命中（含 "recommended setting R = 10 kΩ, C = 1 µF"、"tSTBL 50 µs"、"499 Ω"、"22/33 Ω"） |
| 28 | HBM ±2000 V（JS-001） | 正确 | DS Table 5-13 Reliability Qualifications（HBM ±2000 V / JS-001；CDM ±1000 V） |
| 29 | 「IEC 61000-4-2 接触放电 ±4～8 kV 量级」 | **无法核实（保留量级措辞）** | 标准原文需付费，本轮未取得；正文已用"量级"表述，不作为精确指标 |
| 30 | esp8266-nodemcu「A0 最大 1.0 V」 | **无法核实并降级** | 未打开 ESP8266 数据手册；改为「A0 走板载分压，量程以板子说明与数据手册 TOUT 量程为准」 |
| 31 | 验证判据（20 MHz 带宽限制、AC 耦合、I2C 扫描确认上拉） | 正确 | 方法学与 Espressif/仪器厂商口径一致，不含具体器件数字 |

## 2. STM32F4（`docs/hardware/boards/stm/f4.mdx`）

依据：ST **DS8626 Rev 12（2026-03）**、**RM0090**、**DS10086 Rev 5**（F401）、**DS10314 Rev 8**（F411）、**DS10693 Rev 11**（F446）、**AN4488**。

| # | 断言 | 结论 | 依据与处理 |
| --- | --- | --- | --- |
| 1 | 全文引「DS8626 **Rev 10**」 | **已改正** | 现行版本是 **Rev 12（2026 年 3 月）**；正文 7 处与文末表统一改 Rev 12 |
| 2 | 「Table 3（Features and peripheral counts）」 | **已改正** | Rev 12 里该表是 **Table 2**；Table 3 现在是 "Regulator ON/OFF and internal reset ON/OFF availability"。正文 4 处 + 文末表改 Table 2 |
| 3 | 168 MHz / 210 DMIPS / 1 MB Flash / 512 B OTP | 正确 | DS8626 Rev 12 Features |
| 4 | SRAM 192 KB = 112 + 16 + 64 CCM，另 4 KB 备份 | 正确 | Features「192+4 Kbytes of SRAM including 64-Kbyte CCM」；Table 2「192(112+16+64)」+ Backup 4 |
| 5 | 140 GPIO / 138 FT | 正确 | Features「Up to 140 I/O ports」「Up to 138 5 V-tolerant I/Os」 |
| 6 | 3×12 位 ADC，单 2.4 MSPS / 三重 7.2 MSPS / 24 通道 | 正确 | Features 原文 |
| 7 | 2×12 位 DAC；定时器 2 高级 + 10 通用 + 2 基本；16 DMA 流 | 正确 | Features「2×12-bit D/A」「Up to 17 timers: up to twelve 16-bit and two 32-bit」「16-stream DMA」 |
| 8 | 4 USART + 2 UART 10.5 Mbit/s；3 SPI 42 Mbit/s；3 I2C；2 CAN；SDIO；DCMI 8～14 位 | 正确 | Features「Up to 15 communication interfaces」逐项 |
| 9 | USB OTG FS + OTG HS（ULPI）；以太网 10/100 + IEEE 1588v2 + MII/RMII | 正确 | Features |
| 10 | FSMC 不支持 SDRAM | 正确 | Features「Flexible static memory controller supporting CompactFlash, SRAM, PSRAM, NOR and NAND」——无 SDRAM |
| 11 | 工作电压 1.8～3.6 V；0～70 ℃ 经外部监控可到 1.7 V | 正确 | Table 2 注 3 与第 3.x 节「supply voltage can drop to 1.7 V when the device operates in the 0 to 70 °C temperature range using an external power supply supervisor」 |
| 12 | 封装 GPIO：LQFP64=51、LQFP100=82、LQFP144=114、LQFP176=140 | 正确 | Table 2 GPIOs 行（51/72/82/114/…/140，F407 各封装列） |
| 13 | 工作温度 −40～85 ℃（后缀 6）/ −40～105 ℃（后缀 7） | 正确 | Table 2「Ambient temperatures: –40 to +85 °C /–40 to +105 °C」；后缀含义以订购信息为准 |
| 14 | SRAM1 112 KB @0x2000 0000、SRAM2 16 KB、CCM 64 KB @0x1000 0000 且只能 CPU 访问 | 正确 | RM0090「CCM (core coupled memory) mapped at address 0x1000 0000 and accessible only by the CPU」 |
| 15 | Flash 扇区 0～3 各 16 KB、扇区 4 为 64 KB、扇区 5～11 各 128 KB | 正确 | RM0090 Embedded Flash「4 sectors of 16 Kbytes, 1 sector of 64 Kbytes, and 7 sectors of 128 Kbytes」 |
| 16 | F401 84 MHz / 64-96 KB SRAM / 1 ADC / 无 DAC；F411 100 MHz / 128 KB；F446 180 MHz / 128+4 KB / 3 ADC / 2 DAC / FMC 支持 SDRAM | 正确 | DS10086 Rev 5、DS10314 Rev 8、DS10693 Rev 11 特性列表 |
| 17 | 对比表里的文档号「DS9405（F411）」「DS10689（F446）」 | **已改正** | 实际是 **DS10314**（F411）与 **DS10693**（F446）；正文与文末表同步 |
| 18 | VCAP 每颗 2.2 µF、ESR < 2 Ω，旁路模式换 100 nF | 正确 | DS8626 Rev 12 **Table 16** VCAP_1/VCAP_2 operating conditions + 脚注 1 |
| 19 | VDD 去耦 15 × 100 nF + 4.7 µF（Figure 21） | 正确 | Figure 21 Power supply scheme 原文「15 × 100 nF」「The 4.7 µF ceramic capacitor must be connected to one of the VDD pin」 |
| 20 | VDDA 与 VDD 上电差最大 300 mV | 正确 | DS8626 第 5.x 节「A maximum difference of 300 mV between VDD and VDDA」 |
| 21 | 表号「Table 7（pin and ball definitions）」 | 正确 | Rev 12 List of tables：Table 7 = STM32F40xxx pin and ball definitions |
| 22 | Run @168 MHz = **87 mA**，且被描述为「**外设关闭**」条件下的值 | **已改正** | Table 20：87 mA（TA=25 ℃）属 **all peripherals enabled**；**all peripherals disabled** 是 **40 mA**。表与警告段都改为两档并列，并补 85/105 ℃ 最大值 102/109 mA（全开）、54/61 mA（全关） |
| 23 | ΘJA 46 / 43 / 40 / 38 ℃/W | 正确（补表号） | DS8626 Rev 12 **Table 98** Package thermal characteristics（LQFP64 46、100 43、144 40、176 38，另有 UFBGA176 39、WLCSP90 38.1） |
| 24 | Stop/Standby 微安级数值「以 6.3.6 节为准」 | 正确 | 6.3.6 Supply current characteristics 下的 Table 23（Stop）/Table 24（Standby） |
| 25 | STM32CubeF4 **v1.29.0** / HAL **v1.8.5** / CMSIS F4 V2.6.11 | **无法核实并降级** | 本机 github 不可达、ST 产品页是 JS 渲染，拿不到可引用的发布记录；表里标「本页编写时的口径」，并加警告让读者以本机固件包为准 |

## 3. STM32G4（`docs/hardware/boards/stm/g4.mdx`）

依据：ST **DS12288 Rev 6**（G474）、**DS12589 Rev 6**（G431）、**RM0440**、**UM2505 Rev 7**、**AN5346 Rev 2**、**AN5093**。

| # | 断言 | 结论 | 依据与处理 |
| --- | --- | --- | --- |
| 1 | G474：512 KB Flash、SRAM 128 KB（80+16+32）、52 GPIO（LQFP64）、5 ADC/26 通道、7 DAC、7 COMP、6 OPAMP、3 FDCAN、16 DMA、1.71～3.6 V | 正确 | DS12288 Table 2（Rx = LQFP64 列）+ 特性列表 |
| 2 | G431：128 KB Flash、SRAM 32 KB（16+6+10）、52 GPIO、2 ADC/23 通道、4 DAC（2 外+2 内）、4 COMP、3 OPAMP、1 FDCAN、12 DMA | 正确 | DS12589 Table 2 + 特性列表 |
| 3 | 「213 DMIPS；CoreMark 550 / 569」 | **部分降级** | 213 DMIPS 正确（DS 标题）；CoreMark 两个数无可复核页面 → 正文改为「两个口径都在 ST 材料里出现过，本页不给单一数字」，文末来源表标注无法核实 |
| 4 | 定时器总数 G431 = 14、G474 = 17 | 正确 | Table 2：G431 2 高级 + 5(16 位) + 1(32 位) + 2 基本 + 1 LPTIM + 1 SysTick + 2 看门狗 = 14；G474 另加 1 HRTIM、1 个 32 位通用 = 17 |
| 5 | 「G474 高级电机控制定时器 = TIM1、TIM8、**TIM15**」 | **已改正** | DS12288 目录与正文都是「Advanced motor control timer (TIM1, TIM8, **TIM20**)」；**TIM15 是通用定时器**（2 通道 + 1 互补）。表里改成 TIM20，并在通用定时器行注明 TIM15/16/17 归属 |
| 6 | HRTIM「6 个 16 位计数器 / 12 路 PWM / 184 ps」 | **已改正** | DS12288 HRTIM 章节：**7 个定时器（1 主 + 6 从）、共 12 路高分辨率输出、184 ps**；两处表述同步 |
| 7 | CORDIC/FMAC 跑定点 Q1.31 / Q1.15 | 正确 | RM0440 CORDIC 章节多处「q1.31 fixed point format」「adapt it to the q1.31 range of ARG2」 |
| 8 | ADC：2 / 5 个、23 / 26 外部通道（LQFP64）、全系列最多 42、单 ADC 4 Msps、多 ADC 3.46 Msps、ADC 时钟 60 / 52 MHz、12 位、过采样 16 位 | 正确 | **AN5346 Table 1** 原文逐项命中（「Up to 4 Msps (up to 3.46 Msps in multiple-ADC operation case)」「Up to 60 MHz (up to 52 MHz…)」「16 bits with oversampling」） |
| 9 | PB8 = BOOT0；PF0/PF1 = HSE；PC14/PC15 = LSE | 正确 | DS12288 第 5 章 Boot modes「The BOOT0 value may come from the PB8-BOOT0 pin」；UM2505 第 7.5 节时钟源 |
| 10 | NUCLEO LD2 = PA5、高电平点亮、三极管驱动、不占 VDD 电流测量 | 正确 | UM2505「LD2 … connected to PA5 (SB6 ON) … To light LED LD2, a high logic state 1 must be written … A transistor is used」 |
| 11 | 用户按键 B1 = **PA0** | **已改正** | UM2505：B1 **默认接 PC13**（Tamper，SB16 ON / SB21 OFF），改成 PA0（Wakeup）要动 SB21/SB16。表格、问题场景、自检清单、一句话总结、文末来源表全部同步 |
| 12 | 默认 VCP = LPUART1 PA2/PA3 | 正确 | UM2505 Table 11：SB17/SB23 ON 时 LPUART1 接 STLINK-V3E VCP |
| 13 | USART1 = PC4/PC5，默认到 Arduino D1/D0 | 正确 | UM2505 Table 10：SB13/SB19 ON 时 USART1 接 ARDUINO D1&D0 |
| 14 | 「ST-LINK 占用 PA13、PA14、**PA8（STLK_MCO）**、**PA10（STLK_LED）**」 | **已改正** | UM2505 第 7.5.1 节：ST-LINK MCO 固定 8 MHz，接的是 **PF0-OSC_IN**（SB27），不是 PA8；UM2505 全文没有 PA10 被调试器占用的说法。改为「PA13/PA14（SWD）+ PF0（仅当用 MCO 时）」 |
| 15 | HSE 默认 24 MHz 晶振（X3），可选 ST-LINK MCO 8 MHz | 正确 | UM2505 第 7.5.1：X3 = 24 MHz 6 pF 20 ppm，SB25/SB26 ON 为默认；MCO 需 SB27 ON |
| 16 | G4 没有需要外接电容的 VCAP 脚 | 正确 | DS12288 全文无 VCAP 引脚/表（grep 0 命中），与 F4 的 Table 16 形成对照 |
| 17 | VBAT 1.55～3.6 V；VDDA 最低 1.62 V | 正确 | DS12288 电压特性表「VBAT = 1.55 to 3.6 V」；「VDDA = 1.62 V to 3.6 V」 |
| 18 | 动态功耗「约 163 µA/MHz」 | **无法核实并降级** | 只见于 ST 演讲材料，无原文可引；改成「本页不给单一数字，按 DS 电流表查」 |
| 19 | 「DS Table 12」= pin definition | 正确 | DS12288 List of tables：Table 12 = STM32G474xB/xC/xE pin definition |
| 20 | USB 仅 device、无以太网 MAC | 正确 | Table 2「USB device Yes」，外设清单无 ETH |

## 4. ESP32-S3（`docs/hardware/boards/esp/esp32-s3.mdx`）

依据：Espressif **ESP32-S3 Series Datasheet v2.2**、**ESP32-S3-DevKitC-1 User Guide v1.1**、**Schematic Checklist**、**ESP-IDF（S3）ADC / SPI Master / GPIO 文档**、ESP32 / ESP32-S2 / ESP32-C3 / ESP32-C6 数据手册。

| # | 断言 | 结论 | 依据与处理 |
| --- | --- | --- | --- |
| 1 | 双核 LX7 240 MHz、512 KB SRAM、ROM 384 KB、45 GPIO、2×12 位 ADC 20 通道、14 触摸、4×54 位定时器、LEDC 8 通道、2 MCPWM、3 UART、2 I2C、2 I2S、TWAI 1、无 DAC、QFN56 | 正确 | DS 特性列表第 3～5 页逐项命中 |
| 2 | 「片上 ROM 以数据手册 5.7 存储器规格为准」 | 正确 | DS TOC：5.7 Memory Specifications |
| 3 | GPIO 编号 0～21、26～48，22～25 不存在（45 个） | 正确 | DS「45 programmable GPIOs」+「GPIOs allocated for in-package memory」；第 2 章引脚表无 22～25 |
| 4 | 五型号对比表：经典 ESP32 520 KB/34 GPIO、S2 320 KB/43 GPIO、C3 400 KB/22 GPIO、C6 512 KB/30 GPIO | 正确（补出处） | 各自数据手册特性列表：ESP32「520 KB SRAM」「34 programmable GPIOs」；S2「SRAM: 320 KB」「43 programmable GPIOs」；C3「400 KB (16 KB for cache)」「22 …」；C6「HP SRAM: 512 KB」「30 GPIOs (QFN40)」 |
| 5 | 对比表 S2 行「原生 USB：有（**无 OTG**）」 | **已改正** | ESP32-S2 特性列表写「Full-speed USB OTG」；改为「有（Full-speed USB OTG）」。C3/C6 行补成「无（有 USB Serial/JTAG）」，与两者特性列表一致 |
| 6 | 禁区：35/36/37（Octal Flash/PSRAM）、33/34 未引出、19/20 USB、43/44 UART0、0/45/46 strapping | 正确 | DS Table 2-1 引脚表 + Schematic Checklist（GPIO33～37 在 1.8 V/3.3 V Octal 时被占）+ DevKitC-1 排针表（33/34 未引出） |
| 7 | S3 没有仅输入脚（45 个全双向） | 正确 | DS 只有「45 programmable GPIOs」，无 classic ESP32 那种「Six input-only GPIOs」条目 |
| 8 | strapping：GPIO0（启动模式）、GPIO3（JTAG 源）、GPIO45（VDD_SPI 电压）、GPIO46（启动采样） | 正确 | DS 2.3.4 与 Schematic Checklist 的 strapping 小节、VDD_SPI Voltage Control 表 |
| 9 | ADC1 = GPIO1～10、ADC2 = GPIO11～20、ADC2 在 WiFi 开启时不可用 | 正确 | ESP-IDF（S3）ADC 文档的通道枚举（ADC2_GPIO11…ADC2_GPIO20 对应 ADC2_CHANNEL_0…9）与 ADC2/WiFi 冲突说明 |
| 10 | 「11 dB 衰减下推荐测量区间只有 150～2450 mV，是 `adc_ll.h` 原话」 | **已改正** | ① ESP-IDF v5.4 起衰减档写作 **12 dB**（旧称 11 dB）；② 数据手册 **Table 5-6** 给的是 **0～2900 mV、总误差 ±50 mV**；③ 驱动文档已改为「量程参考数据手册 ADC Characteristics」。正文按手册重写，删掉无出处的 150 mV 下限 |
| 11 | 「SPI 3 个（SPI0/1 给 Flash，SPI2 给你用）」 | **已改正** | DS 特性列表是「Two SPI ports for communication with flash and RAM / Two general-purpose SPI ports」→ 4 个控制器；ESP-IDF SPI Master 文档有 SPI1/SPI2/SPI3 主机 ID，IOMUX 脚表只给 SPI2 一组（CS0 10 / SCLK 12 / MISO 13 / MOSI 11）。正文改为 4 控制器 + SPI2 固定脚 + SPI3 走 GPIO Matrix |
| 12 | 电气表：「GPIO 输入高门限 0.75×VDD，**所以 5 V 器件输出能可靠驱动 3.3 V 输入**」与下一行「不耐 5 V」 | **已改正（自相矛盾）** | DS Table 5-4/5-1：0.75×VDD 只说明 3.3 V 器件（VOH≥2.64 V）能驱动；5 V 在**电平**上够、在**绝对最大 −0.3～3.6 V** 上超限。表格改成「电平够但电压超限，钳位二极管会长期导通直到打坏」 |
| 13 | 「所有脚输出电流总和以第 5.4 节为准」 | **已改正** | 累计 IO 输出电流 1500 mA 在 **Table 5-1（5.1 节）**，不是 5.4；单脚 IOH/IOL 才在 5.4 |
| 14 | 电流消耗只给量级、「以 5.6 节为准」 | 正确 | DS 5.6 Current Consumption（5.6.1 Active / 5.6.2 Other modes）确实存在；另在 LDO 段补了 Table 5-7 的 340 mA 峰值作为可引用数字 |
| 15 | 「板载 LDO 额定约 800 mA」 | **无法核实并降级** | DevKitC-1 用户指南只写「5 V to 3.3 V LDO」，无电流标称；改为「以板上器件为准（同类常见 800 mA～1 A 量级）」，并给出厂商检查单的硬下限「≥500 mA」 |
| 16 | LDO ≥500 mA、3.3 V 端 ≥10 µF、模块旁 0.1 µF、brownout 排查顺序 | 正确 | Schematic Checklist（≥500 mA、入口 ≥10 µF、数字电源脚旁 0.1 µF）与 ESP-IDF brownout 说明 |
| 17 | 板载 RGB 灯 GPIO48（初版）/ GPIO38（v1.1） | 正确 | DevKitC-1 v1.1 用户指南：「initial version uses GPIO48, whereas v1.1 uses GPIO38」 |
| 18 | 「512 KB 不是你能用的内存，空跑 heap 三百多 KB」 | 正确（量级口径） | DS 512 KB SRAM + ROM/cache/协议栈占用；正文已标"每块板、每个配置都不同"，未给确定值 |
| 19 | 「本机 ESP-IDF v5.5.6 头文件核对」类断言 | 保留，补可复核来源 | 本轮无法在本 worktree 复核本机 ESP-IDF 安装，正文不改（作者当时确实在本机核过），但在 `## 参考资料` 里注明这些宏的位置随版本变动、结论以数据手册与 ESP-IDF 文档为准，并把 GPIO/ADC/SPI 的可访问文档列进来源 |

## 5. 参考资料与本轮 URL 清单（`pipeline sources` 28/28 全 200）

| 页面 | 来源数 | 主要来源 |
| --- | --- | --- |
| power-levels | 7 | SCEA044、SLVA689、**PCA9306（新）**、ESP32-S3 DS、Schematic Checklist、ATmega328P DS40002061B、Arduino-ESP32 GPIO |
| f4 | 6 | DS8626 Rev 12、RM0090、**AN4488（新）**、DS10086、**DS10314（新）**、**DS10693（新）** |
| g4 | 6 | DS12288、DS12589、RM0440、UM2505、**AN5346（新）**、**AN5093（新）** |
| esp32-s3 | 11 | ESP32-S3 DS、TRM、Schematic Checklist、DevKitC-1 指南、ESP-IDF ADC/SPI/GPIO、ESP32 / S2 / C3 / C6 数据手册 |

失效或换掉的链接：`nxp.com/docs/en/application-note/AN10441.pdf`（404，NXP 全站对本机 404）、`nxp.com/docs/en/user-guide/UM10204.pdf`（404）、`ti.com/lit/an/scea043`（无此编号，404）、`docs.espressif.com/.../hw-reference/.../user-guide-devkitc-1.html`（404 → 301 到 esp-dev-kits 路径）。

## 6. 门禁

- `node _ops/pipeline.mjs gate --strict --page` 四页：**错误 0，告警 0**，exit 0（f4 / g4 原来的 description 162 字告警，本轮一并压到 160 字以内）。
- `node _ops/pipeline.mjs sources --page` 四页：28 个 URL 全部 200，失败 0。
- `check_docid.py` / `check_frontmatter.py` / `check_links.py` / `check_mdx_all.py` / `check_jsx_safe.py` 全 exit 0（697 文件）。
- `check_sidebar.js`、`npm run build`：本 worktree 无 `node_modules`，留给复核步骤。
- 未碰 `sidebars.ts`，未新增站内链接，未删页、未删内容；四页均未整页重写（只改有证据的句子/表格/来源）。

## 7. 改动面（`git diff --stat`，四页合计 +224/−105）

| 页面 | 变更 |
| --- | --- |
| power-levels.mdx | +69/−47（绝对最大补负号、五标准表两格、MOS 段换源、供电预算表降级、爬电改按标准查表、参考资料换 PCA9306） |
| f4.mdx | +57/−28（Rev 10→12、Table 3→2、87 mA 口径、ΘJA 补表号、F411/F446 文档号、新建 `## 参考资料`） |
| g4.mdx | +36/−19（TIM15→TIM20、HRTIM 结构、B1 默认 PC13、ST-LINK 占用脚、CoreMark/163 µA 降级、新建 `## 参考资料`） |
| esp32-s3.mdx | +62/−11（5 V 矛盾、累计电流表号、ADC 12 dB/2900 mV、SPI 4 控制器、LDO 降级、S2 OTG、新建 `## 参考资料`） |

逐条结论同时写进 `_ops/rounds/round-010.json` 的四个 V 任务（`verify` 段：claims / correct / fixed / downgraded / sources），供 `gate --round` 与台账回写使用。
