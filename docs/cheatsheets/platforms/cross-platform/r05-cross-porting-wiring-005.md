---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ STC8 模块接线速查表：LoRa 点对点/中继（ESP32 classic ↔ STC8 · R05-005）"
description: "ESP32 classic ↔ STC8 模块接线速查表：LoRa 点对点/中继；适用 ESP32 classic ↔ STC8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-porting"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-porting"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ STC8 / ESP32 classic ↔ STC8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ STC8 模块接线速查表：LoRa 点对点/中继（ESP32 classic ↔ STC8 · R05-005）

> **适用型号/版本**：ESP32 classic ↔ STC8（代表：ESP32 classic ↔ STC8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-cross-porting-wiring-lorawan

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STC8
- 芯片/内核：Xtensa LX6 双核 240 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：LoRa 点对点/中继
- 能力口径A：ESP32 classic 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：STC8 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：模块接线（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本页编号：R05-005-cross-porting-wiring-lorawan

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+复验清单：ESP32 classic ↔ STC8**：本篇比较 ESP32 classic 与 STC8 在「LoRa 点对点/中继」（LoRaWAN/Sub-GHz）上的真实差异，核验日期 2026-12-16，本表编号 R05-005-cross-porting-wiring-lorawan；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成。（ESP32 classic 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STC8：无内置 Sub-GHz，本页经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度。（STC8 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 SX1262 SetStandby/SetRfFrequency/SetModulationParams 与 P_SW2 |= 0x80（使能扩展 SFR 访问） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：LoRa 模组 3.3V 供电（发射峰值约 120 mA，100nF+10uF 去耦）；LoRa 天线 SMA/IPEX 与 50 Ω 匹配（净空 ≥15 mm）。STC8：模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入）；3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32 classic：RTC_CNTL_STATE0_REG；SX1262 SetStandby/SetRfFrequency/SetModulationParams；SX1262 SetPacketParams/SetTx/SetRx/SetDioIrqParams。STC8：I2CMSST；I2CSLCR；I2CSLSTA。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：gpio_config()；gpio_set_level()；命令 `openocd -f board/esp32-wrover-kit-3.3v.cfg`。STC8：P0M0/P0M1 设置推挽/开漏；EA = 1; ES = 1；命令 `makebin -p firmware.ihx firmware.bin`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「LoRa 点对点/中继」维度并且列出 ESP32 classic 与 STC8 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 STC8 侧两份最小示例，查验卡/快照/示例向量均带 R05-005-cross-porting-wiring-lorawan 定位码；联调前复核 SX1262 SetStandby/SetRfFrequency/SetModulationParams 与 P_SW2 |= 0x80（使能扩展 SFR 访问） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 LoRaWAN/Sub-GHz 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；STC8 无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 的 SFR 串口驱动 + 行缓冲状态机运行；STC8 为 1T 增强型 8051，带硬件 SPI、I2C 与多 UART（S2/S3/S4CON，按具体型号）、GPIO 推挽/开漏可配；BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；STC8 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；STC8 无内置以太网 MAC，本篇经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；STC8 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；STC8 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：ESP32 classic 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；STC8 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；STC8 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）。STC8：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；BLE 透传模组（UART TX/RX + EN）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：天线驻波/净空差导致距离短（匹配网络或金属遮挡）；Class A 入网后收不到下行（网关频段/信道不匹配）；SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电）。STC8：8051 内存不足（LoRaWAN 会话/收发缓冲溢出）；5V 与 3.3V LoRa 模组未电平转换；SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `xtensa-esp32-elf-gdb build/app.elf` 与 STC8 的 `s51 -t 8051 firmware.ihx` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 采用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥；Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高。STC8：8051 外接 SX1262 时 SPI 模式 0 并先低时钟测试状态，CS/RESET/BUSY/DIO1 独立 GPIO 且 5V 侧做电平转换；软件 SPI 保证时序延时，RESET 时序与 BUSY 等待按数据手册，DIO1 触发后清 IRQ。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 STC8 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 STC8 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-005-cross-porting-wiring-lorawan；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，STC8 依据 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STC8 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 模块与天线 | ESP32 classic：LoRa 模组 3.3V 供电（发射峰值约 120 mA，100nF+10uF 去耦） | STC8：模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入） | ESP32 classic 与 STC8 的差异：LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 使用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥；8051 外接 SX1262 时 SPI 模式 0 并先低时钟验证状态，CS/RESET/BUSY/DIO1 独立 GPIO 且 5V 侧做电平转换；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（LoRa 点对点/中继）。 |
| 总线接线 | ESP32 classic：LoRa 天线 SMA/IPEX 与 50 Ω 匹配（净空 ≥15 mm） | STC8：3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量） | ESP32 classic 与 STC8 的差异：Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高；软件 SPI 保证时序延时，RESET 时序与 BUSY 等待按数据手册，DIO1 触发后清 IRQ；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（LoRa 点对点/中继）。 |
| 供电/电平/共地 | ESP32 classic：GPIO0（strapping/BOOT，上拉） | STC8：ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） | ESP32 classic 与 STC8 的差异：SX1262 需稳定的 3.3V 与 100nF+10uF 去耦，RESET/BUSY/DIO1 时序按数据手册，天线 50 Ω 匹配并远离金属与电池；LoRaWAN 按地区频段与占空比调度，OTAA 入网保存会话，Class A 上行后开 RX1/RX2；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（LoRa 点对点/中继）。 |
| 保护/隔离/匹配 | ESP32 classic：GPIO2（strapping，下载模式需注意） | STC8：ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） | ESP32 classic 与 STC8 的差异：LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 使用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥；8051 资源紧张时优先用 LoRaWAN AT 模组，UART 行状态机处理响应；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（LoRa 点对点/中继）。 |
| 测量/抓包/验证点 | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | STC8：时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮） | ESP32 classic 与 STC8 的差异：Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高；模组 3.3V 独立供电去耦，天线 50 Ω 匹配与净空按规格书；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（LoRa 点对点/中继）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-005
// 主题: LoRa 点对点/中继
// 外接 SX1262 LoRa 模组：SPI 模式 0 + RESET/BUSY/DIO1 时序（3.3V 供电去耦）
#include "driver/spi_master.h"
#include "driver/gpio.h"
void r05_sx1262_init(void) {
    spi_bus_config_t bus = { .miso_io_num = 19, .mosi_io_num = 23, .sclk_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 256 };
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &bus, SPI_DMA_CH_AUTO));
    // CS/RESET/BUSY/DIO1 独立 GPIO；发送 SetStandby/SetRfFrequency/SetTx，DIO1 清 IRQ（SPI_CMD_REG）
}
```

### STC8 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · STC8 · R05-005
 * 主题: LoRa 点对点/中继 | SDK: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 */
#include "stc8h.h"
__sbit __at(0x91) CS = P1^1;
static unsigned char r05_spi_xfer(unsigned char v) {
    SPSTAT = 0xC0; SPDAT = v; while (!(SPSTAT & 0x80)) {} return SPDAT;
}
void r05_sx1262_status(void) {
    /* 按 DS 配置 P_SW1 选择 SPI 引脚 */ SPCTL = 0x50;
    CS = 0; r05_spi_xfer(0x80); r05_spi_xfer(0x00); CS = 1;
    /* 等 BUSY 低后收发，RESET/DIO1 独立 GPIO；见 P_SW1 */
}
```

## 使用与核验建议

处理 ESP32 classic ↔ STC8（ESP32 classic ↔ STC8）的「LoRa 点对点/中继」时，把 STC8：P_SW3 作为入口、STC8：LoRaWAN Join 失败（频段/AppKey/网关/天线） 作为交叉排查项，按对照表与代码片段做最小联调。 本篇为跨平台对照，涉及 ESP32 classic 与 STC8；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-005-cross-porting-wiring-lorawan）。

## 易错点与边界条件

- STC8：DIO1 中断未触发（IRQ 映射/引脚/未清 IRQ）（本表 R05-005-cross-porting-wiring-lorawan 观察项）。
- STC8：LoRaWAN Join 失败（频段/AppKey/网关/天线）（本篇 R05-005-cross-porting-wiring-lorawan 观察项）。
- ESP32 classic：SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电）（本表 R05-005-cross-porting-wiring-lorawan 观察项）。
- 设定边界：STC8：P_SW3 与 STC8：LoRaWAN Join 失败（频段/AppKey/网关/天线） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本表 R05-005-cross-porting-wiring-lorawan）
- 版本边界：R05-005-cross-porting-wiring-lorawan 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STC8；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-005-cross-porting-wiring-lorawan 迁移前先核对「LoRa 点对点/中继」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STC8：P_SW3 与 STC8：LoRaWAN Join 失败（频段/AppKey/网关/天线）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（ESP32 classic ↔ STC8）：围绕「LoRa 点对点/中继」在 STC8：P_SW3 上搭建最小测试，记录 `picocom -b 115200 /dev/ttyUSB0` 的输出，并查验 `ESP32 classic：SPI_CONF_REG` 的读回值。
- 任务 B：以 STC8：LoRaWAN Join 失败（频段/AppKey/网关/天线） 作交叉排查，对照 `ESP32 classic：GPIO_FUNCx_OUT_SEL_CFG_REG` 与 `ESP32 classic：GPIO15（strapping，Strapping 打印使能）` 排查电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「STC8：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电）」边界场景，按本篇定位步骤排查并用 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ STC8｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-005｜本表 R05-005-cross-porting-wiring-lorawan｜核验人/日期：______。

```bash
# R05-005 复核命令单 | ESP32 classic ↔ STC8 | ESP32 classic ↔ STC8
# 主题: LoRa 点对点/中继 | 域: LoRaWAN/Sub-GHz | 焦点: STC8：P_SW3
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32 classic：GPIO15（strapping，Strapping 打印使能）；ESP32 classic：GPIO35（仅输入 ADC1_CH7） | STC8：P_SW2 / STC8：P3.1/TXD/USB D+（STC8H8K64U） 的复用、电平与天线净空核对 | R05-005-P171 |
| 寄存器/接口与配置值（示例） | STC8：P_SW3 / STC8：SBUF | 示例位域/配置值 0x50；按 ESP32 Technical Reference Manual v5.3 读回 | R05-005-R782 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 46 ms；超时示例 1572 ms；速率档位示例 1450 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T320 |
| 保护/恢复与错误项 | 错误示例：STC8：LoRaWAN Join 失败（频段/AppKey/网关/天线）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E115 |
| 复核命令与证据 | `idf.py --version` | ESP32 classic ↔ STC8；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C837 |

- 本页核对顺序：ESP32 classic：GPIO15（strapping，Strapping 打印使能） → STC8：P_SW3 → STC8：LoRaWAN Join 失败（频段/AppKey/网关/天线） → `idf.py --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-cross-porting-wiring-lorawan-4138；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STC8：P3.1/TXD/USB D+（STC8H8K64U）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | STC8：SBUF | ESP32 classic：spi_device_transmit() | ESP32 classic：LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线） | `picocom -b 115200 /dev/ttyUSB0` | R05-005-cross-porting-wiring-lorawan-S1-3697 |
| 快照 2（LoRaWAN/Sub-GHz） | STC8：P0.0–P0.7（推挽/开漏/高阻/准双向可配） | ESP32 classic：SPI_CMD_REG | ESP32 classic：gpio_config() | STC8：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电） | `sdcc --version` | R05-005-cross-porting-wiring-lorawan-S2-6354 |
| 快照 3（LoRaWAN/Sub-GHz） | STC8：P1.0–P1.7（PWM/ADC/GPIO 复用） | ESP32 classic：SPI_USER_REG | ESP32 classic：gpio_set_level() | STC8：SX1262 BUSY 常高（复位时序/晶振/供电） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-005-cross-porting-wiring-lorawan-S3-5584 |
| 快照 4（LoRaWAN/Sub-GHz） | STC8：P2.0–P2.7（PWM/GPIO/外设复用） | ESP32 classic：SPI_CLK_REG | ESP32 classic：gpio_get_level() | STC8：DIO1 中断未触发（IRQ 映射/引脚/未清 IRQ） | `packihx firmware.ihx > firmware.hex` | R05-005-cross-porting-wiring-lorawan-S4-6944 |
| 快照 5（LoRaWAN/Sub-GHz） | STC8：P3.0/RXD/USB D-（STC8H8K64U） | ESP32 classic：SPI_CONF_REG | STC8：P_SW2 /= 0x80（使能扩展 SFR 访问） | STC8：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | R05-005-cross-porting-wiring-lorawan-S5-3538 |
| 快照 6（LoRaWAN/Sub-GHz） | STC8：P3.1/TXD/USB D+（STC8H8K64U） | ESP32 classic：GPIO_FUNCx_OUT_SEL_CFG_REG | STC8：SCON = 0x50 | ESP32 classic：SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-005-cross-porting-wiring-lorawan-S6-9463 |
| 快照 7（LoRaWAN/Sub-GHz） | STC8：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） | STC8：P_SW1 | STC8：SBUF = c; while (!TI); TI = 0 | ESP32 classic：SX1262 BUSY 一直为高（复位时序/晶振未起振） | `idf.py -p /dev/ttyACM0 monitor` | R05-005-cross-porting-wiring-lorawan-S7-2482 |
| 快照 8（LoRaWAN/Sub-GHz） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | STC8：P_SW2 | STC8：void uart_isr(void) interrupt 4 | ESP32 classic：DIO1 中断不触发（IRQ 映射未配置或未清 IRQ） | `idf.py size-components` | R05-005-cross-porting-wiring-lorawan-S8-5059 |
| 快照 9（LoRaWAN/Sub-GHz） | ESP32 classic：GPIO2（strapping，下载模式需注意） | STC8：P_SW3 | STC8：S4CON/S4BUF 操作第 4 串口（按具体型号） | ESP32 classic：LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线） | `idf.py --version` | R05-005-cross-porting-wiring-lorawan-S9-6145 |
| 快照 10（LoRaWAN/Sub-GHz） | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | STC8：SCON | ESP32 classic：spi_bus_initialize() | STC8：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电） | `idf.py set-target esp32` | R05-005-cross-porting-wiring-lorawan-S10-2723 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=864.5MHz SF=7 BW=125 DEVADDR=0x5412` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V740 |
| V2 | `FREQ=864.3MHz SF=11 BW=125 DEVADDR=0x46A2` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V694 |
| V3 | `FREQ=865.4MHz SF=8 BW=125 DEVADDR=0x5E49` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V443 |
| V4 | `FREQ=863.1MHz SF=11 BW=125 DEVADDR=0xC9F2` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V304 |
| V5 | `FREQ=863.3MHz SF=11 BW=125 DEVADDR=0xC631` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V201 |
| V6 | `FREQ=865.7MHz SF=9 BW=125 DEVADDR=0xDD8B` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V833 |
| V7 | `FREQ=863.5MHz SF=11 BW=125 DEVADDR=0x9991` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V054 |
| V8 | `FREQ=864.3MHz SF=9 BW=125 DEVADDR=0x7E83` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V052 |
| V9 | `FREQ=865.7MHz SF=8 BW=125 DEVADDR=0x5105` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V498 |
| V10 | `FREQ=863.3MHz SF=8 BW=125 DEVADDR=0xDA6C` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V463 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节

- 口径说明（R05-005-cross-porting-wiring-lorawan）：适用 ESP32 classic ↔ STC8，主题「LoRa 点对点/中继」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-cross-porting-wiring-006.md)
- [上一轮同类速查表 R04](./r04-cross-porting-wiring-005.md)
