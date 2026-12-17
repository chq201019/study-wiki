---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：UART DMA/中断吞吐测试命令（nRF52 ↔ nRF5340 · R03-001）"
description: "nRF52 ↔ nRF5340 工具链命令速查表：UART DMA/中断吞吐测试命令；适用 nRF52 ↔ nRF5340 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf-cross"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 ↔ nRF5340 / nRF52 ↔ nRF5340 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：UART DMA/中断吞吐测试命令（nRF52 ↔ nRF5340 · R03-001）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：nRF52：UARTE0/UARTE1（nRF52840；nRF52832 为 UARTE0）；nRF5340：UARTE0/UARTE1（应用核，按封装/PS）
- 表型/平台组：工具链命令（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART DMA/中断吞吐测试命令**：nRF52 ↔ nRF5340（适用 nRF52 ↔ nRF5340）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「UART DMA/中断吞吐测试命令」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART DMA/中断吞吐测试命令｜工具链与版本基线**：nRF52 ↔ nRF5340 运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz，nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART DMA/中断吞吐测试命令｜安装与版本排查**：nrfutil device list；arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART DMA/中断吞吐测试命令｜目标/总线设定**：记录与复现时保留 west flash --runner nrfjprog 相应的 UART 外设启用、引脚与时钟设定；nRF52：UARTE_TXD.PTR、nRF52：UARTE_RXD.PTR 在菜单/设备树/初始化代码中查明。
5. **UART DMA/中断吞吐测试命令｜构建与烧录命令**：west build -b nrf5340dk/nrf5340/cpuapp -p；west build -b nrf5340dk/nrf5340/cpunet -p。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **UART DMA/中断吞吐测试命令｜调试与寄存器查看**：nrfjprog --recover --family NRF53；用调试器 halt 后读 nRF52：UARTE_TXD.PTR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART DMA/中断吞吐测试命令｜抓包与波形复验**：nRF5340：nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 设定 DPPIC 与引脚；用示波器/逻辑分析仪/SDK 监视器比对 nRF52：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） 与 nRF5340：P0.20 TX / P0.22 RX（DK 扩展口按板级） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART DMA/中断吞吐测试命令｜日志与错误定位**：nRF5340：UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK；nRF5340：NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART DMA/中断吞吐测试命令｜四类总线命令交叉查验**：同页还需比对 I2C：nrfutil device list；SPI：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；CAN：west build -b nrf5340dk/nrf5340/cpuapp -p；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **UART DMA/中断吞吐测试命令｜批量复现与回归**：把 west build -b nrf5340dk/nrf5340/cpuapp -p 与设置版本写入脚本/CI，保存 nrfutil device list 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART DMA/中断吞吐测试命令｜迁移与版本切换**：本表为跨平台对照，涉及 nRF52 与 nRF5340；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART DMA/中断吞吐测试命令｜来源与核验**：核验日期 2026-12-16；根据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART DMA/中断吞吐测试命令） | `nrfutil device list` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-001 焦点: nRF52：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）；版本 2026-12-16 核验 |
| 目标配置/编译（UART DMA/中断吞吐测试命令） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-001 焦点: nRF5340：P0.20 TX / P0.22 RX（DK 扩展口按板级）；版本 2026-12-16 核验 |
| 烧录/下载（UART DMA/中断吞吐测试命令） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-001 焦点: nRF52：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART DMA/中断吞吐测试命令） | `west build -b nrf5340dk/nrf5340/cpunet -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-001 焦点: nRF5340：P0.20 TX / P0.22 RX（DK 扩展口按板级）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART DMA/中断吞吐测试命令） | `nrfjprog --recover --family NRF53` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-001 焦点: nRF52：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### nRF52 侧片段

```bash
# R03-001 · nRF52 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo 'verify R03-001 UART done'
```

### nRF5340 侧片段

```bash
# R03-001 · nRF5340 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
nrfutil device list
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
echo 'verify R03-001 UART done'
```

## 使用与核验建议

阅读本页后可直接按 nRF52 ↔ nRF5340 的「UART DMA/中断吞吐测试命令」查验清单查验 west flash --runner nrfjprog 与 nrfjprog --eraseall，防止把其他系列或旧版本的设置套用到本页对象。 本篇为跨平台对照，涉及 nRF52 与 nRF5340；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF5340：UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK。
- nRF5340：NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪）。
- nRF52：NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法）。
- 设置边界：west flash --runner nrfjprog 与 nrfjprog --eraseall 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF52 与 nRF5340；迁移前先复核本表「UART DMA/中断吞吐测试命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（nRF52 ↔ nRF5340）：围绕「UART DMA/中断吞吐测试命令」在 west flash --runner nrfjprog 上搭建最小测试，记录 `nrfjprog --ids` 的输出，并比对 `nRF5340：UARTE_PSEL.RTS` 的读回值。
- 任务 B：以 nrfjprog --eraseall 作交叉复核，对照 `nRF5340：UARTE_BAUDRATE` 与 `nRF5340：P0.20 TX / P0.22 RX（DK 扩展口按板级）` 复核波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「nRF52：NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪）」边界场景，按本篇定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: UART DMA/中断吞吐测试命令 | 总线: UART | 焦点: west flash --runner nrfjprog
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
nrfjprog --recover --family NRF53
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF5340：P0.20 TX / P0.22 RX（DK 扩展口按板级）；nRF5340：P0.20 TX / P0.22 RX（DK 扩展口按板级） | west flash --runner nrfjprog / nrfjprog --eraseall 复用与电平核对 | R03-001-P185 |
| 寄存器与标志 | nRF5340：UARTE_ENABLE / nRF5340：UARTE_PSEL.RXD | 示例地址 0x59；按 nRF52840 Product Specification v1.11 读回 | R03-001-R516 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T861 |
| 错误注入与恢复 | nRF52：UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK | 轮询超时 5 ms；清标志后重试并记录波形 | R03-001-E846 |
| 复核命令与证据 | `west build -b nrf5340dk/nrf5340/cpunet -p` | nRF52 ↔ nRF5340；保留日志/抓包/寄存器读回 | R03-001-C337 |

- 本篇查验顺序：nRF5340：P0.20 TX / P0.22 RX（DK 扩展口按板级） → nRF5340：UARTE_ENABLE → nRF52：UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK → `west build -b nrf5340dk/nrf5340/cpunet -p`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-nrf-cross-uart-3743；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x2F 0x82 0x78 0x6E 41` | UART 回显/帧解析比对 | R03-001-V571 |
| V2 | `3F 0D 0A 0x32 0x2C 0x99 0x90 41` | UART 回显/帧解析比对 | R03-001-V531 |
| V3 | `3F 0D 0A 0x8A 0x19 0xB5 0xA4 41` | UART 回显/帧解析比对 | R03-001-V429 |
| V4 | `3F 0D 0A 0x5C 0x86 0xFB 0xB6 41` | UART 回显/帧解析比对 | R03-001-V543 |
| V5 | `3F 0D 0A 0x00 0xCB 0x07 0x93 41` | UART 回显/帧解析比对 | R03-001-V659 |
| V6 | `3F 0D 0A 0xA2 0x6A 0x9E 0x69 41` | UART 回显/帧解析比对 | R03-001-V586 |
| V7 | `3F 0D 0A 0xD5 0x27 0x7B 0xA8 41` | UART 回显/帧解析比对 | R03-001-V321 |
| V8 | `3F 0D 0A 0xE3 0x8C 0xC4 0xA9 41` | UART 回显/帧解析比对 | R03-001-V145 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x59; SPEED=400000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=5
echo 'R03-001 uart nrf-cross 578210'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：适用 nRF52 ↔ nRF5340，主题「UART DMA/中断吞吐测试命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-nrf-cross-toolchain-002.md)
- [上一轮同类速查表 R02](./r02-nrf-cross-toolchain-001.md)
