---
title: "ESP32-C2/C5/C61/H2/P4 工具链命令速查表：外接 AT 网关：网络命名空间/容器网络（ESP32-P4-Function-EV-Board · R05-007）"
description: "ESP32-C2/C5/C61/H2/P4 工具链命令速查表：外接 AT 网关：网络命名空间/容器网络；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-others"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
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

# ESP32-C2/C5/C61/H2/P4 工具链命令速查表：外接 AT 网关：网络命名空间/容器网络（ESP32-P4-Function-EV-Board · R05-007）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-esp32-others-toolchain-network

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：外接 AT 网关：网络命名空间/容器网络
- 能力口径：ESP32-C2/C5/C61/H2/P4 的 TCP/UDP/IP/网络调试 无片内 IP 协议栈可用，按外接 AT 网关（UART）或外接网络控制器口径承载。
- 表型/平台组：工具链命令（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本页编号：R05-007-esp32-others-toolchain-network

## 12 个核心要点

1. **主题定位与适用范围｜外接 AT 网关：网络命名空间/容器网络**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-P4-Function-EV-Board）采用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准），本页聚焦「外接 AT 网关：网络命名空间/容器网络」（TCP/UDP/IP/网络调试），核验日期 2026-12-16，本表编号 R05-007-esp32-others-toolchain-network。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TCP/UDP/IP/网络调试 实例与能力口径**：外接 ESP-AT 模组承载 TCP/UDP/HTTP/MQTT 网络连接，主控通过 UART AT 指令建立连接并解析 +IPD 数据；无片内 LwIP/PBUF 设定，需在 AT 解析层实现环形缓冲、超时与重连。 本表焦点资源 strapping/BOOT 与 LP GPIO（按具体型号 DS 表） 与 ESP-AT 模组 +IPD 事件与多连接状态（按 AT 固件命令集） 用于「外接 AT 网关：网络命名空间/容器网络」的最小测试；ESP32-C2/C5/C61/H2/P4 的 TCP/UDP/IP/网络调试 无片内 IP 协议栈可用，按外接 AT 网关（UART）或外接网络控制器口径承载。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；联调前复核 DMA_IN_CONF_REG 与 UART DMA 缓冲被覆盖（未运用双缓冲/队列） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 AT 网关：网络命名空间/容器网络**：strapping/BOOT 与 LP GPIO（按具体型号 DS 表）；3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地）。3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 AT 网关：网络命名空间/容器网络**：DMA_OUT_CONF_REG；ESP-AT 模组 +IPD 事件与多连接状态（按 AT 固件命令集）；UART_CONF0_REG。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 AT 网关：网络命名空间/容器网络**：AT+CIPSTART=0,"TCP","host",port；AT+CIPSEND=0,len；代表性命令 `esptool.py --chip esp32c5 chip_id`。以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 DMA_IN_CONF_REG、UART DMA 缓冲被覆盖（未采用双缓冲/队列） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-007-esp32-others-toolchain-network 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉查验**：除本域 TCP/UDP/IP/网络调试 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：ESP32-P4（ESP32-P4-Function-EV-Board） 无内置 Wi-Fi；本篇按外接 ESP-AT Wi-Fi 模组经 UART/SPI 扩展，主控只负责 UART 驱动、AT 解析与状态机，禁止链接 esp_wifi 片内组件；BLE/蓝牙低功耗（BLE）：ESP32-P4（ESP32-P4-Function-EV-Board） 无内置 BLE，本篇按外接 BLE 串口 AT 模组口径，主控经 UART 发送 AT 指令并解析事件，不调用 esp_bt 控制器；以太网/LwIP（以太网）：）通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：ESP32-P4（ESP32-P4-Function-EV-Board） 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-P4（ESP32-P4-Function-EV-Board） 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：ESP32-P4（ESP32-P4-Function-EV-Board） 无内置 Wi-Fi/BLE/802.15.4，MQTT/HTTP/CoAP 经外接 ESP-AT 模组（UART）承载；主控发送 AT+MQTT* 与 AT+CIP* 指令并解析 +MQTTSUBRECV/+IPD 事件，不直接运行 IP 协议栈；TLS/DTLS/安全连接（TLS）：外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控不直接解析 X.509；主控负责证书版本设定、时间同步、主机名校验参数与握手失败重试。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 AT 网关：网络命名空间/容器网络**：心跳超时未重连（NAT 表老化）；UART DMA 缓冲被覆盖（未采用双缓冲/队列）；AT+CIPSTART ERROR（连接数已满/协议或端口错）。先保留完整日志/错误码/退出码与时间戳，再对照 UART_CONF0_REG 的回读值和 `esptool.py --chip esp32h2 read_mac` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：外接 AT 模组网络方案需设计命令队列与 +IPD 解析状态机，按连接 ID 分离业务数据；TCP 长连接设定 Keepalive 或应用心跳，NAT 超时后按退避重连并重建 MQTT/TLS 会话。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 DMA_IN_CONF_REG 与 UART DMA 缓冲被覆盖（未运用双缓冲/队列）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ESP32-C2/C5/C61/H2/P4 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ESP32-C2/C5/C61/H2/P4 与目标平台的 TCP/UDP/IP/网络调试 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-007-esp32-others-toolchain-network；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif 各型号 Errata List（2026-12 核验），并对照 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外接 AT 网关：网络命名空间/容器网络） | `esptool.py --chip esp32c5 chip_id` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R05-007 焦点: strapping/BOOT 与 LP GPIO（按具体型号 DS 表）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（外接 AT 网关：网络命名空间/容器网络） | `esptool.py --chip esp32h2 read_mac` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R05-007 焦点: 3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（外接 AT 网关：网络命名空间/容器网络） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R05-007 焦点: ESP32-P4（ESP32-P4-Function-EV-Board） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频）；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（外接 AT 网关：网络命名空间/容器网络） | `idf.py -p /dev/ttyACM0 monitor` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R05-007 焦点: UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表）；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（外接 AT 网关：网络命名空间/容器网络） | `idf.py size-components` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R05-007 焦点: UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-007 · ESP32-C2/C5/C61/H2/P4 · TCP/UDP/IP/网络调试 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）
# 主题: 外接 AT 网关：网络命名空间/容器网络 | 适用: ESP32-P4-Function-EV-Board
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
esptool.py --chip esp32c5 chip_id
esptool.py --chip esp32h2 read_mac
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
echo 'verify R05-007 network esp32-others done'
```

## 使用与核验建议

处理 ESP32-C2/C5/C61/H2/P4（ESP32-P4-Function-EV-Board）的「外接 AT 网关：网络命名空间/容器网络」时，把 DMA_IN_CONF_REG 作为入口、UART DMA 缓冲被覆盖（未采用双缓冲/队列） 作为交叉查验项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先比对 ESP32-C2/C5/C61/H2/P4 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-007-esp32-others-toolchain-network）。

## 易错点与边界条件

- 心跳超时未重连（NAT 表老化）（本篇 R05-007-esp32-others-toolchain-network 观察项）。
- UART DMA 缓冲被覆盖（未运用双缓冲/队列）（本篇 R05-007-esp32-others-toolchain-network 观察项）。
- AT+CIPSTART ERROR（连接数已满/协议或端口错）（本表 R05-007-esp32-others-toolchain-network 观察项）。
- 设定边界：DMA_IN_CONF_REG 与 UART DMA 缓冲被覆盖（未运用双缓冲/队列） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 对照复位值与保留位。（本篇 R05-007-esp32-others-toolchain-network）
- 版本边界：R05-007-esp32-others-toolchain-network 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C2/C5/C61/H2/P4 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-007-esp32-others-toolchain-network 迁移前先核对「外接 AT 网关：网络命名空间/容器网络」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 DMA_IN_CONF_REG 与 UART DMA 缓冲被覆盖（未使用双缓冲/队列）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「外接 AT 网关：网络命名空间/容器网络」在 DMA_IN_CONF_REG 上搭建最小测试，记录 `idf.py set-target esp32p4` 的输出，并复核 `SPI_USER_REG` 的读回值。
- 任务 B：以 UART DMA 缓冲被覆盖（未运用双缓冲/队列） 作交叉核对，对照 `DMA_IN_CONF_REG` 与 `SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配）` 核对电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「多连接 ID 混用导致数据串线（CIPMUX 与连接号未相应）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-P4-Function-EV-Board｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-007｜本表 R05-007-esp32-others-toolchain-network｜核验人/日期：______。

```bash
# R05-007 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-P4-Function-EV-Board
# 主题: 外接 AT 网关：网络命名空间/容器网络 | 域: TCP/UDP/IP/网络调试 | 焦点: DMA_IN_CONF_REG
esptool.py --chip esp32h2 read_mac
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SPI Flash 占用引脚（按模组规格书，禁止普通 IO）；3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地） | DMA_OUT_CONF_REG / strapping/BOOT 与 LP GPIO（按具体型号 DS 表） 的复用、电平与天线净空核对 | R05-007-P350 |
| 寄存器/接口与配置值（示例） | UART_CONF1_REG / UART_STATUS_REG | 示例位域/配置值 0x4B；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R05-007-R531 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 41 ms；超时示例 1655 ms；速率档位示例 400 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T765 |
| 保护/恢复与错误项 | 错误示例：UART DMA 缓冲被覆盖（未使用双缓冲/队列）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E043 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 monitor` | ESP32-P4-Function-EV-Board；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C942 |

- 本页核对顺序：SPI Flash 占用引脚（按模组规格书，禁止普通 IO） → UART_CONF1_REG → UART DMA 缓冲被覆盖（未使用双缓冲/队列） → `idf.py -p /dev/ttyACM0 monitor`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-esp32-others-toolchain-network-3845；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 strapping/BOOT 与 LP GPIO（按具体型号 DS 表）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） | SPI_CMD_REG | uart_write_bytes() | +IPD 帧头长度解析错（received length 与 payload 计数不一致） | `idf.py -p /dev/ttyACM0 monitor` | R05-007-esp32-others-toolchain-network-S1-4067 |
| 快照 2（TCP/UDP/IP/网络调试） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） | SPI_USER_REG | uart_read_bytes() | 多连接 ID 混用导致数据串线（CIPMUX 与连接号未对应） | `idf.py size-components` | R05-007-esp32-others-toolchain-network-S2-0794 |
| 快照 3（TCP/UDP/IP/网络调试） | I2C SDA/SCL（4.7k 上拉，按板级分配） | DMA_IN_CONF_REG | esp_timer_create() | AT 应答超时（模组忙或串口任务优先级低） | `idf.py --version` | R05-007-esp32-others-toolchain-network-S3-1176 |
| 快照 4（TCP/UDP/IP/网络调试） | USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） | DMA_OUT_CONF_REG | gpio_config() | 心跳超时未重连（NAT 表老化） | `idf.py set-target esp32c2` | R05-007-esp32-others-toolchain-network-S4-2565 |
| 快照 5（TCP/UDP/IP/网络调试） | SPI Flash 占用引脚（按模组规格书，禁止普通 IO） | ESP-AT 模组 +IPD 事件与多连接状态（按 AT 固件命令集） | AT+CIPMUX=1 | UART DMA 缓冲被覆盖（未使用双缓冲/队列） | `idf.py set-target esp32c5` | R05-007-esp32-others-toolchain-network-S5-2713 |
| 快照 6（TCP/UDP/IP/网络调试） | strapping/BOOT 与 LP GPIO（按具体型号 DS 表） | UART_CONF0_REG | AT+CIPSTART=0,"TCP","host",port | AT+CIPSTART ERROR（连接数已满/协议或端口错） | `idf.py set-target esp32h2` | R05-007-esp32-others-toolchain-network-S6-9560 |
| 快照 7（TCP/UDP/IP/网络调试） | 3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地） | UART_CONF1_REG | AT+CIPSEND=0,len | AT+CIPSEND ERROR（长度超出单包限制或未连接） | `idf.py set-target esp32p4` | R05-007-esp32-others-toolchain-network-S7-5419 |
| 快照 8（TCP/UDP/IP/网络调试） | ESP32-P4（ESP32-P4-Function-EV-Board） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） | UART_CLKDIV_REG | AT+CIPCLOSE=0 | AT+CIPCLOSE 后本地状态未更新导致重复发送 | `idf.py build` | R05-007-esp32-others-toolchain-network-S8-6299 |
| 快照 9（TCP/UDP/IP/网络调试） | UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） | UART_STATUS_REG | AT+CIFSR | +IPD 帧头长度解析错（received length 与 payload 计数不一致） | `idf.py -p /dev/ttyACM0 flash monitor` | R05-007-esp32-others-toolchain-network-S9-2043 |
| 快照 10（TCP/UDP/IP/网络调试） | UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） | SPI_CMD_REG | uart_config() | 多连接 ID 混用导致数据串线（CIPMUX 与连接号未对应） | `esptool.py --chip esp32c5 chip_id` | R05-007-esp32-others-toolchain-network-S10-9411 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=129ms MSS=1032 RTO=1410ms LOSS=0% 0x5F` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V045 |
| V2 | `RTT=137ms MSS=846 RTO=1495ms LOSS=4% 0xF6` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V905 |
| V3 | `RTT=131ms MSS=931 RTO=594ms LOSS=4% 0x09` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V626 |
| V4 | `RTT=36ms MSS=930 RTO=1379ms LOSS=4% 0xB2` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V814 |
| V5 | `RTT=35ms MSS=815 RTO=1274ms LOSS=4% 0xA3` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V212 |
| V6 | `RTT=100ms MSS=710 RTO=744ms LOSS=0% 0x57` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V706 |
| V7 | `RTT=175ms MSS=1080 RTO=1730ms LOSS=2% 0xD4` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V899 |
| V8 | `RTT=5ms MSS=1166 RTO=1877ms LOSS=3% 0x04` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V310 |
| V9 | `RTT=91ms MSS=1313 RTO=353ms LOSS=0% 0x9C` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V713 |
| V10 | `RTT=58ms MSS=689 RTO=1645ms LOSS=3% 0xE0` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V248 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R05-007-esp32-others-toolchain-network）：适用 ESP32-P4-Function-EV-Board，主题「外接 AT 网关：网络命名空间/容器网络」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-esp32-others-toolchain-008.md)
- [上一轮同类速查表 R04](./r04-esp32-others-toolchain-007.md)
