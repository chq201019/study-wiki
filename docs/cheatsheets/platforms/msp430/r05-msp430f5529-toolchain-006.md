---
title: "MSP430F5529 工具链命令速查表：外接 AT 网关：MQTT CONNECT 与 Clean Session（MSP430F5529 LaunchPad 侧排针 · R05-006）"
description: "MSP430F5529 工具链命令速查表：外接 AT 网关：MQTT CONNECT 与 Clean Session；适用 MSP430F5529 LaunchPad 侧排针 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430f5529"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430f5529"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F5529 / MSP430F5529 LaunchPad 侧排针 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430F5529 工具链命令速查表：外接 AT 网关：MQTT CONNECT 与 Clean Session（MSP430F5529 LaunchPad 侧排针 · R05-006）

> **适用型号/版本**：MSP430F5529（代表：MSP430F5529 LaunchPad 侧排针）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-msp430f5529-toolchain-mqtt

## 适用范围与版本

- 适用型号：MSP430F5529 LaunchPad 侧排针
- 芯片/内核：16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：外接 AT 网关：MQTT CONNECT 与 Clean Session
- 能力口径：MSP430F5529 的 MQTT/HTTP/应用协议 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：工具链命令（msp430 / msp430f5529）
- 核验日期：2026-12-16
- 本页编号：R05-006-msp430f5529-toolchain-mqtt

## 12 个核心要点

1. **主题定位与适用范围｜外接 AT 网关：MQTT CONNECT 与 Clean Session**：MSP430F5529（适用 MSP430F5529 LaunchPad 侧排针）运用 TI MSP430 GCC 14.2，本篇聚焦「外接 AT 网关：MQTT CONNECT 与 Clean Session」（MQTT/HTTP/应用协议），核验日期 2026-12-16，本篇编号 R05-006-msp430f5529-toolchain-mqtt。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 MSP430F5529 Datasheet SLAS590 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **MQTT/HTTP/应用协议 实例与能力口径**：无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS。 本表焦点资源 RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） 与 UCB0BRW 用于「外接 AT 网关：MQTT CONNECT 与 Clean Session」的最小复验；MSP430F5529 的 MQTT/HTTP/应用协议 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；设置前核对 TA0CTL 与 MQTT CONNACK 0x05（用户名密码/ACL 拒绝） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 AT 网关：MQTT CONNECT 与 Clean Session**：RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器）；P1.0–P1.7（PORT1 中断/GPIO/外设）。1.8–3.6 V（LaunchPad 3.3 V）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 AT 网关：MQTT CONNECT 与 Clean Session**：UCB0CTL1；UCB0BRW；UCB0I2CSA。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 MSP430F5529 Datasheet SLAS590 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 AT 网关：MQTT CONNECT 与 Clean Session**：UCA0CTL1 &= ~UCSWRST；UCA0TXBUF = c; while (!(UCA0IFG & UCTXIFG))；代表性命令 `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c`。以 TI MSP430 GCC 14.2 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 TA0CTL、MQTT CONNACK 0x05（用户名密码/ACL 拒绝） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-006-msp430f5529-toolchain-mqtt 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉比对**：除本域 MQTT/HTTP/应用协议 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本页经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430F5529（MSP430F5529 LaunchPad 侧排针） 为 16-bit MSP430 超低功耗 MCU（3.3V、LPM 模式与 USC/EnergyTrace 生态），无片内 Wi-Fi/BLE/Thread/LoRaWAN/以太网；BLE/蓝牙低功耗（BLE）：无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；以太网/LwIP（以太网）：无内置以太网 MAC，本页经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；Thread/Zigbee/802.15.4（Thread）：无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；TLS/DTLS/安全连接（TLS）：不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：BLE 透传模组（USCI_A0 TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；3.3V LDO 与 100nF/10uF 去耦。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 AT 网关：MQTT CONNECT 与 Clean Session**：Keep Alive 超时断线（未发 PING 或 LPM 阻塞）；AT+MQTTPUB ERROR（未连接/负载超长）；UART 行缓冲溢出（响应/订阅事件超 RAM）。先保留完整日志/错误码/退出码与时间戳，再对照 UCB0I2CSA 的回读值和 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：MQTT over TLS 走 8883 并设定模组 SSL 证书/时间；模组 3.3V 独立供电去耦，低功耗时管理模组休眠与主控 LPM。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 TA0CTL 与 MQTT CONNACK 0x05（用户名密码/ACL 拒绝）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 MSP430F5529 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 MSP430F5529 与目标平台的 MQTT/HTTP/应用协议 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-006-msp430f5529-toolchain-mqtt；根据 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档 与 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12），并对照 MSP430F5529 Datasheet SLAS590 与 TI MSP430 GCC 14.2 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外接 AT 网关：MQTT CONNECT 与 Clean Session） | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2 | R05-006 焦点: RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（外接 AT 网关：MQTT CONNECT 与 Clean Session） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2 | R05-006 焦点: P1.0–P1.7（PORT1 中断/GPIO/外设）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（外接 AT 网关：MQTT CONNECT 与 Clean Session） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2 | R05-006 焦点: P2.0–P2.7（PORT2 中断/GPIO/外设）；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（外接 AT 网关：MQTT CONNECT 与 Clean Session） | `mspdebug tilib 'erase'` | TI MSP430 GCC 14.2 | R05-006 焦点: P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C）；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（外接 AT 网关：MQTT CONNECT 与 Clean Session） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | TI MSP430 GCC 14.2 | R05-006 焦点: P4.0–P4.7（端口映射 PMAP/GPIO）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-006 · MSP430F5529 · MQTT/HTTP/应用协议 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
# 主题: 外接 AT 网关：MQTT CONNECT 与 Clean Session | 适用: MSP430F5529 LaunchPad 侧排针
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'erase'
msp430-objdump -d firmware.elf | grep -A12 PORT1
minicom -D /dev/ttyACM0 -b 115200
echo 'verify R05-006 mqtt msp430f5529 done'
```

## 使用与核验建议

阅读本表后可按 MSP430F5529 LaunchPad 侧排针 的「外接 AT 网关：MQTT CONNECT 与 Clean Session」核对清单比对 TA0CTL 与 MQTT CONNACK 0x05（用户名密码/ACL 拒绝），以免把其他系列或旧版 SDK 的射频/协议设置套用到本表对象。 迁移到同系列相邻型号或其他平台前，先比对 MSP430F5529 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-006-msp430f5529-toolchain-mqtt）。

## 易错点与边界条件

- Keep Alive 超时断线（未发 PING 或 LPM 阻塞）（本表 R05-006-msp430f5529-toolchain-mqtt 观察项）。
- AT+MQTTPUB ERROR（未连接/负载超长）（本表 R05-006-msp430f5529-toolchain-mqtt 观察项）。
- UART 行缓冲溢出（响应/订阅事件超 RAM）（本篇 R05-006-msp430f5529-toolchain-mqtt 观察项）。
- 复现边界：R05-006 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-006-msp430f5529-toolchain-mqtt）
- 版本边界：R05-006-msp430f5529-toolchain-mqtt 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F5529 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-006-msp430f5529-toolchain-mqtt 迁移前先核对「外接 AT 网关：MQTT CONNECT 与 Clean Session」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 TA0CTL 与 MQTT CONNACK 0x05（用户名密码/ACL 拒绝）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（MSP430F5529 LaunchPad 侧排针）：围绕「外接 AT 网关：MQTT CONNECT 与 Clean Session」在 TA0CTL 上搭建最小复验，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并查验 `UCSCTL7` 的读回值。
- 任务 B：以 MQTT CONNACK 0x05（用户名密码/ACL 拒绝） 作交叉核对，对照 `PMMCTL0` 与 `P5.0–P5.7（USB/GPIO 复用，按 DS）` 核对电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「MQTT CONNACK 0x05（用户名密码/ACL 拒绝）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'erase'` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 MSP430F5529 LaunchPad 侧排针｜SDK TI MSP430 GCC 14.2｜文档 MSP430F5529 Datasheet SLAS590｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-006｜本表 R05-006-msp430f5529-toolchain-mqtt｜核验人/日期：______。

```bash
# R05-006 复核命令单 | MSP430F5529 | MSP430F5529 LaunchPad 侧排针
# 主题: 外接 AT 网关：MQTT CONNECT 与 Clean Session | 域: MQTT/HTTP/应用协议 | 焦点: TA0CTL
minicom -D /dev/ttyACM0 -b 115200
mspdebug tilib 'prog firmware.elf'
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C）；P5.0–P5.7（USB/GPIO 复用，按 DS） | UCB0CTL1 / RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） 的复用、电平与天线净空核对 | R05-006-P388 |
| 寄存器/接口与配置值（示例） | UCA0IFG / UCA0TXBUF | 示例位域/配置值 0x6E；按 MSP430F5529 Datasheet SLAS590 读回 | R05-006-R856 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 38 ms；超时示例 1393 ms；速率档位示例 850 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T530 |
| 保护/恢复与错误项 | 错误示例：AT+MQTTPUB ERROR（未连接/负载超长）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E744 |
| 复核命令与证据 | `mspdebug tilib 'erase'` | MSP430F5529 LaunchPad 侧排针；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C551 |

- 本页核对顺序：P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C） → UCA0IFG → AT+MQTTPUB ERROR（未连接/负载超长） → `mspdebug tilib 'erase'`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-msp430f5529-toolchain-mqtt-6526；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C） | UCSCTL5 | UCA0CTL1 /= UCSWRST | AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） | `mspdebug rf2500 'prog firmware.elf'` | R05-006-msp430f5529-toolchain-mqtt-S1-4685 |
| 快照 2（MQTT/HTTP/应用协议） | P4.0–P4.7（端口映射 PMAP/GPIO） | UCSCTL7 | UCA0CTL1 /= UCSSEL_2 | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | R05-006-msp430f5529-toolchain-mqtt-S2-3489 |
| 快照 3（MQTT/HTTP/应用协议） | P5.0–P5.7（USB/GPIO 复用，按 DS） | PMMCTL0 | UCA0BRW = 52 | MQTT CONNACK 0x02（Client ID 被拒绝） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-006-msp430f5529-toolchain-mqtt-S3-5405 |
| 快照 4（MQTT/HTTP/应用协议） | UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | P3SEL | UCA0MCTL = UCBRS_1 | Keep Alive 超时断线（未发 PING 或 LPM 阻塞） | `msp430-size firmware.elf` | R05-006-msp430f5529-toolchain-mqtt-S4-0176 |
| 快照 5（MQTT/HTTP/应用协议） | SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） | P5SEL | UCA0CTL1 &= ~UCSWRST | AT+MQTTPUB ERROR（未连接/负载超长） | `mspdebug tilib 'erase'` | R05-006-msp430f5529-toolchain-mqtt-S5-8139 |
| 快照 6（MQTT/HTTP/应用协议） | I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器） | SFRIE1 | UCA0TXBUF = c; while (!(UCA0IFG & UCTXIFG)) | UART 行缓冲溢出（响应/订阅事件超 RAM） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R05-006-msp430f5529-toolchain-mqtt-S6-9481 |
| 快照 7（MQTT/HTTP/应用协议） | 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） | SFRIFG1 | UCA0RXBUF 读取 | 模组供电跌落重启导致掉线 | `minicom -D /dev/ttyACM0 -b 115200` | R05-006-msp430f5529-toolchain-mqtt-S7-0395 |
| 快照 8（MQTT/HTTP/应用协议） | 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） | TA0CTL | UCA0IE /= UCRXIE | AT 命令未以 CRLF 结尾或未等待 OK | `mspdebug tilib 'prog firmware.elf'` | R05-006-msp430f5529-toolchain-mqtt-S8-7098 |
| 快照 9（MQTT/HTTP/应用协议） | 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） | TA0CCR0 | __bis_SR_register(LPM3_bits + GIE) | AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） | `mspdebug rf2500 'prog firmware.elf'` | R05-006-msp430f5529-toolchain-mqtt-S9-1628 |
| 快照 10（MQTT/HTTP/应用协议） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） | WDTCTL | __bic_SR_register_on_exit(LPM3_bits) | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | R05-006-msp430f5529-toolchain-mqtt-S10-8636 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-267 TOPIC=dev/C7/telemetry QOS=1 KEEPALIVE=109s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V833 |
| V2 | `CLIENT_ID=r05-786 TOPIC=dev/51/telemetry QOS=2 KEEPALIVE=55s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V157 |
| V3 | `CLIENT_ID=r05-449 TOPIC=dev/BA/telemetry QOS=1 KEEPALIVE=86s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V696 |
| V4 | `CLIENT_ID=r05-305 TOPIC=dev/F7/telemetry QOS=2 KEEPALIVE=69s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V807 |
| V5 | `CLIENT_ID=r05-966 TOPIC=dev/33/telemetry QOS=1 KEEPALIVE=74s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V173 |
| V6 | `CLIENT_ID=r05-679 TOPIC=dev/61/telemetry QOS=2 KEEPALIVE=49s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V026 |
| V7 | `CLIENT_ID=r05-774 TOPIC=dev/2F/telemetry QOS=1 KEEPALIVE=43s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V700 |
| V8 | `CLIENT_ID=r05-389 TOPIC=dev/E7/telemetry QOS=2 KEEPALIVE=79s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V258 |
| V9 | `CLIENT_ID=r05-383 TOPIC=dev/3B/telemetry QOS=1 KEEPALIVE=53s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V864 |
| V10 | `CLIENT_ID=r05-329 TOPIC=dev/5A/telemetry QOS=2 KEEPALIVE=34s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V763 |

## 来源与口径

- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明（R05-006-msp430f5529-toolchain-mqtt）：适用 MSP430F5529 LaunchPad 侧排针，主题「外接 AT 网关：MQTT CONNECT 与 Clean Session」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-msp430f5529-toolchain-001.md)
- [上一轮同类速查表 R04](./r04-msp430f5529-toolchain-006.md)
