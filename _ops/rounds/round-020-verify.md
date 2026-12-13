# 第 20 轮 校验线 V：逐条核对记录

- 分支：`kettu/session-c92b70-verify-12`（worktree `kettu-session-c92b70-ver-47af17d8`）
- 范围：round-020.json 分给 V 线的 4 页（第 19 轮新建/扩写、首次过 V）
- 资料口径：芯片数据手册/参考手册/Errata、厂商 App Note、官方文档、标准原文；不认博客与百科
- 结论口径：正确 / 已改正 / 无法核实并降级表述

| 页面 | 断言 | 正确 | 已改正 | 无法核实并降级 |
| --- | --- | --- | --- | --- |
| docs/hardware/esp-basics/32-i2c-deep.mdx | 96 | 91 | 4 | 1 |
| docs/hardware/esp-basics/33-uart-deep.mdx | 129 | 125 | 4 | 0 |
| docs/hardware/esp-basics/34-spi-deep.mdx | 74 | 74 | 0 | 0 |
| docs/hardware/automotive-power/01-transients.mdx | 147 | 140 | 6 | 1 |
| 合计 | 446 | 430 | 14 | 2 |

> 表中的「断言」是逐条列出、逐条给结论的可核查事实（数值、公式、寄存器位、API 名、章节/表号、命令）。
> 改正与降级的原文、依据见下文各页表格里标「已改正」「无法核实」的行。

## 补齐/修正的 `## 参考资料`

| 页面 | 变更 |
| --- | --- |
| 32-i2c-deep | 表 11 → 表 10（VIH/VIL）；ESP-IDF 版本 v6.1 → v6.1.1；新增 Linux 内核 i2c-dev 文档（支撑 `I2C_SLAVE` 用 7 位地址那一行） |
| 33-uart-deep | v6.1 → v6.1.1；SLLA070D 的章节指向改为 §2.1.8 电缆终端、§2.2 最大电缆长度、§4 终端与接地（原文把 1200 m 挂在 §4 下，实际在 §2.2） |
| 34-spi-deep | 两条 v6.1 → v6.1.1；其余 3 条与正文逐项对上，未改 |
| 01-transients | ISO 16750-2:2012 的「§4.2 表 1/表 2」「§4.3.1.1.2」「§4.2.3」「附录 A」改为可核对的 GB/T 28046.2—202X 对应条款/表号，并写明 ISO 表号随版本变化；GB/T 条目补 §4.2 表 3/表 4、§4.2.3、§4.3.1.1.2、§4.6.4.2.1 |

4 页 `## 参考资料` 共 23 个去重 URL，`pipeline sources` 全部 200（见文末实测）。

## 一、32 I2C 深入（96 条）

依据文档：NXP UM10204 Rev 7.0（2021-10-01）、TI SLVA689A、TI SLVA704A、ESP32 Series Datasheet v5.3、ESP32 TRM v5.9、ESP-IDF v6.1.1 文档与 v6.0 迁移指南、ST DS5319 Rev 20、Linux 内核 i2c-dev 文档。

| # | 断言 | 依据（型号 + 文档 + 章节/表号） | 条数 | 结论 |
| --- | --- | --- | --- | --- |
| I1 | SDA/SCL 开漏、只能拉低；线与；推挽并联会短路；高电平靠上拉、上升沿是 RC 充电 | UM10204 §3.1.1「output stages ... must have an open-drain or open-collector to perform the wired-AND function」；SLVA704A §1；SLVA689A §2 | 4 | 正确 |
| I2 | VIL ≤ 0.3 VDD、VIH ≥ 0.7 VDD | UM10204 表 10（Characteristics of the SDA and SCL I/O stages） | 2 | 已改正（原文引「表 11」，VIH/VIL 在表 10） |
| I3 | VOL 0.4 V @ 3 mA；Ci ≤ 10 pF | UM10204 表 10（VOL1、Ci 行） | 2 | 正确 |
| I4 | ESP32 VIL 0.25 VDD、VIH 0.75 VDD、VOL 0.1 VDD、CIN 2 pF、RPU 45 kΩ | ESP32 DS v5.3 §5.3 表 5-3 | 5 | 正确 |
| I5 | STM32F103 内部上拉 30～50 kΩ、CIO 5 pF | ST DS5319 Rev 20 表 36（RPU 30/40/50 kΩ、CIO 5 pF） | 2 | 正确 |
| I6 | t_r = 0.8473·R·C；0.8473 = ln(0.7/0.3)；TI 写作式 (5) | TI SLVA689A §2 式 (2)～(5) | 3 | 正确 |
| I7 | Sm/Fm/Fm+ 的 t_r 1000/300/120 ns；Cb 400/400/550 pF（共 6 个值） | UM10204 表 11（tr、Cb 行）；SLVA689A 表 2-1 | 6 | 正确 |
| I8 | Fm+ 1 Mbit/s、20 mA 灌电流、R_min ≈ 145 Ω | UM10204 表 10（IOL 20 mA）；i2c-bus.org Fast Mode Plus 页；算术 (3.3−0.4)/0.02 | 3 | 正确 |
| I9 | Hs 3.4 Mbit/s、时序见 §6.2、Cb 100～400 pF | UM10204 §6.2 Hs-mode devices、表 13（Cb = 100 pF/400 pF 两列） | 3 | 正确 |
| I10 | UFm 5 Mbit/s、推挽；Cb 不适用 | UM10204 §6.3、表 15（UFm 未给 Cb 上限） | 2 | 正确 |
| I11 | R_min = (VDD−VOL)/IOL；3.3 V/0.4 V/3 mA → 966.7 Ω；5 V → 约 1.5 kΩ | SLVA689A 式 (1)；算术 | 3 | 正确 |
| I12 | R_max = t_r/(0.8473·Cb)；50/100/200/400 pF 在 100 kHz 与 400 kHz 下的 8 个 R_max | SLVA689A 式 (6)；算术 | 9 | 正确 |
| I13 | 选 4.7 kΩ@50 pF→199 ns、2.2 kΩ@100 pF→186 ns、1.5 kΩ@200 pF→254 ns | 算术 0.8473RC | 3 | 正确 |
| I14 | 400 pF@400 kHz：R_max 885 Ω < R_min 967 Ω，「无解」 | 算术；UM10204 表 11 的 400 pF 上限 | 2 | 正确 |
| I15 | 按 ESP32 0.75/0.25 阈值复核 1.5 kΩ@200 pF ≈ 330 ns；降到 1.2 kΩ 为 264 ns | 算术 ln(0.75/0.25)=1.0986 | 2 | 正确 |
| I16 | 45 kΩ + 100 pF → 3.81 µs，是 300 ns 的 12 倍多 | 算术；DS 表 5-3 RPU 45 kΩ | 2 | 正确 |
| I17 | IDF 原文「not strong enough to pullup buses under high-speed frequency」 | ESP-IDF I2C 文档（enable_internal_pullup 字段） | 1 | 正确 |
| I18 | 上拉接 5 V 会超过 ESP32 输入上限 | DS v5.3 表 5-1（VDD 允许输入 −0.3～3.6 V）、表 5-3（VIH max = VDD+0.3 V） | 2 | 已改正（原文写「绝对最大额定值里 VDD+0.3 V 就是上限」，绝对最大额定表只给到 3.6 V） |
| I19 | 0x68<<1\|0 = 0xD0、\|1 = 0xD1；7 位地址 + R/W 位 | UM10204 §3.1.10（target address + R/W）；算术 | 2 | 正确 |
| I20 | 读寄存器时序（写地址+写寄存器+重复 START+读）；ACK 由接收方拉低；最后一字节 NACK；重复 START 不释放总线；数据在 SCL 高时稳定 | SLVA704A §2～§3；UM10204 §3.1.3（Data validity）、§3.1.4（START/STOP）、§3.1.6（ACK/NACK） | 5 | 正确 |
| I21 | ESP-IDF 传 7 位原值；Linux `I2C_SLAVE` 用 7 位；smbus2 用 7 位 | ESP-IDF I2C 文档（device_address 字段原文）；Linux i2c-dev 文档「address is passed in the 7 lower bits」；SMBus 7 位地址 | 3 | 正确 |
| I22 | STM32 HAL `HAL_I2C_Master_Transmit` 传左移后的 8 位值 | HAL 头文件在本机/镜像站均取不到（raw.githubusercontent 404） | 1 | 无法核实（正文已写「以你手上的 HAL 版本注释为准」，保留降级） |
| I23 | `i2c_master_probe()` 只发地址看 ACK；`ESP_ERR_TIMEOUT` vs `ESP_ERR_NOT_FOUND` | ESP-IDF I2C 文档（i2c_master_probe 说明） | 2 | 正确 |
| I24 | 扫描范围 0x08～0x77（0x00～0x07、0x78～0x7F 保留） | UM10204 §3.2.9 表 8（0000 0XX、1111 0XX 保留） | 1 | 正确 |
| I25 | 10 位地址首字节高 5 位 11110；`I2C_ADDR_BIT_LEN_10` | UM10204 §3.1.11；ESP-IDF I2C 文档（dev_addr_length 枚举） | 2 | 正确 |
| I26 | 时钟延展是可选功能，多数从机没有 SCL 驱动器 | UM10204 §3.1.9 原文「Clock stretching is optional and in fact, most target devices do not include an SCL driver」 | 2 | 正确 |
| I27 | ESP32 作从机不支持时钟延展；`scl_wait_us` 可能等 12 ms；设 0 用默认寄存器值 | ESP-IDF I2C 文档（从机限制、scl_wait_us 字段） | 4 | 正确 |
| I28 | 死锁成因（从机拉低 SDA 等时钟、START 发不出）；9 时钟 = 8 数据 + 1 ACK；§3.1.16 原文「controller should send nine clock pulses」 | UM10204 §3.1.4（START 定义）、§3.1.16（Bus clear） | 3 | 正确 |
| I29 | GPIO 解卡代码：`gpio_set_direction(GPIO_MODE_INPUT_OUTPUT_OD)`、`esp_rom_delay_us`、先 `i2c_del_master_bus` | ESP-IDF GPIO 驱动 API；解卡流程与 §3.1.16 一致 | 3 | 正确 |
| I30 | `i2c_master_bus_reset()` 存在，但不能替代 GPIO 9 时钟解卡 | ESP-IDF I2C 文档（i2c_master_bus_reset API） | 1 | 正确 |
| I31 | 超时传 -1 表示永远等待 | ESP-IDF I2C 文档（xfer_timeout_ms「-1 means wait forever」） | 1 | 正确 |
| I32 | 仲裁逐位、0 赢、失败转从机；ESP32 支持多主多从 | UM10204 §3.1.8（Arbitration）；ESP32 TRM v5.9 §21.2（Features） | 3 | 正确 |
| I33 | 旧驱动 v6.0 EOL、计划 v7.0 移除；NACK 改返回 `ESP_ERR_INVALID_RESPONSE` | ESP-IDF v6.0 迁移指南（Legacy I2C Driver End-of-Life、I2C Master Driver Updates） | 3 | 正确 |
| I34 | 初始化代码字段（i2c_port/sda_io_num/scl_io_num/clk_source/glitch_ignore_cnt/flags.enable_internal_pullup）；glitch 单位是 I2C module clock cycle、典型 7 | ESP-IDF I2C 文档（bus_config 字段、glitch_ignore_cnt 字段原文） | 2 | 正确 |
| I35 | 主机模式 SCL 不应大于 400 kHz；数据手册写「up to 5 MHz, yet constrained by SDA pull-up strength」 | ESP-IDF I2C 文档；ESP32 DS v5.3 §4.8.4 | 2 | 正确 |
| I36 | 单线电容 400 pF / Fm+ 550 pF 决定 I2C 不能长距离 | UM10204 表 11；i2c-bus.org Fm+ | 1 | 正确 |
| I37 | 参考资料 10 条逐条可打开 | pipeline sources（本页 10 条含新增内核文档） | 1 | 正确 |

## 二、33 UART 深入（129 条）

依据文档：ST RM0008 Rev 21（第 27 章 USART）、ST DS5319 Rev 20、ESP32 TRM v5.9（第 19 章 UART）、ESP32 DS v5.3 §4.8.3、ESP-IDF v6.1.1 UART 文档、TI SLLA070D。

| # | 断言 | 依据（型号 + 文档 + 章节/表号） | 条数 | 结论 |
| --- | --- | --- | --- | --- |
| U1 | 帧结构：起始 1 位低、数据 LSB 先发、校验 0/1 位、停止 1/1.5/2 位高 | RM0008 §27.3.1 与表 195（Frame formats）；ESP32 TRM §19.3.5 | 5 | 正确 |
| U2 | ESP32 支持 5/6/7/8 位数据、1/1.5/2 停止位、奇偶校验 | ESP32 TRM v5.9 §19.2 UART Features | 3 | 正确 |
| U3 | STM32 8 或 9 位（USART_CR1 的 M 位）、停止位 0.5/1/1.5/2 | RM0008 §27.3.1、§27.3.3（Configurable stop bits） | 2 | 正确 |
| U4 | 16 倍过采样；起始位先在 3/5/7 采样点全 0，再在 8/9/10 全 0 确认 | RM0008 §27.3.3 | 3 | 正确 |
| U5 | 数据/校验位在 8/9/10 三取二（两 1 一 0 为 1）；表 191 是噪声判决表 | RM0008 表 191（Noise detection from sampled data：011/101/110 → 1 且 NE=1） | 3 | 正确 |
| U6 | ESP32 用 APB 80 MHz、20 位整数 + 4 位小数分频；Start_Detect 识别起始位；没有 STM32 那种两次三取二 | ESP32 TRM §19.3.2（UART_CLKDIV/UART_CLKDIV_FRAG、Start_Detect）；§19.3 寄存器 19.7 位域 19:0 与 23:20 | 4 | 正确 |
| U7 | 115200 → 8.6806 µs；9600 → 104.17 µs；8.9 µs → 112.4 kbps（相对低 2.5%） | 算术 | 3 | 正确 |
| U8 | 误差从起始位累积到第 10 位约 9 个位时间；1%～2% 的容忍判断 | 算术（采样点在第 9.5 位） | 2 | 正确 |
| U9 | USARTDIV 12 位整数 + 4 位小数；波特率 = fCK/(16·USARTDIV)；USART1 挂 PCLK2 72 MHz、其余 PCLK1 36 MHz | RM0008 §27.3.4（USART_BRR DIV_Mantissa[11:0]/DIV_Fraction[3:0]、Note） | 3 | 正确 |
| U10 | 表 192 的 12 个数值：9600/19200/57600 两列均 0%；115200 在 36 MHz 为 115384（0.15%）、72 MHz 为 115200（0%）；230400 为 230769（0.16%）；921600 为 923076（0.16%） | RM0008 表 192（Error calculation for programmed baud rates） | 12 | 正确 |
| U11 | 72 MHz 下 115200 的 USARTDIV = 39.0625；36 MHz 下取 19.5 → 115384 | 算术 | 2 | 正确 |
| U12 | ESP32 分频公式；115200 → 694 + 7/16 = 694.4375 → 115201（+0.001%） | ESP32 TRM §19.3.2；算术 | 2 | 正确 |
| U13 | 9600 → 8333.3125；921600 → 86.8125 → 921526（−0.008%）；2 M/5 M 整除 | 算术（页内 Python 逻辑） | 5 | 正确 |
| U14 | 5 Mbaud 分频 16，量化上限约 0.2%；数据手册 UART 上限 5 MBaud | 算术（1/16 LSB ÷ 16 ≈ 0.39%/步）；ESP32 DS §4.8.3 | 2 | 正确 |
| U15 | 总偏差四项 D_TRA/D_QUANT/D_REC/D_TCL | RM0008 §27.3.5 | 4 | 正确 |
| U16 | 表 193/194 八个容限：3.75/3.41/4.375/3.97、3.33/3.03/3.88/3.53 % | RM0008 表 193、表 194 | 8 | 正确 |
| U17 | 「2% 是工程余量」而非规范值 | 由表 193/194 的 3.03%～4.375% 推出，正文已写明是工程余量 | 1 | 正确 |
| U18 | HSI 25 ℃ −1.1%～+1.8%、全温 −2%～+2.5%；两端各 2% 叠加超 9 位容限 3.03% | ST DS5319 Rev 20 表 24（ACCHSI 行）；算术 | 3 | 正确 |
| U19 | 8N1 含义与 8N1/8E1/7E1/8N2/9 位五行对照 | 通用格式定义；9 位见 U23 | 5 | 正确 |
| U20 | 8N1 收、8E1 发：校验位被当停止位；校验位 0 报 FE、1 时下一帧靠起始沿重新同步；反方向可能 PE 或 FE | RM0008 §27.3.3（起始位检测 000 模式）、§27.3.6；原句「下一帧起始位顶到停止位位置、长帧偶发错」无依据 | 2 | 已改正 |
| U21 | 1 停止位发、2 停止位收：第二个停止位不检查，故 STM32 上常不报 FE | RM0008 §27.3.3「The second stop bit is not checked for framing error」；原句「于是报帧错误」与原文相反 | 1 | 已改正 |
| U22 | 115200 对 9600 收到固定乱码 | 采样点完全错位，通用结论 | 1 | 正确 |
| U23 | STM32 9 位多机：第 9 位地址标记、mute 过滤；地址比较只有 ADD[3:0] 4 位（16 个） | RM0008 §27.3.6（Multiprocessor communication）；USART_CR2 ADD[3:0] | 4 | 正确 |
| U24 | ESP32 只有 5～8 位、没有第 9 位；三条替代路线（首字节地址/RS-485/换总线） | ESP32 TRM §19.2；工程方案 | 2 | 正确 |
| U25 | UART 本身没有 ACK、序号、重传 | 协议事实 | 1 | 正确 |
| U26 | RTS/CTS 两根线；XON/XOFF 用 0x11/0x13 | 通用流控定义 | 2 | 正确 |
| U27 | `rx_flow_ctrl_thresh` 决定拉 RTS；IDF 示例用 122；FIFO 128 字节 | ESP-IDF UART 文档（示例 .rx_flow_ctrl_thresh = 122）；TRM §19.3.3 | 3 | 正确 |
| U28 | 三个 UART 共享 1024×8 RAM；默认每块 128 字节；可用 UARTn_TX_SIZE/UARTn_RX_SIZE 扩展 | ESP32 TRM §19.2、§19.3.3（UART RAM） | 4 | 正确 |
| U29 | 128 B @115200 ≈ 11 ms、@5 Mbaud ≈ 0.26 ms；2048 B @115200 ≈ 178 ms | 算术（按 10 位/字节） | 3 | 正确 |
| U30 | 驱动在 FIFO 与任务之间加环形缓冲；四种帧结束判断；`UART_PATTERN_DET` 与 RX timeout | ESP-IDF UART 文档（事件、pattern detect、ring buffer） | 4 | 正确 |
| U31 | STM32 IDLE+DMA：读 DMA 剩余计数反推长度；`HAL_UART_AbortReceive` 后重启；IDLE 标志「先读 SR 再读 DR」清除；重入会 HAL_BUSY | RM0008 §27.3.13（Continuous communication using DMA）、USART_SR 的 IDLE 位说明；STM32 HAL API | 5 | 正确 |
| U32 | ESP32 通用 UART 驱动不暴露 DMA（TRM 列了 DMA 能力） | ESP-IDF UART 文档全文无 DMA API；TRM §19.2 有「Supports DMA」 | 2 | 正确 |
| U33 | `uart_driver_install` 参数顺序、`uart_set_pin`、`UART_SCLK_DEFAULT` | ESP-IDF UART 文档（API 与示例） | 3 | 正确 |
| U34 | 五种事件（DATA/FIFO_OVF/FRAME_ERR/PARITY_ERR/BUFFER_FULL）；`uart_read_bytes` 返回可能小于 `evt.size` | ESP-IDF UART 文档（事件枚举、uart_read_bytes 说明） | 5 | 正确 |
| U35 | FE=停止位采到 0、NE=三取二噪声、ORE=覆盖未读、PE=校验错；与 ESP32 事件对应 | RM0008 §27.6.1 USART_SR 位定义；ESP-IDF UART 事件 | 5 | 正确 |
| U36 | RS-232 正负单端、RS-485 差分；RS-485 最大推荐约 1200 m | TI SLLA070D §2.2（maximum recommended cable length is about 1200 m） | 3 | 正确 |
| U37 | 终端电阻：<200 kbps 或 t_r/f > 4 倍单程延时可不接；90～120 Ω 且在 Zo 的 20% 内；共地；fail-safe 偏置 | TI SLLA070D §2.1.8、§4（20%/90～120 Ω）、§3（failsafe）、§4.5（Ground Connections） | 5 | 正确 |
| U38 | `UART_MODE_RS485_HALF_DUPLEX` 下 RTS 由驱动在发送期间拉高、发完拉低；DTR 由硬件控制 | ESP-IDF UART 文档（RS485 half-duplex 段） | 1 | 已改正（原文写「RTS 自动控制 DE/RE、发送拉高接收拉低」，未提 DTR 与驱动/硬件分工） |
| U39 | 参考资料 6 条逐条可打开 | pipeline sources | 1 | 正确 |

## 三、34 SPI 深入（74 条）

依据文档：ESP-IDF v6.1.1 SPI Master / SPI Slave 文档、ESP32 DS v5.3 §4.8.2、ESP32 TRM v5.9 第 20 章、ST RM0008。

| # | 断言 | 依据（型号 + 文档 + 章节/表号） | 条数 | 结论 |
| --- | --- | --- | --- | --- |
| S1 | 四根线定义与方向；全双工同一位移出/移入；读也要给时钟（哑字节/填充字节） | ESP32 TRM §20.3.1（Four-line Full-duplex）；通用 SPI 定义 | 4 | 正确 |
| S2 | CPOL/CPHA 定义；模式号 = CPOL×2+CPHA；四种模式的空闲电平、采样边沿、移出边沿 | ESP32 TRM §20.4.1（GP-SPI Clock Polarity (CPOL) and Clock Phase (CPHA)） | 6 | 正确 |
| S3 | 模式错的症状是整段不对（全 0xFF/全 0x00/固定乱码），不是偶发一位 | 采样点错位推理；TRM §20.4.1 | 2 | 正确 |
| S4 | FirstBit MSB/LSB；镜像 0x01↔0x80、0x03↔0xC0 | ESP-IDF SPI 文档（SPI_DEVICE_TXBIT_LSBFIRST）；算术 | 3 | 正确 |
| S5 | `length` 单位是 bit（3 字节写 3*8）；`rxlength` 只用于接收阶段 | ESP-IDF SPI Master 文档（spi_transaction_t 字段） | 2 | 正确 |
| S6 | `command_bits`/`address_bits` 默认 0，不设则 `.cmd` 被静默丢弃；命令塞 tx_buffer 时两项设 0 | ESP-IDF SPI Master 文档（command_bits/address_bits 字段与事务组成） | 2 | 正确 |
| S7 | 多从机并联 SCLK/MOSI/MISO、各自独立 CS；双 CS 同时有效会短路；CS 高时 MISO 必须高阻 | 通用 SPI 拓扑；工程结论 | 3 | 正确 |
| S8 | `cs_ena_pretrans` 0～16、仅半双工、不兼容全双工命令/地址；`cs_ena_posttrans` 0～16；10 MHz 位周期 100 ns、16 个 1.6 µs | ESP-IDF SPI Master 文档（两字段原文与限制）；算术 | 4 | 正确 |
| S9 | `spi_device_transmit()` 阻塞到完成；`spi_device_queue_trans()` 入队即返回 | ESP-IDF SPI Master 文档（中断/轮询事务） | 2 | 正确 |
| S10 | 菊花链共用 CS、数据串行穿过；三条代价（时钟总量、单点故障、转发延迟） | 通用移位寄存器/LED 驱动拓扑 | 4 | 正确 |
| S11 | IO_MUX 80 MHz、GPIO 矩阵 40 MHz、GPIO 矩阵 + 理想从机读 MISO 典型 26 MHz、约 25 ns 输入延迟 | ESP-IDF SPI Master 文档（GPIO Matrix 段、26 MHz 段、input delay 25 ns） | 4 | 正确 |
| S12 | 只有整数分频；26 MHz → 26.67 MHz、12 MHz → 13.33 MHz；实际可能高于请求值 | ESP-IDF SPI Master 文档（duty/clock 说明、SPI_MASTER_FREQ_26M=26.67M、SPI_MASTER_FREQ_13M=13.33M） | 4 | 正确 |
| S13 | 高速 SPI 的四类信号完整性问题与「先降速再升速」的处理顺序 | 工程结论 | 5 | 正确 |
| S14 | DMA 三要求（内部 DMA 内存、32 位对齐、长度 4 的倍数）；不满足会拷贝或覆盖；4092 字节默认上限、无 DMA 64 字节、`SPI_TRANS_USE_TXDATA` 4 字节 | ESP-IDF SPI Master 文档（DMA 段、max_transfer_sz 默认 4092、64 字节限制、tx_data[4]） | 5 | 正确 |
| S15 | 单字节事务典型 25～28 µs（CPU 25 µs、DMA 28 µs）；`spi_device_polling_end()` 至少 1 µs；两种事务不混用 | ESP-IDF SPI Master 文档（Transaction Time、polling_end 开销、Mixed Transactions） | 4 | 正确 |
| S16 | `spi_device_acquire_bus()`/`release_bus()` 保证一串事务不被插入；粒度是总线；持有期间不能做耗时操作 | ESP-IDF SPI Master 文档（Bus Acquiring） | 3 | 正确 |
| S17 | SPI1 与 Flash/cache 共享，操作期间 cache 关闭，代码数据须在内部 RAM | ESP-IDF SPI Master 文档（Notes on Using the SPI Master Driver on SPI1 Bus） | 2 | 正确 |
| S18 | 四线半双工：写阶段 `length`、读阶段 `rxlength`；三线半双工 ESP32 硬件支持 | ESP-IDF SPI Master 文档（半双工）；ESP32 DS §4.8.2（three-line half-duplex） | 3 | 正确 |
| S19 | 代码 API（`spi_bus_initialize`、`spi_bus_add_device`、`spi_device_transmit`、`SPI_DMA_CH_AUTO`）；`command_bits` 必须显式设 8；rx_buffer 4 字节对齐、id[4] | ESP-IDF SPI Master 文档（API 与对齐要求） | 4 | 正确 |
| S20 | STM32 HAL：Mode 0 = CPOL LOW + PHASE 1EDGE、8 位、MSB first、72/8 = 9 MHz | ST RM0008 §27（SPI 模式与预分频）；算术 | 3 | 正确 |
| S21 | 三步验证（读 ID → 回环 → 示波器）、读回值判读表 5 行、记录表 5 行 | 工程方法 | 4 | 正确 |
| S22 | 参考资料 3 条逐条可打开 | pipeline sources | 1 | 正确 |

## 四、车载瞬态 01-transients（147 条）

依据文档：GB/T 28046.2—202X 征求意见稿（修改采用 ISO 16750-2:2023）、ISO 16750-2:2012 预览页、ST AN3361、ST AN4798 Rev 2、ST LDP24A 数据手册、TI SNOAAA1、Microchip DS-00006186、TI SLLA070D、TI LM74700-Q1、Bourns SMBJ。

| # | 断言 | 依据（型号 + 文档 + 章节/表号） | 条数 | 结论 |
| --- | --- | --- | --- | --- |
| T1 | 12 V 标称、充电时略高；正常上限 16 V | GB/T 表 3；通用 | 2 | 正确 |
| T2 | 长时过压 18 V/60 min（Tmax−20 ℃）、24 V 系统 36 V/60 min | GB/T 28046.2—202X §4.3.1.1.2 | 2 | 正确 |
| T3 | 跨接启动 26 V、60 s ± 6 s、上升/下降 ≤10 ms、间隔 120 s、仅 12 V 系统 | GB/T §4.3.1.2.2（「持续时间（60±6）s」）、表 5（US 10.8 V、Utrans 26 V、ttrans 60 s、trest 120 s、trise/tfall ≤10 ms、n=1） | 4 | 正确 |
| T4 | 冷启动严酷档 US1 3 V、US 5 V；有 2 Hz 波动 | Microchip DS-00006186 表 2-1（3 (−0.2) / 5 (−0.2) V）；图 2-1 说明「2 Hz sinusoidal waveform」 | 3 | 正确 |
| T5 | 反接标准用例：−4 V（仅 12 V）、−14 V（12 V）、−26 V（24 V），60 s±6 s | GB/T 表 15、表 16、§4.7.2.2/§4.7.2.3 | 4 | 正确 |
| T6 | 抛负载 79～101 V（12 V）、151～202 V（24 V）；td 40～400 / 100～350 ms；能量几十～几百 J | GB/T 表 13；TI SNOAAA1 表 1；§3.3 模型 | 5 | 正确 |
| T7 | ESD 数千伏、纳秒级、毫焦以下 | IEC 61000-4-2（本页不展开） | 3 | 正确 |
| T8 | 12 V 代码 A～D：6/8/9/10.5 V 到 16 V；24 V 的 E～H：10/16/22/18 V 到 32 V；Z 协商 | GB/T 表 3、表 4（逐值核对） | 8 | 正确 |
| T9 | 直流窗口内要求 A 级 | GB/T §4.2.3 | 1 | 正确 |
| T10 | 表号来源（原文：ISO 16750-2:2012 §4.2 表 1、表 2） | ISO 16750-2:2012 的 NEN 预览为扫描页、无文本层，无法核对 2012 版表号 | 1 | 无法核实（已降级：改引 GB/T 表 3、表 4，并写明 ISO 表号随版本变化） |
| T11 | 长时过压判定 C 级（可要求 A） | GB/T §4.3.1.1.3 | 1 | 正确 |
| T12 | 跨接启动判定 C 级（可要求 A） | GB/T §4.3.1.2.3 | 1 | 正确 |
| T13 | 24 V 系统不做跨接启动试验 | GB/T §4.3.1.2.1（仅适用于 12 V 系统） | 1 | 正确 |
| T14 | 24 V 正常上限 32 V、长时过压 36 V、反接 −26 V、抛负载 151～202 V/Ri 1～8 Ω | GB/T 表 4、§4.3.1.1.2、表 16、表 13 | 4 | 正确 |
| T15 | 试验 B 平台：12 V 27/30/32/35 V（严酷度 1～4）、24 V 58 V 或协商 | GB/T 表 14 | 2 | 正确 |
| T16 | 12 V 试验 A 能量 10～535 J（td 40～400 ms） | §3.3 模型 + 表 13 的 td 下限；算术 54/535 J | 2 | 已改正（原文「100～535 J」，漏了 td 下限） |
| T17 | 24 V 试验 A 能量 45～820 J（td 100～350 ms） | 同上；算术 45/159/820 J | 2 | 已改正（原文「159～820 J」，把 td=350 ms 的低压组合当成下限） |
| T18 | 24 V 能量没有翻四倍（Ri 从 0.5～4 Ω 抬到 1～8 Ω，电流量级不变） | GB/T 表 13 两列；算术 | 2 | 正确 |
| T19 | 抛负载成因（断蓄电池、励磁能量泄放） | GB/T 附录 B（形成原因）；ST AN4798 §4.2 | 2 | 正确 |
| T20 | 试验 A/B 旧称 5A/5B | TI SNOAAA1 首页原文 | 1 | 正确 |
| T21 | 试验 A：10 个脉冲、间隔 1 min；试验 B：5 个、间隔 1 min | GB/T 表 13、表 14；SNOAAA1 | 2 | 正确 |
| T22 | 标准脚注：高内阻配高电压、低内阻配低电压 | GB/T 表 13 脚注 a | 1 | 正确 |
| T23 | τ = td/ln(10)；Ip=(US−Vcl)/Ri；P=Vcl·Ip；E≈Vcl·Ip·τ | 指数衰减模型；标准 td 定义（降到 0.1×US） | 4 | 正确 |
| T24 | 535 J / 100 J / 820 J 三个算例 | 算术（88 A×35 V×173.7 ms 等） | 3 | 正确 |
| T25 | 54 J / 10 J / 45 J 三个 td 下限算例 | 算术（本机 python 实跑，输出与表一致） | 3 | 正确 |
| T26 | td 不是方波宽度，直接拿 td 当宽度会高估一倍多（差 2.3 倍） | 标准波形（降到 10%）与时间常数关系 | 2 | 正确 |
| T27 | trise 5～10 ms；US/US*/Ri/td/trise 的读法 | GB/T 表 13、表 14、图 14/图 15 | 5 | 正确 |
| T28 | 600 W SMBJ 的 600 W 是 1 ms 波形下的额定，折成能量 0.6 J | Bourns SMBJ 数据手册（Minimum Peak Pulse Power Dissipation TP = 1 ms = 600 W） | 2 | 正确 |
| T29 | SMBJ33CA 钳位 53.3 V @ 11.3 A；79 V/0.5 Ω 时 Ip≈51 A（额定的 4 倍多） | Bourns SMBJ 数据手册 SMBJ33CA 行；算术 | 3 | 正确 |
| T30 | ISO 7637-2 管台架注入方法与波形，ISO 16750-2 管整机电气负荷与判定 | 两标准范围；SNOAAA1 的继承关系说明 | 2 | 正确 |
| T31 | 脉冲 1：−75～−100 V、10 Ω、2 ms | ST AN4798 表 6（III/IV 级）；AN3361 表 3 | 3 | 正确 |
| T32 | 脉冲 2a：+37～+50 V、2 Ω、50 µs | ST AN4798 表 6 | 3 | 正确 |
| T33 | 脉冲 2b：+10 V、2 s | ST AN3361 表 1 | 2 | 正确 |
| T34 | 脉冲 3a：−100～−150 V、50 Ω、0.1 µs | ST AN4798 表 6；AN3361 §1 正文「100 ns」 | 3 | 正确 |
| T35 | 脉冲 3b：+75～+100 V、50 Ω、0.1 µs | ST AN4798 表 6 | 3 | 正确 |
| T36 | 脉冲 4：−6～−7 V、0.01 Ω、40 ms 或 100 ms（版本差异） | AN3361 表 1（40 ms）；AN4798 表 6（100 ms） | 3 | 正确（差异已在正文注明） |
| T37 | 脉冲 5b：+65～+87 V、0.5～4 Ω、40～400 ms | ST AN3361 表 2 | 3 | 正确 |
| T38 | 「ISO 7637-2 的六种脉冲」与表内 7 行（1/2a/2b/3a/3b/4/5b）不一致 | 本页表格自身 | 1 | 已改正（改为七种，并列出编号） |
| T39 | STPS5H100BY：PARM(1 µs, 25 ℃) 7200 W、120 µs 降额 0.035 → 252 W；仿真 118 W 峰值（等效 59 W 方波） | ST AN3361 §2.2、图 10、图 11 | 4 | 正确 |
| T40 | 3a 能量远小于脉冲 1，能过脉冲 1 的器件自然覆盖 3a | ST AN3361 §1 原文 | 2 | 正确 |
| T41 | 反接用例 1 的 −4 V 含义（辅助启动、整流桥限压） | GB/T §4.7.2.2 | 1 | 正确 |
| T42 | 真实接反是 −12/−24 V 持续事件，比标准用例更狠 | ST AN4798 §3.1（接反电池是普遍问题） | 2 | 正确 |
| T43 | MOS 反接走体二极管，Pd = Vsd·Iload，判据 Tj < 150 ℃ 且 I < ID | ST AN4798 §3.2 两条判据与 Equation 2 | 3 | 正确 |
| T44 | 跨接启动决定 TVS 的 VRWM 下限 26 V、下游绝对最大额定要高于 26 V | 由 T3 与 TVS 工作电压定义推出 | 2 | 正确 |
| T45 | 冷启动三件事（输入电容储能、宽输入 DC/DC、欠压闭锁降载） | 工程结论 | 3 | 正确 |
| T46 | 保持时间算例：约 1010 µF 撑 10 ms；470 µF 撑约 4.7 ms（扣 ESR 压降） | 算术（1.4925 V 可用窗口） | 2 | 正确 |
| T47 | 瞬态三条传播机制（线束电感限流/共模转差模/地弹） | 工程结论 | 3 | 正确 |
| T48 | 抑制四层与「先吸收、再切断、后滤波」的顺序 | 工程结论 | 2 | 正确 |
| T49 | 发生器要按附录 A 校验 | GB/T §4.6.4.2.1（原文引附录 A 或等效方法）；原文把附录 A 挂给 ISO 16750-2:2012，无法核对 2012 版附录编号 | 1 | 已改正/降级（改为只引 GB/T 的条款） |
| T50 | 试验 A 10 次、试验 B 5 次；TVS 会逐次退化 | GB/T 表 13/14；SNOAAA1 | 2 | 正确 |
| T51 | 功能状态 A/B/C/D 的定义（C 自动恢复、D 需复位/换保险丝） | Microchip DS-00006186 表 1-1 | 4 | 正确 |
| T52 | 测点选在连接器处 | 工程结论 | 1 | 正确 |
| T53 | 测试矩阵 7 行的电平/次数/判定/记录量 | GB/T 表 3/表 5/表 13/表 14/表 15/表 16；Microchip 表 2-1 | 7 | 正确 |
| T54 | 三个「测了等于没测」（只打一个脉冲、只测常温、只测单板） | 工程结论 | 3 | 正确 |
| T55 | 能量算例 python 的输出与正文表一致 | 本机 python 实跑（7 个用例：535/54/100/10/820/45/476 J） | 2 | 正确 |
| T56 | 结论三条路：LDP24A（30 A/40 ms）、LM74930-Q1 200 V、系统级集中抑制 | ST LDP24A 数据手册（Ipp 30 A、tp 40 ms、VCL 40 V）；TI SNOAAA1（200-V support）；SNOAAA1 集中抑制段 | 3 | 正确 |
| T57 | 参考资料 8 条逐条可打开 | pipeline sources | 1 | 正确 |

## 五、本轮改正清单（原文 → 改后）

| 页面 | 位置 | 原文 | 改后 | 依据 |
| --- | --- | --- | --- | --- |
| 32-i2c-deep | §1.2 正文与表头 | VIH/VIL 引「UM10204 表 11」 | 表 10 | UM10204 表 10 是 I/O stage 特性（VIL/VIH/Ci），表 11 是总线时序 |
| 32-i2c-deep | §2.6 | 「数据手册绝对最大额定值里 VDD+0.3 V 就是上限」 | 「表 5-1 绝对最大额定只给到 3.6 V，表 5-3 的 VIH 上限是 VDD + 0.3 V」 | ESP32 DS v5.3 表 5-1/表 5-3 |
| 33-uart-deep | §3 格式错配第 1 条 | 「校验位为高则看起来正常，但下一帧的起始位会顶到本该是停止位的位置，长帧连续发时开始偶发错」 | 分方向写：8N1 收 8E1 时校验位为 0 报 FE、为 1 则靠起始沿重同步；反方向可能 PE 或 FE | RM0008 §27.3.3 起始位检测；UART 帧同步机制 |
| 33-uart-deep | §3 格式错配第 2 条 | 「第二个停止位的位置上是下一帧的起始位，于是报帧错误」 | STM32 只在第一个停止位检查 FE，第二个不检查；别处可能报错或错位 | RM0008 §27.3.3「The second stop bit is not checked for framing error」 |
| 33-uart-deep | §9 末段 | 「RTS 自动控制 DE/RE，发送时拉高、接收时拉低」 | 驱动在发送期间拉高 RTS、发完拉低；DTR 由硬件控制 | ESP-IDF UART 文档 RS485 half-duplex 段 |
| 34-spi-deep | 参考资料 | v6.1 ×2 | v6.1.1 | docs.espressif.com 页面标题 |
| 32/33/34 | 参考资料 | v6.1 | v6.1.1 | 同上 |
| 01-transients | §2.1 能量行、§3.3 表、§9 说明、§9 代码 | 12 V「100～535 J」、24 V「159～820 J」 | 12 V「10～535 J（td 40～400 ms）」、24 V「45～820 J（td 100～350 ms）」，并补 td 下限算例 | GB/T 表 13 的 td 区间；算术 |
| 01-transients | 标题、首段、description | 「六种脉冲」 | 「七种脉冲（1、2a、2b、3a、3b、4、5b）」 | 本页表格 7 行；AN4798 表 6 |
| 01-transients | 表号引用 | ISO 16750-2:2012「§4.2 表 1/表 2」 | GB/T 28046.2—202X 表 3/表 4，并注明 ISO 表号随版本变化 | GB/T 表 3/表 4；ISO 2012 预览无文本层，无法核对表号 |
| 01-transients | §2 例外表、§8 功能表、参考资料 | ISO 16750-2:2012 §4.3.1.1.2 / §4.2.3 / 附录 A | GB/T §4.3.1.1.2 / §4.2.3 / §4.6.4.2.1 | GB/T 对应条款 |

## 六、降级表述清单

1. **32-i2c-deep**：STM32 HAL `HAL_I2C_Master_Transmit` 的地址是否含 R/W 位——HAL 头文件在本机与镜像站均取不到，保留原文的「具体以你手上的 HAL 版本注释为准」，不写死结论。
2. **01-transients**：ISO 16750-2:2012 的表号、章节号与附录号无法核对（NEN 预览是扫描页，无文本层；GB/T 是 MOD ISO 16750-2:2023）。已改为引用 GB/T 28046.2—202X 的表 3/表 4/表 5/表 13/表 14/表 15/表 16 与对应条款，并写明「ISO 表号随版本变化，引用时按你手上那一版核对」。

## 七、本机实测

| 命令 | 结果 |
| --- | --- |
| `node _ops/pipeline.mjs gate --round <临时 round，仅 4 个 V 任务> --strict` | 4 页，错误 0，告警 0，exit 0 |
| `node _ops/pipeline.mjs sources --round <同一临时 round>` | 23 个 URL，失败 0 / 23，exit 0 |
| `node scripts/check_sidebar.js` | `sidebars.ts OK`（借主工作区 node_modules，跑完已删 junction） |
| `python scripts/check_docid.py` | 727 文件 id 与文件名一致 |
| `python scripts/check_jsx_safe.py` | 无参 20 文件 + 本 4 页，0 处风险 `<` |
| `python scripts/check_links.py` | 全部有效 |
| `python scripts/check_mdx_all.py` | 727 文件 0 问题 |
| `python scripts/check_frontmatter.py` | 727 文件 0 问题 |
| `@mdx-js/mdx` 3.1.1 + remark-gfm/math/directive/frontmatter + rehype-katex | 4/4 页编译 OK |
| 页内 Python 算例（01-transients §9、§5.4） | 本机 python 实跑，输出与正文数字一致 |

非空行（gate 口径）：32-i2c-deep 371、33-uart-deep 371、34-spi-deep 292、01-transients 320；均不低于改动前（365/365/286/306）。四页正文无半角 `~`、无 `<!-- -->`、无 TODO/占位。

## 八、给复核/发布的事实

1. 只改 4 个 docs 文件 + round-020.json（verify 摘要）+ 本文件；未新增/删除页面（docs 仍 727），未碰 sidebars.ts，未改 E1/E2 页。
2. 本 worktree 的 `node_modules` 是临时 junction，已删除；`build/` 与临时 round 文件未入库。
3. 跑 git 前已清 `GIT_CONFIG_COUNT` / `GIT_CONFIG_VALUE_0` / `GIT_CONFIG_KEY_0`。
4. 本轮遇到的问题：用 PowerShell `Set-Content -Encoding utf8` 改文件会写 BOM，Docusaurus 会判「缺少 frontmatter」；已改回无 BOM 写法（`UTF8Encoding($false)`），复核如需再改 34-spi-deep 请留意。
5. 资料环境：NXP `UM10204.pdf` 直链 404，用 Pololu 镜像的同一份 Rev 7.0 PDF 核对章节/表号，正文仍引 i2c-bus.org 官方规范页（200）；ST 站点需带浏览器 UA；`raw.githubusercontent.com` 上 STM32CubeF1 的 HAL 头文件 404，故 I22 降级。
