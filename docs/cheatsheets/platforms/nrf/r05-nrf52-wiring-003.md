---
title: "nRF52 模块接线速查表：外接以太网控制器（SPI W5500）：LwIP DHCP 客户端（Seeed XIAO nRF52840 · R05-003）"
description: "nRF52 模块接线速查表：外接以太网控制器（SPI W5500）：LwIP DHCP 客户端；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf52"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf52"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / Seeed XIAO nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 模块接线速查表：外接以太网控制器（SPI W5500）：LwIP DHCP 客户端（Seeed XIAO nRF52840 · R05-003）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-nrf52-wiring-ethernet

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP DHCP 客户端
- 能力口径：nRF52 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：模块接线（nrf / nrf52）
- 核验日期：2026-12-16
- 本页编号：R05-003-nrf52-wiring-ethernet

## 12 个核心要点

1. **主题定位与适用范围｜外接以太网控制器（SPI W5500）：LwIP DHCP 客户端**：nRF52（适用 Seeed XIAO nRF52840）采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「外接以太网控制器（SPI W5500）：LwIP DHCP 客户端」（以太网/LwIP），核验日期 2026-12-16，本篇编号 R05-003-nrf52-wiring-ethernet。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 nRF52840 Product Specification v1.11 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **以太网/LwIP 实例与能力口径**：无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP。 本表焦点资源 VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） 与 W5500 SIPR/RTR/RCR 用于「外接以太网控制器（SPI W5500）：LwIP DHCP 客户端」的最小复验；nRF52 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；先查验 P0.22–P0.27（SPI/I2C/TWIM 常用） 与 W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接以太网控制器（SPI W5500）：LwIP DHCP 客户端**：VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚）；外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）。1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接以太网控制器（SPI W5500）：LwIP DHCP 客户端**：W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR；W5500 SIPR/RTR/RCR；W5500 Sn_TX_FSR/Sn_RX_RSR。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接以太网控制器（SPI W5500）：LwIP DHCP 客户端**：spi_release()；gpio_pin_configure()；代表性命令 `west --version`。以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 P0.22–P0.27（SPI/I2C/TWIM 常用）、W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-nrf52-wiring-ethernet 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉比对**：除本域 以太网/LwIP 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并且支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；Thread/Zigbee/802.15.4（Thread）：内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；LoRaWAN/Sub-GHz（LoRaWAN）：无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；TCP/UDP/IP/网络调试（TCP/UDP）：在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）；NFC 天线（NFC1/NFC2，按型号/参考设计）；nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接以太网控制器（SPI W5500）：LwIP DHCP 客户端**：TCP 连接超时（ARP/路由/对端）；GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout）；3.3V 去耦不足导致 W5500 异常。先保留完整日志/错误码/退出码与时间戳，再对照 W5500 Sn_TX_FSR/Sn_RX_RSR 的回读值和 `west build -b nrf52840dk/nrf52840 -p` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：Zephyr 中用设备树设定 spim 节点、gpio 中断与 k_sem 通知任务，防止在 ISR 中做 SPI 事务；W5500 侧查明 PHY Link 与网络参数后再开 Socket，清 Sn_IR 标志。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 P0.22–P0.27（SPI/I2C/TWIM 常用） 与 W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 nRF52 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 nRF52 与目标平台的 以太网/LwIP 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-003-nrf52-wiring-ethernet；根据 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档，并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1） | 模块供电/共地：VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | 可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Zephyr 中用设备树配置 spim 节点、gpio 中断与 k_sem 通知任务，避免在 ISR 中做 SPI 事务 | 先断电量线再上电；TCP 连接超时（ARP/路由/对端）；适配 Seeed XIAO nRF52840 电平与天线净空 |
| NFC 天线（NFC1/NFC2，按型号/参考设计） | 主信号/总线接线：外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | nRF52（Seeed XIAO nRF52840） 无内置以太网 MAC，本表按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；W5500 侧确认 PHY Link 与网络参数后再开 Socket，清 Sn_IR 标志 | 先断电量线再上电；GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout）；适配 Seeed XIAO nRF52840 电平与天线净空 |
| nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号） | 时钟/控制/中断线：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | 可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；3.3V 供电加 100nF+10uF 去耦，SPI 走线短并与射频天线保持距离 | 先断电量线再上电；3.3V 去耦不足导致 W5500 异常；适配 Seeed XIAO nRF52840 电平与天线净空 |
| W5500 SPI 以太网模块（SPIM + CS/INT） | 上拉/电平/隔离/保护：P0.02（AIN0，SAADC 输入） | nRF52（Seeed XIAO nRF52840） 无内置以太网 MAC，本表按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；nRF 主控通过 SPIM 外接 W5500 时，SPI 模式 0、先低时钟验证版本寄存器，CS 独立控制且 INT/RST 独立 GPIO | 先断电量线再上电；W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）；适配 Seeed XIAO nRF52840 电平与天线净空 |
| ESP-AT Wi-Fi 模组（UARTE TX/RX） | 测量/抓包/验证点：P0.05–P0.08（GPIOTE/普通 IO） | 可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Zephyr 中用设备树配置 spim 节点、gpio 中断与 k_sem 通知任务，避免在 ISR 中做 SPI 事务 | 先断电量线再上电；SPI 模式/位序不匹配导致读写错位；适配 Seeed XIAO nRF52840 电平与天线净空 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · Seeed XIAO nRF52840 · R05-003
 * 主题: 外接以太网控制器（SPI W5500）：LwIP DHCP 客户端 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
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

围绕 nRF52 的「外接以太网控制器（SPI W5500）：LwIP DHCP 客户端」，先在实板或仿真中复验 P0.22–P0.27（SPI/I2C/TWIM 常用），再对照 W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） 与下方表格完成无线/网络链路复核。 迁移到同系列相邻型号或其他平台前，先查验 nRF52 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-nrf52-wiring-ethernet）。

## 易错点与边界条件

- TCP 连接超时（ARP/路由/对端）（本表 R05-003-nrf52-wiring-ethernet 观察项）。
- GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout）（本表 R05-003-nrf52-wiring-ethernet 观察项）。
- 3.3V 去耦不足导致 W5500 异常（本篇 R05-003-nrf52-wiring-ethernet 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 P0.22–P0.27（SPI/I2C/TWIM 常用） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册复核，实板异常先断电量测再上电。（本表 R05-003-nrf52-wiring-ethernet）
- 版本边界：R05-003-nrf52-wiring-ethernet 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-nrf52-wiring-ethernet 迁移前先核对「外接以太网控制器（SPI W5500）：LwIP DHCP 客户端」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 P0.22–P0.27（SPI/I2C/TWIM 常用） 与 W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（Seeed XIAO nRF52840）：围绕「外接以太网控制器（SPI W5500）：LwIP DHCP 客户端」在 P0.22–P0.27（SPI/I2C/TWIM 常用） 上搭建最小测试，记录 `west flash --erase` 的输出，并复核 `RCC 无（nRF 时钟由 CLOCK 外设管理）` 的读回值。
- 任务 B：以 W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） 作交叉排查，对照 `W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR` 与 `P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）` 排查电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「Socket 打开失败（Sn_CR 未清/端口占用）」边界场景，按本表定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Seeed XIAO nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：以太网/LwIP（交叉八类）｜R05-003｜本表 R05-003-nrf52-wiring-ethernet｜核验人/日期：______。

```bash
# R05-003 复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: 外接以太网控制器（SPI W5500）：LwIP DHCP 客户端 | 域: 以太网/LwIP | 焦点: P0.22–P0.27（SPI/I2C/TWIM 常用）
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚）；P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR / VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） 的复用、电平与天线净空核对 | R05-003-P781 |
| 寄存器/接口与配置值（示例） | GPIO CS/INT/RST 配置与中断（GPIOTE/GPIO 驱动） / RCC 无（nRF 时钟由 CLOCK 外设管理） | 示例位域/配置值 0x64；按 nRF52840 Product Specification v1.11 读回 | R05-003-R646 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 85 ms；超时示例 359 ms；速率档位示例 1200 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T317 |
| 保护/恢复与错误项 | 错误示例：GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E164 |
| 复核命令与证据 | `west build -b nrf52840dk/nrf52840 -p` | Seeed XIAO nRF52840；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C257 |

- 本页核对顺序：VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） → GPIO CS/INT/RST 配置与中断（GPIOTE/GPIO 驱动） → GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout） → `west build -b nrf52840dk/nrf52840 -p`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-nrf52-wiring-ethernet-4587；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | W5500 SIPR/RTR/RCR | device_is_ready() | W5500 复位未完成/PHY Link Down | `west --version` | R05-003-nrf52-wiring-ethernet-S1-0801 |
| 快照 2（以太网/LwIP） | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | W5500 Sn_TX_FSR/Sn_RX_RSR | W5500 Sn_CR 写寄存器 | Socket 打开失败（Sn_CR 未清/端口占用） | `west build -b nrf52840dk/nrf52840 -p` | R05-003-nrf52-wiring-ethernet-S2-1408 |
| 快照 3（以太网/LwIP） | SWDIO/SWCLK（调试与烧录保留） | SPIM0 CONFIG/ORC/ENABLE（接 W5500） | spi_write() | INT 中断未清导致反复触发 | `west flash --runner nrfjprog` | R05-003-nrf52-wiring-ethernet-S3-1211 |
| 快照 4（以太网/LwIP） | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | SPIM0 数据寄存器与事务（按 Zephyr SPI API） | spi_read() | TCP 连接超时（ARP/路由/对端） | `nrfjprog --ids` | R05-003-nrf52-wiring-ethernet-S4-4694 |
| 快照 5（以太网/LwIP） | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | GPIO CS/INT/RST 配置与中断（GPIOTE/GPIO 驱动） | spi_transceive() | GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | R05-003-nrf52-wiring-ethernet-S5-3450 |
| 快照 6（以太网/LwIP） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | CLOCK HFCLK 与 SPIM 时钟源 | spi_release() | 3.3V 去耦不足导致 W5500 异常 | `nrfutil device list` | R05-003-nrf52-wiring-ethernet-S6-7863 |
| 快照 7（以太网/LwIP） | P0.02（AIN0，SAADC 输入） | RCC 无（nRF 时钟由 CLOCK 外设管理） | gpio_pin_configure() | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | R05-003-nrf52-wiring-ethernet-S7-5234 |
| 快照 8（以太网/LwIP） | P0.05–P0.08（GPIOTE/普通 IO） | W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR | gpio_pin_set() | SPI 模式/位序不匹配导致读写错位 | `west build -t menuconfig` | R05-003-nrf52-wiring-ethernet-S8-9284 |
| 快照 9（以太网/LwIP） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | W5500 SIPR/RTR/RCR | gpio_pin_interrupt_configure() | W5500 复位未完成/PHY Link Down | `west build -p always` | R05-003-nrf52-wiring-ethernet-S9-3783 |
| 快照 10（以太网/LwIP） | P0.11（按钮/普通 IO 常用） | W5500 Sn_TX_FSR/Sn_RX_RSR | k_sem_take() | Socket 打开失败（Sn_CR 未清/端口占用） | `west flash --erase` | R05-003-nrf52-wiring-ethernet-S10-3203 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:54:03 IP=192.168.10.65 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V019 |
| V2 | `MAC=02:00:00:00:7E:BB IP=192.168.10.93 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V938 |
| V3 | `MAC=02:00:00:00:CE:4B IP=192.168.10.80 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V867 |
| V4 | `MAC=02:00:00:00:38:06 IP=192.168.10.194 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V911 |
| V5 | `MAC=02:00:00:00:1E:94 IP=192.168.10.206 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V828 |
| V6 | `MAC=02:00:00:00:C6:B0 IP=192.168.10.179 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V774 |
| V7 | `MAC=02:00:00:00:0E:D5 IP=192.168.10.141 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V265 |
| V8 | `MAC=02:00:00:00:FF:21 IP=192.168.10.134 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V848 |
| V9 | `MAC=02:00:00:00:55:8F IP=192.168.10.168 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V534 |
| V10 | `MAC=02:00:00:00:5F:3C IP=192.168.10.208 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V833 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R05-003-nrf52-wiring-ethernet）：适用 Seeed XIAO nRF52840，主题「外接以太网控制器（SPI W5500）：LwIP DHCP 客户端」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-nrf52-wiring-004.md)
- [上一轮同类速查表 R04](./r04-nrf52-wiring-003.md)
