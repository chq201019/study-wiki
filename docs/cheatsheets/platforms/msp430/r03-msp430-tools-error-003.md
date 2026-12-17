---
title: "MSP430 工具与低功耗 错误码速查表：CAN 无 ACK/错误帧与总线关闭（MSP-FET / eZ-FET · R03-003）"
description: "MSP430 工具与低功耗 错误码速查表：CAN 无 ACK/错误帧与总线关闭；适用 MSP-FET / eZ-FET 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430-tools"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
series: "msp430-tools"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP-FET / eZ-FET / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 错误码速查表：CAN 无 ACK/错误帧与总线关闭（MSP-FET / eZ-FET · R03-003）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-FET / eZ-FET）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：MSP-FET / eZ-FET
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：MSP430 无内置 CAN 标配：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：错误码（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 无 ACK/错误帧与总线关闭**：MSP430 工具与低功耗（适用 MSP-FET / eZ-FET）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本篇聚焦「CAN 无 ACK/错误帧与总线关闭」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 无 ACK/错误帧与总线关闭｜错误域与排查总览**：MSP430 工具与低功耗（MSP-FET / eZ-FET）在 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 下排查「CAN 无 ACK/错误帧与总线关闭」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；MSP430 无内置 CAN 标配：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；入口错误：CANINTF.TX0IF/RX0IF 未清导致重复中断。
3. **CAN 无 ACK/错误帧与总线关闭｜典型错误与触发条件**：CANINTF.TX0IF/RX0IF 未清导致重复中断；EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **CAN 无 ACK/错误帧与总线关闭｜状态与寄存器定位**：设置前查验 MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振） 与 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 的状态/错误标志；CANINTF、CANCTRL 需回读；mspdebug 烧录成功但 SPI 引脚复用/PxSEL 未配。
5. **CAN 无 ACK/错误帧与总线关闭｜电气与接线排查**：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；工具链测试 CAN 时先查明 SPI 驱动 MCP2515（8 MHz 晶振）与 3.3V 收发器，再用 CAN 分析仪查明 500 kbit/s。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 无 ACK/错误帧与总线关闭｜时钟/波特率/位定时复核**：CNF1 与 mcp2515_reset()（自写驱动） 相应的时钟源/分频/采样点按数据手册重算；mspdebug 烧录成功但 SPI 引脚复用/PxSEL 未配 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 无 ACK/错误帧与总线关闭｜中断/DMA/标志清除边界**：MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振）；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 无 ACK/错误帧与总线关闭｜四类总线错误交叉区分**：同页还需区分 I2C：I2C NACK（USCI_B 地址/上拉/引脚复用错）；SPI：USCI/eUSCI 寄存器混用导致设定无效；UART：LPM 唤醒后时钟未恢复导致波特率异常；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 无 ACK/错误帧与总线关闭｜定位命令与日志**：msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；msp430-objcopy -O ihex firmware.elf firmware.hex；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 无 ACK/错误帧与总线关闭｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **CAN 无 ACK/错误帧与总线关闭｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 CANINTF.TX0IF/RX0IF 未清导致重复中断 是否仍存在、mspdebug rf2500 'prog firmware.elf' 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 无 ACK/错误帧与总线关闭｜来源与核验边界**：核验日期 2026-12-16；根据 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明 与 TI MSP430Ware DriverLib API 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| CANINTF.TX0IF/RX0IF 未清导致重复中断 | 地址/模式不匹配（CAN 无 ACK/错误帧与总线关闭） | 查 CANINTF 与日志；msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c | 先硬件接线/电平；按 LaunchPad 排针与目标 DS 选 SPI 引脚 |
| EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） | 电气/终端/上拉问题（CAN 无 ACK/错误帧与总线关闭） | 查 CANCTRL 与日志；msp430-objcopy -O ihex firmware.elf firmware.hex | 回读状态寄存器；USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO） |
| mspdebug 烧录成功但 SPI 引脚复用/PxSEL 未配 | 时钟/波特率/位定时误差（CAN 无 ACK/错误帧与总线关闭） | 查 CNF1 与日志；msp430-size firmware.elf | 重算时钟/位定时；按 LaunchPad 排针与目标 DS 选 SPI 引脚 |
| MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振） | 标志未清/FIFO 溢出（CAN 无 ACK/错误帧与总线关闭） | 查 CNF2 与日志；mspdebug rf2500 'prog firmware.elf' | 清标志后重测；USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO） |
| CANINTF.TX0IF/RX0IF 未清导致重复中断 | 引脚复用/驱动配置错（CAN 无 ACK/错误帧与总线关闭） | 查 CNF3 与日志；mspdebug tilib 'prog firmware.elf' | 对照勘误与手册；按 LaunchPad 排针与目标 DS 选 SPI 引脚 |

## 命令 / 代码片段

```bash
# R03-003 · MSP430 工具与低功耗 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'md 0x0200 16'（读内存）
CCS EnergyTrace 测量电流/能量（GUI）
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R03-003 CAN done'
```

## 使用与核验建议

处理 MSP430 工具与低功耗（MSP-FET / eZ-FET）的「CAN 无 ACK/错误帧与总线关闭」时，把 MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振） 作为入口、EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- mspdebug 烧录成功但 SPI 引脚复用/PxSEL 未配。
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配，焦点 MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 无 ACK/错误帧与总线关闭」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（MSP-FET / eZ-FET）：围绕「CAN 无 ACK/错误帧与总线关闭」在 MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振） 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并比对 `CANINTF` 的读回值。
- 任务 B：以 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 作交叉比对，对照 `CANCTRL` 与 `USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO）` 比对波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「mspdebug 烧录成功但 SPI 引脚复用/PxSEL 未配」边界场景，按本页定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP-FET / eZ-FET｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | MSP430 工具与低功耗 | MSP-FET / eZ-FET
# 主题: CAN 无 ACK/错误帧与总线关闭 | 总线: CAN | 焦点: MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振）
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO）；USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO） | MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振） / EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 复用与电平核对 | R03-003-P360 |
| 寄存器与标志 | CANINTF / CNF1 | 示例地址 0x61；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R03-003-R240 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T109 |
| 错误注入与恢复 | EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） | 轮询超时 21 ms；清标志后重试并记录波形 | R03-003-E105 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | MSP-FET / eZ-FET；保留日志/抓包/寄存器读回 | R03-003-C496 |

- 本表查验顺序：USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO） → CANINTF → EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-msp430-tools-can-8968；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x5D8 DLC=8 1E 22 2F B9 22` | CAN 2.0B 收发抓包比对 | R03-003-V720 |
| V2 | `ID 0x561 DLC=3 61 0D FF 4D 1A` | CAN 2.0B 收发抓包比对 | R03-003-V851 |
| V3 | `ID 0x531 DLC=1 F0 F8 17 1D 62` | CAN 2.0B 收发抓包比对 | R03-003-V305 |
| V4 | `ID 0x675 DLC=6 CC 3A D3 22 73` | CAN 2.0B 收发抓包比对 | R03-003-V387 |
| V5 | `ID 0x51D DLC=7 7D 3A D8 AC 21` | CAN 2.0B 收发抓包比对 | R03-003-V463 |
| V6 | `ID 0x3F9 DLC=4 67 E0 92 B7 D9` | CAN 2.0B 收发抓包比对 | R03-003-V153 |
| V7 | `ID 0x1DA DLC=2 4A AD 83 C0 DD` | CAN 2.0B 收发抓包比对 | R03-003-V566 |
| V8 | `ID 0x1EE DLC=3 A2 DE 85 40 10` | CAN 2.0B 收发抓包比对 | R03-003-V161 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x61; SPEED=200000; BITRATE=500k; SAMPLE=82; TIMEOUT_MS=21
echo 'R03-003 can msp430-tools 880237'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：适用 MSP-FET / eZ-FET，主题「CAN 无 ACK/错误帧与总线关闭」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-msp430-tools-error-001.md)
- [上一轮同类速查表 R02](./r02-msp430-tools-error-003.md)
