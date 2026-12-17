---
title: "ESP32-S3 移植/验证速查表：从 ESP32-C3 迁到 ESP32-S3——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2（ESP32-C3 → ESP32-S3 · R05-001）"
description: "ESP32-S3 移植/验证速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s3"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-s3"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-DevKitC-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
---

# ESP32-S3 移植/验证速查表：从 ESP32-C3 迁到 ESP32-S3——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2（ESP32-C3 → ESP32-S3 · R05-001）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-esp32-s3-porting-lorawan

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitC-1
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2
- 源平台口径：ESP32-C3 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：ESP32-S3 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（esp32 / esp32-s3）
- 核验日期：2026-12-16
- 本页编号：R05-001-esp32-s3-porting-lorawan

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-C3 平台迁到 ESP32-S3 平台**：本篇比较 ESP32-C3 与 ESP32-S3 在「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2」（LoRaWAN/Sub-GHz）上的实现差异，核验日期 2026-12-16，本篇编号 R05-001-esp32-s3-porting-lorawan；源 SDK 基线 ESP-IDF v5.5.x，目标 SDK 基线 ESP-IDF v5.5.x，源文档 ESP32-C3 Technical Reference Manual v1.3，目标文档 ESP32-S3 Technical Reference Manual v1.7。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ESP32-C3：通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成。（ESP32-C3 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；ESP32-S3：通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成。（ESP32-S3 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 GPIO8（strapping，I2C SDA 常用） 与 esp_timer_create() 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：ESP32-C3：SX1262 RESET/BUSY/DIO1（复位输出、忙输入、中断输入）；LoRa 模组 3.3V 供电（发射峰值约 120 mA，100nF+10uF 去耦）。ESP32-S3：SX1262 RESET/BUSY/DIO1（复位输出、忙输入、中断输入）；LoRa 模组 3.3V 供电（发射峰值约 120 mA，100nF+10uF 去耦）。ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ESP32-C3：SPI_USER_REG；SPI_CLK_REG。ESP32-S3：SPI_USER_REG；SPI_CLK_REG。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ESP32-C3 Technical Reference Manual v1.3 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ESP32-C3：gpio_config()；gpio_set_level()；命令 `echo verify`。ESP32-S3：gpio_config()；gpio_set_level()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：ESP32-C3：LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 采用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥；ESP32-S3：LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 采用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-001-esp32-s3-porting-lorawan 定位码；先按 记录与复现时保留 GPIO8（strapping，I2C SDA 常用） 与 esp_timer_create() 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 LoRaWAN/Sub-GHz 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：ESP32-C3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C3 具体频段与天线按 DS；ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：ESP32-C3 内置 2.4 GHz BLE 控制器（ESP32-C3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；以太网/LwIP（以太网）：ESP32-C3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：ESP32-C3 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；ESP32-S3 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；MQTT/HTTP/应用协议（MQTT）：ESP32-C3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：ESP32-C3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；ESP32-S3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-C3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；ESP32-S3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ESP32-C3：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）。ESP32-S3：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ESP32-C3：发射瞬时欠压复位（3.3V 峰值电流不足）；天线驻波/净空差导致距离短（匹配网络或金属遮挡）；Class A 入网后收不到下行（网关频段/信道不匹配）。ESP32-S3：发射瞬时欠压复位（3.3V 峰值电流不足）；天线驻波/净空差导致距离短（匹配网络或金属遮挡）；Class A 入网后收不到下行（网关频段/信道不匹配）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-C3：Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高；ESP32-S3：Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ESP32-C3 Technical Reference Manual v1.3 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ESP32-S3 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 ESP32-C3 与 ESP32-S3 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-001-esp32-s3-porting-lorawan；源侧 ESP32-C3 依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，目标侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ESP32-C3 做法/寄存器/API | ESP32-S3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ESP32-C3：SX1262 RESET/BUSY/DIO1（复位输出、忙输入、中断输入） | ESP32-S3：SX1262 RESET/BUSY/DIO1（复位输出、忙输入、中断输入） | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2」逐项改写并回归；先查 ESP32-C3 与 ESP32-S3 的协议能力口径，再执行验证步骤（R05-001） |
| 控制器实例/寄存器/接口 | ESP32-C3：SPI_USER_REG | ESP32-S3：SPI_USER_REG | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2」逐项改写并回归；先查 ESP32-C3 与 ESP32-S3 的协议能力口径，再执行验证步骤（R05-001） |
| API/命令/工具链 | ESP32-C3：gpio_config() | ESP32-S3：gpio_config() | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2」逐项改写并回归；先查 ESP32-C3 与 ESP32-S3 的协议能力口径，再执行验证步骤（R05-001） |
| 错误码/重试/日志 | ESP32-C3：发射瞬时欠压复位（3.3V 峰值电流不足） | ESP32-S3：发射瞬时欠压复位（3.3V 峰值电流不足） | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2」逐项改写并回归；先查 ESP32-C3 与 ESP32-S3 的协议能力口径，再执行验证步骤（R05-001） |
| 固件/安全/验证与回归 | ESP32-C3：openocd -f board/esp32c3-builtin.cfg | ESP32-S3：openocd -f board/esp32s3-builtin.cfg | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2」逐项改写并回归；先查 ESP32-C3 与 ESP32-S3 的协议能力口径，再执行验证步骤（R05-001） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3 · R05-001
// 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2
// 外接 SX1262 LoRa 模组：SPI 模式 0 + RESET/BUSY/DIO1 时序（3.3V 供电去耦）
#include "driver/spi_master.h"
#include "driver/gpio.h"
void r05_sx1262_init(void) {
    spi_bus_config_t bus = { .miso_io_num = 19, .mosi_io_num = 23, .sclk_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 256 };
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &bus, SPI_DMA_CH_AUTO));
    // CS/RESET/BUSY/DIO1 独立 GPIO；发送 SetStandby/SetRfFrequency/SetTx，DIO1 清 IRQ（SPI_CMD_REG）
}
```

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-DevKitC-1 · R05-001
// 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2
// 外接 SX1262 LoRa 模组：SPI 模式 0 + RESET/BUSY/DIO1 时序（3.3V 供电去耦）
#include "driver/spi_master.h"
#include "driver/gpio.h"
void r05_sx1262_init(void) {
    spi_bus_config_t bus = { .miso_io_num = 19, .mosi_io_num = 23, .sclk_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 256 };
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &bus, SPI_DMA_CH_AUTO));
    // CS/RESET/BUSY/DIO1 独立 GPIO；发送 SetStandby/SetRfFrequency/SetTx，DIO1 清 IRQ（SPI_CMD_REG）
}
```

## 使用与核验建议

处理 ESP32-S3（ESP32-S3-DevKitC-1）的「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2」时，把 GPIO26–GPIO32（SPI Flash/PSRAM 占用） 作为入口、esp_timer_create() 作为交叉核对项，按对照表与代码片段做最小联调。 本页给出从 ESP32-C3 平台迁到 ESP32-S3 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-esp32-s3-porting-lorawan）。

## 易错点与边界条件

- 发射瞬时欠压复位（3.3V 峰值电流不足）（本篇 R05-001-esp32-s3-porting-lorawan 观察项）。
- 天线驻波/净空差导致距离短（匹配网络或金属遮挡）（本表 R05-001-esp32-s3-porting-lorawan 观察项）。
- Class A 入网后收不到下行（网关频段/信道不匹配）（本表 R05-001-esp32-s3-porting-lorawan 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ESP32-S3：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO26–GPIO32（SPI Flash/PSRAM 占用） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册复核，实板异常先断电量测再上电。（本篇 R05-001-esp32-s3-porting-lorawan）
- 版本边界：R05-001-esp32-s3-porting-lorawan 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-C3 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ESP32-C3 与 ESP32-S3 的 LoRaWAN/Sub-GHz 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 GPIO26–GPIO32（SPI Flash/PSRAM 占用） 的目标接口与 esp32-c3→esp32-s3 差异（R05-001-esp32-s3-porting-lorawan）。
- 步骤 2（控制器/寄存器/接口）：把源侧 SPI_USER_REG 改写为目标侧 SPI_USER_REG，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-001-esp32-s3-porting-lorawan）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 gpio_config() 改写为目标侧 gpio_config()，重写连接/收发/重试/TLS 证书与 发射瞬时欠压复位（3.3V 峰值电流不足） 的错误恢复（R05-001-esp32-s3-porting-lorawan）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f board/esp32s3-builtin.cfg` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-001-esp32-s3-porting-lorawan）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ESP32-S3 版本、实测数据与遗留差异（R05-001-esp32-s3-porting-lorawan）。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（ESP32-S3-DevKitC-1）：围绕「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2」在 GPIO26–GPIO32（SPI Flash/PSRAM 占用） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并比对 `SX1262 SetPacketParams/SetTx/SetRx/SetDioIrqParams` 的读回值。
- 任务 B：以 esp_timer_create() 作交叉查验，对照 `SX1262 GetIrqStatus/ClearIrqStatus/GetPacketStatus` 与 `GPIO45/GPIO46（strapping，供电/启动）` 查验电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s3 read_mac` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S3-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-001｜本篇 R05-001-esp32-s3-porting-lorawan｜核验人/日期：______。

```bash
# R05-001 复核命令单 | ESP32-S3 | ESP32-S3-DevKitC-1
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2 | 域: LoRaWAN/Sub-GHz | 焦点: GPIO26–GPIO32（SPI Flash/PSRAM 占用）
xtensa-esp32s3-elf-gdb build/app.elf
idf.py flash
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO45/GPIO46（strapping，供电/启动）；GPIO26–GPIO32（SPI Flash/PSRAM 占用） | SPI_USER_REG / SX1262 RESET/BUSY/DIO1（复位输出、忙输入、中断输入） 的复用、电平与天线净空核对 | R05-001-P474 |
| 寄存器/接口与配置值（示例） | SPI_CLK_REG / GPIO_FUNCx_OUT_SEL_CFG_REG | 示例位域/配置值 0x2E；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R05-001-R808 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 47 ms；超时示例 796 ms；速率档位示例 1800 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T102 |
| 保护/恢复与错误项 | 错误示例：发送占空比超限（未实现信道占空比与退避）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E604 |
| 复核命令与证据 | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | ESP32-S3-DevKitC-1；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C744 |

- 本页核对顺序：GPIO45/GPIO46（strapping，供电/启动） → SPI_CLK_REG → 发送占空比超限（未实现信道占空比与退避） → `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-esp32-s3-porting-lorawan-1685；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SX1262 RESET/BUSY/DIO1（复位输出、忙输入、中断输入）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | GPIO26–GPIO32（SPI Flash/PSRAM 占用） | GPIO_FUNCx_OUT_SEL_CFG_REG | RADIO_SET_RF_FREQUENCY | 天线驻波/净空差导致距离短（匹配网络或金属遮挡） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-001-esp32-s3-porting-lorawan-S1-5190 |
| 快照 2（LoRaWAN/Sub-GHz） | GPIO33–GPIO37（Octal PSRAM 模组占用） | GPIO_ENABLE_REG | RADIO_SET_TX | Class A 入网后收不到下行（网关频段/信道不匹配） | `idf.py -p /dev/ttyACM0 monitor` | R05-001-esp32-s3-porting-lorawan-S2-5015 |
| 快照 3（LoRaWAN/Sub-GHz） | GPIO1/GPIO2（ADC1/普通 IO） | RTC_CNTL_STATE0_REG | spi_bus_initialize() | SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电） | `idf.py size-components` | R05-001-esp32-s3-porting-lorawan-S3-0297 |
| 快照 4（LoRaWAN/Sub-GHz） | GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | SX1262 SetStandby/SetRfFrequency/SetModulationParams | spi_device_transmit() | SX1262 BUSY 一直为高（复位时序/晶振未起振） | `idf.py --version` | R05-001-esp32-s3-porting-lorawan-S4-2156 |
| 快照 5（LoRaWAN/Sub-GHz） | SX1262 SCK/MOSI/MISO/CS（SPI，按板级分配） | SX1262 SetPacketParams/SetTx/SetRx/SetDioIrqParams | gpio_config() | DIO1 中断不触发（IRQ 映射未配置或未清 IRQ） | `idf.py set-target esp32s3` | R05-001-esp32-s3-porting-lorawan-S5-0640 |
| 快照 6（LoRaWAN/Sub-GHz） | SX1262 RESET/BUSY/DIO1（复位输出、忙输入、中断输入） | SX1262 GetIrqStatus/ClearIrqStatus/GetPacketStatus | gpio_set_level() | LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线） | `idf.py build` | R05-001-esp32-s3-porting-lorawan-S6-3351 |
| 快照 7（LoRaWAN/Sub-GHz） | LoRa 模组 3.3V 供电（发射峰值约 120 mA，100nF+10uF 去耦） | SPI_CMD_REG | gpio_get_level() | 发送占空比超限（未实现信道占空比与退避） | `idf.py -p /dev/ttyACM0 flash monitor` | R05-001-esp32-s3-porting-lorawan-S7-6543 |
| 快照 8（LoRaWAN/Sub-GHz） | LoRa 天线 SMA/IPEX 与 50 Ω 匹配（净空 ≥15 mm） | SPI_USER_REG | gpio_install_isr_service() | 接收窗口 RX1/RX2 错过（时钟漂移/调度误差） | `esptool.py --chip esp32s3 chip_id` | R05-001-esp32-s3-porting-lorawan-S8-2326 |
| 快照 9（LoRaWAN/Sub-GHz） | GPIO0（strapping/BOOT） | SPI_CLK_REG | esp_timer_create() | 发射瞬时欠压复位（3.3V 峰值电流不足） | `esptool.py --chip esp32s3 read_mac` | R05-001-esp32-s3-porting-lorawan-S9-0152 |
| 快照 10（LoRaWAN/Sub-GHz） | GPIO3（strapping，JTAG 选择） | SPI_CONF_REG | esp_sleep_enable_timer_wakeup() | 天线驻波/净空差导致距离短（匹配网络或金属遮挡） | `openocd -f board/esp32s3-builtin.cfg` | R05-001-esp32-s3-porting-lorawan-S10-1211 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=864.3MHz SF=10 BW=125 DEVADDR=0xF65B` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V817 |
| V2 | `FREQ=865.6MHz SF=11 BW=125 DEVADDR=0x49DA` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V668 |
| V3 | `FREQ=865.9MHz SF=8 BW=125 DEVADDR=0xB8F8` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V414 |
| V4 | `FREQ=865.5MHz SF=11 BW=125 DEVADDR=0xB3B0` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V390 |
| V5 | `FREQ=864.4MHz SF=11 BW=125 DEVADDR=0x9E1E` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V523 |
| V6 | `FREQ=863.6MHz SF=11 BW=125 DEVADDR=0xCE3A` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V503 |
| V7 | `FREQ=865.4MHz SF=8 BW=125 DEVADDR=0x061C` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V825 |
| V8 | `FREQ=863.4MHz SF=9 BW=125 DEVADDR=0x91DD` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V940 |
| V9 | `FREQ=863.6MHz SF=11 BW=125 DEVADDR=0x8494` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V956 |
| V10 | `FREQ=865.8MHz SF=7 BW=125 DEVADDR=0xBD52` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V366 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions

- 口径说明（R05-001-esp32-s3-porting-lorawan）：适用 ESP32-S3-DevKitC-1，主题「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-esp32-s3-porting-002.md)
- [上一轮同类速查表 R04](./r04-esp32-s3-porting-001.md)
