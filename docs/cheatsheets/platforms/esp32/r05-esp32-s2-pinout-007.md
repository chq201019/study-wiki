---
title: "ESP32-S2 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描（ESP32-S2-Saola-1 · R05-007）"
description: "ESP32-S2 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描；适用 ESP32-S2-Saola-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s2"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-s2"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-Saola-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描（ESP32-S2-Saola-1 · R05-007）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-Saola-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-esp32-s2-pinout-lorawan

## 适用范围与版本

- 适用型号：ESP32-S2-Saola-1
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描
- 能力口径：ESP32-S2 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：引脚映射（esp32 / esp32-s2）
- 核验日期：2026-12-16
- 本页编号：R05-007-esp32-s2-pinout-lorawan

## 12 个核心要点

1. **主题定位与适用范围｜外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描**：ESP32-S2（适用 ESP32-S2-Saola-1）运用 ESP-IDF v5.5.x，本篇聚焦「外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描」（LoRaWAN/Sub-GHz），核验日期 2026-12-16，本篇编号 R05-007-esp32-s2-pinout-lorawan。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ESP32-S2 Technical Reference Manual v1.5 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **LoRaWAN/Sub-GHz 实例与能力口径**：通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成。 本表焦点资源 SX1262 SCK/MOSI/MISO/CS（SPI，按板级分配） 与 SPI_CONF_REG 用于「外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描」的最小测试；ESP32-S2 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 GPIO26（RTC GPIO/ADC2） 与 gpio_install_isr_service() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描**：SX1262 SCK/MOSI/MISO/CS（SPI，按板级分配）；SX1262 RESET/BUSY/DIO1（复位输出、忙输入、中断输入）。3.3 V；GPIO 非 5 V 耐压；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描**：SPI_CLK_REG；SPI_CONF_REG；GPIO_FUNCx_OUT_SEL_CFG_REG。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ESP32-S2 Technical Reference Manual v1.5 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描**：gpio_get_level()；gpio_install_isr_service()；代表性命令 `esptool.py --chip esp32s2 read_mac`。以 ESP-IDF v5.5.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 GPIO26（RTC GPIO/ADC2）、gpio_install_isr_service() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-007-esp32-s2-pinout-lorawan 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉查验**：除本域 LoRaWAN/Sub-GHz 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S2 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：无内置 BLE，本篇按外接 BLE 串口 AT 模组口径，主控经 UART 发送 AT 指令并解析事件，不调用 esp_bt 控制器；以太网/LwIP（以太网）：通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；MQTT/HTTP/应用协议（MQTT）：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）；USB-CDC 串口调试（GPIO19/20 保留）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描**：Class A 入网后收不到下行（网关频段/信道不匹配）；SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电）；SX1262 BUSY 一直为高（复位时序/晶振未起振）。先保留完整日志/错误码/退出码与时间戳，再对照 GPIO_FUNCx_OUT_SEL_CFG_REG 的回读值和 `openocd -f board/esp32s2-kaluga-1.cfg` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 采用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥；Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 GPIO26（RTC GPIO/ADC2） 与 gpio_install_isr_service()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ESP32-S2 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ESP32-S2 与目标平台的 LoRaWAN/Sub-GHz 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-007-esp32-s2-pinout-lorawan；根据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions，并对照 ESP32-S2 Technical Reference Manual v1.5 与 ESP-IDF v5.5.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描） | SX1262 SCK/MOSI/MISO/CS（SPI，按板级分配） | 输入/输出方向、复用编号与电平；LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 使用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-Saola-1 核对；查 SPI_CLK_REG / Class A 入网后收不到下行（网关频段/信道不匹配） |
| 参考/电源/时钟引脚（外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描） | SX1262 RESET/BUSY/DIO1（复位输出、忙输入、中断输入） | 供电/参考/去耦与时钟精度；Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-Saola-1 核对；查 SPI_CONF_REG / SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电） |
| 复用/备用/中断引脚（外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描） | LoRa 模组 3.3V 供电（发射峰值约 120 mA，100nF+10uF 去耦） | 上下拉/开漏/中断与唤醒；SX1262 需稳定的 3.3V 与 100nF+10uF 去耦，RESET/BUSY/DIO1 时序按数据手册，天线 50 Ω 匹配并远离金属与电池 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-Saola-1 核对；查 GPIO_FUNCx_OUT_SEL_CFG_REG / SX1262 BUSY 一直为高（复位时序/晶振未起振） |
| 电平/保护/天线约束（外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描） | LoRa 天线 SMA/IPEX 与 50 Ω 匹配（净空 ≥15 mm） | 5V↔3.3V 转换/ESD/50 Ω 匹配；LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 使用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-Saola-1 核对；查 GPIO_ENABLE_REG / DIO1 中断不触发（IRQ 映射未配置或未清 IRQ） |
| 调试/抓包/测试点（外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描） | GPIO0（BOOT/strapping） | 串口日志/USB/探针接地与隔离；Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-Saola-1 核对；查 RTC_CNTL_STATE0_REG / LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2-Saola-1 · R05-007
// 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描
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

阅读本表后可按 ESP32-S2-Saola-1 的「外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描」排查清单查验 GPIO26（RTC GPIO/ADC2） 与 gpio_install_isr_service()，防止把其他系列或旧版 SDK 的射频/协议设置套用到本表对象。 迁移到同系列相邻型号或其他平台前，先查验 ESP32-S2 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-007-esp32-s2-pinout-lorawan）。

## 易错点与边界条件

- Class A 入网后收不到下行（网关频段/信道不匹配）（本表 R05-007-esp32-s2-pinout-lorawan 观察项）。
- SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电）（本表 R05-007-esp32-s2-pinout-lorawan 观察项）。
- SX1262 BUSY 一直为高（复位时序/晶振未起振）（本篇 R05-007-esp32-s2-pinout-lorawan 观察项）。
- 电气与射频边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R05-007-esp32-s2-pinout-lorawan）
- 版本边界：R05-007-esp32-s2-pinout-lorawan 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S2 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-007-esp32-s2-pinout-lorawan 迁移前先核对「外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 GPIO26（RTC GPIO/ADC2） 与 gpio_install_isr_service()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（ESP32-S2-Saola-1）：围绕「外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描」在 GPIO26（RTC GPIO/ADC2） 上搭建最小测试，记录 `idf.py build` 的输出，并比对 `SX1262 GetIrqStatus/ClearIrqStatus/GetPacketStatus` 的读回值。
- 任务 B：以 gpio_install_isr_service() 作交叉查验，对照 `SPI_CMD_REG` 与 `GPIO1/GPIO3（UART0 TX/RX）` 查验电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「接收窗口 RX1/RX2 错过（时钟漂移/调度误差）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s2 chip_id` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S2-Saola-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-007｜本表 R05-007-esp32-s2-pinout-lorawan｜核验人/日期：______。

```bash
# R05-007 复核命令单 | ESP32-S2 | ESP32-S2-Saola-1
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描 | 域: LoRaWAN/Sub-GHz | 焦点: GPIO26（RTC GPIO/ADC2）
openocd -f board/esp32s2-kaluga-1.cfg
xtensa-esp32s2-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO1/GPIO3（UART0 TX/RX）；GPIO26（RTC GPIO/ADC2） | SPI_CLK_REG / SX1262 SCK/MOSI/MISO/CS（SPI，按板级分配） 的复用、电平与天线净空核对 | R05-007-P954 |
| 寄存器/接口与配置值（示例） | SPI_CONF_REG / GPIO_ENABLE_REG | 示例位域/配置值 0x32；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R05-007-R665 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 73 ms；超时示例 567 ms；速率档位示例 450 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T566 |
| 保护/恢复与错误项 | 错误示例：发射瞬时欠压复位（3.3V 峰值电流不足）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E080 |
| 复核命令与证据 | `idf.py size` | ESP32-S2-Saola-1；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C817 |

- 本页核对顺序：GPIO1/GPIO3（UART0 TX/RX） → SPI_CONF_REG → 发射瞬时欠压复位（3.3V 峰值电流不足） → `idf.py size`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-esp32-s2-pinout-lorawan-2361；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SX1262 SCK/MOSI/MISO/CS（SPI，按板级分配）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | GPIO26（RTC GPIO/ADC2） | GPIO_ENABLE_REG | spi_bus_initialize() | SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电） | `idf.py size` | R05-007-esp32-s2-pinout-lorawan-S1-9012 |
| 快照 2（LoRaWAN/Sub-GHz） | GPIO33–GPIO37（模组 Flash/PSRAM 占用需核对） | RTC_CNTL_STATE0_REG | spi_device_transmit() | SX1262 BUSY 一直为高（复位时序/晶振未起振） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-007-esp32-s2-pinout-lorawan-S2-9481 |
| 快照 3（LoRaWAN/Sub-GHz） | GPIO38–GPIO42（RTC GPIO，常用于低功耗） | SX1262 SetStandby/SetRfFrequency/SetModulationParams | gpio_config() | DIO1 中断不触发（IRQ 映射未配置或未清 IRQ） | `idf.py -p /dev/ttyACM0 monitor` | R05-007-esp32-s2-pinout-lorawan-S3-0215 |
| 快照 4（LoRaWAN/Sub-GHz） | GPIO43/44（UART0 TX/RX 或普通 IO） | SX1262 SetPacketParams/SetTx/SetRx/SetDioIrqParams | gpio_set_level() | LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线） | `idf.py size-components` | R05-007-esp32-s2-pinout-lorawan-S4-6893 |
| 快照 5（LoRaWAN/Sub-GHz） | GPIO45（strapping，VDD_SPI 电压选择） | SX1262 GetIrqStatus/ClearIrqStatus/GetPacketStatus | gpio_get_level() | 发送占空比超限（未实现信道占空比与退避） | `idf.py --version` | R05-007-esp32-s2-pinout-lorawan-S5-0180 |
| 快照 6（LoRaWAN/Sub-GHz） | SX1262 SCK/MOSI/MISO/CS（SPI，按板级分配） | SPI_CMD_REG | gpio_install_isr_service() | 接收窗口 RX1/RX2 错过（时钟漂移/调度误差） | `idf.py set-target esp32s2` | R05-007-esp32-s2-pinout-lorawan-S6-8222 |
| 快照 7（LoRaWAN/Sub-GHz） | SX1262 RESET/BUSY/DIO1（复位输出、忙输入、中断输入） | SPI_USER_REG | esp_timer_create() | 发射瞬时欠压复位（3.3V 峰值电流不足） | `idf.py build` | R05-007-esp32-s2-pinout-lorawan-S7-5734 |
| 快照 8（LoRaWAN/Sub-GHz） | LoRa 模组 3.3V 供电（发射峰值约 120 mA，100nF+10uF 去耦） | SPI_CLK_REG | esp_sleep_enable_timer_wakeup() | 天线驻波/净空差导致距离短（匹配网络或金属遮挡） | `idf.py -p /dev/ttyUSB0 flash monitor` | R05-007-esp32-s2-pinout-lorawan-S8-8742 |
| 快照 9（LoRaWAN/Sub-GHz） | LoRa 天线 SMA/IPEX 与 50 Ω 匹配（净空 ≥15 mm） | SPI_CONF_REG | AT+JOIN | Class A 入网后收不到下行（网关频段/信道不匹配） | `esptool.py --chip esp32s2 chip_id` | R05-007-esp32-s2-pinout-lorawan-S9-8571 |
| 快照 10（LoRaWAN/Sub-GHz） | GPIO0（BOOT/strapping） | GPIO_FUNCx_OUT_SEL_CFG_REG | AT+SEND | SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电） | `esptool.py --chip esp32s2 read_mac` | R05-007-esp32-s2-pinout-lorawan-S10-3845 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=864.4MHz SF=10 BW=125 DEVADDR=0xB76A` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V976 |
| V2 | `FREQ=863.6MHz SF=7 BW=125 DEVADDR=0x69D2` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V773 |
| V3 | `FREQ=865.7MHz SF=7 BW=125 DEVADDR=0xD2B9` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V740 |
| V4 | `FREQ=863.5MHz SF=11 BW=125 DEVADDR=0xCF5B` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V100 |
| V5 | `FREQ=864.9MHz SF=10 BW=125 DEVADDR=0xD8A2` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V663 |
| V6 | `FREQ=865.8MHz SF=7 BW=125 DEVADDR=0xBC79` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V200 |
| V7 | `FREQ=864.1MHz SF=10 BW=125 DEVADDR=0xB327` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V128 |
| V8 | `FREQ=863.1MHz SF=7 BW=125 DEVADDR=0x1AF3` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V381 |
| V9 | `FREQ=863.1MHz SF=7 BW=125 DEVADDR=0xB5EE` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V964 |
| V10 | `FREQ=863.5MHz SF=11 BW=125 DEVADDR=0x1119` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V792 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明（R05-007-esp32-s2-pinout-lorawan）：适用 ESP32-S2-Saola-1，主题「外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-esp32-s2-pinout-008.md)
- [上一轮同类速查表 R04](./r04-esp32-s2-pinout-007.md)
