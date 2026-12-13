# 第 12 轮校验线 V 记录

- 分支：`kettu/session-c92b70-verify-4`
- 页面：`docs/hardware/boards/mcu/stc8051.mdx`、`docs/hardware/boards/stm/h7.mdx`、`docs/hardware/boards/esp/esp32-c6.mdx`、`docs/hardware/measurement/01-oscilloscope.mdx`
- 原始资料：以下每条结论都对应到「型号 + 文档 + 章节/表号」，URL 汇总在文末。
- 结论口径：**正确**（原文可核对，不改）、**已改正**（有证据的错误，已改正文）、**无法核实**（降级表述或删掉无出处数字）。

## 汇总

| 页面 | 断言数 | 正确 | 已改正 | 无法核实并降级 | 行数（frontmatter 后非空） |
| --- | --- | --- | --- | --- | --- |
| STC8051 | 30 | 21 | 5 | 4 | 518 |
| STM32H7 | 40 | 35 | 4 | 1 | 690 |
| ESP32-C6 | 38 | 31 | 5 | 2 | 725 |
| 示波器 | 25 | 21 | 2 | 2 | 299 |

本轮逐条核对 **133 条断言**，其中正确 108、已改正 16、无法核实并降级 9。找到的实质错误/不实表述共 13 处，其中 6 处会直接影响读者判断：

1. **STC89C52RC 工作频率**写成 0～40 MHz、48 MHz 只是“实际可达”。手册 1.1 Features 原文是 `0-48MHz@12T, or 0-24MHz@6T`。
2. **STC89C52RC 的 GPIO 数**在第九节写成“32 个用户口”。手册附录 C 选型表按封装标 **35（PDIP-40）/ 39（44 脚）**。
3. **P0 开漏“既拉不高也拉不低”**不成立：开漏能拉低，只是输出不了确定的高电平。
4. **H7 的 LQFP144 GPIO 数**写成 140。DS12110 Rev 11 Table 2 的 GPIO 列是 82/114/131/140/168，LQFP144 对应 **114**；140 属 176/208 脚封装。
5. **H7 引用的用户手册编号错了**：页面把 MB1364 的 UM 写成 **UM2409**，实际 UM2409 是 STKNX 评估板手册；NUCLEO-H743ZI2/MB1364 是 **UM2407**。
6. **H7 的 DS12110 版本与表号过期**：页面按 Rev 10 写，当前 ST 提供的是 **Rev 11**；VCAP 表从 Table 25/124 变成 **Table 114**，Run 电流表从 Table 129 变成 **Table 20**。
7. **ESP32-C6 的头号“坑”是错的**：页面反复说“LP 核摸不到 HP 的 512 KB SRAM、LP CPU 不可访问 HP SRAM”。TRM v1.2 **3.7.1 节明确写 LP CPU 可以访问 LP SRAM 和 HP SRAM**，只是访问 HP SRAM 延迟高。真正要小心的是深睡眠时 HP SRAM 可能不保持。
8. **C6 的 SPI 数量**写成 2。DS 4.2.1.2 列出 **SPI0、SPI1（给 Flash）和 SPI2（通用）共 3 个**。
9. **C6 的 LP UART FIFO** 写成 16 字节。TRM 27.2/27.4.2 是 **32×8 bit**；HP UART 是 128×8。
10. **C6 的电源脚名写错**：`VDD3P3 / VDD2 / VDD2A` 不是 C6 的引脚名，实际是 **VDDA1/VDDA2/VDDA3P3、VDDPST1、VDDPST2、VDD_SPI**；LP IO 由 **VDDPST1** 供电（原写成 VDDDPST1）。
11. **C6 的 GPIO27 说法不完整**：GPIO27 与 VDD_SPI 引脚复用，片内 Flash 由 VDD_SPI 供电时只能当电源脚；只有 Flash 改外部供电才可配置成 GPIO。
12. **示波器页把“3～5 倍带宽”归给 R&S**，但 R&S 那篇 buyer guide 没有这条；已改成工程经验，不再冒充厂商规范。Yokogawa 701946 的“补偿范围 10～25 pF / CAT II 300 Vrms”在规格书里查不到，已删掉，改为规格书实有的 10 MΩ±1%、9.5 pF、400 Vrms、500 MHz。
13. **示波器页的 50 Ω 功率算错**：3.3 V 加在 50 Ω 上电流 66 mA 正确，但功率是 3.3²/50 = **218 mW**，原文写 109 mW（相当于按 U/2 算）；已改。

## STC8051（STC89C52RC）

主要依据：STC《STC89C51RC/RD+ 系列单片机器件手册》（英文版）1.1 Features、1.3 Pin Configurations、1.4 Pin Descriptions、3.2 数据存储器、第 6 章中断、9.2 EEPROM、附录 C 选型表；STC《STC8G 系列单片机器件手册》第 1 章；Microchip AT89C52 数据手册（引脚/定时器/串口对照）。

| # | 断言 | 结论 | 证据与处理 |
| --- | --- | --- | --- |
| 1 | 增强型 8051、8 位、6T/12T 可配置 | 正确 | 1.1 Features：`Enhanced 80C51 CPU, 6T or 12T per machine cycle` |
| 2 | 工作电压 5.5～3.3 V | 正确 | 1.1 Features：`5.5V~3.3V (STC89C series)` |
| 3 | 工作频率 0～40 MHz、48 MHz“实际可达” | **已改正** | 1.1 Features：`0-48MHz@12T, or 0-24MHz@6T`；改为 0～48 MHz@12T / 0～24 MHz@6T |
| 4 | 8 KB Flash | 正确 | 附录 C 选型表 STC89C52RC 列 8K；3.2 节 Program Memory 图 8K |
| 5 | 512 B SRAM（低 128 + 高 128 + 256 XRAM） | 正确 | 3.2.1 片内 256 B（含 128 B SFR 空间）+ 3.2.2 Auxiliary RAM 256 B |
| 6 | 4 KB EEPROM | 正确 | 附录 C 选型表 EEPROM 列 4K；9.2 EEPROM 选型表 |
| 7 | 3 个 16 位定时器 T0/T1/T2，T2 可在 P1.0 输出时钟 | 正确 | 1.1 Features：`Three 16-bit timer/counter, Timer 2 ... clock output on P1.0` |
| 8 | 8 个中断向量、4 级优先级 | 正确 | 1.1 Features：`8 vector-address, 4 level priority interrupt capability`；第 6 章 |
| 9 | 4 路外部中断（INT0/INT1/INT2/INT3） | 正确 | 附录 C 选型表“external interrupts which can wake power down”= 4；1.4 节 INT2/P4.3、INT3/P4.2 |
| 10 | 1 个增强型全双工 UART | 正确 | 1.1 Features：`One enhanced UART ...` |
| 11 | 15 位 WDT + 8 位预分频 | 正确 | 2.2.3：`8-bit pre-scaler timer and an 15-bit timer` |
| 12 | 无 ADC、无硬件 PWM、无硬件 I2C/SPI | 正确 | 附录 C 选型表 ADC/D/A 列 N、PCA/PWM 列 N；1.1 Features 外设清单无 I2C/SPI |
| 13 | I/O 35（PDIP-40）/ 39（44 脚） | 正确（第九节另有一处错，见 #14） | 附录 C 选型表表头 `40-pin (35 I/O ports)`、`44-pin (39 I/O ports)`；1.1 节 `Maximum 39 programmable I/O ports` |
| 14 | 第九节“GPIO 有 32 个用户口” | **已改正** | 与 #13 冲突；改为 35/39，并注明常用 P0～P3 共 32 个 |
| 15 | 封装 PDIP-40、LQFP-44、PLCC-44、PQFP-44 | 正确 | 1.1 Features：`package type: PQFP-44, LQFP-44, PDIP-40, PLCC-44` |
| 16 | 工作温度 -40～+85（工业）/ 0～+75（商业） | 正确 | 1.1 Features：`-40 ~ +85oC (industrial) / 0~75oC (commercial)` |
| 17 | P0 开漏、内部无上拉 | 正确 | 第 4 章 Configurable I/O Ports；1.4 节 P0 说明 |
| 18 | “P0 不加上拉时既拉不高也拉不低” | **已改正** | 开漏可以拉低，只是不能输出确定高电平；改为“只能拉低，输出不了确定的高电平” |
| 19 | P1/P2/P3 准双向口、弱上拉 | 正确 | 第 4 章 Quasi-bidirectional I/O；1.1 节 P1/P2/P3 描述 |
| 20 | EA 内部上拉；外部拉低改为从片外取指 | 正确 | 1.4 节 Pin Descriptions：`An internal pull-up resistance has been embedded in this pin` |
| 21 | 复位 10 µF + 10 K、晶振 12～25 MHz 配 47 pF | **无法核实并降级** | 手册没有给这三个元件值；改为“板卡典型值，以 STC 最小系统原理图为准” |
| 22 | STC8G 同频约快 12 倍（11.2～13.2 倍） | 正确 | STC8G 手册第 1 章：`12 倍 ... 11.2~13.2` |
| 23 | 111 条指令 147 时钟 vs 1944 时钟，原文归给 STC8H | **已改正** | STC8G 手册第 1 章原文是 STC8G 147 / 8051 1944；改为 STC8G，并注明 STC8H 以对应手册为准 |
| 24 | STC8H/STC8G 内部 IRC 4～45 MHz | **已改正** | STC8G 手册：`IRC 4M~33M`；改为 STC8G 4～33 MHz，STC8H 上限以对应手册为准 |
| 25 | STC8G SRAM 128 DATA + 128 IDATA + 1 KB XRAM | 正确 | STC8G 手册第 1 章选型表：`128 RAMDATA / 128 RAMIDATA / 1024 RAM XDATA` |
| 26 | STC8G 1.9～5.5 V 宽电压 | 正确 | STC8G 手册第 1 章：`1.9V~5.5V` |
| 27 | STC8H/STC8G 12 位 ADC、最快约 800 ksps | **无法核实并降级** | STC8G 手册确认 12 位 ADC，但本机可下载的手册文本未给出 800 ksps；删掉该数字，改为“采样速度以对应系列手册为准” |
| 28 | Keil C51 v9.61 | **无法核实并降级** | 未能在 Keil 官网核实该版本号；改为“版本以 Keil 官网评估版页面为准” |
| 29 | STC-ISP v6.97 系列 | **无法核实并降级** | STC 官网下载页版本随发布变化；改为“v6.9x，以官网最新发布为准” |
| 30 | 9600 bps @11.0592 MHz，TH1=0xFD，无取整误差 | 正确 | 公式复算：11059200/(12×32×(256−253)) = 9600；12 MHz 时 256−TH1≈3.255，取 3 得 10416.7 bps，误差约 +8.5% |

## STM32H7（NUCLEO-H743ZI2）

主要依据：ST DS12110 **Rev 11**、ST RM0433 Rev 9、ST UM2407（MB1364）Rev 6、ST DS12556 Rev 8、ST H743/753 产品页。

| # | 断言 | 结论 | 证据与处理 |
| --- | --- | --- | --- |
| 1 | 480 MHz Cortex-M7、双精度 FPU、DSP、MPU | 正确 | DS12110 Rev 11 第 2 章 Description；Table 2 |
| 2 | 16 KB I-cache + 16 KB D-cache | 正确 | DS12110 Rev 11 特性列表；Table 2 |
| 3 | 1027 DMIPS / 2.14 DMIPS/MHz | 正确 | DS12110 Rev 11 特性列表；产品页同口径 |
| 4 | 2424 CoreMark @480 MHz，从 Flash 执行、Cache 零等待 | 正确 | ST H743/753 产品页原文：`480 MHz ... 2424 CoreMark /1027 DMIPS executing from Flash memory, with 0-wait states` |
| 5 | 2 MB 双 bank Flash，每 bank 8×128 KB | 正确 | DS12110 Table 2（2×1 Mbyte）；Table 15 Flash organization |
| 6 | 约 1 MB RAM = 192 KB TCM + 864 KB 用户 SRAM + 4 KB 备份 | 正确 | DS12110 第 2 章；Table 2（ITCM 64 + DTCM 128 + AXI 512 + SRAM1 128 + SRAM2 128 + SRAM3 32 + SRAM4 64 + 备份 4） |
| 7 | GPIO 最多 168（240 脚） | 正确 | DS12110 Table 2 GPIO 列 168 |
| 8 | LQFP144 为 140 个 GPIO | **已改正** | Table 2 GPIO 列 82/114/131/140/168；LQFP144 对应 114，140 属 176/208 脚封装；两处同步 |
| 9 | 3 个 16 位 ADC、3.6 MSPS、36 通道 | 正确 | DS12110 特性列表：`3× ADCs with 16-bit max. resolution (up to 36 channels, up to 3.6 MSPS)` |
| 10 | 2 路 12 位 DAC、1 MHz | 正确 | DS12110 特性列表：`2× 12-bit D/A converters (1 MHz)` |
| 11 | 2 比较器、2 运放（7.3 MHz） | 正确 | DS12110 特性列表 |
| 12 | DFSDM 8 通道 / 4 滤波器 | 正确 | DS12110 特性列表 |
| 13 | 2 个高级定时器、2 个 32 位定时器、10 个 16 位通用、2 个基本、5 个 LPTIM、1 个 HRTIM 2.1 ns | 正确 | DS12110 特性列表逐项对应；Table 2 定时器列 5/2/2/10/1 |
| 14 | 4 USART + 4 UART + 1 LPUART，最高 12.5 Mbit/s | 正确 | DS12110 第 2 章；USART 章节 |
| 15 | 6 SPI，其中 3 个复用 I2S | 正确 | DS12110 第 2 章：`Six SPIs, three I2Ss in Half-duplex mode` |
| 16 | 4 I2C FM+、4 SAI、1 SPDIFRX | 正确 | DS12110 第 2 章 Standard peripherals |
| 17 | 2 SDMMC，最高 125 MHz | 正确 | DS12110 特性列表：`2× SD/SDIO/MMC interfaces (up to 125 MHz)` |
| 18 | 2 FDCAN（1 路 TT-CAN） | 正确 | DS12110 第 2 章：`One FDCAN plus one TT-FDCAN` |
| 19 | 1 个 OTG_FS + 1 个 OTG_HS/FS，HS 需 ULPI | 正确 | DS12110 第 2 章；特性列表 |
| 20 | 以太网 MAC 10/100，MII/RMII | 正确 | DS12110 第 2 章 |
| 21 | DCMI 8～14 位，最高 80 MHz | 正确 | DS12110 特性列表：`8- to 14-bit camera interface (up to 80 MHz)` |
| 22 | LTDC 最高 XGA | 正确 | DS12110 3.25：`up to XGA (1024x768)` |
| 23 | DMA2D + 硬件 JPEG | 正确 | DS12110 第 2 章 |
| 24 | FMC（8/16/32 位）+ QUADSPI | 正确 | DS12110 第 2 章；FMC 章节 |
| 25 | 工作电压 1.62～3.6 V；-40～+85 °C（后缀 6） | 正确 | DS12110 Table 112；第 2 章 |
| 26 | 8 个内存块地址：ITCM 0x00000000、DTCM 0x20000000、AXI 0x24000000、SRAM1 0x30000000、SRAM2 0x30020000、SRAM3 0x30040000、SRAM4 0x38000000、备份 0x38800000 | 正确 | RM0433 2.3.2 节 Table 7 Memory map；DS12110 Table 7 只列 H742，已改引用 |
| 27 | TCM 只有 CPU 和 MDMA 能访问 | 正确 | RM0433 总线矩阵章节：MDMA 通过 AHBS 访问 DTCM/ITCM；DMA1/DMA2 不接 TCM |
| 28 | BDMA 只能访问 SRAM4 和备份 SRAM | 正确 | RM0433 总线矩阵章节；DS12110 第 3 章 DMA 描述 |
| 29 | VOS0 480 MHz/105 °C/VDDLDO 1.70 V；VOS1 400/125/1.62；VOS2 300；VOS3 200 | 正确 | DS12110 Table 112/Table 113 |
| 30 | VOS0 仅 LDO 开启可用 | 正确 | DS12110 Table 112 脚注 4；Table 113 |
| 31 | VCAP 2 颗 2.2 µF、ESR <100 mΩ、±20%，旁路模式换 2 颗 100 nF | 正确 | DS12110 Table 114 |
| 32 | Run @480 MHz VOS0 “百毫安量级”，引 Table 129 | **已改正** | Rev 11 对应 Table 20：ITCM、25 °C、外设关闭典型 148 mA，外设全开 226 mA；改数字与表号 |
| 33 | DS12110 Rev 10；Table 25/124/129 | **已改正** | 当前 ST 提供 Rev 11；VCAP=Table 114、Run=Table 20；全文改版本与表号 |
| 34 | 用户手册 UM2409（MB1364） | **已改正** | UM2409 实际是 STKNX 评估板；MB1364 的 NUCLEO-H743ZI2 手册是 **UM2407**；LED/按键/VCP/HSE 逐条按 UM2407 7.5.1/7.6.1/7.6.2/Table 10 核对 |
| 35 | CubeH7 1.13.0 / HAL v1.11.7 / CubeIDE 2.2.0 | **无法核实并降级** | 本机 GitHub 与 ST 版本页不可达，无法确认这些 tag；改为“版本以 ST 官网当前发布为准，函数原型以包内头文件为准” |
| 36 | NUCLEO 三颗用户 LED：LD1 PB0（可 PA5）、LD2 PE1、LD3 PB14，高电平点亮；B1 PC13（可 PA0）；B2 NRST | 正确 | UM2407 7.6.1/7.6.2 原文 |
| 37 | VCP = USART3，PD8 TX / PD9 RX | 正确 | UM2407 Table 10 USART3 connection；7.6.4 |
| 38 | HSE 默认 ST-LINK MCO 8 MHz，板载 25 MHz X3 未提供 | 正确 | UM2407 7.5.1：`MCO from ST-LINK (Default) ... fixed at 8 MHz`；`HSE on-board oscillator from X3 crystal (not provided)` |
| 39 | LSE 32.768 kHz 板载晶振 | 正确 | UM2407 7.5.2；特性列表 `LSE crystal: 32.768 kHz` |
| 40 | H750 128 KB Flash、1 MB RAM、AES/TDES/HASH/RNG | 正确 | DS12556 Rev 8 Table 1 与特性列表 |

## ESP32-C6（ESP32-C6-DevKitC-1）

主要依据：ESP32-C6 Series Datasheet v1.6、ESP32-C6 TRM v1.2、ESP32-C6-DevKitC-1 用户指南、ESP-IDF C6 GPIO 文档。

| # | 断言 | 结论 | 证据与处理 |
| --- | --- | --- | --- |
| 1 | HP 核 RISC-V 32 位 160 MHz、四级流水线 | 正确 | DS Features p.3；CoreMark 496.66、3.10/MHz |
| 2 | LP 核 RISC-V 32 位 20 MHz、两级流水线 | 正确 | DS Features p.4 |
| 3 | L1 Cache 32 KB、ROM 320 KB | 正确 | DS Features p.4 |
| 4 | HP SRAM 512 KB、LP SRAM 16 KB | 正确 | DS Features p.4 |
| 5 | 两颗核内存“不共享”，LP 核摸不到 HP SRAM | **已改正** | TRM v1.2 3.7.1：`The ESP32-C6 LP CPU can access LP SRAM and HP SRAM`，HP SRAM 0x4080_0000、LP SRAM 0x5000_0000，访问 HP 延迟高；正文 4 处同步改为“可访问但延迟高”，并把真正的风险改成“深睡眠时 HP SRAM 可能不保持” |
| 6 | 无 PSRAM，片外只支持 Flash（最大 16 MB） | 正确 | DS 4.1.2.2 External Memory；WROOM-1 数据手册 Table 1-1/1-2 |
| 7 | WiFi 6 1T1R、20 MHz、150 Mbps | 正确 | DS Features Wi-Fi：`1T1R in 2.4 GHz band`、`Data rate up to 150 Mbps`、`20 MHz only` |
| 8 | BLE 5.3 认证、BLE Mesh、无经典蓝牙 | 正确 | DS Features Bluetooth：`Bluetooth 5.3 certified`、`Bluetooth mesh` |
| 9 | IEEE 802.15.4-2015、O-QPSK、250 kbps、Thread 1.3/Zigbee 3.0 | 正确 | DS Features IEEE 802.15.4 |
| 10 | USB Serial/JTAG Full-Speed 12 Mbps、无 OTG | 正确 | DS 4.2.1.6：`USB 2.0 full speed ... up to 12 Mbit/s`，无 HS |
| 11 | 30 GPIO（QFN40）/ 22（QFN32） | 正确 | DS Features；Table 2-1/2-2 |
| 12 | 1 个 12 位 SAR ADC、7 通道 GPIO0～6、无 ADC2 | 正确 | DS Features；4.2.2.1；Table 2-9 |
| 13 | 无 DAC | 正确 | DS 模拟外设清单只有 ADC 和温度传感器 |
| 14 | 2 个 54 位 GPTimer、52 位系统定时器 | 正确 | DS Features Timers |
| 15 | LEDC 6 通道 / 4 定时器 / 最高 20 位 | 正确 | DS 4.2.1.9 |
| 16 | RMT 4 通道（2 发 2 收），共享 192×32 位 RAM，默认每通道 48 字 | 正确 | TRM 37.2/37.3.2：`Two TX channels / Two RX channels / Four channels share a 192 x 32-bit RAM`，`divided into four 48 x 32-bit blocks` |
| 17 | MCPWM 1 组、3 定时器 / 3 算子 | 正确 | DS 4.2.1.10 |
| 18 | PCNT 4 单元 × 2 通道 | 正确 | DS 4.2.1.5 |
| 19 | I2S 1 个 | 正确 | DS 4.2.1.4 |
| 20 | I2C 2 个：1 HP + 1 LP | 正确 | DS 4.2.1.3 |
| 21 | SPI 2 个 | **已改正** | DS 4.2.1.2：SPI0、SPI1 给 Flash，SPI2 通用，共 **3 个**；表格与来源表同步 |
| 22 | UART 3 个（2 HP + 1 LP），LP FIFO 16 字节、HP 128 字节 | **已改正** | TRM 27.2/27.4.2：HP UART `128 x 8 bit`、LP_UART `32 x 8-bit`；LP 改为 32 字节 |
| 23 | TWAI 2 个控制器 | 正确 | DS Features；4.2.1.7 |
| 24 | 5 个 Strapping：GPIO4/5/8/9/15 | 正确 | DS 第 3 章；Table 3-1 |
| 25 | Strapping 默认电平：GPIO8 浮空、GPIO9 弱上拉 1、GPIO4/5/15 浮空 | 正确 | DS Table 3-1 |
| 26 | 启动模式真值表：SPI Boot GPIO8 任意 / GPIO9=1；Joint Download GPIO8=1 / GPIO9=0；0/0 非法 | 正确 | DS Table 3-3 |
| 27 | GPIO8 同时控制 UART0 ROM 消息打印 | 正确 | DS 3.3；Table 3-5 |
| 28 | GPIO15 控制 JTAG 信号来源、无内部上下拉 | 正确 | DS 3.4；Table 3-7 |
| 29 | GPIO24/25/26/28/29/30 是 Flash 脚；GPIO27 是 VDD_SPI | 正确（表述已细化） | DS Table 2-1/2-2、2.3.4、2.3.3 Table 2-9：GPIO27 与 VDD_SPI 复用，默认只能当电源脚；正文补上“Flash 外供电才可配置成 GPIO27” |
| 30 | LP GPIO = GPIO0～7，由 VDDPST1 供电 | **已改正**（拼写） | DS 2.3.2：`powered by VDDPST1`；原文 VDDDPST1 是笔误 |
| 31 | LP GPIO 复用表（LP_UART/LP_I2C/ADC1_CH0～6） | 正确 | DS Table 2-6/2-7/2-9；删掉 GPIO2 行里不属于 LP IO 的 FSPIQ |
| 32 | 深睡眠唤醒只支持 GPIO0～7 | 正确 | ESP-IDF `SOC_GPIO_DEEP_SLEEP_WAKE_VALID_GPIO_MASK` = BIT0～BIT7；正文不再写“本机” |
| 33 | 3.0～3.6 V、-0.3～3.6 V、VIH 0.75×VDD、VIL 0.25×VDD、40/28 mA、45 kΩ、累计 1000 mA | 正确 | DS Table 5-1/5-2/5-4 |
| 34 | 电流：WiFi 252/354/78 mA；BLE 315/71；15.4 305/74；Modem-sleep 27/38；Light-sleep 180 µA；Deep-sleep 7 µA；Power off 1 µA | 正确 | DS Table 5-7～5-11 逐行核对 |
| 35 | IDF v5.1 起支持 C6，v5.0.x 没有 esp32c6 | 正确 | ESP-IDF 发布说明；页面来源表保留 |
| 36 | “本机 v5.5.6 / v6.1 实测可编译” | **无法核实并降级** | 本 worktree 没有 ESP-IDF，无法复现“实测”；改为“具体可用版本以 IDF 发布说明为准”，代码标题统一写 v5.x |
| 37 | 不支持 LE Audio / ISO | **无法核实并降级** | 本机无 IDF 源码可查能力位；保留“数据手册未列 ISO/LC3”这一半，并注明“以乐鑫最新文档复核” |
| 38 | DevKitC-1 N8 8 MB、DevKitM-1 FH4 4 MB、双 USB-C、GPIO8 WS2812 | 正确 | 乐鑫 DevKitC-1/DevKitM-1 用户指南 |

## 示波器与探头

主要依据：Keysight 5988-8008EN、R&S Oscilloscope and probe fundamentals、Tektronix 3AW_19134_2、Yokogawa 701946 规格书 LF701946-01EN、ADI MT-003、ESP-IDF LEDC 文档。表内所有由公式得到的数字都用 Python 复算过一遍。

| # | 断言 | 结论 | 证据与处理 |
| --- | --- | --- | --- |
| 1 | 带宽 = 幅度掉到 70.7%（−3 dB） | 正确 | R&S Bandwidth 节；−3 dB = 20log10(0.707) |
| 2 | 100 MHz 示波器测 100 MHz 正弦，读到约七成 | 正确 | R&S Bandwidth 节：带宽点幅度衰减约 30% |
| 3 | 高斯响应 tr ≈ 0.35/BW；理论 0.339 | 正确 | Keysight 5988-8008EN 第 3 页脚注 5 |
| 4 | 带宽/tr 表：50→7 ns、100→3.5、200→1.75、350→1.0、500→0.7、1 GHz→350 ps | 正确 | 逐行 0.35/BW 复算 |
| 5 | “3 倍余量”列 21/10.5/5.3/3/2.1/1 ns | 正确 | 逐行 3×tr 复算 |
| 6 | “3～5 倍带宽”是 R&S 的规则 | **已改正** | R&S buyer guide 的 Bandwidth/Sample Rate 节没有这条；改为“工程经验，不是某一份厂商规范的硬性指标” |
| 7 | 信号主要频率成分到 0.5/tr | 正确 | Keysight 第 6 页：`Maximum signal frequency = 0.5/rise time (10%~90%)` |
| 8 | tr=10 ns、5 倍带宽 250 MHz → 系统 tr 1.4 ns、读数 10.1 ns、误差约 1% | 正确 | 复算：sqrt(10²+1.4²)=10.097 |
| 9 | 3 倍带宽 150 MHz → 2.33 ns、10.27 ns、2.7% | 正确 | 复算：sqrt(10²+2.333²)=10.269 |
| 10 | 平坦响应 tr 系数 0.4～0.5 | 正确 | Keysight 第 5 页：`Rise time = N/bandwidth (where N = 0.4 to 0.5)` |
| 11 | 系统带宽倒数平方和、系统 tr 平方和、读数 tr 平方和 | 正确 | Keysight 第 3 页公式 6/7 |
| 12 | 系统表 98 MHz/3.57 ns、70.7/4.95、186/1.88、354/0.99 | 正确 | 逐行复算 |
| 13 | 5 ns 信号读数 6.14/7.04/5.34/5.10 ns，误差 +23/+41/+6.8/+1.9% | 正确 | 逐行复算 |
| 14 | 记录长度/采样率表 1 kSa@1 GSa/s=1 µs、1 MSa=1 ms、10 MSa=10 ms、1 MSa@10 GSa/s=100 µs | 正确 | 复算 |
| 15 | 采样率至少是带宽的 2.5 倍 | 正确 | R&S Sample Rate 节原文：`at least 2.5 times higher than the bandwidth` |
| 16 | 90 MHz 用 100 MSa/s 采样显示成 10 MHz | 正确 | 混叠：|90−100|=10 MHz |
| 17 | 8 位 256 台阶、8 V 满量程 31 mV/台阶 | 正确 | 8/256 = 31.25 mV |
| 18 | SNR = 6.02N + 1.76 dB；8/10/12 位 = 49.9/62.0/74.0 dB | 正确 | 复算；ADI MT-003 |
| 19 | ENOB = (SINAD − 1.76)/6.02 | 正确 | ADI MT-003 |
| 20 | 701946：10:1、10 MΩ、9.5 pF、500 MHz、400 Vrms | 正确 | Yokogawa LF701946-01EN 规格表；产品页同系列表 |
| 21 | 补偿范围 10～25 pF | **无法核实并降级** | 产品页与规格书都没有该参数；删掉，改为“示波器输入端通常还有十几 pF，需重新补偿” |
| 22 | 701946 是 CAT II 300 Vrms | **无法核实并降级** | 规格书只标 400 Vrms；CAT II 300 Vrms 是产品页同系列表里别的型号；删掉 CAT 表述，改为“400 Vrms 量级板级探头，不用于配电柜/市电配电测量” |
| 23 | 同系列 10:1 探头输入电容 9.5～18 pF | 正确 | 产品页同系列规格表 |
| 24 | 50 Ω 输入接 3.3 V → 66 mA、109 mW | **已改正** | 电流 3.3/50 = 66 mA 正确；功率 P=U²/R=3.3²/50 = **218 mW**，原文 109 mW 是按 U/2 算的；已改为 66 mA、218 mW |
| 25 | 10 pF 在 1/10/100 MHz 的容抗 15.9 k/1.59 k/159 Ω；20 MHz 带宽限制 tr=17.5 ns；地线弹簧/浮地测量/CAT 警告 | 正确 | 逐行复算；Tektronix 3AW_19134_2；R&S Bandwidth/Triggering |

> 示波器页的 109 mW 是本轮唯一一处纯计算错误；其余“已改正”都是数字口径、表号或来源归属问题。

## 在线来源实测

页面级：4 页共 **19 个 URL**，`node _ops/pipeline.mjs sources --page ...` 全部 **200**，失败 0。

| 页面 | URL 数 | 结果 |
| --- | --- | --- |
| STC8051 | 3 | 3/3 200 |
| STM32H7 | 5 | 5/5 200 |
| ESP32-C6 | 4 | 4/4 200 |
| 示波器 | 7 | 7/7 200 |

其中 ST 的 datasheet/RM/UM 必须带浏览器 UA 才能稳定下载；本轮已实际下载并解析 DS12110 Rev 11、RM0433 Rev 9、UM2407 Rev 6、DS12556 Rev 8、C6 DS v1.6、C6 TRM v1.2、STC89C52RC 手册、STC8G 手册、AT89C52 手册、Keysight 5988-8008EN、Tektronix 3AW_19134_2、ADI MT-003、Yokogawa LF701946-01EN。

## 门禁与检查

- `node _ops/pipeline.mjs gate --page <4 页> --strict`：**4 页，错误 0，告警 0，exit 0**。
- `node _ops/pipeline.mjs sources --page <4 页>`：19 个 URL，失败 0，exit 0。
- 六项固定检查：
  - `check_docid.py`：所有 id 与文件名一致，exit 0；
  - `check_frontmatter.py`：703 文件，0 问题，exit 0；
  - `check_mdx_all.py`：703 文件，0 问题，exit 0；
  - `check_links.py`：全部有效，exit 0；
  - `check_jsx_safe.py` 四文件：OK，exit 0；
  - `check_sidebar.js`（NODE_PATH 指主工作区 node_modules）：`sidebars.ts OK`，exit 0。
- 额外用主工作区 Docusaurus 同栈（@mdx-js/mdx + remark-gfm/remark-math/remark-directive + rehype-katex）编译四页：**4/4 OK**。
- 未跑 `npm run build`：本 worktree 没有 node_modules；构建留给第 4 步“复核门禁与构建”。
- 未碰 `sidebars.ts`、未新增/删除站内链接、未删页、未整页重写；四页只改被证据支持的字句与参考资料。

## 环境与坑（给复核步骤）

- 本 worktree 没有 `node_modules`；`check_sidebar.js` 需要 `NODE_PATH=D:\项目\study_wiki\node_modules`。
- 跑 git 前清 `GIT_CONFIG_COUNT / GIT_CONFIG_VALUE_0 / GIT_CONFIG_KEY_0`。
- ST 站点不带 UA 会返回 567 或空文件；RM0433 约 66 MB，pdftotext 可解析。
- Espressif 的 `www.espressif.com/.../esp32-c6_datasheet_en.pdf` 会 301 到 `documentation.espressif.com`，直接用 www 地址下载会得到 408 KB 的截断文件；本轮改从 `documentation.espressif.com` 下载完整 1,003,247 字节 PDF。
- 用 PowerShell `Set-Content -Encoding UTF8` 写 MDX 会带 BOM，gate 会报“缺少 frontmatter”；已用 Python 去 BOM，提交前请复核四页首字节为 `2d 2d 2d`。
- GitHub API 在本机 TLS 失败，无法核对 HAL 驱动 tag；相关版本号已按“以 ST 官网为准”降级。
