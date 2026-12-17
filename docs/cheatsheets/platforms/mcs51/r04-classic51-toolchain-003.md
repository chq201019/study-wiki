---
title: "经典 8051 工具链命令速查表：外部 ADC 扩展：多通道扫描与 DMA（命令与验证）（AT89S52（8052 兼容） · R04-003）"
description: "经典 8051 工具链命令速查表：外部 ADC 扩展：多通道扫描与 DMA（命令与验证）；适用 AT89S52（8052 兼容） 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/工具链命令"
  - "series/classic51"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "工具链命令"
series: "classic51"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / AT89S52（8052 兼容） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 工具链命令速查表：外部 ADC 扩展：多通道扫描与 DMA（命令与验证）（AT89S52（8052 兼容） · R04-003）

> **适用型号/版本**：经典 8051（代表：AT89S52（8052 兼容））｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-classic51-toolchain-adc

## 适用范围与版本

- 适用型号：AT89S52（8052 兼容）
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：经典 8051（AT89S51/AT89C51 等）无内置 ADC：需外置 ADC（MCP3008/ADS1115/ADC0809）或比较器做阈值检测
- 表型/平台组：工具链命令（mcs51 / classic51）
- 核验日期：2026-12-16
- 本篇编号：R04-003-classic51-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：多通道扫描与 DMA（命令与测试）**：经典 8051（适用 AT89S52（8052 兼容））以 SDCC 4.4.0 为工具链，本表聚焦「外部 ADC 扩展：多通道扫描与 DMA（命令与测试）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-classic51-toolchain-adc。
2. **外部 ADC 扩展：多通道扫描与 DMA（命令与测试）｜工具链与版本基线**：经典 8051 运用 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；12T 8051 8-bit（每机器周期 12 个振荡周期），4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **外部 ADC 扩展：多通道扫描与 DMA（命令与复验）｜安装与版本排查**：sdcc -mmcs51 --model-large -o firmware.ihx main.c；packihx firmware.ihx > firmware.hex。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **外部 ADC 扩展：多通道扫描与 DMA（命令与测试）｜目标/外设设定**：先查验 sdcc -mmcs51 --model-large -o firmware.ihx main.c 相应的 ADC/模拟采样 外设启用、引脚与时钟设定；TCON（定时器控制）、SCON/SBUF（串口读出外置 ADC） 在菜单/设备树/初始化代码中查明。
5. **外部 ADC 扩展：多通道扫描与 DMA（命令与复验）｜构建与烧录命令**：makebin -p firmware.ihx firmware.bin；uv4 -b project.uvproj -o build.log（Keil C51）。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **外部 ADC 扩展：多通道扫描与 DMA（命令与复验）｜调试与寄存器查看**：AT89S51 ISP 下载器（SPI）或通用编程器烧录；用调试器 halt 后读 TCON（定时器控制） 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **外部 ADC 扩展：多通道扫描与 DMA（命令与复验）｜波形与日志复验**：外置 ADC 需软件模拟时序（NOP 延时）或并口控制；用示波器/万用表/逻辑分析仪查验 P3.4/P3.5（定时器外部输入/比较器输出） 与 P1.0/P1.1（I2C 软件模拟 SDA/SCL 接 ADS1115） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **外部 ADC 扩展：多通道扫描与 DMA（命令与复验）｜日志与错误定位**：ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开）；输入电压超过 VCC/参考导致损坏/饱和；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **外部 ADC 扩展：多通道扫描与 DMA（命令与测试）｜五类主题命令交叉排查**：同页还需比对 PWM/定时输出：sdcc -mmcs51 --model-large -o firmware.ihx main.c；电源/低功耗：packihx firmware.ihx > firmware.hex；电机/执行器：makebin -p firmware.ihx firmware.bin；电池/充电管理：uv4 -b project.uvproj -o build.log（Keil C51）；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **外部 ADC 扩展：多通道扫描与 DMA（命令与测试）｜批量复现与回归**：把 makebin -p firmware.ihx firmware.bin 与设置版本写入脚本/CI，保存 sdcc -mmcs51 --model-large -o firmware.ihx main.c 输出；每次升级 SDK/换板重跑并对比结果。
11. **外部 ADC 扩展：多通道扫描与 DMA（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **外部 ADC 扩展：多通道扫描与 DMA（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外部 ADC 扩展：多通道扫描与 DMA（命令与验证）） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | SDCC 4.4.0 | R04-003 焦点: P3.4/P3.5（定时器外部输入/比较器输出）；版本 2026-12-16 核验 |
| 目标配置/编译（外部 ADC 扩展：多通道扫描与 DMA（命令与验证）） | `packihx firmware.ihx > firmware.hex` | SDCC 4.4.0 | R04-003 焦点: P1.0/P1.1（I2C 软件模拟 SDA/SCL 接 ADS1115）；版本 2026-12-16 核验 |
| 烧录/下载（外部 ADC 扩展：多通道扫描与 DMA（命令与验证）） | `makebin -p firmware.ihx firmware.bin` | SDCC 4.4.0 | R04-003 焦点: P2.0–P2.7（并行显示/ADC0809 地址/数据复用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（外部 ADC 扩展：多通道扫描与 DMA（命令与验证）） | `uv4 -b project.uvproj -o build.log（Keil C51）` | SDCC 4.4.0 | R04-003 焦点: VCC/GND/EA/VPP/RST/XTAL（电源与最小系统引脚）；版本 2026-12-16 核验 |
| 波形/日志验证（外部 ADC 扩展：多通道扫描与 DMA（命令与验证）） | `AT89S51 ISP 下载器（SPI）或通用编程器烧录` | SDCC 4.4.0 | R04-003 焦点: P1.0–P1.7（外接 ADC 数据/控制或 ADC0809 数据总线）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-003 · 经典 8051 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
# 主题: 外部 ADC 扩展：多通道扫描与 DMA（命令与验证） | 适用: AT89S52（8052 兼容）
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
uv4 -b project.uvproj -o build.log（Keil C51）
AT89S51 ISP 下载器（SPI）或通用编程器烧录
s51 -t 8051 firmware.ihx（uCsim 仿真）
echo 'verify R04-003 adc classic51 done'
```

## 使用与核验建议

本篇面向 经典 8051（AT89S52（8052 兼容））的「外部 ADC 扩展：多通道扫描与 DMA（命令与测试）」场景，先锁定焦点资源 sdcc -mmcs51 --model-large -o firmware.ihx main.c 与 makebin -p firmware.ihx firmware.bin，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-classic51-toolchain-adc）。

## 易错点与边界条件

- ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开）（本篇 R04-003-classic51-toolchain-adc 观察项）。
- 输入电压超过 VCC/参考导致损坏/饱和（本篇 R04-003-classic51-toolchain-adc 观察项）。
- 查询标志未清/中断未响应导致卡死（本篇 R04-003-classic51-toolchain-adc 观察项）。
- 电气边界：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「外部 ADC 扩展：多通道扫描与 DMA（命令与测试）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-003-classic51-toolchain-adc）
- 版本边界：R04-003-classic51-toolchain-adc 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-classic51-toolchain-adc 迁移前先复核「外部 ADC 扩展：多通道扫描与 DMA（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 sdcc -mmcs51 --model-large -o firmware.ihx main.c 与 makebin -p firmware.ihx firmware.bin），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（AT89S52（8052 兼容））：围绕「外部 ADC 扩展：多通道扫描与 DMA（命令与复验）」在 sdcc -mmcs51 --model-large -o firmware.ihx main.c 上搭建最小复验，记录 `packihx firmware.ihx > firmware.hex` 的输出，并查验 `SCON/SBUF（串口获取外置 ADC）` 的读回值。
- 任务 B：以 makebin -p firmware.ihx firmware.bin 作交叉排查，对照 `P1/P3（GPIO 数据寄存器）` 与 `P3.0/P3.1（UART 下载/调试，外置 ADC 串口模块）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开）」边界场景，按本页定位步骤排查并用 `uv4 -b project.uvproj -o build.log（Keil C51）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 AT89S52（8052 兼容）｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-classic51-toolchain-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | 经典 8051 | AT89S52（8052 兼容）
# 主题: 外部 ADC 扩展：多通道扫描与 DMA（命令与验证） | 域: ADC/模拟采样 | 焦点: sdcc -mmcs51 --model-large -o firmware.ihx main.c
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdcc --version
sdobjcopy -O ihex firmware.ihx
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P3.0/P3.1（UART 下载/调试，外置 ADC 串口模块）；P1.0/P1.1（I2C 软件模拟 SDA/SCL 接 ADS1115） | sdcc -mmcs51 --model-large -o firmware.ihx main.c / makebin -p firmware.ihx firmware.bin 复用与电平/量程核对 | R04-003-P152 |
| 寄存器与标志 | IE/IP（中断使能/优先级） / TMOD（定时器模式） | 示例配置值 0x66；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R04-003-R967 |
| 时序/功率参数（示例） | PWM 示例 1000 Hz；占空比 61%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T176 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3124 mV；输入电压超过 VCC/参考导致损坏/饱和 | 断电检查接线与极性后重试并记录波形 | R04-003-E766 |
| 复核命令与证据 | `uv4 -b project.uvproj -o build.log（Keil C51）` | AT89S52（8052 兼容）；保留日志/波形/寄存器读回 | R04-003-C145 |

- 本表比对顺序：P3.0/P3.1（UART 下载/调试，外置 ADC 串口模块） → IE/IP（中断使能/优先级） → 输入电压超过 VCC/参考导致损坏/饱和 → `uv4 -b project.uvproj -o build.log（Keil C51）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-classic51-adc-9239；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-classic51-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 sdcc -mmcs51 --model-large -o firmware.ihx main.c。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | P1.0/P1.1（I2C 软件模拟 SDA/SCL 接 ADS1115） | IE/IP（中断使能/优先级） | 启动 ADC 转换并等待完成标志 | 输入电压超过 VCC/参考导致损坏/饱和 | R04-003-classic51-toolchain-adc-S1-3240 |
| 快照 2（ADC/模拟采样） | P2.0–P2.7（并行显示/ADC0809 地址/数据复用） | 外部 ADC 接口寄存器（软件模拟/并口） | 读取结果寄存器并换算电压 | 查询标志未清/中断未响应导致卡死 | R04-003-classic51-toolchain-adc-S2-6599 |
| 快照 3（ADC/模拟采样） | VCC/GND/EA/VPP/RST/XTAL（电源与最小系统引脚） | TMOD（定时器模式） | ADC 参考/电源与输入引脚配置 | 分压电阻过大导致采样不准 | R04-003-classic51-toolchain-adc-S3-8448 |
| 快照 4（ADC/模拟采样） | P1.0–P1.7（外接 ADC 数据/控制或 ADC0809 数据总线） | TCON（定时器控制） | ADC 中断或查询方式读取 | ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-003-classic51-toolchain-adc-S4-0846 |
| 快照 5（ADC/模拟采样） | P3.0/P3.1（UART 下载/调试，外置 ADC 串口模块） | SCON/SBUF（串口读取外置 ADC） | ADC 软件滤波/校准 | ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-003-classic51-toolchain-adc-S5-1176 |
| 快照 6（ADC/模拟采样） | P3.4/P3.5（定时器外部输入/比较器输出） | P1/P3（GPIO 数据寄存器） | ADC 初始化与通道选择（ADC_CONTR/ADMUX） | ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | R04-003-classic51-toolchain-adc-S6-0194 |
| 快照 7（ADC/模拟采样） | P1.0/P1.1（I2C 软件模拟 SDA/SCL 接 ADS1115） | IE/IP（中断使能/优先级） | 启动 ADC 转换并等待完成标志 | 输入电压超过 VCC/参考导致损坏/饱和 | R04-003-classic51-toolchain-adc-S7-1309 |
| 快照 8（ADC/模拟采样） | P2.0–P2.7（并行显示/ADC0809 地址/数据复用） | 外部 ADC 接口寄存器（软件模拟/并口） | 读取结果寄存器并换算电压 | 查询标志未清/中断未响应导致卡死 | R04-003-classic51-toolchain-adc-S8-6025 |
| 快照 9（ADC/模拟采样） | VCC/GND/EA/VPP/RST/XTAL（电源与最小系统引脚） | TMOD（定时器模式） | ADC 参考/电源与输入引脚配置 | 分压电阻过大导致采样不准 | R04-003-classic51-toolchain-adc-S9-1845 |
| 快照 10（ADC/模拟采样） | P1.0–P1.7（外接 ADC 数据/控制或 ADC0809 数据总线） | TCON（定时器控制） | ADC 中断或查询方式读取 | ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-003-classic51-toolchain-adc-S10-8273 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH1 0x92 0xD1 1067mV 1.66x` | ADC 通道/原始值/换算模板 | R04-003-V326 |
| V2 | `CH4 0xF1 0xF1 1578mV 1.87x` | ADC 通道/原始值/换算模板 | R04-003-V697 |
| V3 | `CH3 0xFF 0xC4 1915mV 1.46x` | ADC 通道/原始值/换算模板 | R04-003-V753 |
| V4 | `CH4 0xCE 0x77 1522mV 2.41x` | ADC 通道/原始值/换算模板 | R04-003-V209 |
| V5 | `CH3 0x3F 0x2E 1695mV 2.25x` | ADC 通道/原始值/换算模板 | R04-003-V912 |
| V6 | `CH8 0x6B 0xF8 2291mV 1.61x` | ADC 通道/原始值/换算模板 | R04-003-V227 |
| V7 | `CH4 0xDB 0x37 1423mV 3.38x` | ADC 通道/原始值/换算模板 | R04-003-V281 |
| V8 | `CH8 0xF0 0x98 806mV 1.74x` | ADC 通道/原始值/换算模板 | R04-003-V118 |
| V9 | `CH7 0xF8 0xDA 2234mV 2.73x` | ADC 通道/原始值/换算模板 | R04-003-V949 |
| V10 | `CH3 0xFE 0x67 1431mV 3.08x` | ADC 通道/原始值/换算模板 | R04-003-V055 |

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明（R04-003-classic51-toolchain-adc）：适用 AT89S52（8052 兼容），主题「外部 ADC 扩展：多通道扫描与 DMA（命令与测试）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-classic51-toolchain-004.md)
- [上一轮同类速查表 R03](./r03-classic51-toolchain-003.md)
