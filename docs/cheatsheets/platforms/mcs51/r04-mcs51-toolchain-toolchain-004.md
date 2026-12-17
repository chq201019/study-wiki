---
title: "8051 工具链与下载 工具链命令速查表：ADC 分压采样与量程换算（命令与验证）（uCsim s51 仿真 · R04-004）"
description: "8051 工具链与下载 工具链命令速查表：ADC 分压采样与量程换算（命令与验证）；适用 uCsim s51 仿真 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/工具链命令"
  - "series/mcs51-toolchain"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "工具链命令"
series: "mcs51-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "8051 工具链与下载 / uCsim s51 仿真 / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim"
sources:
  - "SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）"
  - "Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）"
  - "STC-ISP v6.9x User Guide 与 STC-ISP 下载协议"
  - "stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）"
---

# 8051 工具链与下载 工具链命令速查表：ADC 分压采样与量程换算（命令与验证）（uCsim s51 仿真 · R04-004）

> **适用型号/版本**：8051 工具链与下载（代表：uCsim s51 仿真）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-mcs51-toolchain-toolchain-adc

## 适用范围与版本

- 适用型号：uCsim s51 仿真
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：8051 工具链与模拟/电源/电机相关设定：SDCC/Keil C51 编译、STC-ISP/stcgal 下载、寄存器头文件与调试
- 表型/平台组：工具链命令（mcs51 / mcs51-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-004-mcs51-toolchain-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 分压采样与量程换算（命令与测试）**：8051 工具链与下载（适用 uCsim s51 仿真）以 SDCC 4.4.0 为工具链，本篇聚焦「ADC 分压采样与量程换算（命令与测试）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-004-mcs51-toolchain-toolchain-adc。
2. **ADC 分压采样与量程换算（命令与复验）｜工具链与版本基线**：8051 工具链与下载 使用 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim；经典 8051 / STC89 / STC15 / STC8，按目标芯片 Flash/SRAM/EEPROM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 分压采样与量程换算（命令与复验）｜安装与版本排查**：uv4 -b project.uvproj -o build.log（Keil C51）；s51 -t 8051 firmware.ihx（uCsim 仿真）。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 分压采样与量程换算（命令与复验）｜目标/外设设置**：评审与测试时重点看 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex 相应的 ADC/模拟采样 外设启用、引脚与时钟设置；PWMCFG/PWMC（STC 增强 PWM）、SFR/扩展 SFR（P_SW2 使能） 在菜单/设备树/初始化代码中查明。
5. **ADC 分压采样与量程换算（命令与复验）｜构建与烧录命令**：sdobjcopy -O ihex firmware.ihx；sdcc --version。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **ADC 分压采样与量程换算（命令与复验）｜调试与寄存器查看**：sdcc -mmcs51 --model-large -o firmware.ihx main.c；用调试器 halt 后读 PWMCFG/PWMC（STC 增强 PWM） 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 分压采样与量程换算（命令与测试）｜波形与日志测试**：下载线与电机/大电流线分开；用示波器/万用表/逻辑分析仪比对 调试串口/逻辑分析仪测试点 与 STC UART 下载引脚 P3.0/P3.1（TX/RX，冷启动下载） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 分压采样与量程换算（命令与测试）｜日志与错误定位**：分压电阻过大导致采样不准；ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚设定错）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 分压采样与量程换算（命令与测试）｜五类主题命令交叉排查**：同页还需查验 PWM/定时输出：uv4 -b project.uvproj -o build.log（Keil C51）；电源/低功耗：s51 -t 8051 firmware.ihx（uCsim 仿真）；电机/执行器：sdobjcopy -O ihex firmware.ihx；电池/充电管理：sdcc --version；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **ADC 分压采样与量程换算（命令与复验）｜批量复现与回归**：把 sdobjcopy -O ihex firmware.ihx 与设置版本写入脚本/CI，保存 uv4 -b project.uvproj -o build.log（Keil C51） 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 分压采样与量程换算（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 分压采样与量程换算（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断） 与 STC-ISP v6.9x User Guide 与 STC-ISP 下载协议；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 分压采样与量程换算（命令与验证）） | `uv4 -b project.uvproj -o build.log（Keil C51）` | SDCC 4.4.0 | R04-004 焦点: 调试串口/逻辑分析仪测试点；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 分压采样与量程换算（命令与验证）） | `s51 -t 8051 firmware.ihx（uCsim 仿真）` | SDCC 4.4.0 | R04-004 焦点: STC UART 下载引脚 P3.0/P3.1（TX/RX，冷启动下载）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 分压采样与量程换算（命令与验证）） | `sdobjcopy -O ihex firmware.ihx` | SDCC 4.4.0 | R04-004 焦点: STC USB 下载引脚（STC8H/STC8A 等带 USB 型号，D-/D+）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 分压采样与量程换算（命令与验证）） | `sdcc --version` | SDCC 4.4.0 | R04-004 焦点: VCC/GND（5V/3.3V 按型号）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 分压采样与量程换算（命令与验证）） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | SDCC 4.4.0 | R04-004 焦点: RST/RESET（复位/冷启动）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-004 · 8051 工具链与下载 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
# 主题: ADC 分压采样与量程换算（命令与验证） | 适用: uCsim s51 仿真
uv4 -b project.uvproj -o build.log（Keil C51）
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdobjcopy -O ihex firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R04-004 adc mcs51-toolchain done'
```

## 使用与核验建议

处理 8051 工具链与下载（uCsim s51 仿真）的「ADC 分压采样与量程换算（命令与复验）」时，把 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex 作为入口、uv4 -b project.uvproj -o build.log（Keil C51） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-mcs51-toolchain-toolchain-adc）。

## 易错点与边界条件

- 分压电阻过大导致采样不准（本篇 R04-004-mcs51-toolchain-toolchain-adc 观察项）。
- ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚设定错）（本篇 R04-004-mcs51-toolchain-toolchain-adc 观察项）。
- ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接）（本篇 R04-004-mcs51-toolchain-toolchain-adc 观察项）。
- 电气边界：下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地），焦点 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-004-mcs51-toolchain-toolchain-adc）
- 版本边界：R04-004-mcs51-toolchain-toolchain-adc 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-mcs51-toolchain-toolchain-adc 迁移前先复核「ADC 分压采样与量程换算（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex 与 uv4 -b project.uvproj -o build.log（Keil C51）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（uCsim s51 仿真）：围绕「ADC 分压采样与量程换算（命令与测试）」在 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex 上搭建最小测试，记录 `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` 的输出，并复核 `SFR/扩展 SFR（P_SW2 使能）` 的读回值。
- 任务 B：以 uv4 -b project.uvproj -o build.log（Keil C51） 作交叉查验，对照 `STC-ISP 选项字节（时钟分频/复位脚/看门狗）` 与 `XTAL/IRC（时钟源设置）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「分压电阻过大导致采样不准」边界场景，按本页定位步骤排查并用 `s51 -t 8051 firmware.ihx（uCsim 仿真）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 uCsim s51 仿真｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-mcs51-toolchain-toolchain-adc｜核验人/日期：______。

```bash
# R04-004 复核命令单 | 8051 工具链与下载 | uCsim s51 仿真
# 主题: ADC 分压采样与量程换算（命令与验证） | 域: ADC/模拟采样 | 焦点: stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | XTAL/IRC（时钟源配置）；STC UART 下载引脚 P3.0/P3.1（TX/RX，冷启动下载） | stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex / uv4 -b project.uvproj -o build.log（Keil C51） 复用与电平/量程核对 | R04-004-P657 |
| 寄存器与标志 | TMOD/TCON（定时器） / ADC_CONTR/ADC_RES（ADC 支持型号） | 示例配置值 0x29；按 SDCC 4.4.0 User Manual 读回 | R04-004-R806 |
| 时序/功率参数（示例） | PWM 示例 1400 Hz；占空比 65%；采样周期 42 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T078 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2603 mV；ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | 断电检查接线与极性后重试并记录波形 | R04-004-E172 |
| 复核命令与证据 | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | uCsim s51 仿真；保留日志/波形/寄存器读回 | R04-004-C629 |

- 本表查验顺序：XTAL/IRC（时钟源设定） → TMOD/TCON（定时器） → ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚设定错） → `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-mcs51-toolchain-adc-5308；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-mcs51-toolchain-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | STC UART 下载引脚 P3.0/P3.1（TX/RX，冷启动下载） | TMOD/TCON（定时器） | ADC 中断或查询方式读取 | ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-004-mcs51-toolchain-toolchain-adc-S1-5899 |
| 快照 2（ADC/模拟采样） | STC USB 下载引脚（STC8H/STC8A 等带 USB 型号，D-/D+） | PCON（IDL/PD） | ADC 软件滤波/校准 | ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-004-mcs51-toolchain-toolchain-adc-S2-8516 |
| 快照 3（ADC/模拟采样） | VCC/GND（5V/3.3V 按型号） | ADC_CONTR/ADC_RES（ADC 支持型号） | ADC 初始化与通道选择（ADC_CONTR/ADMUX） | ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | R04-004-mcs51-toolchain-toolchain-adc-S3-0262 |
| 快照 4（ADC/模拟采样） | RST/RESET（复位/冷启动） | PWMCFG/PWMC（STC 增强 PWM） | 启动 ADC 转换并等待完成标志 | 输入电压超过 VCC/参考导致损坏/饱和 | R04-004-mcs51-toolchain-toolchain-adc-S4-7543 |
| 快照 5（ADC/模拟采样） | XTAL/IRC（时钟源配置） | SFR/扩展 SFR（P_SW2 使能） | 读取结果寄存器并换算电压 | 查询标志未清/中断未响应导致卡死 | R04-004-mcs51-toolchain-toolchain-adc-S5-2307 |
| 快照 6（ADC/模拟采样） | 调试串口/逻辑分析仪测试点 | STC-ISP 选项字节（时钟分频/复位脚/看门狗） | ADC 参考/电源与输入引脚配置 | 分压电阻过大导致采样不准 | R04-004-mcs51-toolchain-toolchain-adc-S6-9048 |
| 快照 7（ADC/模拟采样） | STC UART 下载引脚 P3.0/P3.1（TX/RX，冷启动下载） | TMOD/TCON（定时器） | ADC 中断或查询方式读取 | ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-004-mcs51-toolchain-toolchain-adc-S7-9621 |
| 快照 8（ADC/模拟采样） | STC USB 下载引脚（STC8H/STC8A 等带 USB 型号，D-/D+） | PCON（IDL/PD） | ADC 软件滤波/校准 | ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-004-mcs51-toolchain-toolchain-adc-S8-8357 |
| 快照 9（ADC/模拟采样） | VCC/GND（5V/3.3V 按型号） | ADC_CONTR/ADC_RES（ADC 支持型号） | ADC 初始化与通道选择（ADC_CONTR/ADMUX） | ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | R04-004-mcs51-toolchain-toolchain-adc-S9-6606 |
| 快照 10（ADC/模拟采样） | RST/RESET（复位/冷启动） | PWMCFG/PWMC（STC 增强 PWM） | 启动 ADC 转换并等待完成标志 | 输入电压超过 VCC/参考导致损坏/饱和 | R04-004-mcs51-toolchain-toolchain-adc-S10-9652 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH2 0x5A 0x05 1213mV 2.46x` | ADC 通道/原始值/换算模板 | R04-004-V574 |
| V2 | `CH6 0xC9 0x18 1204mV 2.81x` | ADC 通道/原始值/换算模板 | R04-004-V047 |
| V3 | `CH5 0x2A 0x34 1365mV 3.01x` | ADC 通道/原始值/换算模板 | R04-004-V240 |
| V4 | `CH6 0x16 0x72 1457mV 3.4x` | ADC 通道/原始值/换算模板 | R04-004-V103 |
| V5 | `CH2 0x70 0xD9 1256mV 1.48x` | ADC 通道/原始值/换算模板 | R04-004-V592 |
| V6 | `CH1 0x06 0x0F 882mV 1.37x` | ADC 通道/原始值/换算模板 | R04-004-V457 |
| V7 | `CH3 0x5C 0x0B 2199mV 2.01x` | ADC 通道/原始值/换算模板 | R04-004-V552 |
| V8 | `CH8 0x47 0xCB 919mV 3.28x` | ADC 通道/原始值/换算模板 | R04-004-V184 |
| V9 | `CH8 0xF1 0x0A 2372mV 2.43x` | ADC 通道/原始值/换算模板 | R04-004-V854 |
| V10 | `CH5 0x21 0x33 1249mV 3.1x` | ADC 通道/原始值/换算模板 | R04-004-V958 |

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明（R04-004-mcs51-toolchain-toolchain-adc）：适用 uCsim s51 仿真，主题「ADC 分压采样与量程换算（命令与测试）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-mcs51-toolchain-toolchain-005.md)
- [上一轮同类速查表 R03](./r03-mcs51-toolchain-toolchain-004.md)
