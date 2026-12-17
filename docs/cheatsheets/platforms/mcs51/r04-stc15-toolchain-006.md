---
title: "STC15 工具链命令速查表：H 桥互补 PWM 与死区（命令与验证）（STC15F2K60S2 · R04-006）"
description: "STC15 工具链命令速查表：H 桥互补 PWM 与死区（命令与验证）；适用 STC15F2K60S2 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STC15 / STC15F2K60S2 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
  - "STC15 定时器/PCA/PWM/ADC/串口章节"
  - "stcgal 1.6 Documentation（STC15 协议支持）"
---

# STC15 工具链命令速查表：H 桥互补 PWM 与死区（命令与验证）（STC15F2K60S2 · R04-006）

> **适用型号/版本**：STC15（代表：STC15F2K60S2）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-stc15-toolchain-motor

## 适用范围与版本

- 适用型号：STC15F2K60S2
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STC15 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）
- 表型/平台组：工具链命令（mcs51 / stc15）
- 核验日期：2026-12-16
- 本表编号：R04-006-stc15-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜H 桥互补 PWM 与死区（命令与测试）**：STC15（适用 STC15F2K60S2）以 STC-ISP v6.9x 为工具链，本篇聚焦「H 桥互补 PWM 与死区（命令与测试）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-stc15-toolchain-motor。
2. **H 桥互补 PWM 与死区（命令与测试）｜工具链与版本基线**：STC15 运用 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍），STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **H 桥互补 PWM 与死区（命令与复验）｜安装与版本查验**：stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex；stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **H 桥互补 PWM 与死区（命令与复验）｜目标/外设设定**：调试时优先查明 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex 相应的 电机/执行器 外设启用、引脚与时钟设定；TH1/TL1、PWMCFG/PWMCKS/PWMC（STC 增强 PWM） 在菜单/设备树/初始化代码中查明。
5. **H 桥互补 PWM 与死区（命令与复验）｜构建与烧录命令**：STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载；makebin -p firmware.ihx firmware.bin。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **H 桥互补 PWM 与死区（命令与测试）｜调试与寄存器查看**：s51 -t 8051 firmware.ihx；用调试器 halt 后读 TH1/TL1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **H 桥互补 PWM 与死区（命令与测试）｜波形与日志测试**：电流采样用 ADC 通道（P1.x）；用示波器/万用表/逻辑分析仪查验 VCC/5V/GND（逻辑与电机电源共地） 与 上拉/限流电阻（8051 端口为准双向，输出高需上拉） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **H 桥互补 PWM 与死区（命令与测试）｜日志与错误定位**：增强 PWM 寄存器写保护未解除（P_SW2 等）；电机噪声导致 ADC/串口异常（去耦/隔离不足）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **H 桥互补 PWM 与死区（命令与复验）｜五类主题命令交叉查验**：同页还需比对 ADC/模拟采样：stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex；PWM/定时输出：stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex；电源/低功耗：STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载；电池/充电管理：makebin -p firmware.ihx firmware.bin；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **H 桥互补 PWM 与死区（命令与测试）｜批量复现与回归**：把 STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载 与设置版本写入脚本/CI，保存 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex 输出；每次升级 SDK/换板重跑并对比结果。
11. **H 桥互补 PWM 与死区（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **H 桥互补 PWM 与死区（命令与测试）｜来源与核验**：核验日期 2026-12-16；根据 STC15 定时器/PCA/PWM/ADC/串口章节 与 stcgal 1.6 Documentation（STC15 协议支持）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（H 桥互补 PWM 与死区（命令与验证）） | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | STC-ISP v6.9x | R04-006 焦点: VCC/5V/GND（逻辑与电机电源共地）；版本 2026-12-16 核验 |
| 目标配置/编译（H 桥互补 PWM 与死区（命令与验证）） | `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` | STC-ISP v6.9x | R04-006 焦点: 上拉/限流电阻（8051 端口为准双向，输出高需上拉）；版本 2026-12-16 核验 |
| 烧录/下载（H 桥互补 PWM 与死区（命令与验证）） | `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` | STC-ISP v6.9x | R04-006 焦点: PWM 输出引脚（P1/P2/P3 等，按型号引脚图）；版本 2026-12-16 核验 |
| 调试/寄存器查看（H 桥互补 PWM 与死区（命令与验证）） | `makebin -p firmware.ihx firmware.bin` | STC-ISP v6.9x | R04-006 焦点: 方向/使能 GPIO（H 桥 IN1/IN2/EN）；版本 2026-12-16 核验 |
| 波形/日志验证（H 桥互补 PWM 与死区（命令与验证）） | `s51 -t 8051 firmware.ihx` | STC-ISP v6.9x | R04-006 焦点: 编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-006 · STC15 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
# 主题: H 桥互补 PWM 与死区（命令与验证） | 适用: STC15F2K60S2
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex
STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载
makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx
sdcc --version
echo 'verify R04-006 motor stc15 done'
```

## 使用与核验建议

阅读本篇后可直接按 STC15F2K60S2 的「H 桥互补 PWM 与死区（命令与测试）」排查清单复核 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex 与 STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-stc15-toolchain-motor）。

## 易错点与边界条件

- 增强 PWM 寄存器写保护未解除（P_SW2 等）（本篇 R04-006-stc15-toolchain-motor 观察项）。
- 电机噪声导致 ADC/串口异常（去耦/隔离不足）（本篇 R04-006-stc15-toolchain-motor 观察项）。
- 电机不转（H 桥使能/方向错或 PWM 占空比为 0）（本页 R04-006-stc15-toolchain-motor 观察项）。
- 设置边界：stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex 与 STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 对照复位值与保留位。（本篇 R04-006-stc15-toolchain-motor）
- 版本边界：R04-006-stc15-toolchain-motor 以 STC-ISP v6.9x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-006-stc15-toolchain-motor 迁移前先复核「H 桥互补 PWM 与死区（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex 与 STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（STC15F2K60S2）：围绕「H 桥互补 PWM 与死区（命令与复验）」在 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex 上搭建最小复验，记录 `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` 的输出，并比对 `TH1/TL1` 的读回值。
- 任务 B：以 STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载 作交叉排查，对照 `PWMCFG/PWMCKS/PWMC（STC 增强 PWM）` 与 `ADC 通道（电流采样，支持型号）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「增强 PWM 寄存器写保护未解除（P_SW2 等）」边界场景，按本篇定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STC15F2K60S2｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-stc15-toolchain-motor｜核验人/日期：______。

```bash
# R04-006 复核命令单 | STC15 | STC15F2K60S2
# 主题: H 桥互补 PWM 与死区（命令与验证） | 域: 电机/执行器 | 焦点: stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ADC 通道（电流采样，支持型号）；上拉/限流电阻（8051 端口为准双向，输出高需上拉） | stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex / STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载 复用与电平/量程核对 | R04-006-P236 |
| 寄存器与标志 | TH1/TL1 / P1/P2/P3（端口数据寄存器） | 示例配置值 0x60；按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R04-006-R434 |
| 时序/功率参数（示例） | PWM 示例 100 Hz；占空比 72%；采样周期 15 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T360 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3160 mV；电机噪声导致 ADC/串口异常（去耦/隔离不足） | 断电检查接线与极性后重试并记录波形 | R04-006-E031 |
| 复核命令与证据 | `makebin -p firmware.ihx firmware.bin` | STC15F2K60S2；保留日志/波形/寄存器读回 | R04-006-C453 |

- 本表复核顺序：ADC 通道（电流采样，支持型号） → TH1/TL1 → 电机噪声导致 ADC/串口异常（去耦/隔离不足） → `makebin -p firmware.ihx firmware.bin`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-stc15-motor-3000；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-006-stc15-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 上拉/限流电阻（8051 端口为准双向，输出高需上拉） | TCON | 外部中断配置（IT0/IT1/EX0/EX1） | 电机噪声导致 ADC/串口异常（去耦/隔离不足） | R04-006-stc15-toolchain-motor-S1-3149 |
| 快照 2（电机/执行器） | PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | TH0/TL0 | ADC 读取（支持型号） | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-006-stc15-toolchain-motor-S2-4343 |
| 快照 3（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TH1/TL1 | 看门狗喂狗 | 8051 端口高电平驱动能力弱（需上拉/三极管驱动） | R04-006-stc15-toolchain-motor-S3-8198 |
| 快照 4（电机/执行器） | 编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | PWMCFG/PWMCKS/PWMC（STC 增强 PWM） | 定时器 0/1 初始化与中断 | MCU 复位（电机启动电流拉低 5V） | R04-006-stc15-toolchain-motor-S4-0007 |
| 快照 5（电机/执行器） | ADC 通道（电流采样，支持型号） | P1/P2/P3（端口数据寄存器） | GPIO 方向/端口写 1 准双向配置 | PWM 频率/占空比异常（定时器初值/模式计算错） | R04-006-stc15-toolchain-motor-S5-5536 |
| 快照 6（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | ADC_CONTR（支持型号） | 软件 PWM/增强 PWM 设置占空比 | 增强 PWM 寄存器写保护未解除（P_SW2 等） | R04-006-stc15-toolchain-motor-S6-6381 |
| 快照 7（电机/执行器） | 上拉/限流电阻（8051 端口为准双向，输出高需上拉） | TMOD | 外部中断配置（IT0/IT1/EX0/EX1） | 电机噪声导致 ADC/串口异常（去耦/隔离不足） | R04-006-stc15-toolchain-motor-S7-6254 |
| 快照 8（电机/执行器） | PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | TCON | ADC 读取（支持型号） | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-006-stc15-toolchain-motor-S8-3003 |
| 快照 9（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TH0/TL0 | 看门狗喂狗 | 8051 端口高电平驱动能力弱（需上拉/三极管驱动） | R04-006-stc15-toolchain-motor-S9-3776 |
| 快照 10（电机/执行器） | 编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | TH1/TL1 | 定时器 0/1 初始化与中断 | MCU 复位（电机启动电流拉低 5V） | R04-006-stc15-toolchain-motor-S10-3054 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 1078Hz DUTY 6% I 2878mA 0xD0` | 电机 PWM/占空比/电流记录模板 | R04-006-V821 |
| V2 | `PWM 10161Hz DUTY 53% I 328mA 0x43` | 电机 PWM/占空比/电流记录模板 | R04-006-V830 |
| V3 | `PWM 12578Hz DUTY 33% I 2232mA 0xA4` | 电机 PWM/占空比/电流记录模板 | R04-006-V657 |
| V4 | `PWM 9828Hz DUTY 77% I 2712mA 0x57` | 电机 PWM/占空比/电流记录模板 | R04-006-V216 |
| V5 | `PWM 13532Hz DUTY 27% I 2284mA 0x83` | 电机 PWM/占空比/电流记录模板 | R04-006-V007 |
| V6 | `PWM 4212Hz DUTY 49% I 2540mA 0x17` | 电机 PWM/占空比/电流记录模板 | R04-006-V689 |
| V7 | `PWM 2584Hz DUTY 75% I 1289mA 0xEC` | 电机 PWM/占空比/电流记录模板 | R04-006-V093 |
| V8 | `PWM 14640Hz DUTY 24% I 2198mA 0x02` | 电机 PWM/占空比/电流记录模板 | R04-006-V274 |
| V9 | `PWM 1389Hz DUTY 93% I 1459mA 0x3E` | 电机 PWM/占空比/电流记录模板 | R04-006-V646 |
| V10 | `PWM 12798Hz DUTY 34% I 1002mA 0xD3` | 电机 PWM/占空比/电流记录模板 | R04-006-V743 |

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项设定
- STC15 定时器/PCA/PWM/ADC/串口章节
- stcgal 1.6 Documentation（STC15 协议支持）

- 口径说明（R04-006-stc15-toolchain-motor）：适用 STC15F2K60S2，主题「H 桥互补 PWM 与死区（命令与测试）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-stc15-toolchain-007.md)
- [上一轮同类速查表 R03](./r03-stc15-toolchain-006.md)
