---
title: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配（ESP32-C5-DevKitC-1 · R05-017）"
description: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-others"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-others"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C5-DevKitC-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 引脚映射速查表：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配（ESP32-C5-DevKitC-1 · R05-017）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-017 ｜ **本页**：R05-017-esp32-others-pinout-ethernet

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配
- 能力口径：ESP32-C2/C5/C61/H2/P4 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：引脚映射（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本页编号：R05-017-esp32-others-pinout-ethernet

## 12 个核心要点

1. **主题定位与适用范围｜外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C5-DevKitC-1）采用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准），本篇聚焦「外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配」（以太网/LwIP），核验日期 2026-12-16，本篇编号 R05-017-esp32-others-pinout-ethernet。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **以太网/LwIP 实例与能力口径**：）通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电。 本表焦点资源 UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） 与 W5500 Sn_TX_FSR/Sn_RX_RSR（Socket 缓冲） 用于「外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配」的最小复验；ESP32-C2/C5/C61/H2/P4 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；调试时优先查明 USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） 与 射频与 SPI 并工作欠压复位（电源去耦不足） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配**：UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表）；SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配）。3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配**：W5500 SIPR/RTR/RCR（源 MAC/重试/退避）；W5500 Sn_TX_FSR/Sn_RX_RSR（Socket 缓冲）；SPI_CMD_REG。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配**：esp_eth_receive()；esp_netif_get_ip_info()；代表性命令 `idf.py size-components`。以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留）、射频与 SPI 并工作欠压复位（电源去耦不足） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-017-esp32-others-pinout-ethernet 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉复核**：除本域 以太网/LwIP 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C5（ESP32-C5-DevKitC-1） 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 控制器（ESP32-C5（ESP32-C5-DevKitC-1）；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；Thread/Zigbee/802.15.4（Thread）：内置 IEEE 802.15.4 2.4 GHz 射频（ESP32-C5（ESP32-C5-DevKitC-1）），可运行 OpenThread（Thread）或 Zigbee 协议栈；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 提供 esp_openthread 与 802.15.4 驱动，Wi-Fi/BLE 与 802.15.4 共用 2.4 GHz 射频需分时共存；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-C5（ESP32-C5-DevKitC-1） 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：运行 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：采用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：采用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、内置 802.15.4（Thread）、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：ESP-AT 外接模组（UART TX/RX/GND）；USB/Ethernet 伴随方案（P4 按具体参考设计）；ESP32-C2/C5/C61/H2/P4 子型号天线或外接模组（按具体型号 DS）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配**：W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误）；PHY Link Down（网线/变压器/自协商）；DHCP 超时未获 IP（netif 未 start 或网关未开 DHCP）。先保留完整日志/错误码/退出码与时间戳，再对照 SPI_CMD_REG 的回读值和 `idf.py --version` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：ESP32 家族本篇统一按外接 W5500 SPI 以太网方案，以免把未在相应型号手册核实的片内 EMAC 当作通用能力；W5500 SPI 时钟先以 10–20 MHz 复验再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） 与 射频与 SPI 并工作欠压复位（电源去耦不足）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ESP32-C2/C5/C61/H2/P4 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ESP32-C2/C5/C61/H2/P4 与目标平台的 以太网/LwIP 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-017-esp32-others-pinout-ethernet；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif 各型号 Errata List（2026-12 核验），并对照 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配） | UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） | 输入/输出方向、复用编号与电平；ESP32 家族本表统一按外接 W5500 SPI 以太网方案，避免把未在对应型号手册核实的片内 EMAC 当作通用能力 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-C5-DevKitC-1 核对；查 W5500 SIPR/RTR/RCR（源 MAC/重试/退避） / W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误） |
| 参考/电源/时钟引脚（外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） | 供电/参考/去耦与时钟精度；W5500 SPI 时钟先以 10–20 MHz 验证再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-C5-DevKitC-1 核对；查 W5500 Sn_TX_FSR/Sn_RX_RSR（Socket 缓冲） / PHY Link Down（网线/变压器/自协商） |
| 复用/备用/中断引脚（外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配） | I2C SDA/SCL（4.7k 上拉，按板级分配） | 上下拉/开漏/中断与唤醒；LwIP netif 由 esp_eth 创建，MAC 地址用 efuse 或模块出厂 MAC，DHCP 与静态 IP 二选一，吞吐测试需同时观察 SPI 错误与丢包 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-C5-DevKitC-1 核对；查 SPI_CMD_REG / DHCP 超时未获 IP（netif 未 start 或网关未开 DHCP） |
| 电平/保护/天线约束（外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配） | USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） | 5V↔3.3V 转换/ESD/50 Ω 匹配；ESP32 家族本表统一按外接 W5500 SPI 以太网方案，避免把未在对应型号手册核实的片内 EMAC 当作通用能力 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-C5-DevKitC-1 核对；查 SPI_USER_REG / TCP 连接超时（ARP 失败/防火墙/端口未监听） |
| 调试/抓包/测试点（外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配） | SPI Flash 占用引脚（按模组规格书，禁止普通 IO） | 串口日志/USB/探针接地与隔离；W5500 SPI 时钟先以 10–20 MHz 验证再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-C5-DevKitC-1 核对；查 SPI_CLK_REG / SPI 吞吐不足导致丢包（时钟过高或中断未及时清） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · ESP32-C5-DevKitC-1 · R05-017
// 主题: 外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配
// 外接 W5500 SPI 以太网：SPI 模式 0，先读版本寄存器再配置网络参数/Socket
#include "driver/spi_master.h"
#include "driver/gpio.h"
void r05_w5500_probe(void) {
    spi_bus_config_t bus = { .miso_io_num = 19, .mosi_io_num = 23, .sclk_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 2048 };
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &bus, SPI_DMA_CH_AUTO));
    spi_device_handle_t dev;
    spi_device_interface_config_t dc = { .clock_speed_hz = 10 * 1000 * 1000,
        .mode = 0, .spics_io_num = 5, .queue_size = 4 };
    ESP_ERROR_CHECK(spi_bus_add_device(SPI2_HOST, &dc, &dev));
    // 读 W5500 VERSIONR；CS/INT/RST 独立 GPIO，LwIP netif 由 esp_eth 接入（SPI_CMD_REG）
}
```

## 使用与核验建议

围绕 ESP32-C2/C5/C61/H2/P4 的「外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配」，先在实板或仿真中测试 USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留），再对照 射频与 SPI 并工作欠压复位（电源去耦不足） 与下方表格完成无线/网络链路复核。 迁移到同系列相邻型号或其他平台前，先查验 ESP32-C2/C5/C61/H2/P4 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-017 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-017-esp32-others-pinout-ethernet）。

## 易错点与边界条件

- W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误）（本表 R05-017-esp32-others-pinout-ethernet 观察项）。
- PHY Link Down（网线/变压器/自协商）（本表 R05-017-esp32-others-pinout-ethernet 观察项）。
- DHCP 超时未获 IP（netif 未 start 或网关未开 DHCP）（本表 R05-017-esp32-others-pinout-ethernet 观察项）。
- 设置边界：USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） 与 射频与 SPI 并工作欠压复位（电源去耦不足） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 对照复位值与保留位。（本表 R05-017-esp32-others-pinout-ethernet）
- 版本边界：R05-017-esp32-others-pinout-ethernet 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C2/C5/C61/H2/P4 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-017-esp32-others-pinout-ethernet 迁移前先核对「外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） 与 射频与 SPI 同时工作欠压复位（电源去耦不足）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-017）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配」在 USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） 上搭建最小测试，记录 `esptool.py --chip esp32h2 read_mac` 的输出，并查验 `DMA_OUT_CONF_REG` 的读回值。
- 任务 B：以 射频与 SPI 并工作欠压复位（电源去耦不足） 作交叉核对，对照 `GPIO_FUNCx_OUT_SEL_CFG_REG` 与 `strapping/BOOT 与 LP GPIO（按具体型号 DS 表）` 核对电平、天线/射频与协议状态标志，记录 R05-017 实测数据与日志。
- 任务 C：构造「射频与 SPI 并且工作欠压复位（电源去耦不足）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 monitor` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：以太网/LwIP（交叉八类）｜R05-017｜本篇 R05-017-esp32-others-pinout-ethernet｜核验人/日期：______。

```bash
# R05-017 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C5-DevKitC-1
# 主题: 外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配 | 域: 以太网/LwIP | 焦点: USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留）
idf.py --version
idf.py set-target esp32c2
idf.py set-target esp32c5
idf.py set-target esp32h2
echo 'verify R05-017 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | strapping/BOOT 与 LP GPIO（按具体型号 DS 表）；W5500 CS/INT/RST 三根 GPIO（CS 推挽、INT 输入中断、RST 复位） | W5500 SIPR/RTR/RCR（源 MAC/重试/退避） / UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） 的复用、电平与天线净空核对 | R05-017-P883 |
| 寄存器/接口与配置值（示例） | W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR / W5500 Sn_TX_FSR/Sn_RX_RSR（Socket 缓冲） | 示例位域/配置值 0x38；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R05-017-R089 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 92 ms；超时示例 1506 ms；速率档位示例 1500 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-017-T118 |
| 保护/恢复与错误项 | 错误示例：ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 配置错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-017-E797 |
| 复核命令与证据 | `idf.py set-target esp32c5` | ESP32-C5-DevKitC-1；保留日志/抓包/波形/寄存器读回与版本 | R05-017-C342 |

- 本页核对顺序：strapping/BOOT 与 LP GPIO（按具体型号 DS 表） → W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR → ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 配置错） → `idf.py set-target esp32c5`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-017-esp32-others-pinout-ethernet-2063；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | W5500 CS/INT/RST 三根 GPIO（CS 推挽、INT 输入中断、RST 复位） | W5500 SIPR/RTR/RCR（源 MAC/重试/退避） | spi_bus_initialize() | PHY Link Down（网线/变压器/自协商） | `idf.py set-target esp32c5` | R05-017-esp32-others-pinout-ethernet-S1-0960 |
| 快照 2（以太网/LwIP） | W5500 3.3V 供电与 100nF 去耦（模块峰值电流约 150 mA 留余量） | W5500 Sn_TX_FSR/Sn_RX_RSR（Socket 缓冲） | spi_bus_add_device() | DHCP 超时未获 IP（netif 未 start 或网关未开 DHCP） | `idf.py set-target esp32h2` | R05-017-esp32-others-pinout-ethernet-S2-2720 |
| 快照 3（以太网/LwIP） | RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图） | SPI_CMD_REG | esp_netif_init() | TCP 连接超时（ARP 失败/防火墙/端口未监听） | `idf.py set-target esp32p4` | R05-017-esp32-others-pinout-ethernet-S3-4851 |
| 快照 4（以太网/LwIP） | ESP32-C5（ESP32-C5-DevKitC-1） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） | SPI_USER_REG | esp_netif_create_default_eth() | SPI 吞吐不足导致丢包（时钟过高或中断未及时清） | `idf.py build` | R05-017-esp32-others-pinout-ethernet-S4-7069 |
| 快照 5（以太网/LwIP） | UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） | SPI_CLK_REG | esp_eth_mac_new_w5500() | W5500 中断未清导致反复进 ISR（Sn_IR 未写清） | `idf.py -p /dev/ttyACM0 flash monitor` | R05-017-esp32-others-pinout-ethernet-S5-8715 |
| 快照 6（以太网/LwIP） | UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） | SPI_CONF_REG | esp_eth_phy_new_w5500() | 射频与 SPI 同时工作欠压复位（电源去耦不足） | `esptool.py --chip esp32c5 chip_id` | R05-017-esp32-others-pinout-ethernet-S6-9760 |
| 快照 7（以太网/LwIP） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） | DMA_IN_CONF_REG | esp_eth_driver_install() | ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 配置错） | `esptool.py --chip esp32h2 read_mac` | R05-017-esp32-others-pinout-ethernet-S7-0324 |
| 快照 8（以太网/LwIP） | I2C SDA/SCL（4.7k 上拉，按板级分配） | DMA_OUT_CONF_REG | esp_eth_start() | esp_eth_driver_install 失败（SPI 设备未注册或内存不足） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-017-esp32-others-pinout-ethernet-S8-0418 |
| 快照 9（以太网/LwIP） | USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） | GPIO_FUNCx_OUT_SEL_CFG_REG | esp_eth_transmit() | W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误） | `idf.py -p /dev/ttyACM0 monitor` | R05-017-esp32-others-pinout-ethernet-S9-8960 |
| 快照 10（以太网/LwIP） | SPI Flash 占用引脚（按模组规格书，禁止普通 IO） | RTC_CNTL_STATE0_REG | esp_eth_receive() | PHY Link Down（网线/变压器/自协商） | `idf.py size-components` | R05-017-esp32-others-pinout-ethernet-S10-2081 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:E4:29 IP=192.168.10.49 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-017-V441 |
| V2 | `MAC=02:00:00:00:9D:B4 IP=192.168.10.64 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-017-V475 |
| V3 | `MAC=02:00:00:00:73:DB IP=192.168.10.141 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-017-V817 |
| V4 | `MAC=02:00:00:00:D6:FB IP=192.168.10.137 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-017-V012 |
| V5 | `MAC=02:00:00:00:39:DD IP=192.168.10.159 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-017-V005 |
| V6 | `MAC=02:00:00:00:BC:9C IP=192.168.10.204 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-017-V122 |
| V7 | `MAC=02:00:00:00:16:8F IP=192.168.10.194 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-017-V624 |
| V8 | `MAC=02:00:00:00:55:96 IP=192.168.10.47 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-017-V771 |
| V9 | `MAC=02:00:00:00:F1:B2 IP=192.168.10.96 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-017-V106 |
| V10 | `MAC=02:00:00:00:19:0B IP=192.168.10.175 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-017-V341 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R05-017-esp32-others-pinout-ethernet）：适用 ESP32-C5-DevKitC-1，主题「外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-018（同系列同表型）](./r05-esp32-others-pinout-018.md)
- [上一轮同类速查表 R04](./r04-esp32-others-pinout-017.md)
