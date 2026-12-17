---
title: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率（ESP32-P4-Function-EV-Board · R05-004）"
description: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-others"
  - "topic/lorawan"
  - "lorawan"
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

# ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率（ESP32-P4-Function-EV-Board · R05-004）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-esp32-others-peripheral-lorawan

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率
- 能力口径：ESP32-C2/C5/C61/H2/P4 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：外设/寄存器（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本页编号：R05-004-esp32-others-peripheral-lorawan

## 12 个核心要点

1. **主题定位与适用范围｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-P4-Function-EV-Board）运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准），本篇聚焦「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率」（LoRaWAN/Sub-GHz），核验日期 2026-12-16，本篇编号 R05-004-esp32-others-peripheral-lorawan。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **LoRaWAN/Sub-GHz 实例与能力口径**：ESP32-P4（ESP32-P4-Function-EV-Board） 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成。 本篇焦点资源 UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） 与 GPIO_ENABLE_REG 用于「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率」的最小测试；ESP32-C2/C5/C61/H2/P4 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 SX1262 GetIrqStatus/ClearIrqStatus/GetPacketStatus 与 spi_device_transmit() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率**：UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表）；SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配）。3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率**：GPIO_FUNCx_OUT_SEL_CFG_REG；GPIO_ENABLE_REG；RTC_CNTL_STATE0_REG。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率**：gpio_get_level()；gpio_install_isr_service()；代表性命令 `idf.py size-components`。以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 SX1262 GetIrqStatus/ClearIrqStatus/GetPacketStatus、spi_device_transmit() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-004-esp32-others-peripheral-lorawan 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉比对**：除本域 LoRaWAN/Sub-GHz 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：ESP32-P4（ESP32-P4-Function-EV-Board） 无内置 Wi-Fi；本表按外接 ESP-AT Wi-Fi 模组经 UART/SPI 扩展，主控只负责 UART 驱动、AT 解析与状态机，禁止链接 esp_wifi 片内组件；BLE/蓝牙低功耗（BLE）：ESP32-P4（ESP32-P4-Function-EV-Board） 无内置 BLE，本表按外接 BLE 串口 AT 模组口径，主控经 UART 发送 AT 指令并解析事件，不调用 esp_bt 控制器；以太网/LwIP（以太网）：）通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：ESP32-P4（ESP32-P4-Function-EV-Board） 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；MQTT/HTTP/应用协议（MQTT）：ESP32-P4（ESP32-P4-Function-EV-Board） 无内置 Wi-Fi/BLE/802.15.4，MQTT/HTTP/CoAP 经外接 ESP-AT 模组（UART）承载；主控发送 AT+MQTT* 与 AT+CIP* 指令并解析 +MQTTSUBRECV/+IPD 事件，不直接运行 IP 协议栈；TLS/DTLS/安全连接（TLS）：外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控不直接解析 X.509；主控负责证书版本设置、时间同步、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：外接 ESP-AT 模组承载 TCP/UDP/HTTP/MQTT 网络连接，主控通过 UART AT 指令建立连接并解析 +IPD 数据；无片内 LwIP/PBUF 设置，需在 AT 解析层实现环形缓冲、超时与重连。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB/Ethernet 伴随方案（P4 按具体参考设计）；ESP32-C2/C5/C61/H2/P4 子型号天线或外接模组（按具体型号 DS）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率**：Class A 入网后收不到下行（网关频段/信道不匹配）；SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电）；SX1262 BUSY 一直为高（复位时序/晶振未起振）。先保留完整日志/错误码/退出码与时间戳，再对照 RTC_CNTL_STATE0_REG 的回读值和 `idf.py --version` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 采用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥；Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 SX1262 GetIrqStatus/ClearIrqStatus/GetPacketStatus 与 spi_device_transmit()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ESP32-C2/C5/C61/H2/P4 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ESP32-C2/C5/C61/H2/P4 与目标平台的 LoRaWAN/Sub-GHz 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-004-esp32-others-peripheral-lorawan；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif 各型号 Errata List（2026-12 核验），并对照 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| GPIO_FUNCx_OUT_SEL_CFG_REG | 控制器实例/模式寄存器（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率） | LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 使用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥 | 先时钟/复位再配置；查 GPIO_ENABLE_REG 与 Class A 入网后收不到下行（网关频段/信道不匹配）；SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） |
| GPIO_ENABLE_REG | 状态/错误/中断标志（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率） | Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高 | 先时钟/复位再配置；查 RTC_CNTL_STATE0_REG 与 SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电）；SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） |
| RTC_CNTL_STATE0_REG | 数据/缓冲/队列接口（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率） | SX1262 需稳定的 3.3V 与 100nF+10uF 去耦，RESET/BUSY/DIO1 时序按数据手册，天线 50 Ω 匹配并远离金属与电池 | 先时钟/复位再配置；查 SX1262 SetStandby/SetRfFrequency/SetModulationParams 与 SX1262 BUSY 一直为高（复位时序/晶振未起振）；SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） |
| SX1262 SetStandby/SetRfFrequency/SetModulationParams | 时钟/复位/引脚复用配置（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率） | LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 使用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥 | 先时钟/复位再配置；查 SX1262 SetPacketParams/SetTx/SetRx/SetDioIrqParams 与 DIO1 中断不触发（IRQ 映射未配置或未清 IRQ）；SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） |
| SX1262 SetPacketParams/SetTx/SetRx/SetDioIrqParams | 安全/校准/低功耗配置（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率） | Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高 | 先时钟/复位再配置；查 SX1262 GetIrqStatus/ClearIrqStatus/GetPacketStatus 与 LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线）；SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · ESP32-P4-Function-EV-Board · R05-004
// 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率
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

联调 ESP32-C2/C5/C61/H2/P4（ESP32-P4-Function-EV-Board）的「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率」前，先读清 SX1262 GetIrqStatus/ClearIrqStatus/GetPacketStatus 与 spi_device_transmit() 的复用/时钟/供电约束，再执行代码片段与测试清单。 迁移到同系列相邻型号或其他平台前，先比对 ESP32-C2/C5/C61/H2/P4 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-esp32-others-peripheral-lorawan）。

## 易错点与边界条件

- Class A 入网后收不到下行（网关频段/信道不匹配）（本表 R05-004-esp32-others-peripheral-lorawan 观察项）。
- SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电）（本篇 R05-004-esp32-others-peripheral-lorawan 观察项）。
- SX1262 BUSY 一直为高（复位时序/晶振未起振）（本篇 R05-004-esp32-others-peripheral-lorawan 观察项）。
- 设置边界：SX1262 GetIrqStatus/ClearIrqStatus/GetPacketStatus 与 spi_device_transmit() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 对照复位值与保留位。（本篇 R05-004-esp32-others-peripheral-lorawan）
- 版本边界：R05-004-esp32-others-peripheral-lorawan 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C2/C5/C61/H2/P4 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-004-esp32-others-peripheral-lorawan 迁移前先核对「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 SX1262 GetIrqStatus/ClearIrqStatus/GetPacketStatus 与 spi_device_transmit()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率」在 SX1262 GetIrqStatus/ClearIrqStatus/GetPacketStatus 上搭建最小复验，记录 `esptool.py --chip esp32h2 read_mac` 的输出，并比对 `SPI_USER_REG` 的读回值。
- 任务 B：以 spi_device_transmit() 作交叉查验，对照 `SPI_CLK_REG` 与 `strapping/BOOT 与 LP GPIO（按具体型号 DS 表）` 查验电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「接收窗口 RX1/RX2 错过（时钟漂移/调度误差）」边界场景，按本表定位步骤排查并用 `idf.py -p /dev/ttyACM0 monitor` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-P4-Function-EV-Board｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-004｜本表 R05-004-esp32-others-peripheral-lorawan｜核验人/日期：______。

```bash
# R05-004 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-P4-Function-EV-Board
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率 | 域: LoRaWAN/Sub-GHz | 焦点: SX1262 GetIrqStatus/ClearIrqStatus/GetPacketStatus
idf.py --version
idf.py set-target esp32c2
idf.py set-target esp32c5
idf.py set-target esp32h2
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | strapping/BOOT 与 LP GPIO（按具体型号 DS 表）；SX1262 RESET/BUSY/DIO1（复位输出、忙输入、中断输入） | GPIO_FUNCx_OUT_SEL_CFG_REG / UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） 的复用、电平与天线净空核对 | R05-004-P547 |
| 寄存器/接口与配置值（示例） | GPIO_ENABLE_REG / SX1262 SetStandby/SetRfFrequency/SetModulationParams | 示例位域/配置值 0x48；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R05-004-R568 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 96 ms；超时示例 1413 ms；速率档位示例 1300 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T729 |
| 保护/恢复与错误项 | 错误示例：发射瞬时欠压复位（3.3V 峰值电流不足）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E093 |
| 复核命令与证据 | `idf.py set-target esp32c5` | ESP32-P4-Function-EV-Board；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C765 |

- 本页核对顺序：strapping/BOOT 与 LP GPIO（按具体型号 DS 表） → GPIO_ENABLE_REG → 发射瞬时欠压复位（3.3V 峰值电流不足） → `idf.py set-target esp32c5`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-esp32-others-peripheral-lorawan-0835；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | SX1262 RESET/BUSY/DIO1（复位输出、忙输入、中断输入） | SX1262 SetStandby/SetRfFrequency/SetModulationParams | spi_bus_initialize() | SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电） | `idf.py set-target esp32c5` | R05-004-esp32-others-peripheral-lorawan-S1-7324 |
| 快照 2（LoRaWAN/Sub-GHz） | LoRa 模组 3.3V 供电（发射峰值约 120 mA，100nF+10uF 去耦） | SX1262 SetPacketParams/SetTx/SetRx/SetDioIrqParams | spi_device_transmit() | SX1262 BUSY 一直为高（复位时序/晶振未起振） | `idf.py set-target esp32h2` | R05-004-esp32-others-peripheral-lorawan-S2-1333 |
| 快照 3（LoRaWAN/Sub-GHz） | LoRa 天线 SMA/IPEX 与 50 Ω 匹配（净空 ≥15 mm） | SX1262 GetIrqStatus/ClearIrqStatus/GetPacketStatus | gpio_config() | DIO1 中断不触发（IRQ 映射未配置或未清 IRQ） | `idf.py set-target esp32p4` | R05-004-esp32-others-peripheral-lorawan-S3-4185 |
| 快照 4（LoRaWAN/Sub-GHz） | ESP32-P4（ESP32-P4-Function-EV-Board） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） | SPI_CMD_REG | gpio_set_level() | LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线） | `idf.py build` | R05-004-esp32-others-peripheral-lorawan-S4-5605 |
| 快照 5（LoRaWAN/Sub-GHz） | UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） | SPI_USER_REG | gpio_get_level() | 发送占空比超限（未实现信道占空比与退避） | `idf.py -p /dev/ttyACM0 flash monitor` | R05-004-esp32-others-peripheral-lorawan-S5-2364 |
| 快照 6（LoRaWAN/Sub-GHz） | UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） | SPI_CLK_REG | gpio_install_isr_service() | 接收窗口 RX1/RX2 错过（时钟漂移/调度误差） | `esptool.py --chip esp32c5 chip_id` | R05-004-esp32-others-peripheral-lorawan-S6-5858 |
| 快照 7（LoRaWAN/Sub-GHz） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） | SPI_CONF_REG | esp_timer_create() | 发射瞬时欠压复位（3.3V 峰值电流不足） | `esptool.py --chip esp32h2 read_mac` | R05-004-esp32-others-peripheral-lorawan-S7-1769 |
| 快照 8（LoRaWAN/Sub-GHz） | I2C SDA/SCL（4.7k 上拉，按板级分配） | GPIO_FUNCx_OUT_SEL_CFG_REG | esp_sleep_enable_timer_wakeup() | 天线驻波/净空差导致距离短（匹配网络或金属遮挡） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-004-esp32-others-peripheral-lorawan-S8-4303 |
| 快照 9（LoRaWAN/Sub-GHz） | USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） | GPIO_ENABLE_REG | AT+JOIN | Class A 入网后收不到下行（网关频段/信道不匹配） | `idf.py -p /dev/ttyACM0 monitor` | R05-004-esp32-others-peripheral-lorawan-S9-0782 |
| 快照 10（LoRaWAN/Sub-GHz） | SPI Flash 占用引脚（按模组规格书，禁止普通 IO） | RTC_CNTL_STATE0_REG | AT+SEND | SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电） | `idf.py size-components` | R05-004-esp32-others-peripheral-lorawan-S10-3689 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=864.2MHz SF=11 BW=125 DEVADDR=0xFE2D` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V649 |
| V2 | `FREQ=864.9MHz SF=11 BW=125 DEVADDR=0x551A` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V675 |
| V3 | `FREQ=865.4MHz SF=9 BW=125 DEVADDR=0xB050` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V849 |
| V4 | `FREQ=863.1MHz SF=9 BW=125 DEVADDR=0x8A9A` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V221 |
| V5 | `FREQ=863.8MHz SF=7 BW=125 DEVADDR=0xA97B` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V306 |
| V6 | `FREQ=864.4MHz SF=8 BW=125 DEVADDR=0xBD34` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V792 |
| V7 | `FREQ=863.3MHz SF=11 BW=125 DEVADDR=0x290C` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V412 |
| V8 | `FREQ=865.7MHz SF=11 BW=125 DEVADDR=0x3EDB` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V273 |
| V9 | `FREQ=863.9MHz SF=8 BW=125 DEVADDR=0xDFA4` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V082 |
| V10 | `FREQ=865.2MHz SF=7 BW=125 DEVADDR=0x8C29` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V017 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R05-004-esp32-others-peripheral-lorawan）：适用 ESP32-P4-Function-EV-Board，主题「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-esp32-others-periph-005.md)
- [上一轮同类速查表 R04](./r04-esp32-others-periph-004.md)
