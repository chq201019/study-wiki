---
title: "nRF52 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽（nRF52832-DK · R05-001）"
description: "nRF52 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf52"
  - "topic/wifi"
  - "wifi"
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

# nRF52 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽（nRF52832-DK · R05-001）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-nrf52-wiring-wifi

## 适用范围与版本

- 适用型号：nRF52832-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽
- 能力口径：nRF52 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：模块接线（nrf / nrf52）
- 核验日期：2026-12-16
- 本页编号：R05-001-nrf52-wiring-wifi

## 12 个核心要点

1. **主题定位与适用范围｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽**：nRF52（适用 nRF52832-DK）采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽」（Wi-Fi/802.11），核验日期 2026-12-16，本篇编号 R05-001-nrf52-wiring-wifi。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 nRF52840 Product Specification v1.11 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Wi-Fi/802.11 实例与能力口径**：无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频。 本篇焦点资源 SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） 与 CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） 用于「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽」的最小复验；nRF52 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；调试时优先核实 P0.13–P0.16（LED/按键/DK 外设） 与 AT+CIFSR 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽**：SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择）；TWIM SDA/SCL（4.7k 上拉，按板级引脚选择）。1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽**：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS）；CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT）；POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽**：AT+CIFSR；AT+CIPSTART="TCP","host",port；代表性命令 `west build -b nrf52840dk/nrf52840 -p`。以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 P0.13–P0.16（LED/按键/DK 外设）、AT+CIFSR 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-001-nrf52-wiring-wifi 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉复核**：除本域 Wi-Fi/802.11 外，同页还需复核 BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：当前型号/板卡无片内 802.15.4（nRF52832/52810 仅 BLE），Thread/Zigbee 按 UART/SPI 外接 802.15.4 模组或外部边界路由器口径；主控用 Zephyr UARTE/SPIM 与 GPIO 解析 AT/自定义帧，不声称片上 Thread 射频；LoRaWAN/Sub-GHz（LoRaWAN）：无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：无内置 Thread 网络接口的型号/板卡，MQTT/HTTP 经 UARTE 外接 ESP-AT 网关执行 AT+MQTT* 指令，主控不运行 IP 协议栈；若采用 nRF52840/52833 的 802.15.4，可按 NCS OpenThread + Zephyr MQTT 原生方案实现；TLS/DTLS/安全连接（TLS）：无 Thread 网络接口时由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL"），主控负责时间同步、证书槽位设置与重试；nRF52840/52833 若采用 OpenThread + Zephyr mbedTLS，则按 NCS 的 tls_credential_add/mbedTLS 方案设置；TCP/UDP/IP/网络调试（TCP/UDP）：无内置 Thread 网络接口时经 UARTE 外接 ESP-AT 网关承载 TCP/UDP/HTTP，主控实现 AT 命令队列、+IPD 解析、超时重连；或采用 nRF52840/52833 的 OpenThread + Zephyr socket 原生路径（按 NCS 设置）。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：ESP-AT Wi-Fi 模组（UARTE TX/RX）；SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）；NFC 天线（NFC1/NFC2，按型号/参考设计）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽**：AT ERROR（命令集/CRLF 格式不匹配）；UARTE 接收溢出（未及时读 RXD 或缓冲不足）；ESP-AT 模组供电跌落（射频峰值电流）。先保留完整日志/错误码/退出码与时间戳，再对照 POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） 的回读值和 `west flash --runner nrfjprog` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：外接模组天线净空独立于 nRF 2.4 GHz 天线，防止相互遮挡；nRF 系列外接 ESP-AT 模组时 UARTE TX/RX 交叉共地，3.3V 电平直连，先查明 115200 8N1 下 AT 返回 OK。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 P0.13–P0.16（LED/按键/DK 外设） 与 AT+CIFSR。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 nRF52 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 nRF52 与目标平台的 Wi-Fi/802.11 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-001-nrf52-wiring-wifi；根据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验），并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP-AT Wi-Fi 模组（UARTE TX/RX） | 模块供电/共地：SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | nRF52 系列内置 2.4 GHz BLE 射频；外接模组天线净空独立于 nRF 2.4 GHz 天线，避免相互遮挡 | 先断电量线再上电；AT ERROR（命令集/CRLF 格式不匹配）；适配 nRF52832-DK 电平与天线净空 |
| SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1） | 主信号/总线接线：TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | nRF52（nRF52832-DK） 无片内 Wi-Fi，本表按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF 系列外接 ESP-AT 模组时 UARTE TX/RX 交叉共地，3.3V 电平直连，先确认 115200 8N1 下 AT 返回 OK | 先断电量线再上电；UARTE 接收溢出（未及时读 RXD 或缓冲不足）；适配 nRF52832-DK 电平与天线净空 |
| NFC 天线（NFC1/NFC2，按型号/参考设计） | 时钟/控制/中断线：GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | nRF52 系列内置 2.4 GHz BLE 射频；Zephyr 中用设备树 aliases/chosen 指定 uart 节点并检查 device_is_ready，AT 响应按行缓冲与超时解析 | 先断电量线再上电；ESP-AT 模组供电跌落（射频峰值电流）；适配 nRF52832-DK 电平与天线净空 |
| nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号） | 上拉/电平/隔离/保护：SWDIO/SWCLK（调试与烧录保留） | nRF52（nRF52832-DK） 无片内 Wi-Fi，本表按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；模组 EN 引脚按 RC 复位释放，供电留 500 mA 峰值余量并加 100nF+10uF | 先断电量线再上电；Zephyr 设备未就绪（device_is_ready 返回 false）；适配 nRF52832-DK 电平与天线净空 |
| W5500 SPI 以太网模块（SPIM + CS/INT） | 测量/抓包/验证点：VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | nRF52 系列内置 2.4 GHz BLE 射频；外接模组天线净空独立于 nRF 2.4 GHz 天线，避免相互遮挡 | 先断电量线再上电；模组 GPIO EN 未按时序释放导致不启动；适配 nRF52832-DK 电平与天线净空 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · nRF52832-DK · R05-001
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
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
    r05_at_send(uart, "AT+CWMODE=1\r\n");
    // 解析 OK/ERROR/事件，模组 EN/STATE 接 GPIO；接口与引脚见 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）
}
```

## 使用与核验建议

阅读本篇后可按 nRF52832-DK 的「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽」排查清单查验 P0.13–P0.16（LED/按键/DK 外设） 与 AT+CIFSR，以免把其他系列或旧版 SDK 的射频/协议设置套用到本篇对象。 迁移到同系列相邻型号或其他平台前，先查验 nRF52 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-001-nrf52-wiring-wifi）。

## 易错点与边界条件

- AT ERROR（命令集/CRLF 格式不匹配）（本篇 R05-001-nrf52-wiring-wifi 观察项）。
- UARTE 接收溢出（未及时读 RXD 或缓冲不足）（本篇 R05-001-nrf52-wiring-wifi 观察项）。
- ESP-AT 模组供电跌落（射频峰值电流）（本表 R05-001-nrf52-wiring-wifi 观察项）。
- 设置边界：P0.13–P0.16（LED/按键/DK 外设） 与 AT+CIFSR 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。（本篇 R05-001-nrf52-wiring-wifi）
- 版本边界：R05-001-nrf52-wiring-wifi 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-001-nrf52-wiring-wifi 迁移前先核对「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 P0.13–P0.16（LED/按键/DK 外设） 与 AT+CIFSR），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（nRF52832-DK）：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽」在 P0.13–P0.16（LED/按键/DK 外设） 上搭建最小测试，记录 `nrfjprog --eraseall` 的输出，并查验 `RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）` 的读回值。
- 任务 B：以 AT+CIFSR 作交叉核对，对照 `RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1）` 与 `外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）` 核对电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）」边界场景，按本表定位步骤排查并用 `minicom -D /dev/ttyACM0 -b 115200` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：Wi-Fi/802.11（交叉八类）｜R05-001｜本表 R05-001-nrf52-wiring-wifi｜核验人/日期：______。

```bash
# R05-001 复核命令单 | nRF52 | nRF52832-DK
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽 | 域: Wi-Fi/802.11 | 焦点: P0.13–P0.16（LED/按键/DK 外设）
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择）；GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） / SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） 的复用、电平与天线净空核对 | R05-001-P434 |
| 寄存器/接口与配置值（示例） | UARTE0 使能与波特率（ENABLE/BAUDRATE） / TWIM0 使能与地址（ENABLE/ADDRESS） | 示例位域/配置值 0x43；按 nRF52840 Product Specification v1.11 读回 | R05-001-R755 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 73 ms；超时示例 1708 ms；速率档位示例 750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T220 |
| 保护/恢复与错误项 | 错误示例：UARTE 接收溢出（未及时读 RXD 或缓冲不足）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E390 |
| 复核命令与证据 | `west flash --runner nrfjprog` | nRF52832-DK；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C841 |

- 本页核对顺序：SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） → UARTE0 使能与波特率（ENABLE/BAUDRATE） → UARTE 接收溢出（未及时读 RXD 或缓冲不足） → `west flash --runner nrfjprog`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-nrf52-wiring-wifi-1806；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | GPIOTE 通道配置（CONFIG[n]/OUT/IN） | uart_poll_out() | 5V TTL 直连 nRF GPIO 损坏引脚 | `west build -b nrf52840dk/nrf52840 -p` | R05-001-nrf52-wiring-wifi-S1-3790 |
| 快照 2（Wi-Fi/802.11） | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | uart_poll_in() | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `west flash --runner nrfjprog` | R05-001-nrf52-wiring-wifi-S2-5224 |
| 快照 3（Wi-Fi/802.11） | UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | device_is_ready() | UARTE 无响应（TX/RX 交叉、波特率、引脚或共地） | `nrfjprog --ids` | R05-001-nrf52-wiring-wifi-S3-4602 |
| 快照 4（Wi-Fi/802.11） | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | gpio_pin_configure() | AT ERROR（命令集/CRLF 格式不匹配） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | R05-001-nrf52-wiring-wifi-S4-3808 |
| 快照 5（Wi-Fi/802.11） | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | gpio_pin_set() | UARTE 接收溢出（未及时读 RXD 或缓冲不足） | `nrfutil device list` | R05-001-nrf52-wiring-wifi-S5-1965 |
| 快照 6（Wi-Fi/802.11） | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | k_sem_take() | ESP-AT 模组供电跌落（射频峰值电流） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | R05-001-nrf52-wiring-wifi-S6-5785 |
| 快照 7（Wi-Fi/802.11） | SWDIO/SWCLK（调试与烧录保留） | UARTE0 使能与波特率（ENABLE/BAUDRATE） | k_sleep() | Zephyr 设备未就绪（device_is_ready 返回 false） | `west build -t menuconfig` | R05-001-nrf52-wiring-wifi-S7-6855 |
| 快照 8（Wi-Fi/802.11） | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | SPIM0 配置与数据（CONFIG/ORC/ENABLE） | AT+CWMODE=1 | 模组 GPIO EN 未按时序释放导致不启动 | `west build -p always` | R05-001-nrf52-wiring-wifi-S8-1015 |
| 快照 9（Wi-Fi/802.11） | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | TWIM0 使能与地址（ENABLE/ADDRESS） | AT+CWJAP="ssid","password" | 5V TTL 直连 nRF GPIO 损坏引脚 | `west flash --erase` | R05-001-nrf52-wiring-wifi-S9-9034 |
| 快照 10（Wi-Fi/802.11） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | GPIOTE 通道配置（CONFIG[n]/OUT/IN） | AT+CIFSR | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `nrfjprog --eraseall` | R05-001-nrf52-wiring-wifi-S10-2021 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-4948 CH=9 RSSI=-73dBm 0x0621` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V682 |
| V2 | `SSID=r05-6731 CH=6 RSSI=-71dBm 0xA45A` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V427 |
| V3 | `SSID=r05-2958 CH=4 RSSI=-62dBm 0x44E7` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V767 |
| V4 | `SSID=r05-7646 CH=6 RSSI=-45dBm 0xBD7D` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V838 |
| V5 | `SSID=r05-8387 CH=11 RSSI=-59dBm 0xC617` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V219 |
| V6 | `SSID=r05-2180 CH=3 RSSI=-74dBm 0x611A` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V565 |
| V7 | `SSID=r05-7554 CH=7 RSSI=-73dBm 0xC02A` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V717 |
| V8 | `SSID=r05-4304 CH=6 RSSI=-39dBm 0x0743` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V205 |
| V9 | `SSID=r05-3993 CH=5 RSSI=-37dBm 0xD5F8` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V224 |
| V10 | `SSID=r05-1624 CH=3 RSSI=-54dBm 0x709C` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V149 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R05-001-nrf52-wiring-wifi）：适用 nRF52832-DK，主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-nrf52-wiring-002.md)
- [上一轮同类速查表 R04](./r04-nrf52-wiring-001.md)
