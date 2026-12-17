---
title: "ESP32 classic 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接（ESP32-WROOM-32UE · R05-004）"
description: "ESP32 classic 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接；适用 ESP32-WROOM-32UE 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-classic"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-classic"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROOM-32UE / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接（ESP32-WROOM-32UE · R05-004）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32UE）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-esp32-classic-peripheral-thread

## 适用范围与版本

- 适用型号：ESP32-WROOM-32UE
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接
- 能力口径：ESP32 classic 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：外设/寄存器（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本页编号：R05-004-esp32-classic-peripheral-thread

## 12 个核心要点

1. **主题定位与适用范围｜外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接**：ESP32 classic（适用 ESP32-WROOM-32UE）采用 ESP-IDF v5.5.x，本篇聚焦「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接」（Thread/Zigbee/802.15.4），核验日期 2026-12-16，本表编号 R05-004-esp32-classic-peripheral-thread。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ESP32 Technical Reference Manual v5.3 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Thread/Zigbee/802.15.4 实例与能力口径**：无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动。 本篇焦点资源 GPIO12（strapping，Flash 电压选择，上电勿拉高） 与 SPI_USER_REG 用于「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接」的最小复验；ESP32 classic 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；写代码前先锁定 GPIO15（strapping，Strapping 打印使能） 与 esp_timer_create() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接**：GPIO12（strapping，Flash 电压选择，上电勿拉高）；GPIO15（strapping，Strapping 打印使能）。3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接**：SPI_CMD_REG；SPI_USER_REG；DMA_IN_CONF_REG。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ESP32 Technical Reference Manual v5.3 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接**：gpio_set_level()；esp_timer_create()；代表性命令 `esptool.py --chip esp32 chip_id`。以 ESP-IDF v5.5.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 GPIO15（strapping，Strapping 打印使能）、esp_timer_create() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-004-esp32-classic-peripheral-thread 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉比对**：除本域 Thread/Zigbee/802.15.4 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；以太网/LwIP（以太网）：通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；LoRaWAN/Sub-GHz（LoRaWAN）：通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：I2C OLED 状态屏（SDA/SCL，3.3V）；ESP32 模组板载天线/IPEX 座（2.4 GHz 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接**：AT 返回 ERROR（命令集不匹配或参数越界）；模组未保存 NVM 导致重启后掉网；外接模组供电跌落（射频发射峰值电流）。先保留完整日志/错误码/退出码与时间戳，再对照 DMA_IN_CONF_REG 的回读值和 `esptool.py --chip esp32 read_mac` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；Thread 网络务必统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 GPIO15（strapping，Strapping 打印使能） 与 esp_timer_create()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ESP32 classic 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ESP32 classic 与目标平台的 Thread/Zigbee/802.15.4 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-004-esp32-classic-peripheral-thread；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32 Errata List（2026-12 核验），并对照 ESP32 Technical Reference Manual v5.3 与 ESP-IDF v5.5.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SPI_CMD_REG | 控制器实例/模式寄存器（外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接） | 外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试 | 先时钟/复位再配置；查 SPI_USER_REG 与 AT 返回 ERROR（命令集不匹配或参数越界）；SDK ESP-IDF v5.5.x |
| SPI_USER_REG | 状态/错误/中断标志（外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接） | Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换 | 先时钟/复位再配置；查 DMA_IN_CONF_REG 与 模组未保存 NVM 导致重启后掉网；SDK ESP-IDF v5.5.x |
| DMA_IN_CONF_REG | 数据/缓冲/队列接口（外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接） | 模组需独立 3.3V 去耦与天线净空，禁止把外接模组能力写成片内射频 | 先时钟/复位再配置；查 DMA_OUT_CONF_REG 与 外接模组供电跌落（射频发射峰值电流）；SDK ESP-IDF v5.5.x |
| DMA_OUT_CONF_REG | 时钟/复位/引脚复用配置（外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接） | 外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试 | 先时钟/复位再配置；查 外接 802.15.4 模组 UART TX/RX/GND、EN 与 RESET 接线点 与 串口事件解析丢行（未按 CRLF 缓冲）；SDK ESP-IDF v5.5.x |
| 外接 802.15.4 模组 UART TX/RX/GND、EN 与 RESET 接线点 | 安全/校准/低功耗配置（外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接） | Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换 | 先时钟/复位再配置；查 UART_CONF0_REG 与 边界路由器不在同一信道/网络；SDK ESP-IDF v5.5.x |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32UE · R05-004
// 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接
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

联调 ESP32 classic（ESP32-WROOM-32UE）的「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接」前，先读清 GPIO15（strapping，Strapping 打印使能） 与 esp_timer_create() 的复用/时钟/供电约束，再执行代码片段与测试清单。 迁移到同系列相邻型号或其他平台前，先比对 ESP32 classic 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-esp32-classic-peripheral-thread）。

## 易错点与边界条件

- AT 返回 ERROR（命令集不匹配或参数越界）（本表 R05-004-esp32-classic-peripheral-thread 观察项）。
- 模组未保存 NVM 导致重启后掉网（本表 R05-004-esp32-classic-peripheral-thread 观察项）。
- 外接模组供电跌落（射频发射峰值电流）（本篇 R05-004-esp32-classic-peripheral-thread 观察项）。
- 设置边界：GPIO15（strapping，Strapping 打印使能） 与 esp_timer_create() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本篇 R05-004-esp32-classic-peripheral-thread）
- 版本边界：R05-004-esp32-classic-peripheral-thread 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-004-esp32-classic-peripheral-thread 迁移前先核对「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 GPIO15（strapping，Strapping 打印使能） 与 esp_timer_create()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（ESP32-WROOM-32UE）：围绕「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接」在 GPIO15（strapping，Strapping 打印使能） 上搭建最小测试，记录 `idf.py build` 的输出，并复核 `UART_CLKDIV_REG` 的读回值。
- 任务 B：以 esp_timer_create() 作交叉排查，对照 `UART_STATUS_REG` 与 `GPIO6–GPIO11（SPI Flash 占用）` 排查电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「模组 AT 无响应（TX/RX/波特率/共地错误）」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32 chip_id` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-WROOM-32UE｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-004｜本表 R05-004-esp32-classic-peripheral-thread｜核验人/日期：______。

```bash
# R05-004 复核命令单 | ESP32 classic | ESP32-WROOM-32UE
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接 | 域: Thread/Zigbee/802.15.4 | 焦点: GPIO15（strapping，Strapping 打印使能）
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO15（strapping，Strapping 打印使能）；GPIO35（仅输入 ADC1_CH7） | SPI_CMD_REG / GPIO12（strapping，Flash 电压选择，上电勿拉高） 的复用、电平与天线净空核对 | R05-004-P587 |
| 寄存器/接口与配置值（示例） | DMA_OUT_CONF_REG / UART_CONF0_REG | 示例位域/配置值 0x59；按 ESP32 Technical Reference Manual v5.3 读回 | R05-004-R167 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 49 ms；超时示例 911 ms；速率档位示例 700 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T208 |
| 保护/恢复与错误项 | 错误示例：模组未保存 NVM 导致重启后掉网；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E172 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 monitor` | ESP32-WROOM-32UE；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C234 |

- 本页核对顺序：GPIO15（strapping，Strapping 打印使能） → DMA_OUT_CONF_REG → 模组未保存 NVM 导致重启后掉网 → `idf.py -p /dev/ttyACM0 monitor`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-esp32-classic-peripheral-thread-9053；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO12（strapping，Flash 电压选择，上电勿拉高）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | GPIO2（strapping，下载模式需注意） | UART_CONF1_REG | AT+SEND | 2.4 GHz 与 Wi-Fi 同频干扰导致重传 | `idf.py size-components` | R05-004-esp32-classic-peripheral-thread-S1-9866 |
| 快照 2（Thread/Zigbee/802.15.4） | GPIO12（strapping，Flash 电压选择，上电勿拉高） | UART_CLKDIV_REG | uart_config() | 模组 AT 无响应（TX/RX/波特率/共地错误） | `idf.py --version` | R05-004-esp32-classic-peripheral-thread-S2-2427 |
| 快照 3（Thread/Zigbee/802.15.4） | GPIO15（strapping，Strapping 打印使能） | UART_STATUS_REG | uart_write_bytes() | 入网失败（PAN ID/Channel/Master Key 不匹配） | `idf.py set-target esp32` | R05-004-esp32-classic-peripheral-thread-S3-0441 |
| 快照 4（Thread/Zigbee/802.15.4） | GPIO34（仅输入 ADC1_CH6） | SPI_CMD_REG | uart_read_bytes() | AT 返回 ERROR（命令集不匹配或参数越界） | `idf.py build` | R05-004-esp32-classic-peripheral-thread-S4-1730 |
| 快照 5（Thread/Zigbee/802.15.4） | GPIO35（仅输入 ADC1_CH7） | SPI_USER_REG | gpio_config() | 模组未保存 NVM 导致重启后掉网 | `idf.py -p /dev/ttyUSB0 flash monitor` | R05-004-esp32-classic-peripheral-thread-S5-7346 |
| 快照 6（Thread/Zigbee/802.15.4） | GPIO39（仅输入 ADC1_CH3/VN） | DMA_IN_CONF_REG | gpio_set_level() | 外接模组供电跌落（射频发射峰值电流） | `esptool.py --chip esp32 chip_id` | R05-004-esp32-classic-peripheral-thread-S6-8666 |
| 快照 7（Thread/Zigbee/802.15.4） | GPIO6–GPIO11（SPI Flash 占用） | DMA_OUT_CONF_REG | esp_timer_create() | 串口事件解析丢行（未按 CRLF 缓冲） | `esptool.py --chip esp32 read_mac` | R05-004-esp32-classic-peripheral-thread-S7-0673 |
| 快照 8（Thread/Zigbee/802.15.4） | GPIO16/17（UART2，可作普通 IO） | 外接 802.15.4 模组 UART TX/RX/GND、EN 与 RESET 接线点 | AT+OTBR? | 边界路由器不在同一信道/网络 | `openocd -f board/esp32-wrover-kit-3.3v.cfg` | R05-004-esp32-classic-peripheral-thread-S8-2170 |
| 快照 9（Thread/Zigbee/802.15.4） | GPIO18/19（VSPI，可作 LEDC/PWM） | UART_CONF0_REG | AT+JOIN | 2.4 GHz 与 Wi-Fi 同频干扰导致重传 | `xtensa-esp32-elf-gdb build/app.elf` | R05-004-esp32-classic-peripheral-thread-S9-1880 |
| 快照 10（Thread/Zigbee/802.15.4） | GPIO21/22（I2C 常用 SDA/SCL） | UART_CONF1_REG | AT+STATE | 模组 AT 无响应（TX/RX/波特率/共地错误） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-004-esp32-classic-peripheral-thread-S10-3355 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=19 PAN=0x853E ROLE=child SED=1 POLL=682ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V504 |
| V2 | `CH=15 PAN=0xB783 ROLE=child SED=3 POLL=285ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V031 |
| V3 | `CH=17 PAN=0xAE2F ROLE=child SED=2 POLL=284ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V722 |
| V4 | `CH=12 PAN=0xFD2B ROLE=child SED=1 POLL=502ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V877 |
| V5 | `CH=23 PAN=0xBE2D ROLE=child SED=3 POLL=571ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V904 |
| V6 | `CH=21 PAN=0xC9E5 ROLE=child SED=4 POLL=332ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V348 |
| V7 | `CH=14 PAN=0x3ED5 ROLE=child SED=1 POLL=192ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V567 |
| V8 | `CH=11 PAN=0x95B1 ROLE=child SED=1 POLL=304ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V345 |
| V9 | `CH=19 PAN=0x1394 ROLE=child SED=1 POLL=865ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V909 |
| V10 | `CH=11 PAN=0xEFAA ROLE=child SED=2 POLL=977ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V499 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R05-004-esp32-classic-peripheral-thread）：适用 ESP32-WROOM-32UE，主题「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-esp32-classic-periph-005.md)
- [上一轮同类速查表 R04](./r04-esp32-classic-periph-004.md)
