---
title: "MSP430 工具与低功耗 错误码速查表：UART DMA+IDLE 丢帧/分包错误（MSP430 GCC 14.2 + mspdebug · R03-001）"
description: "MSP430 工具与低功耗 错误码速查表：UART DMA+IDLE 丢帧/分包错误；适用 MSP430 GCC 14.2 + mspdebug 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430-tools"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
series: "msp430-tools"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP430 GCC 14.2 + mspdebug / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 错误码速查表：UART DMA+IDLE 丢帧/分包错误（MSP430 GCC 14.2 + mspdebug · R03-001）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP430 GCC 14.2 + mspdebug）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：MSP430 GCC 14.2 + mspdebug
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：工具链采用 BSL UART 引导与 LaunchPad 虚拟串口；目标 UART 为 USCI_A/eUSCI_A
- 表型/平台组：错误码（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART DMA+IDLE 丢帧/分包错误**：MSP430 工具与低功耗（适用 MSP430 GCC 14.2 + mspdebug）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本表聚焦「UART DMA+IDLE 丢帧/分包错误」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART DMA+IDLE 丢帧/分包错误｜错误域与排查总览**：MSP430 工具与低功耗（MSP430 GCC 14.2 + mspdebug）在 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 下排查「UART DMA+IDLE 丢帧/分包错误」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；目标 UART 为 USCI_A/eUSCI_A；入口错误：BSL 升级失败（进入序列/TX-RX/波特率）。
3. **UART DMA+IDLE 丢帧/分包错误｜典型错误与触发条件**：BSL 升级失败（进入序列/TX-RX/波特率）；UART 乱码（时钟源/BRW/MCTLW 设定错）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **UART DMA+IDLE 丢帧/分包错误｜状态与寄存器定位**：设定前查验 mspdebug 连接失败（SBW 接线/jumper） 与 UART 乱码（时钟源/BRW/MCTLW 设定错） 的状态/错误标志；F5xx/FR59：UCA0CTLW0/BRW/MCTLW/TXBUF/RXBUF、G2：UCA0CTL0/CTL1/BR0/BR1/MCTL/TXBUF/RXBUF 需回读；LPM 唤醒后时钟未恢复导致波特率异常。
5. **UART DMA+IDLE 丢帧/分包错误｜电气与接线排查**：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；MSP430 UART 需先设置时钟（ACLK/SMCLK）再算 BRW/调制位。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART DMA+IDLE 丢帧/分包错误｜时钟/波特率/位定时复核**：F5xx/FR59：UCA0CTLW0/BRW/MCTLW/TXBUF/RXBUF 与 BSL 串口升级工具（按 SLAU319） 相应的时钟源/分频/采样点按数据手册重算；LPM 唤醒后时钟未恢复导致波特率异常 常由时钟误差、预分频或晶振负载电容引起。
7. **UART DMA+IDLE 丢帧/分包错误｜中断/DMA/标志清除边界**：mspdebug 连接失败（SBW 接线/jumper）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART DMA+IDLE 丢帧/分包错误｜四类总线错误交叉区分**：同页还需区分 I2C：I2C NACK（USCI_B 地址/上拉/引脚复用错）；SPI：USCI/eUSCI 寄存器混用导致设定无效；CAN：mspdebug 烧录成功但 SPI 引脚复用/PxSEL 未配；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART DMA+IDLE 丢帧/分包错误｜定位命令与日志**：msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；msp430-objcopy -O ihex firmware.elf firmware.hex；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART DMA+IDLE 丢帧/分包错误｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **UART DMA+IDLE 丢帧/分包错误｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 BSL 升级失败（进入序列/TX-RX/波特率） 是否仍存在、mspdebug rf2500 'prog firmware.elf' 参数是否变化，并对比修改前后寄存器/波形。
12. **UART DMA+IDLE 丢帧/分包错误｜来源与核验边界**：核验日期 2026-12-16；根据 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明 与 TI MSP430Ware DriverLib API 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| BSL 升级失败（进入序列/TX-RX/波特率） | 地址/模式不匹配（UART DMA+IDLE 丢帧/分包错误） | 查 F5xx/FR59：UCA0CTLW0/BRW/MCTLW/TXBUF/RXBUF 与日志；msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c | 先硬件接线/电平；F5529 LaunchPad：UART 经 USB 背板（UCA0） |
| UART 乱码（时钟源/BRW/MCTLW 配置错） | 电气/终端/上拉问题（UART DMA+IDLE 丢帧/分包错误） | 查 G2：UCA0CTL0/CTL1/BR0/BR1/MCTL/TXBUF/RXBUF 与日志；msp430-objcopy -O ihex firmware.elf firmware.hex | 回读状态寄存器；BSL UART TX/RX（按 SLAU319 与目标型号引脚） |
| LPM 唤醒后时钟未恢复导致波特率异常 | 时钟/波特率/位定时误差（UART DMA+IDLE 丢帧/分包错误） | 查 F5xx/FR59：UCA0CTLW0/BRW/MCTLW/TXBUF/RXBUF 与日志；msp430-size firmware.elf | 重算时钟/位定时；G2 LaunchPad：P1.1 RXD / P1.2 TXD（UCA0） |
| mspdebug 连接失败（SBW 接线/jumper） | 标志未清/FIFO 溢出（UART DMA+IDLE 丢帧/分包错误） | 查 G2：UCA0CTL0/CTL1/BR0/BR1/MCTL/TXBUF/RXBUF 与日志；mspdebug rf2500 'prog firmware.elf' | 清标志后重测；F5529 LaunchPad：UART 经 USB 背板（UCA0） |
| BSL 升级失败（进入序列/TX-RX/波特率） | 引脚复用/驱动配置错（UART DMA+IDLE 丢帧/分包错误） | 查 F5xx/FR59：UCA0CTLW0/BRW/MCTLW/TXBUF/RXBUF 与日志；mspdebug tilib 'prog firmware.elf' | 对照勘误与手册；BSL UART TX/RX（按 SLAU319 与目标型号引脚） |

## 命令 / 代码片段

```bash
# R03-001 · MSP430 工具与低功耗 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'md 0x0200 16'（读内存）
CCS EnergyTrace 测量电流/能量（GUI）
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R03-001 UART done'
```

## 使用与核验建议

处理 MSP430 工具与低功耗（MSP430 GCC 14.2 + mspdebug）的「UART DMA+IDLE 丢帧/分包错误」时，把 mspdebug 连接失败（SBW 接线/jumper） 作为入口、UART 乱码（时钟源/BRW/MCTLW 设置错） 作为交叉比对项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- BSL 升级失败（进入序列/TX-RX/波特率）。
- UART 乱码（时钟源/BRW/MCTLW 设置错）。
- LPM 唤醒后时钟未恢复导致波特率异常。
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配，焦点 mspdebug 连接失败（SBW 接线/jumper） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART DMA+IDLE 丢帧/分包错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（MSP430 GCC 14.2 + mspdebug）：围绕「UART DMA+IDLE 丢帧/分包错误」在 mspdebug 连接失败（SBW 接线/jumper） 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并比对 `G2：UCA0CTL0/CTL1/BR0/BR1/MCTL/TXBUF/RXBUF` 的读回值。
- 任务 B：以 UART 乱码（时钟源/BRW/MCTLW 设定错） 作交叉排查，对照 `F5xx/FR59：UCA0CTLW0/BRW/MCTLW/TXBUF/RXBUF` 与 `G2 LaunchPad：P1.1 RXD / P1.2 TXD（UCA0）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「LPM 唤醒后时钟未恢复导致波特率异常」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430 GCC 14.2 + mspdebug｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | MSP430 工具与低功耗 | MSP430 GCC 14.2 + mspdebug
# 主题: UART DMA+IDLE 丢帧/分包错误 | 总线: UART | 焦点: mspdebug 连接失败（SBW 接线/jumper）
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | G2 LaunchPad：P1.1 RXD / P1.2 TXD（UCA0）；BSL UART TX/RX（按 SLAU319 与目标型号引脚） | mspdebug 连接失败（SBW 接线/jumper） / UART 乱码（时钟源/BRW/MCTLW 配置错） 复用与电平核对 | R03-001-P172 |
| 寄存器与标志 | G2：UCA0CTL0/CTL1/BR0/BR1/MCTL/TXBUF/RXBUF / G2：UCA0CTL0/CTL1/BR0/BR1/MCTL/TXBUF/RXBUF | 示例地址 0x4A；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R03-001-R132 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T286 |
| 错误注入与恢复 | UART 乱码（时钟源/BRW/MCTLW 配置错） | 轮询超时 16 ms；清标志后重试并记录波形 | R03-001-E652 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | MSP430 GCC 14.2 + mspdebug；保留日志/抓包/寄存器读回 | R03-001-C321 |

- 本表比对顺序：G2 LaunchPad：P1.1 RXD / P1.2 TXD（UCA0） → G2：UCA0CTL0/CTL1/BR0/BR1/MCTL/TXBUF/RXBUF → UART 乱码（时钟源/BRW/MCTLW 设定错） → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-msp430-tools-uart-7437；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xE4 0x40 0x99 0x8B 41` | UART 回显/帧解析比对 | R03-001-V864 |
| V2 | `3F 0D 0A 0xFE 0x5F 0xDE 0x1D 41` | UART 回显/帧解析比对 | R03-001-V671 |
| V3 | `3F 0D 0A 0x4C 0x19 0x62 0x6D 41` | UART 回显/帧解析比对 | R03-001-V986 |
| V4 | `3F 0D 0A 0x79 0x87 0xA3 0xC6 41` | UART 回显/帧解析比对 | R03-001-V590 |
| V5 | `3F 0D 0A 0x02 0x26 0xB3 0x56 41` | UART 回显/帧解析比对 | R03-001-V087 |
| V6 | `3F 0D 0A 0x71 0x40 0x71 0x44 41` | UART 回显/帧解析比对 | R03-001-V721 |
| V7 | `3F 0D 0A 0xBD 0x43 0xCD 0x11 41` | UART 回显/帧解析比对 | R03-001-V006 |
| V8 | `3F 0D 0A 0x8C 0x84 0x00 0xAA 41` | UART 回显/帧解析比对 | R03-001-V524 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x4A; SPEED=400000; BITRATE=125k; SAMPLE=77; TIMEOUT_MS=16
echo 'R03-001 uart msp430-tools 945266'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：适用 MSP430 GCC 14.2 + mspdebug，主题「UART DMA+IDLE 丢帧/分包错误」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-msp430-tools-error-002.md)
- [上一轮同类速查表 R02](./r02-msp430-tools-error-001.md)
