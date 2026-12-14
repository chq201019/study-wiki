# 第 21 轮校验线 V：逐条核对记录

- 分支：`kettu/session-c92b70-verify-13`（worktree `kettu-session-c92b70-ver-a6ef7825`）
- 范围：round-021.json 分给 V 线的 4 项（第 20 轮新建/扩写、首次过 V）
- 资料口径：芯片数据手册/参考手册/Errata、厂商 App Note、语言与框架官方文档、标准原文、内核文档；不认博客与百科
- 方法：PDF 用 `pdftotext -layout` 抽文本，HTML 用 `web_fetch` 逐页打开；每条断言记「型号 + 文档 + 章节/表号」
- 结论口径：正确 / 已改正 / 无法核实并降级表述

| 页面 | 断言 | 正确 | 已改正 | 无法核实并降级 |
| --- | --- | --- | --- | --- |
| docs/course/l4-peripherals/i2c-spi-uart.mdx | 98 | 91 | 7 | 0 |
| docs/course/l4-peripherals/adc-dac.mdx | 99 | 97 | 2 | 0 |
| docs/hardware/audio-codec/01-codec-chip.mdx | 128 | 119 | 8 | 1 |
| docs/hardware/audio-codec/02-codec-driver.mdx | 104 | 102 | 2 | 0 |
| 合计 | 429 | 409 | 19 | 1 |

> 表中的「断言」是逐条列出、逐条给结论的可核查事实（数值、公式、寄存器位、API 名、章节/表号、命令），不是全文句数。改动的数字都能回指到下面的「型号 + 文档 + 章节/表号」。

## 零、资料版本

- TI TLV320AIC3104：SLAS510G（2007-03 首版，2021-02 修订），本地 PDF 3.19 MB，`pdftotext` 后 449 KB。
- Espressif ESP32-S3 Series Datasheet v2.2，本地 PDF 1.10 MB，抽文本 259 KB。
- ST RM0008 Rev 21，本地 PDF 13.1 MB，抽文本 3.67 MB。
- TI SLVA689（I2C Bus Pullup Resistor Calculation），本地 PDF 383 KB。
- Microchip MCP4725 DS22039，本地 PDF 1.53 MB。
- ESP-IDF v6.1.1 文档（stable 对应 v6.1.1）：I2C / SPI Master / UART / ADC 概览 / ADC oneshot / ADC continuous / ADC calibration / I2S（ESP32）；另取 `v6.1.1` 源码 `soc_caps.h`。
- Linux 内核 7.4.0-rc6 文档（ASoC overview / machine / DAPM）与 `torvalds/linux` master 的 `soc.h`、`soc-core.c`、`simple-card.yaml`、`simple-card-utils.c`、`ti,tlv320aic3x.yaml`、`tlv320aic3x.c`、`tlv320aic3x-i2c.c`。
- ESP-ADF：README（master 与 release/v2.x 分支说明）、v3 Get Started、v2.x API Reference（audio_pipeline / streams / audio_hal）。

## 一、i2c-spi-uart（98 条）

依据：ESP-IDF v6.1.1 I2C/SPI Master/UART 文档；ESP32-S3 数据手册 v2.2 §4.2.1.1、§4.2.1.2、§4.2.1.5、表 2-2、表 5-4；RM0008 Rev 21 §25.3.1、§27.3.5 表 193/194；TI SLVA689 表 2-1。

| # | 断言组 | 依据（型号 + 文档 + 章节/表号） | 条数 | 结论 |
| --- | --- | --- | --- | --- |
| P1-1 | START/STOP 的电平定义、7 位地址 + 读写位、0x3C→0x78/0x79、ACK 由接收方拉低、最后字节回 NACK、`i2c_master_transmit_receive()` 不插 STOP | ESP-IDF I2C 文档「I2C Master Write and Read」；AIC3104 SLAS510G §10.5.1（I2C 时序）作旁证 | 10 | 正确 |
| P1-2 | 开漏/线与、R_min=(3.3−0.4)/3 mA≈967 Ω、t_r=0.8473RC、400 kHz 300 ns / 100 kHz 1000 ns、50/100/200 pF 的 R_max 与实选值、400 pF 无合规解 | TI SLVA689 表 2-1 与式 (1)～(6)；算术复算 | 12 | 正确 |
| P1-3 | S3 内部弱上拉 45 kΩ（典型）、IDF 说「不够强、推荐外接」 | ESP32-S3 DS v2.2 表 5-4（RPU 45 kΩ）；ESP-IDF I2C 文档 `enable_internal_pullup` 注 | 3 | 正确 |
| P1-4 | 时钟延展可到 12 ms、`scl_wait_us` 设上限、多主仲裁靠开漏线与、同地址冲突与 PCA9548A | ESP-IDF I2C 文档 `scl_wait_us` 段；I2C 规范（多主仲裁） | 4 | 正确 |
| P1-5 | 新驱动两层句柄；`i2c_master_bus_config_t` 的 port/SDA/SCL/clk_source/glitch_ignore_cnt/enable_internal_pullup；`i2c_device_config_t` 的 7 位地址与 scl_speed_hz；`i2c_master_transmit` / `transmit_receive` 超时单位 ms | ESP-IDF I2C 文档「Resource Allocation」「I2C Master Write/Read」与 API Reference | 8 | 正确 |
| P1-6 | `i2c_master_probe()` 要求 SDA/SCL 有上拉，超时先查上拉 | ESP-IDF I2C 文档「I2C Master Probe」Important | 2 | 正确 |
| P1-7 | SPI 四线分工、CS 点名、S3 的 SPI2 6 根 CS / SPI3 3 根、SPI2 支持 8 线、SPI3 只到 4 线、主机 80 MHz、从机 60 MHz | ESP32-S3 DS v2.2 §4.2.1.5（SPI2：6 CS、1/2/4/8 线半双工 80 MHz；SPI3：3 CS、1/2/4 线；从机 60 MHz） | 8 | 已改正 1 条（原文把「1/2/4/8 线」同时套在 SPI2/SPI3 上） |
| P1-8 | CPOL/CPHA 四模式表、RM0008 原文「CPOL 决定空闲电平，CPHA 置位时第二个边沿采样」 | RM0008 Rev 21 §25.3.1 | 6 | 正确 |
| P1-9 | 事务五阶段、Command 0～16 位、Address 0～32 位、`length` 单位是位、`command_bits=0` 时无 Command 相 | ESP-IDF SPI Master 文档「SPI Transactions」「Command and Address Phases」 | 7 | 正确 |
| P1-10 | GPIO 矩阵 40 MHz 及以下与 IO_MUX 相同、20+8n/F 的说明、8 MHz 下 1/16/64 字节的 26/41/89 µs、16 字节有效速率 | ESP-IDF SPI Master 文档「GPIO Matrix and IO_MUX」「Transaction Duration」；算术复算 | 6 | 已改正 2 条（「40 MHz 以下」→「及以下」；16 字节 490→390 KB/s，并注明文档该行与 41 µs 不自洽） |
| P1-11 | DMA 缓冲在 DMA 可访问内部内存、32 位对齐、长度 4 字节倍数；半双工不支持同时读写；三线 SPI 要 `SPI_DEVICE_HALFDUPLEX` | ESP-IDF SPI Master 文档「Write and Read Phases」与半双工 Note | 5 | 正确 |
| P1-12 | UART 帧结构、8N1 10 位、9600/115200/460800/921600 的位时间与帧时间、9.5 位累积、半位 5.26%、RM0008 3.03～4.375% | 算术；RM0008 §27.3.5 表 193/194（3.75/4.375、3.41/3.97、3.33/3.88、3.03/3.53） | 9 | 已改正 1 条（5～9 位数据 → 5～8 位，并注明 ESP32 UART 只支持 5～8 位） |
| P1-13 | RTS 阈值示例 122、`UART_HW_FIFO_LEN`、RX 环形缓冲要大于 FIFO、XON 0x11 / XOFF 0x13 | ESP-IDF UART 文档「Set Communication Parameters」「Set hardware flow control」「Software Flow Control」 | 5 | 正确 |
| P1-14 | RS-485 半双工：RTS 由驱动在发送前拉高、发完拉低，DTR 由硬件直接控制；要关硬件流控 | ESP-IDF UART 文档「Overview of RS485 Specific Communication Options」 | 3 | 正确 |
| P1-15 | S3 有 2 个 I2C、4 个 SPI（用户可用 SPI2/3）、3 个 UART、USB Serial/JTAG 用 GPIO19/20、UART0 默认 GPIO43/44、SPI/UART 走 GDMA/UHCI | ESP32-S3 DS v2.2 §4.2.1.1、§4.2.1.2、§4.2.1.8；表 2-3 与 §2.3.5 引脚分配 | 6 | 正确（I2C 行补了「芯片最高 800 kbit/s、IDF 限 400 kHz」） |
| P1-16 | GPIO19/20 上电毛刺：各有两次高电平毛刺、每次约 60 µs；GPIO19 总时长约 3.2 ms、GPIO20 延时约 2 ms | ESP32-S3 DS v2.2 表 2-2 注 2 | 2 | 已改正 1 条（表 2-1 → 表 2-2 注 2，并补时长） |
| P1-17 | GPIO17/18 既是 UART1 默认 TX/RX，又是 ADC2_CH6/CH7；ADC2 连续 DMA 在 S3 不可用 | ESP32-S3 DS v2.2 表 2-3 / 引脚分配表；ESP-IDF ADC continuous 文档 Hardware Limitations | 2 | 正确 |

### 已改正（7 条）

1. 上拉表标题「按 100 pF 的总线电容算」与表内 50/100/200 pF 三行矛盾 → 「按不同的总线电容算（t_r 都用 0.8473RC 反推）」。
2. 「SPI2/SPI3 作为主机，2 线全双工和 1/2/4/8 线半双工都能到 80 MHz」→ 拆开：SPI2 支持 8 线（SDR 80 MHz / DDR 40 MHz），SPI3 只到 4 线；两者从机都是 60 MHz（DS v2.2 §4.2.1.5）。
3. 「40 MHz 以下与 IO_MUX 直连表现相同」→ 「40 MHz 及以下」（DS/IDF 原文是 "40 MHz or lower"）。
4. 8 MHz 事务表 16 字节「490 KB/s」→ 「390 KB/s」；并在表后注明文档该行 490.2 KB/s 与它自己的 16 B / 41 µs 不符，按微秒数引用。
5. UART 数据位「5～9 位」→ 「5～8 位」，并注明 ESP32 的 UART 只支持 5～8 位。
6. GPIO19/20 毛刺出处「表 2-1」→ 「表 2-2 注 2」，并补「每次约 60 µs、GPIO19 总时长约 3.2 ms、GPIO20 延时约 2 ms」。
7. I2C 能力行「主机 SCL 不超过 400 kHz」→ 「ESP-IDF 主机模式限 400 kHz；芯片控制器最高 800 kbit/s（受上拉强度限制）」（DS §4.2.1.2）。

### 核对后未改的关键值

- R_min = 967 Ω、t_r = 0.8473RC、50/100/200 pF 的 7.08k/3.54k/1.77k 与实选 4.7k/2.2k/1.5k 及 199/186/254 ns、400 pF 的 885 Ω < 967 Ω。
- 内部弱上拉 45 kΩ（表 5-4）、`scl_wait_us` 的 12 ms、7 位地址与 0x78/0x79、`i2c_master_probe()` 的上拉提醒。
- SPI 五阶段与 0～16/0～32 位、`length` 以位计、DMA 三条要求、半双工限制、S3 的 SPI2 6 CS / SPI3 3 CS。
- UART 8N1 10 位、四档波特率的位/帧时间、9.5 位累积与 5.26%、RM0008 表 193/194 的 3.03～4.375%、RTS 阈值 122、XON/XOFF 0x11/0x13、RTS/DTR 分工、GPIO43/44。

## 二、adc-dac（99 条）

依据：ESP-IDF v6.1.1 ADC 概览 / oneshot / continuous / calibration 文档；ESP32-S3 DS v2.2 §4.2.2.1、表 5-2、表 5-5、表 5-6；ESP-IDF v6.1.1 `soc_caps.h`；Microchip MCP4725 DS22039。

| # | 断言组 | 依据（型号 + 文档 + 章节/表号） | 条数 | 结论 |
| --- | --- | --- | --- | --- |
| P2-1 | 采样/量化、4096 格、1 LSB 0.708 mV、量化误差 ±0.35 mV、奈奎斯特 2 倍与工程 5～10 倍 | 算术；ESP-IDF ADC 概览「ADC Conversion」 | 8 | 正确 |
| P2-2 | SAR 12 次二分、转换耗时、输入源内阻、转换期间输入不能变 | 逐次逼近原理；ESP-IDF ADC 概览 | 5 | 正确 |
| P2-3 | S3 有 2 个 SAR、默认 12 位、ADC1 GPIO1～10 / ADC2 GPIO11～20、Vref 1100 mV（实际 1000～1200）、100 kSPS、DNL ±4 / INL ±8、输入 0～VDD、工作 3.0～3.6 V | ESP32-S3 DS v2.2 §4.2.2.1、表 5-2、表 5-5；ESP-IDF ADC 概览与 calibration 文档 | 12 | 已改正 1 条（「可配 9～13 位」→ S3 只接受 12 位） |
| P2-4 | 四档衰减 k≈100/75/50/25%、有效量程 850/1100/1600/2900 mV、总误差 ±5/±6/±10/±50 mV、V_data 公式、12 dB 档 1 LSB 0.708 mV、3.1 V 是经典 ESP32 不是 S3、`ADC_ATTEN_DB_11` 是旧名 | ESP32-S3 DS v2.2 表 5-6；ESP-IDF ADC 概览「ADC Attenuation」 | 12 | 正确 |
| P2-5 | 线拟合/曲线拟合两种方案、S3 只支持曲线拟合、eFuse、`ESP_ERR_NOT_SUPPORTED` 的含义、S3 用带 channel 的转换 API | ESP-IDF ADC calibration 文档「Calibration Scheme Creation」「eFuse Related Failures」「Result Conversion」 | 8 | 已改正 1 条（代码从 `adc_cali_raw_to_voltage()` 改为 `adc_cali_chan_raw_to_voltage(..., channel, ...)`；S3 文档写明前者返回 `ESP_ERR_NOT_SUPPORTED`） |
| P2-6 | 噪声来源四类、输入脚 100 nF、多次采样 | ESP-IDF ADC calibration 文档「Minimize Noise」 | 5 | 正确 |
| P2-7 | 算术平均/中值/一阶低通三段代码、四种滤波对比表、平均 N 次降 1/√N | 算术与代码语义 | 7 | 正确 |
| P2-8 | `adc_oneshot_read()` 线程安全、不能进 ISR、被占用返回 `ESP_ERR_TIMEOUT` 且结果无效、`adc_oneshot_get_calibrated_result()` | ESP-IDF ADC oneshot 文档「Read Conversion Result」「Thread Safety」与 API Note | 6 | 正确 |
| P2-9 | 连续模式 `max_store_buf_size` / `conv_frame_size`、`SOC_ADC_DIGI_RESULT_BYTES` 整数倍、`adc_continuous_parse_data()`、池满丢新数据并返回 `ESP_ERR_INVALID_STATE`、同一单元不能同时单次/连续、两个 IIR + 两个 monitor | ESP-IDF ADC continuous 文档「Resource Allocation」「Read Conversion Result」「IIR filter」「Monitor」；`soc_caps.h`（RESULT_BYTES=4、IIR=2、MONITOR=2） | 10 | 正确 |
| P2-10 | ADC2 单次 + WiFi 的互斥与 TIMEOUT、ADC2 连续 DMA 在 S3 的 Errata 与 Kconfig 强制、ADC 与 RNG | ESP-IDF ADC oneshot「Hardware Limitations」；ADC continuous「Hardware Limitations」 | 6 | 正确 |
| P2-11 | S3 没有 DAC（经典 ESP32 的 GPIO25/26 在 S3 无效） | ESP32-S3 DS v2.2 外设列表与 ESP-IDF ESP32-S3 外设目录 | 3 | 正确 |
| P2-12 | PWM+RC 的 f_c=1/(2πRC)=15.9 Hz、ΔVpp≈VDD·D(1−D)/(f·RC)=16.5 mV、1% 建立 4.6RC=46 ms、负载与分辨率 | 算术（10 kΩ、1 µF、5 kHz、50%、3.3 V） | 8 | 正确 |
| P2-13 | MCP4725 12 位单通道、DS22039 | Microchip MCP4725 DS22039 首页「12-Bit Resolution」「single channel」 | 3 | 正确 |
| P2-14 | 三点验证表与 7 行故障表 | 与前述公式/API 逐条对齐 | 6 | 正确 |

### 已改正（2 条）

1. 分辨率行「默认 12 位（4096 级），可配 9～13 位」→ 「默认 12 位；S3 的 `SOC_ADC_RTC_MIN/MAX_BITWIDTH` 都是 12，驱动只接受 12 位，9～13 位的枚举是给别的型号的」。依据：`soc_caps.h` 两行都是 12；`adc_oneshot.c` 的 `ESP_RETURN_ON_FALSE` 用这两个宏卡 bitwidth。
2. `adc_read_mv()` 里的 `adc_cali_raw_to_voltage(cali, raw, mv)` → `adc_cali_chan_raw_to_voltage(cali, ADC_CHANNEL_0, raw, mv)`，并补一句 S3 文档要求。依据：ESP-IDF ADC calibration S3 页「Result Conversion」与 `adc_cali.c` 的 `ESP_ERR_NOT_SUPPORTED` 分支。

### 核对后未改的关键值

- 850/1100/1600/2900 mV 与 ±5/±6/±10/±50 mV 的对应、12 dB 档 4400 mV 理论满量程与 0.708 mV/LSB、Vref 1100 mV/1000～1200 mV。
- 表 5-5 的 DNL ±4 / INL ±8 / 100 kSPS 及「DC 输入、外接 100 nF、25 ℃、关 WiFi」测试条件。
- `V_data = V_ref/k × data/(2^bitwidth−1)` 与 4396/4095 的算例、`ADC_ATTEN_DB_11` 旧名。
- 池溢出返回 `ESP_ERR_INVALID_STATE`、ADC2 连续 DMA 的 Errata/Kconfig、IIR 2 个 / monitor 2 个。
- PWM+RC 的 15.9 Hz、16.5 mV、46 ms；MCP4725 12 位单通道。

## 三、01-codec-chip（128 条）

依据：TI TLV320AIC3104 SLAS510G（2021-02）§10.3.1、§10.3.2、§10.3.2.5、§10.3.3.1、§10.3.7、§10.3.9、§10.5.1、§10.5.2、§13.1，表 10-1、10-9、10-13、10-15、10-17、10-20～10-25、10-31、10-43、10-44、10-46、10-48～10-51、10-58、10-72、10-102；Figure 10-1（p20）、Figure 10-2（p21）；ESP-IDF v6.1.1 I2S（ESP32）文档；ESP-ADF 文档；Linux 内核 ASoC 概览。

| # | 断言组 | 依据（型号 + 文档 + 章节/表号） | 条数 | 结论 |
| --- | --- | --- | --- | --- |
| P3-1 | 内部框图（输入选择/PGA/AGC/ADC/抽取滤波/接口/DAC/输出混音/耳放/MICBIAS/PLL）、Figure 10-1/10-2 页码、各模块寄存器归属 | SLAS510G Figure 10-1（p20）、Figure 10-2（p21）、§10.3、表 10-20～10-25/31/43/44/58 | 15 | 正确 |
| P3-2 | MCLK/BCLK/LRCK 定义、48k/16bit 的 1.536 MHz=32fS、12.288 MHz=256fS、24bit 的 2.304 MHz=48fS、384fS=18.432 MHz、256fS 原文、12 MHz→46.875 kHz | SLAS510G §10.3.3.1「need an internal audio master clock at a frequency of 256 fS(ref)」；算术 | 12 | 已改正 1 条（「慢半音」→「低约 2.3%，约 41 音分，接近半个半音」） |
| P3-3 | 式 (1) fS=CLKDIV_IN/(128Q)、式 (2) fS=PLLCLK_IN·K·R/(2048P)、Q/P/J/D/R 的寄存器位置与范围、PLL 两条约束（D=0 与 D≠0）、12.288 MHz/Q=2、12 MHz/K=8.192、44.1k/K=7.5264 | SLAS510G §10.3.3.1 与表 10-1（12 MHz 行：P=1、R=1、J=7、D=5264、44,100.3、0.0007%）；表 10-9/10-10/10-11/10-12/10-17/10-102 | 16 | 已改正 1 条（补「按式 (2) 是 44 100.0 Hz，与表 10-1 的 44 100.3 Hz 差 0.3 Hz」；并在第 9 节把代码预期输出改为 44 100.0 Hz/0） |
| P3-4 | 三线 I2S 且 PLL_IN 选 BCLK 时 CLKDIV_IN 也必须选 BCLK | SLAS510G §10.3.3.1 式 (1) 下原文 | 4 | 正确 |
| P3-5 | `mclk_multiple` 默认 256、24 bit 要选能被 3 整除的倍数（384）、ESP32 MCLK 只能用 GPIO0/1/3、APLL 可用性随芯片 | ESP-IDF v6.1.1 I2S（ESP32）文档「Clock Terminology」与 Note | 6 | 正确 |
| P3-6 | 四种音频接口的起点/排布、R9 D7:D6 编码、D5:D4 字长、TDM 的 256 时钟模式/R10 偏移/R8 D5 高阻、建议左对齐或 DSP | SLAS510G §10.3.2、§10.3.2.5、表 10-15 | 12 | 已改正 1 条（补「D3 只在 BCLK 为主机输出时有效」） |
| P3-7 | 两页 ×128 寄存器、R0 页选择、切页后读回 R0 是「建议」、第 1 页滤波系数 | SLAS510G §10.5.2（原文 "it is recommended"） | 5 | 已改正 1 条（「明确要求」→「建议」并引原文） |
| P3-8 | 7 位地址 0011000=0x18、写 0x30、8 位寄存器地址/8 位数据、读时序、自动递增、标准/快速模式、0.9 µs | SLAS510G §10.5.1、Figure 10-23/10-24/10-25 | 8 | 正确 |
| P3-9 | 关键寄存器速查表 22 行（R0/R1/R2/R3/R4～R6/R7/R8/R9/R10/R14/R15/R16/R17～R24/R25/R37/R38/R42/R43/R44/R51/R65/R101/R102） | SLAS510G 表 10-6～10-102 对应表 | 22 | 已改正 1 条（R14 补「D6/D3 不能同时为 1」） |
| P3-10 | 上电顺序八步、RESET 至少 10 ns、软复位清两页、初始化序列 22 个寄存器值与注释（R0/R1/R3/R2/R7/R8/R9/R10/R17/R19/R22/R15/R16/R25/R43/R44/R14/R37/R38/R42/R51/R65） | SLAS510G §10.3.1；表 10-9/10-13/10-15/10-25/10-31/10-43/10-44/10-48/10-49/10-50/10-58/10-72 | 25 | 正确（逐个值复算位域） |
| P3-11 | MICBIAS 2/2.5 V/AVDD、4 mA；PGA 0～59.5 dB/0.5 dB；输入 0～-12 dB/1.5 dB、1111 不接；DAC 0～-63.5 dB/0.5 dB；输出 0～9 dB/1 dB；输出共模 1.35/1.5/1.65/1.8 V；16 Ω 30 mW、32 Ω 15 mW | SLAS510G §10.3.7、§10.3.9、§8.3、表 10-21/10-23/10-25/10-31/10-46/10-49/10-50 | 12 | 正确 |
| P3-12 | 三个复位默认值（PGA 静音、DAC 数字音量静音、输入电平 1111）、爆音三层手段 | SLAS510G 表 10-21/10-23/10-49/10-50、§10.3.7、表 10-48/10-58 | 6 | 已改正 1 条（弱驱动是 R51/R65 的 D2；R37/R38 配 HPLCOM/HPRCOM 常量 VCM） |
| P3-13 | 采样率切换五步、R2 的 NADC/NDAC、R7 D7 的 44.1/48 族、Linux `hw_params` 与 ESP-ADF `i2s_stream_set_clk()` | SLAS510G 表 10-8、表 10-13；Linux `tlv320aic3x.c` 的 `.hw_params`；ESP-ADF v2 API | 8 | 已改正 1 条（「NDAC/NADC」→「NADC/NDAC」） |
| P3-14 | AVDD 2.7～3.6 V、DVDD 1.525～1.95 V、IOVDD 1.1～3.6 V、去耦贴近电源脚、模拟/数字地分开、散热焊盘接模拟输出驱动地、差分走线、RESET 并 1 nF | SLAS510G §8.3、§13.1、§10.3.1 | 8 | 正确 |
| P3-15 | 验证六步（I2C 扫到 0x18、读写 R0、MCLK:BCLK:LRCK=256:32:1、1 kHz 正弦、静音底噪、反复上电 20 次）、PLL Python 代码 | 算术与前述寄存器 | 8 | 已改正 1 条（代码预期输出从 0.0007% 改为 0） |

### 已改正（8 条）

1. MCLK 12 MHz 的 46.875 kHz 原写「听感是整体慢半音」→ 「低约 2.3%，约 41 音分，接近半个半音」（1200·log2(46875/48000)=−41.06 音分）。
2. 12 MHz/44.1 kHz 原写「K=7.5264 → 44 100.3 Hz，误差 0.0007%」→ 保留表 10-1 的值，但补「按式 (2) 是 44 100.0 Hz，与表 10-1 差 0.3 Hz，J/D 取值相同」。
3. 切页读回 R0 原写「数据手册明确要求」→ 「数据手册建议」，并引 §10.5.2 原文 "it is recommended"。
4. 爆音手段原写「R37/R38 让断电时输出弱驱动到 VCM」→ 改为「R51/R65 的 D2 让断电时输出弱驱动到 VCM；R37/R38 把 HPLCOM/HPRCOM 配成常量 VCM」（表 10-58 D2；表 10-43/10-44）。
5. 采样率切换表「R2 的 NDAC/NADC」→ 「NADC/NDAC」（表 10-8 的位序）。
6. TDM 的 R9 D3 补「只在 BCLK 为主机输出时有效」（表 10-15 D3 原文 "only has effect when bit clock is programmed as an output"）。
7. R14 补「D6/D3 不能同时为 1」（表 10-20 注）。
8. 第 9 节代码预期输出「12 MHz 误差 0.0007%」→ 「44 100.0 Hz、误差 0」（实跑 Python，见文末）。

### 无法核实并降级（1 条）

- 「I2S/左对齐配错时轻则音量小 6 dB 量级」没有可指认的文档出处（6 dB 是估算），改为「轻则音量明显变小」；保留可观察现象（高频发毛、全是噪声）与判据（静音接近 0、说话 ±1000 以上、DOUT 第一位是否紧贴 WCLK 边沿）。

### 核对后未改的关键值

- Figure 10-1/10-2 的页码、256 fS 原文、式 (1)(2)、Q 2～17 / P 1～8 / J 1～63 / D 0～9999 / R 1～16 的位域。
- PLL 约束（D=0：512 kHz～20 MHz、J 4～55；D≠0：10～20 MHz、80～110 MHz、J 4～11、R=1）。
- R9 的 00/01/10/11 与 16/20/24/32 bit、R10 偏移、R8 D5 高阻。
- 0x18 / 0x30 / 0.9 µs、两页 128 寄存器、自动递增。
- R3=0x11、R7=0x0A、R25=0x80、R37=0xD0、R38=0x0C、R42=0x52、R51/R65=0x09 的位域。
- MICBIAS 4 mA、PGA 0～59.5 dB、输入 1.5 dB 步进、DAC −63.5 dB、输出 0～9 dB、输出共模四档、30 mW/15 mW。
- AVDD/DVDD/IOVDD 范围、RESET 10 ns/1 nF、散热焊盘接模拟输出驱动地。

## 四、02-codec-driver（104 条）

依据：Linux 7.4.0-rc6 文档（ASoC overview / machine / DAPM）；`torvalds/linux` master 的 `include/sound/soc.h`、`sound/soc/soc-core.c`、`sound/soc/codecs/tlv320aic3x.c`、`tlv320aic3x-i2c.c`、`Documentation/devicetree/bindings/sound/simple-card.yaml`、`ti,tlv320aic3x.yaml`；ESP-ADF README、v3 Get Started、v2.x API Reference。

| # | 断言组 | 依据（型号 + 文档 + 章节/表号） | 条数 | 结论 |
| --- | --- | --- | --- | --- |
| P4-1 | ASoC 三层职责、五个设计目标、WM8731 四平台四份驱动的由来、`sound/soc/` 目录分工 | Linux ASoC Overview「ASoC Design」 | 8 | 正确 |
| P4-2 | `snd_soc_dai_link` 字段表、名字或节点二选一、`dai_fmt` 三段、CBP/CBC 四个组合与旧宏已移除 | Linux ASoC Machine 文档；`include/sound/soc.h`（`cpus`/`codecs`/`platforms`，无 `.cpu_dai_name` 等）；`include/sound/soc-dai.h`（只有 CBP/CBC 四个 + BP/BC 四个别名） | 10 | 已改正 1 条（补 6.x 字段变更警告） |
| P4-3 | 最小 machine 驱动代码、`SND_SOC_DAILINK_DEFS`/`REG`、`COMP_CODEC("1-0018", "tlv320aic3x-hifi")`、`devm_snd_soc_register_card` | Linux ASoC Machine 文档与 `soc.h` 宏定义 | 7 | 正确 |
| P4-4 | simple-audio-card 与 audio-graph-card 对照、format 九个枚举、mclk-fs、widgets/routing、dai-link@N | `simple-card.yaml`（enum 九个值、mclk-fs、widgets/routing、dai 子节点） | 9 | 正确 |
| P4-5 | DTS 完整写法：`ti,tlv320aic3104`、reg 0x18、`#sound-dai-cells=0`、reset-gpios、AVDD/IOVDD/DRVDD/DVDD、`ai3x-micbias-vg=2`、`ai3x-ocmv=0`、mclk-fs=256、bitclock/frame-master、widgets/routing | `ti,tlv320aic3x.yaml`（compatible、四个电源属性、micbias 1/2/3、ocmv 0/1/2/3）；`simple-card.yaml`（format、mclk-fs、widgets/routing、bitclock/frame-master、dai 的 clocks） | 15 | 正确 |
| P4-6 | mclk-fs 与 bitclock-master 是两件事、两边都当主/从的症状 | `simple-card.yaml` 的 `mclk-fs` 与 `bitclock-master` 定义；`simple-card-utils.c` 的 daifmt 解析 | 4 | 正确 |
| P4-7 | DAPM 的 widget/route 定义、四个电源域、完整路径才给电、debugfs 路径（`asoc/<card>/dapm/`、widget 0444、`bias_level`、`asoc/dapm_pop_time`） | Linux DAPM 文档「Description」「DAPM power domains」「Widgets」；`soc-dapm.c`（`debugfs_create_file(w->name, 0444, ...)`、`debugfs_create_u32("dapm_pop_time", 0644, ...)`）；`soc-core.c`（pop_time 挂在 `asoc` 根） | 12 | 正确 |
| P4-8 | tlv320aic3x 驱动事实：I2C 名 `tlv320aic3x`、compatible `ti,tlv320aic3104`、DAI `tlv320aic3x-hifi`、2 声道、`symmetric_rate=1`、格式 I2S/RJ/LJ/DSP_A/DSP_B、MICBIAS 属性 | `tlv320aic3x.c` 的 `aic3x_dai`、`aic3x_selectable_formats`、`AIC3X_FORMATS`；`tlv320aic3x-i2c.c` 的 id/of 表 | 7 | 正确 |
| P4-9 | 用户态控件名与寄存器：PCM Playback R43/44、HP DAC R47/64、HP Playback R51/65 D7:D4、Power-On time R42 D7:D4、ADC HPF R12、AGC Target R26、Left PGA Mixer Line1L Switch R19 | `tlv320aic3x.c` 的 `aic3x_snd_controls` 与 `aic3x_left_pga_mixer_controls`；`output_stage_tlv` 的 -5900/50/1 | 7 | 已改正 1 条（HP DAC 的范围改为「ALSA TLV 0～-59 dB；寄存器低段实际到 -78.3 dB，再低按 mute」） |
| P4-10 | ALSA 用户态命令：aplay -l、arecord -l、amixer controls/contents、/proc/asound/cards、hw_params、dmesg、speaker-test、--dump-hw-params | ALSA 用户态工具通用用法；`/proc/asound` 结构 | 9 | 正确 |
| P4-11 | ESP-ADF v3 与 v2 不兼容、master=v3.0、release/v2.x 只修 bug、要求 IDF v5.5.2+、ESP-GMF、Board Manager | ESP-ADF README「Important」「Platform Requirements」「Branch Strategy」 | 6 | 正确 |
| P4-12 | v2 代码：`audio_pipeline_init`/`register`/`link`/`run`/`stop`/`wait_for_stop`/`resume`、`DEFAULT_AUDIO_PIPELINE_CONFIG`、`i2s_stream_init`、`I2S_STREAM_CFG_DEFAULT_WITH_PARA`、`i2s_stream_set_clk(handle, rate, bits, ch)` | ESP-ADF v2.x API Reference（Audio Pipeline、Streams 的 I2S Stream 宏与函数） | 10 | 正确 |
| P4-13 | `audio_hal_init`/`set_volume`（0～100 百分比）/`get_volume`/`set_mute`/`enable_pa`/`codec_iface_config`、`audio_hal_codec_i2s_iface_t` 字段 | ESP-ADF v2.x API Reference（Audio HAL） | 6 | 正确 |
| P4-14 | v3 板级流程：`pip install esp-bmgr-assist`、`idf.py bmgr -l`、`idf.py bmgr -b esp32_s3_korvo_2_3`、`idf.py build flash monitor`、日志 `Device fs_sdcard initialized` / `Device audio_dac initialized` | ESP-ADF v3 Get Started 第 5 步与第 9 步 | 6 | 正确 |
| P4-15 | 采样率/位深切换表、symmetric_rate=1 的约束、`hw_params` 与 `i2s_stream_set_clk` 的停流语义 | Linux ASoC Machine/DAI 文档；`tlv320aic3x.c` 的 `.hw_params`；ESP-ADF v2 API | 6 | 正确 |

### 已改正（2 条）

1. `dai_link` 字段表补警告：`.cpu_dai_name` / `.codec_dai_name` / `.platform_name` 是旧字段，当前 `struct snd_soc_dai_link` 已改为 `cpus` / `codecs` / `platforms`（`include/sound/soc.h`），新代码用 `SND_SOC_DAILINK_DEFS` + `SND_SOC_DAILINK_REG` 或设备树。
2. `HP DAC Playback Volume` 原写「0～-78.3 dB」→ 「ALSA TLV 报 0～-59 dB；寄存器低段实际到 -78.3 dB，再低按 mute」。依据：`output_stage_tlv = DECLARE_TLV_DB_SCALE(output_stage_tlv, -5900, 50, 1)` 与驱动注释「actual is -78.3 dB for register value 117」。

### 核对后未改的关键值

- ASoC 三层与五个设计目标、名字/节点二选一、CBP/CBC 四组合、旧 CBM/CBS 宏在当前 master 不存在。
- simple-audio-card 九个 format 枚举、mclk-fs、widgets/routing、bitclock/frame-master 的 phandle 用法。
- DTS 的四个大写电源属性、`ai3x-micbias-vg` 1/2/3、`ai3x-ocmv` 0/1/2/3、`#sound-dai-cells=0`。
- DAPM 四个域、debugfs 路径与 `dapm_pop_time` 在 `asoc` 根。
- `tlv320aic3x-hifi`、`symmetric_rate=1`、2 声道、五种格式；控件名与 R43/44、R47/64、R51/65、R42、R12、R26、R19 的对应。
- ESP-ADF v2 的 pipeline/I2S stream/Audio HAL API 名与参数；v3 的 bmgr 命令与日志。

## 五、参考资料与改动

| 页面 | `## 参考资料` 改动 |
| --- | --- |
| i2c-spi-uart | DS v2.2 的「表 2-1」→「表 2-2 注 2」；RM0008 补「§27.3.5 表 193/194 USART 接收容限」；删掉正文里未列 URL 的 UM10204 表 10 交叉引用，只留 SLVA689 表 2-1 |
| adc-dac | 校准条补「S3 用 `adc_cali_chan_raw_to_voltage()`」；新增 `soc_caps.h` 原始 URL（SOC_ADC_RTC_MIN/MAX_BITWIDTH=12、DIGI_RESULT_BYTES=4） |
| 01-codec-chip | 未新增 URL；第 1 条已覆盖 §10.3.1/10.3.2/10.3.3.1/10.5.1/10.5.2/10.3.9/13.1 与表 10-1、10-6～10-102 |
| 02-codec-driver | 第 5 条补 `output_stage_tlv` 的 TLV/实际档位；新增第 6 条 `include/sound/soc.h`；原第 6 条顺延为第 7 条 |

4 页 `## 参考资料` 共 23 个去重 URL，`pipeline sources` 全部 200（见下）。

## 六、本机实测

- 只含 4 个 V 任务的临时 round（`%TEMP%\round-021-v.json`，未入库）：
  - `node _ops/pipeline.mjs gate --round ... --strict` → `gate: 4 页，错误 0，告警 0`，exit 0。
  - `node _ops/pipeline.mjs sources --round ...` → 4 页 23 个 URL，失败 0 / 23，exit 0。
- 六项固定检查：
  - `check_sidebar.js` → `sidebars.ts OK`；
  - `check_docid.py` → 730 文件 id 一致；
  - `check_jsx_safe.py` 指定 4 页 → 4 个文件正文 0 处；
  - `check_links.py` → 全部有效；
  - `check_mdx_all.py` → 730 文件 0 问题；
  - `check_frontmatter.py` → 730 文件 0 问题。
- `@mdx-js/mdx`（remark-frontmatter/gfm/math/directive + rehype-katex）编译 4 页 → 4/4 OK（临时 junction 借主工作区 `node_modules`，跑完已 `cmd /c rmdir`，目标目录未动）。
- 正文半角 `~`：3 页为 0；01-codec-chip 的 2 处在 Python 代码注释里（`10~20 MHz`、`4~11`），不在正文，gate 不计。
- `git diff --check` 通过。
- 算例实跑：
  - PLL 代码：12 MHz → P=1、R=1、J=7、D=5264、fS=44 100.0 Hz、err=0.0000%；12.288 MHz → P=1、R=1、J=7、D=3500、fS=44 100.0 Hz、err=0；24.576 MHz → P=2、R=1、J=7、D=3500、fS=44 100.0 Hz。
  - 12 MHz/48 kHz → J=8、D=1920、48 000.0 Hz。
  - 46 875/48 000 的音分：−41.06 cents。

## 七、给复核/发布的事实

1. 只改 4 个 docs 文件 + round-021.json + 新增本报告；docs 仍 730 页，未新增/删除页面，未碰 `sidebars.ts`，未改 E1/E2/Q 页。
2. 行数（gate 口径：frontmatter 后非空行）：352 / 308 / 326 / 316，改动前 351 / 306 / 326 / 312，均不低于改动前。
3. 本 worktree 无 `node_modules`、无 `build/`、无临时脚本；整轮 gate 仍会因 E1/E2 分支未合入而报错，与本线无关；临时 round 在 `%TEMP%`。
4. 参考资料 23 个 URL 全部 200；新增的 `soc_caps.h` 与 `soc.h` 是官方源码 raw，不是博客。
5. 本步不发布；构建与线上抽检留给第 7～8 步。docs 页数不变，构建页数不应因本线回退。
6. 跑 git 前已清 `GIT_CONFIG_COUNT` / `GIT_CONFIG_VALUE_0` / `GIT_CONFIG_KEY_0`；只 `git add` 这 4 个 docs 文件、round-021.json 与本报告。
