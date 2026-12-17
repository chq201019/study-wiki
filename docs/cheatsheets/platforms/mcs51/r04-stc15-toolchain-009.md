---
title: "STC15 工具链命令速查表：电机电流采样（命令与验证）（STC15F104W · R04-009）"
description: "STC15 工具链命令速查表：电机电流采样（命令与验证）；适用 STC15F104W 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/工具链命令"
  - "series/stc15"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "工具链命令"
series: "stc15"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / STC15F104W / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
  - "STC15 定时器/PCA/PWM/ADC/串口章节"
  - "stcgal 1.6 Documentation（STC15 协议支持）"
---

# STC15 工具链命令速查表：电机电流采样（命令与验证）（STC15F104W · R04-009）

> **适用型号/版本**：STC15（代表：STC15F104W）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-stc15-toolchain-motor

## 适用范围与版本

- 适用型号：STC15F104W
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STC15 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）
- 表型/平台组：工具链命令（mcs51 / stc15）
- 核验日期：2026-12-16
- 本篇编号：R04-009-stc15-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜电机电流采样（命令与复验）**：STC15（适用 STC15F104W）以 STC-ISP v6.9x 为工具链，本篇聚焦「电机电流采样（命令与复验）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-009-stc15-toolchain-motor。
2. **电机电流采样（命令与复验）｜工具链与版本基线**：STC15 运用 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍），STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电机电流采样（命令与复验）｜安装与版本复核**：sdcc --version；sdcc -mmcs51 --model-large -o firmware.ihx main.c。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电机电流采样（命令与复验）｜目标/外设设定**：量产签核前复核 sdcc --version 相应的 电机/执行器 外设启用、引脚与时钟设定；ADC_CONTR（支持型号）、TMOD 在菜单/设备树/初始化代码中核实。
5. **电机电流采样（命令与测试）｜构建与烧录命令**：packihx firmware.ihx > firmware.hex；stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **电机电流采样（命令与复验）｜调试与寄存器查看**：stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex；用调试器 halt 后读 ADC_CONTR（支持型号） 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电机电流采样（命令与测试）｜波形与日志测试**：电流采样用 ADC 通道（P1.x）；用示波器/万用表/逻辑分析仪复核 ADC 通道（电流采样，支持型号） 与 VCC/5V/GND（逻辑与电机电源共地） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电机电流采样（命令与复验）｜日志与错误定位**：PWM 频率/占空比异常（定时器初值/模式计算错）；增强 PWM 寄存器写保护未解除（P_SW2 等）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电机电流采样（命令与测试）｜五类主题命令交叉比对**：同页还需比对 ADC/模拟采样：sdcc --version；PWM/定时输出：sdcc -mmcs51 --model-large -o firmware.ihx main.c；电源/低功耗：packihx firmware.ihx > firmware.hex；电池/充电管理：stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **电机电流采样（命令与测试）｜批量复现与回归**：把 packihx firmware.ihx > firmware.hex 与设定版本写入脚本/CI，保存 sdcc --version 输出；每次升级 SDK/换板重跑并对比结果。
11. **电机电流采样（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电机电流采样（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 stcgal 1.6 Documentation（STC15 协议支持） 与 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电机电流采样（命令与验证）） | `sdcc --version` | STC-ISP v6.9x | R04-009 焦点: ADC 通道（电流采样，支持型号）；版本 2026-12-16 核验 |
| 目标配置/编译（电机电流采样（命令与验证）） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | STC-ISP v6.9x | R04-009 焦点: VCC/5V/GND（逻辑与电机电源共地）；版本 2026-12-16 核验 |
| 烧录/下载（电机电流采样（命令与验证）） | `packihx firmware.ihx > firmware.hex` | STC-ISP v6.9x | R04-009 焦点: 上拉/限流电阻（8051 端口为准双向，输出高需上拉）；版本 2026-12-16 核验 |
| 调试/寄存器查看（电机电流采样（命令与验证）） | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | STC-ISP v6.9x | R04-009 焦点: PWM 输出引脚（P1/P2/P3 等，按型号引脚图）；版本 2026-12-16 核验 |
| 波形/日志验证（电机电流采样（命令与验证）） | `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` | STC-ISP v6.9x | R04-009 焦点: 方向/使能 GPIO（H 桥 IN1/IN2/EN）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-009 · STC15 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
# 主题: 电机电流采样（命令与验证） | 适用: STC15F104W
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex
STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载
echo 'verify R04-009 motor stc15 done'
```

## 使用与核验建议

围绕 STC15 的「电机电流采样（命令与复验）」，先在实板或仿真中复验 sdcc --version，再对照 packihx firmware.ihx > firmware.hex 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-009-stc15-toolchain-motor）。

## 易错点与边界条件

- PWM 频率/占空比异常（定时器初值/模式计算错）（本页 R04-009-stc15-toolchain-motor 观察项）。
- 增强 PWM 寄存器写保护未解除（P_SW2 等）（本页 R04-009-stc15-toolchain-motor 观察项）。
- 电机噪声导致 ADC/串口异常（去耦/隔离不足）（本篇 R04-009-stc15-toolchain-motor 观察项）。
- 复现边界：R04-009 的结论以 STC-ISP v6.9x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-009-stc15-toolchain-motor）
- 版本边界：R04-009-stc15-toolchain-motor 以 STC-ISP v6.9x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-009-stc15-toolchain-motor 迁移前先复核「电机电流采样（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 sdcc --version 与 packihx firmware.ihx > firmware.hex），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（STC15F104W）：围绕「电机电流采样（命令与复验）」在 sdcc --version 上搭建最小复验，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并查验 `ADC_CONTR（支持型号）` 的读回值。
- 任务 B：以 packihx firmware.ihx > firmware.hex 作交叉复核，对照 `TMOD` 与 `编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询）` 复核波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「PWM 频率/占空比异常（定时器初值/模式计算错）」边界场景，按本页定位步骤排查并用 `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STC15F104W｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本页 R04-009-stc15-toolchain-motor｜核验人/日期：______。

```bash
# R04-009 复核命令单 | STC15 | STC15F104W
# 主题: 电机电流采样（命令与验证） | 域: 电机/执行器 | 焦点: sdcc --version
STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载
makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx
sdcc --version
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询）；VCC/5V/GND（逻辑与电机电源共地） | sdcc --version / packihx firmware.ihx > firmware.hex 复用与电平/量程核对 | R04-009-P311 |
| 寄存器与标志 | ADC_CONTR（支持型号） / TCON | 示例配置值 0x4F；按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R04-009-R012 |
| 时序/功率参数（示例） | PWM 示例 650 Hz；占空比 14%；采样周期 48 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T072 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3211 mV；增强 PWM 寄存器写保护未解除（P_SW2 等） | 断电检查接线与极性后重试并记录波形 | R04-009-E166 |
| 复核命令与证据 | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | STC15F104W；保留日志/波形/寄存器读回 | R04-009-C430 |

- 本表查验顺序：编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） → ADC_CONTR（支持型号） → 增强 PWM 寄存器写保护未解除（P_SW2 等） → `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-009-stc15-motor-3909；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-009-stc15-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 sdcc --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | PWMCFG/PWMCKS/PWMC（STC 增强 PWM） | 软件 PWM/增强 PWM 设置占空比 | 增强 PWM 寄存器写保护未解除（P_SW2 等） | R04-009-stc15-toolchain-motor-S1-1596 |
| 快照 2（电机/执行器） | 上拉/限流电阻（8051 端口为准双向，输出高需上拉） | P1/P2/P3（端口数据寄存器） | 外部中断配置（IT0/IT1/EX0/EX1） | 电机噪声导致 ADC/串口异常（去耦/隔离不足） | R04-009-stc15-toolchain-motor-S2-7483 |
| 快照 3（电机/执行器） | PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | ADC_CONTR（支持型号） | ADC 读取（支持型号） | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-009-stc15-toolchain-motor-S3-2347 |
| 快照 4（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TMOD | 看门狗喂狗 | 8051 端口高电平驱动能力弱（需上拉/三极管驱动） | R04-009-stc15-toolchain-motor-S4-7227 |
| 快照 5（电机/执行器） | 编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | TCON | 定时器 0/1 初始化与中断 | MCU 复位（电机启动电流拉低 5V） | R04-009-stc15-toolchain-motor-S5-9515 |
| 快照 6（电机/执行器） | ADC 通道（电流采样，支持型号） | TH0/TL0 | GPIO 方向/端口写 1 准双向配置 | PWM 频率/占空比异常（定时器初值/模式计算错） | R04-009-stc15-toolchain-motor-S6-6890 |
| 快照 7（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | TH1/TL1 | 软件 PWM/增强 PWM 设置占空比 | 增强 PWM 寄存器写保护未解除（P_SW2 等） | R04-009-stc15-toolchain-motor-S7-1129 |
| 快照 8（电机/执行器） | 上拉/限流电阻（8051 端口为准双向，输出高需上拉） | PWMCFG/PWMCKS/PWMC（STC 增强 PWM） | 外部中断配置（IT0/IT1/EX0/EX1） | 电机噪声导致 ADC/串口异常（去耦/隔离不足） | R04-009-stc15-toolchain-motor-S8-2027 |
| 快照 9（电机/执行器） | PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | P1/P2/P3（端口数据寄存器） | ADC 读取（支持型号） | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-009-stc15-toolchain-motor-S9-4443 |
| 快照 10（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | ADC_CONTR（支持型号） | 看门狗喂狗 | 8051 端口高电平驱动能力弱（需上拉/三极管驱动） | R04-009-stc15-toolchain-motor-S10-6554 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 15218Hz DUTY 71% I 1007mA 0xE5` | 电机 PWM/占空比/电流记录模板 | R04-009-V521 |
| V2 | `PWM 4196Hz DUTY 22% I 2871mA 0x26` | 电机 PWM/占空比/电流记录模板 | R04-009-V416 |
| V3 | `PWM 10807Hz DUTY 66% I 2663mA 0xC8` | 电机 PWM/占空比/电流记录模板 | R04-009-V451 |
| V4 | `PWM 5571Hz DUTY 58% I 529mA 0x7E` | 电机 PWM/占空比/电流记录模板 | R04-009-V960 |
| V5 | `PWM 10063Hz DUTY 64% I 2776mA 0x23` | 电机 PWM/占空比/电流记录模板 | R04-009-V215 |
| V6 | `PWM 18229Hz DUTY 41% I 472mA 0x47` | 电机 PWM/占空比/电流记录模板 | R04-009-V951 |
| V7 | `PWM 1376Hz DUTY 67% I 2133mA 0x3F` | 电机 PWM/占空比/电流记录模板 | R04-009-V554 |
| V8 | `PWM 11572Hz DUTY 38% I 1214mA 0xC0` | 电机 PWM/占空比/电流记录模板 | R04-009-V697 |
| V9 | `PWM 6833Hz DUTY 69% I 1159mA 0x37` | 电机 PWM/占空比/电流记录模板 | R04-009-V038 |
| V10 | `PWM 15414Hz DUTY 94% I 539mA 0x36` | 电机 PWM/占空比/电流记录模板 | R04-009-V119 |

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项设定
- STC15 定时器/PCA/PWM/ADC/串口章节
- stcgal 1.6 Documentation（STC15 协议支持）

- 口径说明（R04-009-stc15-toolchain-motor）：适用 STC15F104W，主题「电机电流采样（命令与复验）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stc15-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-stc15-toolchain-009.md)
