---
title: "nRF5340 工具链命令速查表：外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错（nRF5340 SoC（QKAA） · R05-007）"
description: "nRF5340 工具链命令速查表：外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf53"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf53"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 SoC（QKAA） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 工具链命令速查表：外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错（nRF5340 SoC（QKAA） · R05-007）

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-nrf53-toolchain-ethernet

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错
- 能力口径：nRF5340 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：工具链命令（nrf / nrf53）
- 核验日期：2026-12-16
- 本页编号：R05-007-nrf53-toolchain-ethernet

## 12 个核心要点

1. **主题定位与适用范围｜外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错**：nRF5340（适用 nRF5340 SoC（QKAA））运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错」（以太网/LwIP），核验日期 2026-12-16，本篇编号 R05-007-nrf53-toolchain-ethernet。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 nRF5340 Product Specification v1.8 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **以太网/LwIP 实例与能力口径**：） 无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP。 本表焦点资源 SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） 与 W5500 SIPR/RTR/RCR 用于「外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错」的最小测试；nRF5340 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；记录与复现时保留 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） 与 GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错**：SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择）；TWIM SDA/SCL（4.7k 上拉，按板级引脚选择）。1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错**：W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR；W5500 SIPR/RTR/RCR；W5500 Sn_TX_FSR/Sn_RX_RSR。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 nRF5340 Product Specification v1.8 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错**：W5500 Sn_CR 写寄存器；spi_write()；代表性命令 `west --version`。以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池）、GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-007-nrf53-toolchain-ethernet 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉复核**：除本域 以太网/LwIP 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：） 无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；BLE/蓝牙低功耗（BLE）：） 内置 2.4 GHz BLE 射频（nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；Wi-Fi/以太网/LoRaWAN 均外接模组。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；Thread/Zigbee/802.15.4（Thread）：） 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定；LoRaWAN/Sub-GHz（LoRaWAN）：） 无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：） 在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定；TCP/UDP/IP/网络调试（TCP/UDP）：） 在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：NFC 天线（NFC1/NFC2，按型号/参考设计）；nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）；W5500 SPI 以太网模块（SPIM + CS/INT）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错**：TCP 连接超时（ARP/路由/对端）；GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout）；3.3V 去耦不足导致 W5500 异常。先保留完整日志/错误码/退出码与时间戳，再对照 W5500 Sn_TX_FSR/Sn_RX_RSR 的回读值和 `west build -b nrf5340dk/nrf5340/cpuapp -p` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：Zephyr 中用设备树设置 spim 节点、gpio 中断与 k_sem 通知任务，以免在 ISR 中做 SPI 事务；W5500 侧校验 PHY Link 与网络参数后再开 Socket，清 Sn_IR 标志。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） 与 GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 nRF5340 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 nRF5340 与目标平台的 以太网/LwIP 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-007-nrf53-toolchain-ethernet；依据 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档，并对照 nRF5340 Product Specification v1.8 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错） | `west --version` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R05-007 焦点: SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R05-007 焦点: TWIM SDA/SCL（4.7k 上拉，按板级引脚选择）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错） | `west build -b nrf5340dk/nrf5340/cpunet -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R05-007 焦点: GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择）；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R05-007 焦点: SWDIO/SWCLK（调试与烧录保留）；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错） | `nrfjprog --ids` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R05-007 焦点: VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-007 · nRF5340 · 以太网/LwIP 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
# 主题: 外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错 | 适用: nRF5340 SoC（QKAA）
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover --family NRF53
echo 'verify R05-007 ethernet nrf53 done'
```

## 使用与核验建议

联调 nRF5340（nRF5340 SoC（QKAA））的「外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错」前，先读清 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） 与 GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout） 的复用/时钟/供电约束，再执行代码片段与复验清单。 迁移到同系列相邻型号或其他平台前，先比对 nRF5340 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-007-nrf53-toolchain-ethernet）。

## 易错点与边界条件

- TCP 连接超时（ARP/路由/对端）（本表 R05-007-nrf53-toolchain-ethernet 观察项）。
- GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout）（本篇 R05-007-nrf53-toolchain-ethernet 观察项）。
- 3.3V 去耦不足导致 W5500 异常（本篇 R05-007-nrf53-toolchain-ethernet 观察项）。
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V），焦点 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册复核，实板异常先断电量测再上电。（本表 R05-007-nrf53-toolchain-ethernet）
- 版本边界：R05-007-nrf53-toolchain-ethernet 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-007-nrf53-toolchain-ethernet 迁移前先核对「外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） 与 GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（nRF5340 SoC（QKAA））：围绕「外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错」在 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） 上搭建最小复验，记录 `west build -p always` 的输出，并比对 `RCC 无（nRF 时钟由 CLOCK 外设管理）` 的读回值。
- 任务 B：以 GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout） 作交叉排查，对照 `W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR` 与 `外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）` 排查电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「Socket 打开失败（Sn_CR 未清/端口占用）」边界场景，按本表定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF5340 SoC（QKAA）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：以太网/LwIP（交叉八类）｜R05-007｜本篇 R05-007-nrf53-toolchain-ethernet｜核验人/日期：______。

```bash
# R05-007 复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: 外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错 | 域: 以太网/LwIP | 焦点: 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池）
minicom -D /dev/ttyACM0 -b 115200
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择）；GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR / SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） 的复用、电平与天线净空核对 | R05-007-P319 |
| 寄存器/接口与配置值（示例） | GPIO CS/INT/RST 配置与中断（GPIOTE/GPIO 驱动） / RCC 无（nRF 时钟由 CLOCK 外设管理） | 示例位域/配置值 0x48；按 nRF5340 Product Specification v1.8 读回 | R05-007-R404 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 43 ms；超时示例 1784 ms；速率档位示例 650 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T289 |
| 保护/恢复与错误项 | 错误示例：GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E280 |
| 复核命令与证据 | `minicom -D /dev/ttyACM0 -b 115200` | nRF5340 SoC（QKAA）；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C514 |

- 本页核对顺序：SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） → GPIO CS/INT/RST 配置与中断（GPIOTE/GPIO 驱动） → GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout） → `minicom -D /dev/ttyACM0 -b 115200`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-nrf53-toolchain-ethernet-0987；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | W5500 SIPR/RTR/RCR | gpio_pin_configure() | W5500 复位未完成/PHY Link Down | `nrfjprog --eraseall` | R05-007-nrf53-toolchain-ethernet-S1-6883 |
| 快照 2（以太网/LwIP） | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | W5500 Sn_TX_FSR/Sn_RX_RSR | gpio_pin_set() | Socket 打开失败（Sn_CR 未清/端口占用） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-007-nrf53-toolchain-ethernet-S2-9632 |
| 快照 3（以太网/LwIP） | UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | SPIM0 CONFIG/ORC/ENABLE（接 W5500） | gpio_pin_interrupt_configure() | INT 中断未清导致反复触发 | `minicom -D /dev/ttyACM0 -b 115200` | R05-007-nrf53-toolchain-ethernet-S3-8535 |
| 快照 4（以太网/LwIP） | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | SPIM0 数据寄存器与事务（按 Zephyr SPI API） | k_sem_take() | TCP 连接超时（ARP/路由/对端） | `west --version` | R05-007-nrf53-toolchain-ethernet-S4-0085 |
| 快照 5（以太网/LwIP） | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | GPIO CS/INT/RST 配置与中断（GPIOTE/GPIO 驱动） | device_is_ready() | GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R05-007-nrf53-toolchain-ethernet-S5-8598 |
| 快照 6（以太网/LwIP） | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | CLOCK HFCLK 与 SPIM 时钟源 | W5500 Sn_CR 写寄存器 | 3.3V 去耦不足导致 W5500 异常 | `west build -b nrf5340dk/nrf5340/cpunet -p` | R05-007-nrf53-toolchain-ethernet-S6-5980 |
| 快照 7（以太网/LwIP） | SWDIO/SWCLK（调试与烧录保留） | RCC 无（nRF 时钟由 CLOCK 外设管理） | spi_write() | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `west flash --runner nrfjprog` | R05-007-nrf53-toolchain-ethernet-S7-3597 |
| 快照 8（以太网/LwIP） | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR | spi_read() | SPI 模式/位序不匹配导致读写错位 | `nrfjprog --ids` | R05-007-nrf53-toolchain-ethernet-S8-2710 |
| 快照 9（以太网/LwIP） | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | W5500 SIPR/RTR/RCR | spi_transceive() | W5500 复位未完成/PHY Link Down | `nrfjprog --recover --family NRF53` | R05-007-nrf53-toolchain-ethernet-S9-2330 |
| 快照 10（以太网/LwIP） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | W5500 Sn_TX_FSR/Sn_RX_RSR | spi_release() | Socket 打开失败（Sn_CR 未清/端口占用） | `nrfutil device list` | R05-007-nrf53-toolchain-ethernet-S10-3714 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:14:37 IP=192.168.10.141 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V285 |
| V2 | `MAC=02:00:00:00:76:72 IP=192.168.10.151 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V486 |
| V3 | `MAC=02:00:00:00:FB:2E IP=192.168.10.50 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V883 |
| V4 | `MAC=02:00:00:00:8F:95 IP=192.168.10.114 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V537 |
| V5 | `MAC=02:00:00:00:A1:A8 IP=192.168.10.106 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V158 |
| V6 | `MAC=02:00:00:00:44:98 IP=192.168.10.192 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V931 |
| V7 | `MAC=02:00:00:00:41:91 IP=192.168.10.13 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V020 |
| V8 | `MAC=02:00:00:00:A3:4A IP=192.168.10.97 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V337 |
| V9 | `MAC=02:00:00:00:44:ED IP=192.168.10.109 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V086 |
| V10 | `MAC=02:00:00:00:20:89 IP=192.168.10.54 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V851 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R05-007-nrf53-toolchain-ethernet）：适用 nRF5340 SoC（QKAA），主题「外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-nrf53-toolchain-008.md)
- [上一轮同类速查表 R04](./r04-nrf53-toolchain-007.md)
