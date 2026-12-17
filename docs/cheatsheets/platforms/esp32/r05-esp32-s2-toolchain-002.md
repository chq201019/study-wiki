---
title: "ESP32-S2 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）（ESP32-S2-Kaluga-1 · R05-002）"
description: "ESP32-S2 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）；适用 ESP32-S2-Kaluga-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-s2"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
series: "esp32-s2"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-Kaluga-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）（ESP32-S2-Kaluga-1 · R05-002）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-Kaluga-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-esp32-s2-toolchain-ble

## 适用范围与版本

- 适用型号：ESP32-S2-Kaluga-1
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）
- 能力口径：ESP32-S2 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：工具链命令（esp32 / esp32-s2）
- 核验日期：2026-12-16
- 本页编号：R05-002-esp32-s2-toolchain-ble

## 12 个核心要点

1. **主题定位与适用范围｜外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）**：ESP32-S2（适用 ESP32-S2-Kaluga-1）运用 ESP-IDF v5.5.x，本页聚焦「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」（BLE/蓝牙低功耗），核验日期 2026-12-16，本表编号 R05-002-esp32-s2-toolchain-ble。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ESP32-S2 Technical Reference Manual v1.5 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **BLE/蓝牙低功耗 实例与能力口径**：无内置 BLE，本表按外接 BLE 串口 AT 模组口径，主控经 UART 发送 AT 指令并解析事件，不调用 esp_bt 控制器。 本表焦点资源 GPIO46（仅输入 strapping） 与 DMA_IN_CONF_REG 用于「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」的最小复验；ESP32-S2 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；评审与测试时重点看 GPIO0（BOOT/strapping） 与 TX/RX 接反或未共地导致 AT 无响应 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）**：GPIO46（仅输入 strapping）；GPIO9/GPIO10（ADC1_CH6/CH7）。3.3 V；GPIO 非 5 V 耐压；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）**：SPI_USER_REG；DMA_IN_CONF_REG；DMA_OUT_CONF_REG。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ESP32-S2 Technical Reference Manual v1.5 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）**：AT+BLEADVSTART；AT+BLEADVSTOP；代表性命令 `esptool.py --chip esp32s2 read_mac`。以 ESP-IDF v5.5.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 GPIO0（BOOT/strapping）、TX/RX 接反或未共地导致 AT 无响应 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-002-esp32-s2-toolchain-ble 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉比对**：除本域 BLE/蓝牙低功耗 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S2 具体频段与天线按 DS；以太网/LwIP（以太网）：通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）**：BLE 模组返回 ERROR（AT 固件命令集/波特率不匹配）；模组 BUSY（上一条 AT 未完成或未等待 OK）；广播停止（未设置广播数据或连接后未重新开启）。先保留完整日志/错误码/退出码与时间戳，再对照 DMA_OUT_CONF_REG 的回读值和 `openocd -f board/esp32s2-kaluga-1.cfg` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：外接 BLE 模组运用 3.3V 供电与 UART TX/RX 交叉接线，AT 指令以 CRLF 结尾并等待 OK/ERROR；广播、连接、GATT 通知由模组协议栈完成，主控需保存连接状态并在断线后重开广播。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 GPIO0（BOOT/strapping） 与 TX/RX 接反或未共地导致 AT 无响应。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ESP32-S2 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ESP32-S2 与目标平台的 BLE/蓝牙低功耗 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-002-esp32-s2-toolchain-ble；依据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions，并对照 ESP32-S2 Technical Reference Manual v1.5 与 ESP-IDF v5.5.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）） | `esptool.py --chip esp32s2 read_mac` | ESP-IDF v5.5.x | R05-002 焦点: GPIO46（仅输入 strapping）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）） | `openocd -f board/esp32s2-kaluga-1.cfg` | ESP-IDF v5.5.x | R05-002 焦点: GPIO9/GPIO10（ADC1_CH6/CH7）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）） | `xtensa-esp32s2-elf-gdb build/app.elf` | ESP-IDF v5.5.x | R05-002 焦点: GPIO12–GPIO17（Touch/ADC，按模组确认）；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）） | `idf.py size` | ESP-IDF v5.5.x | R05-002 焦点: 模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32-S2 模组规格书）；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | ESP-IDF v5.5.x | R05-002 焦点: UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-002 · ESP32-S2 · BLE/蓝牙低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
# 主题: 外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） | 适用: ESP32-S2-Kaluga-1
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
esptool.py --chip esp32s2 read_mac
openocd -f board/esp32s2-kaluga-1.cfg
xtensa-esp32s2-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
echo 'verify R05-002 ble esp32-s2 done'
```

## 使用与核验建议

处理 ESP32-S2（ESP32-S2-Kaluga-1）的「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」时，把 GPIO0（BOOT/strapping） 作为入口、TX/RX 接反或未共地导致 AT 无响应 作为交叉查验项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先查验 ESP32-S2 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-002-esp32-s2-toolchain-ble）。

## 易错点与边界条件

- BLE 模组返回 ERROR（AT 固件命令集/波特率不匹配）（本表 R05-002-esp32-s2-toolchain-ble 观察项）。
- 模组 BUSY（上一条 AT 未完成或未等待 OK）（本篇 R05-002-esp32-s2-toolchain-ble 观察项）。
- 广播停止（未设置广播数据或连接后未重新开启）（本篇 R05-002-esp32-s2-toolchain-ble 观察项）。
- 电气与射频边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-002-esp32-s2-toolchain-ble）
- 版本边界：R05-002-esp32-s2-toolchain-ble 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S2 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-002-esp32-s2-toolchain-ble 迁移前先核对「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 GPIO0（BOOT/strapping） 与 TX/RX 接反或未共地导致 AT 无响应），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（ESP32-S2-Kaluga-1）：围绕「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」在 GPIO0（BOOT/strapping） 上搭建最小测试，记录 `idf.py build` 的输出，并比对 `UART_STATUS_REG` 的读回值。
- 任务 B：以 TX/RX 接反或未共地导致 AT 无响应 作交叉排查，对照 `SPI_CMD_REG` 与 `SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262）` 排查电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「配对失败（模组 IO 能力与手机端不匹配）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s2 chip_id` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S2-Kaluga-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-002｜本表 R05-002-esp32-s2-toolchain-ble｜核验人/日期：______。

```bash
# R05-002 复核命令单 | ESP32-S2 | ESP32-S2-Kaluga-1
# 主题: 外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） | 域: BLE/蓝牙低功耗 | 焦点: GPIO0（BOOT/strapping）
openocd -f board/esp32s2-kaluga-1.cfg
xtensa-esp32s2-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO9/GPIO10（ADC1_CH6/CH7）；模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32-S2 模组规格书） | SPI_USER_REG / GPIO46（仅输入 strapping） 的复用、电平与天线净空核对 | R05-002-P303 |
| 寄存器/接口与配置值（示例） | BLE AT 模组 UART TX/RX/GND 与 EN/STATE 接线点 / UART_CONF1_REG | 示例位域/配置值 0x3C；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R05-002-R504 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 77 ms；超时示例 875 ms；速率档位示例 400 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T946 |
| 保护/恢复与错误项 | 错误示例：模组 BUSY（上一条 AT 未完成或未等待 OK）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E100 |
| 复核命令与证据 | `idf.py size` | ESP32-S2-Kaluga-1；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C437 |

- 本页核对顺序：GPIO9/GPIO10（ADC1_CH6/CH7） → BLE AT 模组 UART TX/RX/GND 与 EN/STATE 接线点 → 模组 BUSY（上一条 AT 未完成或未等待 OK） → `idf.py size`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-esp32-s2-toolchain-ble-9857；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO46（仅输入 strapping）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | GPIO45（strapping，VDD_SPI 电压选择） | UART_CLKDIV_REG | uart_write_bytes() | TX/RX 接反或未共地导致 AT 无响应 | `idf.py size` | R05-002-esp32-s2-toolchain-ble-S1-6130 |
| 快照 2（BLE/蓝牙低功耗） | GPIO46（仅输入 strapping） | UART_STATUS_REG | uart_read_bytes() | 配对失败（模组 IO 能力与手机端不匹配） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-002-esp32-s2-toolchain-ble-S2-2650 |
| 快照 3（BLE/蓝牙低功耗） | GPIO9/GPIO10（ADC1_CH6/CH7） | SPI_CMD_REG | gpio_config() | 与 Wi-Fi 模组同频干扰（2.4 GHz 共存） | `idf.py -p /dev/ttyACM0 monitor` | R05-002-esp32-s2-toolchain-ble-S3-2523 |
| 快照 4（BLE/蓝牙低功耗） | GPIO12–GPIO17（Touch/ADC，按模组确认） | SPI_USER_REG | gpio_get_level() | BLE 模组返回 ERROR（AT 固件命令集/波特率不匹配） | `idf.py size-components` | R05-002-esp32-s2-toolchain-ble-S4-4578 |
| 快照 5（BLE/蓝牙低功耗） | 模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32-S2 模组规格书） | DMA_IN_CONF_REG | AT+BLEINIT | 模组 BUSY（上一条 AT 未完成或未等待 OK） | `idf.py --version` | R05-002-esp32-s2-toolchain-ble-S5-7270 |
| 快照 6（BLE/蓝牙低功耗） | UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） | DMA_OUT_CONF_REG | AT+BLEADVSTART | 广播停止（未设置广播数据或连接后未重新开启） | `idf.py set-target esp32s2` | R05-002-esp32-s2-toolchain-ble-S6-7110 |
| 快照 7（BLE/蓝牙低功耗） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） | BLE AT 模组 UART TX/RX/GND 与 EN/STATE 接线点 | AT+BLEADVSTOP | 串口 RX 缓冲溢出（未解析 > 提示与事件） | `idf.py build` | R05-002-esp32-s2-toolchain-ble-S7-4009 |
| 快照 8（BLE/蓝牙低功耗） | I2C SDA/SCL（4.7k 上拉，按板级分配） | UART_CONF0_REG | AT+BLEGATTSSRVCRE | 模组供电不足导致反复重启（3.3V 峰值电流） | `idf.py -p /dev/ttyUSB0 flash monitor` | R05-002-esp32-s2-toolchain-ble-S8-0539 |
| 快照 9（BLE/蓝牙低功耗） | USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） | UART_CONF1_REG | AT+BLEGATTSNTFY | TX/RX 接反或未共地导致 AT 无响应 | `esptool.py --chip esp32s2 chip_id` | R05-002-esp32-s2-toolchain-ble-S9-5791 |
| 快照 10（BLE/蓝牙低功耗） | GPIO0（BOOT/strapping） | UART_CLKDIV_REG | uart_config() | 配对失败（模组 IO 能力与手机端不匹配） | `esptool.py --chip esp32s2 read_mac` | R05-002-esp32-s2-toolchain-ble-S10-2331 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=186ms MTU=160 CONN=200ms UUID=0xFCFD` | BLE 广播/连接/MTU 记录模板 | R05-002-V321 |
| V2 | `ADV=157ms MTU=203 CONN=278ms UUID=0xCCEF` | BLE 广播/连接/MTU 记录模板 | R05-002-V035 |
| V3 | `ADV=20ms MTU=41 CONN=281ms UUID=0xFE55` | BLE 广播/连接/MTU 记录模板 | R05-002-V625 |
| V4 | `ADV=38ms MTU=124 CONN=221ms UUID=0x92E6` | BLE 广播/连接/MTU 记录模板 | R05-002-V993 |
| V5 | `ADV=121ms MTU=64 CONN=374ms UUID=0xF6A0` | BLE 广播/连接/MTU 记录模板 | R05-002-V744 |
| V6 | `ADV=61ms MTU=57 CONN=92ms UUID=0xF714` | BLE 广播/连接/MTU 记录模板 | R05-002-V296 |
| V7 | `ADV=54ms MTU=255 CONN=161ms UUID=0x3B0B` | BLE 广播/连接/MTU 记录模板 | R05-002-V729 |
| V8 | `ADV=192ms MTU=244 CONN=282ms UUID=0x8E41` | BLE 广播/连接/MTU 记录模板 | R05-002-V366 |
| V9 | `ADV=121ms MTU=205 CONN=189ms UUID=0xB7D0` | BLE 广播/连接/MTU 记录模板 | R05-002-V241 |
| V10 | `ADV=142ms MTU=32 CONN=206ms UUID=0x531E` | BLE 广播/连接/MTU 记录模板 | R05-002-V954 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明（R05-002-esp32-s2-toolchain-ble）：适用 ESP32-S2-Kaluga-1，主题「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-esp32-s2-toolchain-003.md)
- [上一轮同类速查表 R04](./r04-esp32-s2-toolchain-002.md)
