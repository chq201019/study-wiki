# 第 18 轮校验线 V 报告

四页全部是第 17 轮新建/扩写、从未过 V 的页：GNSS 两页、lwIP、BLE。本轮逐条抽出可核查的断言（引脚与复用、寄存器位、电压电流、时序、API 名与签名、命令、版本号、帧格式与字段），对照数据手册、协议规范、ESP-IDF 官方文档、Bluetooth Core Specification 与上游源码核对。

- 断言总数 **225**：gnss/01 67、gnss/02 59、lwip 55、ble 44。
- 结论：**正确 218 / 已改正 6 / 无法核实并降级 1**。
- 改动 4 个文件（+13/−10），未新增/删除页面，未碰 sidebars.ts，未改其他任务页。
- 行数（gate 口径，frontmatter 后非空行）：313 / 322 / 374 / 286，均不小于改动前（313 / 322 / 372 / 285）。

## 0. 来源

| 简称 | 文档 | 版本 / 章节 |
| --- | --- | --- |
| NEO-M8 DS | u-blox NEO-M8-FW3 Data Sheet，UBX-15031086 | R14，§1.2～§9.3 |
| M8 PS | u-blox 8 / M8 Receiver Description & Protocol Specification，UBX-13003221 | R28，§8～§32 |
| M8 SUM | u-blox NEO-M8 Product Summary，UBX-16000345 | R11 |
| M10S DS | u-blox MAX-M10S Data Sheet，UBX-20035208 | R08 |
| S3 DS | Espressif ESP32-S3 Series Datasheet | v2.2 |
| ESP32 DS | Espressif ESP32 Series Datasheet | v5.3 |
| IDF lwIP | ESP-IDF Programming Guide — lwIP（stable/esp32） | 在线，2026-12 抓取 |
| Kconfig | esp-idf v6.1.1 `components/lwip/Kconfig` | v6.1.1 |
| HTTP / TLS | ESP-IDF `esp_http_client` / `esp_tls` API Reference | stable/esp32 |
| MQTT | ESP-MQTT 文档（docs.espressif.com/projects/esp-mqtt） | latest |
| BLE 四篇 | ESP-IDF BLE Overview / Device Discovery / Connection / Data Exchange / SMP | stable/esp32 |
| Core 6.0 | Bluetooth Core Specification 6.0，Vol 6 Part B | §4.5.1～§4.5.2 |
| esp-lwip | espressif/esp-lwip `src/include/lwip/opt.h`、`src/core/udp.c`、`src/api/sockets.c` | master |

四个页面 `## 参考资料` 里的 21 个 URL 全部实测 200（见 §5）。

## 1. docs/hardware/gnss/01-module-antenna.mdx（67 条）

| # | 断言 | 结论 | 依据 |
| --- | --- | --- | --- |
| 1 | GNSS 链路分天线/馈电与匹配/射频前端/基带/主控五段 | 正确 | NEO-M8 DS §1.4 框图（Figure 1）与 §1.20～§1.21 |
| 2 | 信号频率 1575.42 MHz | 正确 | NEO-M8 DS §1.5.1（GPS L1C/A 1575.42 MHz） |
| 3 | 有源天线带 LNA，需直流馈电 | 正确 | NEO-M8 DS §1.20（passive and active antenna）、§1.21 |
| 4 | M8N：TCXO / Flash / SAW+LNA / 2.7～3.6 V | 正确 | NEO-M8 DS §1.2 特性表、§9.3 Table 18「TCXO, flash, SAW, LNA」、§4.2 |
| 5 | M8Q：TCXO / ROM / SAW+LNA | 正确 | NEO-M8 DS §9.3「TCXO, ROM, SAW, LNA」 |
| 6 | M8M：晶振 / ROM / 无额外 SAW+LNA / 1.65～3.6 V | 正确 | NEO-M8 DS §9.3「crystal, ROM」、§1.1「M8J/N/Q feature an additional front-end LNA/SAW」、§4.2 |
| 7 | M8J：晶振 / Flash / SAW+LNA / 汽车级 | 正确 | NEO-M8 DS §9.3「crystal, flash, SAW, LNA」、§1.1 automotive 表述、§1.2 Grade 列 |
| 8 | 「T = TCXO、C = Crystal」标注在 §1.2 表尾 | 正确 | NEO-M8 DS p5 表尾原文 |
| 9 | 四个变体最多三系统并发、72 通道 | 正确 | NEO-M8 DS §1.1「up to three GNSS」、§1.3「72-channel」 |
| 10 | M8N/Q 性能最好、M8M 成本敏感 | 正确 | NEO-M8 DS §1.1 原文 |
| 11 | TCXO 抗温漂、弱信号捕获与重捕更快 | 正确 | NEO-M8 DS §1.18.1 |
| 12 | 跟踪灵敏度 −167（TCXO）对 −164 dBm（晶振） | 正确 | NEO-M8 DS §1.3 Table 1（N/Q 行 −167；J/M 行 −164） |
| 13 | Galileo 冷启动 45 s（N/Q）对 57 s（J/M） | 正确 | NEO-M8 DS §1.3 Table 1 Galileo 列 |
| 14 | Flash 版可升级固件、可存 AssistNow Offline；ROM 版不能 | 正确 | NEO-M8 DS §1.1、§1.6.2、§1.6.3 |
| 15 | M8M 少 SAW/LNA，四款里功耗最低 | 正确 | NEO-M8 DS §1.1、§1.2、§4.3 Table 11 |
| 16 | M10S 支持四星座（GPS/Galileo/GLONASS/北斗） | 正确 | M10S DS §1.1 原文 |
| 17 | M10S 水平 1.5 m CEP | 正确 | M10S DS §1.2 Table 2 五组合全 1.5 m |
| 18 | M10S 冷启动 23～28 s（随星座组合） | 正确 | M10S DS §1.2 Table 2（28/23/27/28/23） |
| 19 | M10S 热启动 1 s | 正确 | M10S DS §1.2 Table 2 |
| 20 | M10S 最大更新率「默认 10 Hz（默认星座组合），高性能 20 Hz」 | **已改正** | 10/20 Hz 只属 GPS+Galileo；出厂默认是 GPS+Galileo+北斗 B1I（M10S DS §1.3），Table 2 该组合默认 3 Hz、高性能 12 Hz。页已改为分组合写法 |
| 21 | M10S 跟踪灵敏度 −167 dBm | 正确 | M10S DS §1.2 Table 2 五组合全 −167 |
| 22 | M10S 备份：硬件备份 + 软件待机，V_BCKP 独立 | 正确 | M10S DS §1.5「Power save modes: Hardware backup mode and software standby mode」、§4 V_BCKP |
| 23 | M8N 水平 2.5 m CEP（GPS+GLONASS） | 正确 | NEO-M8 DS §1.3 Table 1 与脚注 3（CEP 50%、24 h 静态、−130 dBm、>6 SV） |
| 24 | M8N 冷启动 26 s、热启动 1 s | 正确 | NEO-M8 DS §1.3 Table 1 |
| 25 | M8N 5 Hz 并发 / 10 Hz 单系统；M8Q 单系统 18 Hz | 正确 | NEO-M8 DS §1.3 Table 1（GPS&GLONASS 5/10，单系统 10，M8Q 18） |
| 26 | M8N 一列取 §1.3 Table 1，M10S 取 §1.2 Table 1/2 | 正确 | 两份数据手册章节号逐一核对 |
| 27 | NEO-M8 三路供电：VCC / VDD_USB / V_BCKP | 正确 | NEO-M8 DS §2.1 Table 6、§4.2 Table 10 |
| 28 | VCC 2.7～3.6 V（M8M 1.65～3.6 V） | 正确 | NEO-M8 DS §4.2 Table 10 两行 |
| 29 | VCC 最大 67 mA | 正确 | NEO-M8 DS §4.3 Table 11「Max. supply current … 67 mA … All」 |
| 30 | 67 mA 用来选电源（脚注 13）、30 mA 量级用来算电池（脚注 14） | 正确 | NEO-M8 DS Table 11 脚注 13/14 原文 |
| 31 | VDD_USB 3.0～3.6 V | 正确 | NEO-M8 DS §4.2 Table 10 |
| 32 | V_BCKP 1.4～3.6 V、典型 15 µA（1.8 V、VCC=0） | 正确 | NEO-M8 DS §4.2 Table 10（I_BCKP 15 µA，条件写明） |
| 33 | 硬件备份模式保 RTC、备份 RAM、星历/历书/位置/时间 | 正确 | NEO-M8 DS §1.18.2 |
| 34 | 30 天备份域 10.8 mAh | 正确 | 复算：15 µA × 24 h × 30 = 10.8 mAh（输入来自 Table 10） |
| 35 | 配置可永久保存，用 UBX-CFG-CFG（§32.10.3） | 正确 | NEO-M8 DS §3；M8 PS §32.10.3 |
| 36 | 改星座后必须保存并复位才生效（§32.10.13） | 正确 | M8 PS §32.10.13 注释（Galileo → CFG-CFG → CFG-RST hardware reset） |
| 37 | UART/DDC 共用（D_SEL 高或悬空）、SPI 用同组（D_SEL=GND）、USB 独立 | 正确 | NEO-M8 DS §3.1 Table 8 |
| 38 | UART 默认 9600 8N1 | 正确 | NEO-M8 DS §8 Table 15 |
| 39 | DDC 最高 400 kbit/s | 正确 | NEO-M8 DS §1.17.4、§4.5 |
| 40 | SPI 最高 5.5 MHz、125 kB/s | 正确 | NEO-M8 DS §1.17.3 |
| 41 | USB 2.0 全速 12 Mbit/s | 正确 | NEO-M8 DS §1.17.2 |
| 42 | SPI tbit 180 ns、tbyte 8 µs、tINIT 10 µs、tDES 1 ms | 正确 | NEO-M8 DS §4.4.1 Table 13 |
| 43 | UART 默认输出 GGA/GLL/GSA/GSV/RMC/VTG/TXT 七条 | 正确 | NEO-M8 DS §8 Table 15 |
| 44 | TIMEPULSE 第 3 脚，默认 1 Hz、上升沿、脉宽 100 ms | 正确 | NEO-M8 DS §2.1 Table 6（pin 3）、§8 Table 15 |
| 45 | EXTINT 第 4 脚，频率辅助最高 500 kHz、高低各不短于 50 ns | 正确 | NEO-M8 DS §1.14.2、§2.1 Table 6 |
| 46 | TIMEPULSE 0.25 Hz～10 MHz，RMS 30 ns、99% 60 ns | 正确 | NEO-M8 DS §1.3 Table 1、§1.15 |
| 47 | 有源天线最小增益 15 dB、最大 50 dB（M8M）/30 dB（N/J/Q）、NF 1.5 dB | 正确 | NEO-M8 DS §1.20 Table 5 与脚注 10/11（PDF 文本层把 50/30 粘成 5010/3011，逐页核对） |
| 48 | VCC_RF = VCC − 0.1 V、最大 50 mA | 正确 | NEO-M8 DS §4.2 Table 10 |
| 49 | RF_IN 绝对最大 15 dBm、源阻抗 50 Ω | 正确 | NEO-M8 DS §4.1 Table 9 |
| 50 | LNA_EN 第 14 脚、可关天线供电 | 正确 | NEO-M8 DS §2.1 Table 6、§1.21 |
| 51 | 天线监控 scd/ocd/pdwnOnSCD 位、短路自动断电 | 正确 | M8 PS §32.10.1（scd / ocd / pdwnOnSCD） |
| 52 | λ = 19.0 cm、λ/4 = 4.76 cm | 正确 | 复算：3.0e8 / 1575.42e6 = 0.19042 m；频率见 NEO-M8 DS §1.5.1 |
| 53 | 贴片天线地平面要求、天线下方保留整块地 | 正确 | NEO-M8 DS §1.20 与 §7.2.3（RF 处理建议） |
| 54 | MSL 4 | 正确 | NEO-M8 DS §7.2.1 |
| 55 | 贴片天线约 10 pF、同轴线 50～80 pF/m | 正确 | NEO-M8 DS §7.2.3 原文 |
| 56 | 冷/温/热启动定义、星历 4 小时过期、冷启动解调 18～36 s | 正确 | M8 PS §14 原文 |
| 57 | TTFF：N/Q 26/29/45/1/2 s，J/M 26/30/57/1/3 s | 正确 | NEO-M8 DS §1.3 Table 1（条件 −130 dBm，Galileo −127 dBm） |
| 58 | AssistNow Online 有效期「数小时」 | **无法核实并降级** | M8 PS §1.6.1 只讲机制，没给 Online 有效期；已改为「随星历有效（约 4 小时）」，按 §14 的星历有效期表述 |
| 59 | AssistNow Offline 最长 35 天、只覆盖 GPS+GLONASS | 正确 | NEO-M8 DS §1.6.2 与注释 |
| 60 | AssistNow Autonomous Flash 6 天 / ROM 3 天，ROM 仅 GPS | 正确 | NEO-M8 DS §1.6.3 |
| 61 | 灵敏度 −167（跟踪）/ −148（冷）/ −157（热）dBm，脚注 6 好外部 LNA | 正确 | NEO-M8 DS §1.3 Table 1 与脚注 6 |
| 62 | 速度 0.05 m/s、航向 0.3°，条件 30 m/s 50% | 正确 | NEO-M8 DS §1.3 与脚注 2 |
| 63 | PSMCT 更新周期 1～10 s、PSMOO 大于 10 s | 正确 | M8 PS §13.2.1 原文 |
| 64 | Table 11 电流：采集 32/24、跟踪 30/21、PSM 1 Hz 13/5.3 mA | 正确 | NEO-M8 DS §4.3 Table 11（3.0 V，GPS+GLONASS） |
| 65 | 周期定位平均电流约 1.53 mA | 正确 | 复算：(30 s×30 mA + 570 s×0.03 mA)/600 s = 1.5285 mA |
| 66 | 9600 8N1 每秒约 960 字节 | 正确 | 复算：9600 bit/s ÷ 10 bit/字节 = 960 B/s |
| 67 | ESP-IDF UART/GPIO/esp_timer API 与 PPS 中断写法 | 正确 | ESP-IDF `driver/uart.h`、`driver/gpio.h`、`esp_timer.h` 的公开 API |

## 2. docs/hardware/gnss/02-nmea-ubx.mdx（59 条）

| # | 断言 | 结论 | 依据 |
| --- | --- | --- | --- |
| 1 | 默认同时开 NMEA/UBX；UART 输入自动接受 UBX/NMEA/RTCM | 正确 | NEO-M8 DS §8 Table 15（UART input 行） |
| 2 | NMEA 是 ASCII、UBX 是二进制 | 正确 | NEO-M8 DS §1.16 Table 4 |
| 3 | NMEA 经纬度 5 位小数分约 1.8 cm；UBX 1e-7 度约 1.1 cm、高度毫米 | 正确 | M8 PS §31.1.5、§32.17.17.1（height/hMSL 单位 mm）；复算 1e-5′ ≈ 1.86 cm、1e-7° ≈ 1.11 cm |
| 4 | 两种协议可在同一端口交错输出 | 正确 | NEO-M8 DS §8 Table 15「supports interleaved UBX and NMEA messages」 |
| 5 | NMEA 帧五段：$ / 地址 / 数据 / *hh / CRLF | 正确 | M8 PS §31.1.1 |
| 6 | 地址前两字母 Talker ID，后三为语句名 | 正确 | M8 PS §31.1.2 |
| 7 | 校验和 = $ 与 * 之间所有字符异或，两位十六进制 | 正确 | M8 PS §31.1.1 图与 §31.2 各示例 |
| 8 | 一帧最长 82 字符，Limit82 强制该上限 | 正确 | M8 PS §31.1.3 NMEA flags「Limit82 … maximum of 82 characters」 |
| 9 | 空字段表示「无有效值」，不是 0 | 正确 | M8 PS §31.1.8 |
| 10 | Talker ID：GP/GL/GA/GB/GN；GB 是 u-blox 扩展、NMEA 4.11 才定义 | 正确 | M8 PS §31.1.2 表与脚注「Only NMEA 4.11 defines the GB talker ID」 |
| 11 | 默认 NMEA 4.10，可切 4.00/2.3/2.1；北斗/Galileo 要 4.10 | 正确 | M8 PS §31.1.3「default NMEA version is 4.10」 |
| 12 | 无定位但有时间输出 `$GPGLL,,,,,124924.00,V,N*42`；冷启动 `$GPGLL,,,,,,V,N*64` | 正确 | M8 PS §31.1.8 原文两行逐字符核对 |
| 13 | GGA 17 个字段，字段顺序与本页一致 | 正确 | M8 PS §31.2.4.1（Number of fields 17） |
| 14 | GGA quality：0 无定位/1 单点/2 差分/4 RTK 固定/5 RTK 浮动/6 推算 | 正确 | M8 PS §31.1.6 脚注（Position fix flags） |
| 15 | GGA numSV 范围 0～12 | 正确 | M8 PS §31.2.4.1「range: 0-12」 |
| 16 | GGA alt 是海拔（AMSL）、sep 是大地水准面差距 | 正确 | M8 PS §31.2.4.1 字段 9/11 描述 |
| 17 | RMC 字段 1/2/7/8/9/12 与单位（节、度、ddmmyy、posMode） | 正确 | M8 PS §31.2.14.1 字段表 |
| 18 | RMC 速度为节，1 节=1.852 km/h；VTG 同时给节与 km/h | 正确 | M8 PS §31.2.14.1（spd 单位 knots）、§31.2.18.1（sogn/sogk） |
| 19 | GSA 最多 12 颗、不足补空、多系统每系统一条 | 正确 | M8 PS §31.2.11.1 注释与 §31.1.7 |
| 20 | GSA opMode M/A、navMode 1/2/3 | 正确 | M8 PS §31.2.11.1 字段 1/2 |
| 21 | GSV 一条最多 4 颗星、numMsg/msgNum/numSV 含义 | 正确 | M8 PS §31.2.13.1「Only four satellite details are transmitted in one message」 |
| 22 | cno 单位 dBHz、范围 0～99、未跟踪时为空 | 正确 | M8 PS §31.2.13.1 字段 7「range: 0-99, null when not tracking」 |
| 23 | 多系统时 GSV 的 Talker ID 按系统分开 | 正确 | M8 PS §31.1.7 与 §31.2.13.1 |
| 24 | VTG 字段 9 是 posMode | 正确 | M8 PS §31.2.18.1 字段 9 |
| 25 | GLL 最短，只有经纬度/时间/状态/模式 | 正确 | M8 PS §31.2.5.1 字段结构 |
| 26 | 度分换算 4717.112671 → 47.28521118、00833.914843 → 8.56524738 | 正确 | M8 PS §31.1.5 示例；复算 17.112671/60=0.285211183、33.914843/60=0.565247383 |
| 27 | 示例帧换算 47.2852332 / 8.5652650 | 正确 | 复算 4717.11399、00833.91590（与 §31.2.4.1 示例帧一致） |
| 28 | 只取两位小数分钟差 0.00399′ ≈ 7.4 m | 正确 | 复算：0.00399/60×111320 m ≈ 7.4 m |
| 29 | 1e-5′ ≈ 1.85 cm、1e-7° ≈ 1.1 cm（按 111.3 km/°） | 正确 | 复算 |
| 30 | 默认基准 WGS84 | **已改正（出处）** | 原引「数据手册 §1.16、协议规范 §31.1.5」都不讲基准；改为协议规范 §8.7 与 §31.2.4.1 GGA 注释 |
| 31 | GNSS 参考框架差异亚厘米级（§8.7） | 正确 | M8 PS §8.7「small (generally sub-cm) differences」 |
| 32 | NMEA UTC 四舍五入到 0.01 s | 正确 | M8 PS §9.6 原文 |
| 33 | UBX 的 year…sec 是四舍五入到 0.01 s 的结果，nano 修正 | 正确 | M8 PS §9.6 |
| 34 | nano 范围 −5 ms～+995 ms | 正确 | M8 PS §9.6「−5000000 (−5 ms) to +994999999 (nearly 995 ms)」 |
| 35 | 2011-12-31 23:59:59.9993 → 2012-01-01 00:00:00 + nano −700000 | 正确 | M8 PS §9.6 极端例子逐字核对 |
| 36 | 闰秒可能出现 23:59:60 | 正确 | M8 PS §9.7 |
| 37 | 直接取 NMEA 秒字段，误差上限 5 ms | 正确 | 由 §9.6 四舍五入到 0.01 s 推得 |
| 38 | UBX 帧：B5 62 / Class / ID / Length（仅载荷、小端）/ Payload / CK_A CK_B | 正确 | M8 PS §32.2 |
| 39 | 校验为 8 位 Fletcher，覆盖 Class 到载荷结束 | 正确 | M8 PS §32.4 |
| 40 | NAV-PVT 长度固定 92 字节 | 正确 | M8 PS §32.17.17.1「Length (Bytes) 92」 |
| 41 | NAV-PVT 偏移：iTOW 0、year 4、nano 16、fixType 20、numSV 23、lon 24、lat 28、height 32、hMSL 36、hAcc 40、vAcc 44、gSpeed 60、pDOP 76 | 正确 | M8 PS §32.17.17.1 偏移表逐行核对 |
| 42 | fixType 0/2/3/4/5 的含义 | 正确 | M8 PS §32.17.17.1（另有 1 = dead reckoning only，未列不影响） |
| 43 | CFG-MSG 载荷 8 字节：msgClass/msgID/rate[6] | 正确 | M8 PS §32.10.18.2 |
| 44 | NMEA Class 0xF0 的 ID：GGA 00/GLL 01/GSA 02/GSV 03/RMC 04/VTG 05/GST 07 | 正确 | M8 PS §31.1.9 消息总表逐行 |
| 45 | ACK 为 Class 0x05、ID 0x01（ACK-ACK），另有 ACK-NAK | 正确 | M8 PS §32.8.1/§32.8.2、§32.5.1 |
| 46 | CFG-PRT 载荷 20 字节，baudRate 偏移 8、inProto 12、outProto 14 | 正确 | M8 PS §32.10.25.2 |
| 47 | 改波特率时模块可能先在旧/新速率之间切换，ACK 可能收不到 | 正确 | M8 PS §32.10.25.2 注释「may affect baud rate … including the acknowledge message」 |
| 48 | CFG-RATE 载荷 6 字节，measRate 最小 25 ms、navRate 最大 127、timeRef | 正确 | M8 PS §32.10.27.1 |
| 49 | CFG-GNSS 长度 4+8×块数、至少一个系统、每系统至少 4 通道、ACK 后等 0.5 s、Galileo 要保存+硬复位 | 正确 | M8 PS §32.10.13.1 注释逐条 |
| 50 | CFG-CFG 可保存/清除配置（§32.10.3） | 正确 | M8 PS §32.10.3 |
| 51 | TIMEPULSE RMS 30 ns、99% 60 ns | 正确 | NEO-M8 DS §1.3 Table 1 |
| 52 | 时间基准要与可用卫星信号一致、校准线缆延迟、固定准确位置（§19.2） | 正确 | M8 PS §19.2 三条原文 |
| 53 | GPS UTC 参数每 12.5 分钟播发一次（§19.3） | 正确 | M8 PS §19.3「only once every 12.5 minutes」 |
| 54 | TP5 建议测量率与脉冲频率都 1 Hz、align to TOW、grid UTC/GPS、高低电平不短于 50 ns | 正确 | M8 PS §19.2/§19.5 |
| 55 | Static Hold 默认关闭 | 正确 | M8 PS §8.4「By default, static hold mode is disabled」 |
| 56 | CFG-NAV5 的字段名 `staticHoldThreshold` | **已改正** | 实际字段名是 `staticHoldThr`（M8 PS §32.10.19.1 偏移 22）；`staticHoldMaxDist` 保留 |
| 57 | 航向冻结阈值 0.1 m/s（§8.5） | 正确 | M8 PS §8.5「under 0.1m/s」 |
| 58 | 2D 定位用三颗星、高度保持不变（§8.6.1） | 正确 | M8 PS §8.6.1 |
| 59 | DOP/GST/hAcc 的字段来源与单位 | 正确 | M8 PS §31.2.12.1（GST）、§32.17.17.1（hAcc/vAcc mm） |

## 3. docs/course/l5-wireless/lwip.mdx（55 条）

| # | 断言 | 结论 | 依据 |
| --- | --- | --- | --- |
| 1 | ESP-IDF 数据路径：应用 → lwIP → esp_netif → 驱动/射频 | 正确 | IDF lwIP「lwIP … esp_netif … driver」层次说明 |
| 2 | TCP/IP 任务由 `esp_netif_init()` 创建 | 正确 | esp-idf v6.1.1 `components/esp_netif/lwip/esp_netif_lwip.c`：`esp_netif_init()` 内调用 `tcpip_init()` |
| 3 | TCP/IP 任务优先级固定 18（`ESP_TASK_TCPIP_PRIO`） | 正确 | IDF lwIP「runs at fixed priority (18, ESP_TASK_TCPIP_PRIO)」 |
| 4 | 亲和性由 `CONFIG_LWIP_TCPIP_TASK_AFFINITY` 控制 | 正确 | IDF lwIP 同段；Kconfig「choice LWIP_TCPIP_TASK_AFFINITY」 |
| 5 | 收件箱大小 `CONFIG_LWIP_TCPIP_RECVMBOX_SIZE` | 正确 | IDF lwIP「Configuration items … RECVMBOX_SIZE」 |
| 6 | BSD Sockets 正式支持，是示例默认写法 | 正确 | IDF lwIP「Supported APIs」 |
| 7 | Netconn「enabled but not supported」 | 正确 | IDF lwIP 原文「enabled but not supported」 |
| 8 | Raw API 单线程设计，ESP-IDF 不支持 | 正确 | IDF lwIP「Raw API … not supported in ESP-IDF」 |
| 9 | TCP/UDP 特性对照（连接、可靠性、顺序、用途） | 正确 | 协议常识，与 lwIP 文档的 socket 类型说明一致 |
| 10 | socket API 地图（sockets.h/netdb.h/inet.h/HTTP/WebSocket/MQTT） | 正确 | IDF 头文件与组件文档 |
| 11 | `SO_RCVTIMEO`/`SO_SNDTIMEO` 可用 | 正确 | Kconfig/`lwipopts.h`：`LWIP_SO_SNDTIMEO 1`；IDF lwIP socket options 表 |
| 12 | `SO_REUSEADDR` 需 `CONFIG_LWIP_SO_REUSE`，默认开 | 正确 | Kconfig `LWIP_SO_REUSE default y`；IDF lwIP「available if CONFIG_LWIP_SO_REUSE」 |
| 13 | `SO_RCVBUF` 需 `CONFIG_LWIP_SO_RCVBUF`，默认关 | 正确 | Kconfig `LWIP_SO_RCVBUF default n`（v6.1.1） |
| 14 | `TCP_NODELAY` 关 Nagle | 正确 | IDF lwIP socket options「TCP_NODELAY」 |
| 15 | `TCP_KEEPIDLE/INTVL/CNT` 三参数 | 正确 | IDF lwIP「Options relating to TCP keepalive probes」 |
| 16 | `IP_ADD_MEMBERSHIP` 加入组播 | 正确 | IDF lwIP 组播选项表 |
| 17 | errno 表（ECONNREFUSED/ETIMEDOUT/ENETUNREACH/EHOSTUNREACH/EADDRINUSE/ECONNABORTED/EINPROGRESS/EALREADY） | 正确 | IDF lwIP「Socket API Errors」八个符号逐条核对 |
| 18 | `select()` 走 VFS，`poll()` 内部用 select 实现，优先 select | 正确 | IDF lwIP「select() via VFS；poll() is implemented by calling select() … using select() directly is recommended」 |
| 19 | 只等 socket 时关 `CONFIG_VFS_SUPPORT_SELECT` 更快 | 正确 | IDF lwIP「disabling CONFIG_VFS_SUPPORT_SELECT will make select() calls faster」 |
| 20 | 非阻塞 connect 返回 EINPROGRESS，可写后读 SO_ERROR | 正确 | IDF lwIP Socket Error Handling 示例（select + SO_ERROR） |
| 21 | `recv` 返回 0 是对端关闭、−1/EAGAIN 是超时 | 正确 | lwIP/POSIX 语义；IDF 文档超时说明 |
| 22 | `recv` 默认永久阻塞，必须设超时 | 正确 | POSIX/lwIP 默认阻塞语义；IDF 文档建议设 SO_RCVTIMEO |
| 23 | TCP 服务端 bind/listen/accept，accept 返回新 socket | 正确 | IDF lwIP 示例 tcp_server |
| 24 | UDP sendto 每包带地址、无需 connect | 正确 | IDF lwIP UDP 示例与 socket API |
| 25 | 广播地址用 255.255.255.255 或子网广播地址 | 正确 | IPv4 广播语义 |
| 26 | 「广播要显式打开 SO_BROADCAST，否则 sendto 返回 EACCES」 | **已改正** | ESP-IDF/esp-lwip 默认 `IP_SOF_BROADCAST=0`（`opt.h` 默认 0，`lwipopts.h` 未覆盖），`udp_sendto_if` 的广播过滤不编译；即使开启也返回 `ERR_VAL`→`EINVAL`，不是 EACCES。已改为「Linux 上不设会 EACCES；ESP-IDF 不设也能发，设上更可移植」 |
| 27 | 组播加入后同一网卡多个 socket 各加一次 | 正确 | lwIP 组播语义 |
| 28 | UDP 连续发送可能 ENOMEM（驱动发送缓冲满） | 正确 | IDF lwIP 原文：ENOMEM due to limitations of buffer sizes in lower-layer drivers |
| 29 | HTTP/HTTPS 差别在证书校验方式 | 正确 | IDF esp_http_client 文档 |
| 30 | `timeout_ms` 写 0 默认 5 秒 | 正确 | esp_http_client API「Network timeout … 0 defaults to 5 seconds」 |
| 31 | keep-alive 空闲 5 s、间隔 5 s、重试 3 次 | 正确 | API 字段 `keep_alive_idle/interval/count` 默认 5/5/3 |
| 32 | `perform()` 返回前要处理分块数据，流式用 event_handler | 正确 | esp_http_client 文档 HTTP_EVENT_ON_DATA |
| 33 | TLS 1.2 用 session ID 或 ticket，TLS 1.3 只用 ticket；需开 `CONFIG_ESP_TLS_CLIENT_SESSION_TICKETS` 并保存 | 正确 | esp_tls「Client Session Tickets」原文 |
| 34 | `CONFIG_LWIP_MAX_SOCKETS` 默认 10、范围 1～253 | 正确 | Kconfig 137-140 行 |
| 35 | `TCP_SND_BUF_DEFAULT` 5760 | 正确 | Kconfig 680-684 行 |
| 36 | `TCP_WND_DEFAULT` 5760 | 正确 | Kconfig 697-701 行 |
| 37 | `TCP_MSS` 1440、范围 536～1460 | 正确 | Kconfig 648-651 行 |
| 38 | `TCPIP_RECVMBOX_SIZE` 32、范围 6～64（未开窗口缩放） | 正确 | Kconfig 321-325 行 |
| 39 | `TCP_RECVMBOX_SIZE` 6 | 正确 | Kconfig 711-715 行 |
| 40 | `TCP_MSL` 60000 ms | 正确 | Kconfig 668-672 行 |
| 41 | `TCP_FIN_WAIT_TIMEOUT` 20000 ms | 正确 | Kconfig 674-678 行 |
| 42 | 峰值公式 = UDP 数×udp_conn + TCP 数×(tx_win+rx_win+tcp_conn) | 正确 | IDF lwIP「Peak Buffer Usage」公式逐项 |
| 43 | 10 个 TCP 连接窗口约 112.5 KB | 正确 | 复算：5760×2×10 = 115200 B = 112.5 KiB |
| 44 | 512 KB SRAM 上占两成多 | 正确 | 112.5/512 ≈ 22% |
| 45 | 关 IPv6 省约 39 KB 固件、2 KB 启动 RAM、7 KB 运行 RAM；关 IPv4 省 26 KB、600 B、6 KB | 正确 | IDF lwIP「Minimum RAM Usage」两段原文 |
| 46 | TCP 窗口大于 WiFi 接收缓冲不会更快、只会更费内存 | 正确 | IDF lwIP 指向「Wi-Fi Buffer Usage」并给出该结论 |
| 47 | ESP-MQTT 自 v6.0 起移出 IDF，改为托管组件 `espressif/mqtt`，用 `idf.py add-dependency` | 正确（补来源） | ESP-IDF v6.0 Migration Guide — Protocols 原文；本轮已加入参考资料第 7 条 |
| 48 | MQTT keepalive 默认 120 s，客户端按一半（60 s）发 PINGREQ | 正确 | ESP-MQTT `session.keepalive` 默认 120，文档原文「at half the interval」 |
| 49 | client_id 不填默认 `ESP32_` + MAC 后三字节 | 正确 | ESP-MQTT 文档「defaults to ESP32_%CHIPID% … last 3 bytes」 |
| 50 | `network.timeout_ms` 与 `reconnect_timeout_ms` 默认 10 s | 正确 | ESP-MQTT network_t 字段默认 10000 ms |
| 51 | `buffer.size` 默认 1024 | 正确 | ESP-MQTT buffer_t「default: 1024」 |
| 52 | publish 成功返回消息 ID（QoS 0 返回 0）、失败 −1、outbox 满 −2 | 正确 | ESP-MQTT「Returns: … (>= 0; 0 for QoS 0), -1 on failure」与 outbox 段落 |
| 53 | QoS 0/1/2 语义与 clean session 重订阅 | 正确 | ESP-MQTT QoS 段与推荐做法 |
| 54 | MQTT 事件表（BEFORE_CONNECT/CONNECTED/DISCONNECTED/SUBSCRIBED/DATA/ERROR） | 正确 | ESP-MQTT 事件文档 |
| 55 | 坑表「UDP 广播发不出去 = 没开 SO_BROADCAST」 | **已改正** | 同 #26；已改为「目标地址/网卡路由」并说明 ESP-IDF 不强制该选项 |

## 4. docs/course/l5-wireless/ble.mdx（44 条）

| # | 断言 | 结论 | 依据 |
| --- | --- | --- | --- |
| 1 | BLE 面向纽扣电池设备、周期短、数据少 | 正确 | Bluetooth LE 定位（Core 6.0 Vol 6 Part A） |
| 2 | S3 只支持 BLE，不支持 BR/EDR | 正确 | S3 DS p1/p5：Bluetooth 5 (LE)，特性表无 BR/EDR 条目 |
| 3 | S3 支持 BLE 5、125 k/500 k/1 M/2 Mbps、扩展广播 | 正确 | S3 DS 特性表「Speed: 125 Kbps, 500 Kbps, 1 Mbps, 2 Mbps；LE Advertising Extensions」 |
| 4 | 老款 ESP32 支持经典蓝牙 | 正确 | ESP32 DS v5.3 封面「Wi-Fi + Bluetooth + Bluetooth LE」 |
| 5 | 40 个 2 MHz 信道，2402～2480 MHz；37～39 广播、0～36 数据 | 正确 | BLE Device Discovery「40 RF channels, each 2 MHz, 2402–2480；3 advertising channels 37-39；37 data」 |
| 6 | 传统广播 31 字节、扫描响应 31 字节 | 正确 | Device Discovery 表（Legacy 31/31） |
| 7 | 包结构 Preamble 1 / Access Address 4 / PDU 2～39 / CRC 3 | 正确 | Device Discovery 包结构表 |
| 8 | PDU = Header 2 + Payload 0～37；AdvA 6 + AdvData 0～31 | 正确 | Device Discovery PDU 表 |
| 9 | AD 结构 = 1 字节长度 + 1 字节类型 + 数据 | 正确 | Bluetooth AD 结构（Core 6.0 Vol 3 Part C §11）与文档示例 |
| 10 | 四种广播类型 ADV_IND/DIRECT/NONCONN/SCAN 的可连接/可扫描属性 | 正确 | Device Discovery 广播类型表 |
| 11 | 扩展广播单包 254、总长 1650；ADV_EXT_IND + AUX_ADV_IND | 正确 | Device Discovery 扩展广播表与说明 |
| 12 | 广播间隔 20 ms～10.24 s、步进 0.625 ms | 正确 | Device Discovery 原文 |
| 13 | 每个广播事件后加 0～10 ms 随机延时 | 正确 | Device Discovery 原文 |
| 14 | 31 字节预算：Flags 3 + 名字 10 + UUID 4 + 厂商 10 = 27，余 4 | 正确 | 复算逐项（含长度/类型字节） |
| 15 | 连接间隔 7.5 ms～4 s、步进 1.25 ms | 正确 | BLE Connection 原文（6 steps～3200 steps） |
| 16 | 从机延迟 0～499 个连接事件 | 正确 | Core 6.0 Vol 6 Part B §4.5.1（subrate=1 时 latency+1 ≤ 500） |
| 17 | 监督超时 10 ms 单位、0x000A～0x0C80（100 ms～32 s） | 正确 | Core 6.0 §4.5.2「multiple of 10 ms in the range 100 ms to 32.0 s」 |
| 18 | 监督超时必须大于 2×间隔×(延迟+1) | 正确 | Core 6.0 §4.5.1/§4.5.2 约束（interval×subrate×(latency+1) < timeout/2） |
| 19 | ATT 默认 MTU 23，默认 Notify 最多 20 字节 | 正确 | BLE Connection「default MTU 23」；ATT 头 3 字节 |
| 20 | BLE 4.2 DLE 让单 PDU 带 247 字节 ATT 数据 | 正确 | BLE Connection 原文「after 4.2 … up to 247 bytes」 |
| 21 | GATT 三层：服务→特征→描述符；特征声明 UUID 0x2803 | 正确 | BLE Data Exchange；Bluetooth GATT 规范 |
| 22 | Read/Write/Notify/Indicate 的确认语义 | 正确 | BLE Data Exchange 操作表 |
| 23 | NimBLE 服务定义代码（ble_gatt_svc_def / access_cb / val_handle） | 正确 | NimBLE GATT API（ble_gatt.h） |
| 24 | 特征 flags（READ/WRITE/WRITE_NO_RSP/NOTIFY/INDICATE） | 正确 | NimBLE `BLE_GATT_CHR_F_*` 常量 |
| 25 | `ble_att_set_preferred_mtu(247)`、MTU 结果在 `BLE_GAP_EVENT_MTU` | 正确 | NimBLE ATT/GAP API |
| 26 | notify 的 len 不超过 MTU−3 | 正确 | ATT 通知头 3 字节 |
| 27 | 配对/绑定/认证/授权四件事 | 正确 | BLE SMP 文档 |
| 28 | 四种配对方式（Just Works/Passkey/Numeric/OOB）与 MITM | 正确 | BLE SMP 文档 |
| 29 | `sm_bonding/sm_mitm/sm_sc/sm_io_cap` 与 `ble_store_config_init()` | 正确 | NimBLE SMP API |
| 30 | 平均电流公式 I_avg = (t_event×I_active + (T−t_event)×I_sleep)/T | 正确 | 占空比平均电流定义 |
| 31 | S3 BLE 0 dBm 发射 176 mA、接收 93 mA | 正确 | S3 DS v2.2 Table 5-8（p67） |
| 32 | S3 Deep-sleep 7 µA | 正确 | S3 DS 特性表「7 µA」 |
| 33 | 1 s 广播、1.6 ms 事件、176 mA → 289 µA | 正确 | 复算 0.2886 mA |
| 34 | 100 ms 连接、1 ms 事件、150 mA → 1.5 mA | 正确 | 复算 1.5069 mA |
| 35 | 1 s 连接、1 ms 事件、150 mA → 150 µA | **已改正** | 复算 (1×150 + 999×0.007)/1000 = 0.157 mA = 157 µA；已改为 157 µA |
| 36 | 2M PHY 把空口时间减半 | 正确 | BLE 5 2M PHY 速率翻倍（Core 6.0 Vol 6 Part B §4.2） |
| 37 | 广播间隔越短越容易被发现、越费电 | 正确 | Device Discovery 原文 |
| 38 | 手机端工具 nRF Connect/LightBlue/Web Bluetooth/bleak | 正确 | 各工具官方定位 |
| 39 | 经典蓝牙替代：NUS 透传、BLE HID | 正确 | Bluetooth GATT 规范（NUS 为 Nordic 定义的服务） |
| 40 | 坑表：31 字节超限、MTU 未协商、监督超时、绑定丢失、RSSI 干扰 | 正确 | 与 Device Discovery/Connection/SMP 文档逐条对应 |
| 41 | Bluedroid 与 NimBLE 的取舍；官方只说 NimBLE 更省 heap/flash | 正确 | BLE Overview 原文（无具体数字） |
| 42 | S3 选 Bluedroid 只会多占内存 | 正确 | 由 S3 无经典蓝牙 + 两栈差异推得 |
| 43 | `name_is_complete`、短名放扫描响应 | 正确 | NimBLE `ble_hs_adv_fields` 字段 |
| 44 | 广播数据超 31 字节启动失败、要用返回值判断 | 正确 | NimBLE `ble_gap_adv_set_fields` 返回 BLE_HS_EMSGSIZE |

## 5. 六处改正 / 一处降级（逐条）

1. **gnss/01 M10S 更新率**：原写「默认 10 Hz（默认星座组合），高性能 20 Hz」。M10S DS §1.3 明确出厂默认是 GPS+Galileo+北斗 B1I；§1.2 Table 2 该组合默认 3 Hz、高性能 12 Hz，10/20 Hz 属 GPS+Galileo。已改为分组合写法。
2. **gnss/01 AssistNow Online 有效期**：§1.6.1 只讲机制，没有「数小时」这个数字。降级为「随星历有效（约 4 小时）」，并注明依据是 §14 的星历有效期。
3. **gnss/02 CFG-NAV5 字段名**：`staticHoldThreshold` 不存在，实际字段是 `staticHoldThr`（§32.10.19.1 偏移 22），已改。
4. **gnss/02 WGS84 出处**：原引「数据手册 §1.16、协议规范 §31.1.5」都不讲基准，改为协议规范 §8.7 与 §31.2.4.1 GGA 注释。
5. **lwip 广播 EACCES**：ESP-IDF/esp-lwip 默认 `IP_SOF_BROADCAST=0`（`opt.h` 默认 0，`lwipopts.h` 未覆盖），`udp_sendto_if` 的广播过滤不编译；即使开启也返回 `ERR_VAL`→`EINVAL`。原文「不设就 EACCES」只适用于 Linux/POSIX。已改为「Linux 上不设会 EACCES；ESP-IDF 不设也能发，设上更可移植」。
6. **lwip 坑表广播行**：同一错误的第二处，改为「目标地址/网卡路由」优先。
7. **ble 1 s 连接功耗**：按页内公式与假设复算为 157 µA，原写 150 µA，已改。

## 6. 手册自身的问题（记录，不改页）

- NEO-M8 DS §1.2 的产品特性表在 PDF 文本层完全错位（点阵按列散开），只能用 §9.3 订货码与 §1.1 文字交叉确认变体；本页结论以后两者为准。
- NEO-M8 DS §1.20 Table 5 的「Maximum gain」在 PDF 文本层粘成 `5010 dB / 3011 dB`，实际是 `50 dB`（脚注 10，M8M）与 `30 dB`（脚注 11，M8N/J/Q），按页面坐标还原后核对。
- MAX-M10S DS Table 2 的默认/高性能两行在文本层交错（`10 Hz` 与 `20 Hz` 分列），本页按表头 `GPS+GAL / +GLO / +BDS B1I / +BDS B1C / +B1C+GLO` 逐列还原。
- esp-mqtt 文档的 `api.html` 路径 404，正文在 `en/latest/` 单页（350 KB），本页引用后者。
- Bluetooth Core Spec 的章节是独立 HTML 文件，`index-en.html` 只有导航；本页引用 Vol 6 Part B 的 Link Layer 章节页（200）。

## 7. 本机实测（全部 exit 0）

- 只含 4 个 V 任务的临时 round：`node _ops/pipeline.mjs gate --round %TEMP%/round-018-verify.json --strict` → **4 页，错误 0，告警 0**。
- `node _ops/pipeline.mjs sources --round …` → **4 页 21 个 URL，失败 0/21**（含新增的 Core Spec 章节页、迁移指南、esp-lwip/lwipopts 两条 GitHub 链接）。
- 六项固定检查：`check_sidebar.js`「sidebars.ts OK」；`check_docid.py` 721 文件 id 一致；`check_jsx_safe.py` 四页 + 无参 20 文件 0 处；`check_links.py` 全部有效；`check_mdx_all.py` 721 文件 0 问题；`check_frontmatter.py` 721 文件 0 处。
- `@mdx-js/mdx` 3.x + remark-gfm/math/directive + rehype-katex 编译四页：**4/4 OK**（临时脚本已删）。
- 正文无半角 `~`、无 `<!-- -->`、无 TODO/占位；admonition 均为方括号形式；站内链接 `./02-nmea-ubx`、`./01-module-antenna`、`./`、`../rf/01-antenna-basics`、`../pcb/02-layout-rules`、`./wifi`、`./ble`、`./esp-mesh-now`、`./ota` 全部解析通过。

## 8. 给复核/发布步骤的事实

1. 本轮只改 4 个 docs 文件（+13/−10），未新增/删除页面；docs 仍 721 页；未碰 sidebars.ts、未改 round-018.json 的 tasks、未改 E1/E2 页。
2. 行数 313/322/374/286（gate 口径），均不小于改动前；ble 与 lwip 各因新增一条参考资料 +1～2 行。
3. 本 worktree 无 node_modules（检查脚本临时借主工作区 node_modules 的 junction 已删），`npm run build` 留给复核步骤；docs 页数不变，构建页数不应回退（上一轮 723）。
4. 研究目录 `_ops/rounds/v18`（PDF/HTML/脚本，约 20 MB）已删除，未入库；临时 round 已删。
5. 跑 git 前已清 `GIT_CONFIG_COUNT` / `GIT_CONFIG_VALUE_0` / `GIT_CONFIG_KEY_0`；本步只 `git add` 4 个 docs 文件、round-018.json 与本报告，不 add docs 整目录。
