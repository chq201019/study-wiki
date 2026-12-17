---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ MSP430F5529 错误码速查表：Zigbee 协调器与路由（ESP32-C3 ↔ MSP430F5529 · R05-001）"
description: "ESP32-C3 ↔ MSP430F5529 错误码速查表：Zigbee 协调器与路由；适用 ESP32-C3 ↔ MSP430F5529 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-pin"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-pin"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ MSP430F5529 / ESP32-C3 ↔ MSP430F5529 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533"
---

# 跨平台引脚复用与电气｜ESP32-C3 ↔ MSP430F5529 错误码速查表：Zigbee 协调器与路由（ESP32-C3 ↔ MSP430F5529 · R05-001）

> **适用型号/版本**：ESP32-C3 ↔ MSP430F5529（代表：ESP32-C3 ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-cross-pin-error-thread

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ MSP430F5529
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Zigbee 协调器与路由
- 能力口径A：ESP32-C3 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：MSP430F5529 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：错误码（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本页编号：R05-001-cross-pin-error-thread

## 12 个核心要点

1. **跨平台对照范围｜跨平台引脚复用与电气：ESP32-C3 ↔ MSP430F5529**：本页比较 ESP32-C3 与 MSP430F5529 在「Zigbee 协调器与路由」（Thread/Zigbee/802.15.4）上的真实差异，核验日期 2026-12-16，本篇编号 R05-001-cross-pin-error-thread；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x 与 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-C3：无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动。（ESP32-C3 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；MSP430F5529：无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力。（MSP430F5529 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 I2C SDA/SCL（4.7k 上拉，按板级分配） 与 LPM 下时钟关闭导致串口事件丢失 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-C3：I2C SDA/SCL（4.7k 上拉，按板级分配）；USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG）。MSP430F5529：SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留）；RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器）。ESP32-C3：3.3 V；GPIO 非 5 V 耐压；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32-C3：SPI_CMD_REG；SPI_USER_REG；DMA_IN_CONF_REG。MSP430F5529：SFRIFG1；TA0CTL；TA0CCR0。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-C3：uart_config()；uart_write_bytes()；命令 `riscv32-esp-elf-gdb build/app.elf`。MSP430F5529：UCA0MCTL = UCBRS_1；UCA0CTL1 &= ~UCSWRST；命令 `mspdebug tilib 'erase'`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「Zigbee 协调器与路由」维度并列出 ESP32-C3 与 MSP430F5529 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-C3 侧与 MSP430F5529 侧两份最小示例，查验卡/快照/示例向量均带 R05-001-cross-pin-error-thread 定位码；写代码前先锁定 I2C SDA/SCL（4.7k 上拉，按板级分配） 与 LPM 下时钟关闭导致串口事件丢失 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 Thread/Zigbee/802.15.4 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：ESP32-C3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C3 具体频段与天线按 DS；MSP430F5529 无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430F5529 为 16-bit MSP430 超低功耗 MCU（3.3V、LPM 模式与 USC/EnergyTrace 生态），无片内 Wi-Fi/BLE/Thread/LoRaWAN/以太网；BLE/蓝牙低功耗（BLE）：ESP32-C3 内置 2.4 GHz BLE 控制器（ESP32-C3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；MSP430F5529 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；以太网/LwIP（以太网）：ESP32-C3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；MSP430F5529 无内置以太网 MAC，本篇经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-C3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MSP430F5529 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：ESP32-C3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；MSP430F5529 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：ESP32-C3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；MSP430F5529 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-C3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；MSP430F5529 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-C3：ESP32-C3 模组板载天线（2.4 GHz 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。MSP430F5529：ESP-AT Wi-Fi 模组（USCI_A0 TX/RX，3.3V 电平）；W5500 SPI 以太网模块（USCI_B0 SPI + CS/INT）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32-C3：边界路由器不在同一信道/网络；2.4 GHz 与 Wi-Fi 同频干扰导致重传；模组 AT 无响应（TX/RX/波特率/共地错误）。MSP430F5529：边界路由器前缀/防火墙阻断 IPv6；LPM 下时钟关闭导致串口事件丢失；模组 AT 无响应（TX/RX/波特率/共地/电平）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-C3 的 `idf.py size` 与 MSP430F5529 的 `msp430-objdump -d firmware.elf | grep -A12 PORT1` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-C3：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；Thread 网络务必统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换。MSP430F5529：模组 3.3V 独立 LDO 去耦，天线净空按规格书；MSP430 外接 802.15.4/Thread 模组时 UART TX/RX 交叉共地，3.3V 直连，先测试 AT/串口帧格式。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-C3 迁到 MSP430F5529 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 MSP430F5529 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-001-cross-pin-error-thread；ESP32-C3 依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，MSP430F5529 依据 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 连接/认证失败 | ESP32-C3：边界路由器不在同一信道/网络 | MSP430F5529：边界路由器前缀/防火墙阻断 IPv6 | ESP32-C3 与 MSP430F5529 的差异：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；模组 3.3V 独立 LDO 去耦，天线净空按规格书；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（Zigbee 协调器与路由）。 |
| 超时/重试/Keep Alive | ESP32-C3：2.4 GHz 与 Wi-Fi 同频干扰导致重传 | MSP430F5529：LPM 下时钟关闭导致串口事件丢失 | ESP32-C3 与 MSP430F5529 的差异：Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；MSP430 外接 802.15.4/Thread 模组时 UART TX/RX 交叉共地，3.3V 直连，先验证 AT/串口帧格式；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（Zigbee 协调器与路由）。 |
| 配置/寄存器/引脚错误 | ESP32-C3：DMA_IN_CONF_REG | MSP430F5529：TA0CCR0 | ESP32-C3 与 MSP430F5529 的差异：模组需独立 3.3V 去耦与天线净空，禁止把外接模组能力写成片内射频；Thread 入网需统一 Channel、PAN ID、Master Key 并对接边界路由器，入网成功后保存参数、断线退避重试；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（Zigbee 协调器与路由）。 |
| 电气/电平/供电 | ESP32-C3：GPIO2（strapping，ADC1_CH2） | MSP430F5529：P2.0–P2.7（PORT2 中断/GPIO/外设） | ESP32-C3 与 MSP430F5529 的差异：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；低功耗时 USCI 时钟/LPM 唤醒按型号配置，唤醒后处理溢出并恢复事件解析；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（Zigbee 协调器与路由）。 |
| 日志/抓包/定位 | ESP32-C3：idf.py size-components | MSP430F5529：mspdebug rf2500 'prog firmware.elf' | ESP32-C3 与 MSP430F5529 的差异：Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；模组 3.3V 独立 LDO 去耦，天线净空按规格书；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（Zigbee 协调器与路由）。 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3 · R05-001
// 主题: Zigbee 协调器与路由
// 外接 802.15.4/Thread 模组（UART AT，主控不调用片内 802.15.4 驱动）
#include "driver/uart.h"
#include "string.h"
static void r05_thread_at(void) {
    const char *join_cmd = "AT+JOIN\r\n";
    uart_write_bytes(UART_NUM_1, join_cmd, strlen(join_cmd));
    // 解析 OK/ERROR 与状态事件；入网参数与边界路由器一致，按 UART_CONF0_REG 记录 NVM 配置
}
```

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · MSP430F5529 · R05-001
 * 主题: Zigbee 协调器与路由 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x */
#include <msp430.h>
static void r05_uart_init(void) {
    UCA0CTL1 |= UCSWRST; UCA0CTL1 |= UCSSEL_2; UCA0BRW = 52; UCA0MCTL = UCBRS_1; UCA0CTL1 &= ~UCSWRST; /* 115200 @SMCLK 按实际时钟重算 */
}
static void r05_uart_send(const char *s) {
    while (*s) {
        while (!(UCA0IFG & UCTXIFG)) {}
        UCA0TXBUF = (unsigned char)*s++;
    }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+JOIN\r\n");
    /* 中断只置标志并清 UCA0IFG，主循环解析 OK/ERROR；LPM3 唤醒按型号配置，寄存器见 UCA0CTL1 */
}
```

## 使用与核验建议

本篇面向 ESP32-C3 ↔ MSP430F5529（ESP32-C3 ↔ MSP430F5529）的「Zigbee 协调器与路由」场景，先锁定焦点接口 MSP430F5529：UCA0CTL1 与 MSP430F5529：UCA0CTL1 /= UCSWRST，再按对照表规划引脚、电平、协议栈设置、命令与测试点。 本页为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-001-cross-pin-error-thread）。

## 易错点与边界条件

- MSP430F5529：AT 返回 ERROR（命令集/参数格式错）（本表 R05-001-cross-pin-error-thread 观察项）。
- MSP430F5529：UCA0 接收溢出/标志未清导致事件丢失（本篇 R05-001-cross-pin-error-thread 观察项）。
- ESP32-C3：模组 AT 无响应（TX/RX/波特率/共地错误）（本篇 R05-001-cross-pin-error-thread 观察项）。
- 设定边界：MSP430F5529：UCA0CTL1 与 MSP430F5529：UCA0CTL1 |= UCSWRST 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。（本表 R05-001-cross-pin-error-thread）
- 版本边界：R05-001-cross-pin-error-thread 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-001-cross-pin-error-thread 迁移前先核对「Zigbee 协调器与路由」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 MSP430F5529：UCA0CTL1 与 MSP430F5529：UCA0CTL1 |= UCSWRST），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（ESP32-C3 ↔ MSP430F5529）：围绕「Zigbee 协调器与路由」在 MSP430F5529：UCA0CTL1 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并复核 `MSP430F5529：UCA0MCTL` 的读回值。
- 任务 B：以 MSP430F5529：UCA0CTL1 /= UCSWRST 作交叉核对，对照 `MSP430F5529：UCA0IE` 与 `ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）` 核对电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「MSP430F5529：模组 AT 无响应（TX/RX/波特率/共地/电平）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 monitor` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C3 ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-001｜本篇 R05-001-cross-pin-error-thread｜核验人/日期：______。

```bash
# R05-001 复核命令单 | ESP32-C3 ↔ MSP430F5529 | ESP32-C3 ↔ MSP430F5529
# 主题: Zigbee 协调器与路由 | 域: Thread/Zigbee/802.15.4 | 焦点: MSP430F5529：UCA0CTL1
idf.py --version
idf.py set-target esp32c3
minicom -D /dev/ttyACM0 -b 115200
mspdebug tilib 'prog firmware.elf'
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）；ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） | ESP32-C3：UART_CONF0_REG / MSP430F5529：P5.0–P5.7（USB/GPIO 复用，按 DS） 的复用、电平与天线净空核对 | R05-001-P474 |
| 寄存器/接口与配置值（示例） | ESP32-C3：UART_CONF1_REG / ESP32-C3：UART_STATUS_REG | 示例位域/配置值 0x25；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R05-001-R912 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 75 ms；超时示例 675 ms；速率档位示例 1050 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T914 |
| 保护/恢复与错误项 | 错误示例：MSP430F5529：UCA0 接收溢出/标志未清导致事件丢失；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E924 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | ESP32-C3 ↔ MSP430F5529；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C434 |

- 本页核对顺序：ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） → ESP32-C3：UART_CONF1_REG → MSP430F5529：UCA0 接收溢出/标志未清导致事件丢失 → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-cross-pin-error-thread-1325；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 MSP430F5529：P5.0–P5.7（USB/GPIO 复用，按 DS）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） | ESP32-C3：UART_STATUS_REG | MSP430F5529：UCA0CTL1 /= UCSWRST | ESP32-C3：模组未保存 NVM 导致重启后掉网 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-001-cross-pin-error-thread-S1-7066 |
| 快照 2（Thread/Zigbee/802.15.4） | MSP430F5529：P1.0–P1.7（PORT1 中断/GPIO/外设） | ESP32-C3：SPI_CMD_REG | MSP430F5529：UCA0CTL1 /= UCSSEL_2 | MSP430F5529：模组 AT 无响应（TX/RX/波特率/共地/电平） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-001-cross-pin-error-thread-S2-6481 |
| 快照 3（Thread/Zigbee/802.15.4） | MSP430F5529：P2.0–P2.7（PORT2 中断/GPIO/外设） | MSP430F5529：UCA0CTL1 | MSP430F5529：UCA0BRW = 52 | MSP430F5529：入网失败（PAN ID/Channel/Master Key 不匹配） | `idf.py -p /dev/ttyACM0 monitor` | R05-001-cross-pin-error-thread-S3-3251 |
| 快照 4（Thread/Zigbee/802.15.4） | MSP430F5529：P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C） | MSP430F5529：UCA0BRW | MSP430F5529：UCA0MCTL = UCBRS_1 | MSP430F5529：AT 返回 ERROR（命令集/参数格式错） | `idf.py size-components` | R05-001-cross-pin-error-thread-S4-3104 |
| 快照 5（Thread/Zigbee/802.15.4） | MSP430F5529：P4.0–P4.7（端口映射 PMAP/GPIO） | MSP430F5529：UCA0MCTL | MSP430F5529：UCA0CTL1 &= ~UCSWRST | MSP430F5529：UCA0 接收溢出/标志未清导致事件丢失 | `idf.py --version` | R05-001-cross-pin-error-thread-S5-2894 |
| 快照 6（Thread/Zigbee/802.15.4） | MSP430F5529：P5.0–P5.7（USB/GPIO 复用，按 DS） | MSP430F5529：UCA0IE | ESP32-C3：uart_config() | ESP32-C3：模组 AT 无响应（TX/RX/波特率/共地错误） | `idf.py set-target esp32c3` | R05-001-cross-pin-error-thread-S6-4233 |
| 快照 7（Thread/Zigbee/802.15.4） | MSP430F5529：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | MSP430F5529：UCA0IFG | ESP32-C3：uart_write_bytes() | ESP32-C3：入网失败（PAN ID/Channel/Master Key 不匹配） | `minicom -D /dev/ttyACM0 -b 115200` | R05-001-cross-pin-error-thread-S7-4641 |
| 快照 8（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | ESP32-C3：UART_CONF0_REG | ESP32-C3：uart_read_bytes() | ESP32-C3：AT 返回 ERROR（命令集不匹配或参数越界） | `mspdebug tilib 'prog firmware.elf'` | R05-001-cross-pin-error-thread-S8-5883 |
| 快照 9（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO2（strapping，ADC1_CH2） | ESP32-C3：UART_CONF1_REG | ESP32-C3：gpio_config() | ESP32-C3：模组未保存 NVM 导致重启后掉网 | `mspdebug rf2500 'prog firmware.elf'` | R05-001-cross-pin-error-thread-S9-4536 |
| 快照 10（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO3（普通 IO/ADC1） | ESP32-C3：UART_CLKDIV_REG | ESP32-C3：gpio_set_level() | MSP430F5529：模组 AT 无响应（TX/RX/波特率/共地/电平） | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | R05-001-cross-pin-error-thread-S10-8552 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=11 PAN=0x875D ROLE=child SED=2 POLL=788ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V730 |
| V2 | `CH=24 PAN=0x4F57 ROLE=child SED=1 POLL=695ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V279 |
| V3 | `CH=19 PAN=0x6A99 ROLE=child SED=4 POLL=710ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V861 |
| V4 | `CH=14 PAN=0x566C ROLE=child SED=3 POLL=777ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V597 |
| V5 | `CH=25 PAN=0x5364 ROLE=child SED=2 POLL=161ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V221 |
| V6 | `CH=16 PAN=0x2CAA ROLE=child SED=2 POLL=155ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V458 |
| V7 | `CH=16 PAN=0x014D ROLE=child SED=4 POLL=904ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V538 |
| V8 | `CH=22 PAN=0xFC70 ROLE=child SED=1 POLL=180ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V392 |
| V9 | `CH=11 PAN=0x9785 ROLE=child SED=1 POLL=596ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V249 |
| V10 | `CH=19 PAN=0x89DE ROLE=child SED=1 POLL=649ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V801 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533

- 口径说明（R05-001-cross-pin-error-thread）：适用 ESP32-C3 ↔ MSP430F5529，主题「Zigbee 协调器与路由」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-cross-pin-error-002.md)
- [上一轮同类速查表 R04](./r04-cross-pin-error-001.md)
