---
title: "nRF52 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描（nRF52832-DK · R05-013）"
description: "nRF52 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf52"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf52"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52832-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描（nRF52832-DK · R05-013）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-013 ｜ **本页**：R05-013-nrf52-wiring-lorawan

## 适用范围与版本

- 适用型号：nRF52832-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描
- 能力口径：nRF52 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：模块接线（nrf / nrf52）
- 核验日期：2026-12-16
- 本页编号：R05-013-nrf52-wiring-lorawan

## 12 个核心要点

1. **主题定位与适用范围｜外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描**：nRF52（适用 nRF52832-DK）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本篇聚焦「外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描」（LoRaWAN/Sub-GHz），核验日期 2026-12-16，本表编号 R05-013-nrf52-wiring-lorawan。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 nRF52840 Product Specification v1.11 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **LoRaWAN/Sub-GHz 实例与能力口径**：无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估。 本篇焦点资源 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 与 SPIM0 数据与事务（按 Zephyr SPI API） 用于「外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描」的最小测试；nRF52 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；写代码前先锁定 P0.13–P0.16（LED/按键/DK 外设） 与 发射瞬时欠压复位（3.3V 峰值电流不足） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描**：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）；P0.11（按钮/普通 IO 常用）。1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描**：SPIM0 CONFIG/ORC/ENABLE（接 SX1262）；SPIM0 数据与事务（按 Zephyr SPI API）；GPIOTE/GPIO CS/RESET/BUSY/DIO1。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描**：gpio_pin_set()；gpio_pin_interrupt_configure()；代表性命令 `west flash --runner nrfjprog`。以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 P0.13–P0.16（LED/按键/DK 外设）、发射瞬时欠压复位（3.3V 峰值电流不足） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-013-nrf52-wiring-lorawan 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉比对**：除本域 LoRaWAN/Sub-GHz 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：当前型号/板卡无片内 802.15.4（nRF52832/52810 仅 BLE），Thread/Zigbee 按 UART/SPI 外接 802.15.4 模组或外部边界路由器口径；主控用 Zephyr UARTE/SPIM 与 GPIO 解析 AT/自定义帧，不声称片上 Thread 射频；MQTT/HTTP/应用协议（MQTT）：无内置 Thread 网络接口的型号/板卡，MQTT/HTTP 经 UARTE 外接 ESP-AT 网关执行 AT+MQTT* 指令，主控不运行 IP 协议栈；若采用 nRF52840/52833 的 802.15.4，可按 NCS OpenThread + Zephyr MQTT 原生方案实现；TLS/DTLS/安全连接（TLS）：无 Thread 网络接口时由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL"），主控负责时间同步、证书槽位设定与重试；nRF52840/52833 若采用 OpenThread + Zephyr mbedTLS，则按 NCS 的 tls_credential_add/mbedTLS 方案设定；TCP/UDP/IP/网络调试（TCP/UDP）：无内置 Thread 网络接口时经 UARTE 外接 ESP-AT 网关承载 TCP/UDP/HTTP，主控实现 AT 命令队列、+IPD 解析、超时重连；或采用 nRF52840/52833 的 OpenThread + Zephyr socket 原生路径（按 NCS 设定）。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：W5500 SPI 以太网模块（SPIM + CS/INT）；ESP-AT Wi-Fi 模组（UARTE TX/RX）；SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描**：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）；SX1262 BUSY 常高（复位时序/晶振/供电）；DIO1 中断未触发（IRQ 映射/GPIO 中断未清）。先保留完整日志/错误码/退出码与时间戳，再对照 GPIOTE/GPIO CS/RESET/BUSY/DIO1 的回读值和 `nrfjprog --ids` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：若用 AT 模组则通过 UARTE 发 AT+JOIN/AT+SEND 并按行解析事件，天线 50 Ω 匹配与净空按模组规格书；nRF 主控外接 SX1262 时 SPIM 模式 0、先低时钟测试状态，RESET/BUSY/DIO1 用 GPIO/中断并按数据手册时序。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 P0.13–P0.16（LED/按键/DK 外设） 与 发射瞬时欠压复位（3.3V 峰值电流不足）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 nRF52 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 nRF52 与目标平台的 LoRaWAN/Sub-GHz 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-013-nrf52-wiring-lorawan；根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| W5500 SPI 以太网模块（SPIM + CS/INT） | 模块供电/共地：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | 射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；若用 AT 模组则通过 UARTE 发 AT+JOIN/AT+SEND 并按行解析事件，天线 50 Ω 匹配与净空按模组规格书 | 先断电量线再上电；SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）；适配 nRF52832-DK 电平与天线净空 |
| ESP-AT Wi-Fi 模组（UARTE TX/RX） | 主信号/总线接线：P0.11（按钮/普通 IO 常用） | nRF52（nRF52832-DK） 无片内 Sub-GHz 射频，本表按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；nRF 主控外接 SX1262 时 SPIM 模式 0、先低时钟验证状态，RESET/BUSY/DIO1 用 GPIO/中断并按数据手册时序 | 先断电量线再上电；SX1262 BUSY 常高（复位时序/晶振/供电）；适配 nRF52832-DK 电平与天线净空 |
| SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1） | 时钟/控制/中断线：P0.13–P0.16（LED/按键/DK 外设） | 射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；低功耗时用 RTC/TIMER 调度 RX1/RX2 窗口，发射前确认 3.3V 供电与去耦余量 | 先断电量线再上电；DIO1 中断未触发（IRQ 映射/GPIO 中断未清）；适配 nRF52832-DK 电平与天线净空 |
| NFC 天线（NFC1/NFC2，按型号/参考设计） | 上拉/电平/隔离/保护：P0.17–P0.20（P0.18 RESET 复用） | nRF52（nRF52832-DK） 无片内 Sub-GHz 射频，本表按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；LoRaWAN 按地区频段与占空比运行，OTAA 入网保存会话，Class A 遵循上行后开窗 | 先断电量线再上电；LoRaWAN Join 失败（频段/AppKey/网关/天线）；适配 nRF52832-DK 电平与天线净空 |
| nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号） | 测量/抓包/验证点：P0.22–P0.27（SPI/I2C/TWIM 常用） | 射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；若用 AT 模组则通过 UARTE 发 AT+JOIN/AT+SEND 并按行解析事件，天线 50 Ω 匹配与净空按模组规格书 | 先断电量线再上电；发送占空比超限或 RX1/RX2 错过（定时器误差）；适配 nRF52832-DK 电平与天线净空 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · nRF52832-DK · R05-013
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
#include <zephyr/kernel.h>
#include <zephyr/device.h>
#include <zephyr/drivers/uart.h>
#include <string.h>
static void r05_at_send(const struct device *dev, const char *s) {
    while (*s) { uart_poll_out(dev, *s++); }
}
void r05_uart_at(void) {
    const struct device *uart = DEVICE_DT_GET(DT_NODELABEL(uart0));
    if (!device_is_ready(uart)) return;
    r05_at_send(uart, "AT+JOIN\r\n");
    // 解析 OK/ERROR/事件，模组 EN/STATE 接 GPIO；接口与引脚见 SPIM0 CONFIG/ORC/ENABLE（接 SX1262）
}
```

## 使用与核验建议

处理 nRF52（nRF52832-DK）的「外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描」时，把 P0.13–P0.16（LED/按键/DK 外设） 作为入口、发射瞬时欠压复位（3.3V 峰值电流不足） 作为交叉排查项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先比对 nRF52 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-013 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-013-nrf52-wiring-lorawan）。

## 易错点与边界条件

- SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）（本表 R05-013-nrf52-wiring-lorawan 观察项）。
- SX1262 BUSY 常高（复位时序/晶振/供电）（本篇 R05-013-nrf52-wiring-lorawan 观察项）。
- DIO1 中断未触发（IRQ 映射/GPIO 中断未清）（本篇 R05-013-nrf52-wiring-lorawan 观察项）。
- 电气与射频边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-013-nrf52-wiring-lorawan）
- 版本边界：R05-013-nrf52-wiring-lorawan 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-013-nrf52-wiring-lorawan 迁移前先核对「外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 P0.13–P0.16（LED/按键/DK 外设） 与 发射瞬时欠压复位（3.3V 峰值电流不足）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-013）

- 任务 A（nRF52832-DK）：围绕「外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描」在 P0.13–P0.16（LED/按键/DK 外设） 上搭建最小复验，记录 `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` 的输出，并复核 `SX1262 SetPaConfig/SetPacketParams/SetModulationParams` 的读回值。
- 任务 B：以 发射瞬时欠压复位（3.3V 峰值电流不足） 作交叉核对，对照 `SPIM0 CONFIG/ORC/ENABLE（接 SX1262）` 与 `射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池）` 核对电平、天线/射频与协议状态标志，记录 R05-013 实测数据与日志。
- 任务 C：构造「天线驻波/净空差导致距离短」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-013｜本篇 R05-013-nrf52-wiring-lorawan｜核验人/日期：______。

```bash
# R05-013 复核命令单 | nRF52 | nRF52832-DK
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描 | 域: LoRaWAN/Sub-GHz | 焦点: P0.13–P0.16（LED/按键/DK 外设）
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
echo 'verify R05-013 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）；P0.13–P0.16（LED/按键/DK 外设） | SPIM0 CONFIG/ORC/ENABLE（接 SX1262） / P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 的复用、电平与天线净空核对 | R05-013-P891 |
| 寄存器/接口与配置值（示例） | SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令 / SX1262 SetPaConfig/SetPacketParams/SetModulationParams | 示例位域/配置值 0x5C；按 nRF52840 Product Specification v1.11 读回 | R05-013-R809 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 96 ms；超时示例 1137 ms；速率档位示例 2000 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-013-T050 |
| 保护/恢复与错误项 | 错误示例：SX1262 BUSY 常高（复位时序/晶振/供电）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-013-E296 |
| 复核命令与证据 | `nrfjprog --ids` | nRF52832-DK；保留日志/抓包/波形/寄存器读回与版本 | R05-013-C606 |

- 本页核对顺序：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） → SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令 → SX1262 BUSY 常高（复位时序/晶振/供电） → `nrfjprog --ids`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-013-nrf52-wiring-lorawan-0385；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | SPIM0 数据与事务（按 Zephyr SPI API） | gpio_pin_configure() | 发射瞬时欠压复位（3.3V 峰值电流不足） | `west flash --runner nrfjprog` | R05-013-nrf52-wiring-lorawan-S1-4436 |
| 快照 2（LoRaWAN/Sub-GHz） | P0.02（AIN0，SAADC 输入） | GPIOTE/GPIO CS/RESET/BUSY/DIO1 | gpio_pin_set() | 天线驻波/净空差导致距离短 | `nrfjprog --ids` | R05-013-nrf52-wiring-lorawan-S2-0337 |
| 快照 3（LoRaWAN/Sub-GHz） | P0.05–P0.08（GPIOTE/普通 IO） | CLOCK HFCLK 与低功耗时钟 | gpio_pin_interrupt_configure() | UARTE AT 模组响应解析错（CRLF/超时/缓冲） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | R05-013-nrf52-wiring-lorawan-S3-8188 |
| 快照 4（LoRaWAN/Sub-GHz） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | RTC0/TIMER0 或低功耗时基（接收窗口调度） | k_sem_take() | SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `nrfutil device list` | R05-013-nrf52-wiring-lorawan-S4-9160 |
| 快照 5（LoRaWAN/Sub-GHz） | P0.11（按钮/普通 IO 常用） | SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令 | k_sleep() | SX1262 BUSY 常高（复位时序/晶振/供电） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | R05-013-nrf52-wiring-lorawan-S5-9583 |
| 快照 6（LoRaWAN/Sub-GHz） | P0.13–P0.16（LED/按键/DK 外设） | SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus | AT+JOIN | DIO1 中断未触发（IRQ 映射/GPIO 中断未清） | `west build -t menuconfig` | R05-013-nrf52-wiring-lorawan-S6-6473 |
| 快照 7（LoRaWAN/Sub-GHz） | P0.17–P0.20（P0.18 RESET 复用） | SX1262 SetPaConfig/SetPacketParams/SetModulationParams | AT+SEND | LoRaWAN Join 失败（频段/AppKey/网关/天线） | `west build -p always` | R05-013-nrf52-wiring-lorawan-S7-9105 |
| 快照 8（LoRaWAN/Sub-GHz） | P0.22–P0.27（SPI/I2C/TWIM 常用） | SPIM0 CONFIG/ORC/ENABLE（接 SX1262） | RADIO_SET_STANDBY | 发送占空比超限或 RX1/RX2 错过（定时器误差） | `west flash --erase` | R05-013-nrf52-wiring-lorawan-S8-0161 |
| 快照 9（LoRaWAN/Sub-GHz） | 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | SPIM0 数据与事务（按 Zephyr SPI API） | RADIO_SET_RF_FREQUENCY | 发射瞬时欠压复位（3.3V 峰值电流不足） | `nrfjprog --eraseall` | R05-013-nrf52-wiring-lorawan-S9-6633 |
| 快照 10（LoRaWAN/Sub-GHz） | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | GPIOTE/GPIO CS/RESET/BUSY/DIO1 | spi_write() | 天线驻波/净空差导致距离短 | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-013-nrf52-wiring-lorawan-S10-1169 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=864.1MHz SF=7 BW=125 DEVADDR=0x0EAA` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-013-V181 |
| V2 | `FREQ=863.4MHz SF=7 BW=125 DEVADDR=0x7C14` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-013-V414 |
| V3 | `FREQ=863.2MHz SF=7 BW=125 DEVADDR=0x3C4D` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-013-V364 |
| V4 | `FREQ=864.7MHz SF=8 BW=125 DEVADDR=0xB849` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-013-V939 |
| V5 | `FREQ=863.6MHz SF=9 BW=125 DEVADDR=0xA054` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-013-V350 |
| V6 | `FREQ=865.8MHz SF=8 BW=125 DEVADDR=0x089C` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-013-V948 |
| V7 | `FREQ=864.8MHz SF=9 BW=125 DEVADDR=0x11B9` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-013-V138 |
| V8 | `FREQ=864.6MHz SF=9 BW=125 DEVADDR=0xAFB5` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-013-V038 |
| V9 | `FREQ=865.2MHz SF=9 BW=125 DEVADDR=0x9E9D` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-013-V018 |
| V10 | `FREQ=864.2MHz SF=10 BW=125 DEVADDR=0xFAD3` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-013-V952 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R05-013-nrf52-wiring-lorawan）：适用 nRF52832-DK，主题「外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-nrf52-wiring-001.md)
- [上一轮同类速查表 R04](./r04-nrf52-wiring-013.md)
