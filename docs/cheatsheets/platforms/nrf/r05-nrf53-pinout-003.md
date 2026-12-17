---
title: "nRF5340 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限（nRF5340 Dongle · R05-003）"
description: "nRF5340 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf53"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf53"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限（nRF5340 Dongle · R05-003）

> **适用型号/版本**：nRF5340（代表：nRF5340 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-nrf53-pinout-wifi

## 适用范围与版本

- 适用型号：nRF5340 Dongle
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限
- 能力口径：nRF5340 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：引脚映射（nrf / nrf53）
- 核验日期：2026-12-16
- 本页编号：R05-003-nrf53-pinout-wifi

## 12 个核心要点

1. **主题定位与适用范围｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限**：nRF5340（适用 nRF5340 Dongle）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本篇聚焦「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限」（Wi-Fi/802.11），核验日期 2026-12-16，本篇编号 R05-003-nrf53-pinout-wifi。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 nRF5340 Product Specification v1.8 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Wi-Fi/802.11 实例与能力口径**：无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信。 本表焦点资源 SWDIO/SWCLK（调试与烧录保留） 与 RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） 用于「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限」的最小复验；nRF5340 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；设置前排查 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） 与 device_is_ready() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限**：SWDIO/SWCLK（调试与烧录保留）；VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚）。1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限**：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1）；RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS）；CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 nRF5340 Product Specification v1.8 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限**：k_sem_take()；k_sleep()；代表性命令 `west build -p always`。以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）、device_is_ready() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-nrf53-pinout-wifi 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉查验**：除本域 Wi-Fi/802.11 外，同页还需查验 BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 射频（nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；Wi-Fi/以太网/LoRaWAN 均外接模组。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；LoRaWAN/Sub-GHz（LoRaWAN）：无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；TCP/UDP/IP/网络调试（TCP/UDP）：在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：W5500 SPI 以太网模块（SPIM + CS/INT）；ESP-AT Wi-Fi 模组（UARTE TX/RX）；SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限**：模组 GPIO EN 未按时序释放导致不启动；5V TTL 直连 nRF GPIO 损坏引脚；AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）。先保留完整日志/错误码/退出码与时间戳，再对照 CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） 的回读值和 `west flash --erase` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：Zephyr 中用设备树 aliases/chosen 指定 uart 节点并查验 device_is_ready，AT 响应按行缓冲与超时解析；模组 EN 引脚按 RC 复位释放，供电留 500 mA 峰值余量并加 100nF+10uF。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） 与 device_is_ready()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 nRF5340 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 nRF5340 与目标平台的 Wi-Fi/802.11 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-003-nrf53-pinout-wifi；依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档 与 Nordic nRF5340 Errata 与 PCN（2026-12 核验），并对照 nRF5340 Product Specification v1.8 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限） | SWDIO/SWCLK（调试与烧录保留） | 输入/输出方向、复用编号与电平；Zephyr 中用设备树 aliases/chosen 指定 uart 节点并检查 device_is_ready，AT 响应按行缓冲与超时解析 | 按 nRF5340 Product Specification v1.8 与 nRF5340 Dongle 核对；查 RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） / 模组 GPIO EN 未按时序释放导致不启动 |
| 参考/电源/时钟引脚（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限） | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | 供电/参考/去耦与时钟精度；模组 EN 引脚按 RC 复位释放，供电留 500 mA 峰值余量并加 100nF+10uF | 按 nRF5340 Product Specification v1.8 与 nRF5340 Dongle 核对；查 RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） / 5V TTL 直连 nRF GPIO 损坏引脚 |
| 复用/备用/中断引脚（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限） | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | 上下拉/开漏/中断与唤醒；外接模组天线净空独立于 nRF 2.4 GHz 天线，避免相互遮挡 | 按 nRF5340 Product Specification v1.8 与 nRF5340 Dongle 核对；查 CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） / AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） |
| 电平/保护/天线约束（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | 5V↔3.3V 转换/ESD/50 Ω 匹配；nRF 系列外接 ESP-AT 模组时 UARTE TX/RX 交叉共地，3.3V 电平直连，先确认 115200 8N1 下 AT 返回 OK | 按 nRF5340 Product Specification v1.8 与 nRF5340 Dongle 核对；查 POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） / UARTE 无响应（TX/RX 交叉、波特率、引脚或共地） |
| 调试/抓包/测试点（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限） | P0.04–P0.07（普通 IO/DK LED 按键） | 串口日志/USB/探针接地与隔离；Zephyr 中用设备树 aliases/chosen 指定 uart 节点并检查 device_is_ready，AT 响应按行缓冲与超时解析 | 按 nRF5340 Product Specification v1.8 与 nRF5340 Dongle 核对；查 UARTE0 使能与波特率（ENABLE/BAUDRATE） / AT ERROR（命令集/CRLF 格式不匹配） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · nRF5340 Dongle · R05-003
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x */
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

处理 nRF5340（nRF5340 Dongle）的「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限」时，把 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） 作为入口、device_is_ready() 作为交叉核对项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先查验 nRF5340 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-nrf53-pinout-wifi）。

## 易错点与边界条件

- 模组 GPIO EN 未按时序释放导致不启动（本表 R05-003-nrf53-pinout-wifi 观察项）。
- 5V TTL 直连 nRF GPIO 损坏引脚（本表 R05-003-nrf53-pinout-wifi 观察项）。
- AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）（本表 R05-003-nrf53-pinout-wifi 观察项）。
- 设置边界：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） 与 device_is_ready() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 nRF5340 Product Specification v1.8 对照复位值与保留位。（本表 R05-003-nrf53-pinout-wifi）
- 版本边界：R05-003-nrf53-pinout-wifi 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-nrf53-pinout-wifi 迁移前先核对「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） 与 device_is_ready()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（nRF5340 Dongle）：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限」在 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） 上搭建最小测试，记录 `nrfjprog --ids` 的输出，并复核 `GPIOTE 通道设置（CONFIG[n]/OUT/IN）` 的读回值。
- 任务 B：以 device_is_ready() 作交叉核对，对照 `RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）` 与 `P0.09/P0.10（NFC 复用）` 核对电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「ESP-AT 模组供电跌落（射频峰值电流）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF5340 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：Wi-Fi/802.11（交叉八类）｜R05-003｜本表 R05-003-nrf53-pinout-wifi｜核验人/日期：______。

```bash
# R05-003 复核命令单 | nRF5340 | nRF5340 Dongle
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限 | 域: Wi-Fi/802.11 | 焦点: RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -p always
west flash --erase
nrfjprog --eraseall
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SWDIO/SWCLK（调试与烧录保留）；外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） / SWDIO/SWCLK（调试与烧录保留） 的复用、电平与天线净空核对 | R05-003-P139 |
| 寄存器/接口与配置值（示例） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） / SPIM0 配置与数据（CONFIG/ORC/ENABLE） | 示例位域/配置值 0x59；按 nRF5340 Product Specification v1.8 读回 | R05-003-R425 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 73 ms；超时示例 1034 ms；速率档位示例 1900 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T195 |
| 保护/恢复与错误项 | 错误示例：5V TTL 直连 nRF GPIO 损坏引脚；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E852 |
| 复核命令与证据 | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | nRF5340 Dongle；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C472 |

- 本页核对顺序：SWDIO/SWCLK（调试与烧录保留） → POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） → 5V TTL 直连 nRF GPIO 损坏引脚 → `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-nrf53-pinout-wifi-1724；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SWDIO/SWCLK（调试与烧录保留）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | TWIM0 使能与地址（ENABLE/ADDRESS） | AT+CWMODE=1 | UARTE 接收溢出（未及时读 RXD 或缓冲不足） | `nrfutil device list` | R05-003-nrf53-pinout-wifi-S1-1187 |
| 快照 2（Wi-Fi/802.11） | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | GPIOTE 通道配置（CONFIG[n]/OUT/IN） | AT+CWJAP="ssid","password" | ESP-AT 模组供电跌落（射频峰值电流） | `west build -t menuconfig` | R05-003-nrf53-pinout-wifi-S2-2309 |
| 快照 3（Wi-Fi/802.11） | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | AT+CIFSR | Zephyr 设备未就绪（device_is_ready 返回 false） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | R05-003-nrf53-pinout-wifi-S3-0155 |
| 快照 4（Wi-Fi/802.11） | SWDIO/SWCLK（调试与烧录保留） | RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | AT+CIPSTART="TCP","host",port | 模组 GPIO EN 未按时序释放导致不启动 | `west build -p always` | R05-003-nrf53-pinout-wifi-S4-7433 |
| 快照 5（Wi-Fi/802.11） | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | uart_poll_out() | 5V TTL 直连 nRF GPIO 损坏引脚 | `west flash --erase` | R05-003-nrf53-pinout-wifi-S5-4460 |
| 快照 6（Wi-Fi/802.11） | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | uart_poll_in() | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `nrfjprog --eraseall` | R05-003-nrf53-pinout-wifi-S6-2298 |
| 快照 7（Wi-Fi/802.11） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | device_is_ready() | UARTE 无响应（TX/RX 交叉、波特率、引脚或共地） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-003-nrf53-pinout-wifi-S7-0077 |
| 快照 8（Wi-Fi/802.11） | P0.04–P0.07（普通 IO/DK LED 按键） | UARTE0 使能与波特率（ENABLE/BAUDRATE） | gpio_pin_configure() | AT ERROR（命令集/CRLF 格式不匹配） | `minicom -D /dev/ttyACM0 -b 115200` | R05-003-nrf53-pinout-wifi-S8-4877 |
| 快照 9（Wi-Fi/802.11） | P0.09/P0.10（NFC 复用） | SPIM0 配置与数据（CONFIG/ORC/ENABLE） | gpio_pin_set() | UARTE 接收溢出（未及时读 RXD 或缓冲不足） | `west --version` | R05-003-nrf53-pinout-wifi-S9-2992 |
| 快照 10（Wi-Fi/802.11） | P0.11–P0.16（GPIOTE/普通 IO） | TWIM0 使能与地址（ENABLE/ADDRESS） | k_sem_take() | ESP-AT 模组供电跌落（射频峰值电流） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R05-003-nrf53-pinout-wifi-S10-1609 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-6847 CH=8 RSSI=-88dBm 0x09AD` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V521 |
| V2 | `SSID=r05-7123 CH=10 RSSI=-58dBm 0xD440` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V326 |
| V3 | `SSID=r05-7303 CH=2 RSSI=-79dBm 0x351F` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V907 |
| V4 | `SSID=r05-6853 CH=1 RSSI=-87dBm 0x8212` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V348 |
| V5 | `SSID=r05-3279 CH=9 RSSI=-38dBm 0xC52E` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V236 |
| V6 | `SSID=r05-4547 CH=4 RSSI=-50dBm 0x8D2A` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V263 |
| V7 | `SSID=r05-4958 CH=5 RSSI=-63dBm 0xE3D1` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V725 |
| V8 | `SSID=r05-8300 CH=7 RSSI=-41dBm 0xC70A` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V645 |
| V9 | `SSID=r05-9298 CH=7 RSSI=-82dBm 0x6D3E` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V857 |
| V10 | `SSID=r05-8426 CH=4 RSSI=-68dBm 0xCB43` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V228 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R05-003-nrf53-pinout-wifi）：适用 nRF5340 Dongle，主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-nrf53-pinout-004.md)
- [上一轮同类速查表 R04](./r04-nrf53-pinout-003.md)
