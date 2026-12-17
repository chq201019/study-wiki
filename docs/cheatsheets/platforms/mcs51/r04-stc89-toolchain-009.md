---
title: "STC89 工具链命令速查表：外部 ADC 扩展：校准与线性化（命令与验证）（STC89LE52RC（3.3V） · R04-009）"
description: "STC89 工具链命令速查表：外部 ADC 扩展：校准与线性化（命令与验证）；适用 STC89LE52RC（3.3V） 与 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/工具链命令"
  - "series/stc89"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "工具链命令"
series: "stc89"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC89 / STC89LE52RC（3.3V） / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）"
sources:
  - "STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP 下载软件说明（STC89 冷启动 ISP 流程）"
  - "SDCC 4.4.0 / Keil C51 编译选项与 STC89 头文件"
  - "stcgal 1.6 Documentation（STC89 下载协议）"
---

# STC89 工具链命令速查表：外部 ADC 扩展：校准与线性化（命令与验证）（STC89LE52RC（3.3V） · R04-009）

> **适用型号/版本**：STC89（代表：STC89LE52RC（3.3V））｜ **SDK/工具链**：STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-stc89-toolchain-adc

## 适用范围与版本

- 适用型号：STC89LE52RC（3.3V）
- 芯片/内核：增强型 8051（默认 12T，可设定 6T 双倍速）
- 存储与 SDK：STC89C51RC 4 KB/512 B；STC89C52RC 8 KB/512 B；STC89C58RD+ 32 KB/1280 B + 内部 EEPROM；STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）
- 文档版本：STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：STC89 系列（STC89C51RC/RD+ 等）无内置 ADC：需外置 ADC（MCP3008/ADS1115/ADC0809）或比较器做阈值/低电检测
- 表型/平台组：工具链命令（mcs51 / stc89）
- 核验日期：2026-12-16
- 本表编号：R04-009-stc89-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：校准与线性化（命令与测试）**：STC89（适用 STC89LE52RC（3.3V））以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 为工具链，本篇聚焦「外部 ADC 扩展：校准与线性化（命令与测试）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-009-stc89-toolchain-adc。
2. **外部 ADC 扩展：校准与线性化（命令与复验）｜工具链与版本基线**：STC89 运用 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）；增强型 8051（默认 12T，可设置 6T 双倍速），STC89C51RC 4 KB/512 B；STC89C52RC 8 KB/512 B；STC89C58RD+ 32 KB/1280 B + 内部 EEPROM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **外部 ADC 扩展：校准与线性化（命令与复验）｜安装与版本排查**：s51 -t 8052 firmware.ihx；sdcc --version。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **外部 ADC 扩展：校准与线性化（命令与测试）｜目标/外设设定**：记录与复现时保留 s51 -t 8052 firmware.ihx 相应的 ADC/模拟采样 外设启用、引脚与时钟设定；TCON、SCON/SBUF 在菜单/设备树/初始化代码中核实。
5. **外部 ADC 扩展：校准与线性化（命令与测试）｜构建与烧录命令**：sdcc -mmcs51 --model-large -o firmware.ihx main.c；packihx firmware.ihx > firmware.hex。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **外部 ADC 扩展：校准与线性化（命令与测试）｜调试与寄存器查看**：stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex；用调试器 halt 后读 TCON 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **外部 ADC 扩展：校准与线性化（命令与复验）｜波形与日志复验**：注意外置 ADC 与 8051 电平/时序匹配；用示波器/万用表/逻辑分析仪复核 P3.0/P3.1（UART ISP 下载/调试） 与 P3.2/P3.3（INT0/INT1 外部中断/比较器输出） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **外部 ADC 扩展：校准与线性化（命令与测试）｜日志与错误定位**：ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开）；输入电压超过 VCC/参考导致损坏/饱和；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **外部 ADC 扩展：校准与线性化（命令与测试）｜五类主题命令交叉复核**：同页还需比对 PWM/定时输出：s51 -t 8052 firmware.ihx；电源/低功耗：sdcc --version；电机/执行器：sdcc -mmcs51 --model-large -o firmware.ihx main.c；电池/充电管理：packihx firmware.ihx > firmware.hex；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **外部 ADC 扩展：校准与线性化（命令与复验）｜批量复现与回归**：把 sdcc -mmcs51 --model-large -o firmware.ihx main.c 与设定版本写入脚本/CI，保存 s51 -t 8052 firmware.ihx 输出；每次升级 SDK/换板重跑并对比结果。
11. **外部 ADC 扩展：校准与线性化（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **外部 ADC 扩展：校准与线性化（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 SDCC 4.4.0 / Keil C51 编译选项与 STC89 头文件 与 stcgal 1.6 Documentation（STC89 下载协议）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外部 ADC 扩展：校准与线性化（命令与验证）） | `s51 -t 8052 firmware.ihx` | STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 | R04-009 焦点: P3.0/P3.1（UART ISP 下载/调试）；版本 2026-12-16 核验 |
| 目标配置/编译（外部 ADC 扩展：校准与线性化（命令与验证）） | `sdcc --version` | STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 | R04-009 焦点: P3.2/P3.3（INT0/INT1 外部中断/比较器输出）；版本 2026-12-16 核验 |
| 烧录/下载（外部 ADC 扩展：校准与线性化（命令与验证）） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 | R04-009 焦点: P2.0–P2.7（并行显示/外扩 ADC 地址数据）；版本 2026-12-16 核验 |
| 调试/寄存器查看（外部 ADC 扩展：校准与线性化（命令与验证）） | `packihx firmware.ihx > firmware.hex` | STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 | R04-009 焦点: VCC/GND/RST/XTAL（5V 最小系统）；版本 2026-12-16 核验 |
| 波形/日志验证（外部 ADC 扩展：校准与线性化（命令与验证）） | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 | R04-009 焦点: P1.0–P1.7（外接 ADC 控制/数据或 ADC0809 总线）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-009 · STC89 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）
# 主题: 外部 ADC 扩展：校准与线性化（命令与验证） | 适用: STC89LE52RC（3.3V）
s51 -t 8052 firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex
echo 'verify R04-009 adc stc89 done'
```

## 使用与核验建议

阅读本篇后可直接按 STC89LE52RC（3.3V） 的「外部 ADC 扩展：校准与线性化（命令与测试）」查验清单比对 s51 -t 8052 firmware.ihx 与 sdcc -mmcs51 --model-large -o firmware.ihx main.c，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-009-stc89-toolchain-adc）。

## 易错点与边界条件

- ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开）（本篇 R04-009-stc89-toolchain-adc 观察项）。
- 输入电压超过 VCC/参考导致损坏/饱和（本页 R04-009-stc89-toolchain-adc 观察项）。
- 查询标志未清/中断未响应导致卡死（本页 R04-009-stc89-toolchain-adc 观察项）。
- 设定边界：s51 -t 8052 firmware.ihx 与 sdcc -mmcs51 --model-large -o firmware.ihx main.c 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 对照复位值与保留位。（本篇 R04-009-stc89-toolchain-adc）
- 版本边界：R04-009-stc89-toolchain-adc 以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-009-stc89-toolchain-adc 迁移前先查验「外部 ADC 扩展：校准与线性化（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 s51 -t 8052 firmware.ihx 与 sdcc -mmcs51 --model-large -o firmware.ihx main.c），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（STC89LE52RC（3.3V））：围绕「外部 ADC 扩展：校准与线性化（命令与测试）」在 s51 -t 8052 firmware.ihx 上搭建最小测试，记录 `sdcc --version` 的输出，并比对 `SCON/SBUF` 的读回值。
- 任务 B：以 sdcc -mmcs51 --model-large -o firmware.ihx main.c 作交叉排查，对照 `P1/P2/P3` 与 `P1.3/P1.4（软件 I2C 接 ADS1115 示例，按板级）` 排查波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开）」边界场景，按本篇定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STC89LE52RC（3.3V）｜SDK STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0｜文档 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本篇 R04-009-stc89-toolchain-adc｜核验人/日期：______。

```bash
# R04-009 复核命令单 | STC89 | STC89LE52RC（3.3V）
# 主题: 外部 ADC 扩展：校准与线性化（命令与验证） | 域: ADC/模拟采样 | 焦点: s51 -t 8052 firmware.ihx
stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex
makebin -p firmware.ihx firmware.bin
STC-ISP GUI：选择 STC89C52RC/COM 口/波特率/冷启动下载
s51 -t 8052 firmware.ihx
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.3/P1.4（软件 I2C 接 ADS1115 示例，按板级）；P3.2/P3.3（INT0/INT1 外部中断/比较器输出） | s51 -t 8052 firmware.ihx / sdcc -mmcs51 --model-large -o firmware.ihx main.c 复用与电平/量程核对 | R04-009-P421 |
| 寄存器与标志 | IE/IP / TMOD | 示例配置值 0x57；按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 读回 | R04-009-R843 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 38%；采样周期 37 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T576 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2552 mV；输入电压超过 VCC/参考导致损坏/饱和 | 断电检查接线与极性后重试并记录波形 | R04-009-E033 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | STC89LE52RC（3.3V）；保留日志/波形/寄存器读回 | R04-009-C964 |

- 本篇查验顺序：P1.3/P1.4（软件 I2C 接 ADS1115 示例，按板级） → IE/IP → 输入电压超过 VCC/参考导致损坏/饱和 → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-009-stc89-adc-0694；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-009-stc89-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 s51 -t 8052 firmware.ihx。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | P3.2/P3.3（INT0/INT1 外部中断/比较器输出） | IE/IP | 启动 ADC 转换并等待完成标志 | 输入电压超过 VCC/参考导致损坏/饱和 | R04-009-stc89-toolchain-adc-S1-1771 |
| 快照 2（ADC/模拟采样） | P2.0–P2.7（并行显示/外扩 ADC 地址数据） | 外部 ADC 接口寄存器（软件模拟/并口） | 读取结果寄存器并换算电压 | 查询标志未清/中断未响应导致卡死 | R04-009-stc89-toolchain-adc-S2-4472 |
| 快照 3（ADC/模拟采样） | VCC/GND/RST/XTAL（5V 最小系统） | TMOD | ADC 参考/电源与输入引脚配置 | 分压电阻过大导致采样不准 | R04-009-stc89-toolchain-adc-S3-5823 |
| 快照 4（ADC/模拟采样） | P1.0–P1.7（外接 ADC 控制/数据或 ADC0809 总线） | TCON | ADC 中断或查询方式读取 | ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-009-stc89-toolchain-adc-S4-6071 |
| 快照 5（ADC/模拟采样） | P1.3/P1.4（软件 I2C 接 ADS1115 示例，按板级） | SCON/SBUF | ADC 软件滤波/校准 | ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-009-stc89-toolchain-adc-S5-5940 |
| 快照 6（ADC/模拟采样） | P3.0/P3.1（UART ISP 下载/调试） | P1/P2/P3 | ADC 初始化与通道选择（ADC_CONTR/ADMUX） | ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | R04-009-stc89-toolchain-adc-S6-8880 |
| 快照 7（ADC/模拟采样） | P3.2/P3.3（INT0/INT1 外部中断/比较器输出） | IE/IP | 启动 ADC 转换并等待完成标志 | 输入电压超过 VCC/参考导致损坏/饱和 | R04-009-stc89-toolchain-adc-S7-2094 |
| 快照 8（ADC/模拟采样） | P2.0–P2.7（并行显示/外扩 ADC 地址数据） | 外部 ADC 接口寄存器（软件模拟/并口） | 读取结果寄存器并换算电压 | 查询标志未清/中断未响应导致卡死 | R04-009-stc89-toolchain-adc-S8-7796 |
| 快照 9（ADC/模拟采样） | VCC/GND/RST/XTAL（5V 最小系统） | TMOD | ADC 参考/电源与输入引脚配置 | 分压电阻过大导致采样不准 | R04-009-stc89-toolchain-adc-S9-6481 |
| 快照 10（ADC/模拟采样） | P1.0–P1.7（外接 ADC 控制/数据或 ADC0809 总线） | TCON | ADC 中断或查询方式读取 | ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-009-stc89-toolchain-adc-S10-4018 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0xA2 0xAF 1614mV 1.89x` | ADC 通道/原始值/换算模板 | R04-009-V006 |
| V2 | `CH7 0x7E 0x45 1275mV 2.57x` | ADC 通道/原始值/换算模板 | R04-009-V316 |
| V3 | `CH4 0x82 0x89 1141mV 2.65x` | ADC 通道/原始值/换算模板 | R04-009-V252 |
| V4 | `CH6 0x16 0x19 973mV 3.25x` | ADC 通道/原始值/换算模板 | R04-009-V155 |
| V5 | `CH6 0x73 0xC2 1675mV 2.3x` | ADC 通道/原始值/换算模板 | R04-009-V714 |
| V6 | `CH4 0x93 0x42 1314mV 3.02x` | ADC 通道/原始值/换算模板 | R04-009-V630 |
| V7 | `CH3 0x39 0x13 932mV 3.09x` | ADC 通道/原始值/换算模板 | R04-009-V980 |
| V8 | `CH5 0x08 0x6C 2483mV 2.51x` | ADC 通道/原始值/换算模板 | R04-009-V088 |
| V9 | `CH4 0x89 0x53 2469mV 3.0x` | ADC 通道/原始值/换算模板 | R04-009-V478 |
| V10 | `CH6 0x39 0xF4 930mV 1.6x` | ADC 通道/原始值/换算模板 | R04-009-V465 |

## 来源与口径

- STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）
- STC-ISP 下载软件说明（STC89 冷启动 ISP 流程）
- SDCC 4.4.0 / Keil C51 编译选项与 STC89 头文件
- stcgal 1.6 Documentation（STC89 下载协议）

- 口径说明（R04-009-stc89-toolchain-adc）：适用 STC89LE52RC（3.3V），主题「外部 ADC 扩展：校准与线性化（命令与复验）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stc89-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-stc89-toolchain-009.md)
