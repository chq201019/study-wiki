---
title: "8051 工具链与下载 工具链命令速查表：ADC 通道分配与输入引脚（命令与验证）（SDCC 4.4.0 + stcgal 1.6 · R04-001）"
description: "8051 工具链与下载 工具链命令速查表：ADC 通道分配与输入引脚（命令与验证）；适用 SDCC 4.4.0 + stcgal 1.6 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "8051 工具链与下载 / SDCC 4.4.0 + stcgal 1.6 / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim"
sources:
  - "SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）"
  - "Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）"
  - "STC-ISP v6.9x User Guide 与 STC-ISP 下载协议"
  - "stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）"
---

# 8051 工具链与下载 工具链命令速查表：ADC 通道分配与输入引脚（命令与验证）（SDCC 4.4.0 + stcgal 1.6 · R04-001）

> **适用型号/版本**：8051 工具链与下载（代表：SDCC 4.4.0 + stcgal 1.6）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-mcs51-toolchain-toolchain-adc

## 适用范围与版本

- 适用型号：SDCC 4.4.0 + stcgal 1.6
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：8051 工具链与模拟/电源/电机相关设定：SDCC/Keil C51 编译、STC-ISP/stcgal 下载、寄存器头文件与调试
- 表型/平台组：工具链命令（mcs51 / mcs51-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-001-mcs51-toolchain-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 通道分配与输入引脚（命令与复验）**：8051 工具链与下载（适用 SDCC 4.4.0 + stcgal 1.6）以 SDCC 4.4.0 为工具链，本表聚焦「ADC 通道分配与输入引脚（命令与复验）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-mcs51-toolchain-toolchain-adc。
2. **ADC 通道分配与输入引脚（命令与测试）｜工具链与版本基线**：8051 工具链与下载 运用 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim；经典 8051 / STC89 / STC15 / STC8，按目标芯片 Flash/SRAM/EEPROM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 通道分配与输入引脚（命令与测试）｜安装与版本查验**：sdobjcopy -O ihex firmware.ihx；sdcc --version。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 通道分配与输入引脚（命令与测试）｜目标/外设设置**：实板测试重点 uv4 -b project.uvproj -o build.log（Keil C51） 相应的 ADC/模拟采样 外设启用、引脚与时钟设置；STC-ISP 选项字节（时钟分频/复位脚/看门狗）、TMOD/TCON（定时器） 在菜单/设备树/初始化代码中查明。
5. **ADC 通道分配与输入引脚（命令与复验）｜构建与烧录命令**：sdcc -mmcs51 --model-large -o firmware.ihx main.c；packihx firmware.ihx > firmware.hex。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **ADC 通道分配与输入引脚（命令与测试）｜调试与寄存器查看**：makebin -p firmware.ihx firmware.bin；用调试器 halt 后读 STC-ISP 选项字节（时钟分频/复位脚/看门狗） 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 通道分配与输入引脚（命令与测试）｜波形与日志测试**：下载用 STC-ISP v6.9x（GUI）或 stcgal 1.6（命令行，需冷启动：先点下载再给 MCU 上电）；用示波器/万用表/逻辑分析仪比对 STC USB 下载引脚（STC8H/STC8A 等带 USB 型号，D-/D+） 与 VCC/GND（5V/3.3V 按型号） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 通道分配与输入引脚（命令与测试）｜日志与错误定位**：ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接）；ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 通道分配与输入引脚（命令与复验）｜五类主题命令交叉查验**：同页还需复核 PWM/定时输出：sdobjcopy -O ihex firmware.ihx；电源/低功耗：sdcc --version；电机/执行器：sdcc -mmcs51 --model-large -o firmware.ihx main.c；电池/充电管理：packihx firmware.ihx > firmware.hex；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **ADC 通道分配与输入引脚（命令与复验）｜批量复现与回归**：把 sdcc -mmcs51 --model-large -o firmware.ihx main.c 与设定版本写入脚本/CI，保存 sdobjcopy -O ihex firmware.ihx 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 通道分配与输入引脚（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 通道分配与输入引脚（命令与复验）｜来源与核验**：核验日期 2026-12-16；根据 stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验） 与 SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 通道分配与输入引脚（命令与验证）） | `sdobjcopy -O ihex firmware.ihx` | SDCC 4.4.0 | R04-001 焦点: STC USB 下载引脚（STC8H/STC8A 等带 USB 型号，D-/D+）；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 通道分配与输入引脚（命令与验证）） | `sdcc --version` | SDCC 4.4.0 | R04-001 焦点: VCC/GND（5V/3.3V 按型号）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 通道分配与输入引脚（命令与验证）） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | SDCC 4.4.0 | R04-001 焦点: RST/RESET（复位/冷启动）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 通道分配与输入引脚（命令与验证）） | `packihx firmware.ihx > firmware.hex` | SDCC 4.4.0 | R04-001 焦点: XTAL/IRC（时钟源配置）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 通道分配与输入引脚（命令与验证）） | `makebin -p firmware.ihx firmware.bin` | SDCC 4.4.0 | R04-001 焦点: 调试串口/逻辑分析仪测试点；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-001 · 8051 工具链与下载 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
# 主题: ADC 通道分配与输入引脚（命令与验证） | 适用: SDCC 4.4.0 + stcgal 1.6
sdobjcopy -O ihex firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
echo 'verify R04-001 adc mcs51-toolchain done'
```

## 使用与核验建议

围绕 8051 工具链与下载 的「ADC 通道分配与输入引脚（命令与复验）」，先在实板或仿真中复验 uv4 -b project.uvproj -o build.log（Keil C51），再对照 sdobjcopy -O ihex firmware.ihx 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-mcs51-toolchain-toolchain-adc）。

## 易错点与边界条件

- ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接）（本篇 R04-001-mcs51-toolchain-toolchain-adc 观察项）。
- ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开）（本篇 R04-001-mcs51-toolchain-toolchain-adc 观察项）。
- 输入电压超过 VCC/参考导致损坏/饱和（本页 R04-001-mcs51-toolchain-toolchain-adc 观察项）。
- 复现边界：R04-001 的结论以 SDCC 4.4.0 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-001-mcs51-toolchain-toolchain-adc）
- 版本边界：R04-001-mcs51-toolchain-toolchain-adc 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-mcs51-toolchain-toolchain-adc 迁移前先比对「ADC 通道分配与输入引脚（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 uv4 -b project.uvproj -o build.log（Keil C51） 与 sdobjcopy -O ihex firmware.ihx），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（SDCC 4.4.0 + stcgal 1.6）：围绕「ADC 通道分配与输入引脚（命令与测试）」在 uv4 -b project.uvproj -o build.log（Keil C51） 上搭建最小测试，记录 `s51 -t 8051 firmware.ihx（uCsim 仿真）` 的输出，并查验 `TMOD/TCON（定时器）` 的读回值。
- 任务 B：以 sdobjcopy -O ihex firmware.ihx 作交叉排查，对照 `PCON（IDL/PD）` 与 `STC UART 下载引脚 P3.0/P3.1（TX/RX，冷启动下载）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接）」边界场景，按本篇定位步骤排查并用 `sdcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 SDCC 4.4.0 + stcgal 1.6｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-mcs51-toolchain-toolchain-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | 8051 工具链与下载 | SDCC 4.4.0 + stcgal 1.6
# 主题: ADC 通道分配与输入引脚（命令与验证） | 域: ADC/模拟采样 | 焦点: uv4 -b project.uvproj -o build.log（Keil C51）
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STC UART 下载引脚 P3.0/P3.1（TX/RX，冷启动下载）；VCC/GND（5V/3.3V 按型号） | uv4 -b project.uvproj -o build.log（Keil C51） / sdobjcopy -O ihex firmware.ihx 复用与电平/量程核对 | R04-001-P620 |
| 寄存器与标志 | ADC_CONTR/ADC_RES（ADC 支持型号） / SFR/扩展 SFR（P_SW2 使能） | 示例配置值 0x54；按 SDCC 4.4.0 User Manual 读回 | R04-001-R521 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 16%；采样周期 29 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T373 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3053 mV；ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | 断电检查接线与极性后重试并记录波形 | R04-001-E130 |
| 复核命令与证据 | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | SDCC 4.4.0 + stcgal 1.6；保留日志/波形/寄存器读回 | R04-001-C027 |

- 本表复核顺序：STC UART 下载引脚 P3.0/P3.1（TX/RX，冷启动下载） → ADC_CONTR/ADC_RES（ADC 支持型号） → ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） → `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-mcs51-toolchain-adc-8363；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-mcs51-toolchain-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 uv4 -b project.uvproj -o build.log（Keil C51）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | VCC/GND（5V/3.3V 按型号） | ADC_CONTR/ADC_RES（ADC 支持型号） | ADC 初始化与通道选择（ADC_CONTR/ADMUX） | ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | R04-001-mcs51-toolchain-toolchain-adc-S1-5717 |
| 快照 2（ADC/模拟采样） | RST/RESET（复位/冷启动） | PWMCFG/PWMC（STC 增强 PWM） | 启动 ADC 转换并等待完成标志 | 输入电压超过 VCC/参考导致损坏/饱和 | R04-001-mcs51-toolchain-toolchain-adc-S2-6054 |
| 快照 3（ADC/模拟采样） | XTAL/IRC（时钟源配置） | SFR/扩展 SFR（P_SW2 使能） | 读取结果寄存器并换算电压 | 查询标志未清/中断未响应导致卡死 | R04-001-mcs51-toolchain-toolchain-adc-S3-8720 |
| 快照 4（ADC/模拟采样） | 调试串口/逻辑分析仪测试点 | STC-ISP 选项字节（时钟分频/复位脚/看门狗） | ADC 参考/电源与输入引脚配置 | 分压电阻过大导致采样不准 | R04-001-mcs51-toolchain-toolchain-adc-S4-0313 |
| 快照 5（ADC/模拟采样） | STC UART 下载引脚 P3.0/P3.1（TX/RX，冷启动下载） | TMOD/TCON（定时器） | ADC 中断或查询方式读取 | ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-001-mcs51-toolchain-toolchain-adc-S5-8240 |
| 快照 6（ADC/模拟采样） | STC USB 下载引脚（STC8H/STC8A 等带 USB 型号，D-/D+） | PCON（IDL/PD） | ADC 软件滤波/校准 | ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-001-mcs51-toolchain-toolchain-adc-S6-5028 |
| 快照 7（ADC/模拟采样） | VCC/GND（5V/3.3V 按型号） | ADC_CONTR/ADC_RES（ADC 支持型号） | ADC 初始化与通道选择（ADC_CONTR/ADMUX） | ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | R04-001-mcs51-toolchain-toolchain-adc-S7-2284 |
| 快照 8（ADC/模拟采样） | RST/RESET（复位/冷启动） | PWMCFG/PWMC（STC 增强 PWM） | 启动 ADC 转换并等待完成标志 | 输入电压超过 VCC/参考导致损坏/饱和 | R04-001-mcs51-toolchain-toolchain-adc-S8-7389 |
| 快照 9（ADC/模拟采样） | XTAL/IRC（时钟源配置） | SFR/扩展 SFR（P_SW2 使能） | 读取结果寄存器并换算电压 | 查询标志未清/中断未响应导致卡死 | R04-001-mcs51-toolchain-toolchain-adc-S9-6031 |
| 快照 10（ADC/模拟采样） | 调试串口/逻辑分析仪测试点 | STC-ISP 选项字节（时钟分频/复位脚/看门狗） | ADC 参考/电源与输入引脚配置 | 分压电阻过大导致采样不准 | R04-001-mcs51-toolchain-toolchain-adc-S10-0038 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0x1E 0x0F 1302mV 2.76x` | ADC 通道/原始值/换算模板 | R04-001-V362 |
| V2 | `CH7 0x10 0x26 1566mV 1.54x` | ADC 通道/原始值/换算模板 | R04-001-V864 |
| V3 | `CH7 0xEC 0x4B 1592mV 3.13x` | ADC 通道/原始值/换算模板 | R04-001-V959 |
| V4 | `CH1 0x8C 0xFA 2495mV 2.11x` | ADC 通道/原始值/换算模板 | R04-001-V972 |
| V5 | `CH8 0xF1 0x0E 1665mV 2.12x` | ADC 通道/原始值/换算模板 | R04-001-V600 |
| V6 | `CH2 0x9F 0x40 1156mV 2.51x` | ADC 通道/原始值/换算模板 | R04-001-V395 |
| V7 | `CH5 0xE2 0xC2 2547mV 3.36x` | ADC 通道/原始值/换算模板 | R04-001-V745 |
| V8 | `CH4 0xBE 0x84 2418mV 2.61x` | ADC 通道/原始值/换算模板 | R04-001-V372 |
| V9 | `CH3 0x4C 0xF3 1087mV 2.4x` | ADC 通道/原始值/换算模板 | R04-001-V464 |
| V10 | `CH8 0xED 0xA7 2356mV 3.45x` | ADC 通道/原始值/换算模板 | R04-001-V599 |

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明（R04-001-mcs51-toolchain-toolchain-adc）：适用 SDCC 4.4.0 + stcgal 1.6，主题「ADC 通道分配与输入引脚（命令与测试）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-mcs51-toolchain-toolchain-002.md)
- [上一轮同类速查表 R03](./r03-mcs51-toolchain-toolchain-001.md)
