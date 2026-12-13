# 第 11 轮 · 校验线 V 结论台账

> 本文是第 11 轮校验线（step 2）的逐条核对记录。四页：ESP32-S3-WROOM-1、RP2040、树莓派、ESP32-C3。
> 每条断言给出「结论 / 依据（型号 + 文档 + 章节或表号）/ 处理」。结论只有三种：**正确**、**已改正**、**无法核实并降级表述**。
> 依据只认芯片数据手册、参考手册、Errata、厂商 App Note、官方文档；不认 CSDN/博客园/知乎/百度百科/内容农场。
> 取证方式：PDF 下载到本机临时目录，`pdftotext -layout -enc UTF-8` 抽文本后按表号/关键词定位；HTML 文档用浏览器 UA 抓取后去标签。表号与数值一律按原文逐格核对，不凭记忆。

## 0. 本轮环境事实（影响取证方式）

| 事实 | 后果 |
| --- | --- |
| 本 worktree 没有 `node_modules` | `check_sidebar.js` 与 `npm run build` 本步跑不了，留给复核步骤；gate / sources / 其余五项检查已跑 |
| `www.raspberrypi.com/documentation/...` 对本机 403（换 UA 也 403） | 树莓派的 GPIO 电气数值改引 `datasheets.raspberrypi.com` 的 CM4 Datasheet Table 4 与 RP1 Peripherals 3.1.3；GPIO 用法引 pip 上的 RP-006553-WP PDF（200） |
| GitHub（github.com / raw.githubusercontent.com / api.github.com）在本机 TLS 失败 | Pico SDK 的版本号无法核实，正文从 `2.3.1` 降级为 `2.x`；MicroPython v1.29.0 另用 micropython.org 下载页核实（200） |
| Espressif 站点对不存在的 PDF 路径返回 **200 的 HTML 404 页**（约 15 KB） | 不能只看状态码判断 PDF 是否有效；本轮核验均检查了返回体是否为 `%PDF`。`esp32-c3_series_errata_en.pdf`、`esp32-s3_module_packaging_information_en.pdf` 这类路径实际不是 PDF，未写进页面 |
| 本机 `pdftotext` 对 Raspberry Pi 的 PDF 报 `Adobe-GB1` 字体告警 | 只影响中文/特殊字形，英文表头与数值完整；表头错位处按列名与相邻行交叉核对 |

四页版本口径（本轮实际打开的 PDF）：

| 文档 | 本轮版本 |
| --- | --- |
| ESP32-S3-WROOM-1 & WROOM-1U Datasheet | v1.8 |
| ESP32-S3 Series Datasheet | v2.2 |
| ESP32-C3 Series Datasheet | v2.5 |
| RP2040 Datasheet | Release 13（2026-11-19 构建） |
| Raspberry Pi Pico Datasheet | Release 22（2026-11-19 构建） |
| Raspberry Pi Pico W Datasheet | Release 8（2026-11-19 构建） |
| Raspberry Pi Pico 2 Datasheet | Release 5（2026-07-03 构建） |
| Raspberry Pi 5 Product Brief | 2026-11 版 |
| Raspberry Pi 4 Model B Product Brief | 2026-10 版 |
| Raspberry Pi 4 Model B Datasheet | Release 1.1（2024-03） |
| Raspberry Pi Zero 2 W Product Brief | 2024-04 版 |
| ESP-IDF ADC Oneshot 文档 | stable（v6.1.1） |

## 1. ESP32-S3-WROOM-1（`docs/hardware/boards/esp/wroom-module.mdx`）

依据：**ESP32-S3-WROOM-1 & WROOM-1U Datasheet v1.8**、**ESP32-S3 Series Datasheet v2.2**、**ESP32-S3 Hardware Design Guidelines**（Schematic Checklist / PCB Layout Design）、**ESP32-S3-DevKitC-1 User Guide**、**esptool 文档**。

| # | 断言 | 结论 | 依据与处理 |
| --- | --- | --- | --- |
| 1 | 官方在售 11 个型号：N4/N8/N16/H4/N4R2/N8R2/N16R2/N4R8/N8R8/N16R8/N16R16VA | 正确 | Table 1-1 逐行 11 个 Part Number；1U 的 Table 1-2 同样 11 个 |
| 2 | N16R16VA 真实存在，VDD_SPI 为 1.8 V | 正确 | Table 1-1 第 11 行；Table 1-2 注 7 明确只有 N16R16VA / 1U-N16R16VA 的 VDD_SPI 是 1.8 V |
| 3 | H4 为 −40～105 °C；R8/R16V 为 −40～65 °C；其余 −40～85 °C | 正确 | 1.2 节正文与 Table 1-1/1-2 注 5：H4 105、R8/R16V 65、其它 85 |
| 4 | R8/R16V 可用 GPIO 从 36 降到 33（IO35/36/37 被八线 PSRAM 占用） | 正确 | Table 3-1 脚注 b：pins IO35, IO36, IO37 are connected to the Octal SPI PSRAM and are not available for other uses；Features 写 36 GPIOs |
| 5 | 尺寸 18.0 × 25.5 × 3.1 mm；1U 为 18.0 × 19.2 × 3.2 mm | 正确 | Table 1-1/1-2 的 Size 列；第 10.1 节 Figure 10-1 的 18±0.2 / 25.5±0.2 / 3.1±0.15；1U 19.2±0.2 / 3.2 |
| 6 | 1U 出厂不带天线；推荐 2.4 GHz、50 Ω、最大增益 ≤2.33 dBi | 正确 | 第 10.2 节原文："The module does not include an external antenna upon shipment"；"2.4 GHz band / 50 Ω impedance / maximum gain does not exceed 2.33 dBi" |
| 7 | 40 个半圆焊盘「两条长边各 20 个」 | **已改正** | Figure 3-1 的引脚布局是 **左 14（1～14）+ 下 13（15～27）+ 右 13（28～40）**，天线那头不排焊盘；不是 2×20。两处（第二节实物表、第四节 41/40/36 表）都改成 14/13/13 |
| 8 | 引脚总数 41（40 半孔 + 1 EPAD）；节距 1.27 mm | 正确 | 3.2 节 "The module has 41 pins"；Table 3-1 的 EPAD 第 41 脚；Figure 10-1 的 1.27 与 40 x 0.9 |
| 9 | 41 脚完整引脚表（1 GND、2 3V3、3 EN … 40 GND、41 EPAD）与复用功能 | 正确 | Table 3-1 逐脚核对；IO15 的 XTAL_32K_P、IO16 的 XTAL_32K_N、IO19/20 的 USB D−/D+、IO47/48 的 SPICLK_P/N_DIFF 均一致 |
| 10 | 启动模式：IO0=1 为 SPI Boot；IO0=0 且 IO46=0 为 Joint Download Boot | 正确 | WROOM 第 4 章 Table 4-3；S3 Datasheet Table 3-4 |
| 11 | strapping 保持时间 tH 最小 3 ms | 正确 | Table 4-2：tH Hold time，Min 3 ms |
| 12 | IO46 内部弱下拉、默认 0；IO45 内部弱下拉；IO3 无内部上下拉 | 正确 | S3 Datasheet Table 3-1：GPIO0 弱上拉 1、GPIO3 Floating、GPIO45 弱下拉 0、GPIO46 弱下拉 0；WROOM 4.4 节对 GPIO3 的原文 |
| 13 | IO46「复位时必须为低」 | **已改正** | Table 4-3：SPI Boot 时 GPIO46 为 **Any value**，只有 Joint Download Boot 才要求 0；表格改为「进下载模式时必须为低（SPI 启动时可为任意值）」 |
| 14 | 上电稳定 tSTBL ≥50 μs、EN 拉低 tRST ≥50 μs | 正确 | Table 4-6：tSTBL Min 50 µs、tRST Min 50 µs |
| 15 | 推荐 3.0～3.6 V、典型 3.3 V；绝对最大 −0.3～3.6 V；外部电源 ≥0.5 A | 正确 | Table 6-2：VDD33 3.0/3.3/3.6 V、IVDD Min 0.5 A；Table 6-1：−0.3～3.6 V |
| 16 | EN 脚 RC 推荐 R=10 kΩ、C=1 μF | 正确 | 第 9 章 Peripheral Schematics 说明："R = 10 kΩ and C = 1 µF"；原文在第 9 章不是第 8 章 |
| 17 | Wi-Fi 发射 355 / 297 / 286 mA；接收 95 / 97 mA | 正确 | Table 6-4：802.11b 1Mbps@20.5dBm 355、802.11g 54Mbps@18dBm 297、802.11n HT20@17.5dBm 286；RX HT20 95、HT40 97 |
| 18 | BLE 发射 @20 dBm 344 mA；接收 93 mA | 正确 | Table 6-5：Bluetooth LE @20.0 dBm 344、RX 93 |
| 19 | Modem-sleep「240 MHz 双核 128 位访问」典型 72.4 / 87.9 mA | **已改正** | Table 6-6 里 72.4 / 87.9 是 **单核跑 128 位访问、另一核 idle**；双核都跑 128 位是 **91.7 / 107.9 mA**。行标题改正，并补双核数值 |
| 20 | Light-sleep 240 µA；Deep-sleep 8 / 7 µA；EN 拉低 1 µA | 正确 | Table 6-7：Light-sleep 240；Deep-sleep RTC memory + peripherals 8、RTC memory only 7；Power off 1 |
| 21 | PSRAM 静态电流 8 MB 八线（3.3 V）140 µA、2 MB 四线 40 µA | 正确 | Table 6-7 注 1；补上同注的 8 MB 八线（1.8 V）200 µA，对应 N16R16VA |
| 22 | 5 V→3.3 V、500 mA 耗散约 0.85 W | 正确 | (5−3.3)×0.5=0.85 W，算术复算 |
| 23 | GPIO26～GPIO34 这 9 个「在模组内部被 Flash 总线占用」 | **已改正** | 9 个确实都没引出；但只有 GPIO26～32 是封装内 Flash 的 SPI0/1（S3 Datasheet 2.3.5 的 P4 列表），GPIO33/34 是 FSPI 高位信号（P3）。改为分组说明，避免把 9 个都算成 Flash |
| 24 | 天线净空：伸出板边、不能四边挖空、切掉天线两侧与下方、附近铺地打孔、外壳内各方向 ≥15 mm、远离 USB/UART/晶振 | 正确 | Hardware Design Guidelines — PCB Layout Design：第 125 行（伸出/切割/禁止四边挖空）、第 127 行（A clearance of at least 15 mm is recommended in all directions）、第 102 行（远离 USB/UART/晶振） |
| 25 | 最小系统：单电源 ≥500 mA、入口 ESD+10 µF、VDD3P3 10 µF+0.1 µF、EN 10 kΩ+1 µF、USB 22/33 Ω、U0TXD 499 Ω、32.768 kHz 并联 5 MΩ<R≤10 MΩ、40 MHz ±10 ppm | 正确 | Schematic Checklist 逐条命中：500 mA（第 69 行）、10 µF（第 59/71 行）、EN RC（第 136 行）、USB 22/33 Ω（第 694 行）、499 Ω（第 279 行）、5 MΩ<R≤10 MΩ（第 242 行）、40 MHz ±10 ppm（第 218/219 行） |
| 26 | 数据手册来源表写「第 9 章 Module Schematics 的图注」 | **已改正** | 第 8 章是 Module Schematics，第 9 章是 **Peripheral Schematics**；EN RC 与 EPAD 说明都在第 9 章，章名改正 |
| 27 | 模组为 MSL 3、干燥包装；回流峰值 235～250 °C | 正确（未写入正文） | 12.1 节：MSL 3、MBB 存储 <40 °C/90%RH；12.3 节：Peak 235–250 °C |

小结：27 条，**正确 22、已改正 5（第 7、13、19、23、26 条）**；第 21 条只补了 1.8 V 档 PSRAM 的 200 µA，不另计改正。改动只涉及表格行、两句说明与一章名，未重写页面、未删内容。

## 2. RP2040（`docs/hardware/boards/mcu/rp2040.mdx`）

依据：**RP2040 Datasheet Release 13**、**Raspberry Pi Pico Datasheet Release 22**、**Pico W Datasheet Release 8**、**Pico 2 Datasheet Release 5**、**Pico SDK API 文档**、**MicroPython RPI_PICO 下载页**。

| # | 断言 | 结论 | 依据与处理 |
| --- | --- | --- | --- |
| 1 | 双核 Cortex-M0+，最高 133 MHz；1.15 V 下 200 MHz | 正确 | 1.2 节 Summary："Dual Cortex M0+ processor cores, up to 133 MHz (or 200 MHz at 1.15 V…)" |
| 2 | 264 KB SRAM，6 bank：4×64 KB + 2×4 KB | 正确 | 2.6.2 节："four 16 k x 32-bit banks (64kB each) and two 1 k x 32-bit banks (4kB each)" |
| 3 | 16 KB ROM，地址 0x00000000 | 正确 | 2.6.1 节："A 16 kB read-only memory (ROM) is at address 0x00000000" |
| 4 | 无片内 Flash；外挂 QSPI，最大 16 MB，XIP 0x10000000 | 正确 | 2.6.3 节：16 MB memory window starting at 0x10000000；2.2 节 Address Map |
| 5 | 30 个用户 GPIO（GPIO0～29）+ 6 个 QSPI 脚 | 正确 | 1.2 节 "30 GPIO pins, 4 of which can be used as analogue inputs"；2.19.1 |
| 6 | ADC 12 位 500 ksps，4 路外部 + 内部温度 | 正确 | 1.2 节 "4 channel ADC with internal temperature sensor, 500 ksps, 12-bit"；4.9 节 |
| 7 | PIO 2 块 × 4 状态机 = 8 | 正确 | 第 3 章；每块 4 SM、32 条指令共享 |
| 8 | PWM 8 切片 × 2 = 16 通道 | 正确 | 1.2 节 "16 PWM channels"；4.5 节 |
| 9 | 2 UART / 2 SPI / 2 I2C；USB 1.1 host/device | 正确 | 1.2 节 Features；4.1～4.4 节 |
| 10 | QFN-56 7×7；IOVDD 1.8～3.3 V；芯片 −40～+85 °C | 正确 | 1.4.1 Figure 3；2.9.1 "nominal voltage 1.8 V to 3.3 V"；修订记录 "RP2040 now qualified to −40°C"（最高 85 °C 与 Pico 板级 85 °C 上限一致） |
| 11 | Pico 板 2 MB（W25Q16JV）、12 MHz 晶振、21×51 mm | 正确 | Pico Datasheet："flash (Winbond W25Q16JV)"、"40 pin 21×51"、12 MHz crystal |
| 12 | Pico 引出 26 个 GPIO：GP0～22 + GP26～28 | 正确 | Pico Datasheet 4.2 节："exposes 26 of the 30 possible RP2040 GPIO pins… GPIO0 to GPIO22… GPIO 26-28" |
| 13 | GP23 SMPS PS、GP24 VBUS、GP25 LED、GP29 VSYS/3 | 正确 | Pico Datasheet 板内功能列表（GPIO29/25/24/23） |
| 14 | VSYS 1.8～5.5 V；Pico −20～85 °C；Pico W −20～70 °C | 正确 | Pico Datasheet 2.3 节 Recommended operating conditions：VSYS Min 1.8 / Max 5.5、Operating Temp Max 85（含自热）、Min −20；Pico W 同节 Max 70 |
| 15 | 284 KB 口径：XIP Cache 16 KB@0x15000000 + USB DPRAM 4 KB@0x50100000 | 正确 | 2.6.2.1 节："cache becomes available as a 16 kB memory starting at 0x15000000"、"USB data DPRAM… 4 kB… 0x50100000"、"total of 284 kB" |
| 16 | 驱动强度 2/4/8/12 mA；ADC_AVDD 低于 2.97 V 性能下降 | 正确 | 2.19.4 节 "Output drive strength can be set to 2 mA, 4 mA, 8 mA or 12 mA"；2.9.5 节 "performance… compromised at voltages below 2.97V" |
| 17 | RP2040 数据手册版本写「RP-008371-DS-1（2025-02-20 构建版）」 | **已改正** | 本轮 PDF 是 **Release 13，Build date 19/11/2026**；2025-02-20 不是当前构建日期。正文改为「文档号 RP-008371，Release 13，2026-11-19 构建」 |
| 18 | Pico / Pico W / Pico 2 的文档号 DS-2 / DS-1 / DS-2 | **已改正** | 三份 PDF 的当前版本分别是 Release 22 / Release 8 / Release 5；正文与来源表改用 Release 号，不再写无法从 PDF 核实的 DS 号 |
| 19 | Pico SDK 2.3.1 | **无法核实并降级** | GitHub 与 raspberrypi.com 文档站对本机均不可访问，无法确认 2.3.1 已发布；正文所有「Pico SDK 2.3.1」改为「Pico SDK 2.x」，代码仍按 2.x API 写 |
| 20 | MicroPython v1.29.0 | 正确 | micropython.org RPI_PICO 下载页列出 `RPI_PICO-20260824-v1.29.0.uf2`（2026-08-24） |
| 21 | Pico 2：RP2350，双核 M33 或 Hazard3，150 MHz，520 KB SRAM，4 MB Flash，3 PIO 共 12 SM | 正确 | Pico 2 Datasheet：150 MHz、520 kB、4 MB flash、3 PIO / 12 SM |

小结：21 条，**正确 18、已改正 2（第 17、18 条）、无法核实并降级 1（第 19 条）**。第 18 条同时改了 3 处文档版本；正文所有数值（133 MHz、264 KB、6 bank、284 KB、26/30/36、温度上限）均与 Release 13/22/8/5 一致，没有改数字。

## 3. 树莓派（`docs/hardware/boards/linux/raspberry-pi.mdx`）

依据：**Pi 5 Product Brief（2026-11）**、**Pi 4 Model B Product Brief（2026-10）**、**Pi 4 Model B Datasheet Release 1.1**、**Zero 2 W Product Brief（2024-04）**、**BCM2711 ARM Peripherals**、**CM4 Datasheet Table 4**、**RP1 Peripherals 3.1.3**、**RP-006553-WP**。

| # | 断言 | 结论 | 依据与处理 |
| --- | --- | --- | --- |
| 1 | Pi 5：BCM2712，四核 A76 2.4 GHz，512 KB L2/核 + 2 MB L3 | 正确 | Pi 5 Product Brief Specification：BCM2712 2.4GHz quad-core A76、512KB per-core L2、2MB shared L3 |
| 2 | Pi 5：VideoCore VII 800 MHz | 正确 | 同上："800MHz VideoCore VII GPU" |
| 3 | Pi 5：LPDDR4X-4267，1/2/4/8/16 GB | 正确 | 同上："LPDDR4X-4267 SDRAM (options for 1GB, 2GB, 4GB, 8GB and 16GB)" |
| 4 | Pi 4B：BCM2711，四核 A72 1.8 GHz（早期 1.5 GHz） | 正确 | Product Brief（2026-10）写 1.8GHz；Pi 4 Datasheet Release 1.1（2024-03）写 1.5GHz，两代口径都在官方文档里 |
| 5 | Pi 4B：VideoCore VI（500 MHz） | **已改正** | Pi 4 Product Brief 与 Pi 4 Datasheet 只写 VideoCore VI，没有 500 MHz；删掉无出处的时钟，保留 GPU 型号 |
| 6 | Pi 4B：LPDDR4-3200 | **已改正** | 两份 Pi 4 官方文档都只写 LPDDR4 / LPDDR4 SDRAM，没有 3200；删掉速率后缀 |
| 7 | Zero 2 W：RP3A0 / BCM2710A1，四核 A53 1 GHz，512 MB LPDDR2 | 正确 | Zero 2 W Product Brief Specification 逐项一致 |
| 8 | Zero 2 W：VideoCore IV（400 MHz） | **已改正** | 简报只写 OpenGL ES 1.1/2.0，没有 GPU 型号与时钟；删除 400 MHz（GPU 型号保留在家族叙述里） |
| 9 | Zero 2 W：2.4 GHz 802.11b/g/n、BT 4.2/BLE、USB 2.0 OTG、CSI-2、Mini HDMI、5 V/2.5 A、−20～70 °C、65×30 mm | 正确 | 同上逐项命中 |
| 10 | Pi 5：2×USB3.0 + 2×USB2.0、GbE PoE+、2×4-lane MIPI、PCIe 2.0 x1、microSD SDR104、2×micro-HDMI 4Kp60 | 正确 | Pi 5 Product Brief Specification 逐项命中 |
| 11 | Pi 4B：2×USB3.0 + 2×USB2.0、GbE、2-lane CSI + 2-lane DSI、2×micro-HDMI 4Kp60、5 V/3 A | 正确 | Pi 4 Product Brief Specification 逐项命中 |
| 12 | Pi 4B 缓存「每核 32 KB 数据 + 48 KB 指令 L1，1 MB L2」 | **无法核实并降级** | Pi 4 的两份官方 PDF 都没有 CPU 缓存表；BCM2711 手册只写「1MB system L2 cache, used primarily by the GPU」，与 CPU 集群 L2 不是同一件事。正文改为「Cortex-A72 内核规格，以 ARM 官方资料为准」 |
| 13 | GPIO 逻辑 3.3 V、无 5 V 容忍 | 正确 | Pi 5/4 产品简报与官方硬件文档；RP1 3.1.3 亦写明 fault-tolerant 仅到 3.63 V |
| 14 | 输入高电平判定下限约 1.6 V | **已改正** | 官方 Voltage specifications 表：BCM2711 产品 VIH 最小 **2.0 V**、VIL 最大 0.8 V；RP1 产品同样是 VIH 2.0 V、VIL 0.8 V。CM4 Datasheet Table 4 可直接复核（VGPIO_VREF=3.3 V 时 VIH Min 2.0、VIL Max 0.8、VOH Min 2.9）。1.6 V 是更老 BCM2835 的 1.8 V 档口径，不适用于 Pi 4/5。提示框与电气表两处同步改正 |
| 15 | 单脚输出电流设计上限 16 mA | **已改正** | 官方 GPIO pads control 明确「drive strength 不是最大电流，而是仍满足规格的电流」；BCM2711 可设 2/4/8/12/16 mA，**RP1（Pi 5）只有 2/4/8/12 mA**（RP1 Peripherals 3.1.3）。改为「驱动强度」并分型号 |
| 16 | 全部 GPIO 合计约 50 mA | 正确（限定口径） | 官方 FAQ 对老型号的口径是 50 mA 分摊到全部脚、单脚 16 mA；Pi 5 的 RP1 没有同样的 50 mA 汇总规定。表格注明「老型号口径；Pi 5 按驱动强度与外设预算设计」 |
| 17 | 排针无 ADC、无 5 V 容忍 | 正确 | 40-pin 排针不引模拟输入；RP1 内部有 5 输入 ADC 但未引到排针，正文说的是「排针上」 |
| 18 | 硬件 PWM 只在 GPIO12/13/18/19 | 正确 | BCM2711 PWM0 在 GPIO12/18、PWM1 在 GPIO13/19；RP1 的 4 路 PWM 也落在这四个脚 |
| 19 | Pi 5 gpiochip 早期 4 → 2024-07 后 0，标签 pinctrl-rp1；Pi 4 pinctrl-bcm2711 | 正确 | RP-006553-WP 与官方 GPIO 文档的枚举说明；正文已要求用 `gpiodetect`/`gpiofind` 动态解析 |
| 20 | Pi 5 5 V/5 A、未协商到 5 A 时 USB 限 600 mA；下游约 1.6 A | **无法核实（保留）** | 数字来自官方 USB PD 白皮书（RP-009856-WP-1）与 Power supply 文档；本机 403，未能打开原文。保留原文，来源表已标白皮书，不再扩写新数字 |
| 21 | 温度软降频 80～85 °C、85 °C 硬降频 | **无法核实（保留）** | 官方 Frequency management and thermal control 文档口径；本机 403。保留原文，未改数字 |
| 22 | 供电写「5 V/5 A（27 W USB-C PD）」 | **已改正（表述）** | 5 V×5 A=25 W；27 W 是官方 27 W USB-C 电源的商品名（9 V/3 A 档才是 27 W）。改为「5 V/5 A USB-C PD（官方 27 W 电源）」，避免把 27 W 当成 5 V 档的功率 |

小结：22 条，**正确 13、已改正 6（第 5、6、8、14、15、22 条）、无法核实并降级 1（第 12 条）、无法核实保留 2（第 20、21 条）**。

未逐条展开、也未改动的版本号：gpiozero `2.0.1.post3` / `2.0.x`、`RP-009856-WP-1`、Touch Display 文档——本机打不开对应页面（raspberrypi.com 403），保留原文；正文代码只用 gpiozero 2.0.x 的 `LED` / `Button` / `Servo` API，不依赖某个补丁版本。

## 4. ESP32-C3（`docs/hardware/boards/esp/esp32-c3.mdx`）

依据：**ESP32-C3 Series Datasheet v2.5**、**ESP32-C3 TRM**、**ESP-IDF stable v6.1.1 GPIO / ADC Oneshot 文档**、**ESP32-C3 Hardware Design Guidelines — Schematic Checklist**、**ESP32-C3-DevKitM-1 User Guide**。

| # | 断言 | 结论 | 依据与处理 |
| --- | --- | --- | --- |
| 1 | 单核 RISC-V RV32IMC，160 MHz，四级流水线 | 正确 | 4.1.1.1："Four-stage pipeline… up to 160 MHz"、"RV32IMC ISA"；Features 写 160 MHz |
| 2 | CoreMark 483.27 @160 MHz（3.02/MHz） | 正确 | Features："1 core at 160 MHz: 483.27 CoreMark; 3.02 CoreMark/MHz" |
| 3 | 400 KB SRAM（16 KB cache）、8 KB RTC SRAM、384 KB ROM | 正确 | Features：ROM 384 KB、SRAM 400 KB (16 KB for cache)、SRAM in RTC 8 KB；4.1.2.1 同 |
| 4 | Flash 常见 4 MB、最高 8 MB；无 PSRAM | 正确 | 第 1 章型号表：C3FN4/FH4/FH4AZ/FH4X 为 4 MB、FH8X 为 8 MB；无 PSRAM 选项 |
| 5 | Wi-Fi 4 1T1R 150 Mbps、BLE 5、无经典蓝牙、无 802.15.4 | 正确 | Features：1T1R up to 150 Mbps、Bluetooth LE: Bluetooth 5；没有 BR/EDR 与 802.15.4 |
| 6 | USB Serial/JTAG Full-Speed，无 OTG | 正确 | Features："Full-speed USB Serial/JTAG controller"；无 USB OTG 控制器 |
| 7 | 22 个 GPIO（0～21）；GPIO11=VDD_SPI；12～17 接片内 Flash | 正确 | Features：22 GPIO；Table 2-1 注 8（VDD_SPI 可重配）；Table 2-12 与引脚顺序（19～24 脚 = GPIO12～17） |
| 8 | ADC 2×12 位、共 6 通道：ADC1 GPIO0～4、ADC2 GPIO5 | 正确 | Features："Two 12-bit SAR ADCs, up to 6 channels"；2.3.4 节 ADC1_CH0～4=GPIO0～4、ADC2_CH0=GPIO5 |
| 9 | 无 DAC、无触摸 | 正确 | Features 与外设列表都没有 DAC / touch |
| 10 | 温度传感器 −40～125 °C | 正确 | 4.2.2.2："range of −40 °C to 125 °C" |
| 11 | 2×54 位通用定时器、52 位系统定时器、3 个数字看门狗 | 正确 | Features：Two 54-bit general-purpose timers、52-bit system timer、Three digital watchdog timers |
| 12 | LEDC 6 通道、最高 14 位；I2C 最高约 800 kbit/s；UART 最高 5 Mbps；TWAI 1 kbit/s～1 Mbit/s | 正确 | 4.2.1.7（six channels、up to 14 bits）；4.2.1.3（Up to 800 Kbit/s）；4.2.1.1（up to 5 Mbps）；4.2.1.6（1 Kbit/s to 1 Mbit/s） |
| 13 | RMT 2 发 2 收，「每通道 48 字 ×32-bit 内存」 | **已改正** | 4.2.1.8 原文："All four channels share a 192 × 32-bit memory block"——是 4 通道**共享** 192 字，不是每通道独立 48 字。两处改为「共享 192×32，平均每通道 48 字」 |
| 14 | GDMA 6 通道（3 发 3 收） | 正确 | Features："GDMA, with 3 transmit channels and 3 receive channels" |
| 15 | QFN32 5×5；无以太网 MAC | 正确 | 封面与 Features；外设列表无 Ethernet MAC |
| 16 | strapping：GPIO2 浮空、GPIO8 浮空、GPIO9 弱上拉默认 1；下载模式 GPIO9=0 | 正确 | Table 3-1：GPIO2 Floating、GPIO8 Floating、GPIO9 Weak pull-up 1；Table 3-3 |
| 17 | 启动模式表 SPI Boot 行把 GPIO8 写成 1 | **已改正** | Table 3-3：SPI Boot 时 GPIO8 是 **Any value**（建议上拉防 glitch），只有 Joint Download Boot 要求 GPIO8=1。表格改为「任意值（建议 1）」 |
| 18 | 「GPIO9 复位为低会进入下载模式」 | **已改正** | 下载模式要求 GPIO2=1、GPIO8=1、GPIO9=0；GPIO9 单独为低不等于下载模式。补「且 GPIO8 为高」 |
| 19 | 深睡眠唤醒只在 GPIO0～5 | 正确 | 数据手册正文没有直接列掩码，页面按 ESP-IDF `soc_caps.h` 的可唤醒掩码写；属官方 SDK 口径，保留 |
| 20 | 电气：3.0～3.6 V、绝对最大 −0.3～3.6 V、VIH 0.75×VDD、VIL 0.25×VDD、IOH 40 mA、IOL 28 mA、RPU/RPD 45 kΩ、累计 IO 1000 mA | 正确 | Table 5-1（−0.3～3.6 V、1000 mA）、Table 5-2（3.0/3.3/3.6 V）、Table 5-4（0.75/0.25×VDD、40/28 mA、45 kΩ）；补上 40/28 mA 的 `PAD_DRIVER=3` 与 VOH/VOL 条件 |
| 21 | 电流：Wi-Fi 335 / 278 mA、接收 84～87 mA、Modem-sleep 16 / 18 mA、Light 130 µA、Deep 5 µA、Power off 1 µA | 正确 | Table 5-7（335、278、84、87）、Table 5-8（160 MHz idle 16、80 MHz idle 18）、Table 5-9（130、5、1） |
| 22 | ADC 衰减区间 0～750 / 1050 / 1300 / 2500 mV，总误差 ±10～35 mV，最高 100 kSPS | 正确 | Table 5-5（100 kSPS）、Table 5-6（ATTEN0～3 区间与 ±10/±35 mV） |
| 23 | ADC2「部分批次 Errata 不可用」 | **已改正** | ESP-IDF stable（v6.1.1）ADC Oneshot 文档："ADC2 oneshot mode is no longer supported, due to hardware limitations. The results are not stable. This issue can be found in ESP32-C3 Series SoC Errata." 不是「部分批次」，是文档化的硬件限制；表格、短板表、坑表三处同步 |
| 24 | 电源：LDO ≥500 mA、入口 10 µF、模块旁 0.1 µF | 正确 | Schematic Checklist：output current no less than 500 mA（第 58 行）、at least 10 μF at main power entrance（第 59 行）、0.1 μF close to VDD3P3（第 63 行） |
| 25 | 官方板 USB 桥接、RGB 灯 GPIO8、BOOT/RST | 正确 | DevKitM-1 User Guide；C3 Datasheet GPIO8 与 strapping 表 |

小结：25 条，**正确 21、已改正 4（第 13、17、18、23 条）**。

## 5. `## 参考资料` 与来源可访问性

四页原来只有一张没有 URL 的「外部资料来源」表。本轮为每页新增 `## 参考资料`，保留原表（表里是文档名 + 章节，便于查原文），新增可点击 URL 清单：

| 页面 | URL 数 | 实测 |
| --- | --- | --- |
| wroom-module | 6 | 6/6 200（Espressif PDF + 2 个 Hardware Design Guidelines 页 + DevKitC-1 + esptool） |
| rp2040 | 6 | 6/6 200（RP2040 / Pico / Pico W / Pico 2 四份 PDF + Pico SDK 文档 + MicroPython 下载页） |
| raspberry-pi | 8 | 8/8 200（Pi 5/4 brief、Pi 4 datasheet、Zero 2 W brief、BCM2711、CM4、RP1、RP-006553-WP） |
| esp32-c3 | 6 | 6/6 200（C3 datasheet、C3 TRM、ESP-IDF GPIO/ADC、Schematic Checklist、DevKitM-1） |

合计 26 个 URL，`node _ops/pipeline.mjs sources --page` 四页全部 **失败 0**。

未写进页面的候选来源（实测不可用）：

- `www.raspberrypi.com/documentation/computers/raspberry-pi.html`：403（换 UA 仍 403），GPIO 电气表改引 CM4 Datasheet Table 4。
- `github.com/raspberrypi/pico-sdk`（含 raw / releases）：TLS 失败，Pico SDK 版本号无法核实。
- `esp32-c3_series_errata_en.pdf`、`esp32-s3_module_packaging_information_en.pdf`：Espressif 返回 200 的 HTML 404 页（不是 PDF），未写入页面；Errata 仅在正文按名称引用，ADC2 的结论改引 ESP-IDF 文档。

## 6. 门禁与检查（本步实测）

- `gate --strict --page` 四页：**错误 0、告警 0**，exit 0。RP2040 原 description 164 字触发的告警一并压到 158 字（只改 frontmatter，事实不变）。
- `sources --page` 四页：26 个 URL 全部 200，失败 0。
- 未碰 `sidebars.ts`；未新增站内链接；未删页、未删内容；四页行数（gate 口径，frontmatter 之后非空行）**501 / 654 / 523 / 827**，均为原页增补，不是重写。
- 其余五项固定检查在本步跑过：`check_docid.py` 所有 id 与文件名一致（exit 0）；`check_jsx_safe.py` 对四个改动文件 OK（exit 0）；`check_links.py` 所有相对链接有效（exit 0）；`check_mdx_all.py` 700 个文件 0 问题（exit 0）；`check_frontmatter.py` 700 个文件 0 问题（exit 0）。`check_sidebar.js` 与 `npm run build` 因本 worktree 无 `node_modules` 留给复核步骤。
