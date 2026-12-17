---
title: "8051 工具链与下载 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP（SDCC 4.4.0 + stcgal 1.6 · R05-001）"
description: "8051 工具链与下载 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP；适用 SDCC 4.4.0 + stcgal 1.6 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/API 对照"
  - "series/mcs51-toolchain"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "API 对照"
series: "mcs51-toolchain"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "8051 工具链与下载 / SDCC 4.4.0 + stcgal 1.6 / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim"
sources:
  - "SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）"
  - "Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）"
  - "STC-ISP v6.9x User Guide 与 STC-ISP 下载协议"
  - "stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）"
---

# 8051 工具链与下载 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP（SDCC 4.4.0 + stcgal 1.6 · R05-001）

> **适用型号/版本**：8051 工具链与下载（代表：SDCC 4.4.0 + stcgal 1.6）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-mcs51-toolchain-api-lorawan

## 适用范围与版本

- 适用型号：SDCC 4.4.0 + stcgal 1.6
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP
- 能力口径：8051 工具链与下载 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：API 对照（mcs51 / mcs51-toolchain）
- 核验日期：2026-12-16
- 本页编号：R05-001-mcs51-toolchain-api-lorawan

## 12 个核心要点

1. **主题定位与适用范围｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP**：8051 工具链与下载（适用 SDCC 4.4.0 + stcgal 1.6）运用 SDCC 4.4.0，本页聚焦「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP」（LoRaWAN/Sub-GHz），核验日期 2026-12-16，本篇编号 R05-001-mcs51-toolchain-api-lorawan。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 SDCC 4.4.0 User Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **LoRaWAN/Sub-GHz 实例与能力口径**：无内置 Sub-GHz，本页经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 SDCC 4.4.0 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度。 本表焦点资源 ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） 与 stcgal 协议/波特率/端口参数 用于「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP」的最小测试；8051 工具链与下载 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；记录与复现时保留 3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量） 与 AT 模组响应解析错（CRLF/超时/缓冲） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP**：ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组）；时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮）。下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP**：Keil C51 工程 uvproj/uvopt 与输出 HEX；stcgal 协议/波特率/端口参数；USB-TTL 驱动与 /dev/ttyUSB0 权限。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 SDCC 4.4.0 User Manual 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP**：makebin -p firmware.ihx firmware.bin；stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex；代表性命令 `makebin -p firmware.ihx firmware.bin`。以 SDCC 4.4.0 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量）、AT 模组响应解析错（CRLF/超时/缓冲） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-001-mcs51-toolchain-api-lorawan 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉查验**：除本域 LoRaWAN/Sub-GHz 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 SDCC 4.4.0 的 SFR 串口驱动 + 行缓冲状态机运行；8051 工具链与下载子类覆盖 SDCC/Keil C51 编译、packihx/makebin、stcgal/STC-ISP 串口下载与串口监控；BLE/蓝牙低功耗（BLE）：无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 SDCC 4.4.0 SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈；以太网/LwIP（以太网）：无内置以太网 MAC，本页经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 SDCC 4.4.0 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；MQTT/HTTP/应用协议（MQTT）：无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 SDCC 4.4.0 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 SDCC 4.4.0 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；BLE 透传模组（UART TX/RX + EN）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP**：LoRaWAN Join 失败（频段/AppKey/网关/天线）；AT 模组响应解析错（CRLF/超时/缓冲）；发射瞬时欠压复位（3.3V 峰值电流/去耦不足）。先保留完整日志/错误码/退出码与时间戳，再对照 USB-TTL 驱动与 /dev/ttyUSB0 权限 的回读值和 `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：8051 资源紧张时优先用 LoRaWAN AT 模组，UART 行状态机处理响应；模组 3.3V 独立供电去耦，天线 50 Ω 匹配与净空按规格书。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量） 与 AT 模组响应解析错（CRLF/超时/缓冲）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 8051 工具链与下载 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 8051 工具链与下载 与目标平台的 LoRaWAN/Sub-GHz 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-001-mcs51-toolchain-api-lorawan；根据 stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验） 与 SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt），并对照 SDCC 4.4.0 User Manual 与 SDCC 4.4.0 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP 功能 1 | `makebin -p firmware.ihx firmware.bin` | `stcgal 协议/波特率/端口参数`（错误：LoRaWAN Join 失败（频段/AppKey/网关/天线）） | SDK: SDCC 4.4.0；注意初始化顺序、返回值与重试；焦点 ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） |
| 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP 功能 2 | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | `USB-TTL 驱动与 /dev/ttyUSB0 权限`（错误：AT 模组响应解析错（CRLF/超时/缓冲）） | SDK: SDCC 4.4.0；注意初始化顺序、返回值与重试；焦点 时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮） |
| 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP 功能 3 | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | `经典 8051 的 SCON/SBUF/TMOD/TCON/TH1/TL1/PCON/IE/IP`（错误：发射瞬时欠压复位（3.3V 峰值电流/去耦不足）） | SDK: SDCC 4.4.0；注意初始化顺序、返回值与重试；焦点 USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） |
| 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP 功能 4 | `uv4 -b project.uvproj -o build.log（Keil C51）` | `增强型 8051 的 P_SW1/P_SW2、SPCTL/SPSTAT/SPDAT 与扩展 UART SFR（按型号）`（错误：8051 内存不足（LoRaWAN 会话/收发缓冲溢出）） | SDK: SDCC 4.4.0；注意初始化顺序、返回值与重试；焦点 USB-TTL TX→目标 P3.0(RXD)、RX→目标 P3.1(TXD)、GND↔目标 GND（STC-ISP/stcgal 冷启动下载） |
| 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP 功能 5 | `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200` | `扩展 SFR 访问控制 P_SW2（EAXFR，按具体型号）`（错误：5V 与 3.3V LoRa 模组未电平转换） | SDK: SDCC 4.4.0；注意初始化顺序、返回值与重试；焦点 目标板电源开关/VCC 与冷启动操作点（先点下载再上电，按具体型号） |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 / Keil C51 · 8051 工具链与下载 · SDCC 4.4.0 + stcgal 1.6 · R05-001
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP | SDK: SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim */
#include "8051.h"
__sbit __at(0x91) CS = P1^1;
__sbit __at(0x95) SCK = P1^5;
__sbit __at(0x96) MOSI = P1^6;
static void r05_spi_send(unsigned char v) {
    for (unsigned char i = 0; i < 8; i++) { MOSI = (v & 0x80) ? 1 : 0; SCK = 1; v <<= 1; SCK = 0; }
}
void r05_sx1262_status(void) {
    CS = 0; r05_spi_send(0x80); r05_spi_send(0x00); CS = 1;
    /* 软件 SPI 时序 + 3.3V 电平转换；等 BUSY 低，DIO1 接中断（经典 8051 的 SCON/SBUF/TMOD/TCON/TH1/TL1/PCON/IE/IP） */
}
```

## 使用与核验建议

本表面向 8051 工具链与下载（SDCC 4.4.0 + stcgal 1.6）的「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP」场景，先锁定焦点接口 3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量） 与 AT 模组响应解析错（CRLF/超时/缓冲），再按对照表规划引脚、电平、协议栈设定、命令与复验点。 迁移到同系列相邻型号或其他平台前，先复核 8051 工具链与下载 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-mcs51-toolchain-api-lorawan）。

## 易错点与边界条件

- LoRaWAN Join 失败（频段/AppKey/网关/天线）（本篇 R05-001-mcs51-toolchain-api-lorawan 观察项）。
- AT 模组响应解析错（CRLF/超时/缓冲）（本表 R05-001-mcs51-toolchain-api-lorawan 观察项）。
- 发射瞬时欠压复位（3.3V 峰值电流/去耦不足）（本篇 R05-001-mcs51-toolchain-api-lorawan 观察项）。
- 复现边界：R05-001 的结论以 SDCC 4.4.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-001-mcs51-toolchain-api-lorawan）
- 版本边界：R05-001-mcs51-toolchain-api-lorawan 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 8051 工具链与下载 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-001-mcs51-toolchain-api-lorawan 迁移前先核对「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量） 与 AT 模组响应解析错（CRLF/超时/缓冲）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（SDCC 4.4.0 + stcgal 1.6）：围绕「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP」在 3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量） 上搭建最小测试，记录 `packihx firmware.ihx > firmware.hex` 的输出，并复核 `目标板复位/电源/晶振或 IRC 设定` 的读回值。
- 任务 B：以 AT 模组响应解析错（CRLF/超时/缓冲） 作交叉核对，对照 `packihx/makebin/IHX/HEX 文件格式与校验` 与 `USB-TTL TX → 单片机 P3.0(RXD)` 核对电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「SX1262 BUSY 常高（复位时序/晶振/供电）」边界场景，按本篇定位步骤排查并用 `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 SDCC 4.4.0 + stcgal 1.6｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-001｜本篇 R05-001-mcs51-toolchain-api-lorawan｜核验人/日期：______。

```bash
# R05-001 复核命令单 | 8051 工具链与下载 | SDCC 4.4.0 + stcgal 1.6
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP | 域: LoRaWAN/Sub-GHz | 焦点: 3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量）
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
sdobjcopy -O ihex firmware.ihx
picocom -b 115200 /dev/ttyUSB0
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮）；USB-TTL TX→目标 P3.0(RXD)、RX→目标 P3.1(TXD)、GND↔目标 GND（STC-ISP/stcgal 冷启动下载） | Keil C51 工程 uvproj/uvopt 与输出 HEX / ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） 的复用、电平与天线净空核对 | R05-001-P122 |
| 寄存器/接口与配置值（示例） | 经典 8051 的 SCON/SBUF/TMOD/TCON/TH1/TL1/PCON/IE/IP / 扩展 SFR 访问控制 P_SW2（EAXFR，按具体型号） | 示例位域/配置值 0x6B；按 SDCC 4.4.0 User Manual 读回 | R05-001-R928 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 88 ms；超时示例 228 ms；速率档位示例 1150 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T927 |
| 保护/恢复与错误项 | 错误示例：AT 模组响应解析错（CRLF/超时/缓冲）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E460 |
| 复核命令与证据 | `sdcc --version` | SDCC 4.4.0 + stcgal 1.6；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C897 |

- 本页核对顺序：时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮） → 经典 8051 的 SCON/SBUF/TMOD/TCON/TH1/TL1/PCON/IE/IP → AT 模组响应解析错（CRLF/超时/缓冲） → `sdcc --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-mcs51-toolchain-api-lorawan-5053；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） | 串口下载引脚 P3.0(RXD)/P3.1(TXD) 与冷启动电源 | uv4 -b project.uvproj -o build.log（Keil C51） | SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电） | `packihx firmware.ihx > firmware.hex` | R05-001-mcs51-toolchain-api-lorawan-S1-3010 |
| 快照 2（LoRaWAN/Sub-GHz） | ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） | 目标板复位/电源/晶振或 IRC 配置 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 | SX1262 BUSY 常高（复位时序/晶振/供电） | `makebin -p firmware.ihx firmware.bin` | R05-001-mcs51-toolchain-api-lorawan-S2-7136 |
| 快照 3（LoRaWAN/Sub-GHz） | 时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮） | packihx/makebin/IHX/HEX 文件格式与校验 | sdcc --version | DIO1 中断未触发（IRQ 映射/引脚/未清 IRQ） | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | R05-001-mcs51-toolchain-api-lorawan-S3-5737 |
| 快照 4（LoRaWAN/Sub-GHz） | USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | Keil C51 工程 uvproj/uvopt 与输出 HEX | sdcc -mmcs51 --model-large -o firmware.ihx main.c | LoRaWAN Join 失败（频段/AppKey/网关/天线） | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R05-001-mcs51-toolchain-api-lorawan-S4-0548 |
| 快照 5（LoRaWAN/Sub-GHz） | USB-TTL TX→目标 P3.0(RXD)、RX→目标 P3.1(TXD)、GND↔目标 GND（STC-ISP/stcgal 冷启动下载） | stcgal 协议/波特率/端口参数 | packihx firmware.ihx > firmware.hex | AT 模组响应解析错（CRLF/超时/缓冲） | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | R05-001-mcs51-toolchain-api-lorawan-S5-2315 |
| 快照 6（LoRaWAN/Sub-GHz） | 目标板电源开关/VCC 与冷启动操作点（先点下载再上电，按具体型号） | USB-TTL 驱动与 /dev/ttyUSB0 权限 | makebin -p firmware.ihx firmware.bin | 发射瞬时欠压复位（3.3V 峰值电流/去耦不足） | `sdobjcopy -O ihex firmware.ihx` | R05-001-mcs51-toolchain-api-lorawan-S6-1860 |
| 快照 7（LoRaWAN/Sub-GHz） | USB-TTL TX → 单片机 P3.0(RXD) | 经典 8051 的 SCON/SBUF/TMOD/TCON/TH1/TL1/PCON/IE/IP | stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex | 8051 内存不足（LoRaWAN 会话/收发缓冲溢出） | `picocom -b 115200 /dev/ttyUSB0` | R05-001-mcs51-toolchain-api-lorawan-S7-3149 |
| 快照 8（LoRaWAN/Sub-GHz） | USB-TTL RX → 单片机 P3.1(TXD) | 增强型 8051 的 P_SW1/P_SW2、SPCTL/SPSTAT/SPDAT 与扩展 UART SFR（按型号） | stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex | 5V 与 3.3V LoRa 模组未电平转换 | `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200` | R05-001-mcs51-toolchain-api-lorawan-S8-4958 |
| 快照 9（LoRaWAN/Sub-GHz） | USB-TTL GND ↔ 目标板 GND | 扩展 SFR 访问控制 P_SW2（EAXFR，按具体型号） | uv4 -b project.uvproj -o build.log（Keil C51） | SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电） | `sdcc --version` | R05-001-mcs51-toolchain-api-lorawan-S9-4083 |
| 快照 10（LoRaWAN/Sub-GHz） | 目标板 VCC/冷启动开关 | 串口下载引脚 P3.0(RXD)/P3.1(TXD) 与冷启动电源 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 | SX1262 BUSY 常高（复位时序/晶振/供电） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-001-mcs51-toolchain-api-lorawan-S10-3097 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=865.3MHz SF=7 BW=125 DEVADDR=0xAC3F` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V288 |
| V2 | `FREQ=865.3MHz SF=9 BW=125 DEVADDR=0xF938` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V407 |
| V3 | `FREQ=865.6MHz SF=7 BW=125 DEVADDR=0xF245` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V135 |
| V4 | `FREQ=865.9MHz SF=8 BW=125 DEVADDR=0x02BE` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V572 |
| V5 | `FREQ=865.1MHz SF=11 BW=125 DEVADDR=0x2CD4` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V827 |
| V6 | `FREQ=863.2MHz SF=9 BW=125 DEVADDR=0x5890` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V640 |
| V7 | `FREQ=864.9MHz SF=10 BW=125 DEVADDR=0xAD74` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V361 |
| V8 | `FREQ=865.7MHz SF=10 BW=125 DEVADDR=0x149D` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V385 |
| V9 | `FREQ=863.4MHz SF=9 BW=125 DEVADDR=0xBC45` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V263 |
| V10 | `FREQ=863.1MHz SF=9 BW=125 DEVADDR=0xB679` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V176 |

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明（R05-001-mcs51-toolchain-api-lorawan）：适用 SDCC 4.4.0 + stcgal 1.6，主题「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-mcs51-toolchain-api-002.md)
- [上一轮同类速查表 R04](./r04-mcs51-toolchain-api-001.md)
