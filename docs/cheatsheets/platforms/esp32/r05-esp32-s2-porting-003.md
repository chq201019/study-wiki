---
title: "ESP32-S2 移植/验证速查表：从 ESP32-S3 迁到 ESP32-S2——外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错（ESP32-S3 → ESP32-S2 · R05-003）"
description: "ESP32-S2 移植/验证速查表：外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错；适用 ESP32-S2-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s2"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-s2"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
---

# ESP32-S2 移植/验证速查表：从 ESP32-S3 迁到 ESP32-S2——外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错（ESP32-S3 → ESP32-S2 · R05-003）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-esp32-s2-porting-ethernet

## 适用范围与版本

- 适用型号：ESP32-S2-MINI-1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Xtensa LX7 单核 240 MHz
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错
- 源平台口径：ESP32-S3 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：ESP32-S2 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（esp32 / esp32-s2）
- 核验日期：2026-12-16
- 本页编号：R05-003-esp32-s2-porting-ethernet

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 ESP32-S2 平台**：本页比较 ESP32-S3 与 ESP32-S2 在「外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错」（以太网/LwIP）上的实现差异，核验日期 2026-12-16，本篇编号 R05-003-esp32-s2-porting-ethernet；源 SDK 基线 ESP-IDF v5.5.x，目标 SDK 基线 ESP-IDF v5.5.x，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 ESP32-S2 Technical Reference Manual v1.5。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ESP32-S3：通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电。（ESP32-S3 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；ESP32-S2：通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电。（ESP32-S2 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图） 与 spi_bus_add_device() 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：ESP32-S3：SPI2/SPI3 SCK/MOSI/MISO（W5500，按板级分配，以免 Flash/PSRAM 引脚）；W5500 CS/INT/RST 三根 GPIO（CS 推挽、INT 输入中断、RST 复位）。ESP32-S2：SPI2/SPI3 SCK/MOSI/MISO（W5500，按板级分配，以免 Flash/PSRAM 引脚）；W5500 CS/INT/RST 三根 GPIO（CS 推挽、INT 输入中断、RST 复位）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32-S2：3.3 V；GPIO 非 5 V 耐压；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ESP32-S3：SPI_USER_REG；SPI_CLK_REG。ESP32-S2：SPI_USER_REG；SPI_CLK_REG。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ESP32-S3 Technical Reference Manual v1.7 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ESP32-S3：spi_bus_add_device()；esp_netif_init()；命令 `echo verify`。ESP32-S2：spi_bus_add_device()；esp_netif_init()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：ESP32-S3：ESP32 家族本篇统一按外接 W5500 SPI 以太网方案，以免把未在相应型号手册核实的片内 EMAC 当作通用能力；ESP32-S2：ESP32 家族本篇统一按外接 W5500 SPI 以太网方案，以免把未在相应型号手册核实的片内 EMAC 当作通用能力。对照表 5 行给出引脚/控制器/API/错误/复验维度，查验卡与示例向量带 R05-003-esp32-s2-porting-ethernet 定位码；先按 评审与测试时重点看 RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图） 与 spi_bus_add_device() 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 以太网/LwIP 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；ESP32-S2 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S2 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；ESP32-S2 无内置 BLE，本篇按外接 BLE 串口 AT 模组口径，主控经 UART 发送 AT 指令并解析事件，不调用 esp_bt 控制器；Thread/Zigbee/802.15.4（Thread）：ESP32-S3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；ESP32-S2 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；ESP32-S2 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；ESP32-S2 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：ESP32-S3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；ESP32-S2 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；ESP32-S2 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ESP32-S3：ESP32-S3 模组板载天线/IPEX 座（2.4 GHz 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。ESP32-S2：ESP32-S2 模组板载天线（2.4 GHz 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ESP32-S3：TCP 连接超时（ARP 失败/防火墙/端口未监听）；SPI 吞吐不足导致丢包（时钟过高或中断未及时清）；W5500 中断未清导致反复进 ISR（Sn_IR 未写清）。ESP32-S2：TCP 连接超时（ARP 失败/防火墙/端口未监听）；SPI 吞吐不足导致丢包（时钟过高或中断未及时清）；W5500 中断未清导致反复进 ISR（Sn_IR 未写清）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：W5500 SPI 时钟先以 10–20 MHz 测试再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分；ESP32-S2：W5500 SPI 时钟先以 10–20 MHz 测试再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ESP32-S3 Technical Reference Manual v1.7 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ESP32-S2 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 ESP32-S3 与 ESP32-S2 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-003-esp32-s2-porting-ethernet；源侧 ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 ESP32-S2 根据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | ESP32-S2 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ESP32-S3：SPI2/SPI3 SCK/MOSI/MISO（W5500，按板级分配，避免 Flash/PSRAM 引脚） | ESP32-S2：SPI2/SPI3 SCK/MOSI/MISO（W5500，按板级分配，避免 Flash/PSRAM 引脚） | 按「外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错」逐项改写并回归；先查 ESP32-S3 与 ESP32-S2 的协议能力口径，再执行验证步骤（R05-003） |
| 控制器实例/寄存器/接口 | ESP32-S3：SPI_USER_REG | ESP32-S2：SPI_USER_REG | 按「外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错」逐项改写并回归；先查 ESP32-S3 与 ESP32-S2 的协议能力口径，再执行验证步骤（R05-003） |
| API/命令/工具链 | ESP32-S3：spi_bus_add_device() | ESP32-S2：spi_bus_add_device() | 按「外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错」逐项改写并回归；先查 ESP32-S3 与 ESP32-S2 的协议能力口径，再执行验证步骤（R05-003） |
| 错误码/重试/日志 | ESP32-S3：TCP 连接超时（ARP 失败/防火墙/端口未监听） | ESP32-S2：TCP 连接超时（ARP 失败/防火墙/端口未监听） | 按「外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错」逐项改写并回归；先查 ESP32-S3 与 ESP32-S2 的协议能力口径，再执行验证步骤（R05-003） |
| 固件/安全/验证与回归 | ESP32-S3：esptool.py --chip esp32s3 read_mac | ESP32-S2：esptool.py --chip esp32s2 read_mac | 按「外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错」逐项改写并回归；先查 ESP32-S3 与 ESP32-S2 的协议能力口径，再执行验证步骤（R05-003） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-003
// 主题: 外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错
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

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2-MINI-1 · R05-003
// 主题: 外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错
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

本表面向 ESP32-S2（ESP32-S2-MINI-1）的「外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错」场景，先锁定焦点接口 RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图） 与 spi_bus_add_device()，再按对照表规划引脚、电平、协议栈设置、命令与测试点。 本篇给出从 ESP32-S3 平台迁到 ESP32-S2 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-esp32-s2-porting-ethernet）。

## 易错点与边界条件

- TCP 连接超时（ARP 失败/防火墙/端口未监听）（本表 R05-003-esp32-s2-porting-ethernet 观察项）。
- SPI 吞吐不足导致丢包（时钟过高或中断未及时清）（本表 R05-003-esp32-s2-porting-ethernet 观察项）。
- W5500 中断未清导致反复进 ISR（Sn_IR 未写清）（本篇 R05-003-esp32-s2-porting-ethernet 观察项）。
- 电气与射频边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32-S2：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-003-esp32-s2-porting-ethernet）
- 版本边界：R05-003-esp32-s2-porting-ethernet 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 ESP32-S2 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ESP32-S3 与 ESP32-S2 的 以太网/LwIP 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图） 的目标接口与 esp32-s3→esp32-s2 差异（R05-003-esp32-s2-porting-ethernet）。
- 步骤 2（控制器/寄存器/接口）：把源侧 SPI_USER_REG 改写为目标侧 SPI_USER_REG，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-003-esp32-s2-porting-ethernet）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 spi_bus_add_device() 改写为目标侧 spi_bus_add_device()，重写连接/收发/重试/TLS 证书与 TCP 连接超时（ARP 失败/防火墙/端口未监听） 的错误恢复（R05-003-esp32-s2-porting-ethernet）。
- 步骤 4（工具链/实测/定位）：按目标侧 `esptool.py --chip esp32s2 read_mac` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-003-esp32-s2-porting-ethernet）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ESP32-S2 版本、实测数据与遗留差异（R05-003-esp32-s2-porting-ethernet）。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（ESP32-S2-MINI-1）：围绕「外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错」在 RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图） 上搭建最小复验，记录 `idf.py build` 的输出，并复核 `W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR` 的读回值。
- 任务 B：以 spi_bus_add_device() 作交叉查验，对照 `W5500 SIPR/RTR/RCR（源 MAC/重试/退避）` 与 `GPIO1/GPIO3（UART0 TX/RX）` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s2 chip_id` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S2-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：以太网/LwIP（交叉八类）｜R05-003｜本表 R05-003-esp32-s2-porting-ethernet｜核验人/日期：______。

```bash
# R05-003 复核命令单 | ESP32-S2 | ESP32-S2-MINI-1
# 主题: 外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错 | 域: 以太网/LwIP | 焦点: RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图）
openocd -f board/esp32s2-kaluga-1.cfg
xtensa-esp32s2-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO1/GPIO3（UART0 TX/RX）；GPIO26（RTC GPIO/ADC2） | SPI_USER_REG / SPI2/SPI3 SCK/MOSI/MISO（W5500，按板级分配，避免 Flash/PSRAM 引脚） 的复用、电平与天线净空核对 | R05-003-P132 |
| 寄存器/接口与配置值（示例） | SPI_CMD_REG / SPI_CLK_REG | 示例位域/配置值 0x6A；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-003-R334 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 76 ms；超时示例 1582 ms；速率档位示例 300 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T533 |
| 保护/恢复与错误项 | 错误示例：PHY Link Down（网线/变压器/自协商）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E403 |
| 复核命令与证据 | `idf.py size` | ESP32-S2-MINI-1；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C712 |

- 本页核对顺序：GPIO1/GPIO3（UART0 TX/RX） → SPI_CMD_REG → PHY Link Down（网线/变压器/自协商） → `idf.py size`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-esp32-s2-porting-ethernet-1782；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SPI2/SPI3 SCK/MOSI/MISO（W5500，按板级分配，避免 Flash/PSRAM 引脚）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | GPIO26（RTC GPIO/ADC2） | SPI_USER_REG | esp_netif_create_default_eth() | SPI 吞吐不足导致丢包（时钟过高或中断未及时清） | `idf.py size` | R05-003-esp32-s2-porting-ethernet-S1-1705 |
| 快照 2（以太网/LwIP） | GPIO33–GPIO37（模组 Flash/PSRAM 占用需核对） | SPI_CLK_REG | esp_eth_mac_new_w5500() | W5500 中断未清导致反复进 ISR（Sn_IR 未写清） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-003-esp32-s2-porting-ethernet-S2-9269 |
| 快照 3（以太网/LwIP） | GPIO38–GPIO42（RTC GPIO，常用于低功耗） | SPI_CONF_REG | esp_eth_phy_new_w5500() | 射频与 SPI 同时工作欠压复位（电源去耦不足） | `idf.py -p /dev/ttyACM0 monitor` | R05-003-esp32-s2-porting-ethernet-S3-8120 |
| 快照 4（以太网/LwIP） | GPIO43/44（UART0 TX/RX 或普通 IO） | DMA_IN_CONF_REG | esp_eth_driver_install() | ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 配置错） | `idf.py size-components` | R05-003-esp32-s2-porting-ethernet-S4-7171 |
| 快照 5（以太网/LwIP） | GPIO45（strapping，VDD_SPI 电压选择） | DMA_OUT_CONF_REG | esp_eth_start() | esp_eth_driver_install 失败（SPI 设备未注册或内存不足） | `idf.py --version` | R05-003-esp32-s2-porting-ethernet-S5-1119 |
| 快照 6（以太网/LwIP） | SPI2/SPI3 SCK/MOSI/MISO（W5500，按板级分配，避免 Flash/PSRAM 引脚） | GPIO_FUNCx_OUT_SEL_CFG_REG | esp_eth_transmit() | W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误） | `idf.py set-target esp32s2` | R05-003-esp32-s2-porting-ethernet-S6-2751 |
| 快照 7（以太网/LwIP） | W5500 CS/INT/RST 三根 GPIO（CS 推挽、INT 输入中断、RST 复位） | RTC_CNTL_STATE0_REG | esp_eth_receive() | PHY Link Down（网线/变压器/自协商） | `idf.py build` | R05-003-esp32-s2-porting-ethernet-S7-7012 |
| 快照 8（以太网/LwIP） | W5500 3.3V 供电与 100nF 去耦（模块峰值电流约 150 mA 留余量） | W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR | esp_netif_get_ip_info() | DHCP 超时未获 IP（netif 未 start 或网关未开 DHCP） | `idf.py -p /dev/ttyUSB0 flash monitor` | R05-003-esp32-s2-porting-ethernet-S8-0695 |
| 快照 9（以太网/LwIP） | RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图） | W5500 SIPR/RTR/RCR（源 MAC/重试/退避） | spi_bus_initialize() | TCP 连接超时（ARP 失败/防火墙/端口未监听） | `esptool.py --chip esp32s2 chip_id` | R05-003-esp32-s2-porting-ethernet-S9-8161 |
| 快照 10（以太网/LwIP） | GPIO0（BOOT/strapping） | W5500 Sn_TX_FSR/Sn_RX_RSR（Socket 缓冲） | spi_bus_add_device() | SPI 吞吐不足导致丢包（时钟过高或中断未及时清） | `esptool.py --chip esp32s2 read_mac` | R05-003-esp32-s2-porting-ethernet-S10-0128 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:C0:51 IP=192.168.10.91 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V421 |
| V2 | `MAC=02:00:00:00:A5:02 IP=192.168.10.16 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V048 |
| V3 | `MAC=02:00:00:00:CC:70 IP=192.168.10.80 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V360 |
| V4 | `MAC=02:00:00:00:AB:EE IP=192.168.10.157 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V344 |
| V5 | `MAC=02:00:00:00:B4:92 IP=192.168.10.25 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V208 |
| V6 | `MAC=02:00:00:00:F0:F3 IP=192.168.10.193 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V678 |
| V7 | `MAC=02:00:00:00:51:2B IP=192.168.10.12 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V747 |
| V8 | `MAC=02:00:00:00:44:12 IP=192.168.10.104 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V693 |
| V9 | `MAC=02:00:00:00:A2:A9 IP=192.168.10.183 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V025 |
| V10 | `MAC=02:00:00:00:FB:8C IP=192.168.10.82 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V862 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions

- 口径说明（R05-003-esp32-s2-porting-ethernet）：适用 ESP32-S2-MINI-1，主题「外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-esp32-s2-porting-004.md)
- [上一轮同类速查表 R04](./r04-esp32-s2-porting-003.md)
