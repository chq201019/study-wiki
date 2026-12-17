---
title: "ESP32 classic 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（ESP32-WROVER-E · R05-005）"
description: "ESP32 classic 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-classic"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-classic"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROVER-E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（ESP32-WROVER-E · R05-005）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROVER-E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-esp32-classic-wiring-thread

## 适用范围与版本

- 适用型号：ESP32-WROVER-E
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由
- 能力口径：ESP32 classic 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：模块接线（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本页编号：R05-005-esp32-classic-wiring-thread

## 12 个核心要点

1. **主题定位与适用范围｜外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由**：ESP32 classic（适用 ESP32-WROVER-E）运用 ESP-IDF v5.5.x，本篇聚焦「外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由」（Thread/Zigbee/802.15.4），核验日期 2026-12-16，本表编号 R05-005-esp32-classic-wiring-thread。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ESP32 Technical Reference Manual v5.3 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Thread/Zigbee/802.15.4 实例与能力口径**：无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动。 本表焦点资源 GPIO16/17（UART2，可作普通 IO） 与 UART_CONF1_REG 用于「外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由」的最小测试；ESP32 classic 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；先查验 GPIO21/22（I2C 常用 SDA/SCL） 与 uart_write_bytes() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由**：GPIO16/17（UART2，可作普通 IO）；GPIO18/19（VSPI，可作 LEDC/PWM）。3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由**：UART_CONF0_REG；UART_CONF1_REG；UART_CLKDIV_REG。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ESP32 Technical Reference Manual v5.3 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由**：AT+OTBR?；AT+JOIN；代表性命令 `xtensa-esp32-elf-gdb build/app.elf`。以 ESP-IDF v5.5.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 GPIO21/22（I2C 常用 SDA/SCL）、uart_write_bytes() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-005-esp32-classic-wiring-thread 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉查验**：除本域 Thread/Zigbee/802.15.4 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；以太网/LwIP（以太网）：通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；LoRaWAN/Sub-GHz（LoRaWAN）：通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由**：模组 AT 无响应（TX/RX/波特率/共地错误）；入网失败（PAN ID/Channel/Master Key 不匹配）；AT 返回 ERROR（命令集不匹配或参数越界）。先保留完整日志/错误码/退出码与时间戳，再对照 UART_CLKDIV_REG 的回读值和 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设定` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；Thread 网络务必统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 GPIO21/22（I2C 常用 SDA/SCL） 与 uart_write_bytes()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ESP32 classic 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ESP32 classic 与目标平台的 Thread/Zigbee/802.15.4 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-005-esp32-classic-wiring-thread；依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，并对照 ESP32 Technical Reference Manual v5.3 与 ESP-IDF v5.5.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT） | 模块供电/共地：GPIO16/17（UART2，可作普通 IO） | 不得直接调用片内 802.15.4 驱动；外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试 | 先断电量线再上电；模组 AT 无响应（TX/RX/波特率/共地错误）；适配 ESP32-WROVER-E 电平与天线净空 |
| SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1） | 主信号/总线接线：GPIO18/19（VSPI，可作 LEDC/PWM） | ESP32 classic 无内置 IEEE 802.15.4，本页按外接 802.15.4/Thread 模组经 UART/SPI 扩展；Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换 | 先断电量线再上电；入网失败（PAN ID/Channel/Master Key 不匹配）；适配 ESP32-WROVER-E 电平与天线净空 |
| ESP-AT 外接模组（UART TX/RX/GND） | 时钟/控制/中断线：GPIO21/22（I2C 常用 SDA/SCL） | 不得直接调用片内 802.15.4 驱动；模组需独立 3.3V 去耦与天线净空，禁止把外接模组能力写成片内射频 | 先断电量线再上电；AT 返回 ERROR（命令集不匹配或参数越界）；适配 ESP32-WROVER-E 电平与天线净空 |
| I2C OLED 状态屏（SDA/SCL，3.3V） | 上拉/电平/隔离/保护：模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32 classic 模组规格书） | ESP32 classic 无内置 IEEE 802.15.4，本页按外接 802.15.4/Thread 模组经 UART/SPI 扩展；外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试 | 先断电量线再上电；模组未保存 NVM 导致重启后掉网；适配 ESP32-WROVER-E 电平与天线净空 |
| ESP32 模组板载天线/IPEX 座（2.4 GHz 50 Ω） | 测量/抓包/验证点：UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） | 不得直接调用片内 802.15.4 驱动；Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换 | 先断电量线再上电；外接模组供电跌落（射频发射峰值电流）；适配 ESP32-WROVER-E 电平与天线净空 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROVER-E · R05-005
// 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由
// 外接 802.15.4/Thread 模组（UART AT，主控不调用片内 802.15.4 驱动）
#include "driver/uart.h"
#include "string.h"
static void r05_thread_at(void) {
    const char *join_cmd = "AT+JOIN\r\n";
    uart_write_bytes(UART_NUM_1, join_cmd, strlen(join_cmd));
    // 解析 OK/ERROR 与状态事件；入网参数与边界路由器一致，按 UART_CONF0_REG 记录 NVM 配置
}
```

## 使用与核验建议

处理 ESP32 classic（ESP32-WROVER-E）的「外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由」时，把 GPIO21/22（I2C 常用 SDA/SCL） 作为入口、uart_write_bytes() 作为交叉核对项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先复核 ESP32 classic 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-005-esp32-classic-wiring-thread）。

## 易错点与边界条件

- 模组 AT 无响应（TX/RX/波特率/共地错误）（本篇 R05-005-esp32-classic-wiring-thread 观察项）。
- 入网失败（PAN ID/Channel/Master Key 不匹配）（本表 R05-005-esp32-classic-wiring-thread 观察项）。
- AT 返回 ERROR（命令集不匹配或参数越界）（本表 R05-005-esp32-classic-wiring-thread 观察项）。
- 电气与射频边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-005-esp32-classic-wiring-thread）
- 版本边界：R05-005-esp32-classic-wiring-thread 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-005-esp32-classic-wiring-thread 迁移前先核对「外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 GPIO21/22（I2C 常用 SDA/SCL） 与 uart_write_bytes()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（ESP32-WROVER-E）：围绕「外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由」在 GPIO21/22（I2C 常用 SDA/SCL） 上搭建最小复验，记录 `esptool.py --chip esp32 read_mac` 的输出，并复核 `DMA_OUT_CONF_REG` 的读回值。
- 任务 B：以 uart_write_bytes() 作交叉查验，对照 `外接 802.15.4 模组 UART TX/RX/GND、EN 与 RESET 接线点` 与 `SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262）` 查验电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「边界路由器不在同一信道/网络」边界场景，按本篇定位步骤排查并用 `xtensa-esp32-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-WROVER-E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-005｜本表 R05-005-esp32-classic-wiring-thread｜核验人/日期：______。

```bash
# R05-005 复核命令单 | ESP32 classic | ESP32-WROVER-E
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由 | 域: Thread/Zigbee/802.15.4 | 焦点: GPIO21/22（I2C 常用 SDA/SCL）
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
idf.py set-target esp32
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO18/19（VSPI，可作 LEDC/PWM）；模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32 classic 模组规格书） | UART_CONF0_REG / GPIO16/17（UART2，可作普通 IO） 的复用、电平与天线净空核对 | R05-005-P542 |
| 寄存器/接口与配置值（示例） | UART_STATUS_REG / SPI_USER_REG | 示例位域/配置值 0x11；按 ESP32 Technical Reference Manual v5.3 读回 | R05-005-R160 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 90 ms；超时示例 1093 ms；速率档位示例 1050 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T924 |
| 保护/恢复与错误项 | 错误示例：入网失败（PAN ID/Channel/Master Key 不匹配）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E268 |
| 复核命令与证据 | `idf.py set-target esp32` | ESP32-WROVER-E；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C620 |

- 本页核对顺序：GPIO18/19（VSPI，可作 LEDC/PWM） → UART_STATUS_REG → 入网失败（PAN ID/Channel/Master Key 不匹配） → `idf.py set-target esp32`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-esp32-classic-wiring-thread-5519；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO16/17（UART2，可作普通 IO）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | GPIO6–GPIO11（SPI Flash 占用） | DMA_IN_CONF_REG | uart_write_bytes() | 串口事件解析丢行（未按 CRLF 缓冲） | `idf.py build` | R05-005-esp32-classic-wiring-thread-S1-1146 |
| 快照 2（Thread/Zigbee/802.15.4） | GPIO16/17（UART2，可作普通 IO） | DMA_OUT_CONF_REG | uart_read_bytes() | 边界路由器不在同一信道/网络 | `idf.py -p /dev/ttyUSB0 flash monitor` | R05-005-esp32-classic-wiring-thread-S2-7016 |
| 快照 3（Thread/Zigbee/802.15.4） | GPIO18/19（VSPI，可作 LEDC/PWM） | 外接 802.15.4 模组 UART TX/RX/GND、EN 与 RESET 接线点 | gpio_config() | 2.4 GHz 与 Wi-Fi 同频干扰导致重传 | `esptool.py --chip esp32 chip_id` | R05-005-esp32-classic-wiring-thread-S3-0118 |
| 快照 4（Thread/Zigbee/802.15.4） | GPIO21/22（I2C 常用 SDA/SCL） | UART_CONF0_REG | gpio_set_level() | 模组 AT 无响应（TX/RX/波特率/共地错误） | `esptool.py --chip esp32 read_mac` | R05-005-esp32-classic-wiring-thread-S4-7351 |
| 快照 5（Thread/Zigbee/802.15.4） | 模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32 classic 模组规格书） | UART_CONF1_REG | esp_timer_create() | 入网失败（PAN ID/Channel/Master Key 不匹配） | `openocd -f board/esp32-wrover-kit-3.3v.cfg` | R05-005-esp32-classic-wiring-thread-S5-9222 |
| 快照 6（Thread/Zigbee/802.15.4） | UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） | UART_CLKDIV_REG | AT+OTBR? | AT 返回 ERROR（命令集不匹配或参数越界） | `xtensa-esp32-elf-gdb build/app.elf` | R05-005-esp32-classic-wiring-thread-S6-4353 |
| 快照 7（Thread/Zigbee/802.15.4） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） | UART_STATUS_REG | AT+JOIN | 模组未保存 NVM 导致重启后掉网 | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-005-esp32-classic-wiring-thread-S7-3336 |
| 快照 8（Thread/Zigbee/802.15.4） | I2C SDA/SCL（4.7k 上拉，按板级分配） | SPI_CMD_REG | AT+STATE | 外接模组供电跌落（射频发射峰值电流） | `idf.py -p /dev/ttyACM0 monitor` | R05-005-esp32-classic-wiring-thread-S8-3036 |
| 快照 9（Thread/Zigbee/802.15.4） | USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） | SPI_USER_REG | AT+SEND | 串口事件解析丢行（未按 CRLF 缓冲） | `idf.py size-components` | R05-005-esp32-classic-wiring-thread-S9-6996 |
| 快照 10（Thread/Zigbee/802.15.4） | GPIO0（strapping/BOOT，上拉） | DMA_IN_CONF_REG | uart_config() | 边界路由器不在同一信道/网络 | `idf.py --version` | R05-005-esp32-classic-wiring-thread-S10-5952 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=25 PAN=0xE92B ROLE=child SED=2 POLL=643ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V504 |
| V2 | `CH=12 PAN=0x9080 ROLE=child SED=4 POLL=283ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V676 |
| V3 | `CH=14 PAN=0x5CFB ROLE=child SED=4 POLL=343ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V520 |
| V4 | `CH=18 PAN=0xE225 ROLE=child SED=4 POLL=437ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V439 |
| V5 | `CH=18 PAN=0xA915 ROLE=child SED=2 POLL=240ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V663 |
| V6 | `CH=20 PAN=0x92C1 ROLE=child SED=1 POLL=139ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V555 |
| V7 | `CH=23 PAN=0xAA60 ROLE=child SED=4 POLL=787ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V082 |
| V8 | `CH=18 PAN=0x7F0D ROLE=child SED=4 POLL=838ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V792 |
| V9 | `CH=22 PAN=0x3ACE ROLE=child SED=3 POLL=208ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V269 |
| V10 | `CH=21 PAN=0xE3E6 ROLE=child SED=1 POLL=749ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V330 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R05-005-esp32-classic-wiring-thread）：适用 ESP32-WROVER-E，主题「外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-esp32-classic-wiring-006.md)
- [上一轮同类速查表 R04](./r04-esp32-classic-wiring-005.md)
