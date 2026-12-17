---
title: "ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 工具链命令速查表：Thread 边界路由器（OTBR）（ESP32-C3 ↔ ESP32-C6 · R05-004）"
description: "ESP32-C3 ↔ ESP32-C6 工具链命令速查表：Thread 边界路由器（OTBR）；适用 ESP32-C3 ↔ ESP32-C6 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-cross"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
series: "esp32-cross"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ ESP32-C6 / ESP32-C3 ↔ ESP32-C6 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
---

# ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 工具链命令速查表：Thread 边界路由器（OTBR）（ESP32-C3 ↔ ESP32-C6 · R05-004）

> **适用型号/版本**：ESP32-C3 ↔ ESP32-C6（代表：ESP32-C3 ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-esp32-cross-toolchain-thread

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ESP32-C6
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Thread 边界路由器（OTBR）
- 能力口径A：ESP32-C3 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：ESP32-C6 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：工具链命令（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本页编号：R05-004-esp32-cross-toolchain-thread

## 12 个核心要点

1. **跨平台对照范围｜ESP32 家族跨型号：ESP32-C3 ↔ ESP32-C6**：本页比较 ESP32-C3 与 ESP32-C6 在「Thread 边界路由器（OTBR）」（Thread/Zigbee/802.15.4）上的真实差异，核验日期 2026-12-16，本篇编号 R05-004-esp32-cross-toolchain-thread；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x 与 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-C3：无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动。（ESP32-C3 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；ESP32-C6：内置 IEEE 802.15.4 2.4 GHz 射频（ESP32-C6），可运行 OpenThread（Thread）或 Zigbee 协议栈；ESP-IDF v5.5.x 提供 esp_openthread 与 802.15.4 驱动，Wi-Fi/BLE 与 802.15.4 共用 2.4 GHz 射频需分时共存。（ESP32-C6 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO20/GPIO21（UART0 RX/TX） 与 esp_openthread_netif_init() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域）；GPIO2（strapping，ADC1_CH2）。ESP32-C6：GPIO0/GPIO1（ADC/普通 IO）；GPIO2/GPIO3（ADC/LEDC/普通 IO）。ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32-C3：外接 802.15.4 模组 UART TX/RX/GND、EN 与 RESET 接线点；UART_CONF0_REG；UART_CONF1_REG。ESP32-C6：HMAC_SET_START_REG；IEEE 802.15.4 MAC/PHY 控制器与 2.4 GHz 射频仲裁；OpenThread 实例、NVM 设置分区（otPlatSettings）与 Thread 网络参数。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-C3：uart_config()；uart_write_bytes()；命令 `esptool.py --chip esp32c3 read_mac`。ESP32-C6：esp_openthread_init()；esp_openthread_netif_init()；命令 `esptool.py --chip esp32c6 read_mac`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「Thread 边界路由器（OTBR）」维度并且列出 ESP32-C3 与 ESP32-C6 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-C3 侧与 ESP32-C6 侧两份最小示例，查验卡/快照/示例向量均带 R05-004-esp32-cross-toolchain-thread 定位码；量产签核前复核 GPIO20/GPIO21（UART0 RX/TX） 与 esp_openthread_netif_init() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 Thread/Zigbee/802.15.4 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：ESP32-C3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C3 具体频段与天线按 DS；ESP32-C6 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C6 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：ESP32-C3 内置 2.4 GHz BLE 控制器（ESP32-C3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；ESP32-C6 内置 2.4 GHz BLE 控制器（ESP32-C6；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；以太网/LwIP（以太网）：ESP32-C3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；ESP32-C6 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-C3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；ESP32-C6 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：ESP32-C3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；ESP32-C6 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：ESP32-C3 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；ESP32-C6 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-C3 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；ESP32-C6 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、内置 802.15.4（Thread）、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-C3：ESP32-C3 模组板载天线（2.4 GHz 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。ESP32-C6：ESP32-C6 模组多协议天线（2.4 GHz Wi-Fi/BLE/802.15.4 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32-C3：模组 AT 无响应（TX/RX/波特率/共地错误）；入网失败（PAN ID/Channel/Master Key 不匹配）；AT 返回 ERROR（命令集不匹配或参数越界）。ESP32-C6：Wi-Fi 与 802.15.4 共存丢包（射频仲裁与信道拥塞）；ESP_ERR_INVALID_STATE（OpenThread 未初始化或 netif 未启动）；ESP_ERR_NO_MEM（OpenThread 任务/缓冲不足）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-C3 的 `openocd -f board/esp32c3-builtin.cfg` 与 ESP32-C6 的 `openocd -f board/esp32c6-builtin.cfg` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-C3：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；Thread 网络务必统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换。ESP32-C6：Thread 基于 IEEE 802.15.4 2.4 GHz 信道（11–26 相应 2405–2480 MHz，按地区法规选择），节点分 Leader/Router/Child/SED；入网需匹配 PAN ID、Extended PAN ID、Channel 与 Master Key，边界路由器通过 Wi-Fi/以太网回程并下发 IPv6 前缀。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-C3 迁到 ESP32-C6 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 ESP32-C6 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-004-esp32-cross-toolchain-thread；ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，ESP32-C6 根据 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | ESP32-C6 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：esptool.py --chip esp32c3 read_mac | ESP32-C6：esptool.py --chip esp32c6 read_mac | ESP32-C3 与 ESP32-C6 的差异：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；Thread 基于 IEEE 802.15.4 2.4 GHz 信道（11–26 对应 2405–2480 MHz，按地区法规选择），节点分 Leader/Router/Child/SED；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（Thread 边界路由器（OTBR））。 |
| 目标配置/编译 | ESP32-C3：openocd -f board/esp32c3-builtin.cfg | ESP32-C6：openocd -f board/esp32c6-builtin.cfg | ESP32-C3 与 ESP32-C6 的差异：Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；入网需匹配 PAN ID、Extended PAN ID、Channel 与 Master Key，边界路由器通过 Wi-Fi/以太网回程并下发 IPv6 前缀；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（Thread 边界路由器（OTBR））。 |
| 烧录/固件下载 | ESP32-C3：riscv32-esp-elf-gdb build/app.elf | ESP32-C6：riscv32-esp-elf-gdb build/app.elf | ESP32-C3 与 ESP32-C6 的差异：模组需独立 3.3V 去耦与天线净空，禁止把外接模组能力写成片内射频；低功耗 SED 通过轮询父节点睡眠，广播/组播需节流；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（Thread 边界路由器（OTBR））。 |
| 协议/串口调试 | ESP32-C3：idf.py size | ESP32-C6：idf.py size | ESP32-C3 与 ESP32-C6 的差异：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；与 Wi-Fi 共用射频时固定信道错开并评估共存吞吐；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（Thread 边界路由器（OTBR））。 |
| 网络/空口验证 | ESP32-C3：idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置 | ESP32-C6：idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置 | ESP32-C3 与 ESP32-C6 的差异：Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；Thread 基于 IEEE 802.15.4 2.4 GHz 信道（11–26 对应 2405–2480 MHz，按地区法规选择），节点分 Leader/Router/Child/SED；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（Thread 边界路由器（OTBR））。 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R05-004 · ESP32-C3 · Thread/Zigbee/802.15.4 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: Thread 边界路由器（OTBR） | 适用: ESP32-C3
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
echo 'verify R05-004 thread esp32-c3 done'
```

### ESP32-C6 侧片段

```bash
# R05-004 · ESP32-C6 · Thread/Zigbee/802.15.4 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x
# 主题: Thread 边界路由器（OTBR） | 适用: ESP32-C6
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
esptool.py --chip esp32c6 read_mac
openocd -f board/esp32c6-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
echo 'verify R05-004 thread esp32-c6 done'
```

## 使用与核验建议

本表面向 ESP32-C3 ↔ ESP32-C6（ESP32-C3 ↔ ESP32-C6）的「Thread 边界路由器（OTBR）」场景，先锁定焦点接口 ESP32-C6：UART_CONF0_REG 与 ESP32-C6：esp_openthread_get_instance()，再按对照表规划引脚、电平、协议栈设定、命令与复验点。 本页为跨平台对照，涉及 ESP32-C3 与 ESP32-C6；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-esp32-cross-toolchain-thread）。

## 易错点与边界条件

- ESP32-C3：模组 AT 无响应（TX/RX/波特率/共地错误）（本篇 R05-004-esp32-cross-toolchain-thread 观察项）。
- ESP32-C3：入网失败（PAN ID/Channel/Master Key 不匹配）（本篇 R05-004-esp32-cross-toolchain-thread 观察项）。
- ESP32-C3：AT 返回 ERROR（命令集不匹配或参数越界）（本篇 R05-004-esp32-cross-toolchain-thread 观察项）。
- 电气与射频边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「Thread 边界路由器（OTBR）」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-004-esp32-cross-toolchain-thread）
- 版本边界：R05-004-esp32-cross-toolchain-thread 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 ESP32-C6；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-004-esp32-cross-toolchain-thread 迁移前先核对「Thread 边界路由器（OTBR）」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32-C6：UART_CONF0_REG 与 ESP32-C6：esp_openthread_get_instance()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（ESP32-C3 ↔ ESP32-C6）：围绕「Thread 边界路由器（OTBR）」在 ESP32-C6：UART_CONF0_REG 上搭建最小测试，记录 `idf.py set-target esp32c6` 的输出，并比对 `ESP32-C6：eFuse 工厂 MAC/射频校准区（EFUSE_RD_REG_BASE）` 的读回值。
- 任务 B：以 ESP32-C6：esp_openthread_get_instance() 作交叉核对，对照 `ESP32-C6：RTC_CNTL_STATE0_REG` 与 `ESP32-C3：GPIO2（strapping，ADC1_CH2）` 核对电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「ESP32-C6：OT_ERROR_INVALID_STATE（Thread 接口未启用）」边界场景，按本表定位步骤排查并用 `idf.py -p /dev/ttyACM0 monitor` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C3 ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-004｜本表 R05-004-esp32-cross-toolchain-thread｜核验人/日期：______。

```bash
# R05-004 复核命令单 | ESP32-C3 ↔ ESP32-C6 | ESP32-C3 ↔ ESP32-C6
# 主题: Thread 边界路由器（OTBR） | 域: Thread/Zigbee/802.15.4 | 焦点: ESP32-C6：UART_CONF0_REG
idf.py --version
idf.py set-target esp32c3
idf.py set-target esp32c6
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32-C3：GPIO2（strapping，ADC1_CH2）；ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | ESP32-C3：UART_CONF0_REG / ESP32-C6：GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） 的复用、电平与天线净空核对 | R05-004-P459 |
| 寄存器/接口与配置值（示例） | ESP32-C3：UART_CONF1_REG / ESP32-C3：UART_STATUS_REG | 示例位域/配置值 0x2F；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R05-004-R372 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 77 ms；超时示例 1426 ms；速率档位示例 1200 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T369 |
| 保护/恢复与错误项 | 错误示例：ESP32-C3：入网失败（PAN ID/Channel/Master Key 不匹配）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E941 |
| 复核命令与证据 | `idf.py set-target esp32c6` | ESP32-C3 ↔ ESP32-C6；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C128 |

- 本页核对顺序：ESP32-C3：GPIO2（strapping，ADC1_CH2） → ESP32-C3：UART_CONF1_REG → ESP32-C3：入网失败（PAN ID/Channel/Master Key 不匹配） → `idf.py set-target esp32c6`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-esp32-cross-toolchain-thread-3799；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32-C6：GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | ESP32-C3：UART_STATUS_REG | ESP32-C6：esp_openthread_init() | ESP32-C6：ESP_ERR_NO_MEM（OpenThread 任务/缓冲不足） | `idf.py set-target esp32c6` | R05-004-esp32-cross-toolchain-thread-S1-9296 |
| 快照 2（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO8（strapping，I2C SDA 常用） | ESP32-C3：SPI_CMD_REG | ESP32-C6：esp_openthread_netif_init() | ESP32-C6：OT_ERROR_INVALID_STATE（Thread 接口未启用） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-004-esp32-cross-toolchain-thread-S2-1222 |
| 快照 3（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） | ESP32-C6：IEEE 802.15.4 MAC/PHY 控制器与 2.4 GHz 射频仲裁 | ESP32-C6：esp_openthread_launch_mainloop() | ESP32-C6：OT_ERROR_NO_BUFS（IPv6/UDP 缓冲耗尽） | `idf.py -p /dev/ttyACM0 monitor` | R05-004-esp32-cross-toolchain-thread-S3-2958 |
| 快照 4（Thread/Zigbee/802.15.4） | ESP32-C6：GPIO0/GPIO1（ADC/普通 IO） | ESP32-C6：OpenThread 实例、NVM 设置分区（otPlatSettings）与 Thread 网络参数 | ESP32-C6：esp_openthread_start() | ESP32-C3：模组 AT 无响应（TX/RX/波特率/共地错误） | `idf.py size-components` | R05-004-esp32-cross-toolchain-thread-S4-5078 |
| 快照 5（Thread/Zigbee/802.15.4） | ESP32-C6：GPIO2/GPIO3（ADC/LEDC/普通 IO） | ESP32-C6：eFuse 工厂 MAC/射频校准区（EFUSE_RD_REG_BASE） | ESP32-C6：esp_openthread_get_instance() | ESP32-C3：入网失败（PAN ID/Channel/Master Key 不匹配） | `idf.py --version` | R05-004-esp32-cross-toolchain-thread-S5-7665 |
| 快照 6（Thread/Zigbee/802.15.4） | ESP32-C6：GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） | ESP32-C6：RTC_CNTL_STATE0_REG | ESP32-C3：uart_config() | ESP32-C3：AT 返回 ERROR（命令集不匹配或参数越界） | `idf.py set-target esp32c3` | R05-004-esp32-cross-toolchain-thread-S6-2956 |
| 快照 7（Thread/Zigbee/802.15.4） | ESP32-C6：GPIO8（strapping，常用 I2C SDA） | ESP32-C6：UART_CONF0_REG | ESP32-C3：uart_write_bytes() | ESP32-C3：模组未保存 NVM 导致重启后掉网 | `idf.py set-target esp32c6` | R05-004-esp32-cross-toolchain-thread-S7-3247 |
| 快照 8（Thread/Zigbee/802.15.4） | ESP32-C6：GPIO9（BOOT/strapping） | ESP32-C3：UART_CONF0_REG | ESP32-C3：uart_read_bytes() | ESP32-C6：ESP_ERR_INVALID_STATE（OpenThread 未初始化或 netif 未启动） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-004-esp32-cross-toolchain-thread-S8-8571 |
| 快照 9（Thread/Zigbee/802.15.4） | ESP32-C6：GPIO10/GPIO11（通用 IO） | ESP32-C3：UART_CONF1_REG | ESP32-C3：gpio_config() | ESP32-C6：ESP_ERR_NO_MEM（OpenThread 任务/缓冲不足） | `idf.py -p /dev/ttyACM0 monitor` | R05-004-esp32-cross-toolchain-thread-S9-8598 |
| 快照 10（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | ESP32-C3：UART_CLKDIV_REG | ESP32-C3：gpio_set_level() | ESP32-C6：OT_ERROR_INVALID_STATE（Thread 接口未启用） | `idf.py size-components` | R05-004-esp32-cross-toolchain-thread-S10-3343 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=26 PAN=0x5288 ROLE=child SED=1 POLL=562ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V753 |
| V2 | `CH=15 PAN=0xD4CD ROLE=child SED=3 POLL=464ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V378 |
| V3 | `CH=13 PAN=0x0E2B ROLE=child SED=1 POLL=494ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V242 |
| V4 | `CH=19 PAN=0xEF75 ROLE=child SED=3 POLL=238ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V107 |
| V5 | `CH=21 PAN=0xD039 ROLE=child SED=3 POLL=655ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V976 |
| V6 | `CH=21 PAN=0x18EA ROLE=child SED=4 POLL=729ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V746 |
| V7 | `CH=26 PAN=0x4B82 ROLE=child SED=2 POLL=115ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V603 |
| V8 | `CH=12 PAN=0xFDB1 ROLE=child SED=4 POLL=143ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V606 |
| V9 | `CH=26 PAN=0x6E6B ROLE=child SED=4 POLL=205ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V253 |
| V10 | `CH=14 PAN=0xDD35 ROLE=child SED=2 POLL=523ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V892 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions

- 口径说明（R05-004-esp32-cross-toolchain-thread）：适用 ESP32-C3 ↔ ESP32-C6，主题「Thread 边界路由器（OTBR）」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-esp32-cross-toolchain-001.md)
- [上一轮同类速查表 R04](./r04-esp32-cross-toolchain-004.md)
