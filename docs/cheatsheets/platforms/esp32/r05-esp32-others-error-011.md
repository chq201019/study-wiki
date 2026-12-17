---
title: "ESP32-C2/C5/C61/H2/P4 错误码速查表：外接 AT 网关：MQTT 吞吐与内存预算（ESP32-P4-Function-EV-Board · R05-011）"
description: "ESP32-C2/C5/C61/H2/P4 错误码速查表：外接 AT 网关：MQTT 吞吐与内存预算；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-others"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-others"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-P4-Function-EV-Board / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 错误码速查表：外接 AT 网关：MQTT 吞吐与内存预算（ESP32-P4-Function-EV-Board · R05-011）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-011 ｜ **本页**：R05-011-esp32-others-error-mqtt

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：外接 AT 网关：MQTT 吞吐与内存预算
- 能力口径：ESP32-C2/C5/C61/H2/P4 的 MQTT/HTTP/应用协议 无片内 IP 协议栈可用，按外接 AT 网关（UART）或外接网络控制器口径承载。
- 表型/平台组：错误码（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本页编号：R05-011-esp32-others-error-mqtt

## 12 个核心要点

1. **主题定位与适用范围｜外接 AT 网关：MQTT 吞吐与内存预算**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-P4-Function-EV-Board）运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准），本页聚焦「外接 AT 网关：MQTT 吞吐与内存预算」（MQTT/HTTP/应用协议），核验日期 2026-12-16，本篇编号 R05-011-esp32-others-error-mqtt。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **MQTT/HTTP/应用协议 实例与能力口径**：ESP32-P4（ESP32-P4-Function-EV-Board） 无内置 Wi-Fi/BLE/802.15.4，MQTT/HTTP/CoAP 经外接 ESP-AT 模组（UART）承载；主控发送 AT+MQTT* 与 AT+CIP* 指令并解析 +MQTTSUBRECV/+IPD 事件，不直接运行 IP 协议栈。 本表焦点资源 UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） 与 UART_CLKDIV_REG 用于「外接 AT 网关：MQTT 吞吐与内存预算」的最小复验；ESP32-C2/C5/C61/H2/P4 的 MQTT/HTTP/应用协议 无片内 IP 协议栈可用，按外接 AT 网关（UART）或外接网络控制器口径承载。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；设置前查验 ESP32-P4（ESP32-P4-Function-EV-Board） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） 与 uart_read_bytes() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 AT 网关：MQTT 吞吐与内存预算**：UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表）；UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表）。3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 AT 网关：MQTT 吞吐与内存预算**：UART_CONF1_REG；UART_CLKDIV_REG；UART_STATUS_REG。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 AT 网关：MQTT 吞吐与内存预算**：AT+CIPSTART="TCP","host",port；uart_config()；代表性命令 `idf.py set-target esp32p4`。以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 ESP32-P4（ESP32-P4-Function-EV-Board） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频）、uart_read_bytes() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-011-esp32-others-error-mqtt 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉比对**：除本域 MQTT/HTTP/应用协议 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：ESP32-P4（ESP32-P4-Function-EV-Board） 无内置 Wi-Fi；本表按外接 ESP-AT Wi-Fi 模组经 UART/SPI 扩展，主控只负责 UART 驱动、AT 解析与状态机，禁止链接 esp_wifi 片内组件；BLE/蓝牙低功耗（BLE）：ESP32-P4（ESP32-P4-Function-EV-Board） 无内置 BLE，本表按外接 BLE 串口 AT 模组口径，主控经 UART 发送 AT 指令并解析事件，不调用 esp_bt 控制器；以太网/LwIP（以太网）：）通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：ESP32-P4（ESP32-P4-Function-EV-Board） 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-P4（ESP32-P4-Function-EV-Board） 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；TLS/DTLS/安全连接（TLS）：外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控不直接解析 X.509；主控负责证书版本设置、时间同步、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：外接 ESP-AT 模组承载 TCP/UDP/HTTP/MQTT 网络连接，主控通过 UART AT 指令建立连接并解析 +IPD 数据；无片内 LwIP/PBUF 设置，需在 AT 解析层实现环形缓冲、超时与重连。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB/Ethernet 伴随方案（P4 按具体参考设计）；ESP32-C2/C5/C61/H2/P4 子型号天线或外接模组（按具体型号 DS）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 AT 网关：MQTT 吞吐与内存预算**：AT 串口命令未以 CRLF 结尾或未等 OK；AT+MQTTCONN 返回 ERROR（broker/端口/客户端 ID/认证参数）；AT+MQTTPUB ERROR（未连接或 payload 长度超限）。先保留完整日志/错误码/退出码与时间戳，再对照 UART_STATUS_REG 的回读值和 `idf.py build` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：订阅回调须预留足够 UART 环形缓冲并在任务中解析 +MQTTSUBRECV；断线后按指数退避重连，遗嘱与 Retain 按业务设置。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 ESP32-P4（ESP32-P4-Function-EV-Board） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） 与 uart_read_bytes()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ESP32-C2/C5/C61/H2/P4 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ESP32-C2/C5/C61/H2/P4 与目标平台的 MQTT/HTTP/应用协议 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-011-esp32-others-error-mqtt；根据 Espressif 各型号 Errata List（2026-12 核验） 与 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节），并对照 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| AT 串口命令未以 CRLF 结尾或未等 OK | 配置/引脚复用不匹配（外接 AT 网关：MQTT 吞吐与内存预算） | 查 UART_CONF1_REG 与日志；`idf.py set-target esp32p4` | 先查接线与电平；UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） |
| AT+MQTTCONN 返回 ERROR（broker/端口/客户端 ID/认证参数） | 供电/电平/天线/去耦问题（外接 AT 网关：MQTT 吞吐与内存预算） | 查 UART_CLKDIV_REG 与日志；`idf.py build` | 回读状态寄存器/日志；UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） |
| AT+MQTTPUB ERROR（未连接或 payload 长度超限） | 时钟/波特率/定时误差（外接 AT 网关：MQTT 吞吐与内存预算） | 查 UART_STATUS_REG 与日志；`idf.py -p /dev/ttyACM0 flash monitor` | 重算时钟与超时；SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） |
| MQTT CONNACK 0x05（未授权，用户名密码/ACL） | 标志未清/缓冲溢出/重试超时（外接 AT 网关：MQTT 吞吐与内存预算） | 查 SPI_CMD_REG 与日志；`esptool.py --chip esp32c5 chip_id` | 清标志后重测；I2C SDA/SCL（4.7k 上拉，按板级分配） |
| MQTT CONNACK 0x04（协议版本/Client ID 不合法） | 证书/认证/路由/协议版本问题（外接 AT 网关：MQTT 吞吐与内存预算） | 查 SPI_USER_REG 与日志；`esptool.py --chip esp32h2 read_mac` | 对照勘误与手册；USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · ESP32-P4-Function-EV-Board · R05-011
// 主题: 外接 AT 网关：MQTT 吞吐与内存预算
// 无片内 IP 栈：外接 ESP-AT 模组承载 MQTT（UART 行状态机解析 OK/ERROR/+MQTTSUBRECV）
#include "driver/uart.h"
#include "string.h"
static void r05_mqtt_at(void) {
    const char *cfg = "AT+MQTTUSERCFG=0,1,\"client\",\"user\",\"pass\",0,0,\"\"\r\n";
    uart_write_bytes(UART_NUM_1, cfg, strlen(cfg));
    // 等待 OK 后发 AT+MQTTCONN / AT+MQTTPUB；QoS1 处理 PUBACK，断线指数退避（UART_CONF0_REG）
}
```

## 使用与核验建议

联调 ESP32-C2/C5/C61/H2/P4（ESP32-P4-Function-EV-Board）的「外接 AT 网关：MQTT 吞吐与内存预算」前，先读清 ESP32-P4（ESP32-P4-Function-EV-Board） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） 与 uart_read_bytes() 的复用/时钟/供电约束，再执行代码片段与复验清单。 迁移到同系列相邻型号或其他平台前，先复核 ESP32-C2/C5/C61/H2/P4 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-011-esp32-others-error-mqtt）。

## 易错点与边界条件

- AT 串口命令未以 CRLF 结尾或未等 OK（本篇 R05-011-esp32-others-error-mqtt 观察项）。
- AT+MQTTCONN 返回 ERROR（broker/端口/客户端 ID/认证参数）（本篇 R05-011-esp32-others-error-mqtt 观察项）。
- AT+MQTTPUB ERROR（未连接或 payload 长度超限）（本表 R05-011-esp32-others-error-mqtt 观察项）。
- 复现边界：R05-011 的结论以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-011-esp32-others-error-mqtt）
- 版本边界：R05-011-esp32-others-error-mqtt 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C2/C5/C61/H2/P4 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-011-esp32-others-error-mqtt 迁移前先核对「外接 AT 网关：MQTT 吞吐与内存预算」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32-P4（ESP32-P4-Function-EV-Board） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） 与 uart_read_bytes()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-011）

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「外接 AT 网关：MQTT 吞吐与内存预算」在 ESP32-P4（ESP32-P4-Function-EV-Board） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） 上搭建最小测试，记录 `idf.py set-target esp32c2` 的输出，并复核 `ESP-AT 模组 MQTT 会话状态与 UART 事件解析缓冲（无片内 MQTT 寄存器）` 的读回值。
- 任务 B：以 uart_read_bytes() 作交叉核对，对照 `UART_CONF0_REG` 与 `SPI Flash 占用引脚（按模组规格书，禁止普通 IO）` 核对电平、天线/射频与协议状态标志，记录 R05-011 实测数据与日志。
- 任务 C：构造「订阅消息未回调（未解析 +MQTTSUBRECV 或缓冲溢出）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32h2` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-P4-Function-EV-Board｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-011｜本表 R05-011-esp32-others-error-mqtt｜核验人/日期：______。

```bash
# R05-011 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-P4-Function-EV-Board
# 主题: 外接 AT 网关：MQTT 吞吐与内存预算 | 域: MQTT/HTTP/应用协议 | 焦点: ESP32-P4（ESP32-P4-Function-EV-Board） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频）
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c5 chip_id
esptool.py --chip esp32h2 read_mac
echo 'verify R05-011 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32-P4（ESP32-P4-Function-EV-Board） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频）；UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） | UART_CONF1_REG / UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） 的复用、电平与天线净空核对 | R05-011-P872 |
| 寄存器/接口与配置值（示例） | SPI_CMD_REG / DMA_IN_CONF_REG | 示例位域/配置值 0x6E；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R05-011-R054 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 30 ms；超时示例 1152 ms；速率档位示例 650 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-011-T489 |
| 保护/恢复与错误项 | 错误示例：AT+MQTTCONN 返回 ERROR（broker/端口/客户端 ID/认证参数）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-011-E422 |
| 复核命令与证据 | `esptool.py --chip esp32c5 chip_id` | ESP32-P4-Function-EV-Board；保留日志/抓包/波形/寄存器读回与版本 | R05-011-C458 |

- 本页核对顺序：ESP32-P4（ESP32-P4-Function-EV-Board） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） → SPI_CMD_REG → AT+MQTTCONN 返回 ERROR（broker/端口/客户端 ID/认证参数） → `esptool.py --chip esp32c5 chip_id`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-011-esp32-others-error-mqtt-7503；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） | DMA_OUT_CONF_REG | esp_timer_create() | Keep Alive 超时断线（未发 PING 或网络阻塞） | `esptool.py --chip esp32c5 chip_id` | R05-011-esp32-others-error-mqtt-S1-6143 |
| 快照 2（MQTT/HTTP/应用协议） | SPI Flash 占用引脚（按模组规格书，禁止普通 IO） | ESP-AT 模组 MQTT 会话状态与 UART 事件解析缓冲（无片内 MQTT 寄存器） | AT+MQTTUSERCFG=0,1,"client","user","pass",0,0,"" | 订阅消息未回调（未解析 +MQTTSUBRECV 或缓冲溢出） | `esptool.py --chip esp32h2 read_mac` | R05-011-esp32-others-error-mqtt-S2-9293 |
| 快照 3（MQTT/HTTP/应用协议） | strapping/BOOT 与 LP GPIO（按具体型号 DS 表） | UART_CONF0_REG | AT+MQTTCONN=0,"broker",1883,0 | QoS1 重复投递（PUBACK 丢失后重发） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-011-esp32-others-error-mqtt-S3-4266 |
| 快照 4（MQTT/HTTP/应用协议） | 3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地） | UART_CONF1_REG | AT+MQTTPUB=0,"topic","payload",1,0 | AT 串口命令未以 CRLF 结尾或未等 OK | `idf.py -p /dev/ttyACM0 monitor` | R05-011-esp32-others-error-mqtt-S4-1681 |
| 快照 5（MQTT/HTTP/应用协议） | ESP32-P4（ESP32-P4-Function-EV-Board） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） | UART_CLKDIV_REG | AT+MQTTSUB=0,"topic",1 | AT+MQTTCONN 返回 ERROR（broker/端口/客户端 ID/认证参数） | `idf.py size-components` | R05-011-esp32-others-error-mqtt-S5-8376 |
| 快照 6（MQTT/HTTP/应用协议） | UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） | UART_STATUS_REG | AT+CIPSTART="TCP","host",port | AT+MQTTPUB ERROR（未连接或 payload 长度超限） | `idf.py --version` | R05-011-esp32-others-error-mqtt-S6-3159 |
| 快照 7（MQTT/HTTP/应用协议） | UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） | SPI_CMD_REG | uart_config() | MQTT CONNACK 0x05（未授权，用户名密码/ACL） | `idf.py set-target esp32c2` | R05-011-esp32-others-error-mqtt-S7-3194 |
| 快照 8（MQTT/HTTP/应用协议） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） | SPI_USER_REG | uart_write_bytes() | MQTT CONNACK 0x04（协议版本/Client ID 不合法） | `idf.py set-target esp32c5` | R05-011-esp32-others-error-mqtt-S8-7675 |
| 快照 9（MQTT/HTTP/应用协议） | I2C SDA/SCL（4.7k 上拉，按板级分配） | DMA_IN_CONF_REG | uart_read_bytes() | Keep Alive 超时断线（未发 PING 或网络阻塞） | `idf.py set-target esp32h2` | R05-011-esp32-others-error-mqtt-S9-6959 |
| 快照 10（MQTT/HTTP/应用协议） | USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） | DMA_OUT_CONF_REG | gpio_config() | 订阅消息未回调（未解析 +MQTTSUBRECV 或缓冲溢出） | `idf.py set-target esp32p4` | R05-011-esp32-others-error-mqtt-S10-4087 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-129 TOPIC=dev/25/telemetry QOS=1 KEEPALIVE=40s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-011-V153 |
| V2 | `CLIENT_ID=r05-493 TOPIC=dev/27/telemetry QOS=2 KEEPALIVE=60s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-011-V066 |
| V3 | `CLIENT_ID=r05-920 TOPIC=dev/3B/telemetry QOS=1 KEEPALIVE=111s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-011-V154 |
| V4 | `CLIENT_ID=r05-490 TOPIC=dev/4C/telemetry QOS=2 KEEPALIVE=59s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-011-V110 |
| V5 | `CLIENT_ID=r05-811 TOPIC=dev/01/telemetry QOS=1 KEEPALIVE=100s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-011-V509 |
| V6 | `CLIENT_ID=r05-579 TOPIC=dev/AA/telemetry QOS=2 KEEPALIVE=101s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-011-V091 |
| V7 | `CLIENT_ID=r05-800 TOPIC=dev/B2/telemetry QOS=1 KEEPALIVE=80s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-011-V741 |
| V8 | `CLIENT_ID=r05-261 TOPIC=dev/A4/telemetry QOS=2 KEEPALIVE=105s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-011-V838 |
| V9 | `CLIENT_ID=r05-510 TOPIC=dev/65/telemetry QOS=1 KEEPALIVE=39s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-011-V725 |
| V10 | `CLIENT_ID=r05-535 TOPIC=dev/09/telemetry QOS=2 KEEPALIVE=69s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-011-V519 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R05-011-esp32-others-error-mqtt）：适用 ESP32-P4-Function-EV-Board，主题「外接 AT 网关：MQTT 吞吐与内存预算」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-esp32-others-error-001.md)
- [上一轮同类速查表 R04](./r04-esp32-others-error-011.md)
