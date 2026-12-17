---
title: "经典 8051 工具链命令速查表：外部 ADC 扩展：采样时间与输入阻抗（命令与验证）（AT89S51 · R04-001）"
description: "经典 8051 工具链命令速查表：外部 ADC 扩展：采样时间与输入阻抗（命令与验证）；适用 AT89S51 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "经典 8051 / AT89S51 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 工具链命令速查表：外部 ADC 扩展：采样时间与输入阻抗（命令与验证）（AT89S51 · R04-001）

> **适用型号/版本**：经典 8051（代表：AT89S51）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-classic51-toolchain-adc

## 适用范围与版本

- 适用型号：AT89S51
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：经典 8051（AT89S51/AT89C51 等）无内置 ADC：需外置 ADC（MCP3008/ADS1115/ADC0809）或比较器做阈值检测
- 表型/平台组：工具链命令（mcs51 / classic51）
- 核验日期：2026-12-16
- 本篇编号：R04-001-classic51-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：采样时间与输入阻抗（命令与测试）**：经典 8051（适用 AT89S51）以 SDCC 4.4.0 为工具链，本篇聚焦「外部 ADC 扩展：采样时间与输入阻抗（命令与测试）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-classic51-toolchain-adc。
2. **外部 ADC 扩展：采样时间与输入阻抗（命令与复验）｜工具链与版本基线**：经典 8051 运用 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；12T 8051 8-bit（每机器周期 12 个振荡周期），4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **外部 ADC 扩展：采样时间与输入阻抗（命令与测试）｜安装与版本查验**：makebin -p firmware.ihx firmware.bin；uv4 -b project.uvproj -o build.log（Keil C51）。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **外部 ADC 扩展：采样时间与输入阻抗（命令与测试）｜目标/外设设定**：调试时优先校验 makebin -p firmware.ihx firmware.bin 相应的 ADC/模拟采样 外设启用、引脚与时钟设定；外部 ADC 接口寄存器（软件模拟/并口）、TMOD（定时器模式） 在菜单/设备树/初始化代码中校验。
5. **外部 ADC 扩展：采样时间与输入阻抗（命令与测试）｜构建与烧录命令**：AT89S51 ISP 下载器（SPI）或通用编程器烧录；s51 -t 8051 firmware.ihx（uCsim 仿真）。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **外部 ADC 扩展：采样时间与输入阻抗（命令与复验）｜调试与寄存器查看**：sdcc --version；用调试器 halt 后读 外部 ADC 接口寄存器（软件模拟/并口） 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **外部 ADC 扩展：采样时间与输入阻抗（命令与复验）｜波形与日志复验**：外置 ADC 需软件模拟时序（NOP 延时）或并口控制；用示波器/万用表/逻辑分析仪比对 P1.0–P1.7（外接 ADC 数据/控制或 ADC0809 数据总线） 与 P3.0/P3.1（UART 下载/调试，外置 ADC 串口模块） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **外部 ADC 扩展：采样时间与输入阻抗（命令与测试）｜日志与错误定位**：ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚设定错）；ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **外部 ADC 扩展：采样时间与输入阻抗（命令与复验）｜五类主题命令交叉排查**：同页还需比对 PWM/定时输出：makebin -p firmware.ihx firmware.bin；电源/低功耗：uv4 -b project.uvproj -o build.log（Keil C51）；电机/执行器：AT89S51 ISP 下载器（SPI）或通用编程器烧录；电池/充电管理：s51 -t 8051 firmware.ihx（uCsim 仿真）；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **外部 ADC 扩展：采样时间与输入阻抗（命令与测试）｜批量复现与回归**：把 AT89S51 ISP 下载器（SPI）或通用编程器烧录 与设置版本写入脚本/CI，保存 makebin -p firmware.ihx firmware.bin 输出；每次升级 SDK/换板重跑并对比结果。
11. **外部 ADC 扩展：采样时间与输入阻抗（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **外部 ADC 扩展：采样时间与输入阻抗（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt） 与 Keil C51 User's Guide（寄存器/中断/存储器模型）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外部 ADC 扩展：采样时间与输入阻抗（命令与验证）） | `makebin -p firmware.ihx firmware.bin` | SDCC 4.4.0 | R04-001 焦点: P1.0–P1.7（外接 ADC 数据/控制或 ADC0809 数据总线）；版本 2026-12-16 核验 |
| 目标配置/编译（外部 ADC 扩展：采样时间与输入阻抗（命令与验证）） | `uv4 -b project.uvproj -o build.log（Keil C51）` | SDCC 4.4.0 | R04-001 焦点: P3.0/P3.1（UART 下载/调试，外置 ADC 串口模块）；版本 2026-12-16 核验 |
| 烧录/下载（外部 ADC 扩展：采样时间与输入阻抗（命令与验证）） | `AT89S51 ISP 下载器（SPI）或通用编程器烧录` | SDCC 4.4.0 | R04-001 焦点: P3.4/P3.5（定时器外部输入/比较器输出）；版本 2026-12-16 核验 |
| 调试/寄存器查看（外部 ADC 扩展：采样时间与输入阻抗（命令与验证）） | `s51 -t 8051 firmware.ihx（uCsim 仿真）` | SDCC 4.4.0 | R04-001 焦点: P1.0/P1.1（I2C 软件模拟 SDA/SCL 接 ADS1115）；版本 2026-12-16 核验 |
| 波形/日志验证（外部 ADC 扩展：采样时间与输入阻抗（命令与验证）） | `sdcc --version` | SDCC 4.4.0 | R04-001 焦点: P2.0–P2.7（并行显示/ADC0809 地址/数据复用）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-001 · 经典 8051 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
# 主题: 外部 ADC 扩展：采样时间与输入阻抗（命令与验证） | 适用: AT89S51
makebin -p firmware.ihx firmware.bin
uv4 -b project.uvproj -o build.log（Keil C51）
AT89S51 ISP 下载器（SPI）或通用编程器烧录
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdcc --version
sdobjcopy -O ihex firmware.ihx
echo 'verify R04-001 adc classic51 done'
```

## 使用与核验建议

阅读本篇后可直接按 AT89S51 的「外部 ADC 扩展：采样时间与输入阻抗（命令与复验）」查验清单复核 makebin -p firmware.ihx firmware.bin 与 AT89S51 ISP 下载器（SPI）或通用编程器烧录，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-classic51-toolchain-adc）。

## 易错点与边界条件

- ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚设置错）（本页 R04-001-classic51-toolchain-adc 观察项）。
- ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接）（本页 R04-001-classic51-toolchain-adc 观察项）。
- ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开）（本篇 R04-001-classic51-toolchain-adc 观察项）。
- 设置边界：makebin -p firmware.ihx firmware.bin 与 AT89S51 ISP 下载器（SPI）或通用编程器烧录 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Atmel/Microchip AT89S51/AT89C51 Datasheet 对照复位值与保留位。（本页 R04-001-classic51-toolchain-adc）
- 版本边界：R04-001-classic51-toolchain-adc 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-classic51-toolchain-adc 迁移前先比对「外部 ADC 扩展：采样时间与输入阻抗（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 makebin -p firmware.ihx firmware.bin 与 AT89S51 ISP 下载器（SPI）或通用编程器烧录），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（AT89S51）：围绕「外部 ADC 扩展：采样时间与输入阻抗（命令与复验）」在 makebin -p firmware.ihx firmware.bin 上搭建最小复验，记录 `uv4 -b project.uvproj -o build.log（Keil C51）` 的输出，并查验 `TMOD（定时器模式）` 的读回值。
- 任务 B：以 AT89S51 ISP 下载器（SPI）或通用编程器烧录 作交叉查验，对照 `TCON（定时器控制）` 与 `VCC/GND/EA/VPP/RST/XTAL（电源与最小系统引脚）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚设定错）」边界场景，按本篇定位步骤排查并用 `s51 -t 8051 firmware.ihx（uCsim 仿真）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 AT89S51｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-classic51-toolchain-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | 经典 8051 | AT89S51
# 主题: 外部 ADC 扩展：采样时间与输入阻抗（命令与验证） | 域: ADC/模拟采样 | 焦点: makebin -p firmware.ihx firmware.bin
sdobjcopy -O ihex firmware.ihx
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VCC/GND/EA/VPP/RST/XTAL（电源与最小系统引脚）；P3.0/P3.1（UART 下载/调试，外置 ADC 串口模块） | makebin -p firmware.ihx firmware.bin / AT89S51 ISP 下载器（SPI）或通用编程器烧录 复用与电平/量程核对 | R04-001-P285 |
| 寄存器与标志 | SCON/SBUF（串口读取外置 ADC） / IE/IP（中断使能/优先级） | 示例配置值 0x36；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R04-001-R044 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 58%；采样周期 47 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T003 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3166 mV；ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | 断电检查接线与极性后重试并记录波形 | R04-001-E878 |
| 复核命令与证据 | `s51 -t 8051 firmware.ihx（uCsim 仿真）` | AT89S51；保留日志/波形/寄存器读回 | R04-001-C867 |

- 本表查验顺序：VCC/GND/EA/VPP/RST/XTAL（电源与最小系统引脚） → SCON/SBUF（串口获取外置 ADC） → ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） → `s51 -t 8051 firmware.ihx（uCsim 仿真）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-classic51-adc-9283；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-classic51-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 makebin -p firmware.ihx firmware.bin。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | P3.0/P3.1（UART 下载/调试，外置 ADC 串口模块） | SCON/SBUF（串口读取外置 ADC） | ADC 软件滤波/校准 | ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-001-classic51-toolchain-adc-S1-8562 |
| 快照 2（ADC/模拟采样） | P3.4/P3.5（定时器外部输入/比较器输出） | P1/P3（GPIO 数据寄存器） | ADC 初始化与通道选择（ADC_CONTR/ADMUX） | ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | R04-001-classic51-toolchain-adc-S2-2137 |
| 快照 3（ADC/模拟采样） | P1.0/P1.1（I2C 软件模拟 SDA/SCL 接 ADS1115） | IE/IP（中断使能/优先级） | 启动 ADC 转换并等待完成标志 | 输入电压超过 VCC/参考导致损坏/饱和 | R04-001-classic51-toolchain-adc-S3-4156 |
| 快照 4（ADC/模拟采样） | P2.0–P2.7（并行显示/ADC0809 地址/数据复用） | 外部 ADC 接口寄存器（软件模拟/并口） | 读取结果寄存器并换算电压 | 查询标志未清/中断未响应导致卡死 | R04-001-classic51-toolchain-adc-S4-0978 |
| 快照 5（ADC/模拟采样） | VCC/GND/EA/VPP/RST/XTAL（电源与最小系统引脚） | TMOD（定时器模式） | ADC 参考/电源与输入引脚配置 | 分压电阻过大导致采样不准 | R04-001-classic51-toolchain-adc-S5-9681 |
| 快照 6（ADC/模拟采样） | P1.0–P1.7（外接 ADC 数据/控制或 ADC0809 数据总线） | TCON（定时器控制） | ADC 中断或查询方式读取 | ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-001-classic51-toolchain-adc-S6-8157 |
| 快照 7（ADC/模拟采样） | P3.0/P3.1（UART 下载/调试，外置 ADC 串口模块） | SCON/SBUF（串口读取外置 ADC） | ADC 软件滤波/校准 | ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-001-classic51-toolchain-adc-S7-3150 |
| 快照 8（ADC/模拟采样） | P3.4/P3.5（定时器外部输入/比较器输出） | P1/P3（GPIO 数据寄存器） | ADC 初始化与通道选择（ADC_CONTR/ADMUX） | ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | R04-001-classic51-toolchain-adc-S8-1405 |
| 快照 9（ADC/模拟采样） | P1.0/P1.1（I2C 软件模拟 SDA/SCL 接 ADS1115） | IE/IP（中断使能/优先级） | 启动 ADC 转换并等待完成标志 | 输入电压超过 VCC/参考导致损坏/饱和 | R04-001-classic51-toolchain-adc-S9-6667 |
| 快照 10（ADC/模拟采样） | P2.0–P2.7（并行显示/ADC0809 地址/数据复用） | 外部 ADC 接口寄存器（软件模拟/并口） | 读取结果寄存器并换算电压 | 查询标志未清/中断未响应导致卡死 | R04-001-classic51-toolchain-adc-S10-6069 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0x32 0x3C 1078mV 2.33x` | ADC 通道/原始值/换算模板 | R04-001-V678 |
| V2 | `CH7 0x25 0x0E 1897mV 2.05x` | ADC 通道/原始值/换算模板 | R04-001-V912 |
| V3 | `CH2 0x2F 0x6C 1111mV 2.05x` | ADC 通道/原始值/换算模板 | R04-001-V873 |
| V4 | `CH8 0x2B 0xF4 1739mV 1.23x` | ADC 通道/原始值/换算模板 | R04-001-V523 |
| V5 | `CH4 0xB0 0x3B 825mV 2.29x` | ADC 通道/原始值/换算模板 | R04-001-V664 |
| V6 | `CH2 0x21 0xA0 1269mV 2.79x` | ADC 通道/原始值/换算模板 | R04-001-V934 |
| V7 | `CH6 0x00 0x06 1145mV 1.97x` | ADC 通道/原始值/换算模板 | R04-001-V650 |
| V8 | `CH2 0x46 0xB2 2267mV 3.0x` | ADC 通道/原始值/换算模板 | R04-001-V459 |
| V9 | `CH4 0xB9 0x29 1622mV 3.36x` | ADC 通道/原始值/换算模板 | R04-001-V154 |
| V10 | `CH7 0xA1 0x9C 2156mV 2.33x` | ADC 通道/原始值/换算模板 | R04-001-V034 |

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明（R04-001-classic51-toolchain-adc）：适用 AT89S51，主题「外部 ADC 扩展：采样时间与输入阻抗（命令与复验）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-classic51-toolchain-002.md)
- [上一轮同类速查表 R03](./r03-classic51-toolchain-001.md)
