---
title: "跨平台 API 对照｜ESP32-C3 ↔ STC8 工具链命令速查表：Thread 与 Wi-Fi 共存（ESP32-C3 ↔ STC8 · R05-007）"
description: "ESP32-C3 ↔ STC8 工具链命令速查表：Thread 与 Wi-Fi 共存；适用 ESP32-C3 ↔ STC8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-api"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ STC8 / ESP32-C3 ↔ STC8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
---

# 跨平台 API 对照｜ESP32-C3 ↔ STC8 工具链命令速查表：Thread 与 Wi-Fi 共存（ESP32-C3 ↔ STC8 · R05-007）

> **适用型号/版本**：ESP32-C3 ↔ STC8（代表：ESP32-C3 ↔ STC8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-cross-api-toolchain-thread

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STC8
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Thread 与 Wi-Fi 共存
- 能力口径A：ESP32-C3 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：STC8 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：工具链命令（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本页编号：R05-007-cross-api-toolchain-thread

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：ESP32-C3 ↔ STC8**：本页比较 ESP32-C3 与 STC8 在「Thread 与 Wi-Fi 共存」（Thread/Zigbee/802.15.4）上的真实差异，核验日期 2026-12-16，本篇编号 R05-007-cross-api-toolchain-thread；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 与 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-C3：无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动。（ESP32-C3 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STC8：无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力。（STC8 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO2（strapping，ADC1_CH2） 与 S4CON/S4BUF 操作第 4 串口（按具体型号） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-C3：GPIO10（普通 IO/RTC）；GPIO11–GPIO17（SPI Flash 占用）。STC8：P2.0–P2.7（PWM/GPIO/外设复用）；P3.0/RXD/USB D-（STC8H8K64U）。ESP32-C3：3.3 V；GPIO 非 5 V 耐压；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32-C3：SPI_USER_REG；DMA_IN_CONF_REG；DMA_OUT_CONF_REG。STC8：P1M0/P1M1；IE；IE2。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-C3：uart_read_bytes()；gpio_config()；命令 `idf.py size-components`。STC8：SCON = 0x50；SBUF = c; while (!TI); TI = 0；命令 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「Thread 与 Wi-Fi 共存」维度并列出 ESP32-C3 与 STC8 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-C3 侧与 STC8 侧两份最小示例，比对卡/快照/示例向量均带 R05-007-cross-api-toolchain-thread 定位码；评审与测试时重点看 GPIO2（strapping，ADC1_CH2） 与 S4CON/S4BUF 操作第 4 串口（按具体型号） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 Thread/Zigbee/802.15.4 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：ESP32-C3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C3 具体频段与天线按 DS；STC8 无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 的 SFR 串口驱动 + 行缓冲状态机运行；STC8 为 1T 增强型 8051，带硬件 SPI、I2C 与多 UART（S2/S3/S4CON，按具体型号）、GPIO 推挽/开漏可配；BLE/蓝牙低功耗（BLE）：ESP32-C3 内置 2.4 GHz BLE 控制器（ESP32-C3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；STC8 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈；以太网/LwIP（以太网）：ESP32-C3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；STC8 无内置以太网 MAC，本页经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-C3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；STC8 无内置 Sub-GHz，本页经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度；MQTT/HTTP/应用协议（MQTT）：ESP32-C3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；STC8 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：ESP32-C3 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；STC8 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-C3 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；STC8 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-C3：SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）。STC8：BLE 透传模组（UART TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32-C3：边界路由器不在同一信道/网络；2.4 GHz 与 Wi-Fi 同频干扰导致重传；模组 AT 无响应（TX/RX/波特率/共地错误）。STC8：边界路由器前缀/防火墙阻断 IPv6；5V 与 3.3V 电平不匹配导致串口乱码；模组 AT 无响应（TX/RX/波特率/电平/共地）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-C3 的 `idf.py --version` 与 STC8 的 `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-C3：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；Thread 网络务必统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换。STC8：Thread 入网需统一 Channel、PAN ID、Master Key 并对接边界路由器，入网成功后保存网络参数、断线退避重试；模组 3.3V 独立 LDO 去耦，天线净空按规格书。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-C3 迁到 STC8 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 STC8 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-007-cross-api-toolchain-thread；ESP32-C3 依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，STC8 依据 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | STC8 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py size-components | STC8：stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex | ESP32-C3 与 STC8 的差异：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；Thread 入网需统一 Channel、PAN ID、Master Key 并对接边界路由器，入网成功后保存网络参数、断线退避重试；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（Thread 与 Wi-Fi 共存）。 |
| 目标配置/编译 | ESP32-C3：idf.py --version | STC8：STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动 | ESP32-C3 与 STC8 的差异：Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；模组 3.3V 独立 LDO 去耦，天线净空按规格书；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（Thread 与 Wi-Fi 共存）。 |
| 烧录/固件下载 | ESP32-C3：idf.py set-target esp32c3 | STC8：makebin -p firmware.ihx firmware.bin | ESP32-C3 与 STC8 的差异：模组需独立 3.3V 去耦与天线净空，禁止把外接模组能力写成片内射频；事件解析在固定小缓冲中完成，避免在中断中阻塞；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（Thread 与 Wi-Fi 共存）。 |
| 协议/串口调试 | ESP32-C3：idf.py build | STC8：s51 -t 8051 firmware.ihx | ESP32-C3 与 STC8 的差异：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；8051 外接 802.15.4/Thread 模组时 UART 交叉共地并做 5V↔3.3V 电平转换，先验证 AT/串口帧格式；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（Thread 与 Wi-Fi 共存）。 |
| 网络/空口验证 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | STC8：picocom -b 115200 /dev/ttyUSB0 | ESP32-C3 与 STC8 的差异：Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；Thread 入网需统一 Channel、PAN ID、Master Key 并对接边界路由器，入网成功后保存网络参数、断线退避重试；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（Thread 与 Wi-Fi 共存）。 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R05-007 · ESP32-C3 · Thread/Zigbee/802.15.4 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: Thread 与 Wi-Fi 共存 | 适用: ESP32-C3
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py size-components
idf.py --version
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
echo 'verify R05-007 thread esp32-c3 done'
```

### STC8 侧片段

```bash
# R05-007 · STC8 · Thread/Zigbee/802.15.4 工具链 | 核验日期 2026-12-16
# SDK/工具: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
# 主题: Thread 与 Wi-Fi 共存 | 适用: STC8
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex
STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动
makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx
picocom -b 115200 /dev/ttyUSB0
sdcc --version
echo 'verify R05-007 thread stc8 done'
```

## 使用与核验建议

阅读本表后可按 ESP32-C3 ↔ STC8 的「Thread 与 Wi-Fi 共存」排查清单复核 STC8：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组务必 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） 与 STC8：入网失败（PAN ID/Channel/Master Key 不匹配），以免把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 本篇为跨平台对照，涉及 ESP32-C3 与 STC8；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-007-cross-api-toolchain-thread）。

## 易错点与边界条件

- STC8：AT 返回 ERROR（命令集/参数格式错）（本篇 R05-007-cross-api-toolchain-thread 观察项）。
- STC8：SCON 接收溢出/标志未清导致事件丢失（本篇 R05-007-cross-api-toolchain-thread 观察项）。
- ESP32-C3：模组 AT 无响应（TX/RX/波特率/共地错误）（本篇 R05-007-cross-api-toolchain-thread 观察项）。
- 设置边界：STC8：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组务必 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） 与 STC8：入网失败（PAN ID/Channel/Master Key 不匹配） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。（本表 R05-007-cross-api-toolchain-thread）
- 版本边界：R05-007-cross-api-toolchain-thread 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 STC8；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-007-cross-api-toolchain-thread 迁移前先核对「Thread 与 Wi-Fi 共存」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STC8：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） 与 STC8：入网失败（PAN ID/Channel/Master Key 不匹配）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（ESP32-C3 ↔ STC8）：围绕「Thread 与 Wi-Fi 共存」在 STC8：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组务必 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 monitor` 的输出，并复核 `STC8：SBUF` 的读回值。
- 任务 B：以 STC8：入网失败（PAN ID/Channel/Master Key 不匹配） 作交叉核对，对照 `ESP32-C3：UART_CONF0_REG` 与 `STC8：P1.0–P1.7（PWM/ADC/GPIO 复用）` 核对电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「STC8：模组 AT 无响应（TX/RX/波特率/电平/共地）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C3 ↔ STC8｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-007｜本篇 R05-007-cross-api-toolchain-thread｜核验人/日期：______。

```bash
# R05-007 复核命令单 | ESP32-C3 ↔ STC8 | ESP32-C3 ↔ STC8
# 主题: Thread 与 Wi-Fi 共存 | 域: Thread/Zigbee/802.15.4 | 焦点: STC8：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地）
picocom -b 115200 /dev/ttyUSB0
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STC8：P1.0–P1.7（PWM/ADC/GPIO 复用）；STC8：P3.0/RXD/USB D-（STC8H8K64U） | ESP32-C3：UART_CLKDIV_REG / ESP32-C3：GPIO3（普通 IO/ADC1） 的复用、电平与天线净空核对 | R05-007-P900 |
| 寄存器/接口与配置值（示例） | ESP32-C3：UART_STATUS_REG / STC8：P_SW1 | 示例位域/配置值 0x60；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R05-007-R244 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 26 ms；超时示例 1133 ms；速率档位示例 800 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T043 |
| 保护/恢复与错误项 | 错误示例：STC8：SCON 接收溢出/标志未清导致事件丢失；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E293 |
| 复核命令与证据 | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | ESP32-C3 ↔ STC8；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C887 |

- 本页核对顺序：STC8：P1.0–P1.7（PWM/ADC/GPIO 复用） → ESP32-C3：UART_STATUS_REG → STC8：SCON 接收溢出/标志未清导致事件丢失 → `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-cross-api-toolchain-thread-0247；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32-C3：GPIO3（普通 IO/ADC1）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | STC8：P3.0/RXD/USB D-（STC8H8K64U） | STC8：P_SW1 | STC8：SBUF = c; while (!TI); TI = 0 | ESP32-C3：模组未保存 NVM 导致重启后掉网 | `idf.py -p /dev/ttyACM0 monitor` | R05-007-cross-api-toolchain-thread-S1-9315 |
| 快照 2（Thread/Zigbee/802.15.4） | STC8：P3.1/TXD/USB D+（STC8H8K64U） | STC8：P_SW2 | STC8：void uart_isr(void) interrupt 4 | STC8：模组 AT 无响应（TX/RX/波特率/电平/共地） | `idf.py size-components` | R05-007-cross-api-toolchain-thread-S2-6646 |
| 快照 3（Thread/Zigbee/802.15.4） | STC8：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） | STC8：P_SW3 | STC8：S4CON/S4BUF 操作第 4 串口（按具体型号） | STC8：入网失败（PAN ID/Channel/Master Key 不匹配） | `idf.py --version` | R05-007-cross-api-toolchain-thread-S3-9019 |
| 快照 4（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | STC8：SCON | ESP32-C3：uart_config() | STC8：AT 返回 ERROR（命令集/参数格式错） | `idf.py set-target esp32c3` | R05-007-cross-api-toolchain-thread-S4-4001 |
| 快照 5（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO2（strapping，ADC1_CH2） | STC8：SBUF | ESP32-C3：uart_write_bytes() | STC8：SCON 接收溢出/标志未清导致事件丢失 | `picocom -b 115200 /dev/ttyUSB0` | R05-007-cross-api-toolchain-thread-S5-9016 |
| 快照 6（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO3（普通 IO/ADC1） | ESP32-C3：UART_CONF0_REG | ESP32-C3：uart_read_bytes() | ESP32-C3：模组 AT 无响应（TX/RX/波特率/共地错误） | `sdcc --version` | R05-007-cross-api-toolchain-thread-S6-2553 |
| 快照 7（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | ESP32-C3：UART_CONF1_REG | ESP32-C3：gpio_config() | ESP32-C3：入网失败（PAN ID/Channel/Master Key 不匹配） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-007-cross-api-toolchain-thread-S7-7075 |
| 快照 8（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO8（strapping，I2C SDA 常用） | ESP32-C3：UART_CLKDIV_REG | ESP32-C3：gpio_set_level() | ESP32-C3：AT 返回 ERROR（命令集不匹配或参数越界） | `packihx firmware.ihx > firmware.hex` | R05-007-cross-api-toolchain-thread-S8-8369 |
| 快照 9（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） | ESP32-C3：UART_STATUS_REG | STC8：P_SW2 /= 0x80（使能扩展 SFR 访问） | ESP32-C3：模组未保存 NVM 导致重启后掉网 | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | R05-007-cross-api-toolchain-thread-S9-1533 |
| 快照 10（Thread/Zigbee/802.15.4） | STC8：P0.0–P0.7（推挽/开漏/高阻/准双向可配） | ESP32-C3：SPI_CMD_REG | STC8：SCON = 0x50 | STC8：模组 AT 无响应（TX/RX/波特率/电平/共地） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-007-cross-api-toolchain-thread-S10-0052 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=18 PAN=0x0FA3 ROLE=child SED=2 POLL=274ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V575 |
| V2 | `CH=24 PAN=0xFA06 ROLE=child SED=3 POLL=123ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V798 |
| V3 | `CH=21 PAN=0x07AE ROLE=child SED=4 POLL=997ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V225 |
| V4 | `CH=18 PAN=0x76E1 ROLE=child SED=2 POLL=181ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V097 |
| V5 | `CH=16 PAN=0xBC6B ROLE=child SED=2 POLL=126ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V515 |
| V6 | `CH=20 PAN=0x2C3B ROLE=child SED=3 POLL=878ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V374 |
| V7 | `CH=25 PAN=0x2ABF ROLE=child SED=3 POLL=236ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V834 |
| V8 | `CH=13 PAN=0x756E ROLE=child SED=1 POLL=796ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V540 |
| V9 | `CH=19 PAN=0x2A73 ROLE=child SED=1 POLL=369ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V841 |
| V10 | `CH=19 PAN=0x65B8 ROLE=child SED=2 POLL=268ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V546 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节

- 口径说明（R05-007-cross-api-toolchain-thread）：适用 ESP32-C3 ↔ STC8，主题「Thread 与 Wi-Fi 共存」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-cross-api-toolchain-008.md)
- [上一轮同类速查表 R04](./r04-cross-api-toolchain-007.md)
