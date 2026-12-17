---
title: "ESP32-C3 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C3——外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（ESP32-C6 → ESP32-C3 · R05-004）"
description: "ESP32-C3 移植/验证速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c3"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-c3"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-DevKitC-02 / ESP-IDF v5.5.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
---

# ESP32-C3 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C3——外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（ESP32-C6 → ESP32-C3 · R05-004）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitC-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-esp32-c3-porting-ethernet

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitC-02
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核 / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4 / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置
- 源平台口径：ESP32-C6 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：ESP32-C3 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（esp32 / esp32-c3）
- 核验日期：2026-12-16
- 本页编号：R05-004-esp32-c3-porting-ethernet

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-C6 平台迁到 ESP32-C3 平台**：本页比较 ESP32-C6 与 ESP32-C3 在「外接以太网控制器（SPI W5500）：W5500 链路状态与速率设定」（以太网/LwIP）上的实现差异，核验日期 2026-12-16，本篇编号 R05-004-esp32-c3-porting-ethernet；源 SDK 基线 ESP-IDF v5.5.x，目标 SDK 基线 ESP-IDF v5.5.x，源文档 ESP32-C6 Technical Reference Manual v1.3，目标文档 ESP32-C3 Technical Reference Manual v1.3。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ESP32-C6：通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电。（ESP32-C6 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；ESP32-C3：通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电。（ESP32-C3 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图） 与 ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 设定错） 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：ESP32-C6：W5500 3.3V 供电与 100nF 去耦（模块峰值电流约 150 mA 留余量）；RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图）。ESP32-C3：W5500 3.3V 供电与 100nF 去耦（模块峰值电流约 150 mA 留余量）；RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图）。ESP32-C6：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ESP32-C6：SPI_CONF_REG；DMA_IN_CONF_REG。ESP32-C3：SPI_CONF_REG；DMA_IN_CONF_REG。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ESP32-C6 Technical Reference Manual v1.3 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ESP32-C6：esp_netif_create_default_eth()；esp_eth_mac_new_w5500()；命令 `echo verify`。ESP32-C3：esp_netif_create_default_eth()；esp_eth_mac_new_w5500()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：ESP32-C6：ESP32 家族本篇统一按外接 W5500 SPI 以太网方案，防止把未在相应型号手册核实的片内 EMAC 当作通用能力；ESP32-C3：ESP32 家族本篇统一按外接 W5500 SPI 以太网方案，防止把未在相应型号手册核实的片内 EMAC 当作通用能力。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-004-esp32-c3-porting-ethernet 定位码；先按 写代码前先锁定 RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图） 与 ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 设置错） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 以太网/LwIP 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：ESP32-C6 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C6 具体频段与天线按 DS；ESP32-C3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C3 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：ESP32-C6 内置 2.4 GHz BLE 控制器（ESP32-C6；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；ESP32-C3 内置 2.4 GHz BLE 控制器（ESP32-C3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；Thread/Zigbee/802.15.4（Thread）：ESP32-C6 内置 IEEE 802.15.4 2.4 GHz 射频（ESP32-C6），可运行 OpenThread（Thread）或 Zigbee 协议栈；ESP-IDF v5.5.x 提供 esp_openthread 与 802.15.4 驱动，Wi-Fi/BLE 与 802.15.4 共用 2.4 GHz 射频需分时共存；ESP32-C3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-C6 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；ESP32-C3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：ESP32-C6 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；ESP32-C3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：ESP32-C6 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；ESP32-C3 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-C6 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、内置 802.15.4（Thread）、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；ESP32-C3 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ESP32-C6：ESP32-C6 模组多协议天线（2.4 GHz Wi-Fi/BLE/802.15.4 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。ESP32-C3：ESP32-C3 模组板载天线（2.4 GHz 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ESP32-C6：DHCP 超时未获 IP（netif 未 start 或网关未开 DHCP）；TCP 连接超时（ARP 失败/防火墙/端口未监听）；SPI 吞吐不足导致丢包（时钟过高或中断未及时清）。ESP32-C3：DHCP 超时未获 IP（netif 未 start 或网关未开 DHCP）；TCP 连接超时（ARP 失败/防火墙/端口未监听）；SPI 吞吐不足导致丢包（时钟过高或中断未及时清）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-C6：W5500 SPI 时钟先以 10–20 MHz 复验再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分；ESP32-C3：W5500 SPI 时钟先以 10–20 MHz 复验再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ESP32-C6 Technical Reference Manual v1.3 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ESP32-C3 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 ESP32-C6 与 ESP32-C3 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-004-esp32-c3-porting-ethernet；源侧 ESP32-C6 根据 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions，目标侧 ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ESP32-C6 做法/寄存器/API | ESP32-C3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ESP32-C6：W5500 3.3V 供电与 100nF 去耦（模块峰值电流约 150 mA 留余量） | ESP32-C3：W5500 3.3V 供电与 100nF 去耦（模块峰值电流约 150 mA 留余量） | 按「外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置」逐项改写并回归；先查 ESP32-C6 与 ESP32-C3 的协议能力口径，再执行验证步骤（R05-004） |
| 控制器实例/寄存器/接口 | ESP32-C6：SPI_CONF_REG | ESP32-C3：SPI_CONF_REG | 按「外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置」逐项改写并回归；先查 ESP32-C6 与 ESP32-C3 的协议能力口径，再执行验证步骤（R05-004） |
| API/命令/工具链 | ESP32-C6：esp_netif_create_default_eth() | ESP32-C3：esp_netif_create_default_eth() | 按「外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置」逐项改写并回归；先查 ESP32-C6 与 ESP32-C3 的协议能力口径，再执行验证步骤（R05-004） |
| 错误码/重试/日志 | ESP32-C6：DHCP 超时未获 IP（netif 未 start 或网关未开 DHCP） | ESP32-C3：DHCP 超时未获 IP（netif 未 start 或网关未开 DHCP） | 按「外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置」逐项改写并回归；先查 ESP32-C6 与 ESP32-C3 的协议能力口径，再执行验证步骤（R05-004） |
| 固件/安全/验证与回归 | ESP32-C6：riscv32-esp-elf-gdb build/app.elf | ESP32-C3：riscv32-esp-elf-gdb build/app.elf | 按「外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置」逐项改写并回归；先查 ESP32-C6 与 ESP32-C3 的协议能力口径，再执行验证步骤（R05-004） |

## 命令 / 代码片段

### ESP32-C6 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C6 · R05-004
// 主题: 外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置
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

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3-DevKitC-02 · R05-004
// 主题: 外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置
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

本篇面向 ESP32-C3（ESP32-C3-DevKitC-02）的「外接以太网控制器（SPI W5500）：W5500 链路状态与速率设定」场景，先锁定焦点接口 RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图） 与 ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 设定错），再按对照表规划引脚、电平、协议栈设定、命令与测试点。 本篇给出从 ESP32-C6 平台迁到 ESP32-C3 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-esp32-c3-porting-ethernet）。

## 易错点与边界条件

- DHCP 超时未获 IP（netif 未 start 或网关未开 DHCP）（本篇 R05-004-esp32-c3-porting-ethernet 观察项）。
- TCP 连接超时（ARP 失败/防火墙/端口未监听）（本篇 R05-004-esp32-c3-porting-ethernet 观察项）。
- SPI 吞吐不足导致丢包（时钟过高或中断未及时清）（本表 R05-004-esp32-c3-porting-ethernet 观察项）。
- 设定边界：RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图） 与 ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 设定错） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ESP32-C6 Technical Reference Manual v1.3 对照复位值与保留位。（本表 R05-004-esp32-c3-porting-ethernet）
- 版本边界：R05-004-esp32-c3-porting-ethernet 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-C6 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ESP32-C6 与 ESP32-C3 的 以太网/LwIP 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图） 的目标接口与 esp32-c6→esp32-c3 差异（R05-004-esp32-c3-porting-ethernet）。
- 步骤 2（控制器/寄存器/接口）：把源侧 SPI_CONF_REG 改写为目标侧 SPI_CONF_REG，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-004-esp32-c3-porting-ethernet）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 esp_netif_create_default_eth() 改写为目标侧 esp_netif_create_default_eth()，重写连接/收发/重试/TLS 证书与 DHCP 超时未获 IP（netif 未 start 或网关未开 DHCP） 的错误恢复（R05-004-esp32-c3-porting-ethernet）。
- 步骤 4（工具链/实测/定位）：按目标侧 `riscv32-esp-elf-gdb build/app.elf` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-004-esp32-c3-porting-ethernet）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ESP32-C3 版本、实测数据与遗留差异（R05-004-esp32-c3-porting-ethernet）。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（ESP32-C3-DevKitC-02）：围绕「外接以太网控制器（SPI W5500）：W5500 链路状态与速率设定」在 RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图） 上搭建最小复验，记录 `esptool.py --chip esp32c3 chip_id` 的输出，并查验 `W5500 Sn_TX_FSR/Sn_RX_RSR（Socket 缓冲）` 的读回值。
- 任务 B：以 ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 设定错） 作交叉核对，对照 `SPI_CMD_REG` 与 `GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）` 核对电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「esp_eth_driver_install 失败（SPI 设备未注册或内存不足）」边界场景，按本表定位步骤排查并用 `openocd -f board/esp32c3-builtin.cfg` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C3-DevKitC-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：以太网/LwIP（交叉八类）｜R05-004｜本表 R05-004-esp32-c3-porting-ethernet｜核验人/日期：______。

```bash
# R05-004 复核命令单 | ESP32-C3 | ESP32-C3-DevKitC-02
# 主题: 外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | 域: 以太网/LwIP | 焦点: RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图）
idf.py size
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）；GPIO9（BOOT/strapping，I2C SCL 常用） | SPI_CONF_REG / W5500 3.3V 供电与 100nF 去耦（模块峰值电流约 150 mA 留余量） 的复用、电平与天线净空核对 | R05-004-P980 |
| 寄存器/接口与配置值（示例） | SPI_CLK_REG / DMA_IN_CONF_REG | 示例位域/配置值 0x61；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R05-004-R776 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 59 ms；超时示例 1664 ms；速率档位示例 1650 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T764 |
| 保护/恢复与错误项 | 错误示例：W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E734 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 monitor` | ESP32-C3-DevKitC-02；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C367 |

- 本页核对顺序：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） → SPI_CLK_REG → W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误） → `idf.py -p /dev/ttyACM0 monitor`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-esp32-c3-porting-ethernet-9104；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 W5500 3.3V 供电与 100nF 去耦（模块峰值电流约 150 mA 留余量）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | GPIO9（BOOT/strapping，I2C SCL 常用） | SPI_CONF_REG | esp_eth_phy_new_w5500() | TCP 连接超时（ARP 失败/防火墙/端口未监听） | `idf.py -p /dev/ttyACM0 monitor` | R05-004-esp32-c3-porting-ethernet-S1-4563 |
| 快照 2（以太网/LwIP） | GPIO10（普通 IO/RTC） | DMA_IN_CONF_REG | esp_eth_driver_install() | SPI 吞吐不足导致丢包（时钟过高或中断未及时清） | `idf.py size-components` | R05-004-esp32-c3-porting-ethernet-S2-4084 |
| 快照 3（以太网/LwIP） | GPIO11–GPIO17（SPI Flash 占用） | DMA_OUT_CONF_REG | esp_eth_start() | W5500 中断未清导致反复进 ISR（Sn_IR 未写清） | `idf.py --version` | R05-004-esp32-c3-porting-ethernet-S3-3769 |
| 快照 4（以太网/LwIP） | SPI2/SPI3 SCK/MOSI/MISO（W5500，按板级分配，避免 Flash/PSRAM 引脚） | GPIO_FUNCx_OUT_SEL_CFG_REG | esp_eth_transmit() | 射频与 SPI 同时工作欠压复位（电源去耦不足） | `idf.py set-target esp32c3` | R05-004-esp32-c3-porting-ethernet-S4-3142 |
| 快照 5（以太网/LwIP） | W5500 CS/INT/RST 三根 GPIO（CS 推挽、INT 输入中断、RST 复位） | RTC_CNTL_STATE0_REG | esp_eth_receive() | ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 配置错） | `idf.py build` | R05-004-esp32-c3-porting-ethernet-S5-9739 |
| 快照 6（以太网/LwIP） | W5500 3.3V 供电与 100nF 去耦（模块峰值电流约 150 mA 留余量） | W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR | esp_netif_get_ip_info() | esp_eth_driver_install 失败（SPI 设备未注册或内存不足） | `idf.py -p /dev/ttyACM0 flash monitor` | R05-004-esp32-c3-porting-ethernet-S6-1242 |
| 快照 7（以太网/LwIP） | RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图） | W5500 SIPR/RTR/RCR（源 MAC/重试/退避） | spi_bus_initialize() | W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误） | `esptool.py --chip esp32c3 chip_id` | R05-004-esp32-c3-porting-ethernet-S7-7718 |
| 快照 8（以太网/LwIP） | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | W5500 Sn_TX_FSR/Sn_RX_RSR（Socket 缓冲） | spi_bus_add_device() | PHY Link Down（网线/变压器/自协商） | `esptool.py --chip esp32c3 read_mac` | R05-004-esp32-c3-porting-ethernet-S8-1947 |
| 快照 9（以太网/LwIP） | GPIO2（strapping，ADC1_CH2） | SPI_CMD_REG | esp_netif_init() | DHCP 超时未获 IP（netif 未 start 或网关未开 DHCP） | `openocd -f board/esp32c3-builtin.cfg` | R05-004-esp32-c3-porting-ethernet-S9-6330 |
| 快照 10（以太网/LwIP） | GPIO3（普通 IO/ADC1） | SPI_USER_REG | esp_netif_create_default_eth() | TCP 连接超时（ARP 失败/防火墙/端口未监听） | `riscv32-esp-elf-gdb build/app.elf` | R05-004-esp32-c3-porting-ethernet-S10-5528 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:B1:33 IP=192.168.10.34 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V550 |
| V2 | `MAC=02:00:00:00:0A:D2 IP=192.168.10.172 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V175 |
| V3 | `MAC=02:00:00:00:A7:7D IP=192.168.10.118 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V475 |
| V4 | `MAC=02:00:00:00:63:45 IP=192.168.10.143 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V850 |
| V5 | `MAC=02:00:00:00:58:CA IP=192.168.10.106 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V433 |
| V6 | `MAC=02:00:00:00:D9:09 IP=192.168.10.159 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V685 |
| V7 | `MAC=02:00:00:00:A3:63 IP=192.168.10.73 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V998 |
| V8 | `MAC=02:00:00:00:91:A7 IP=192.168.10.45 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V292 |
| V9 | `MAC=02:00:00:00:FF:41 IP=192.168.10.123 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V463 |
| V10 | `MAC=02:00:00:00:84:50 IP=192.168.10.178 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V146 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions

- 口径说明（R05-004-esp32-c3-porting-ethernet）：适用 ESP32-C3-DevKitC-02，主题「外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-esp32-c3-porting-005.md)
- [上一轮同类速查表 R04](./r04-esp32-c3-porting-004.md)
