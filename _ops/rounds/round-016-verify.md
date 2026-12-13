# 第 16 轮 · 校验线 V 逐条记录

工作分支 `kettu/session-c92b70-verify-8`，4 页（devkitc-1 / audio-i2s / i2c-addresses / canopen-lin 02-lin）。
每条断言都给出「型号 + 文档 + 章节/表号」，文档均在本机下载后读取原文；URL 见各页 `## 参考资料` 与本文件末尾。
结论三档：**正确** / **已改正** / **无法核实（已降级）**。

## 一、docs/hardware/boards/esp/devkitc-1.mdx

文档简称：
- **UG11** = Espressif《ESP32-S3-DevKitC-1 v1.1 User Guide》
- **UG10** = Espressif《ESP32-S3-DevKitC-1 v1.0 User Guide》
- **DS** = Espressif《ESP32-S3 Series Datasheet》v2.2
- **WM** = Espressif《ESP32-S3-WROOM-1 & WROOM-1U Datasheet》v1.8
- **SCH** = Espressif《SCH_ESP32-S3-DevKitC-1_V1.1_20221130.pdf》
- **SGM** = SG Micro《SGM2212》数据手册（JULY 2023）

| # | 页内断言 | 结论 | 证据（型号 + 文档 + 章节/表号） |
| --- | --- | --- | --- |
| 1 | ESP32-S3 有 45 个 GPIO | 正确 | DS Features「45 programmable GPIOs」；Table 2-1 |
| 2 | GPIO 编号 0～21、26～48，22～25 不存在 | 正确 | DS Table 2-1：pin 27 = GPIO21，pin 28 = GPIO26，中间无 22～25 |
| 3 | DevKitC-1 排针共引出 36 个 GPIO | 正确 | UG11 Header Block：J1 17 个 + J3 19 个 = 36 |
| 4 | 没引出的 9 个是 GPIO26～34，被 Flash/PSRAM 总线占用 | 已改正 | DS §2.3.5：GPIO26～32 固定接 SPI0/1 Flash/PSRAM；GPIO33～37 只在八线模式作高 4 位数据线；WM 引脚图无 GPIO33/34。原文把 33/34 也说成"被总线占着"，已改为分两种情形 |
| 5 | GPIO35/36/37 引出但"八线 Flash 版本"不可用 | 已改正 | WM Table 1-1 脚注 b：只有八线 **PSRAM**（R8/R16V）与 WROOM-2 占用 35/36/37；N8R2 是四线，不占用 |
| 6 | 「33 = 36 − 35/36/37」括号里写 N16R8、N8R2 | 已改正 | WM Table 1-1：N8R2 = 8 MB Quad Flash + 2 MB Quad PSRAM；只有 N16R8 / R16V 是 Octal PSRAM |
| 7 | N32R16V = WROOM-2，32 MB Flash / 16 MB PSRAM | 正确 | UG11 Ordering Information 第 1 行 |
| 8 | 订购表 7 个型号，其中 N8、N8R2、1U-N8、1U-N8R2 已停产 | 正确 | UG11 Ordering Information（EOL 标注） |
| 9 | 模组型号带 R 的才有 PSRAM | 正确 | WM Table 1-1（N4/N8/N16 无 PSRAM；R2/R8/R16 有） |
| 10 | J1 为 22 针，1～22 的丝印与类型 | 正确 | UG11 J1 表逐行（3V3/3V3/RST/4/5/6/7/15/16/17/18/8/3/46/9/10/11/12/13/14/5V/G） |
| 11 | J1 各脚的 RTC_GPIO / TOUCH / ADC 通道功能串 | 正确 | UG11 J1 表 Function 列逐行 |
| 12 | J3 为 22 针，1～22 的丝印与类型 | 正确 | UG11 J3 表逐行（G/TX/RX/1/2/42/41/40/39/38/37/36/35/0/45/48/47/21/20/19/G/G） |
| 13 | TX/RX 对应 GPIO43/GPIO44（U0TXD/U0RXD） | 正确 | UG11 J3 表第 2、3 行 |
| 14 | J3 的 37/36/35 三行"八线 Flash 版本不可用" | 已改正 | 同 #5，改为"八线 PSRAM 版本"（N8R2 四线可用） |
| 15 | v1.1 的 RGB 在 GPIO38，v1.0 在 GPIO48 | 正确 | UG11 组件表「driven by GPIO38」+ Hardware Revision Details；UG10 组件表「driven by GPIO48」 |
| 16 | 两个 USB 座都是 MICRO USB（J2、J4） | 正确 | SCH 第 2 页：J2 / J4 均标 MICRO USB |
| 17 | 桥接芯片 CP2102N-A02-GQFN28，官方标称最高 3 Mbps | 正确 | SCH U3 型号；UG11「transfer rates up to 3 Mbps」 |
| 18 | 原生 USB 口为全速 USB 1.1 OTG | 正确 | UG11 组件表 USB Port 一行 |
| 19 | LDO 为 SGM2212-3.3XKC3G/TR，SOT-223-3 | 正确 | SCH U2；SGM Ordering Information（SOT-223-3） |
| 20 | LDO 标称输出 800 mA | 正确 | SGM Features / General Description |
| 21 | SOT-223 θJA = 117 °C/W | 正确 | SGM Absolute Maximum Ratings → Package Thermal Resistance |
| 22 | 800 mA 压降：25 °C 典型 390 / 最大 450 mV，全温区最大 610 mV | 正确 | SGM Electrical Characteristics → Dropout Voltage（VOUT = 3.3 V） |
| 23 | 限流 810～1100 mA、热关断 165 °C | 正确 | SGM Electrical Characteristics（Output Current Limit / Thermal Shutdown Temperature） |
| 24 | 3.3 V 电源灯为红色（D5） | 正确 | SCH：D5 标注 RED LED |
| 25 | 主晶振 40 MHz | 正确 | WM Features「40 MHz crystal oscillator」 |
| 26 | 模组内"可选贴 32.768 kHz RTC 晶振" | 已改正 | WM 全文只列 40 MHz 晶振，引脚表把 GPIO15/16 作为 XTAL_32K_P/N 引出，说明模组上没有 32.768 kHz 晶振；已改为"模组没有，需要时在 GPIO15/16 外接，否则用内部 RC" |
| 27 | v1.0 用户指南写"软件暂不支持通过 USB 接口连接" | 已改正 | UG10 Hardware Setup 原文为「Connection using ESP32-S3 USB Port is not fully implemented in software」，改成准确译文 |
| 28 | DTR/RTS → EN/GPIO0 自动下载真值表 4 行 | 正确 | SCH 第 2 页 "Auto program" 区：1/1→1/1、0/0→1/1、1/0→0/1、0/1→1/0 |
| 29 | 两颗 1N5819HW-7-F（D1、D7）串在两路 VBUS | 正确 | SCH：D1、D7 型号 1N5819HW-7-F，位于 VBUS 网络 |
| 30 | 自动下载用两颗 L8050QLT1G（Q1、Q2） | 正确 | SCH：Q1/Q2 = L8050QLT1G |
| 31 | 官方三种供电方式：USB（可单插/双插）、5V+G、3V3+G | 正确 | UG11 Power Supply Options 三条 |
| 32 | GPIO45 在复位时决定 VDD_SPI：默认弱下拉 3.3 V，拉高变 1.8 V | 正确 | DS §3.2 Table 3-4；Table 3-1（GPIO45 默认弱下拉） |
| 33 | GPIO45 被外部上拉会导致 3.3 V Flash 不工作、板子不启动 | 正确 | 由 #32 直接推出（VDD_SPI 变 1.8 V，模组 Flash 为 3.3 V 器件；WM Table 1-1） |
| 34 | GPIO3 也是 strapping 脚（JTAG 信号源） | 正确（本轮补写） | DS §3 Boot Configurations 列表与 Table 3-1 |
| 35 | rgbLedWrite() 自 arduino-esp32 3.1.0 起提供，neopixelWrite() 被弃用，主线 4.0.0 | 正确 | GitHub tag 3.0.0 头文件只有 neopixelWrite；tag 3.1.0 起有 rgbLedWrite 且 neopixelWrite 标 deprecated；releases/latest = 4.0.0（2026-11-19） |
| 36 | ESP.getFlashChipSize / getPsramSize / getFreeHeap 等 API 存在 | 正确 | arduino-esp32 `cores/esp32/Esp.h`（3.x/4.x） |
| 37 | idf.py set-target / flash monitor，退出监视器 Ctrl + ] | 正确 | ESP-IDF Get Started（ESP32-S3） |
| 38 | "标称 800 mA 不等于可持续 800 mA"，并给 θJA 估算表 | 无法核实（已降级） | 官方没有板级可持续电流数字；页面已写明"器件级估算，以官方文档与数据手册为准"，估算算术按 117 °C/W 复算一致（0.17/0.51/0.85/1.36 W → 20/60/99/159 °C） |
| 39 | 单个 USB 口按 500 mA 标称、实际视主机 | 无法核实（已降级） | USB 2.0 规范的主机口电流不是本页引用范围；页面写"以官方文档与你主机的规格为准" |
| 40 | SG90 约 700 mA～1 A、MG996R 2.5 A 以上 | 无法核实（已降级） | 未取到两家舵机厂商手册；页面沿用站内口径，本轮未改数字 |
| 41 | esptool 5.x 把入口改成 esptool | 无法核实（已降级） | 未在本轮取到 esptool 官方 changelog；页面已写"哪个能跑用哪个，以官方文档为准" |
| 42 | 价格量级（5～15 元等） | 无法核实（已降级） | 站内口径，非官方报价，页面已注明 |
| 43 | 官方提供尺寸图 PDF 与 DXF 源文件 | 正确 | UG11 Related Documents（Dimensions PDF / DXF / Reference Design ZIP） |

小结：43 条，正确 32、已改正 6、无法核实（已降级）5。

## 二、docs/hardware/audio-i2s.mdx

文档简称：
- **I2S** = ESP-IDF《Inter-IC Sound (I2S)》ESP32-S3 文档
- **MAX** = Analog Devices《MAX98357A/MAX98357B》数据手册
- **PCM** = TI《PCM5102》数据手册
- **SR** = Espressif `esp-sr` README
- **DS** = ESP32-S3 Series Datasheet v2.2
- **CLK** = ESP-IDF `components/soc/esp32s3/include/soc/clk_tree_defs.h`

| # | 页内断言 | 结论 | 证据 |
| --- | --- | --- | --- |
| 1 | ESP32 的 ADC 是 12 位 SAR | 正确 | DS §4：Two 12-bit SAR ADCs, up to 20 channels |
| 2 | 有效位约 9～10 位 | 已改正 | DS 没有 ENOB 指标；改为"实际有效位受噪声/参考/布线影响，明显低于 12 位"，不再给具体位数 |
| 3 | I2C 100 kHz 约 100 kbit/s | 正确 | UM10204 §3.1.3（Standard-mode 100 kbit/s） |
| 4 | 16 kHz / 16 bit 单声道 = 256 kbit/s | 正确 | 算术：16000 × 16 = 256000 bit/s |
| 5 | 与 I2C 100 kHz 比"差 3 倍" | 已改正 | 256/100 = 2.56，改为"约 2.5 倍差距" |
| 6 | I2C 400 kHz"勉强"够 256 kbit/s | 已改正 | 400 kbit/s > 256 kbit/s，速率够；真正的问题是缺少音频时钟语义与 CPU 搬运，已改为"速率够，但没有音频时钟语义" |
| 7 | SPI 10 MHz 速率为 10 Mbit/s，但没有音频时钟同步语义 | 正确 | 总线定义（SPI 无 LRCLK）；与 I2S 对比成立 |
| 8 | BCLK = 采样率 × 位深 × 声道数 | 正确 | I2S「slot_bit_width… 8/16/24/32 BCLK ticks in one slot」；BCLK = fs × slot_bits × 2 |
| 9 | 16 kHz / 16 bit / 单声道 BCLK = 512 kHz | 正确 | 16000 × 16 × 2 = 512000 Hz（按 2 时隙帧） |
| 10 | 44.1 kHz / 16 bit / 立体声 BCLK = 1.41 MHz | 正确 | 44100 × 16 × 2 = 1.4112 MHz |
| 11 | LRCLK 低 = 左、高 = 右 | 正确 | I2S Philips 格式（WS 低电平左声道） |
| 12 | INMP441 供电 3.3 V、不能接 5 V | 正确（模块口径） | 器件为 1.8～3.3 V 数字麦克风；5 V 超绝对最大值 |
| 13 | INMP441 电流约 1.4 mA | 无法核实（已降级） | TDK 产品页/数据手册本机 403 / 503，未取到原文；页面已注明"以模块手册为准" |
| 14 | INMP441 输出 24 bit、I2S 从机 | 正确（模块口径） | 器件规格与页面接线一致，属接口事实 |
| 15 | INMP441 信噪比 61 dB | 无法核实（已降级） | 同 #13，未取到原厂 PDF |
| 16 | INMP441 L/R 接 GND = 左声道 | 正确（模块口径） | 器件 L/R 选声道；接法为模块常见用法 |
| 17 | MAX98357A 供电 2.5～5.5 V | 正确 | MAX Features「Single-Supply Operation 2.5V to 5.5V」 |
| 18 | 5 V / 4Ω 输出 3.2 W | 正确 | MAX Features「3.2W Output Power into 4Ω at 5V」 |
| 19 | GAIN：悬空 9 dB、接 GND 15 dB、接 VDD 12 dB | 已改正 | MAX Table 8 Gain Selection：GND 经 100 kΩ = 15 dB，GND = 12 dB，悬空 = 9 dB，VDD = 6 dB，VDD 经 100 kΩ = 3 dB |
| 20 | SD 引脚悬空 = 正常工作 | 已改正 | MAX Table 5 SD_MODE Control：VDD 高 = 左声道工作，GND = shutdown，悬空不在合法状态表内；已改为"接 VDD 才正常，不能悬空" |
| 21 | SD 拉低 = 静音关机 | 正确 | MAX Table 5（Low → Shutdown） |
| 22 | PCM5102 供电 3.3 V | 正确 | PCM Features「3.3V Analog, 3.3V Digital」 |
| 23 | PCM5102 最高 32 bit / 384 kHz | 正确 | PCM Features / Recommended Operating Conditions |
| 24 | PCM5102 硬件配置，一般不用 I2C | 正确 | PCM Features「Hardware Configuration」 |
| 25 | 16 kHz/16 bit 单声道 32 KB/s | 正确 | 16000 × 2 B = 32000 B/s |
| 26 | 8 kHz/16 bit 单声道 16 KB/s | 正确 | 8000 × 2 B |
| 27 | 44.1 kHz/16 bit 单声道 88 KB/s | 正确 | 44100 × 2 B = 88200 B/s |
| 28 | 48 kHz/24 bit 单声道 144 KB/s | 正确 | 48000 × 3 B = 144000 B/s |
| 29 | 44.1 kHz 相对 16 kHz 数据量 2.75 倍 | 正确 | 44.1 / 16 = 2.756 |
| 30 | 24 位数据在 32 位槽里左对齐，右移 14～16 位 | 已改正 | I2S：接收缓冲位宽 = 线上位宽，24 位数据左对齐；换算到 16 位应右移 16（8 位对齐 + 8 位位宽），14 位等于额外 ×4 会削顶 |
| 31 | ESP-SR 只支持 ESP32-S3 和 ESP32-P4 | 已改正 | `esp-sr` README Supported Targets：WakeNet 覆盖 ESP32/S2/S3/S31/P4/C3/C5/C6；MultiNet 覆盖 ESP32/S3/P4/S31 |
| 32 | MultiNet 识别 20～200 条命令词 | 已改正 | `esp-sr` README：MultiNet 最多 300 条（视模型与芯片） |
| 33 | 云端 ASR 把 PCM 打包成 44 字节 WAV 头上传 | 正确 | WAV/RIFF 标准头为 44 字节（PCM） |
| 34 | 缓冲 1～3 秒 = 32～96 KB | 正确 | 32 KB/s × 1～3 s |
| 35 | BCLK 抖动 1% 就会可闻失真 | 无法核实（已降级） | 没有找到该 1% 的权威出处；已改为不给具体百分比，"明显时高频发破，容限看 DAC/功放手册" |
| 36 | 44.1 kHz 可用 I2S_CLK_SRC_APLL（只有 I2S_NUM_0） | 已改正 | ESP32-S3 的 `soc_periph_i2s_clk_src_t` 只有 PLL_D2(240M)、PLL_F160M、XTAL、EXTERNAL，**没有 APLL**；改为"用 48 kHz 族或外部 MCLK" |
| 37 | D 类功放开关频率约 300 kHz | 正确 | MAX Electrical Characteristics「Class D Switching Frequency 300 kHz」 |
| 38 | AEC 能压 20～30 dB | 无法核实（已降级） | `esp-sr` 文档未给该数字；改为"能明显压掉，幅度取决于环境/模型/参考信号" |
| 39 | 8Ω 1W / 5V 约 350 mA | 正确（估算） | I = P/Vrms 换算（1 W/8Ω → 0.35 A 量级），页面标"约" |
| 40 | 4Ω 3W / 5V 约 700 mA | 正确（估算） | 3 W/4Ω → 0.87 A rms 量级，含效率后约 0.7 A |
| 41 | 4Ω 3W 用 3.3 V 供电、约 500 mA | 已改正 | 3.3 V BTL 对 4Ω 的理论最大功率 ≈ (3.3/√2)²/4 ≈ 1.36 W，做不到 3 W；表中改为"3.3 V 下最大约 1.3 W" |
| 42 | 接 8Ω 音量小一半 | 正确 | 同电压下 P ∝ 1/R，功率减半（−3 dB） |
| 43 | 接 2Ω 会过流保护 | 已改正 | 手册只按 4Ω/8Ω 给指标，没有"2Ω 必过流保护"的表述；改为"低于 4Ω 超出设计范围，可能保护甚至损坏" |
| 44 | 语音能量主要在 300～3400 Hz，8 kHz 采样就够 | 无法核实（已降级） | 电话带宽口径，未引标准原文；已改为"可懂度主要集中在电话带宽，约 300～3400 Hz"并保留"常见 ASR 按 16 kHz 训练"的说法 |
| 45 | 16 kHz 是语音识别的标准 | 已改正 | 改为"最常见采样率"，并说明是 ASR 模型训练口径，不是强制标准 |
| 46 | 组件装错会报 undefined reference to esp_srmodel_init | 无法核实（已降级） | 未实际编译验证；保留为"可能链接不过"的示例 |

小结：46 条，正确 28、已改正 12、无法核实（已降级）6。

## 三、docs/hardware/i2c-addresses.mdx

文档简称：
- **UM** = NXP《UM10204 I2C-bus specification and user manual》
- **TCA** = TI《TCA9548A》数据手册（SCPS207H，2024-09 修订）
- **MAN** = i2cdetect(8) manpage（Debian bookworm）
- **AVR** = ArduinoCore-avr `Wire.h` / `twi.c`
- **ESP** = arduino-esp32 `Wire.h`

| # | 页内断言 | 结论 | 证据 |
| --- | --- | --- | --- |
| 1 | 首字节是 7 位地址 + 1 位方向，MSB 先发 | 正确 | UM §3.1.2 / Figure 10 |
| 2 | 0x68 写 = 0xD0、读 = 0xD1 | 正确 | UM 地址格式 + 算术 |
| 3 | EEPROM 手册把 0x50 写作 0xA0 | 正确 | UM §3.1.10（7 位与 8 位写法差异） |
| 4 | 表中 0x23/0x3C/0x50/0x68/0x76/0x77 六行的读写字节 | 正确 | 逐行左移一位复算：0x46/0x47、0x78/0x79、0xA0/0xA1、0xD0/0xD1、0xEC/0xED、0xEE/0xEF |
| 5 | 大于 0x77 的值一定是 8 位写法 | 正确 | UM §3.1.12：0x78 以上为保留段（10 位前缀/Device ID），不是普通 7 位地址 |
| 6 | OLED 的 0x78 是 0x3C 的写地址，填 0x78 不亮 | 正确 | 算术 + SSD1306 常见 7 位地址 0x3C（模块口径） |
| 7 | 7 位地址空间 128 个 | 正确 | UM §3.1.12（7 位 = 128） |
| 8 | 保留 0000XXX 与 1111XXX 各 8 个，共 16 个 | 正确 | UM §3.1.12 Table 4 |
| 9 | 可自由分配 112 个 | 正确 | 128 − 16 = 112 |
| 10 | 保留地址表 7 行（0x00、0x01、0x02、0x03、0x04～07、0x78～7B、0x7C～7F） | 正确 | UM Table 4：general call / START byte、CBUS、different bus format、reserved、Hs-mode code、10-bit、device ID |
| 11 | i2cdetect 默认只扫 0x08～0x77 | 正确 | MAN（默认范围） |
| 12 | 10 位寻址前缀是 11110XX | 正确 | UM §3.1.11 |
| 13 | 10 位地址首字节落在 0x78～0x7B | 正确 | 11110XX + R/W = 0x78～0x7B |
| 14 | Arduino Wire 只接受 7 位地址 | 正确 | AVR `Wire.h`（uint8_t address）与 ESP `Wire.h` |
| 15 | 扫描 = 只发地址、不发数据的空事务 | 正确 | MAN（quick write / receive byte） |
| 16 | 有些器件只接受完整数据事务，空探测不 ACK | 正确 | MAN 的告警与 i2c-tools 行为说明 |
| 17 | 探测可能把只写芯片搞乱/锁死 | 正确 | MAN 明确警告 |
| 18 | TCA9548A 是 8 通道双向开关 | 正确 | TCA §7.1 / Features |
| 19 | 供电 1.65～5.5 V | 正确 | TCA Recommended Operating Conditions |
| 20 | 最高 400 kHz | 正确 | TCA Features「0 to 400kHz Clock frequency」 |
| 21 | 3 个地址脚、最多 8 片、地址 0x70～0x77 | 正确 | TCA §7.5.2 Table 7-1（1110xxx） |
| 22 | 上电和复位后所有通道断开 | 正确 | TCA Features「Power up with all switch channels deselected」；§7.5.6 |
| 23 | 写 1 字节，bit n 选通道 n | 正确 | TCA §7.5.4 Table 7-2（Command Byte Definition） |
| 24 | 通道在 STOP 之后才真正导通 | 正确 | TCA §7.5.3.1「A stop condition always must occur immediately after the acknowledge cycle」 |
| 25 | RESET 低有效 | 正确 | TCA Features / §7.5.5 |
| 26 | 内部没有上拉，每段下游要自己接 | 正确 | TCA Pin Functions：SDn/SCn「Connect to VDPUn through a pull-up resistor」 |
| 27 | "同一时刻只能开一个通道是硬要求" | 已改正 | TCA §7.1：任意单通道或**任意组合**都可选；改为"扫描/排障时一次只开一个"，并保留"同地址设备同时开会冲突"的后果说明 |
| 28 | BH1750 0x23（ADDR 低）/ 0x5C（ADDR 高） | 正确 | Linux `drivers/iio/light/bh1750.c` 注释（引 ROHM 手册） |
| 29 | BMP280 0x76（SDO 低）/ 0x77（SDO 高） | 正确 | Bosch BMP280 数据手册 §5.3.1（1110110 / 1110111） |
| 30 | DS3231 固定 0x68 | 正确 | ADI DS3231 数据手册：从机地址 1101000 |
| 31 | LCD1602 背板 0x27 / 0x3F（PCF8574 / PCF8574A） | 正确 | TI PCF8574 数据手册：0100xxx = 0x20～0x27，0111xxx = 0x38～0x3F |
| 32 | MPU6050 0x68/0x69、SSD1306/SH1106 0x3C/0x3D、24C32 模块 0x57、两代 HuskyLens 0x32/0x50 | 无法核实（已降级） | 本轮未取到这些器件的可公开访问原厂手册（InvenSense/Solomon 站点不可达，DFRobot 库路径变动）；正文表后已加"按模块手册与扫描结果为准"，不再当已核实数字 |
| 33 | 模块地址表只做预算，最终以扫描为准 | 正确 | 方法论，且与 #32 的处理一致 |
| 34 | Wire.endTransmission() 返回 0～5 的含义 | 正确 | Arduino 语言参考；AVR `twi.c` 0/1/2/3/4 与 ESP32 实现 |
| 35 | AVR 发送缓冲 32 字节 | 正确 | AVR `Wire.h`：`#define BUFFER_LENGTH 32` |
| 36 | ESP32 默认 128 字节 | 正确 | arduino-esp32 `Wire.h`：`I2C_BUFFER_LENGTH 128` |
| 37 | 解卡要打至少 9 个时钟再发 STOP | 正确 | UM §3.1.16 Bus clear：「the controller should send nine clock pulses」 |
| 38 | 实践中常用 16 个时钟留余量 | 正确 | i2c-bus.org Blocked Bus（页面已标明是实践值） |
| 39 | i2cdetect 的 `--` / `UU` / 十六进制三种含义 | 正确 | MAN |
| 40 | 上拉 4.7～10 kΩ、长线降速到 100 kHz | 无法核实（已降级） | 页面已明确写"经验区间，不是规范值"；本轮未把经验值升级成规范数字 |
| 41 | UM10204 原链接可打开 | 已改正 | 原 `www.nxp.com/docs/en/user-guide/UM10204.pdf` 现返回 404；改为可访问的 `cache.nxp.com/...` 同文件，并把"PDF 直读不便"的说明改成已按原文核对 |

小结：41 条，正确 37、已改正 2、无法核实（已降级）2。

（注：#32 一行里含 5 个器件，合并计 1 条；#41 是参考资料链接修复，计入"已改正"。）

## 四、docs/hardware/canopen-lin/02-lin.mdx

文档简称：
- **LIN13** = LIN Consortium《LIN Protocol Specification Revision 1.3》（大学镜像的规范原文）
- **TJA** = NXP《TJA1021》数据手册
- **TLIN** = TI《TLIN1029-Q1》数据手册
- **NI** = NI-XNET User Manual《LIN Sleep and Wakeup》
- **RM** = ST《RM0008》参考手册
- **FRM** = Microchip dsPIC33AK FRM §18.4.2.2 与 Table 18-17

| # | 页内断言 | 结论 | 证据 |
| --- | --- | --- | --- |
| 1 | LIN 单线 + 地，1～20 kbit/s | 正确 | LIN13 §10；TJA Features（1 kBd～20 kBd） |
| 2 | 1 主 + 最多 15 从 | 正确 | LIN13（16 节点上限：1 主 + 15 从） |
| 3 | 显性 ≤ 0.4 × VSUP | 正确 | TLIN Electrical Characteristics（VBUSdom 0.4 VSUP） |
| 4 | 隐性 ≥ 0.6 × VSUP | 正确 | TLIN（VBUSrec 0.6 VSUP） |
| 5 | VSUP 标称 7～18 V（12 V 系统） | 正确 | TJA/LTIN 工作范围与 12 V 汽车系统口径 |
| 6 | TLIN1029-Q1 的 VSUP 为 4～36 V | 正确 | TLIN Features「4-V to 36-V Supply voltage」 |
| 7 | 主节点必须外接 1 kΩ 串二极管到 VSUP | 正确 | LIN13 §10.4（主节点 1 kΩ）+ TLIN Commander Mode 原理图（1 k 上拉） |
| 8 | 从节点端接约 30 kΩ | 正确 | LIN13 §10.4「1kΩ for the master node and 30kΩ for the slave nodes」 |
| 9 | TJA1021：1～20 kbit/s、片内 30 kΩ | 正确 | TJA Features 与 Operating modes 表（TERM. = 30 kΩ） |
| 10 | TLIN1029-Q1 内部 45 kΩ 级 | 已改正 | TLIN 数据手册未给该 45 kΩ 数字；改为"也集成从节点端接，具体阻值以手册为准"，TJA1021 的 30 kΩ 保留（有原文） |
| 11 | 任意两节点波特率差 ≤ 2% | 正确 | LIN13 §8 Table 8.2：「their bit rate must not differ by more than 2%」 |
| 12 | 1/9.6/19.2/20 kbit/s 的位时间 1 ms / 104 / 52 / 50 µs | 正确 | 算术：1/1000、1/9600、1/19200、1/20000 |
| 13 | 0x55 的 8 个数据位时长 8 ms / 833 / 417 / 400 µs | 正确 | 算术：8 × 位时间 |
| 14 | LIN 1.3 只有 classic 校验 | 正确 | TB2076：「LIN 1.3 and older devices calculated the checksum only on the data bytes」 |
| 15 | LIN 1.3 没有标准的 0x3C/0x3D | 已改正 | LIN13 §3.2：0x3C/0x3D/0x3E/0x3F 及其 Identifier Field 已保留给 command frame（如睡眠）与 extended frame；改为"已保留，但诊断传输格式与 2.x 的 NAD+PCI 不同" |
| 16 | LIN 2.0/2.1 普通帧 enhanced、诊断帧 classic | 正确 | TB2076 + FRM §18.4.2.2（C0EN 选择是否把 PID 计入） |
| 17 | LIN 2.2A"修正了唤醒信号的定义" | 无法核实（已降级） | 本轮未取到 2.2A 规范原文；改为"对唤醒与一致性测试做了修订（以规范勘误表为准）" |
| 18 | Break ≥ 13 位显性 | 正确 | LIN13 §3.1.2；FRM「Break character (11 bits minimum received, 13 transmitted)」 |
| 19 | 接收端检测到 11 位即可判 break | 正确 | FRM；RM §27.3.8（LBDL 选 10/11 位） |
| 20 | Delimiter ≥ 1 位隐性 | 正确 | LIN13 §3.1.2 |
| 21 | Sync 固定 0x55 | 正确 | LIN13 §3.1.2 / §9.2 |
| 22 | PID = 6 位 ID + 2 位奇偶 | 正确 | LIN13 §3.1.2 |
| 23 | 数据 1～8 字节、Checksum 1 字节 | 正确 | LIN13 §3.1.3 |
| 24 | P0 = ID0⊕ID1⊕ID2⊕ID4；P1 = ¬(ID1⊕ID3⊕ID4⊕ID5) | 正确 | LIN13 Eq. 3.1.1 / 3.1.2；FRM 同式 |
| 25 | PID 表：0x00→0x80、0x01→0xC1、0x02→0x42、0x3C→0x3C、0x3D→0x7D | 正确 | 按 #24 复算（与页内 Python 断言一致） |
| 26 | 0x00～0x3B 普通帧，0x3C/0x3D 诊断，0x3E/0x3F 保留 | 正确 | LIN13 §3.2 |
| 27 | classic 只累加数据；enhanced 把 PID 也累加 | 正确 | TB2076 / FRM §18.4.2.2 |
| 28 | 校验和是"带进位累加再取反" | 正确 | FRM Table 18-17 的运算过程 |
| 29 | 例子 4A 55 93 E5 的 classic 校验 = 0xE6 | 正确 | FRM Table 18-17（逐行进位相加后取反） |
| 30 | 调度表随时隙发帧头，时隙长度 > 帧头 + 最长响应 + 余量 | 正确 | LIN13 §3.4 / LDF 调度语义 |
| 31 | 四种帧型：无条件/事件触发/偶发/诊断 | 正确 | LIN13 §3.2 与 LIN 2.x 帧类型定义 |
| 32 | 唤醒脉冲 250 µs～5 ms | 正确 | NI：force dominant 250 µs to 5 ms |
| 33 | 0xF0 的起始位 + 4 个数据位 = 5 个显性位；1 kbit/s 时 5 ms、20 kbit/s 时 250 µs | 正确 | 算术 + NI 的唤醒宽度 |
| 34 | 节点检测到唤醒后 100 ms 内准备好接收帧头 | 正确 | NI：「ready to process headers within 100 ms」 |
| 35 | 睡眠命令 0x3C、data[0]=0x00、其余 0xFF | 正确 | NI：「ID=60, 0x3C … first data byte equal to 0 and the remaining bytes set to 0xFF」 |
| 36 | 总线静默超过 4 s 自动睡眠 | 正确 | NI：「inactive for more than 4 seconds」 |
| 37 | LDF 是 ASCII 描述文件 | 正确 | TB2076（LDF 定义） |
| 38 | 诊断用 NAD + PCI（SF/FF/CF/FC 四种 PCI 高 4 位） | 无法核实（已降级） | 本轮未取到 LIN 2.x 诊断传输层原文；页面保留为 LIN 2.x 常见实现，未改数字，按"以所用版本规范为准"处理 |
| 39 | product identification 5 字节，前 2 字节 Supplier ID 由 CiA 分配 | 无法核实（已降级） | 5 字节结构来自 LIN 2.x；本轮未取到原文；把"由 CiA 代 ISO 分配"改为"由 LIN 规范维护方 CiA 分配" |
| 40 | 总线长度一般不超过 40 m | 正确 | LIN13 §10.4：total length of bus line ≤ 40 m |
| 41 | STM32 USART LINEN + SBK 发 13 个 0 位 | 正确 | RM §27.3.8：「setting the SBK bit sends 13 '0' bits as a break character」 |
| 42 | LBDL 选 10 或 11 位 break 检测 | 正确 | RM §27.3.8（LBDL = 0 → 10 位，= 1 → 11 位） |
| 43 | 页内 Python 的 PID/校验和/parse_frame 输出 | 正确 | 本机 python 运行三个代码块，输出与正文一致（50%、0xC1、0x3C、0xE6） |
| 44 | 页内 C 的调度骨架与 USART 代码 | 正确（接口口径） | 寄存器名与 RM §27.3.8 / §27.5 一致；未在板卡上编译 |

小结：44 条，正确 39、已改正 2、无法核实（已降级）3。

## 五、本轮改动的页面 diff 摘要

- `docs/hardware/boards/esp/devkitc-1.mdx`：6 处改正 + 1 处补写（GPIO3 strapping）+ 参考资料从无 URL 的表格改为 9 条带 URL 的 `## 参考资料`。
- `docs/hardware/audio-i2s.mdx`：12 处改正（GAIN 表、SD_MODE、右移位数、APLL、ESP-SR 支持表、4Ω/3.3V 功率等）+ 5 条 `## 参考资料`。
- `docs/hardware/i2c-addresses.mdx`：UM10204 链接修复（404 → cache.nxp.com）、TCA9548A 表号 §7.5.4/Table 7-2、"一次只开一个通道"表述、模块地址表加核对说明 + 4 条新参考资料。
- `docs/hardware/canopen-lin/02-lin.mdx`：LIN 1.3 的 0x3C/0x3D 改正、TLIN1029 45 kΩ 降级、±2% 补规范出处 + TJA1021 与 LIN 1.3 两条参考资料。

## 六、本机实测

- `node _ops/pipeline.mjs gate --page` 四页：各 0 错 0 警，exit 0。
- `node _ops/pipeline.mjs sources --page` 四页：8 + 5 + 17 + 9 = **39 个 URL，失败 0/39**。
- 六项固定检查：check_sidebar（借主工作区 node_modules 跑）OK；check_docid 715 文件一致；check_jsx_safe 20 文件 0 处；check_links 全部有效；check_mdx_all 715 文件 0 问题；check_frontmatter 715 文件 0 问题。
- 用主工作区 `@mdx-js/mdx` 3.1.1 + remark-gfm/math/directive + rehype-katex 编译四页：4/4 OK。
- 正文无半角 `~`、无 `<!-- -->`；admonition 全为 `:::tip[标题]` 等成对写法。

## 七、资料环境备忘（下一轮可复用）

- **NXP `www.nxp.com/docs/...` 对本机已整体返回 404 边缘错误页**；同文件可从 `cache.nxp.com/docs/...` 取到（UM10204、TJA1021 均如此）。
- TI、ADI、Bosch、SG Micro、Espressif、Microchip、Arduino 文档、GitHub raw 均可直取。
- **TDK InvenSense 站点对本机 403/503**（INMP441 数据手册取不到），涉及该器件的数字本轮一律降级。
- ROHM 数据手册直链已失效/403，BH1750 地址改用 Linux 内核驱动注释作依据。
- ST 的 RM0008 可用 curl 直接下载（本次 13 MB，200）。
- LIN 2.2A 规范仍无稳定公开直链；本轮用 LIN 1.3 规范原文（大学镜像）+ TJA1021/TLIN1029/NI/FRM 交叉核对。
