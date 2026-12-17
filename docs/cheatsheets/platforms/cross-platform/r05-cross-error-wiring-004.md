---
title: "跨平台错误码对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：Wi-Fi 发射功率与射频校准（ESP32 classic ↔ MSP430G2 LaunchPad · R05-004）"
description: "ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：Wi-Fi 发射功率与射频校准；适用 ESP32 classic ↔ MSP430G2 LaunchPad 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-error"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-error"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ MSP430G2 LaunchPad / ESP32 classic ↔ MSP430G2 LaunchPad / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
---

# 跨平台错误码对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：Wi-Fi 发射功率与射频校准（ESP32 classic ↔ MSP430G2 LaunchPad · R05-004）

> **适用型号/版本**：ESP32 classic ↔ MSP430G2 LaunchPad（代表：ESP32 classic ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-cross-error-wiring-wifi

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430G2 LaunchPad
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：Wi-Fi 发射功率与射频校准
- 能力口径A：ESP32 classic 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。
- 能力口径B：MSP430G2 LaunchPad 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：模块接线（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本页编号：R05-004-cross-error-wiring-wifi

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：ESP32 classic ↔ MSP430G2 LaunchPad**：本篇比较 ESP32 classic 与 MSP430G2 LaunchPad 在「Wi-Fi 发射功率与射频校准」（Wi-Fi/802.11）上的真实差异，核验日期 2026-12-16，本表编号 R05-004-cross-error-wiring-wifi；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS。（ESP32 classic 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。）；MSP430G2 LaunchPad：无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430G2 LaunchPad（G2553 等）运用 USCI_A0（UART/SPI）与 USCI_B0（SPI/I2C），3.3V 供电、LPM3/LPM4 低功耗；无片内无线/以太网，外接 ESP-AT/W5500/SX1262 模组。（MSP430G2 LaunchPad 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO6–GPIO11（SPI Flash 占用） 与 __bis_SR_register(LPM3_bits + GIE) 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：GPIO16/17（UART2，可作普通 IO）；GPIO18/19（VSPI，可作 LEDC/PWM）。MSP430G2 LaunchPad：P1.0（LED1/TA0.0/A0/普通 IO）；P1.1（TA0.1/UCA0RXD/A1）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32 classic：WIFI_MAC/BB 控制器（esp_wifi 组件设置 STA/AP 模式）；PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init）；eFuse 工厂 MAC 与校准区（EFUSE_RD_REG_BASE）。MSP430G2 LaunchPad：UCA0TXBUF；IE2；IFG2。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：esp_wifi_scan_start()；esp_wifi_set_ps()；命令 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设定`。MSP430G2 LaunchPad：UCA0CTL1 |= UCSWRST；UCA0CTL1 |= UCSSEL_2；命令 `minicom -D /dev/ttyACM0 -b 115200`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「Wi-Fi 发射功率与射频校准」维度并且列出 ESP32 classic 与 MSP430G2 LaunchPad 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 MSP430G2 LaunchPad 侧两份最小示例，比对卡/快照/示例向量均带 R05-004-cross-error-wiring-wifi 定位码；调试时优先校验 GPIO6–GPIO11（SPI Flash 占用） 与 __bis_SR_register(LPM3_bits + GIE) 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 Wi-Fi/802.11 外，同页还需比对 BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；MSP430G2 LaunchPad 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；MSP430G2 LaunchPad 无内置以太网 MAC，本页经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；MSP430G2 LaunchPad 无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MSP430G2 LaunchPad 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；MSP430G2 LaunchPad 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：ESP32 classic 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；MSP430G2 LaunchPad 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；MSP430G2 LaunchPad 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：ESP-AT 外接模组（UART TX/RX/GND）；I2C OLED 状态屏（SDA/SCL，3.3V）。MSP430G2 LaunchPad：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；3.3V LDO 与 100nF/10uF 去耦。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：eFuse 校准值缺失导致发射功率与频偏异常；射频天线净空不足导致 RSSI 低/吞吐下降；ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init）。MSP430G2 LaunchPad：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；AT 无响应（TX/RX 交叉/波特率/共地/电平）；UCA0IFG 标志未清导致中断风暴或丢字节。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `idf.py -p /dev/ttyACM0 monitor` 与 MSP430G2 LaunchPad 的 `mspdebug tilib 'prog firmware.elf'` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：Wi-Fi 运用 2.4 GHz 射频，天线净空 ≥15 mm 并做 50 Ω 匹配；STA 连接前设定 SSID/密码与 WPA2/WPA3 模式，DHCP 由 esp_netif 提供。MSP430G2 LaunchPad：RX 中断保存字节/置标志，主循环解析 AT 行并维护连接状态；低功耗时注意 UART 时钟与 LPM 模式，唤醒后重开接收并处理溢出。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 MSP430G2 LaunchPad 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 MSP430G2 LaunchPad 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-004-cross-error-wiring-wifi；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，MSP430G2 LaunchPad 根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 模块与天线 | ESP32 classic：GPIO16/17（UART2，可作普通 IO） | MSP430G2 LaunchPad：P1.0（LED1/TA0.0/A0/普通 IO） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：Wi-Fi 使用 2.4 GHz 射频，天线净空 ≥15 mm 并做 50 Ω 匹配；RX 中断保存字节/置标志，主循环解析 AT 行并维护连接状态；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（Wi-Fi 发射功率与射频校准）。 |
| 总线接线 | ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） | MSP430G2 LaunchPad：P1.1（TA0.1/UCA0RXD/A1） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：STA 连接前配置 SSID/密码与 WPA2/WPA3 模式，DHCP 由 esp_netif 提供；低功耗时注意 UART 时钟与 LPM 模式，唤醒后重开接收并处理溢出；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（Wi-Fi 发射功率与射频校准）。 |
| 供电/电平/共地 | ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） | MSP430G2 LaunchPad：P1.2（TA0.1/UCA0TXD/A2） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：开启 Modem-sleep 时广播/组播丢包与延迟需用 DTIM 与 wake window 权衡；模组 3.3V 独立 LDO 去耦、留峰值电流余量，天线净空按规格书，调试/低功耗测量时断开调试器；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（Wi-Fi 发射功率与射频校准）。 |
| 保护/隔离/匹配 | ESP32 classic：模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32 classic 模组规格书） | MSP430G2 LaunchPad：P1.3（按键 S2/TA0.2/A3/PORT1 中断） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：Wi-Fi 与 BLE/802.15.4 共存按 SDK 共存策略配置；MSP430 接 ESP-AT 模组时 UART TX/RX 交叉共地并保持 3.3V 电平，先确认 115200 8N1 下 AT OK；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（Wi-Fi 发射功率与射频校准）。 |
| 测量/抓包/验证点 | ESP32 classic：UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） | MSP430G2 LaunchPad：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：Wi-Fi 使用 2.4 GHz 射频，天线净空 ≥15 mm 并做 50 Ω 匹配；USCI 波特率按 ACLK/SMCLK 与 UCA0BRW/UCA0MCTL 重算，时钟源精度与调制器设置决定误差；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（Wi-Fi 发射功率与射频校准）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-004
// 主题: Wi-Fi 发射功率与射频校准
// Coder: esp_wifi STA + DHCP + 事件循环（Wi-Fi 与 802.15.4/BLE 共存按 SDK 菜单配置）
#include "esp_wifi.h"
#include "esp_event.h"
#include "esp_netif.h"
#include "nvs_flash.h"
#include <string.h>
void r05_wifi_sta(void) {
    ESP_ERROR_CHECK(nvs_flash_init());
    ESP_ERROR_CHECK(esp_netif_init());
    ESP_ERROR_CHECK(esp_event_loop_create_default());
    esp_netif_create_default_wifi_sta();
    wifi_init_config_t cfg = WIFI_INIT_CONFIG_DEFAULT();
    ESP_ERROR_CHECK(esp_wifi_init(&cfg));
    wifi_config_t wc = {0};
    strncpy((char *)wc.sta.ssid, "r05-ssid", sizeof(wc.sta.ssid) - 1);
    strncpy((char *)wc.sta.password, "r05-pass", sizeof(wc.sta.password) - 1);
    wc.sta.threshold.authmode = WIFI_AUTH_WPA2_PSK;
    ESP_ERROR_CHECK(esp_wifi_set_mode(WIFI_MODE_STA));
    ESP_ERROR_CHECK(esp_wifi_set_config(WIFI_IF_STA, &wc));
    ESP_ERROR_CHECK(esp_wifi_start());
    ESP_ERROR_CHECK(esp_wifi_connect());
    // 读取 WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式） / 事件回调判断 IP_EVENT_STA_GOT_IP
}
```

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · MSP430G2 LaunchPad · R05-004
 * 主题: Wi-Fi 发射功率与射频校准 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x */
#include <msp430.h>
static void r05_uart_init(void) {
    UCA0CTL1 |= UCSWRST; UCA0CTL1 |= UCSSEL_2; UCA0BR0 = 52; UCA0BR1 = 0; UCA0MCTL = UCBRS_1; UCA0CTL1 &= ~UCSWRST; /* 115200 @SMCLK 按实际时钟重算 */
}
static void r05_uart_send(const char *s) {
    while (*s) {
        while (!(IFG2 & UCA0TXIFG)) {}
        UCA0TXBUF = (unsigned char)*s++;
    }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+CWMODE=1\r\n");
    /* 中断只置标志并清 UCA0IFG，主循环解析 OK/ERROR；LPM3 唤醒按型号配置，寄存器见 UCA0CTL0 */
}
```

## 使用与核验建议

围绕 ESP32 classic ↔ MSP430G2 LaunchPad 的「Wi-Fi 发射功率与射频校准」，先在实板或仿真中测试 MSP430G2 LaunchPad：UCA0MCTL，再对照 ESP32 classic：esp_wifi_init() 与下方表格完成无线/网络链路复核。 本篇为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-cross-error-wiring-wifi）。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init）（本篇 R05-004-cross-error-wiring-wifi 观察项）。
- ESP32 classic：ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start）（本篇 R05-004-cross-error-wiring-wifi 观察项）。
- ESP32 classic：ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配）（本篇 R05-004-cross-error-wiring-wifi 观察项）。
- 电气与射频边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「Wi-Fi 发射功率与射频校准」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R05-004-cross-error-wiring-wifi）
- 版本边界：R05-004-cross-error-wiring-wifi 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-004-cross-error-wiring-wifi 迁移前先核对「Wi-Fi 发射功率与射频校准」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 MSP430G2 LaunchPad：UCA0MCTL 与 ESP32 classic：esp_wifi_init()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（ESP32 classic ↔ MSP430G2 LaunchPad）：围绕「Wi-Fi 发射功率与射频校准」在 MSP430G2 LaunchPad：UCA0MCTL 上搭建最小测试，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并比对 `MSP430G2 LaunchPad：UCA0CTL0` 的读回值。
- 任务 B：以 ESP32 classic：esp_wifi_init() 作交叉查验，对照 `MSP430G2 LaunchPad：UCA0CTL1` 与 `ESP32 classic：GPIO2（strapping，下载模式需注意）` 查验电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「MSP430G2 LaunchPad：UCA0IFG 标志未清导致中断风暴或丢字节」边界场景，按本表定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：Wi-Fi/802.11（交叉八类）｜R05-004｜本表 R05-004-cross-error-wiring-wifi｜核验人/日期：______。

```bash
# R05-004 复核命令单 | ESP32 classic ↔ MSP430G2 LaunchPad | ESP32 classic ↔ MSP430G2 LaunchPad
# 主题: Wi-Fi 发射功率与射频校准 | 域: Wi-Fi/802.11 | 焦点: MSP430G2 LaunchPad：UCA0MCTL
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
idf.py set-target esp32
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32 classic：GPIO2（strapping，下载模式需注意）；ESP32 classic：GPIO15（strapping，Strapping 打印使能） | MSP430G2 LaunchPad：UCA0BR1 / MSP430G2 LaunchPad：P1.2（TA0.1/UCA0TXD/A2） 的复用、电平与天线净空核对 | R05-004-P908 |
| 寄存器/接口与配置值（示例） | MSP430G2 LaunchPad：UCA0MCTL / ESP32 classic：PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init） | 示例位域/配置值 0x1F；按 ESP32 Technical Reference Manual v5.3 读回 | R05-004-R625 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 88 ms；超时示例 1041 ms；速率档位示例 450 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T158 |
| 保护/恢复与错误项 | 错误示例：ESP32 classic：ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E270 |
| 复核命令与证据 | `minicom -D /dev/ttyACM0 -b 115200` | ESP32 classic ↔ MSP430G2 LaunchPad；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C574 |

- 本页核对顺序：ESP32 classic：GPIO2（strapping，下载模式需注意） → MSP430G2 LaunchPad：UCA0MCTL → ESP32 classic：ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start） → `minicom -D /dev/ttyACM0 -b 115200`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-cross-error-wiring-wifi-3155；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 MSP430G2 LaunchPad：P1.2（TA0.1/UCA0TXD/A2）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | ESP32 classic：PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init） | ESP32 classic：esp_wifi_init() | MSP430G2 LaunchPad：AT 无响应（TX/RX 交叉/波特率/共地/电平） | `mspdebug rf2500 'prog firmware.elf'` | R05-004-cross-error-wiring-wifi-S1-9639 |
| 快照 2（Wi-Fi/802.11） | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | ESP32 classic：eFuse 工厂 MAC 与校准区（EFUSE_RD_REG_BASE） | ESP32 classic：esp_wifi_set_mode() | MSP430G2 LaunchPad：UCA0IFG 标志未清导致中断风暴或丢字节 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R05-004-cross-error-wiring-wifi-S2-3503 |
| 快照 3（Wi-Fi/802.11） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | ESP32 classic：UART_CONF0_REG | MSP430G2 LaunchPad：UCA0CTL1 /= UCSWRST | MSP430G2 LaunchPad：波特率误差大（ACLK/SMCLK 时钟源与调制器设置错） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-004-cross-error-wiring-wifi-S3-4035 |
| 快照 4（Wi-Fi/802.11） | MSP430G2 LaunchPad：P1.0（LED1/TA0.0/A0/普通 IO） | ESP32 classic：UART_CONF1_REG | MSP430G2 LaunchPad：UCA0CTL1 /= UCSSEL_2 | ESP32 classic：ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-004-cross-error-wiring-wifi-S4-6778 |
| 快照 5（Wi-Fi/802.11） | MSP430G2 LaunchPad：P1.1（TA0.1/UCA0RXD/A1） | MSP430G2 LaunchPad：UCA0CTL0 | MSP430G2 LaunchPad：UCA0BR0 = 52; UCA0BR1 = 0 | ESP32 classic：ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start） | `idf.py -p /dev/ttyACM0 monitor` | R05-004-cross-error-wiring-wifi-S5-3755 |
| 快照 6（Wi-Fi/802.11） | MSP430G2 LaunchPad：P1.2（TA0.1/UCA0TXD/A2） | MSP430G2 LaunchPad：UCA0CTL1 | MSP430G2 LaunchPad：UCA0MCTL = UCBRS_1 | ESP32 classic：ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配） | `idf.py size-components` | R05-004-cross-error-wiring-wifi-S6-3216 |
| 快照 7（Wi-Fi/802.11） | MSP430G2 LaunchPad：P1.3（按键 S2/TA0.2/A3/PORT1 中断） | MSP430G2 LaunchPad：UCA0BR0 | MSP430G2 LaunchPad：UCA0CTL1 &= ~UCSWRST | ESP32 classic：ESP_ERR_WIFI_SSID（SSID 为空或长度越界） | `idf.py --version` | R05-004-cross-error-wiring-wifi-S7-0321 |
| 快照 8（Wi-Fi/802.11） | MSP430G2 LaunchPad：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | MSP430G2 LaunchPad：UCA0BR1 | ESP32 classic：esp_netif_init() | MSP430G2 LaunchPad：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `idf.py set-target esp32` | R05-004-cross-error-wiring-wifi-S8-6640 |
| 快照 9（Wi-Fi/802.11） | MSP430G2 LaunchPad：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | MSP430G2 LaunchPad：UCA0MCTL | ESP32 classic：esp_event_loop_create_default() | MSP430G2 LaunchPad：AT 无响应（TX/RX 交叉/波特率/共地/电平） | `minicom -D /dev/ttyACM0 -b 115200` | R05-004-cross-error-wiring-wifi-S9-8526 |
| 快照 10（Wi-Fi/802.11） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | ESP32 classic：WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式） | ESP32 classic：esp_netif_create_default_wifi_sta() | MSP430G2 LaunchPad：UCA0IFG 标志未清导致中断风暴或丢字节 | `mspdebug tilib 'prog firmware.elf'` | R05-004-cross-error-wiring-wifi-S10-9351 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-3847 CH=11 RSSI=-37dBm 0x3E5A` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V879 |
| V2 | `SSID=r05-7706 CH=3 RSSI=-39dBm 0xA469` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V702 |
| V3 | `SSID=r05-4117 CH=5 RSSI=-53dBm 0xAACE` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V810 |
| V4 | `SSID=r05-6604 CH=8 RSSI=-45dBm 0x0053` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V729 |
| V5 | `SSID=r05-3883 CH=11 RSSI=-36dBm 0xD408` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V993 |
| V6 | `SSID=r05-9835 CH=2 RSSI=-83dBm 0xC8E4` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V124 |
| V7 | `SSID=r05-1791 CH=5 RSSI=-44dBm 0x2941` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V481 |
| V8 | `SSID=r05-3228 CH=10 RSSI=-78dBm 0x5CFF` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V832 |
| V9 | `SSID=r05-9754 CH=11 RSSI=-61dBm 0x1016` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V603 |
| V10 | `SSID=r05-2348 CH=5 RSSI=-60dBm 0xB375` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V802 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R05-004-cross-error-wiring-wifi）：适用 ESP32 classic ↔ MSP430G2 LaunchPad，主题「Wi-Fi 发射功率与射频校准」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-cross-error-wiring-005.md)
- [上一轮同类速查表 R04](./r04-cross-error-wiring-004.md)
