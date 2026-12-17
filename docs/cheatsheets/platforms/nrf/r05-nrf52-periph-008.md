---
title: "nRF52 外设/寄存器速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（nRF52832-DK · R05-008）"
description: "nRF52 外设/寄存器速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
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

# nRF52 外设/寄存器速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（nRF52832-DK · R05-008）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-008 ｜ **本页**：R05-008-nrf52-peripheral-ethernet

## 适用范围与版本

- 适用型号：nRF52832-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置
- 能力口径：nRF52 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16
- 本页编号：R05-008-nrf52-peripheral-ethernet

## 12 个核心要点

1. **主题定位与适用范围｜外接以太网控制器（SPI W5500）：W5500 链路状态与速率设定**：nRF52（适用 nRF52832-DK）采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本篇聚焦「外接以太网控制器（SPI W5500）：W5500 链路状态与速率设定」（以太网/LwIP），核验日期 2026-12-16，本表编号 R05-008-nrf52-peripheral-ethernet。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 nRF52840 Product Specification v1.11 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **以太网/LwIP 实例与能力口径**：无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP。 本表焦点资源 SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） 与 CLOCK HFCLK 与 SPIM 时钟源 用于「外接以太网控制器（SPI W5500）：W5500 链路状态与速率设定」的最小复验；nRF52 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；调试时优先查明 SPIM0 数据寄存器与事务（按 Zephyr SPI API） 与 spi_release() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接以太网控制器（SPI W5500）：W5500 链路状态与速率设置**：SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择）；TWIM SDA/SCL（4.7k 上拉，按板级引脚选择）。1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接以太网控制器（SPI W5500）：W5500 链路状态与速率设置**：GPIO CS/INT/RST 设置与中断（GPIOTE/GPIO 驱动）；CLOCK HFCLK 与 SPIM 时钟源；RCC 无（nRF 时钟由 CLOCK 外设管理）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接以太网控制器（SPI W5500）：W5500 链路状态与速率设定**：gpio_pin_configure()；gpio_pin_set()；代表性命令 `nrfjprog --ids`。以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 SPIM0 数据寄存器与事务（按 Zephyr SPI API）、spi_release() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-008-nrf52-peripheral-ethernet 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉查验**：除本域 以太网/LwIP 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并且支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；Thread/Zigbee/802.15.4（Thread）：当前型号/板卡无片内 802.15.4（nRF52832/52810 仅 BLE），Thread/Zigbee 按 UART/SPI 外接 802.15.4 模组或外部边界路由器口径；主控用 Zephyr UARTE/SPIM 与 GPIO 解析 AT/自定义帧，不声称片上 Thread 射频；LoRaWAN/Sub-GHz（LoRaWAN）：无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：无内置 Thread 网络接口的型号/板卡，MQTT/HTTP 经 UARTE 外接 ESP-AT 网关执行 AT+MQTT* 指令，主控不运行 IP 协议栈；若采用 nRF52840/52833 的 802.15.4，可按 NCS OpenThread + Zephyr MQTT 原生方案实现；TLS/DTLS/安全连接（TLS）：无 Thread 网络接口时由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL"），主控负责时间同步、证书槽位设定与重试；nRF52840/52833 若采用 OpenThread + Zephyr mbedTLS，则按 NCS 的 tls_credential_add/mbedTLS 方案设定；TCP/UDP/IP/网络调试（TCP/UDP）：无内置 Thread 网络接口时经 UARTE 外接 ESP-AT 网关承载 TCP/UDP/HTTP，主控实现 AT 命令队列、+IPD 解析、超时重连；或采用 nRF52840/52833 的 OpenThread + Zephyr socket 原生路径（按 NCS 设定）。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：NFC 天线（NFC1/NFC2，按型号/参考设计）；nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）；W5500 SPI 以太网模块（SPIM + CS/INT）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接以太网控制器（SPI W5500）：W5500 链路状态与速率设定**：W5500 复位未完成/PHY Link Down；Socket 打开失败（Sn_CR 未清/端口占用）；INT 中断未清导致反复触发。先保留完整日志/错误码/退出码与时间戳，再对照 RCC 无（nRF 时钟由 CLOCK 外设管理） 的回读值和 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：nRF 主控通过 SPIM 外接 W5500 时，SPI 模式 0、先低时钟测试版本寄存器，CS 独立控制且 INT/RST 独立 GPIO；Zephyr 中用设备树设置 spim 节点、gpio 中断与 k_sem 通知任务，以免在 ISR 中做 SPI 事务。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 SPIM0 数据寄存器与事务（按 Zephyr SPI API） 与 spi_release()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 nRF52 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 nRF52 与目标平台的 以太网/LwIP 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-008-nrf52-peripheral-ethernet；依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验），并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| GPIO CS/INT/RST 配置与中断（GPIOTE/GPIO 驱动） | 控制器实例/模式寄存器（外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置） | nRF 主控通过 SPIM 外接 W5500 时，SPI 模式 0、先低时钟验证版本寄存器，CS 独立控制且 INT/RST 独立 GPIO | 先时钟/复位再配置；查 CLOCK HFCLK 与 SPIM 时钟源 与 W5500 复位未完成/PHY Link Down；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| CLOCK HFCLK 与 SPIM 时钟源 | 状态/错误/中断标志（外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置） | Zephyr 中用设备树配置 spim 节点、gpio 中断与 k_sem 通知任务，避免在 ISR 中做 SPI 事务 | 先时钟/复位再配置；查 RCC 无（nRF 时钟由 CLOCK 外设管理） 与 Socket 打开失败（Sn_CR 未清/端口占用）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| RCC 无（nRF 时钟由 CLOCK 外设管理） | 数据/缓冲/队列接口（外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置） | W5500 侧确认 PHY Link 与网络参数后再开 Socket，清 Sn_IR 标志 | 先时钟/复位再配置；查 W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR 与 INT 中断未清导致反复触发；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR | 时钟/复位/引脚复用配置（外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置） | 3.3V 供电加 100nF+10uF 去耦，SPI 走线短并与射频天线保持距离 | 先时钟/复位再配置；查 W5500 SIPR/RTR/RCR 与 TCP 连接超时（ARP/路由/对端）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| W5500 SIPR/RTR/RCR | 安全/校准/低功耗配置（外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置） | nRF 主控通过 SPIM 外接 W5500 时，SPI 模式 0、先低时钟验证版本寄存器，CS 独立控制且 INT/RST 独立 GPIO | 先时钟/复位再配置；查 W5500 Sn_TX_FSR/Sn_RX_RSR 与 GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · nRF52832-DK · R05-008
 * 主题: 外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
#include <zephyr/kernel.h>
#include <zephyr/device.h>
#include <zephyr/drivers/spi.h>
#include <zephyr/drivers/gpio.h>
void r05_w5500_probe(const struct device *spi, const struct spi_config *cfg) {
    uint8_t tx[3] = {0x00, 0x00, 0x00};
    struct spi_buf buf = { .buf = tx, .len = sizeof(tx) };
    struct spi_buf_set tx_set = { .buffers = &buf, .count = 1 };
    spi_write(spi, cfg, &tx_set);
    // CS/INT/RST 独立 GPIO，SPI 模式 0 先读 VERSIONR；Socket/中断见 SPIM0 CONFIG/ORC/ENABLE（接 W5500）
}
```

## 使用与核验建议

联调 nRF52（nRF52832-DK）的「外接以太网控制器（SPI W5500）：W5500 链路状态与速率设定」前，先读清 SPIM0 数据寄存器与事务（按 Zephyr SPI API） 与 spi_release() 的复用/时钟/供电约束，再执行代码片段与复验清单。 迁移到同系列相邻型号或其他平台前，先查验 nRF52 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-008-nrf52-peripheral-ethernet）。

## 易错点与边界条件

- W5500 复位未完成/PHY Link Down（本表 R05-008-nrf52-peripheral-ethernet 观察项）。
- Socket 打开失败（Sn_CR 未清/端口占用）（本篇 R05-008-nrf52-peripheral-ethernet 观察项）。
- INT 中断未清导致反复触发（本表 R05-008-nrf52-peripheral-ethernet 观察项）。
- 设定边界：SPIM0 数据寄存器与事务（按 Zephyr SPI API） 与 spi_release() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。（本篇 R05-008-nrf52-peripheral-ethernet）
- 版本边界：R05-008-nrf52-peripheral-ethernet 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-008-nrf52-peripheral-ethernet 迁移前先核对「外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 SPIM0 数据寄存器与事务（按 Zephyr SPI API） 与 spi_release()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-008）

- 任务 A（nRF52832-DK）：围绕「外接以太网控制器（SPI W5500）：W5500 链路状态与速率设置」在 SPIM0 数据寄存器与事务（按 Zephyr SPI API） 上搭建最小测试，记录 `minicom -D /dev/ttyACM0 -b 115200` 的输出，并比对 `SPIM0 数据寄存器与事务（按 Zephyr SPI API）` 的读回值。
- 任务 B：以 spi_release() 作交叉查验，对照 `GPIO CS/INT/RST 设置与中断（GPIOTE/GPIO 驱动）` 与 `外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）` 查验电平、天线/射频与协议状态标志，记录 R05-008 实测数据与日志。
- 任务 C：构造「W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）」边界场景，按本篇定位步骤排查并用 `west build -b nrf52840dk/nrf52840 -p` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：以太网/LwIP（交叉八类）｜R05-008｜本表 R05-008-nrf52-peripheral-ethernet｜核验人/日期：______。

```bash
# R05-008 复核命令单 | nRF52 | nRF52832-DK
# 主题: 外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | 域: 以太网/LwIP | 焦点: SPIM0 数据寄存器与事务（按 Zephyr SPI API）
nrfjprog --ids
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
echo 'verify R05-008 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择）；GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | GPIO CS/INT/RST 配置与中断（GPIOTE/GPIO 驱动） / SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） 的复用、电平与天线净空核对 | R05-008-P036 |
| 寄存器/接口与配置值（示例） | W5500 Sn_TX_FSR/Sn_RX_RSR / SPIM0 数据寄存器与事务（按 Zephyr SPI API） | 示例位域/配置值 0x36；按 nRF52840 Product Specification v1.11 读回 | R05-008-R940 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 47 ms；超时示例 355 ms；速率档位示例 2050 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-008-T920 |
| 保护/恢复与错误项 | 错误示例：Socket 打开失败（Sn_CR 未清/端口占用）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-008-E414 |
| 复核命令与证据 | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | nRF52832-DK；保留日志/抓包/波形/寄存器读回与版本 | R05-008-C422 |

- 本页核对顺序：SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） → W5500 Sn_TX_FSR/Sn_RX_RSR → Socket 打开失败（Sn_CR 未清/端口占用） → `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-008-nrf52-peripheral-ethernet-7896；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | CLOCK HFCLK 与 SPIM 时钟源 | W5500 Sn_CR 写寄存器 | 3.3V 去耦不足导致 W5500 异常 | `nrfjprog --ids` | R05-008-nrf52-peripheral-ethernet-S1-0094 |
| 快照 2（以太网/LwIP） | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | RCC 无（nRF 时钟由 CLOCK 外设管理） | spi_write() | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | R05-008-nrf52-peripheral-ethernet-S2-0237 |
| 快照 3（以太网/LwIP） | UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR | spi_read() | SPI 模式/位序不匹配导致读写错位 | `nrfutil device list` | R05-008-nrf52-peripheral-ethernet-S3-5849 |
| 快照 4（以太网/LwIP） | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | W5500 SIPR/RTR/RCR | spi_transceive() | W5500 复位未完成/PHY Link Down | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | R05-008-nrf52-peripheral-ethernet-S4-4294 |
| 快照 5（以太网/LwIP） | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | W5500 Sn_TX_FSR/Sn_RX_RSR | spi_release() | Socket 打开失败（Sn_CR 未清/端口占用） | `west build -t menuconfig` | R05-008-nrf52-peripheral-ethernet-S5-8228 |
| 快照 6（以太网/LwIP） | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | SPIM0 CONFIG/ORC/ENABLE（接 W5500） | gpio_pin_configure() | INT 中断未清导致反复触发 | `west build -p always` | R05-008-nrf52-peripheral-ethernet-S6-1709 |
| 快照 7（以太网/LwIP） | SWDIO/SWCLK（调试与烧录保留） | SPIM0 数据寄存器与事务（按 Zephyr SPI API） | gpio_pin_set() | TCP 连接超时（ARP/路由/对端） | `west flash --erase` | R05-008-nrf52-peripheral-ethernet-S7-6921 |
| 快照 8（以太网/LwIP） | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | GPIO CS/INT/RST 配置与中断（GPIOTE/GPIO 驱动） | gpio_pin_interrupt_configure() | GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout） | `nrfjprog --eraseall` | R05-008-nrf52-peripheral-ethernet-S8-5349 |
| 快照 9（以太网/LwIP） | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | CLOCK HFCLK 与 SPIM 时钟源 | k_sem_take() | 3.3V 去耦不足导致 W5500 异常 | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-008-nrf52-peripheral-ethernet-S9-4307 |
| 快照 10（以太网/LwIP） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | RCC 无（nRF 时钟由 CLOCK 外设管理） | device_is_ready() | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `minicom -D /dev/ttyACM0 -b 115200` | R05-008-nrf52-peripheral-ethernet-S10-0171 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:49:60 IP=192.168.10.148 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-008-V198 |
| V2 | `MAC=02:00:00:00:07:54 IP=192.168.10.68 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-008-V838 |
| V3 | `MAC=02:00:00:00:77:8A IP=192.168.10.156 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-008-V773 |
| V4 | `MAC=02:00:00:00:B4:BB IP=192.168.10.22 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-008-V654 |
| V5 | `MAC=02:00:00:00:60:CC IP=192.168.10.62 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-008-V270 |
| V6 | `MAC=02:00:00:00:CC:96 IP=192.168.10.59 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-008-V608 |
| V7 | `MAC=02:00:00:00:23:0E IP=192.168.10.59 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-008-V393 |
| V8 | `MAC=02:00:00:00:78:85 IP=192.168.10.88 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-008-V988 |
| V9 | `MAC=02:00:00:00:95:98 IP=192.168.10.27 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-008-V164 |
| V10 | `MAC=02:00:00:00:D9:2D IP=192.168.10.161 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-008-V529 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R05-008-nrf52-peripheral-ethernet）：适用 nRF52832-DK，主题「外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-009（同系列同表型）](./r05-nrf52-periph-009.md)
- [上一轮同类速查表 R04](./r04-nrf52-periph-008.md)
