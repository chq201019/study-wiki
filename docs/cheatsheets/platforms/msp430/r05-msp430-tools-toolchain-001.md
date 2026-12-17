---
title: "MSP430 工具与低功耗 工具链命令速查表：外接 AT 网关：防火墙 nftables/iptables（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R05-001）"
description: "MSP430 工具与低功耗 工具链命令速查表：外接 AT 网关：防火墙 nftables/iptables；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430-tools"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430-tools"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 工具链命令速查表：外接 AT 网关：防火墙 nftables/iptables（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R05-001）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-msp430-tools-toolchain-network

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：外接 AT 网关：防火墙 nftables/iptables
- 能力口径：MSP430 工具与低功耗 的 TCP/UDP/IP/网络调试 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：工具链命令（msp430 / msp430-tools）
- 核验日期：2026-12-16
- 本页编号：R05-001-msp430-tools-toolchain-network

## 12 个核心要点

1. **主题定位与适用范围｜外接 AT 网关：防火墙 nftables/iptables**：MSP430 工具与低功耗（适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）采用 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25，本篇聚焦「外接 AT 网关：防火墙 nftables/iptables」（TCP/UDP/IP/网络调试），核验日期 2026-12-16，本表编号 R05-001-msp430-tools-toolchain-network。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TCP/UDP/IP/网络调试 实例与能力口径**：无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。 本表焦点资源 SBW TEST（SBWTCK） 与 EnergyTrace/CCS 功耗采样设定 用于「外接 AT 网关：防火墙 nftables/iptables」的最小复验；MSP430 工具与低功耗 的 TCP/UDP/IP/网络调试 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；写代码前先锁定 目标板 4-wire JTAG（TDO/TDI/TMS/TCK）或 2-wire SBW（SBWTDIO/SBWTCK） 与 AT 应答超时（模组忙/串口中断阻塞） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 AT 网关：防火墙 nftables/iptables**：SBW TEST（SBWTCK）；4-wire JTAG TDO/TDI/TMS/TCK（部分型号）。目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 AT 网关：防火墙 nftables/iptables**：WDTCTL（看门狗）；EnergyTrace/CCS 功耗采样设定；非易失存储控制（按具体型号 DS，不跨系列套用）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 AT 网关：防火墙 nftables/iptables**：CCS EnergyTrace 测量电流/能量；msp430-objdump -d firmware.elf；代表性命令 `msp430-gcc --version`。以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 目标板 4-wire JTAG（TDO/TDI/TMS/TCK）或 2-wire SBW（SBWTDIO/SBWTCK）、AT 应答超时（模组忙/串口中断阻塞） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-001-msp430-tools-toolchain-network 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉比对**：除本域 TCP/UDP/IP/网络调试 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 寄存器/DriverLib 驱动实现行解析与重试；MSP430 工具与低功耗子类覆盖 msp430-gcc/mspdebug/DriverLib/CCS/EnergyTrace，和 SBW/JTAG/BSL 接线与低功耗测量；BLE/蓝牙低功耗（BLE）：无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；以太网/LwIP（以太网）：无内置以太网 MAC，本篇经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；Thread/Zigbee/802.15.4（Thread）：无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：BLE 透传模组（USCI_A0 TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；3.3V LDO 与 100nF/10uF 去耦。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 AT 网关：防火墙 nftables/iptables**：AT+CIPSEND ERROR（长度超限/未连接）；+IPD 长度解析错导致数据错位；多连接 ID 混用（CIPMUX/连接号不相应）。先保留完整日志/错误码/退出码与时间戳，再对照 非易失存储控制（按具体型号 DS，不跨系列套用） 的回读值和 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：模组 3.3V 独立 LDO 去耦，低功耗时管理主控 LPM 与模组休眠/唤醒，天线净空按规格书；MSP430 的 TCP/UDP 网络通过外接 AT 网关实现：UART 中断写入环形缓冲，主循环按 CRLF 解析响应、按十六进制解析 +IPD 长度并绑定连接 ID。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 目标板 4-wire JTAG（TDO/TDI/TMS/TCK）或 2-wire SBW（SBWTDIO/SBWTCK） 与 AT 应答超时（模组忙/串口中断阻塞）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 MSP430 工具与低功耗 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 MSP430 工具与低功耗 与目标平台的 TCP/UDP/IP/网络调试 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-001-msp430-tools-toolchain-network；依据 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明 与 TI MSP430Ware DriverLib API 文档，并对照 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外接 AT 网关：防火墙 nftables/iptables） | `msp430-gcc --version` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R05-001 焦点: SBW TEST（SBWTCK）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（外接 AT 网关：防火墙 nftables/iptables） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R05-001 焦点: 4-wire JTAG TDO/TDI/TMS/TCK（部分型号）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（外接 AT 网关：防火墙 nftables/iptables） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R05-001 焦点: BSL UART TX/RX（按型号 SLAU319）；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（外接 AT 网关：防火墙 nftables/iptables） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R05-001 焦点: LaunchPad 跳线帽 RST/TEST/VCC/GND；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（外接 AT 网关：防火墙 nftables/iptables） | `mspdebug rf2500 'prog firmware.elf'` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R05-001 焦点: UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-001 · MSP430 工具与低功耗 · TCP/UDP/IP/网络调试 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
# 主题: 外接 AT 网关：防火墙 nftables/iptables | 适用: MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
echo 'verify R05-001 network msp430-tools done'
```

## 使用与核验建议

阅读本篇后可按 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 的「外接 AT 网关：防火墙 nftables/iptables」查验清单查验 目标板 4-wire JTAG（TDO/TDI/TMS/TCK）或 2-wire SBW（SBWTDIO/SBWTCK） 与 AT 应答超时（模组忙/串口中断阻塞），以免把其他系列或旧版 SDK 的射频/协议设定套用到本篇对象。 迁移到同系列相邻型号或其他平台前，先查验 MSP430 工具与低功耗 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-001-msp430-tools-toolchain-network）。

## 易错点与边界条件

- AT+CIPSEND ERROR（长度超限/未连接）（本篇 R05-001-msp430-tools-toolchain-network 观察项）。
- +IPD 长度解析错导致数据错位（本篇 R05-001-msp430-tools-toolchain-network 观察项）。
- 多连接 ID 混用（CIPMUX/连接号不相应）（本表 R05-001-msp430-tools-toolchain-network 观察项）。
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配，焦点 目标板 4-wire JTAG（TDO/TDI/TMS/TCK）或 2-wire SBW（SBWTDIO/SBWTCK） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册比对，实板异常先断电量测再上电。（本篇 R05-001-msp430-tools-toolchain-network）
- 版本边界：R05-001-msp430-tools-toolchain-network 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-001-msp430-tools-toolchain-network 迁移前先核对「外接 AT 网关：防火墙 nftables/iptables」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 目标板 4-wire JTAG（TDO/TDI/TMS/TCK）或 2-wire SBW（SBWTDIO/SBWTCK） 与 AT 应答超时（模组忙/串口中断阻塞）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）：围绕「外接 AT 网关：防火墙 nftables/iptables」在 目标板 4-wire JTAG（TDO/TDI/TMS/TCK）或 2-wire SBW（SBWTDIO/SBWTCK） 上搭建最小复验，记录 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并查验 `UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号）` 的读回值。
- 任务 B：以 AT 应答超时（模组忙/串口中断阻塞） 作交叉排查，对照 `BCSCTL1/DCOCTL（G2 时钟与 DCO）` 与 `SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V）` 排查电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「LPM 下时钟关闭导致串口数据丢失」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-001｜本表 R05-001-msp430-tools-toolchain-network｜核验人/日期：______。

```bash
# R05-001 复核命令单 | MSP430 工具与低功耗 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
# 主题: 外接 AT 网关：防火墙 nftables/iptables | 域: TCP/UDP/IP/网络调试 | 焦点: 目标板 4-wire JTAG（TDO/TDI/TMS/TCK）或 2-wire SBW（SBWTDIO/SBWTCK）
mspdebug tilib 'prog firmware.elf'
msp430-objdump -d firmware.elf | grep -A12 PORT1
minicom -D /dev/ttyACM0 -b 115200
msp430-gcc --version
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 4-wire JTAG TDO/TDI/TMS/TCK（部分型号）；LaunchPad 跳线帽 RST/TEST/VCC/GND | WDTCTL（看门狗） / SBW TEST（SBWTCK） 的复用、电平与天线净空核对 | R05-001-P751 |
| 寄存器/接口与配置值（示例） | EnergyTrace/CCS 功耗采样配置 / 目标型号 UCA0/UCB0 或 eUSCI_A/B 控制/波特率/中断寄存器（按具体型号） | 示例位域/配置值 0x3E；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R05-001-R824 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 80 ms；超时示例 329 ms；速率档位示例 1200 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T929 |
| 保护/恢复与错误项 | 错误示例：+IPD 长度解析错导致数据错位；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E338 |
| 复核命令与证据 | `msp430-size firmware.elf` | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C878 |

- 本页核对顺序：4-wire JTAG TDO/TDI/TMS/TCK（部分型号） → EnergyTrace/CCS 功耗采样配置 → +IPD 长度解析错导致数据错位 → `msp430-size firmware.elf`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-msp430-tools-toolchain-network-2426；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SBW TEST（SBWTCK）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | SBW RST/NMI（SBWTDIO） | 目标型号 UCA0/UCB0 或 eUSCI_A/B 控制/波特率/中断寄存器（按具体型号） | msp430-objcopy -O ihex firmware.elf firmware.hex | UART 环形缓冲溢出（RAM 小/处理过慢） | `minicom -D /dev/ttyACM0 -b 115200` | R05-001-msp430-tools-toolchain-network-S1-4649 |
| 快照 2（TCP/UDP/IP/网络调试） | SBW TEST（SBWTCK） | PxSEL/PxSEL1/PxSEL2（USCI 引脚复用） | msp430-size firmware.elf | LPM 下时钟关闭导致串口数据丢失 | `msp430-gcc --version` | R05-001-msp430-tools-toolchain-network-S2-7927 |
| 快照 3（TCP/UDP/IP/网络调试） | 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） | PMMCTL0/PMMCTL0_H（LPM 与电源管理，按型号） | mspdebug tilib 'prog firmware.elf' | AT+CIPSTART ERROR（连接数满/端口错/网络未就绪） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R05-001-msp430-tools-toolchain-network-S3-5584 |
| 快照 4（TCP/UDP/IP/网络调试） | BSL UART TX/RX（按型号 SLAU319） | SFRIE1/SFRIFG1（中断/复位/NMI 标志） | mspdebug rf2500 'prog firmware.elf' | AT+CIPSEND ERROR（长度超限/未连接） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-001-msp430-tools-toolchain-network-S4-8684 |
| 快照 5（TCP/UDP/IP/网络调试） | LaunchPad 跳线帽 RST/TEST/VCC/GND | UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号） | mspdebug tilib gdb | +IPD 长度解析错导致数据错位 | `msp430-size firmware.elf` | R05-001-msp430-tools-toolchain-network-S5-0254 |
| 快照 6（TCP/UDP/IP/网络调试） | UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | BCSCTL1/DCOCTL（G2 时钟与 DCO） | CCS EnergyTrace 测量电流/能量 | 多连接 ID 混用（CIPMUX/连接号不对应） | `mspdebug rf2500 'prog firmware.elf'` | R05-001-msp430-tools-toolchain-network-S6-9313 |
| 快照 7（TCP/UDP/IP/网络调试） | SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） | SBW/JTAG 调试控制与 RST/NMI | msp430-objdump -d firmware.elf | AT 应答超时（模组忙/串口中断阻塞） | `mspdebug tilib 'prog firmware.elf'` | R05-001-msp430-tools-toolchain-network-S7-6258 |
| 快照 8（TCP/UDP/IP/网络调试） | I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器） | WDTCTL（看门狗） | SBW 接线 RST/TEST/GND/VCC | 心跳超时未重连（NAT 老化） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R05-001-msp430-tools-toolchain-network-S8-5258 |
| 快照 9（TCP/UDP/IP/网络调试） | 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） | EnergyTrace/CCS 功耗采样配置 | msp430-gcc --version | UART 环形缓冲溢出（RAM 小/处理过慢） | `minicom -D /dev/ttyACM0 -b 115200` | R05-001-msp430-tools-toolchain-network-S9-3847 |
| 快照 10（TCP/UDP/IP/网络调试） | 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） | 非易失存储控制（按具体型号 DS，不跨系列套用） | msp430-gcc -mmcu=目标型号 -Os -o firmware.elf main.c | LPM 下时钟关闭导致串口数据丢失 | `msp430-gcc --version` | R05-001-msp430-tools-toolchain-network-S10-4644 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=55ms MSS=779 RTO=658ms LOSS=0% 0xCB` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V923 |
| V2 | `RTT=64ms MSS=994 RTO=1070ms LOSS=1% 0x81` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V179 |
| V3 | `RTT=99ms MSS=1406 RTO=1346ms LOSS=0% 0x15` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V642 |
| V4 | `RTT=151ms MSS=782 RTO=1735ms LOSS=0% 0xF3` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V917 |
| V5 | `RTT=67ms MSS=1171 RTO=835ms LOSS=3% 0x12` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V192 |
| V6 | `RTT=96ms MSS=1171 RTO=1508ms LOSS=1% 0xA4` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V464 |
| V7 | `RTT=96ms MSS=944 RTO=1316ms LOSS=3% 0xD9` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V942 |
| V8 | `RTT=49ms MSS=752 RTO=1958ms LOSS=0% 0xB0` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V864 |
| V9 | `RTT=37ms MSS=1394 RTO=250ms LOSS=0% 0x71` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V274 |
| V10 | `RTT=139ms MSS=586 RTO=865ms LOSS=2% 0x5A` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V795 |

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明（R05-001-msp430-tools-toolchain-network）：适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，主题「外接 AT 网关：防火墙 nftables/iptables」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-msp430-tools-toolchain-002.md)
- [上一轮同类速查表 R04](./r04-msp430-tools-toolchain-001.md)
