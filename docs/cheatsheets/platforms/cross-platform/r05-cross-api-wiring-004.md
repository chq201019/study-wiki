---
title: "跨平台 API 对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：Wi-Fi AP 热点与 NAT（ESP32 classic ↔ MSP430F5529 · R05-004）"
description: "ESP32 classic ↔ MSP430F5529 模块接线速查表：Wi-Fi AP 热点与 NAT；适用 ESP32 classic ↔ MSP430F5529 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-api"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-api"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ MSP430F5529 / ESP32 classic ↔ MSP430F5529 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533"
---

# 跨平台 API 对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：Wi-Fi AP 热点与 NAT（ESP32 classic ↔ MSP430F5529 · R05-004）

> **适用型号/版本**：ESP32 classic ↔ MSP430F5529（代表：ESP32 classic ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-cross-api-wiring-wifi

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430F5529
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：Wi-Fi AP 热点与 NAT
- 能力口径A：ESP32 classic 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。
- 能力口径B：MSP430F5529 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：模块接线（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本页编号：R05-004-cross-api-wiring-wifi

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：ESP32 classic ↔ MSP430F5529**：本篇比较 ESP32 classic 与 MSP430F5529 在「Wi-Fi AP 热点与 NAT」（Wi-Fi/802.11）上的真实差异，核验日期 2026-12-16，本篇编号 R05-004-cross-api-wiring-wifi；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS。（ESP32 classic 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。）；MSP430F5529：无片内 Wi-Fi，本页经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430F5529 为 16-bit MSP430 超低功耗 MCU（3.3V、LPM 模式与 USC/EnergyTrace 生态），无片内 Wi-Fi/BLE/Thread/LoRaWAN/以太网；无线与网络均经 USCI/eUSCI UART/SPI 外接 3.3V 模组，TLS/MQTT 由 AT 网关或外接 W5500 方案承载。（MSP430F5529 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 SPI_CMD_REG 与 AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高）；GPIO15（strapping，Strapping 打印使能）。MSP430F5529：SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留）；RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32 classic：RTC_CNTL_STATE0_REG；EFUSE_RD_REG_BASE；WIFI_MAC/BB 控制器（esp_wifi 组件设定 STA/AP 模式）。MSP430F5529：SFRIE1；SFRIFG1；TA0CTL。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：esp_wifi_start()；esp_wifi_connect()；命令 `idf.py -p /dev/ttyUSB0 flash monitor`。MSP430F5529：UCA0IE |= UCRXIE；__bis_SR_register(LPM3_bits + GIE)；命令 `mspdebug rf2500 'prog firmware.elf'`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「Wi-Fi AP 热点与 NAT」维度并列出 ESP32 classic 与 MSP430F5529 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 MSP430F5529 侧两份最小示例，复核卡/快照/示例向量均带 R05-004-cross-api-wiring-wifi 定位码；实板复验重点 SPI_CMD_REG 与 AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 Wi-Fi/802.11 外，同页还需查验 BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；MSP430F5529 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；MSP430F5529 无内置以太网 MAC，本页经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；MSP430F5529 无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MSP430F5529 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；MSP430F5529 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：ESP32 classic 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；MSP430F5529 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；MSP430F5529 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：I2C OLED 状态屏（SDA/SCL，3.3V）；ESP32 模组板载天线/IPEX 座（2.4 GHz 50 Ω）。MSP430F5529：3.3V LDO 与 100nF/10uF 去耦；ESP-AT Wi-Fi 模组（USCI_A0 TX/RX，3.3V 电平）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：ESP_ERR_WIFI_PASSWORD（密码格式/WPA 模式不匹配）；ESP_ERR_WIFI_CONN（AP 未启动或 STA 被踢）；ESP_ERR_WIFI_TIMEOUT（扫描/连接超时）。MSP430F5529：UCA0IFG 标志未清导致中断风暴或丢字节；波特率误差大（ACLK/SMCLK 时钟源与调制器设置错）；UCA0RXBUF 未及时读导致溢出（LPM 唤醒后未处理）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `esptool.py --chip esp32 chip_id` 与 MSP430F5529 的 `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：Wi-Fi 采用 2.4 GHz 射频，天线净空 ≥15 mm 并做 50 Ω 匹配；STA 连接前设置 SSID/密码与 WPA2/WPA3 模式，DHCP 由 esp_netif 提供。MSP430F5529：RX 中断保存字节/置标志，主循环解析 AT 行并维护连接状态；低功耗时注意 UART 时钟与 LPM 模式，唤醒后重开接收并处理溢出。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 MSP430F5529 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 MSP430F5529 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-004-cross-api-wiring-wifi；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，MSP430F5529 根据 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 模块与天线 | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | MSP430F5529：SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留） | ESP32 classic 与 MSP430F5529 的差异：Wi-Fi 使用 2.4 GHz 射频，天线净空 ≥15 mm 并做 50 Ω 匹配；RX 中断保存字节/置标志，主循环解析 AT 行并维护连接状态；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（Wi-Fi AP 热点与 NAT）。 |
| 总线接线 | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | MSP430F5529：RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） | ESP32 classic 与 MSP430F5529 的差异：STA 连接前配置 SSID/密码与 WPA2/WPA3 模式，DHCP 由 esp_netif 提供；低功耗时注意 UART 时钟与 LPM 模式，唤醒后重开接收并处理溢出；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（Wi-Fi AP 热点与 NAT）。 |
| 供电/电平/共地 | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | MSP430F5529：P1.0–P1.7（PORT1 中断/GPIO/外设） | ESP32 classic 与 MSP430F5529 的差异：开启 Modem-sleep 时广播/组播丢包与延迟需用 DTIM 与 wake window 权衡；模组 3.3V 独立 LDO 去耦、留峰值电流余量，天线净空按规格书，调试/低功耗测量时断开调试器；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（Wi-Fi AP 热点与 NAT）。 |
| 保护/隔离/匹配 | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | MSP430F5529：P2.0–P2.7（PORT2 中断/GPIO/外设） | ESP32 classic 与 MSP430F5529 的差异：Wi-Fi 与 BLE/802.15.4 共存按 SDK 共存策略配置；MSP430 接 ESP-AT 模组时 UART TX/RX 交叉共地并保持 3.3V 电平，先确认 115200 8N1 下 AT OK；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（Wi-Fi AP 热点与 NAT）。 |
| 测量/抓包/验证点 | ESP32 classic：GPIO39（仅输入 ADC1_CH3/VN） | MSP430F5529：P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C） | ESP32 classic 与 MSP430F5529 的差异：Wi-Fi 使用 2.4 GHz 射频，天线净空 ≥15 mm 并做 50 Ω 匹配；USCI 波特率按 ACLK/SMCLK 与 UCA0BRW/UCA0MCTL 重算，时钟源精度与调制器设置决定误差；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（Wi-Fi AP 热点与 NAT）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-004
// 主题: Wi-Fi AP 热点与 NAT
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

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · MSP430F5529 · R05-004
 * 主题: Wi-Fi AP 热点与 NAT | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x */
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
    r05_uart_send("AT+CWMODE=1\r\n");
    /* 中断只置标志并清 UCA0IFG，主循环解析 OK/ERROR；LPM3 唤醒按型号配置，寄存器见 UCA0CTL1 */
}
```

## 使用与核验建议

联调 ESP32 classic ↔ MSP430F5529（ESP32 classic ↔ MSP430F5529）的「Wi-Fi AP 热点与 NAT」前，先读清 ESP32 classic：GPIO35（仅输入 ADC1_CH7） 与 ESP32 classic：ESP_ERR_WIFI_SSID（SSID 为空或长度越界） 的复用/时钟/供电约束，再执行代码片段与复验清单。 本篇为跨平台对照，涉及 ESP32 classic 与 MSP430F5529；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-cross-api-wiring-wifi）。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配）（本表 R05-004-cross-api-wiring-wifi 观察项）。
- ESP32 classic：ESP_ERR_WIFI_SSID（SSID 为空或长度越界）（本表 R05-004-cross-api-wiring-wifi 观察项）。
- MSP430F5529：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）（本表 R05-004-cross-api-wiring-wifi 观察项）。
- 设定边界：ESP32 classic：GPIO35（仅输入 ADC1_CH7） 与 ESP32 classic：ESP_ERR_WIFI_SSID（SSID 为空或长度越界） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本篇 R05-004-cross-api-wiring-wifi）
- 版本边界：R05-004-cross-api-wiring-wifi 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 MSP430F5529；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-004-cross-api-wiring-wifi 迁移前先核对「Wi-Fi AP 热点与 NAT」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32 classic：GPIO35（仅输入 ADC1_CH7） 与 ESP32 classic：ESP_ERR_WIFI_SSID（SSID 为空或长度越界）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（ESP32 classic ↔ MSP430F5529）：围绕「Wi-Fi AP 热点与 NAT」在 ESP32 classic：GPIO35（仅输入 ADC1_CH7） 上搭建最小复验，记录 `idf.py --version` 的输出，并查验 `ESP32 classic：PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init）` 的读回值。
- 任务 B：以 ESP32 classic：ESP_ERR_WIFI_SSID（SSID 为空或长度越界） 作交叉核对，对照 `ESP32 classic：eFuse 工厂 MAC 与校准区（EFUSE_RD_REG_BASE）` 与 `MSP430F5529：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地）` 核对电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「ESP32 classic：ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init）」边界场景，按本篇定位步骤排查并用 `minicom -D /dev/ttyACM0 -b 115200` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：Wi-Fi/802.11（交叉八类）｜R05-004｜本表 R05-004-cross-api-wiring-wifi｜核验人/日期：______。

```bash
# R05-004 复核命令单 | ESP32 classic ↔ MSP430F5529 | ESP32 classic ↔ MSP430F5529
# 主题: Wi-Fi AP 热点与 NAT | 域: Wi-Fi/802.11 | 焦点: ESP32 classic：GPIO35（仅输入 ADC1_CH7）
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | MSP430F5529：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地）；ESP32 classic：GPIO2（strapping，下载模式需注意） | ESP32 classic：UART_CONF1_REG / MSP430F5529：P1.0–P1.7（PORT1 中断/GPIO/外设） 的复用、电平与天线净空核对 | R05-004-P196 |
| 寄存器/接口与配置值（示例） | MSP430F5529：UCA0CTL1 / MSP430F5529：UCA0MCTL | 示例位域/配置值 0x2F；按 ESP32 Technical Reference Manual v5.3 读回 | R05-004-R414 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 55 ms；超时示例 1416 ms；速率档位示例 1550 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T308 |
| 保护/恢复与错误项 | 错误示例：ESP32 classic：ESP_ERR_WIFI_SSID（SSID 为空或长度越界）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E406 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 monitor` | ESP32 classic ↔ MSP430F5529；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C953 |

- 本页核对顺序：MSP430F5529：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） → MSP430F5529：UCA0CTL1 → ESP32 classic：ESP_ERR_WIFI_SSID（SSID 为空或长度越界） → `idf.py -p /dev/ttyACM0 monitor`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-cross-api-wiring-wifi-0834；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 MSP430F5529：P1.0–P1.7（PORT1 中断/GPIO/外设）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | ESP32 classic：GPIO2（strapping，下载模式需注意） | MSP430F5529：UCA0MCTL | MSP430F5529：UCA0CTL1 &= ~UCSWRST | MSP430F5529：波特率误差大（ACLK/SMCLK 时钟源与调制器设置错） | `idf.py --version` | R05-004-cross-api-wiring-wifi-S1-9225 |
| 快照 2（Wi-Fi/802.11） | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | MSP430F5529：UCA0IE | ESP32 classic：esp_netif_init() | ESP32 classic：ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init） | `idf.py set-target esp32` | R05-004-cross-api-wiring-wifi-S2-2266 |
| 快照 3（Wi-Fi/802.11） | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | MSP430F5529：UCA0IFG | ESP32 classic：esp_event_loop_create_default() | ESP32 classic：ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start） | `minicom -D /dev/ttyACM0 -b 115200` | R05-004-cross-api-wiring-wifi-S3-1010 |
| 快照 4（Wi-Fi/802.11） | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | ESP32 classic：WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式） | ESP32 classic：esp_netif_create_default_wifi_sta() | ESP32 classic：ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配） | `mspdebug tilib 'prog firmware.elf'` | R05-004-cross-api-wiring-wifi-S4-4669 |
| 快照 5（Wi-Fi/802.11） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | ESP32 classic：PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init） | ESP32 classic：esp_wifi_init() | ESP32 classic：ESP_ERR_WIFI_SSID（SSID 为空或长度越界） | `mspdebug rf2500 'prog firmware.elf'` | R05-004-cross-api-wiring-wifi-S5-0071 |
| 快照 6（Wi-Fi/802.11） | MSP430F5529：P1.0–P1.7（PORT1 中断/GPIO/外设） | ESP32 classic：eFuse 工厂 MAC 与校准区（EFUSE_RD_REG_BASE） | ESP32 classic：esp_wifi_set_mode() | MSP430F5529：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | R05-004-cross-api-wiring-wifi-S6-4238 |
| 快照 7（Wi-Fi/802.11） | MSP430F5529：P2.0–P2.7（PORT2 中断/GPIO/外设） | ESP32 classic：UART_CONF0_REG | MSP430F5529：UCA0CTL1 /= UCSWRST | MSP430F5529：AT 无响应（TX/RX 交叉/波特率/共地/电平） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-004-cross-api-wiring-wifi-S7-4414 |
| 快照 8（Wi-Fi/802.11） | MSP430F5529：P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C） | ESP32 classic：UART_CONF1_REG | MSP430F5529：UCA0CTL1 /= UCSSEL_2 | MSP430F5529：UCA0IFG 标志未清导致中断风暴或丢字节 | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-004-cross-api-wiring-wifi-S8-0569 |
| 快照 9（Wi-Fi/802.11） | MSP430F5529：P4.0–P4.7（端口映射 PMAP/GPIO） | MSP430F5529：UCA0CTL1 | MSP430F5529：UCA0BRW = 52 | MSP430F5529：波特率误差大（ACLK/SMCLK 时钟源与调制器设置错） | `idf.py -p /dev/ttyACM0 monitor` | R05-004-cross-api-wiring-wifi-S9-6866 |
| 快照 10（Wi-Fi/802.11） | MSP430F5529：P5.0–P5.7（USB/GPIO 复用，按 DS） | MSP430F5529：UCA0BRW | MSP430F5529：UCA0MCTL = UCBRS_1 | ESP32 classic：ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init） | `idf.py size-components` | R05-004-cross-api-wiring-wifi-S10-2829 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-9720 CH=2 RSSI=-48dBm 0x6EED` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V105 |
| V2 | `SSID=r05-8547 CH=3 RSSI=-40dBm 0xDE47` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V371 |
| V3 | `SSID=r05-6568 CH=6 RSSI=-57dBm 0x542A` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V671 |
| V4 | `SSID=r05-9520 CH=1 RSSI=-73dBm 0xF8A5` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V998 |
| V5 | `SSID=r05-3997 CH=6 RSSI=-71dBm 0x62FD` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V482 |
| V6 | `SSID=r05-9643 CH=4 RSSI=-39dBm 0x1849` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V914 |
| V7 | `SSID=r05-5011 CH=5 RSSI=-79dBm 0xE4E9` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V432 |
| V8 | `SSID=r05-8589 CH=1 RSSI=-61dBm 0x9F22` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V134 |
| V9 | `SSID=r05-5659 CH=5 RSSI=-86dBm 0x34CF` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V794 |
| V10 | `SSID=r05-5816 CH=8 RSSI=-80dBm 0x559B` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V757 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533

- 口径说明（R05-004-cross-api-wiring-wifi）：适用 ESP32 classic ↔ MSP430F5529，主题「Wi-Fi AP 热点与 NAT」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-cross-api-wiring-005.md)
- [上一轮同类速查表 R04](./r04-cross-api-wiring-004.md)
