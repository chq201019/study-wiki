# 第 27 轮 校验线 V 报告

- 轮次：第 27 轮（V 线）
- 分支 / 工作区：`kettu/session-c92b70-verify-19` / `D:\项目\study_wiki-worktrees\kettu-session-c92b70-ver-34c76c2d`
- 范围：`round-027.json` 中 4 个 V 任务（第 26 轮新建/扩写、首次过 V 的页）
- 方法：逐页抽可核查断言 → 对照 ESP-IDF v6.1.1 文档与固定 tag 源码、ESP32-S3 数据手册 v2.2、ESP 硬件设计指南、MFRC522 Rev 3.9、ST25R3911B DS11793、AN4974 Rev 3、MF1S50 Rev 3.0、NTAG213/215/216 Rev 3.2、TI SLOA227B、NFC Forum 规范页、Android NFC 文档；只改有证据的错误，每条给结论。
- 结论口径：**正确** = 与权威资料一致；**已改正** = 正文已按证据修改（含降级表述）；**降级** = "已改正"的子集，指无法核实后把绝对表述改软。

## 汇总

| 页面 | 行数（frontmatter 后非空） | 断言 | 正确 | 已改正 | 其中降级 | 参考资料 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `docs/course/l4-peripherals/gpio.mdx` | 341（原 341） | 42 | 35 | 7 | 2 | 5 |
| `docs/course/l4-peripherals/touch-camera.mdx` | 294（原 294） | 48 | 46 | 2 | 2 | 4 |
| `docs/hardware/nfc/01-reader-antenna.mdx` | 300（原 300） | 50 | 43 | 7 | 3 | 7 |
| `docs/hardware/nfc/02-cards-ndef.mdx` | 305（原 305） | 52 | 41 | 11 | 0 | 10 |
| **合计** | — | **192** | **165** | **27** | **7** | **26** |

未碰 `sidebars.ts`、未新增/删除页面（docs 仍 748）、未改 E1/E2/Q 页、未改 `wiki_state.json`。

## 最有价值的 12 处发现

1. **MFRC522 的 `Idle` 写错了命令码**：正文两段代码都写 `CommandReg = 0x0F` 并注释 `Idle`，而数据手册 Table 149 里 `0x0F` 是 **SoftReset**、`Idle` 是 `0x00`。照原代码，每次发帧/认证前都会复位芯片、清掉刚填进 FIFO 的东西。
2. **MFRC522 供电不是 2.5～3.3 V**：Table 1 是 min 2.5 / typ 3.3 / **max 3.6 V**。原表把 max 当成了 3.3。
3. **天线算例的输出与代码不符**：Python 片段实跑是 `C_total = 148.77 pF`、`C_ext = 141.81 pF`、`Q = 35.0`，原文写 148.76 / 141.80 / 34.8（34.8 是 AN4974 按自家实测值算的结果，不是这段代码的输出）。
4. **上电毛刺表读错了两行**：GPIO20 是"内部弱下拉"毛刺而不是输出低电平；GPIO18 除了低电平还有高电平毛刺。原文把 17～20 一律归成低电平。
5. **内部弱上拉可以写成 45 kΩ**：S3 数据手册 Table 5-4 给的是 typ 45 kΩ（只给典型值）。上一轮因无法解析 PDF 降级成"几十 kΩ"，本轮补实。
6. **GPIO3 没有内部上下拉**：数据手册 §3.4 明确写 "This pin does not have any internal pull resistors"，strapping 电平必须由外部电路给定。
7. **NTAG 动态锁位页号是 28h / 82h / E2h**（十进制 40/130/226），粒度 213 是 2 页、215/216 是 16 页；原文只给十进制且没写粒度，和上下文的十六进制页号混排。
8. **AN10833 的口径被夸大**：它并不是"不要用 SAK 判断卡型"，而是"**SAK 要按位判断，不要拿整字节比对**"；NTAG 才用 `GET_VERSION`。
9. **`GET_VERSION` 响应字节 2 是产品类型字节**（04h=NTAG、03h=Ultralight、01h=DESFire），不是"低 4 位"。
10. **Classic trailer 的读回行为要分清 Key A / Key B**：Key A 一律回逻辑 0；Key B 在访问位配成可读时会回真实数据（MF1S50 §8.6.3）。
11. **MF1S50 版本号改为可核对的 Rev 3.0（2014）**：原写 Rev 3.2，但本轮逐节核对的是 Rev 3.0，章节号（§8.2.4、§8.6.3、§8.7、§9.1）与它一一对应。
12. **触摸 benchmark 的更新策略不能写成"硬件自动跟踪、按下一定停"**：文档只说由 `touch_sensor_filter_config_t::benchmark` 决定怎么更新，是否暂停、多快跟踪取决于配置，已降级。

## V1 `gpio.mdx`（42 条）

证据标签：

- G1 = [ESP-IDF v6.1.1 GPIO & RTC GPIO（ESP32-S3）](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/gpio.html)（GPIO Summary、IO Configuration、Check Current Configuration、GPIO Glitch Filter、API）
- G2 = [ESP Hardware Design Guidelines（ESP32-S3）Schematic Checklist](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html)（Strapping Pins、Boot Mode Control、IO Pin Default Configuration、Power-Up Glitches on Pins）
- G3 = [Sleep Modes（ESP32-S3）](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/sleep_modes.html)
- G4 = [ESP32-S3 Series Datasheet v2.2](https://www.espressif.com/sites/default/files/documentation/esp32-s3_datasheet_en.pdf)（§3.3、§3.4 Table 3-5、§5.4 Table 5-4）
- G5 = [Dedicated GPIO（ESP32-S3）](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/dedic_gpio.html)

| # | 断言 | 结论 | 证据 |
| ---: | --- | --- | --- |
| 1 | S3 有 45 个物理 GPIO：GPIO0～21、26～48 | 正确 | G1 GPIO Summary |
| 2 | 三层结构：IO MUX、GPIO 矩阵、RTC IO MUX | 正确 | G1 IO Configuration + G2 GPIO 节 |
| 3 | GPIO 矩阵可把任意外设输入/输出信号路由到任意引脚 | 正确 | G1 GPIO Summary + G2 GPIO 节 |
| 4 | RTC IO MUX 只用 GPIO0～21 | 正确 | G2 IO Pin Default Configuration（VDD3P3_RTC）+ G3 ext0/ext1 范围 |
| 5 | 外设驱动负责必要 IO 配置，用户通常只配简单输入输出 | 正确 | G1 IO Configuration 原文 |
| 6 | 一个引脚有六个开关（FUNC_SEL/IE/OE/上下拉/驱动/开漏） | 正确 | G1 API + G2 IO Pin Default Configuration |
| 7 | `gpio_config()` 覆盖该引脚全部现有配置 | 正确 | G1 gpio_config 注 |
| 8 | 双重用途要先 `gpio_config()` 设输入再接 LEDC，或补 `gpio_input_enable()` | 正确 | G1 IO Configuration |
| 9 | `gpio_dump_io_configuration()` 样例输出 | 正确 | G1 Check Current Configuration（已注明是节选） |
| 10 | dump 里 `**RESERVED**` 表示被 Flash/PSRAM 占用 | 正确 | G1 同节 |
| 11 | 不要依赖 TRM 里的默认值 | 正确 | G1 同节 |
| 12 | GPIO26～32 通常接 Flash/PSRAM，官方不建议他用 | 已改正：原写"恒被占用" | G1 GPIO Summary 注 |
| 13 | GPIO33～37 只在八线 Octal Flash/PSRAM 时被占，四线 RH2/FH4R2 不占 | 正确 | G1 注 + G2 Flash and PSRAM |
| 14 | GPIO19/20 默认 USB-JTAG | 正确 | G1 注 |
| 15 | UART0 默认 GPIO43/44 | 正确 | G2 UART 节 |
| 16 | strapping 是 GPIO0/3/45/46 | 正确 | G2 Strapping Pins |
| 17 | strapping 采样窗口 tH 最小 3 ms | 正确 | G2 Description of Timing Parameters for Strapping Pins |
| 18 | GPIO0 复位默认 IE + 弱上拉 | 正确 | G2 IO Pin Default Configuration |
| 19 | GPIO46 复位默认 IE + 弱下拉 | 正确 | 同上 |
| 20 | GPIO45 复位默认 IE + 弱下拉，控制 VDD_SPI 电压 | 正确 | 同上 + VDD_SPI Voltage Control |
| 21 | GPIO3 只有 IE、没有内部上下拉，用于 JTAG 源选择 | 已改正：补"没有内部上下拉" | G4 §3.4 + Table 3-5 |
| 22 | 启动模式：GPIO0=1 / GPIO46 任意 → SPI Boot；0=0 / 46=0 → 下载 | 正确 | G2 Boot Mode Control |
| 23 | GPIO0 上挂大电容会让芯片误进下载模式 | 正确 | G2 Strapping Pins Attention |
| 24 | 上电毛刺：GPIO1～14、17～19 低电平，GPIO18 另有高电平，GPIO20 是下拉毛刺 | 已改正：原把 17～20 一律写成低电平 | G2 Power-Up Glitches on Pins |
| 25 | GPIO19/20 各有两次约 60 µs 高电平毛刺，总时长与延迟约 3.2 ms / 2 ms | 正确 | G2 表脚注 4 |
| 26 | 内部弱上拉典型 45 kΩ | 已改正：原写"几十 kΩ 量级" | G4 §5.4 Table 5-4 |
| 27 | 内部上下拉只有开/关，没有阻值可选 | 正确 | G1 gpio_pull_mode_t / gpio_config_t |
| 28 | 开漏只拉低不推高，靠外部上拉回高；多设备线与 | 正确 | G1 gpio_od_enable + I2C 原理 |
| 29 | 闭漏/推挽对比，I2C 必须上拉 | 正确 | 同上 |
| 30 | `gpio_config_t` 字段：pin_bit_mask 64 位、mode、上下拉、intr_type | 正确 | G1 API Reference |
| 31 | 掩码必须 `1ULL` 后缀 | 正确 | uint64_t 参数 + 文档样例 |
| 32 | `gpio_get_level()` 没开输入使能时永远返回 0 | 正确 | G1 gpio_get_level Warning |
| 33 | 驱动能力分四档可调 | 正确 | G1 gpio_set_drive_capability + gpio_drive_cap_t |
| 34 | 毛刺滤波器滤掉短于两个采样时钟周期的脉冲，默认关 | 正确 | G1 GPIO Glitch Filter |
| 35 | 机械按键弹跳是毫秒级，滤波器管不了 | 已改正（降级）：原写"几十毫秒"，无来源，改为定性 | G1 滤波时长按采样周期算 |
| 36 | 中断 + 队列 + 50 ms 时间戳消抖的按键模板 | 正确 | G1 应用示例 + FreeRTOS 队列 API |
| 37 | 低功耗三条路：gpio_wakeup 仅 light 任意 IO；ext0 单脚 RTC；ext1 多脚 RTC 同极性 | 正确 | G3 Wakeup Sources |
| 38 | 深睡 GPIO 唤醒信号至少 3 个 RTC 慢时钟周期 | 正确 | G3 esp_sleep_enable_gpio_wakeup_on_hp_periph_powerdown 注 |
| 39 | RC_SLOW 136 kHz ≈ 7.4 µs/周期；32.768 kHz ≈ 30.5 µs/周期 | 正确 | 同上注 |
| 40 | 内部上下拉默认由驱动按唤醒电平配，外部有上拉要关内部 | 正确 | 同上注（ESP_SLEEP_GPIO_ENABLE_INTERNAL_RESISTORS） |
| 41 | RTC_PERIPH 掉电时 ext1 靠 HOLD 维持，醒来要 `rtc_gpio_hold_dis()` | 正确 | G3 External Wakeup ext1 |
| 42 | `rtc_gpio_isolate()` 可降深睡电流；ISR 栈比全局 ISR 更紧、`IRAM_ATTR` 只在 `ESP_INTR_FLAG_IRAM` 时必须 | 正确 | G3 Configuring IOs + G1 gpio_isr_handler_add 注 |

## V2 `touch-camera.mdx`（48 条）

证据标签：

- T1 = [ESP-IDF v6.1.1 Capacitive Touch Sensor（ESP32-S3）](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/cap_touch_sens.html)
- T2 = [ESP Hardware Design Guidelines（ESP32-S3）Schematic Checklist](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html)（Touch Sensor 节）
- T3 = [esp32-camera README](https://github.com/espressif/esp32-camera)
- T4 = `components/esp_driver_touch_sens/include/driver/touch_sens.h`（v6.1.1）

| # | 断言 | 结论 | 证据 |
| ---: | --- | --- | --- |
| 1 | 手指靠近使通道对地电容变大 | 正确 | T1 Measurement Principle |
| 2 | 电容变大 → 充放电变慢 → 锯齿周期变长 | 正确 | 同上 |
| 3 | 计数固定次数充放电花掉的时钟周期，得到 raw data | 正确 | 同上 |
| 4 | S3 是 V2：触摸时计数变大，与 V1（ESP32）相反 | 正确 | T1 版本表 |
| 5 | V1=ESP32，V2=S2/S3，V3=P4/H4/S31 | 正确 | T1 版本表 |
| 6 | C3/C6/H2 不在触摸版本表里 | 正确 | T1 版本表 |
| 7 | `charge_duration_ms` 与 `meas_interval_us` 决定节奏 | 正确 | T1 Measurement Principle |
| 8 | 14 个触摸通道映射 GPIO1～14 | 正确 | T1 通道表 + T2 Touch Sensor |
| 9 | CH0 是内部通道、不引出 | 正确 | T1 通道表 |
| 10 | 只有 GPIO14 能驱动屏蔽电极 | 正确 | T2 Touch Sensor |
| 11 | S3 触摸未通过 CS 测试、场景受限 | 正确 | T2 Touch Sensor Attention |
| 12 | 新驱动四层：controller/channel/filter/callbacks | 正确 | T1 各节 + T4 |
| 13 | 函数名：touch_sensor_new_controller/new_channel/config_filter/register_callbacks/enable/start_continuous_scanning | 正确 | T4 |
| 14 | S3 只支持一组采样配置、不能跳频 | 正确 | T1 Terminology |
| 15 | 通道号 = 引脚号（CH5 = GPIO5） | 正确 | T1 通道表 |
| 16 | `TOUCH_SENSOR_DEFAULT_BASIC_CONFIG(1, sample_cfg)` 用法 | 正确 | T1 控制器管理 |
| 17 | 连续扫描会每轮自动更新数据 | 正确 | T1 Continuous Scan |
| 18 | 超过 benchmark + active_threshold 判按下，低于则释放 | 正确 | T1 Callback |
| 19 | active_hysteresis 与 debounce_cnt 抑制抖动/噪声 | 正确 | T1 Callback Note |
| 20 | benchmark 由滤波器配置决定更新；按下期间不应跟着跑，但暂停/速度取决于配置 | 已改正（降级）：原写"硬件自动跟踪、按下不能跟" | T1 Filter Configuration |
| 21 | 防水 guard 是环形电极，触发后暂停全部测量 | 正确 | T1 Waterproof |
| 22 | 防水 shield 是整面网格，与当前通道同步充放电并按扰动重配阈值 | 正确 | T1 Waterproof |
| 23 | 近距感应用大面积铜箔 + `scan_times` 多轮累加，读 `TOUCH_CHAN_DATA_TYPE_PROXIMITY` | 正确 | T1 Proximity |
| 24 | 降噪通道是内部 CH0，各通道读数减它 | 正确 | T1 Denoise |
| 25 | 降噪算例：10000−100=9900；12 位 100×16=1600 → 8400 | 正确 | T1 Denoise 原文 |
| 26 | light sleep 任意已注册通道可唤醒 | 正确 | T1 Sleep Wake-up |
| 27 | deep sleep 需 `deep_slp_chan`；RTC_PERIPH 掉电时只有它能唤醒 | 正确 | T1 Sleep Wake-up |
| 28 | 睡眠中不能读/配，要读走 ULP 驱动 | 正确 | 同上 |
| 29 | 省电六手段（减通道、拉长间隔、减 charge_times、self-bias、降幅度、降 charge_speed） | 正确 | T1 Power Consumption |
| 30 | 串联电阻 470Ω～2kΩ、推荐 510Ω | 正确 | T2 Touch Sensor |
| 31 | S3 用 DVP 8 位并口接摄像头，SCCB 是控制面 | 正确 | T3 + S3 LCD_CAM |
| 32 | XCLK 常用 20 MHz，主控给 sensor | 正确 | T3 示例 `xclk_freq_hz = 20000000` |
| 33 | XCLK/PCLK/HREF/VSYNC 分工 | 正确 | DVP 时序 + T3 |
| 34 | OV2640 1600×1200 1/4"、OV3660 2048×1536 1/5"、OV5640 2592×1944 1/4"、GC2145 1600×1200 1/5" | 正确 | T3 Supported Sensor |
| 35 | `camera_config_t` 字段名（pin_sccb_sda/scl、pin_d0～d7、xclk_freq_hz、pixel_format、frame_size、jpeg_quality、fb_count、fb_location、grab_mode、jpeg_buffer_size） | 正确 | T3 示例 |
| 36 | `jpeg_quality` 0～63，数字越小越清晰 | 正确 | T3 注释 |
| 37 | 1 个缓冲等 VSYNC 再启 DMA；≥2 连续模式、帧率约翻倍 | 正确 | T3 Important to Remember |
| 38 | ≥2 缓冲只建议 JPEG | 正确 | T3 同上 |
| 39 | 除 CIF 及以下 + JPEG 外都要求 PSRAM | 正确 | T3 同上 |
| 40 | RGB/YUV 对 PSRAM 写压力大，建议 JPEG 再 `fmt2rgb888`/`frame2bmp` | 正确 | T3 同上 |
| 41 | `CONFIG_CAMERA_PSRAM_DMA` 默认 false，可在运行期 `esp_camera_set_psram_mode()` | 正确 | T3 同上 |
| 42 | RGB565 每像素 2 字节，一帧 = 宽×高×2 | 正确 | 格式定义 |
| 43 | 内存表 37.5/150/198/600/937.5 KB/3.75 MB | 正确 | 逐项复算 |
| 44 | 8 MB 可放 218/54/41/13/8/2 帧 | 正确 | 8388608 ÷ 帧字节数 |
| 45 | PCLK 20 MHz、RGB565 → 10 Mpx/s；QVGA 130、VGA 32、UXGA 5 fps | 正确 | 除法复算 |
| 46 | `jpeg_buffer_size = 0` 按 frame_size 或 `CONFIG_CAMERA_JPEG_MODE_FRAME_SIZE` 推导 | 正确 | T3 注释 |
| 47 | 每个 `esp_camera_fb_get()` 必须配对 `esp_camera_fb_return()` | 正确 | T3 示例 + 驱动语义 |
| 48 | 先摄像头后 WiFi 的初始化顺序 | 已改正（降级）：原写成定论，补"工程经验、组件文档没有强制要求" | T3 未作此要求 |

## V3 `nfc/01-reader-antenna.mdx`（50 条）

证据标签：

- N1 = [MFRC522 数据手册 Rev 3.9](https://www.nxp.com/docs/en/data-sheet/MFRC522.pdf)（§3 Features、Table 1、§8.1.2.3 Table 8、§9.3.4.8、§10.3 Table 149、Table 20）
- N2 = [ST25R3911B 数据手册 DS11793](https://www.st.com/resource/en/datasheet/st25r3911b.pdf)（Features、Table 6、§1）
- N3 = [AN4974 Rev 3](https://www.st.com/resource/en/application_note/an4974-antenna-matching-for-st25r3911bst25r391x-devices-stmicroelectronics.pdf)（§4.1、§4.2、§4.3、§5.1、§5.2）
- N4 = [MF1S50YYX_V1 Rev 3.0](https://www.nxp.com/docs/en/data-sheet/MF1S50YYX_V1.pdf)（Table 9、§8.2.4）
- N5 = [AN10833](https://www.nxp.com/docs/en/application-note/AN10833.pdf)（Table 5、Table 6）

| # | 断言 | 结论 | 证据 |
| ---: | --- | --- | --- |
| 1 | MFRC522 支持 ISO 14443A/MIFARE 与 NTAG | 正确 | N1 §3 Features |
| 2 | ST25R3911B 支持 14443A/B、15693、18092、FeliCa | 正确 | N2 Features |
| 3 | MFRC522 主机接口 SPI 10 Mbit/s、I2C、UART | 正确 | N1 Features |
| 4 | ST25R3911B SPI 6 Mbit/s | 正确 | N2 Features |
| 5 | FIFO 64 / 96 字节 | 正确 | N1 Features + N2 Features |
| 6 | 供电 MFRC522 2.5～3.6 V（典型 3.3） | 已改正：原写 2.5～3.3 | N1 Table 1 |
| 7 | ST25R3911B 2.4～5.5 V | 正确 | N2 Features |
| 8 | 40 Ω 是 TX1–TX2 匹配天线的测试条件 | 正确 | N1 Table 1 注 8 |
| 9 | ST25R3911B 差分输出最高 1.4 W、带 AAT | 正确 | N2 Features |
| 10 | 晶振 27.12 MHz（MFRC522）/ 13.56 或 27.12 MHz（ST） | 正确 | N1 Features + N2 Features |
| 11 | MFRC522 读/写典型距离 50 mm（取决于天线与调谐） | 正确 | N1 Features |
| 12 | MFRC522 Rev 3.9 是 2016 年版本 | 已改正（降级）：原写"最后一版"，改为"我核对到的是" | N1 封面 |
| 13 | SPI 地址字节：bit7 读写、bit6～1 地址、bit0=0 | 正确 | N1 §8.1.2.3 Table 8 |
| 14 | 写 `(reg<<1)&0x7E`、读再或 0x80 | 正确 | 同上 |
| 15 | VersionReg 地址 0x37，v1.0=0x91、v2.0=0x92 | 正确 | N1 §9.3.4.8 Table 132 |
| 16 | MFRC522 用 SPI 模式 0 | 已改正（降级）：原写"要求 CPOL=0/CPHA=0"，数据手册正文未给文字，改为"多数移植用模式 0，以时序图为准" | N1 SPI 时序图（§8.1.2） |
| 17 | ST25R3911B 首字节高 2 位：00 写/01 读/10 FIFO/11 直接命令 | 正确 | N2 Table 6 |
| 18 | 写 `0x00|addr`、读 `0x40|addr`、命令 `0xC0|cmd` | 正确 | N2 Table 6 |
| 19 | 13.56 MHz 波长约 22.1 m | 正确 | 3.0e8 / 13.56e6 复算 |
| 20 | 读卡器天线工作在近场、本质是磁场线圈 | 正确 | 尺寸远小于波长 |
| 21 | 13.56 MHz 读卡器线圈目标 200～1000 nH | 正确 | N3 §5.2 |
| 22 | AN4974 算例：L=926 nH、Rp=2.76 kΩ、自谐振 62.67 MHz、寄生 6.96 pF | 正确 | N3 §4.2、§4.3 |
| 23 | 算例输出 148.76 pF / 141.80 pF | 已改正：实跑 148.77 / 141.81 | 本机复算 |
| 24 | 算例 Q = 34.8 | 已改正：代码跑出 35.0，注明 AN4974 原文为 34.8 | 本机复算 + N3 |
| 25 | 106 kbit/s Type A 的 Q 上限 41 | 正确 | N3 §4.3 |
| 26 | 阻尼电阻 RT=Q·2πfL，算例 631 Ω；实际 820 Ω | 正确 | N3 §4.3 |
| 27 | 天线自谐振通常 50～250 MHz | 正确 | N3 §4.1 |
| 28 | VNA 测 S11 的四个步骤 | 正确 | N3 §4.1 |
| 29 | 手动 trim 与 AAT 两条路；AAT 用 `Calibrate antenna` 直接命令 | 正确 | N2 §1（AAT、D8 命令） |
| 30 | 失谐三来源：匹配电容、金属/电池/人体、外壳与装配 | 正确 | N3 §5.1 |
| 31 | REQA 0x26（7 位） | 正确 | N4 Table 9 |
| 32 | WUPA 0x52（7 位） | 正确 | N4 Table 9 |
| 33 | 防冲突 CL1 0x93 0x20 | 正确 | N4 Table 9 |
| 34 | 选卡 CL1 0x93 0x70 + UID + CRC | 正确 | N4 Table 9 |
| 35 | CL2/CL3 用 0x95 / 0x97 | 正确 | N4 Table 9 |
| 36 | HLTA 0x50 0x00 | 正确 | N4 Table 9 |
| 37 | RATS 0xE0 | 正确 | ISO 14443-4 |
| 38 | SAK 0x04 表示 UID 未取完（级联位） | 正确 | ISO 14443-3 + N5 Table 5/6 |
| 39 | SAK 带 0x20 位表示支持 14443-4 | 正确 | N5 Table 5/6 |
| 40 | REQA/WUPA 是 7 位短帧，BitFramingReg 要设 7 位 | 正确 | N1 §8.1.2 + N4 Table 9 |
| 41 | 防冲突帧不带 CRC，SELECT 带 CRC | 正确 | ISO 14443-3 |
| 42 | 发命令前要置 TxControlReg 的 Tx1RFEn/Tx2RFEn | 正确 | N1 TxControlReg 位定义 |
| 43 | Transceive 命令码 0x0C | 正确 | N1 §10.3 Table 149 |
| 44 | 代码用 0x0F 表示 Idle | 已改正：0x0F 是 SoftReset，Idle 是 0x00 | N1 §10.3 Table 149 |
| 45 | MFAuthent 0x0E，参数为块地址 + 密钥类型 + 6 字节密钥 + 4 字节 UID | 正确 | N1 §10.3.1.9 |
| 46 | Classic 认证命令 0x60/0x61、读 0x30、写 0xA0 | 正确 | N4 Table 9 |
| 47 | Classic 是三轮互认证，之后 Crypto1 加密 | 正确 | N4 §8.2.4 |
| 48 | 软掉电最大 10 µA、硬掉电最大 5 µA | 正确 | N1 Table 1 |
| 49 | ST25R3911B 有电容传感、低功耗 RC 振荡器与唤醒定时器 | 正确 | N2 Description |
| 50 | AN10833 的识别流程：先用 ATQA/SAK 缩小范围，ATQA 不足以单独定卡型 | 已改正：原写"明确提醒不要用 ATQA" | N5 Table 5/6 + N4 ATQA 说明 |

## V4 `nfc/02-cards-ndef.mdx`（52 条）

证据标签：

- C1 = [NTAG213/215/216 数据手册 Rev 3.2](https://www.nxp.com/docs/en/data-sheet/NTAG213_215_216.pdf)（§8.5 Figure 5～7、§8.5.1、§8.5.2、§8.5.3、§8.5.4 Table 4、§8.5.7 Table 8、§10.1 Table 28、Features）
- C2 = [MF1S50YYX_V1 Rev 3.0](https://www.nxp.com/docs/en/data-sheet/MF1S50YYX_V1.pdf)（§8.2.4、§8.6.3、§8.7、§9.1）
- C3 = [AN10833](https://www.nxp.com/docs/en/application-note/AN10833.pdf)（§4、Table 1、Table 5、Table 6）
- C4 = [TI SLOA227B](https://www.ti.com/lit/an/sloa227b/sloa227b.pdf)（§5.2.1.2.1 Figure 15）
- C5 = [NFC Forum NDEF 1.0 规范页](https://nfc-forum.org/build/specifications/data-exchange-format-ndef-technical-specification)
- C6 = [NFC Forum URI RTD 规范页](https://nfc-forum.org/build/specifications/uri-record-type-definition-technical-specification)
- C7 = [Android NFC 基础](https://developer.android.com/develop/connectivity/nfc/nfc) 与 [HCE](https://developer.android.com/develop/connectivity/nfc/hce)

| # | 断言 | 结论 | 证据 |
| ---: | --- | --- | --- |
| 1 | Classic 1K = 1024 B、16 扇区 × 4 块 | 正确 | C2 §8.6 |
| 2 | Classic 4K = 4096 B、32 个 4 块扇区 + 8 个 16 块扇区 | 正确 | MF1S70 结构 |
| 3 | Classic 1K SAK 0x08、4K SAK 0x18 | 正确 | C3 Table 6 |
| 4 | DESFire 是 Type 4 Tag、SAK 0x20 | 正确 | C3 Table 5/6 |
| 5 | NTAG213/215/216 用户区 144/504/888 B | 正确 | C1 Features |
| 6 | NTAG 是 NFC Forum Type 2 Tag / ISO 14443A | 正确 | C1 Features |
| 7 | NTAG 无密码学，只有 32 位密码 + 锁定 | 正确 | C1 §8.8 |
| 8 | Classic 容量与扇区结构见 MF1S50/MF1S70 | 正确 | C2 |
| 9 | SAK 值见 AN10833 Table 6 | 已改正：原写 Table 4 | C3 Table 6 |
| 10 | 4K 后 8 个扇区每扇区 16 块，块地址不是扇区×4 | 正确 | MF1S70 结构 |
| 11 | trailer = Key A 6 B + 访问位 4 B + Key B 6 B | 正确 | C2 §8.6.3 |
| 12 | 访问位每块 3 位、原码反码互补，不互补锁死扇区 | 正确 | C2 §8.7 |
| 13 | 读 trailer：Key A 回 0；Key B 配成可读时回真实数据 | 已改正：原写"密钥不回传、全 0"，笼统 | C2 §8.6.3 |
| 14 | Classic 认证是三轮互认证，之后 Crypto1 加密 | 正确 | C2 §8.2.4 |
| 15 | NTAG213 共 45 页（0～44） | 正确 | C1 Fig 5 |
| 16 | NTAG215 共 135 页（0～134） | 正确 | C1 Fig 6 |
| 17 | NTAG216 共 231 页（0～230） | 正确 | C1 Fig 7 |
| 18 | 页 00h～01h 放 7 字节 UID；BCC0 在 00h 字节 3、BCC1 在 02h 字节 0；02h 字节 2～3 静态锁位；03h 是 CC | 已改正：原句把 UID 与校验字节的位置混在一起 | C1 §8.5.1 Fig 8～9 |
| 19 | BCC0 = CT ⊕ UID0～2（CT=0x88），BCC1 = UID3～6 | 已改正：补 CT=0x88 | C1 §8.5.1 |
| 20 | 静态锁位按页锁定 | 正确 | C1 §8.5.2 |
| 21 | 静态锁位只覆盖 03h～0Fh | 已改正：补范围 | C1 §8.5.2 |
| 22 | 动态锁位页 28h/82h/E2h（40/130/226） | 已改正：原只给十进制 | C1 §8.5.3 |
| 23 | 动态锁位粒度 213 为 2 页、215/216 为 16 页 | 已改正：补粒度 | C1 §8.5.3 |
| 24 | NTAG213 出厂 CC = E1 10 12 00 | 正确 | C1 §8.5.4 Fig 13 |
| 25 | CC 字节 2 = 12h/3Eh/6Dh，对应 NDEF 144/496/872 B | 正确 | C1 Table 4 |
| 26 | CC 写入按位或、不可逆 | 正确 | C1 §8.5.4 |
| 27 | TLV 开销 3 字节（03 + 长度 + FE） | 正确 | C4 §5.2.1.2.1 + T2T |
| 28 | NDEF 记录头 4 字节 | 正确 | C5 |
| 29 | URI 记录 payload 首字节是前缀码 | 正确 | C6 |
| 30 | 24 B 记录 + TLV = 27 B，144−27=117 B | 正确 | 算术 |
| 31 | 前缀 0x04 时记录 16 B、含 TLV 19 B、余 125 B | 正确 | 算术 |
| 32 | TNF 0x00～0x07 的八种取值 | 正确 | C5（付费规范；与 Android NdefRecord、Zephyr enum 一致） |
| 33 | Header 位：MB7 / ME6 / CF5 / SR4 / IL3 / TNF2～0 | 正确 | C5 |
| 34 | TNF 0x07 是 Reserved，不得使用 | 正确 | C5 |
| 35 | URI 前缀 0x01～0x04 = http://www.、https://www.、http://、https:// | 正确 | C6；与 Zephyr `nfc_ndef_uri_rec_id` 一致 |
| 36 | `D1 01 14 55 00 ...` 是 24 字节 URI 记录 | 正确 | 算术 + C5 |
| 37 | TLV 标签 00/01/02/03/FD/FE | 正确 | T2T 规范 + C4 |
| 38 | 长度 <255 用 1 字节，否则 FF + 2 字节大端 | 正确 | T2T 规范 |
| 39 | TI 例子：CC `E1 10 06 00`，块 4 起 `03 19 D1 01 15 54 ... FE` | 正确 | C4 §5.2.1.2.1 Figure 15 |
| 40 | NTAG WRITE 命令 0xA2，一次一页 4 字节 | 正确 | C1 §9.1 Table 22 |
| 41 | WRITE 的 4 位 ACK 是 1010b | 正确 | C1 ACK/NAK |
| 42 | FAST_READ 命令 0x3A | 正确 | C1 Table 22 |
| 43 | GET_VERSION 命令 0x60，回 8 字节 | 正确 | C1 §10.1 Table 26 |
| 44 | 响应字节：00h/04h/04h/02h/01h/00h/0Fh 或 11h 或 13h/03h | 正确 | C1 Table 28 |
| 45 | 产品类型字节 04h=NTAG、03h=Ultralight、01h=DESFire | 已改正：原写"低 4 位" | C3 Table 1 |
| 46 | 数据保持 10 年、擦写 10 万次 | 正确 | C1 Features |
| 47 | Android 读标签用 NfcAdapter + Ndef/NdefMessage | 正确 | C7 NFC basics |
| 48 | HCE 用 HostApduService，模拟 14443-4 APDU 交换 | 正确 | C7 HCE |
| 49 | AN10833：SAK 按位判断、不整字节比；NTAG 用 GET_VERSION | 已改正：原写"不要用 ATQA/SAK 判断卡型" | C3 Table 5/6 注 |
| 50 | 克隆风险三条：UID 明文、Classic 密钥可泄露、NTAG 密码明文 | 正确 | C1 §8.8 + C2 §8.2.4 |
| 51 | 抗金属标签靠隔磁片改变失谐 | 正确 | 天线近场原理 |
| 52 | 选型表：NTAG216 用户区 888 B、更大用 Type 4 | 正确 | C1 Features + Type 4 结构 |

## 本机实测

- 只含本线 4 个 V 任务的临时 round（`%TEMP%\r27v.json`，未入库）：`gate --strict` → 4 页，错误 0，告警 0，exit 0。
- `sources --round` → 21 个 URL 全部 200，失败 0 / 21（NXP、ST、TI、NFC Forum、Android、Espressif）。
- 六项固定检查：`check_sidebar.js` "sidebars.ts OK"；`check_docid.py` 748 文件 id 一致；`check_jsx_safe.py` 指定 4 页 0 处；`check_links.py` 全部有效；`check_mdx_all.py` 748 文件 0 问题；`check_frontmatter.py` 748 文件 0 问题。
- `git diff --check` 通过；四页行数（frontmatter 后非空）341 / 294 / 300 / 305，均未下降。

## 未改与遗留

- `touch-camera` 的「先摄像头后 WiFi」是工程经验，组件 README 没有这条要求，正文已注明；`charge_duration_ms` 的语义在 ESP-IDF 文档里一处写"时长"、一处写"充放电次数"，本轮无法判定哪个是笔误，未改正文。
- `nfc/02` 的 TNF 表与 URI 前缀表引自 NFC Forum 付费规范（规范页可打开，全文需购买/登录）。数值与 Android `NdefRecord` 常量、Zephyr/Nordic 的 `nfc_ndef_uri_rec_id` 枚举一致，未改数值，结论记为"正确（标准原文需付费）"。
- 未改 `sidebars.ts`、未新增/删除页面、未动 E1/E2/Q 页与 `wiki_state.json`。
