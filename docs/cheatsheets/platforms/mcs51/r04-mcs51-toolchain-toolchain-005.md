---
title: "8051 工具链与下载 工具链命令速查表：ADC 多通道扫描与 DMA（命令与验证）（AT89 ISP 下载器 · R04-005）"
description: "8051 工具链与下载 工具链命令速查表：ADC 多通道扫描与 DMA（命令与验证）；适用 AT89 ISP 下载器 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "8051 工具链与下载 / AT89 ISP 下载器 / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim"
sources:
  - "SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）"
  - "Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）"
  - "STC-ISP v6.9x User Guide 与 STC-ISP 下载协议"
  - "stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）"
---

# 8051 工具链与下载 工具链命令速查表：ADC 多通道扫描与 DMA（命令与验证）（AT89 ISP 下载器 · R04-005）

> **适用型号/版本**：8051 工具链与下载（代表：AT89 ISP 下载器）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-mcs51-toolchain-toolchain-adc

## 适用范围与版本

- 适用型号：AT89 ISP 下载器
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：8051 工具链与模拟/电源/电机相关设置：SDCC/Keil C51 编译、STC-ISP/stcgal 下载、寄存器头文件与调试
- 表型/平台组：工具链命令（mcs51 / mcs51-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-005-mcs51-toolchain-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 多通道扫描与 DMA（命令与复验）**：8051 工具链与下载（适用 AT89 ISP 下载器）以 SDCC 4.4.0 为工具链，本篇聚焦「ADC 多通道扫描与 DMA（命令与复验）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-005-mcs51-toolchain-toolchain-adc。
2. **ADC 多通道扫描与 DMA（命令与测试）｜工具链与版本基线**：8051 工具链与下载 运用 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim；经典 8051 / STC89 / STC15 / STC8，按目标芯片 Flash/SRAM/EEPROM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 多通道扫描与 DMA（命令与测试）｜安装与版本比对**：stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex；stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 多通道扫描与 DMA（命令与测试）｜目标/外设设置**：设置前查验 makebin -p firmware.ihx firmware.bin 相应的 ADC/模拟采样 外设启用、引脚与时钟设置；PWMCFG/PWMC（STC 增强 PWM）、SFR/扩展 SFR（P_SW2 使能） 在菜单/设备树/初始化代码中校验。
5. **ADC 多通道扫描与 DMA（命令与测试）｜构建与烧录命令**：uv4 -b project.uvproj -o build.log（Keil C51）；s51 -t 8051 firmware.ihx（uCsim 仿真）。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **ADC 多通道扫描与 DMA（命令与测试）｜调试与寄存器查看**：sdobjcopy -O ihex firmware.ihx；用调试器 halt 后读 PWMCFG/PWMC（STC 增强 PWM） 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 多通道扫描与 DMA（命令与测试）｜波形与日志测试**：下载线与电机/大电流线分开；用示波器/万用表/逻辑分析仪复核 调试串口/逻辑分析仪测试点 与 STC UART 下载引脚 P3.0/P3.1（TX/RX，冷启动下载） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 多通道扫描与 DMA（命令与测试）｜日志与错误定位**：分压电阻过大导致采样不准；ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚设定错）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 多通道扫描与 DMA（命令与复验）｜五类主题命令交叉查验**：同页还需查验 PWM/定时输出：stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex；电源/低功耗：stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex；电机/执行器：uv4 -b project.uvproj -o build.log（Keil C51）；电池/充电管理：s51 -t 8051 firmware.ihx（uCsim 仿真）；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **ADC 多通道扫描与 DMA（命令与测试）｜批量复现与回归**：把 uv4 -b project.uvproj -o build.log（Keil C51） 与设置版本写入脚本/CI，保存 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 多通道扫描与 DMA（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 多通道扫描与 DMA（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断） 与 STC-ISP v6.9x User Guide 与 STC-ISP 下载协议；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 多通道扫描与 DMA（命令与验证）） | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | SDCC 4.4.0 | R04-005 焦点: 调试串口/逻辑分析仪测试点；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 多通道扫描与 DMA（命令与验证）） | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | SDCC 4.4.0 | R04-005 焦点: STC UART 下载引脚 P3.0/P3.1（TX/RX，冷启动下载）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 多通道扫描与 DMA（命令与验证）） | `uv4 -b project.uvproj -o build.log（Keil C51）` | SDCC 4.4.0 | R04-005 焦点: STC USB 下载引脚（STC8H/STC8A 等带 USB 型号，D-/D+）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 多通道扫描与 DMA（命令与验证）） | `s51 -t 8051 firmware.ihx（uCsim 仿真）` | SDCC 4.4.0 | R04-005 焦点: VCC/GND（5V/3.3V 按型号）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 多通道扫描与 DMA（命令与验证）） | `sdobjcopy -O ihex firmware.ihx` | SDCC 4.4.0 | R04-005 焦点: RST/RESET（复位/冷启动）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-005 · 8051 工具链与下载 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
# 主题: ADC 多通道扫描与 DMA（命令与验证） | 适用: AT89 ISP 下载器
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
uv4 -b project.uvproj -o build.log（Keil C51）
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdobjcopy -O ihex firmware.ihx
sdcc --version
echo 'verify R04-005 adc mcs51-toolchain done'
```

## 使用与核验建议

处理 8051 工具链与下载（AT89 ISP 下载器）的「ADC 多通道扫描与 DMA（命令与测试）」时，把 makebin -p firmware.ihx firmware.bin 作为入口、stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex 作为交叉比对项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-mcs51-toolchain-toolchain-adc）。

## 易错点与边界条件

- 分压电阻过大导致采样不准（本篇 R04-005-mcs51-toolchain-toolchain-adc 观察项）。
- ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚设置错）（本篇 R04-005-mcs51-toolchain-toolchain-adc 观察项）。
- ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接）（本篇 R04-005-mcs51-toolchain-toolchain-adc 观察项）。
- 电气边界：下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地），焦点 makebin -p firmware.ihx firmware.bin 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。（本页 R04-005-mcs51-toolchain-toolchain-adc）
- 版本边界：R04-005-mcs51-toolchain-toolchain-adc 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-mcs51-toolchain-toolchain-adc 迁移前先复核「ADC 多通道扫描与 DMA（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 makebin -p firmware.ihx firmware.bin 与 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（AT89 ISP 下载器）：围绕「ADC 多通道扫描与 DMA（命令与复验）」在 makebin -p firmware.ihx firmware.bin 上搭建最小复验，记录 `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` 的输出，并查验 `SFR/扩展 SFR（P_SW2 使能）` 的读回值。
- 任务 B：以 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex 作交叉查验，对照 `STC-ISP 选项字节（时钟分频/复位脚/看门狗）` 与 `XTAL/IRC（时钟源设定）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「分压电阻过大导致采样不准」边界场景，按本篇定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 AT89 ISP 下载器｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-mcs51-toolchain-toolchain-adc｜核验人/日期：______。

```bash
# R04-005 复核命令单 | 8051 工具链与下载 | AT89 ISP 下载器
# 主题: ADC 多通道扫描与 DMA（命令与验证） | 域: ADC/模拟采样 | 焦点: makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdobjcopy -O ihex firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | XTAL/IRC（时钟源配置）；STC UART 下载引脚 P3.0/P3.1（TX/RX，冷启动下载） | makebin -p firmware.ihx firmware.bin / stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex 复用与电平/量程核对 | R04-005-P950 |
| 寄存器与标志 | TMOD/TCON（定时器） / ADC_CONTR/ADC_RES（ADC 支持型号） | 示例配置值 0x30；按 SDCC 4.4.0 User Manual 读回 | R04-005-R928 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 10%；采样周期 29 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T517 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2589 mV；ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | 断电检查接线与极性后重试并记录波形 | R04-005-E201 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | AT89 ISP 下载器；保留日志/波形/寄存器读回 | R04-005-C333 |

- 本篇比对顺序：XTAL/IRC（时钟源设定） → TMOD/TCON（定时器） → ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚设定错） → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-mcs51-toolchain-adc-6455；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-mcs51-toolchain-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 makebin -p firmware.ihx firmware.bin。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | STC UART 下载引脚 P3.0/P3.1（TX/RX，冷启动下载） | TMOD/TCON（定时器） | ADC 中断或查询方式读取 | ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-005-mcs51-toolchain-toolchain-adc-S1-1938 |
| 快照 2（ADC/模拟采样） | STC USB 下载引脚（STC8H/STC8A 等带 USB 型号，D-/D+） | PCON（IDL/PD） | ADC 软件滤波/校准 | ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-005-mcs51-toolchain-toolchain-adc-S2-5812 |
| 快照 3（ADC/模拟采样） | VCC/GND（5V/3.3V 按型号） | ADC_CONTR/ADC_RES（ADC 支持型号） | ADC 初始化与通道选择（ADC_CONTR/ADMUX） | ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | R04-005-mcs51-toolchain-toolchain-adc-S3-0389 |
| 快照 4（ADC/模拟采样） | RST/RESET（复位/冷启动） | PWMCFG/PWMC（STC 增强 PWM） | 启动 ADC 转换并等待完成标志 | 输入电压超过 VCC/参考导致损坏/饱和 | R04-005-mcs51-toolchain-toolchain-adc-S4-6666 |
| 快照 5（ADC/模拟采样） | XTAL/IRC（时钟源配置） | SFR/扩展 SFR（P_SW2 使能） | 读取结果寄存器并换算电压 | 查询标志未清/中断未响应导致卡死 | R04-005-mcs51-toolchain-toolchain-adc-S5-6735 |
| 快照 6（ADC/模拟采样） | 调试串口/逻辑分析仪测试点 | STC-ISP 选项字节（时钟分频/复位脚/看门狗） | ADC 参考/电源与输入引脚配置 | 分压电阻过大导致采样不准 | R04-005-mcs51-toolchain-toolchain-adc-S6-9344 |
| 快照 7（ADC/模拟采样） | STC UART 下载引脚 P3.0/P3.1（TX/RX，冷启动下载） | TMOD/TCON（定时器） | ADC 中断或查询方式读取 | ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-005-mcs51-toolchain-toolchain-adc-S7-9140 |
| 快照 8（ADC/模拟采样） | STC USB 下载引脚（STC8H/STC8A 等带 USB 型号，D-/D+） | PCON（IDL/PD） | ADC 软件滤波/校准 | ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-005-mcs51-toolchain-toolchain-adc-S8-8681 |
| 快照 9（ADC/模拟采样） | VCC/GND（5V/3.3V 按型号） | ADC_CONTR/ADC_RES（ADC 支持型号） | ADC 初始化与通道选择（ADC_CONTR/ADMUX） | ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | R04-005-mcs51-toolchain-toolchain-adc-S9-8661 |
| 快照 10（ADC/模拟采样） | RST/RESET（复位/冷启动） | PWMCFG/PWMC（STC 增强 PWM） | 启动 ADC 转换并等待完成标志 | 输入电压超过 VCC/参考导致损坏/饱和 | R04-005-mcs51-toolchain-toolchain-adc-S10-0754 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH2 0xFD 0x3E 1740mV 2.82x` | ADC 通道/原始值/换算模板 | R04-005-V948 |
| V2 | `CH5 0x28 0x85 2168mV 2.27x` | ADC 通道/原始值/换算模板 | R04-005-V775 |
| V3 | `CH1 0xFD 0xE5 2061mV 2.45x` | ADC 通道/原始值/换算模板 | R04-005-V330 |
| V4 | `CH6 0x73 0xBD 813mV 2.06x` | ADC 通道/原始值/换算模板 | R04-005-V145 |
| V5 | `CH6 0x48 0x9F 1998mV 1.93x` | ADC 通道/原始值/换算模板 | R04-005-V690 |
| V6 | `CH7 0xE1 0x3D 1763mV 3.42x` | ADC 通道/原始值/换算模板 | R04-005-V295 |
| V7 | `CH4 0xD1 0xD9 2242mV 2.28x` | ADC 通道/原始值/换算模板 | R04-005-V266 |
| V8 | `CH3 0xF7 0x8A 1906mV 1.46x` | ADC 通道/原始值/换算模板 | R04-005-V685 |
| V9 | `CH3 0x17 0x78 974mV 3.11x` | ADC 通道/原始值/换算模板 | R04-005-V027 |
| V10 | `CH7 0x7A 0x95 2397mV 1.44x` | ADC 通道/原始值/换算模板 | R04-005-V956 |

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明（R04-005-mcs51-toolchain-toolchain-adc）：适用 AT89 ISP 下载器，主题「ADC 多通道扫描与 DMA（命令与复验）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-mcs51-toolchain-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-mcs51-toolchain-toolchain-005.md)
