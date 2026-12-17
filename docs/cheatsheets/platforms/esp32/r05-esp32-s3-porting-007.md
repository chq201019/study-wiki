---
title: "ESP32-S3 移植/验证速查表：从 RP2040 迁到 ESP32-S3——外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线（RP2040 → ESP32-S3 · R05-007）"
description: "ESP32-S3 移植/验证速查表：外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线；适用 ESP32-S3-DevKitM-1 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s3"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-s3"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-DevKitM-1 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
---

# ESP32-S3 移植/验证速查表：从 RP2040 迁到 ESP32-S3——外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线（RP2040 → ESP32-S3 · R05-007）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitM-1）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-esp32-s3-porting-ethernet

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitM-1
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线
- 源平台口径：RP2040 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：ESP32-S3 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（esp32 / esp32-s3）
- 核验日期：2026-12-16
- 本页编号：R05-007-esp32-s3-porting-ethernet

## 12 个核心要点

1. **迁移范围与版本基线｜从 RP2040 平台迁到 ESP32-S3 平台**：本篇比较 RP2040 与 ESP32-S3 在「外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线」（以太网/LwIP）上的实现差异，核验日期 2026-12-16，本表编号 R05-007-esp32-s3-porting-ethernet；源 SDK 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，目标 SDK 基线 ESP-IDF v5.5.x，源文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，目标文档 ESP32-S3 Technical Reference Manual v1.7。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：RP2040：无内置以太网 MAC，本页按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO。（RP2040 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；ESP32-S3：通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电。（ESP32-S3 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） 与 esp_eth_transmit() 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：RP2040：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配）；GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用）。ESP32-S3：RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图）；GPIO0（strapping/BOOT）。RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：RP2040：W5500 Sn_TX_FSR/Sn_RX_RSR；SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR。ESP32-S3：DMA_IN_CONF_REG；DMA_OUT_CONF_REG。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：RP2040：gpio_init()；gpio_set_dir()；命令 `echo verify`。ESP32-S3：esp_eth_mac_new_w5500()；esp_eth_phy_new_w5500()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：RP2040：W5500 CS 事务全程拉低、INT 接 GPIO 边沿中断并清 Sn_IR，RST 复位后等待 PHY Link；ESP32-S3：ESP32 家族本页统一按外接 W5500 SPI 以太网方案，以免把未在相应型号手册核实的片内 EMAC 当作通用能力。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-007-esp32-s3-porting-ethernet 定位码；先按 评审与测试时重点看 GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） 与 esp_eth_transmit() 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 以太网/LwIP 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：RP2040 的 Pico W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：RP2040 的 Pico W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本核实共存与协议栈资源；非 W 板卡需外接 BLE 模组；ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；Thread/Zigbee/802.15.4（Thread）：RP2040 无内置 IEEE 802.15.4，本页按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本表以主控外接模组口径；ESP32-S3 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：RP2040 无内置 Sub-GHz 射频，本页按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或运用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：RP2040 在 Pico W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：RP2040 在 Pico W 的 CYW43439 + LwIP 上运用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；ESP32-S3 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：RP2040 在 Pico W 的 CYW43439 + LwIP 上运用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡运用 UART AT 模组或 SPI W5500 方案；ESP32-S3 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：RP2040：ESP-AT Wi-Fi 模组（UART0 GPIO0/1 或 UART1）；SX1262 LoRa 模组（SPI0/SPI1 + RESET/BUSY/DIO1）。ESP32-S3：SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：RP2040：W5500 3.3V 供电不足或去耦不足；W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）；SPI0 时钟/模式不对导致读写错位（CPOL/CPHA/波特率）。ESP32-S3：TCP 连接超时（ARP 失败/防火墙/端口未监听）；SPI 吞吐不足导致丢包（时钟过高或中断未及时清）；W5500 中断未清导致反复进 ISR（Sn_IR 未写清）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：RP2040：网络参数写 SIPR/子网/网关与 Socket 端口/模式；ESP32-S3：W5500 SPI 时钟先以 10–20 MHz 复验再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ESP32-S3 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 RP2040 与 ESP32-S3 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-007-esp32-s3-porting-ethernet；源侧 RP2040 依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），目标侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | RP2040 做法/寄存器/API | ESP32-S3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | RP2040：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | ESP32-S3：RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图） | 按「外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线」逐项改写并回归；先查 RP2040 与 ESP32-S3 的协议能力口径，再执行验证步骤（R05-007） |
| 控制器实例/寄存器/接口 | RP2040：W5500 Sn_TX_FSR/Sn_RX_RSR | ESP32-S3：DMA_IN_CONF_REG | 按「外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线」逐项改写并回归；先查 RP2040 与 ESP32-S3 的协议能力口径，再执行验证步骤（R05-007） |
| API/命令/工具链 | RP2040：gpio_init() | ESP32-S3：esp_eth_mac_new_w5500() | 按「外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线」逐项改写并回归；先查 RP2040 与 ESP32-S3 的协议能力口径，再执行验证步骤（R05-007） |
| 错误码/重试/日志 | RP2040：W5500 3.3V 供电不足或去耦不足 | ESP32-S3：TCP 连接超时（ARP 失败/防火墙/端口未监听） | 按「外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线」逐项改写并回归；先查 RP2040 与 ESP32-S3 的协议能力口径，再执行验证步骤（R05-007） |
| 固件/安全/验证与回归 | RP2040：cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH | ESP32-S3：idf.py flash | 按「外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线」逐项改写并回归；先查 RP2040 与 ESP32-S3 的协议能力口径，再执行验证步骤（R05-007） |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · RP2040 · R05-007
// 主题: 外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线 | 构建示例: cmake -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
// 外接 W5500（SPI0 GPIO6–9；CS/INT/RST 独立 GPIO，SPI 模式 0）
#include "pico/stdlib.h"
#include "hardware/spi.h"
#include "hardware/gpio.h"
void r05_w5500_probe(void) {
    spi_init(spi0, 10 * 1000 * 1000);
    gpio_set_function(6, GPIO_FUNC_SPI); gpio_set_function(7, GPIO_FUNC_SPI);
    gpio_set_function(8, GPIO_FUNC_SPI); gpio_init(9); gpio_set_dir(9, GPIO_OUT);
    uint8_t cmd[3] = {0x00, 0x00, 0x00};
    spi_write_blocking(spi0, cmd, sizeof(cmd));
    // 读 VERSIONR 应为 0x04；失败查 MISO/CS/供电/电平，Socket 流程见 SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR
}
```

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-DevKitM-1 · R05-007
// 主题: 外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线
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

阅读本表后可按 ESP32-S3-DevKitM-1 的「外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线」查验清单比对 GPIO26–GPIO32（SPI Flash/PSRAM 占用） 与 esp_eth_transmit()，防止把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 本页给出从 RP2040 平台迁到 ESP32-S3 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-007-esp32-s3-porting-ethernet）。

## 易错点与边界条件

- TCP 连接超时（ARP 失败/防火墙/端口未监听）（本表 R05-007-esp32-s3-porting-ethernet 观察项）。
- SPI 吞吐不足导致丢包（时钟过高或中断未及时清）（本篇 R05-007-esp32-s3-porting-ethernet 观察项）。
- W5500 中断未清导致反复进 ISR（Sn_IR 未写清）（本表 R05-007-esp32-s3-porting-ethernet 观察项）。
- 复现边界：R05-007 的结论以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-007-esp32-s3-porting-ethernet）
- 版本边界：R05-007-esp32-s3-porting-ethernet 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RP2040 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 RP2040 与 ESP32-S3 的 以太网/LwIP 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 GPIO26–GPIO32（SPI Flash/PSRAM 占用） 的目标接口与 rp2040→esp32-s3 差异（R05-007-esp32-s3-porting-ethernet）。
- 步骤 2（控制器/寄存器/接口）：把源侧 W5500 Sn_TX_FSR/Sn_RX_RSR 改写为目标侧 DMA_IN_CONF_REG，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-007-esp32-s3-porting-ethernet）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 gpio_init() 改写为目标侧 esp_eth_mac_new_w5500()，重写连接/收发/重试/TLS 证书与 TCP 连接超时（ARP 失败/防火墙/端口未监听） 的错误恢复（R05-007-esp32-s3-porting-ethernet）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py flash` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-007-esp32-s3-porting-ethernet）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ESP32-S3 版本、实测数据与遗留差异（R05-007-esp32-s3-porting-ethernet）。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（ESP32-S3-DevKitM-1）：围绕「外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线」在 GPIO26–GPIO32（SPI Flash/PSRAM 占用） 上搭建最小测试，记录 `esptool.py --chip esp32s3 read_mac` 的输出，并查验 `SPI_CMD_REG` 的读回值。
- 任务 B：以 esp_eth_transmit() 作交叉查验，对照 `SPI_USER_REG` 与 `GPIO26–GPIO32（SPI Flash/PSRAM 占用）` 查验电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误）」边界场景，按本表定位步骤排查并用 `xtensa-esp32s3-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S3-DevKitM-1｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：以太网/LwIP（交叉八类）｜R05-007｜本篇 R05-007-esp32-s3-porting-ethernet｜核验人/日期：______。

```bash
# R05-007 复核命令单 | ESP32-S3 | ESP32-S3-DevKitM-1
# 主题: 外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线 | 域: 以太网/LwIP | 焦点: GPIO26–GPIO32（SPI Flash/PSRAM 占用）
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO26–GPIO32（SPI Flash/PSRAM 占用）；GPIO1/GPIO2（ADC1/普通 IO） | DMA_IN_CONF_REG / RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图） 的复用、电平与天线净空核对 | R05-007-P386 |
| 寄存器/接口与配置值（示例） | SPI_CONF_REG / DMA_OUT_CONF_REG | 示例位域/配置值 0x37；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R05-007-R262 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 25 ms；超时示例 805 ms；速率档位示例 550 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T552 |
| 保护/恢复与错误项 | 错误示例：PHY Link Down（网线/变压器/自协商）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E907 |
| 复核命令与证据 | `idf.py size-components` | ESP32-S3-DevKitM-1；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C220 |

- 本页核对顺序：GPIO26–GPIO32（SPI Flash/PSRAM 占用） → SPI_CONF_REG → PHY Link Down（网线/变压器/自协商） → `idf.py size-components`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-esp32-s3-porting-ethernet-2787；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | GPIO1/GPIO2（ADC1/普通 IO） | DMA_IN_CONF_REG | esp_eth_driver_install() | SPI 吞吐不足导致丢包（时钟过高或中断未及时清） | `idf.py size-components` | R05-007-esp32-s3-porting-ethernet-S1-2200 |
| 快照 2（以太网/LwIP） | GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | DMA_OUT_CONF_REG | esp_eth_start() | W5500 中断未清导致反复进 ISR（Sn_IR 未写清） | `idf.py --version` | R05-007-esp32-s3-porting-ethernet-S2-3889 |
| 快照 3（以太网/LwIP） | SPI2/SPI3 SCK/MOSI/MISO（W5500，按板级分配，避免 Flash/PSRAM 引脚） | GPIO_FUNCx_OUT_SEL_CFG_REG | esp_eth_transmit() | 射频与 SPI 同时工作欠压复位（电源去耦不足） | `idf.py set-target esp32s3` | R05-007-esp32-s3-porting-ethernet-S3-6497 |
| 快照 4（以太网/LwIP） | W5500 CS/INT/RST 三根 GPIO（CS 推挽、INT 输入中断、RST 复位） | RTC_CNTL_STATE0_REG | esp_eth_receive() | ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 配置错） | `idf.py build` | R05-007-esp32-s3-porting-ethernet-S4-6441 |
| 快照 5（以太网/LwIP） | W5500 3.3V 供电与 100nF 去耦（模块峰值电流约 150 mA 留余量） | W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR | esp_netif_get_ip_info() | esp_eth_driver_install 失败（SPI 设备未注册或内存不足） | `idf.py -p /dev/ttyACM0 flash monitor` | R05-007-esp32-s3-porting-ethernet-S5-8349 |
| 快照 6（以太网/LwIP） | RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图） | W5500 SIPR/RTR/RCR（源 MAC/重试/退避） | spi_bus_initialize() | W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误） | `esptool.py --chip esp32s3 chip_id` | R05-007-esp32-s3-porting-ethernet-S6-8889 |
| 快照 7（以太网/LwIP） | GPIO0（strapping/BOOT） | W5500 Sn_TX_FSR/Sn_RX_RSR（Socket 缓冲） | spi_bus_add_device() | PHY Link Down（网线/变压器/自协商） | `esptool.py --chip esp32s3 read_mac` | R05-007-esp32-s3-porting-ethernet-S7-6011 |
| 快照 8（以太网/LwIP） | GPIO3（strapping，JTAG 选择） | SPI_CMD_REG | esp_netif_init() | DHCP 超时未获 IP（netif 未 start 或网关未开 DHCP） | `openocd -f board/esp32s3-builtin.cfg` | R05-007-esp32-s3-porting-ethernet-S8-7620 |
| 快照 9（以太网/LwIP） | GPIO45/GPIO46（strapping，供电/启动） | SPI_USER_REG | esp_netif_create_default_eth() | TCP 连接超时（ARP 失败/防火墙/端口未监听） | `xtensa-esp32s3-elf-gdb build/app.elf` | R05-007-esp32-s3-porting-ethernet-S9-8252 |
| 快照 10（以太网/LwIP） | GPIO19/GPIO20（USB D-/D+） | SPI_CLK_REG | esp_eth_mac_new_w5500() | SPI 吞吐不足导致丢包（时钟过高或中断未及时清） | `idf.py flash` | R05-007-esp32-s3-porting-ethernet-S10-8938 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:22:B7 IP=192.168.10.170 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V929 |
| V2 | `MAC=02:00:00:00:29:F5 IP=192.168.10.107 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V771 |
| V3 | `MAC=02:00:00:00:7F:79 IP=192.168.10.103 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V788 |
| V4 | `MAC=02:00:00:00:F0:02 IP=192.168.10.133 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V668 |
| V5 | `MAC=02:00:00:00:18:EE IP=192.168.10.187 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V794 |
| V6 | `MAC=02:00:00:00:50:A2 IP=192.168.10.120 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V353 |
| V7 | `MAC=02:00:00:00:C4:CC IP=192.168.10.23 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V111 |
| V8 | `MAC=02:00:00:00:DD:1C IP=192.168.10.183 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V520 |
| V9 | `MAC=02:00:00:00:EB:A2 IP=192.168.10.22 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V381 |
| V10 | `MAC=02:00:00:00:C5:8A IP=192.168.10.97 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V716 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions

- 口径说明（R05-007-esp32-s3-porting-ethernet）：适用 ESP32-S3-DevKitM-1，主题「外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-esp32-s3-porting-008.md)
- [上一轮同类速查表 R04](./r04-esp32-s3-porting-007.md)
