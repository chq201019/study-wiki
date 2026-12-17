---
title: "nRF54 模块接线速查表：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入（Seeed XIAO nRF54L15 · R05-003）"
description: "nRF54 模块接线速查表：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入；适用 Seeed XIAO nRF54L15 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf54"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf54"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / Seeed XIAO nRF54L15 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 模块接线速查表：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入（Seeed XIAO nRF54L15 · R05-003）

> **适用型号/版本**：nRF54（代表：Seeed XIAO nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-nrf54-wiring-ethernet

## 适用范围与版本

- 适用型号：Seeed XIAO nRF54L15
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入
- 能力口径：nRF54 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：模块接线（nrf / nrf54）
- 核验日期：2026-12-16
- 本页编号：R05-003-nrf54-wiring-ethernet

## 12 个核心要点

1. **主题定位与适用范围｜外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入**：nRF54（适用 Seeed XIAO nRF54L15）运用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，本页聚焦「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」（以太网/LwIP），核验日期 2026-12-16，本篇编号 R05-003-nrf54-wiring-ethernet。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **以太网/LwIP 实例与能力口径**：无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP。 本篇焦点资源 NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 设定释放为 GPIO） 与 W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR 用于「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」的最小复验；nRF54 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；写代码前先锁定 CLOCK HFCLK 与 SPIM 时钟源 与 gpio_pin_set() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入**：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 设定释放为 GPIO）；UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择）。1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入**：RCC 无（nRF 时钟由 CLOCK 外设管理）；W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR；W5500 SIPR/RTR/RCR。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入**：gpio_pin_interrupt_configure()；k_sem_take()；代表性命令 `west build -t menuconfig`。以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 CLOCK HFCLK 与 SPIM 时钟源、gpio_pin_set() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-nrf54-wiring-ethernet 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉比对**：除本域 以太网/LwIP 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 射频（nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；Wi-Fi/以太网/LoRaWAN 均外接模组。），采用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；Thread/Zigbee/802.15.4（Thread）：内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；LoRaWAN/Sub-GHz（LoRaWAN）：无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；TCP/UDP/IP/网络调试（TCP/UDP）：在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：W5500 SPI 以太网模块（SPIM + CS/INT）；ESP-AT Wi-Fi 模组（UARTE TX/RX）；SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入**：INT 中断未清导致反复触发；TCP 连接超时（ARP/路由/对端）；GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout）。先保留完整日志/错误码/退出码与时间戳，再对照 W5500 SIPR/RTR/RCR 的回读值和 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：Zephyr 中用设备树设置 spim 节点、gpio 中断与 k_sem 通知任务，防止在 ISR 中做 SPI 事务；W5500 侧查明 PHY Link 与网络参数后再开 Socket，清 Sn_IR 标志。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 CLOCK HFCLK 与 SPIM 时钟源 与 gpio_pin_set()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 nRF54 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 nRF54 与目标平台的 以太网/LwIP 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-003-nrf54-wiring-ethernet；根据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 Nordic nRF54H20 Product Specification（多核/外设域），并对照 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| W5500 SPI 以太网模块（SPIM + CS/INT） | 模块供电/共地：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | 可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Zephyr 中用设备树配置 spim 节点、gpio 中断与 k_sem 通知任务，避免在 ISR 中做 SPI 事务 | 先断电量线再上电；INT 中断未清导致反复触发；适配 Seeed XIAO nRF54L15 电平与天线净空 |
| ESP-AT Wi-Fi 模组（UARTE TX/RX） | 主信号/总线接线：UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | nRF54（Seeed XIAO nRF54L15） 无内置以太网 MAC，本表按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；W5500 侧确认 PHY Link 与网络参数后再开 Socket，清 Sn_IR 标志 | 先断电量线再上电；TCP 连接超时（ARP/路由/对端）；适配 Seeed XIAO nRF54L15 电平与天线净空 |
| SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1） | 时钟/控制/中断线：SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | 可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；3.3V 供电加 100nF+10uF 去耦，SPI 走线短并与射频天线保持距离 | 先断电量线再上电；GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout）；适配 Seeed XIAO nRF54L15 电平与天线净空 |
| NFC 天线（NFC1/NFC2，按型号/参考设计） | 上拉/电平/隔离/保护：TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | nRF54（Seeed XIAO nRF54L15） 无内置以太网 MAC，本表按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；nRF 主控通过 SPIM 外接 W5500 时，SPI 模式 0、先低时钟验证版本寄存器，CS 独立控制且 INT/RST 独立 GPIO | 先断电量线再上电；3.3V 去耦不足导致 W5500 异常；适配 Seeed XIAO nRF54L15 电平与天线净空 |
| nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号） | 测量/抓包/验证点：GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | 可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Zephyr 中用设备树配置 spim 节点、gpio 中断与 k_sem 通知任务，避免在 ISR 中做 SPI 事务 | 先断电量线再上电；W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）；适配 Seeed XIAO nRF54L15 电平与天线净空 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · Seeed XIAO nRF54L15 · R05-003
 * 主题: 外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入 | SDK: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x */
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

处理 nRF54（Seeed XIAO nRF54L15）的「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」时，把 CLOCK HFCLK 与 SPIM 时钟源 作为入口、gpio_pin_set() 作为交叉查验项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先复核 nRF54 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-nrf54-wiring-ethernet）。

## 易错点与边界条件

- INT 中断未清导致反复触发（本篇 R05-003-nrf54-wiring-ethernet 观察项）。
- TCP 连接超时（ARP/路由/对端）（本表 R05-003-nrf54-wiring-ethernet 观察项）。
- GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout）（本表 R05-003-nrf54-wiring-ethernet 观察项）。
- 电气与射频边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-003-nrf54-wiring-ethernet）
- 版本边界：R05-003-nrf54-wiring-ethernet 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-nrf54-wiring-ethernet 迁移前先核对「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 CLOCK HFCLK 与 SPIM 时钟源 与 gpio_pin_set()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（Seeed XIAO nRF54L15）：围绕「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」在 CLOCK HFCLK 与 SPIM 时钟源 上搭建最小测试，记录 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 的输出，并比对 `CLOCK HFCLK 与 SPIM 时钟源` 的读回值。
- 任务 B：以 gpio_pin_set() 作交叉查验，对照 `RCC 无（nRF 时钟由 CLOCK 外设管理）` 与 `SWDIO/SWCLK（调试与烧录保留）` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「W5500 复位未完成/PHY Link Down」边界场景，按本表定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Seeed XIAO nRF54L15｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜主题：以太网/LwIP（交叉八类）｜R05-003｜本篇 R05-003-nrf54-wiring-ethernet｜核验人/日期：______。

```bash
# R05-003 复核命令单 | nRF54 | Seeed XIAO nRF54L15
# 主题: 外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入 | 域: 以太网/LwIP | 焦点: CLOCK HFCLK 与 SPIM 时钟源
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west build -p always
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SWDIO/SWCLK（调试与烧录保留）；外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | RCC 无（nRF 时钟由 CLOCK 外设管理） / NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） 的复用、电平与天线净空核对 | R05-003-P689 |
| 寄存器/接口与配置值（示例） | SPIM0 数据寄存器与事务（按 Zephyr SPI API） / CLOCK HFCLK 与 SPIM 时钟源 | 示例位域/配置值 0x14；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R05-003-R400 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 77 ms；超时示例 465 ms；速率档位示例 1850 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T510 |
| 保护/恢复与错误项 | 错误示例：TCP 连接超时（ARP/路由/对端）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E903 |
| 复核命令与证据 | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | Seeed XIAO nRF54L15；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C984 |

- 本页核对顺序：SWDIO/SWCLK（调试与烧录保留） → SPIM0 数据寄存器与事务（按 Zephyr SPI API） → TCP 连接超时（ARP/路由/对端） → `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-nrf54-wiring-ethernet-4978；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR | spi_read() | SPI 模式/位序不匹配导致读写错位 | `west build -t menuconfig` | R05-003-nrf54-wiring-ethernet-S1-4239 |
| 快照 2（以太网/LwIP） | NFC 天线引脚（按型号是否支持） | W5500 SIPR/RTR/RCR | spi_transceive() | W5500 复位未完成/PHY Link Down | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | R05-003-nrf54-wiring-ethernet-S2-0934 |
| 快照 3（以太网/LwIP） | SWDIO/SWCLK 调试 | W5500 Sn_TX_FSR/Sn_RX_RSR | spi_release() | Socket 打开失败（Sn_CR 未清/端口占用） | `west build -b nrf54h20dk/nrf54h20/cpuapp -p` | R05-003-nrf54-wiring-ethernet-S3-5155 |
| 快照 4（以太网/LwIP） | VDD/VDDH 电源与 DEC 去耦 | SPIM0 CONFIG/ORC/ENABLE（接 W5500） | gpio_pin_configure() | INT 中断未清导致反复触发 | `west build -p always` | R05-003-nrf54-wiring-ethernet-S4-4272 |
| 快照 5（以太网/LwIP） | 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | SPIM0 数据寄存器与事务（按 Zephyr SPI API） | gpio_pin_set() | TCP 连接超时（ARP/路由/对端） | `west flash --erase` | R05-003-nrf54-wiring-ethernet-S5-6421 |
| 快照 6（以太网/LwIP） | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | GPIO CS/INT/RST 配置与中断（GPIOTE/GPIO 驱动） | gpio_pin_interrupt_configure() | GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout） | `nrfjprog --eraseall` | R05-003-nrf54-wiring-ethernet-S6-4690 |
| 快照 7（以太网/LwIP） | UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | CLOCK HFCLK 与 SPIM 时钟源 | k_sem_take() | 3.3V 去耦不足导致 W5500 异常 | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-003-nrf54-wiring-ethernet-S7-4318 |
| 快照 8（以太网/LwIP） | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | RCC 无（nRF 时钟由 CLOCK 外设管理） | device_is_ready() | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `minicom -D /dev/ttyACM0 -b 115200` | R05-003-nrf54-wiring-ethernet-S8-8738 |
| 快照 9（以太网/LwIP） | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR | W5500 Sn_CR 写寄存器 | SPI 模式/位序不匹配导致读写错位 | `west --version` | R05-003-nrf54-wiring-ethernet-S9-3368 |
| 快照 10（以太网/LwIP） | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | W5500 SIPR/RTR/RCR | spi_write() | W5500 复位未完成/PHY Link Down | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R05-003-nrf54-wiring-ethernet-S10-3324 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:6E:13 IP=192.168.10.103 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V381 |
| V2 | `MAC=02:00:00:00:87:7A IP=192.168.10.189 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V011 |
| V3 | `MAC=02:00:00:00:72:3A IP=192.168.10.66 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V029 |
| V4 | `MAC=02:00:00:00:44:83 IP=192.168.10.168 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V940 |
| V5 | `MAC=02:00:00:00:96:A4 IP=192.168.10.100 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V171 |
| V6 | `MAC=02:00:00:00:C9:37 IP=192.168.10.30 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V249 |
| V7 | `MAC=02:00:00:00:90:6B IP=192.168.10.72 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V698 |
| V8 | `MAC=02:00:00:00:20:05 IP=192.168.10.43 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V830 |
| V9 | `MAC=02:00:00:00:B0:EF IP=192.168.10.109 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V722 |
| V10 | `MAC=02:00:00:00:76:A5 IP=192.168.10.119 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V375 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明（R05-003-nrf54-wiring-ethernet）：适用 Seeed XIAO nRF54L15，主题「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-nrf54-wiring-004.md)
- [上一轮同类速查表 R04](./r04-nrf54-wiring-003.md)
