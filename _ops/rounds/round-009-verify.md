# 第 9 轮 · 校验线 V 结论台账

> 本文件是第 9 轮校验线（step 2）的逐条核对记录。四页：ATmega328P、ESP32-S2、STM32L4、MSP430。
> 每条断言给出「结论 / 依据（型号 + 文档 + 章节或表号）/ 处理」。结论只有三种：**正确**、**已改正**、**无法核实并降级表述**。
> 依据只认芯片数据手册、参考手册、Errata、厂商 App Note、官方文档；不认 CSDN/博客园/知乎/百度百科/内容农场。

## 0. 环境事实（影响本轮的取证方式）

| 事实 | 后果 |
| --- | --- |
| 本机 `github.com` / `raw.githubusercontent.com` 解析到 127.0.0.1，不可达 | 四页一律**不引用** GitHub URL；Arduino AVR core、ESP-IDF 头文件这类证据改用「本机安装源码」或官方文档页 |
| ST 的 datasheet URL 已改为按型号命名：`stm32l476xx.pdf`、`stm32l452xx.pdf` 现为 **404** | L4 页改用 `stm32l476rg.pdf`、`stm32l452re.pdf`（实测 200） |
| Microchip 的 `ATmega328-P-DS-DS40002061B.pdf` 是错文件名（403） | 正确文件名是 `ATmega48A-PA-88A-PA-168A-PA-328-P-DS-DS40002061B.pdf`（200） |
| 本机装有 Arduino IDE 2.3.8 + arduino-cli 1.4.1 + AVR core 1.8.8 + avr-gcc 7.3.0 + avrdude 8.0.0-arduino1 | 「本机核对」类断言（ADC 分频、PWM 映射、上传波特率、bootloader 大小、工具链版本）逐项实测通过，不必降级 |

四页原本**一条 URL 都没有**，也都没有 `## 参考资料` 小节（V 线门禁要求 ≥1 条可访问 URL）。本轮四页各自新建 `## 参考资料`。

## 1. ATmega328P（`docs/hardware/boards/mcu/atmega328p.mdx`）

依据：Microchip **DS40002061B**（ATmega48A/PA/88A/PA/168A/PA/328/328P，内容对应 Rev. 8271J–11/2015）、Arduino UNO R3 / Nano 官方页、AVRDUDE 8.0 文档、本机 AVR core 1.8.8 源码。

| # | 断言 | 结论 | 依据 |
| --- | --- | --- | --- |
| 1 | 32 KB Flash / 2 KB SRAM / 1 KB EEPROM | 正确 | DS Features（4/8/16/32 KB；512/1K/1K/2K SRAM；256/512/512/1K EEPROM，328P 取末列） |
| 2 | Flash 10,000 次、EEPROM 100,000 次 | 正确 | DS Features；第 8 章 AVR Memories |
| 3 | 25 °C 保持 100 年 / 85 °C 保持 20 年 | 正确 | DS Features 注 1；第 4 节 Data Retention |
| 4 | 速度分级 1.8–5.5 V→4 MHz、2.7–5.5 V→10 MHz、4.5–5.5 V→20 MHz | 正确 | DS Features「Speed Grade」；第 29.3 节 Figure 29-1 |
| 5 | Uno 16 MHz、Pro Mini 8 MHz | 正确 | 本机 `boards.txt`：`uno.build.f_cpu=16000000L`、`pro.menu.cpu.8MHzatmega328.build.f_cpu=8000000L`；Arduino UNO 官方页 |
| 6 | GPIO 23 条 | 正确 | DS Features「23 Programmable I/O Lines」 |
| 7 | PDIP 6 通道 / TQFP·VQFN 8 通道 ADC | 正确 | DS 第 24.1 节「6 Multiplexed…2 Additional（TQFP and VQFN only）」；1.1.9 ADC7:6 |
| 8 | PC6 = RESET | 正确 | DS Pin Descriptions（PC6/RESET） |
| 9 | ADC 10 位、输入时钟 50–200 kHz | 正确 | DS 24.1 / 24.4 |
| 10 | 一次转换 13 周期、首次 25 周期 | 正确 | DS Table 24-1 ADC Conversion Time |
| 11 | 15 kSPS（满分辨率）/ 76.9 kSPS | 正确 | DS 24.1「Up to 76.9kSPS (Up to 15kSPS at Maximum Resolution)」 |
| 12 | REFS1:REFS0 三档（AREF / AVCC / 内部 1.1 V）、超 VREF 贴近 0x3FF | 正确 | DS Table 24-3；24.5.2 |
| 13 | 2×8 位 + 1×16 位定时器，另有独立振荡器 RTC | 正确 | DS Features |
| 14 | 6 路硬件 PWM；D3/D5/D6/D9/D10/D11 映射 | 正确 | DS Features；本机 `pins_arduino.h` 的 `digital_pin_to_timer_PGM`（TIMER2B / TIMER0B / TIMER0A / TIMER1A / TIMER1B / TIMER2A） |
| 15 | USART0 / TWI / SPI 各 1 路 | 正确 | DS 第 19、20、22 章 |
| 16 | INT0/INT1 + 全 IO 的 PCINT | 正确 | DS 第 13 章 |
| 17 | 看门狗由独立片上振荡器驱动 | 正确 | DS Features「Programmable Watchdog Timer with Separate On-chip Oscillator」 |
| 18 | 单脚 40 mA（绝对最大）、VCC/GND 合计 200 mA | 正确 | DS Table 29-1 Absolute Maximum Ratings |
| 19 | 单脚测试条件 20 mA@5 V / 10 mA@3 V | 正确 | DS Table 29-1 注 3（原文「20mA at VCC = 5V, 10mA at VCC = 3V」） |
| 20 | 工作温度 −40～85 °C | 正确 | DS Features（注意绝对最大里的 −55～+125 °C 是存储/极限值，不是工作范围） |
| 21 | **功耗 0.2 mA / 0.03 mA / 0.1 µA / 0.75 µA（1 MHz、1.8 V）** | **已改正** | 这组数其实是 **ATmega48A 的 Table 29-1**（也是 Features 首页的家族摘要）。**ATmega328P 自己的表是 Table 29-8**：Active 1 MHz/2 V = **0.3 mA**、Idle = **0.04 mA**、Power-save = **0.8 µA**、Power-down（WDT 关）= 0.1 µA。已改写功耗表并加 warning 说明两张表的区别 |
| 22 | **Active 8 MHz/5 V 约 4 mA** | **已改正** | Table 29-8：**5.2 mA**（最大 9 mA）。4.0 mA 是 ATmega48A 的值 |
| 23 | Arduino core 128 分频 → ADC 时钟 125 kHz | 正确 | 本机 `cores/arduino/wiring.c`：`F_CPU >= 16000000` 置 ADPS2/1/0；8 M/4 M/2 M/1 M 分别为 64/32/16/8，注释都写 125 kHz |
| 24 | bootloader 占约 0.5 KB | 正确（补出处） | 本机 `boards.txt` `uno.upload.maximum_size=32256`，32768−32256=512 B；原「Arduino Store 技术规格」改成可复核的本机出处 |
| 25 | `-c arduino -b 115200` | 正确 | AVRDUDE 附录 C：`arduino` = Arduino bootloader using STK500 v1 protocol；本机 `uno.upload.speed=115200` |
| 26 | `-c stk500v1 -b 19200`（Arduino as ISP） | 正确（已降级表述） | programmer id 有据（附录 C `stk500v1` = Atmel STK500 v1）；**19200 属 ArduinoISP 示例固件的默认值，官方文档页未给该数字**，已加注「换固件要跟着改，以固件里的 `BAUD` 为准」 |
| 27 | **文档号 8271E-AVR-07/2012** | **已改正** | 当前文档是 **DS40002061B**，内容对应 **Rev. 8271J–11/2015**（封面与第 41 章 Revision History） |
| 28 | **封装写作「QFN/MLF」** | **已改正** | DS Features 写的是 28-pin SPDIP / 32-lead TQFP / 28-pad VQFN / 32-pad VQFN；已改为 VQFN（旧称 MLF） |
| 29 | 工具链版本 IDE 2.3.8 / cli 1.4.1 / avr-gcc 7.3.0-atmel3.6.1-arduino7 / AVRDUDE 8.0.0-arduino1 | 正确 | 本机实测：`Arduino IDE.exe` 文件版本 2.3.8、`arduino-cli version` = 1.4.1、`tools/avr-gcc/7.3.0-atmel3.6.1-arduino7`、`tools/avrdude/8.0.0-arduino1` |
| 30 | 文档章节引用（Table 24-3/24-4/24-5、24.4、24.5.2、24.7、第 13/19/20/22/23/29 章） | 正确 | 逐条对过 DS 目录与正文表题 |

**改动**：文档号与版本、封装名、功耗表（含两处数值与条件）、bootloader 出处、ISP 波特率注、新增 `## 参考资料`（5 条 URL + 1 条本机源码说明）。

## 2. ESP32-S2（`docs/hardware/boards/esp/esp32-s2.mdx`）

依据：ESP32-S2 datasheet、ESP32-S2 TRM、ESP-IDF stable 文档、ESP32-S2-WROVER 模组 datasheet、ESP DevKit 文档。

| # | 断言 | 结论 | 依据 |
| --- | --- | --- | --- |
| 1 | 43 个 GPIO；22～25 不存在；GPIO46 仅输入 | 正确 | DS Features；Table 2-3（GPIO21 直接跳 GPIO26）；4.2.1.1「GPIO46 (input only)」 |
| 2 | 320 KB SRAM；RTC SRAM 16 KB（Fast 8 + Slow 8）；WROVER 2 MB PSRAM | 正确 | DS Features；4.1.2.1；WROVER 模组 datasheet |
| 3 | **ADC「RTC 13 位 / 数字 12 位」** | **已改正** | DS 4.2.2.1 与 TRM 32.2.3.2 都是 **12 位**，换算公式 `Vdata = Vref/4095 × data`、Vref 1100 mV。13 位只对 **chip revision v0.0** 成立（TRM 32.1 注：「SAR ADC in chip revision v0.0 has a resolution of 13 bits」），DS Revision History v1.7（PCN20240602）写明 v0.0→v1.0 时更新了 ADC 分辨率。已把全页 13 位/8191 改为 12 位/4095，并新增「口径取舍」表写清依据 |
| 4 | 20 通道、ADC1=GPIO1～10、ADC2=GPIO11～20 | 正确 | DS 4.2.2.1；IDF `adc_channel.h` |
| 5 | 衰减档区间 0～700/950/1200/2300 mV | 正确（补依据） | DS Table 5-6；原「11 dB 推荐 150～2450 mV」中 150 mV 下限无出处，已删；2450 mV 的精度注改引 Table 5-5 |
| 6 | DAC 2 路 8 位在 GPIO17/18；Saola-1 的 WS2812 在 GPIO18 | 正确 | DS 4.2.2.2、Table 2-8；Saola-1 用户指南元件说明 |
| 7 | Flash/PSRAM 总线脚 26～37、四种模式的映射 | 正确（补提示） | DS Table 2-14；已补「Pin No. 列是 QFN 封装脚号，不是 GPIO 编号」 |
| 8 | strapping GPIO0/45/46 默认电平；Table 3-3 下载模式组合 | 正确 | DS Table 3-1、Table 3-3 |
| 9 | 深睡唤醒只在 RTCIO 0～21（`SOC_RTCIO_PIN_COUNT`=22） | 正确 | DS Table 2-6（RTC_GPIO0～21）；`soc_caps.h` |
| 10 | 输入门限 0.75/0.25×VDD；GPIO 不耐 5 V | 正确（补依据、改一处数值） | DS Table 5-4（VIH 上限 VDD+0.3）；原「典型 2 V」改为「3.3 V 供电时约 2.48 V」 |
| 11 | UART 2 个、最高 5 Mbps；SPI2 固定 IOMUX 脚 | 正确 | DS 4.2.1.4；TRM 第 5 章 IO MUX（GPIO9=FSPIHD…） |
| 12 | Table 1-1 变体与 EOL 状态 | 正确（降级一处） | DS Table 1-1 里只有 **S2FH2** 标 End of life；原「WROOM 模组官方状态 EOL」无法指认，已降级为可证表述 |

**改动**：ADC 位宽全线修正（10 处）+ 新增取舍表、衰减档表述、VIH 数值、PSRAM 140 µA 出处、Table 2-14 提示、EOL 表述降级、新建 `## 参考资料`（5 条 URL）。

## 3. STM32L4（`docs/hardware/boards/stm/l4.mdx`）

依据：DS10198 Rev 11（L476）、DS11912 Rev 7（L452）、RM0351、UM1724 Rev 17。

| # | 断言 | 结论 | 依据 |
| --- | --- | --- | --- |
| 1 | **Run 100 µA/MHz（LDO）/ 39 µA/MHz（SMPS）** | **已改正** | 这两个数来自 Features 摘要，把 Range 1/2 混在一起。Table 4：**LDO Range 1 = 112 µA/MHz**、LDO（除 OTG_FS/RNG）= 100、SMPS Range 2 高 = 40、低 = 39。已按 Range 与稳压器分档写清 |
| 2 | Sleep 13～37 µA/MHz | 已细化 | Table 4：LDO 37/35（R1/R2）、SMPS R2 13～15。原「13～37」区间正确但口径混杂，已注明 |
| 3 | Stop0 108 µA、Stop1 6.6/6.9、Stop2 1.1/1.4、Standby 0.12/0.42（LPR 0.35/0.65）、Shutdown 0.03/0.33 | 正确 | Table 4 |
| 4 | 唤醒时间 0.7/4.5、4/6、5/7、14、256 µs | 正确 | Table 4 |
| 5 | SRAM1/SRAM2 保留规则（RRS 位）、寄存器与备份域保留 | 正确 | Table 5 脚注 4；RM0351 5.3.9 |
| 6 | VDD 1.71～3.6 V、VBAT 1.55～3.6 V、FT 引脚 5 V 容忍 | 正确（引用改正） | Features、Table 2、6.3；原「绝对最大以 Table 6 为准」错，Rev 11 的 Table 6 是互连矩阵，绝对最大是 **6.2 节 Table 20～22** |
| 7 | **L452 Stop2 带 RTC = 2.05 µA** | **已改正** | DS11912：2.05 µA 是**无 RTC**，带 RTC 明细表 Table 4 为 **2.30 µA**（Features 首页写 2.40 µA）。已改为「2.05 µA（无 RTC）/ 2.30 µA（带 RTC，Features 写 2.40）」并注明两处口径 |
| 8 | L452 145 nA / 22 nA / 106 nA / 375 nA / 84 与 36 µA/MHz | 正确 | DS11912 Features |
| 9 | 80 MHz 与 Range1/Range2 约束（R2 上限 26 MHz、80 MHz 配 4 WS） | 正确 | DS10198 Table 4 注 3；RM0351 Table 11 |
| 10 | 封装 GPIO 数、PA5=LD2、USART2 默认接 ST-LINK VCP | 正确 | DS Table 2；UM1724 Table 23、7.10 |
| 11 | STOP2 代码段的唤醒源与时钟恢复 | 正确（补一条） | RM0351 5.3.8、Table 29、5.3.3、RCC STOPWUCK；RM Table 29 注要求进 Stop2 前清 EXTI 挂起位与外设唤醒标志，否则**进入被忽略**，原缺，已在 tip 补第 3 条 |
| 12 | 文档版本号 | **已改正** | DS10198 Rev 9 → **Rev 11**；UM1724 Rev 12 → **Rev 17**，章节号 6.7.2 → 7.9.1、6.8 → 7.10 |

**改动**：Run/Sleep 电流分档、Stop2 唤醒源、L452 Stop2 电流、DS10198/UM1724 版本与章节号、绝对最大额定值表号、STOP2 清挂起标志、新建 `## 参考资料`（4 条 URL）。

## 4. MSP430（`docs/hardware/boards/mcu/msp430.mdx`）

依据：SLAS735J（MSP430G2x53/G2x13）、SLAU144（MSP430x2xx Family User's Guide）、SLAU772A（MSP-EXP430G2ET）、TI 产品页。

| # | 断言 | 结论 | 依据 |
| --- | --- | --- | --- |
| 1 | 16 KB Flash 0xC000～0xFFFF、512 B RAM 0x0200～0x03FF、256 B 信息区 0x1000～0x10FF、向量 0xFFC0～0xFFFF、Segment A 默认写保护 | 正确 | SLAS735 Table 8 Memory Organization |
| 2 | 1.8～3.6 V；16/12/6 MHz@3.3/2.7/1.8 V；Flash 擦写 ≥2.2 V | 正确 | SLAS735 推荐工作条件与 Figure 1 |
| 3 | ADC10 10 位 200 ksps、8 通道、内部 1.5/2.5 V 参考、温度传感器、DTC | 正确 | SLAS735 Features、Table 1、ADC10 参考表 |
| 4 | Timer0_A3 / Timer1_A3 各 3 个 CCR、15 位 WDT+ | 正确 | SLAS735 框图与 Table 1 |
| 5 | USCI_A0（UART/IrDA/SPI）、USCI_B0（SPI/I²C）；G2452 是 USI | 正确 | SLAS735 Table 1；TI 产品页 |
| 6 | GPIO 24（大封装）/16（N20）；P1/P2 带中断 | 正确 | SLAS735 Table 1；SLAU144 8.2.7 |
| 7 | **G2153「无 ADC」** | **已改正** | SLAS735 Table 1 的 G2153 行：1 KB Flash、256 B RAM、COMP_A+ 8 通道、**ADC10 8 通道**、USCI 1；TI 产品页同为 0.25 KB RAM、10-bit SAR、8 通道、UART/SPI/I2C 各 1。已改为「8 通道」并注明两处出处 |
| 8 | 引脚复用表（P1.0～P1.3、P2.3） | **已改正** | SLAS735 Table 2：P1.0 = TA0CLK/ACLK/A0/CA0（原写 TA0.0）；**P1.1 = UCA0RXD/UCA0SOMI、P1.2 = UCA0TXD/UCA0SIMO（原页面写反）**；P1.3 = ADC10CLK/A3/CA3/VREF-/CAOUT；P2.3 无 TA1.2。板载连接表与代码注释同步对调 |
| 9 | SBW 两线调试与板载 eZ-FET | 正确 | SLAU772A 2.2.2、Table 2 |
| 10 | 时钟：DCO/LFXT1/VLO 三源、MCLK/SMCLK/ACLK 三域、DCO 四档校准 | 正确（补依据） | SLAU144 第 5 章 Basic Clock Module+（BCM+，原写 BCS）；VLO 典型 12 kHz（5.2.2） |
| 11 | LaunchPad 默认 MCLK=SMCLK=1 MHz、ACLK=32.768 kHz | 正确 | SLAU772A 2.5 |
| 12 | **LPM3 代码 `__bis_SR_register(LPM3_bits)`** | **已改正** | 缺 `GIE`：GIE=0 时 maskable 中断不被接受，按键与 Timer 都唤不醒。已改 `LPM3_bits + GIE`（SLAU144 §2.2.2/2.2.3 与 §2.3 示例），tip 同步说明；代码三的 LPM0 同样补 `GIE` |
| 13 | **`SREF_0` = 内部参考** | **已改正** | ADC10CTL0 的 SREFx：`SREF_0` 是 **VR+ = VCC**，`SREF_1` 才是内部 VREF+。代码注释与 tip 已改 |
| 14 | LPM0 56 µA、LPM2 22 µA、LPM3 0.7/1.5 µA（LFXT1）、0.5/0.7 µA（VLO） | 正确（两处降级） | SLAS735 LPM 电流表；**LPM1 该表未单列**，原「以电气特性表为准」改为「未单列，以数据手册或自测为准」；LPM2 补测点条件 |
| 15 | 章节/表号引用（SLAS735「第 4 章 Terminal Functions」等） | **已改正** | 该表是 **Table 2**（PAGE 6–8），不是第 4 章；SLAU772A 隔离跳线块表在 **2.2.3** 不是 2.3 |

**改动**：G2153 行、引脚复用 4 行 + 板载连接 2 行 + 代码注释、LPM3/LPM0 的 GIE、SREF_0 语义、LPM1/LPM2 降级、BCM+ 名称、VLO 典型频率、表号与章节号、预期输出限定、新建 `## 参考资料`（6 条 URL）。

## 5. 本轮实际用到的来源（全部实测 200）

| 页面 | URL | 状态 |
| --- | --- | --- |
| ATmega328P | https://ww1.microchip.com/downloads/aemDocuments/documents/MCU08/ProductDocuments/DataSheets/ATmega48A-PA-88A-PA-168A-PA-328-P-DS-DS40002061B.pdf | 200 |
| ATmega328P | https://docs.arduino.cc/hardware/uno-rev3/ | 200 |
| ATmega328P | https://docs.arduino.cc/hardware/nano/ | 200 |
| ATmega328P | https://avrdudes.github.io/avrdude/8.0/avrdude_44.html | 200 |
| ATmega328P | https://www.nongnu.org/avr-libc/user-manual/ | 200 |
| ESP32-S2 | https://www.espressif.com/sites/default/files/documentation/esp32-s2_datasheet_en.pdf | 200 |
| ESP32-S2 | https://www.espressif.com/sites/default/files/documentation/esp32-s2_technical_reference_manual_en.pdf | 200 |
| ESP32-S2 | https://docs.espressif.com/projects/esp-idf/en/stable/esp32s2/api-reference/peripherals/adc/adc_oneshot.html | 200 |
| ESP32-S2 | https://www.espressif.com/sites/default/files/documentation/esp32-s2-wrover_esp32-s2-wrover-i_datasheet_en.pdf | 200 |
| ESP32-S2 | https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s2/esp-dev-kits-en-master-esp32s2.pdf | 200 |
| STM32L4 | https://www.st.com/resource/en/datasheet/stm32l476rg.pdf | 200 |
| STM32L4 | https://www.st.com/resource/en/datasheet/stm32l452re.pdf | 200 |
| STM32L4 | https://www.st.com/resource/en/reference_manual/rm0351-stm32l47xxx-stm32l48xxx-stm32l49xxx-and-stm32l4axxx-advanced-armbased-32bit-mcus-stmicroelectronics.pdf | 200 |
| STM32L4 | https://www.st.com/resource/en/user_manual/um1724-stm32-nucleo64-boards-mb1136-stmicroelectronics.pdf | 200 |
| MSP430 | https://www.ti.com/lit/ds/symlink/msp430g2553.pdf | 200 |
| MSP430 | https://www.ti.com/lit/ug/slau144j/slau144j.pdf | 200 |
| MSP430 | https://www.ti.com/lit/ug/slau772a/slau772a.pdf | 200 |
| MSP430 | https://www.ti.com/product/MSP430G2553 | 200 |
| MSP430 | https://www.ti.com/product/MSP430G2452 | 200 |
| MSP430 | https://www.ti.com/tool/MSP-EXP430G2ET | 200 |

已实测失效、**未写进页面**的地址：`https://www.st.com/resource/en/datasheet/stm32l476xx.pdf`（404）、`stm32l452xx.pdf`（404）、`https://www.microchip.com/en-us/product/ATmega328P`（403，本机网络被拦）、`https://store.arduino.cc/products/arduino-uno-rev3`（429）。

## 6. 遗留与需要下游知道的事

1. **`l4.mdx` 的 description 164 字**，超过站点自定的 160 上限，strict 门禁只记告警不记错误（全站 13/693 页有同类情况），本轮未动 frontmatter。
2. **ESP32-S2 的 ADC 位宽是芯片改版导致的口径分裂**：页面已写明「现在买到的 v1.0 按 12 位/4095」，但站内其他 ESP32 页若照抄 13 位/8191，属同类问题，建议后续轮次抽查 `esp-basics` 相关页。
3. **ATmega328P 的功耗数字**同类风险：其他 AVR 页若引用 0.2 mA / 0.75 µA，需确认引的是 328P 的 Table 29-8 还是家族摘要。
4. 四页均未新增站内链接，未改 `sidebars.ts`，未改动页面标题与 id。
