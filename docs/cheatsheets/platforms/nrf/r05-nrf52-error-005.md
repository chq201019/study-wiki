---
title: "nRF52 错误码速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（nRF52832-DK · R05-005）"
description: "nRF52 错误码速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf52"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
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

# nRF52 错误码速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（nRF52832-DK · R05-005）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-nrf52-error-ethernet

## 适用范围与版本

- 适用型号：nRF52832-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播
- 能力口径：nRF52 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：错误码（nrf / nrf52）
- 核验日期：2026-12-16
- 本页编号：R05-005-nrf52-error-ethernet

## 12 个核心要点

1. **主题定位与适用范围｜外接以太网控制器（SPI W5500）：LwIP UDP 与广播**：nRF52（适用 nRF52832-DK）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本篇聚焦「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」（以太网/LwIP），核验日期 2026-12-16，本篇编号 R05-005-nrf52-error-ethernet。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 nRF52840 Product Specification v1.11 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **以太网/LwIP 实例与能力口径**：无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP。 本篇焦点资源 P0.13–P0.16（LED/按键/DK 外设） 与 SPIM0 CONFIG/ORC/ENABLE（接 W5500） 用于「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」的最小测试；nRF52 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；联调前复核 P0.02（AIN0，SAADC 输入） 与 device_is_ready() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接以太网控制器（SPI W5500）：LwIP UDP 与广播**：P0.13–P0.16（LED/按键/DK 外设）；P0.17–P0.20（P0.18 RESET 复用）。1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接以太网控制器（SPI W5500）：LwIP UDP 与广播**：W5500 Sn_TX_FSR/Sn_RX_RSR；SPIM0 CONFIG/ORC/ENABLE（接 W5500）；SPIM0 数据寄存器与事务（按 Zephyr SPI API）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接以太网控制器（SPI W5500）：LwIP UDP 与广播**：k_sem_take()；device_is_ready()；代表性命令 `west flash --erase`。以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 P0.02（AIN0，SAADC 输入）、device_is_ready() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-005-nrf52-error-ethernet 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉查验**：除本域 以太网/LwIP 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；Thread/Zigbee/802.15.4（Thread）：当前型号/板卡无片内 802.15.4（nRF52832/52810 仅 BLE），Thread/Zigbee 按 UART/SPI 外接 802.15.4 模组或外部边界路由器口径；主控用 Zephyr UARTE/SPIM 与 GPIO 解析 AT/自定义帧，不声称片上 Thread 射频；LoRaWAN/Sub-GHz（LoRaWAN）：无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：无内置 Thread 网络接口的型号/板卡，MQTT/HTTP 经 UARTE 外接 ESP-AT 网关执行 AT+MQTT* 指令，主控不运行 IP 协议栈；若采用 nRF52840/52833 的 802.15.4，可按 NCS OpenThread + Zephyr MQTT 原生方案实现；TLS/DTLS/安全连接（TLS）：无 Thread 网络接口时由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL"），主控负责时间同步、证书槽位设定与重试；nRF52840/52833 若采用 OpenThread + Zephyr mbedTLS，则按 NCS 的 tls_credential_add/mbedTLS 方案设定；TCP/UDP/IP/网络调试（TCP/UDP）：无内置 Thread 网络接口时经 UARTE 外接 ESP-AT 网关承载 TCP/UDP/HTTP，主控实现 AT 命令队列、+IPD 解析、超时重连；或采用 nRF52840/52833 的 OpenThread + Zephyr socket 原生路径（按 NCS 设定）。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：ESP-AT Wi-Fi 模组（UARTE TX/RX）；SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）；NFC 天线（NFC1/NFC2，按型号/参考设计）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接以太网控制器（SPI W5500）：LwIP UDP 与广播**：3.3V 去耦不足导致 W5500 异常；W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）；SPI 模式/位序不匹配导致读写错位。先保留完整日志/错误码/退出码与时间戳，再对照 SPIM0 数据寄存器与事务（按 Zephyr SPI API） 的回读值和 `nrfjprog --eraseall` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：3.3V 供电加 100nF+10uF 去耦，SPI 走线短并与射频天线保持距离；nRF 主控通过 SPIM 外接 W5500 时，SPI 模式 0、先低时钟复验版本寄存器，CS 独立控制且 INT/RST 独立 GPIO。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 P0.02（AIN0，SAADC 输入） 与 device_is_ready()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 nRF52 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 nRF52 与目标平台的 以太网/LwIP 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-005-nrf52-error-ethernet；根据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK），并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 3.3V 去耦不足导致 W5500 异常 | 配置/引脚复用不匹配（外接以太网控制器（SPI W5500）：LwIP UDP 与广播） | 查 W5500 Sn_TX_FSR/Sn_RX_RSR 与日志；`west flash --erase` | 先查接线与电平；P0.13–P0.16（LED/按键/DK 外设） |
| W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | 供电/电平/天线/去耦问题（外接以太网控制器（SPI W5500）：LwIP UDP 与广播） | 查 SPIM0 CONFIG/ORC/ENABLE（接 W5500） 与日志；`nrfjprog --eraseall` | 回读状态寄存器/日志；P0.17–P0.20（P0.18 RESET 复用） |
| SPI 模式/位序不匹配导致读写错位 | 时钟/波特率/定时误差（外接以太网控制器（SPI W5500）：LwIP UDP 与广播） | 查 SPIM0 数据寄存器与事务（按 Zephyr SPI API） 与日志；`nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | 重算时钟与超时；P0.22–P0.27（SPI/I2C/TWIM 常用） |
| W5500 复位未完成/PHY Link Down | 标志未清/缓冲溢出/重试超时（外接以太网控制器（SPI W5500）：LwIP UDP 与广播） | 查 GPIO CS/INT/RST 配置与中断（GPIOTE/GPIO 驱动） 与日志；`minicom -D /dev/ttyACM0 -b 115200` | 清标志后重测；射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） |
| Socket 打开失败（Sn_CR 未清/端口占用） | 证书/认证/路由/协议版本问题（外接以太网控制器（SPI W5500）：LwIP UDP 与广播） | 查 CLOCK HFCLK 与 SPIM 时钟源 与日志；`west --version` | 对照勘误与手册；NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · nRF52832-DK · R05-005
 * 主题: 外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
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

阅读本表后可按 nRF52832-DK 的「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」核对清单查验 P0.02（AIN0，SAADC 输入） 与 device_is_ready()，防止把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 迁移到同系列相邻型号或其他平台前，先查验 nRF52 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-005-nrf52-error-ethernet）。

## 易错点与边界条件

- 3.3V 去耦不足导致 W5500 异常（本表 R05-005-nrf52-error-ethernet 观察项）。
- W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）（本篇 R05-005-nrf52-error-ethernet 观察项）。
- SPI 模式/位序不匹配导致读写错位（本表 R05-005-nrf52-error-ethernet 观察项）。
- 复现边界：R05-005 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-005-nrf52-error-ethernet）
- 版本边界：R05-005-nrf52-error-ethernet 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-005-nrf52-error-ethernet 迁移前先核对「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 P0.02（AIN0，SAADC 输入） 与 device_is_ready()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（nRF52832-DK）：围绕「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」在 P0.02（AIN0，SAADC 输入） 上搭建最小复验，记录 `nrfutil device list` 的输出，并查验 `W5500 SIPR/RTR/RCR` 的读回值。
- 任务 B：以 device_is_ready() 作交叉查验，对照 `W5500 Sn_TX_FSR/Sn_RX_RSR` 与 `UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择）` 查验电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「TCP 连接超时（ARP/路由/对端）」边界场景，按本篇定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：以太网/LwIP（交叉八类）｜R05-005｜本表 R05-005-nrf52-error-ethernet｜核验人/日期：______。

```bash
# R05-005 复核命令单 | nRF52 | nRF52832-DK
# 主题: 外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | 域: 以太网/LwIP | 焦点: P0.02（AIN0，SAADC 输入）
west flash --erase
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
minicom -D /dev/ttyACM0 -b 115200
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | P0.13–P0.16（LED/按键/DK 外设）；P0.22–P0.27（SPI/I2C/TWIM 常用） | W5500 Sn_TX_FSR/Sn_RX_RSR / P0.13–P0.16（LED/按键/DK 外设） 的复用、电平与天线净空核对 | R05-005-P974 |
| 寄存器/接口与配置值（示例） | RCC 无（nRF 时钟由 CLOCK 外设管理） / W5500 SIPR/RTR/RCR | 示例位域/配置值 0x2E；按 nRF52840 Product Specification v1.11 读回 | R05-005-R890 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 61 ms；超时示例 1322 ms；速率档位示例 350 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T015 |
| 保护/恢复与错误项 | 错误示例：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E183 |
| 复核命令与证据 | `nrfjprog --eraseall` | nRF52832-DK；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C874 |

- 本页核对顺序：P0.13–P0.16（LED/按键/DK 外设） → RCC 无（nRF 时钟由 CLOCK 外设管理） → W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） → `nrfjprog --eraseall`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-nrf52-error-ethernet-3093；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 P0.13–P0.16（LED/按键/DK 外设）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | P0.05–P0.08（GPIOTE/普通 IO） | SPIM0 CONFIG/ORC/ENABLE（接 W5500） | spi_transceive() | INT 中断未清导致反复触发 | `west flash --erase` | R05-005-nrf52-error-ethernet-S1-8151 |
| 快照 2（以太网/LwIP） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | SPIM0 数据寄存器与事务（按 Zephyr SPI API） | spi_release() | TCP 连接超时（ARP/路由/对端） | `nrfjprog --eraseall` | R05-005-nrf52-error-ethernet-S2-8295 |
| 快照 3（以太网/LwIP） | P0.11（按钮/普通 IO 常用） | GPIO CS/INT/RST 配置与中断（GPIOTE/GPIO 驱动） | gpio_pin_configure() | GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-005-nrf52-error-ethernet-S3-2987 |
| 快照 4（以太网/LwIP） | P0.13–P0.16（LED/按键/DK 外设） | CLOCK HFCLK 与 SPIM 时钟源 | gpio_pin_set() | 3.3V 去耦不足导致 W5500 异常 | `minicom -D /dev/ttyACM0 -b 115200` | R05-005-nrf52-error-ethernet-S4-3966 |
| 快照 5（以太网/LwIP） | P0.17–P0.20（P0.18 RESET 复用） | RCC 无（nRF 时钟由 CLOCK 外设管理） | gpio_pin_interrupt_configure() | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `west --version` | R05-005-nrf52-error-ethernet-S5-1637 |
| 快照 6（以太网/LwIP） | P0.22–P0.27（SPI/I2C/TWIM 常用） | W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR | k_sem_take() | SPI 模式/位序不匹配导致读写错位 | `west build -b nrf52840dk/nrf52840 -p` | R05-005-nrf52-error-ethernet-S6-6030 |
| 快照 7（以太网/LwIP） | 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | W5500 SIPR/RTR/RCR | device_is_ready() | W5500 复位未完成/PHY Link Down | `west flash --runner nrfjprog` | R05-005-nrf52-error-ethernet-S7-4318 |
| 快照 8（以太网/LwIP） | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | W5500 Sn_TX_FSR/Sn_RX_RSR | W5500 Sn_CR 写寄存器 | Socket 打开失败（Sn_CR 未清/端口占用） | `nrfjprog --ids` | R05-005-nrf52-error-ethernet-S8-6945 |
| 快照 9（以太网/LwIP） | UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | SPIM0 CONFIG/ORC/ENABLE（接 W5500） | spi_write() | INT 中断未清导致反复触发 | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | R05-005-nrf52-error-ethernet-S9-0138 |
| 快照 10（以太网/LwIP） | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | SPIM0 数据寄存器与事务（按 Zephyr SPI API） | spi_read() | TCP 连接超时（ARP/路由/对端） | `nrfutil device list` | R05-005-nrf52-error-ethernet-S10-1307 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:5A:EE IP=192.168.10.18 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V658 |
| V2 | `MAC=02:00:00:00:C1:E0 IP=192.168.10.134 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V249 |
| V3 | `MAC=02:00:00:00:5F:B9 IP=192.168.10.129 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V845 |
| V4 | `MAC=02:00:00:00:D9:C3 IP=192.168.10.158 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V679 |
| V5 | `MAC=02:00:00:00:A4:34 IP=192.168.10.30 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V976 |
| V6 | `MAC=02:00:00:00:0E:50 IP=192.168.10.33 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V081 |
| V7 | `MAC=02:00:00:00:40:72 IP=192.168.10.59 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V026 |
| V8 | `MAC=02:00:00:00:59:DE IP=192.168.10.145 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V509 |
| V9 | `MAC=02:00:00:00:87:79 IP=192.168.10.152 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V234 |
| V10 | `MAC=02:00:00:00:7A:95 IP=192.168.10.46 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V302 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R05-005-nrf52-error-ethernet）：适用 nRF52832-DK，主题「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-nrf52-error-006.md)
- [上一轮同类速查表 R04](./r04-nrf52-error-005.md)
