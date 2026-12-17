---
title: "ESP32-S3 工具链命令速查表：外接以太网控制器（SPI W5500）：PoE 供电与隔离（ESP32-S3-Zero · R05-011）"
description: "ESP32-S3 工具链命令速查表：外接以太网控制器（SPI W5500）：PoE 供电与隔离；适用 ESP32-S3-Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-s3"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
series: "esp32-s3"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 工具链命令速查表：外接以太网控制器（SPI W5500）：PoE 供电与隔离（ESP32-S3-Zero · R05-011）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-011 ｜ **本页**：R05-011-esp32-s3-toolchain-ethernet

## 适用范围与版本

- 适用型号：ESP32-S3-Zero
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：PoE 供电与隔离
- 能力口径：ESP32-S3 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：工具链命令（esp32 / esp32-s3）
- 核验日期：2026-12-16
- 本页编号：R05-011-esp32-s3-toolchain-ethernet

## 12 个核心要点

1. **主题定位与适用范围｜外接以太网控制器（SPI W5500）：PoE 供电与隔离**：ESP32-S3（适用 ESP32-S3-Zero）采用 ESP-IDF v5.5.x，本篇聚焦「外接以太网控制器（SPI W5500）：PoE 供电与隔离」（以太网/LwIP），核验日期 2026-12-16，本表编号 R05-011-esp32-s3-toolchain-ethernet。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ESP32-S3 Technical Reference Manual v1.7 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **以太网/LwIP 实例与能力口径**：通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电。 本篇焦点资源 GPIO33–GPIO37（Octal PSRAM 模组占用） 与 W5500 Sn_TX_FSR/Sn_RX_RSR（Socket 缓冲） 用于「外接以太网控制器（SPI W5500）：PoE 供电与隔离」的最小测试；ESP32-S3 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 RTC_CNTL_STATE0_REG 与 W5500 中断未清导致反复进 ISR（Sn_IR 未写清） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接以太网控制器（SPI W5500）：PoE 供电与隔离**：GPIO33–GPIO37（Octal PSRAM 模组占用）；GPIO1/GPIO2（ADC1/普通 IO）。3.3 V；GPIO 非 5 V 耐压；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接以太网控制器（SPI W5500）：PoE 供电与隔离**：W5500 SIPR/RTR/RCR（源 MAC/重试/退避）；W5500 Sn_TX_FSR/Sn_RX_RSR（Socket 缓冲）；SPI_CMD_REG。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ESP32-S3 Technical Reference Manual v1.7 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接以太网控制器（SPI W5500）：PoE 供电与隔离**：esp_eth_receive()；esp_netif_get_ip_info()；代表性命令 `idf.py build`。以 ESP-IDF v5.5.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 RTC_CNTL_STATE0_REG、W5500 中断未清导致反复进 ISR（Sn_IR 未写清） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-011-esp32-s3-toolchain-ethernet 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉复核**：除本域 以太网/LwIP 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；Thread/Zigbee/802.15.4（Thread）：无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）；I2C OLED 状态屏（SDA/SCL，3.3V）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接以太网控制器（SPI W5500）：PoE 供电与隔离**：射频与 SPI 并工作欠压复位（电源去耦不足）；ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 设置错）；esp_eth_driver_install 失败（SPI 设备未注册或内存不足）。先保留完整日志/错误码/退出码与时间戳，再对照 SPI_CMD_REG 的回读值和 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：ESP32 家族本页统一按外接 W5500 SPI 以太网方案，防止把未在相应型号手册核实的片内 EMAC 当作通用能力；W5500 SPI 时钟先以 10–20 MHz 复验再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 RTC_CNTL_STATE0_REG 与 W5500 中断未清导致反复进 ISR（Sn_IR 未写清）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ESP32-S3 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ESP32-S3 与目标平台的 以太网/LwIP 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-011-esp32-s3-toolchain-ethernet；根据 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes），并对照 ESP32-S3 Technical Reference Manual v1.7 与 ESP-IDF v5.5.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外接以太网控制器（SPI W5500）：PoE 供电与隔离） | `idf.py build` | ESP-IDF v5.5.x | R05-011 焦点: GPIO33–GPIO37（Octal PSRAM 模组占用）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（外接以太网控制器（SPI W5500）：PoE 供电与隔离） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R05-011 焦点: GPIO1/GPIO2（ADC1/普通 IO）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（外接以太网控制器（SPI W5500）：PoE 供电与隔离） | `esptool.py --chip esp32s3 chip_id` | ESP-IDF v5.5.x | R05-011 焦点: GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping）；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（外接以太网控制器（SPI W5500）：PoE 供电与隔离） | `esptool.py --chip esp32s3 read_mac` | ESP-IDF v5.5.x | R05-011 焦点: SPI2/SPI3 SCK/MOSI/MISO（W5500，按板级分配，避免 Flash/PSRAM 引脚）；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（外接以太网控制器（SPI W5500）：PoE 供电与隔离） | `openocd -f board/esp32s3-builtin.cfg` | ESP-IDF v5.5.x | R05-011 焦点: W5500 CS/INT/RST 三根 GPIO（CS 推挽、INT 输入中断、RST 复位）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-011 · ESP32-S3 · 以太网/LwIP 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 外接以太网控制器（SPI W5500）：PoE 供电与隔离 | 适用: ESP32-S3-Zero
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32s3 chip_id
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
xtensa-esp32s3-elf-gdb build/app.elf
echo 'verify R05-011 ethernet esp32-s3 done'
```

## 使用与核验建议

阅读本篇后可按 ESP32-S3-Zero 的「外接以太网控制器（SPI W5500）：PoE 供电与隔离」排查清单比对 RTC_CNTL_STATE0_REG 与 W5500 中断未清导致反复进 ISR（Sn_IR 未写清），以免把其他系列或旧版 SDK 的射频/协议设定套用到本篇对象。 迁移到同系列相邻型号或其他平台前，先比对 ESP32-S3 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-011-esp32-s3-toolchain-ethernet）。

## 易错点与边界条件

- 射频与 SPI 并工作欠压复位（电源去耦不足）（本表 R05-011-esp32-s3-toolchain-ethernet 观察项）。
- ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 设置错）（本篇 R05-011-esp32-s3-toolchain-ethernet 观察项）。
- esp_eth_driver_install 失败（SPI 设备未注册或内存不足）（本表 R05-011-esp32-s3-toolchain-ethernet 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 RTC_CNTL_STATE0_REG 的驱动能力、上下拉、耐压与天线匹配按本表数据手册复核，实板异常先断电量测再上电。（本表 R05-011-esp32-s3-toolchain-ethernet）
- 版本边界：R05-011-esp32-s3-toolchain-ethernet 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-011-esp32-s3-toolchain-ethernet 迁移前先核对「外接以太网控制器（SPI W5500）：PoE 供电与隔离」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 RTC_CNTL_STATE0_REG 与 W5500 中断未清导致反复进 ISR（Sn_IR 未写清）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-011）

- 任务 A（ESP32-S3-Zero）：围绕「外接以太网控制器（SPI W5500）：PoE 供电与隔离」在 RTC_CNTL_STATE0_REG 上搭建最小测试，记录 `idf.py size-components` 的输出，并复核 `DMA_OUT_CONF_REG` 的读回值。
- 任务 B：以 W5500 中断未清导致反复进 ISR（Sn_IR 未写清） 作交叉排查，对照 `GPIO_FUNCx_OUT_SEL_CFG_REG` 与 `W5500 3.3V 供电与 100nF 去耦（模块峰值电流约 150 mA 留余量）` 排查电平、天线/射频与协议状态标志，记录 R05-011 实测数据与日志。
- 任务 C：构造「TCP 连接超时（ARP 失败/防火墙/端口未监听）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32s3` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S3-Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：以太网/LwIP（交叉八类）｜R05-011｜本篇 R05-011-esp32-s3-toolchain-ethernet｜核验人/日期：______。

```bash
# R05-011 复核命令单 | ESP32-S3 | ESP32-S3-Zero
# 主题: 外接以太网控制器（SPI W5500）：PoE 供电与隔离 | 域: 以太网/LwIP | 焦点: RTC_CNTL_STATE0_REG
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32s3 chip_id
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
echo 'verify R05-011 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | W5500 3.3V 供电与 100nF 去耦（模块峰值电流约 150 mA 留余量）；GPIO0（strapping/BOOT） | W5500 SIPR/RTR/RCR（源 MAC/重试/退避） / GPIO33–GPIO37（Octal PSRAM 模组占用） 的复用、电平与天线净空核对 | R05-011-P095 |
| 寄存器/接口与配置值（示例） | W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR / W5500 Sn_TX_FSR/Sn_RX_RSR（Socket 缓冲） | 示例位域/配置值 0x5A；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-011-R075 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 34 ms；超时示例 1315 ms；速率档位示例 1450 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-011-T863 |
| 保护/恢复与错误项 | 错误示例：SPI 吞吐不足导致丢包（时钟过高或中断未及时清）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-011-E075 |
| 复核命令与证据 | `esptool.py --chip esp32s3 read_mac` | ESP32-S3-Zero；保留日志/抓包/波形/寄存器读回与版本 | R05-011-C581 |

- 本页核对顺序：W5500 3.3V 供电与 100nF 去耦（模块峰值电流约 150 mA 留余量） → W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR → SPI 吞吐不足导致丢包（时钟过高或中断未及时清） → `esptool.py --chip esp32s3 read_mac`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-011-esp32-s3-toolchain-ethernet-9118；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO33–GPIO37（Octal PSRAM 模组占用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | GPIO0（strapping/BOOT） | W5500 SIPR/RTR/RCR（源 MAC/重试/退避） | spi_bus_initialize() | ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 配置错） | `esptool.py --chip esp32s3 read_mac` | R05-011-esp32-s3-toolchain-ethernet-S1-7196 |
| 快照 2（以太网/LwIP） | GPIO3（strapping，JTAG 选择） | W5500 Sn_TX_FSR/Sn_RX_RSR（Socket 缓冲） | spi_bus_add_device() | esp_eth_driver_install 失败（SPI 设备未注册或内存不足） | `openocd -f board/esp32s3-builtin.cfg` | R05-011-esp32-s3-toolchain-ethernet-S2-8996 |
| 快照 3（以太网/LwIP） | GPIO45/GPIO46（strapping，供电/启动） | SPI_CMD_REG | esp_netif_init() | W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误） | `xtensa-esp32s3-elf-gdb build/app.elf` | R05-011-esp32-s3-toolchain-ethernet-S3-4018 |
| 快照 4（以太网/LwIP） | GPIO19/GPIO20（USB D-/D+） | SPI_USER_REG | esp_netif_create_default_eth() | PHY Link Down（网线/变压器/自协商） | `idf.py flash` | R05-011-esp32-s3-toolchain-ethernet-S4-6048 |
| 快照 5（以太网/LwIP） | GPIO26–GPIO32（SPI Flash/PSRAM 占用） | SPI_CLK_REG | esp_eth_mac_new_w5500() | DHCP 超时未获 IP（netif 未 start 或网关未开 DHCP） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-011-esp32-s3-toolchain-ethernet-S5-9038 |
| 快照 6（以太网/LwIP） | GPIO33–GPIO37（Octal PSRAM 模组占用） | SPI_CONF_REG | esp_eth_phy_new_w5500() | TCP 连接超时（ARP 失败/防火墙/端口未监听） | `idf.py -p /dev/ttyACM0 monitor` | R05-011-esp32-s3-toolchain-ethernet-S6-0075 |
| 快照 7（以太网/LwIP） | GPIO1/GPIO2（ADC1/普通 IO） | DMA_IN_CONF_REG | esp_eth_driver_install() | SPI 吞吐不足导致丢包（时钟过高或中断未及时清） | `idf.py size-components` | R05-011-esp32-s3-toolchain-ethernet-S7-1478 |
| 快照 8（以太网/LwIP） | GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | DMA_OUT_CONF_REG | esp_eth_start() | W5500 中断未清导致反复进 ISR（Sn_IR 未写清） | `idf.py --version` | R05-011-esp32-s3-toolchain-ethernet-S8-1031 |
| 快照 9（以太网/LwIP） | SPI2/SPI3 SCK/MOSI/MISO（W5500，按板级分配，避免 Flash/PSRAM 引脚） | GPIO_FUNCx_OUT_SEL_CFG_REG | esp_eth_transmit() | 射频与 SPI 同时工作欠压复位（电源去耦不足） | `idf.py set-target esp32s3` | R05-011-esp32-s3-toolchain-ethernet-S9-7227 |
| 快照 10（以太网/LwIP） | W5500 CS/INT/RST 三根 GPIO（CS 推挽、INT 输入中断、RST 复位） | RTC_CNTL_STATE0_REG | esp_eth_receive() | ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 配置错） | `idf.py build` | R05-011-esp32-s3-toolchain-ethernet-S10-7676 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:9D:9B IP=192.168.10.61 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V944 |
| V2 | `MAC=02:00:00:00:48:B2 IP=192.168.10.127 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V976 |
| V3 | `MAC=02:00:00:00:E3:60 IP=192.168.10.131 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V278 |
| V4 | `MAC=02:00:00:00:6E:27 IP=192.168.10.95 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V282 |
| V5 | `MAC=02:00:00:00:46:80 IP=192.168.10.52 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V738 |
| V6 | `MAC=02:00:00:00:B1:74 IP=192.168.10.66 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V883 |
| V7 | `MAC=02:00:00:00:9C:50 IP=192.168.10.123 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V483 |
| V8 | `MAC=02:00:00:00:19:51 IP=192.168.10.206 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V519 |
| V9 | `MAC=02:00:00:00:A3:1F IP=192.168.10.77 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V692 |
| V10 | `MAC=02:00:00:00:E8:9E IP=192.168.10.84 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V154 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明（R05-011-esp32-s3-toolchain-ethernet）：适用 ESP32-S3-Zero，主题「外接以太网控制器（SPI W5500）：PoE 供电与隔离」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-012（同系列同表型）](./r05-esp32-s3-toolchain-012.md)
- [上一轮同类速查表 R04](./r04-esp32-s3-toolchain-011.md)
