---
title: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）（ESP32-P4-Function-EV-Board · R05-009）"
description: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-others"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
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

# ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）（ESP32-P4-Function-EV-Board · R05-009）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-009 ｜ **本页**：R05-009-esp32-others-peripheral-ble

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）
- 能力口径：ESP32-C2/C5/C61/H2/P4 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：外设/寄存器（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本页编号：R05-009-esp32-others-peripheral-ble

## 12 个核心要点

1. **主题定位与适用范围｜外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-P4-Function-EV-Board）运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准），本页聚焦「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」（BLE/蓝牙低功耗），核验日期 2026-12-16，本篇编号 R05-009-esp32-others-peripheral-ble。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **BLE/蓝牙低功耗 实例与能力口径**：ESP32-P4（ESP32-P4-Function-EV-Board） 无内置 BLE，本表按外接 BLE 串口 AT 模组口径，主控经 UART 发送 AT 指令并解析事件，不调用 esp_bt 控制器。 本表焦点资源 SPI Flash 占用引脚（按模组规格书，禁止普通 IO） 与 DMA_OUT_CONF_REG 用于「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」的最小测试；ESP32-C2/C5/C61/H2/P4 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；记录与复现时保留 USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） 与 AT+BLEADVSTOP 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）**：SPI Flash 占用引脚（按模组规格书，禁止普通 IO）；strapping/BOOT 与 LP GPIO（按具体型号 DS 表）。3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）**：DMA_IN_CONF_REG；DMA_OUT_CONF_REG；BLE AT 模组 UART TX/RX/GND 与 EN/STATE 接线点。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）**：uart_read_bytes()；gpio_config()；代表性命令 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设定`。以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留）、AT+BLEADVSTOP 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-009-esp32-others-peripheral-ble 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉查验**：除本域 BLE/蓝牙低功耗 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：ESP32-P4（ESP32-P4-Function-EV-Board） 无内置 Wi-Fi；本篇按外接 ESP-AT Wi-Fi 模组经 UART/SPI 扩展，主控只负责 UART 驱动、AT 解析与状态机，禁止链接 esp_wifi 片内组件；以太网/LwIP（以太网）：）通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：ESP32-P4（ESP32-P4-Function-EV-Board） 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-P4（ESP32-P4-Function-EV-Board） 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：ESP32-P4（ESP32-P4-Function-EV-Board） 无内置 Wi-Fi/BLE/802.15.4，MQTT/HTTP/CoAP 经外接 ESP-AT 模组（UART）承载；主控发送 AT+MQTT* 与 AT+CIP* 指令并解析 +MQTTSUBRECV/+IPD 事件，不直接运行 IP 协议栈；TLS/DTLS/安全连接（TLS）：外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控不直接解析 X.509；主控负责证书版本设置、时间同步、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：外接 ESP-AT 模组承载 TCP/UDP/HTTP/MQTT 网络连接，主控通过 UART AT 指令建立连接并解析 +IPD 数据；无片内 LwIP/PBUF 设置，需在 AT 解析层实现环形缓冲、超时与重连。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）；USB/Ethernet 伴随方案（P4 按具体参考设计）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）**：模组供电不足导致反复重启（3.3V 峰值电流）；TX/RX 接反或未共地导致 AT 无响应；配对失败（模组 IO 能力与手机端不匹配）。先保留完整日志/错误码/退出码与时间戳，再对照 BLE AT 模组 UART TX/RX/GND 与 EN/STATE 接线点 的回读值和 `idf.py -p /dev/ttyACM0 monitor` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：外接 BLE 模组运用 3.3V 供电与 UART TX/RX 交叉接线，AT 指令以 CRLF 结尾并等待 OK/ERROR；广播、连接、GATT 通知由模组协议栈完成，主控需保存连接状态并在断线后重开广播。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） 与 AT+BLEADVSTOP。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ESP32-C2/C5/C61/H2/P4 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ESP32-C2/C5/C61/H2/P4 与目标平台的 BLE/蓝牙低功耗 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-009-esp32-others-peripheral-ble；根据 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节） 与 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验），并对照 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| DMA_IN_CONF_REG | 控制器实例/模式寄存器（外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）） | 外接 BLE 模组使用 3.3V 供电与 UART TX/RX 交叉接线，AT 指令以 CRLF 结尾并等待 OK/ERROR | 先时钟/复位再配置；查 DMA_OUT_CONF_REG 与 模组供电不足导致反复重启（3.3V 峰值电流）；SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） |
| DMA_OUT_CONF_REG | 状态/错误/中断标志（外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）） | 广播、连接、GATT 通知由模组协议栈完成，主控需保存连接状态并在断线后重开广播 | 先时钟/复位再配置；查 BLE AT 模组 UART TX/RX/GND 与 EN/STATE 接线点 与 TX/RX 接反或未共地导致 AT 无响应；SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） |
| BLE AT 模组 UART TX/RX/GND 与 EN/STATE 接线点 | 数据/缓冲/队列接口（外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）） | 广播间隔与连接参数由模组 AT 参数设置，量产应关闭未用调试透传并启用配对/绑定，避免裸透传泄露数据 | 先时钟/复位再配置；查 UART_CONF0_REG 与 配对失败（模组 IO 能力与手机端不匹配）；SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） |
| UART_CONF0_REG | 时钟/复位/引脚复用配置（外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）） | 外接 BLE 模组使用 3.3V 供电与 UART TX/RX 交叉接线，AT 指令以 CRLF 结尾并等待 OK/ERROR | 先时钟/复位再配置；查 UART_CONF1_REG 与 与 Wi-Fi 模组同频干扰（2.4 GHz 共存）；SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） |
| UART_CONF1_REG | 安全/校准/低功耗配置（外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）） | 广播、连接、GATT 通知由模组协议栈完成，主控需保存连接状态并在断线后重开广播 | 先时钟/复位再配置；查 UART_CLKDIV_REG 与 BLE 模组返回 ERROR（AT 固件命令集/波特率不匹配）；SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · ESP32-P4-Function-EV-Board · R05-009
// 主题: 外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）
// 外接 BLE 串口 AT 模组（本型号无片内 BLE；UART 交叉共地 + 3.3V 电平）
#include "driver/uart.h"
#include "string.h"
static void r05_ble_at(void) {
    const char *init_cmd = "AT+BLEINIT\r\n";
    const char *adv_cmd = "AT+BLEADVSTART\r\n";
    uart_write_bytes(UART_NUM_1, init_cmd, strlen(init_cmd));
    // 等待 OK 后发广播命令；STATE/EN 用 GPIO，解析事件后重播 ESP32-P4（ESP32-P4-Function-EV-Board） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频）
    uart_write_bytes(UART_NUM_1, adv_cmd, strlen(adv_cmd));
}
```

## 使用与核验建议

阅读本篇后可按 ESP32-P4-Function-EV-Board 的「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」排查清单比对 USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） 与 AT+BLEADVSTOP，以免把其他系列或旧版 SDK 的射频/协议设定套用到本篇对象。 迁移到同系列相邻型号或其他平台前，先比对 ESP32-C2/C5/C61/H2/P4 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-009-esp32-others-peripheral-ble）。

## 易错点与边界条件

- 模组供电不足导致反复重启（3.3V 峰值电流）（本表 R05-009-esp32-others-peripheral-ble 观察项）。
- TX/RX 接反或未共地导致 AT 无响应（本表 R05-009-esp32-others-peripheral-ble 观察项）。
- 配对失败（模组 IO 能力与手机端不匹配）（本篇 R05-009-esp32-others-peripheral-ble 观察项）。
- 电气与射频边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」结果，超出本表手册范围的操作不得作为量产根据。（本表 R05-009-esp32-others-peripheral-ble）
- 版本边界：R05-009-esp32-others-peripheral-ble 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C2/C5/C61/H2/P4 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-009-esp32-others-peripheral-ble 迁移前先核对「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） 与 AT+BLEADVSTOP），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-009）

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」在 USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并查验 `SPI_CMD_REG` 的读回值。
- 任务 B：以 AT+BLEADVSTOP 作交叉查验，对照 `SPI_USER_REG` 与 `UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表）` 查验电平、天线/射频与协议状态标志，记录 R05-009 实测数据与日志。
- 任务 C：构造「广播停止（未设置广播数据或连接后未重新开启）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32h2 read_mac` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-P4-Function-EV-Board｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-009｜本篇 R05-009-esp32-others-peripheral-ble｜核验人/日期：______。

```bash
# R05-009 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-P4-Function-EV-Board
# 主题: 外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） | 域: BLE/蓝牙低功耗 | 焦点: USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留）
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
idf.py set-target esp32c2
echo 'verify R05-009 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留）；strapping/BOOT 与 LP GPIO（按具体型号 DS 表） | DMA_IN_CONF_REG / SPI Flash 占用引脚（按模组规格书，禁止普通 IO） 的复用、电平与天线净空核对 | R05-009-P766 |
| 寄存器/接口与配置值（示例） | UART_CONF0_REG / UART_CLKDIV_REG | 示例位域/配置值 0x5F；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R05-009-R099 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 37 ms；超时示例 1080 ms；速率档位示例 200 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-009-T944 |
| 保护/恢复与错误项 | 错误示例：TX/RX 接反或未共地导致 AT 无响应；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-009-E667 |
| 复核命令与证据 | `idf.py --version` | ESP32-P4-Function-EV-Board；保留日志/抓包/波形/寄存器读回与版本 | R05-009-C600 |

- 本页核对顺序：USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） → UART_CONF0_REG → TX/RX 接反或未共地导致 AT 无响应 → `idf.py --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-009-esp32-others-peripheral-ble-4466；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SPI Flash 占用引脚（按模组规格书，禁止普通 IO）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） | UART_STATUS_REG | AT+BLEADVSTOP | 模组 BUSY（上一条 AT 未完成或未等待 OK） | `idf.py --version` | R05-009-esp32-others-peripheral-ble-S1-2033 |
| 快照 2（BLE/蓝牙低功耗） | UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） | SPI_CMD_REG | AT+BLEGATTSSRVCRE | 广播停止（未设置广播数据或连接后未重新开启） | `idf.py set-target esp32c2` | R05-009-esp32-others-peripheral-ble-S2-5795 |
| 快照 3（BLE/蓝牙低功耗） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） | SPI_USER_REG | AT+BLEGATTSNTFY | 串口 RX 缓冲溢出（未解析 > 提示与事件） | `idf.py set-target esp32c5` | R05-009-esp32-others-peripheral-ble-S3-4886 |
| 快照 4（BLE/蓝牙低功耗） | I2C SDA/SCL（4.7k 上拉，按板级分配） | DMA_IN_CONF_REG | uart_config() | 模组供电不足导致反复重启（3.3V 峰值电流） | `idf.py set-target esp32h2` | R05-009-esp32-others-peripheral-ble-S4-8955 |
| 快照 5（BLE/蓝牙低功耗） | USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） | DMA_OUT_CONF_REG | uart_write_bytes() | TX/RX 接反或未共地导致 AT 无响应 | `idf.py set-target esp32p4` | R05-009-esp32-others-peripheral-ble-S5-3822 |
| 快照 6（BLE/蓝牙低功耗） | SPI Flash 占用引脚（按模组规格书，禁止普通 IO） | BLE AT 模组 UART TX/RX/GND 与 EN/STATE 接线点 | uart_read_bytes() | 配对失败（模组 IO 能力与手机端不匹配） | `idf.py build` | R05-009-esp32-others-peripheral-ble-S6-8932 |
| 快照 7（BLE/蓝牙低功耗） | strapping/BOOT 与 LP GPIO（按具体型号 DS 表） | UART_CONF0_REG | gpio_config() | 与 Wi-Fi 模组同频干扰（2.4 GHz 共存） | `idf.py -p /dev/ttyACM0 flash monitor` | R05-009-esp32-others-peripheral-ble-S7-3449 |
| 快照 8（BLE/蓝牙低功耗） | 3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地） | UART_CONF1_REG | gpio_get_level() | BLE 模组返回 ERROR（AT 固件命令集/波特率不匹配） | `esptool.py --chip esp32c5 chip_id` | R05-009-esp32-others-peripheral-ble-S8-5585 |
| 快照 9（BLE/蓝牙低功耗） | ESP32-P4（ESP32-P4-Function-EV-Board） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） | UART_CLKDIV_REG | AT+BLEINIT | 模组 BUSY（上一条 AT 未完成或未等待 OK） | `esptool.py --chip esp32h2 read_mac` | R05-009-esp32-others-peripheral-ble-S9-6687 |
| 快照 10（BLE/蓝牙低功耗） | UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） | UART_STATUS_REG | AT+BLEADVSTART | 广播停止（未设置广播数据或连接后未重新开启） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-009-esp32-others-peripheral-ble-S10-3170 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=82ms MTU=185 CONN=337ms UUID=0xE64D` | BLE 广播/连接/MTU 记录模板 | R05-009-V159 |
| V2 | `ADV=182ms MTU=260 CONN=320ms UUID=0x1D44` | BLE 广播/连接/MTU 记录模板 | R05-009-V181 |
| V3 | `ADV=197ms MTU=163 CONN=213ms UUID=0xE34A` | BLE 广播/连接/MTU 记录模板 | R05-009-V660 |
| V4 | `ADV=100ms MTU=136 CONN=356ms UUID=0x3B0D` | BLE 广播/连接/MTU 记录模板 | R05-009-V147 |
| V5 | `ADV=73ms MTU=39 CONN=356ms UUID=0x83AE` | BLE 广播/连接/MTU 记录模板 | R05-009-V395 |
| V6 | `ADV=96ms MTU=39 CONN=389ms UUID=0xD5E0` | BLE 广播/连接/MTU 记录模板 | R05-009-V148 |
| V7 | `ADV=96ms MTU=232 CONN=303ms UUID=0xB7C8` | BLE 广播/连接/MTU 记录模板 | R05-009-V337 |
| V8 | `ADV=169ms MTU=66 CONN=171ms UUID=0x4F8E` | BLE 广播/连接/MTU 记录模板 | R05-009-V915 |
| V9 | `ADV=183ms MTU=254 CONN=141ms UUID=0x1E59` | BLE 广播/连接/MTU 记录模板 | R05-009-V845 |
| V10 | `ADV=131ms MTU=224 CONN=277ms UUID=0x640D` | BLE 广播/连接/MTU 记录模板 | R05-009-V572 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R05-009-esp32-others-peripheral-ble）：适用 ESP32-P4-Function-EV-Board，主题「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-010（同系列同表型）](./r05-esp32-others-periph-010.md)
- [上一轮同类速查表 R04](./r04-esp32-others-periph-009.md)
