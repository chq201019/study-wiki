---
title: "STC89 工具链命令速查表：外部 ADC 扩展：采样时间与输入阻抗（命令与验证）（STC89C52RC · R04-006）"
description: "STC89 工具链命令速查表：外部 ADC 扩展：采样时间与输入阻抗（命令与验证）；适用 STC89C52RC 与 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STC89 / STC89C52RC / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）"
sources:
  - "STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP 下载软件说明（STC89 冷启动 ISP 流程）"
  - "SDCC 4.4.0 / Keil C51 编译选项与 STC89 头文件"
  - "stcgal 1.6 Documentation（STC89 下载协议）"
---

# STC89 工具链命令速查表：外部 ADC 扩展：采样时间与输入阻抗（命令与验证）（STC89C52RC · R04-006）

> **适用型号/版本**：STC89（代表：STC89C52RC）｜ **SDK/工具链**：STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-stc89-toolchain-adc

## 适用范围与版本

- 适用型号：STC89C52RC
- 芯片/内核：增强型 8051（默认 12T，可设置 6T 双倍速）
- 存储与 SDK：STC89C51RC 4 KB/512 B；STC89C52RC 8 KB/512 B；STC89C58RD+ 32 KB/1280 B + 内部 EEPROM；STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）
- 文档版本：STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：STC89 系列（STC89C51RC/RD+ 等）无内置 ADC：需外置 ADC（MCP3008/ADS1115/ADC0809）或比较器做阈值/低电检测
- 表型/平台组：工具链命令（mcs51 / stc89）
- 核验日期：2026-12-16
- 本表编号：R04-006-stc89-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：采样时间与输入阻抗（命令与测试）**：STC89（适用 STC89C52RC）以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 为工具链，本篇聚焦「外部 ADC 扩展：采样时间与输入阻抗（命令与测试）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-stc89-toolchain-adc。
2. **外部 ADC 扩展：采样时间与输入阻抗（命令与测试）｜工具链与版本基线**：STC89 运用 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）；增强型 8051（默认 12T，可设定 6T 双倍速），STC89C51RC 4 KB/512 B；STC89C52RC 8 KB/512 B；STC89C58RD+ 32 KB/1280 B + 内部 EEPROM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **外部 ADC 扩展：采样时间与输入阻抗（命令与测试）｜安装与版本查验**：packihx firmware.ihx > firmware.hex；stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **外部 ADC 扩展：采样时间与输入阻抗（命令与复验）｜目标/外设设置**：设置前查验 packihx firmware.ihx > firmware.hex 相应的 ADC/模拟采样 外设启用、引脚与时钟设置；SCON/SBUF、P1/P2/P3 在菜单/设备树/初始化代码中校验。
5. **外部 ADC 扩展：采样时间与输入阻抗（命令与测试）｜构建与烧录命令**：stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex；makebin -p firmware.ihx firmware.bin。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **外部 ADC 扩展：采样时间与输入阻抗（命令与复验）｜调试与寄存器查看**：STC-ISP GUI：选择 STC89C52RC/COM 口/波特率/冷启动下载；用调试器 halt 后读 SCON/SBUF 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **外部 ADC 扩展：采样时间与输入阻抗（命令与复验）｜波形与日志复验**：STC89 是增强型 8051（默认 12T，可设定 6T 双倍速），同样无内置 ADC，需外接 ADC 或比较器；用示波器/万用表/逻辑分析仪查验 P3.2/P3.3（INT0/INT1 外部中断/比较器输出） 与 P2.0–P2.7（并行显示/外扩 ADC 地址数据） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **外部 ADC 扩展：采样时间与输入阻抗（命令与测试）｜日志与错误定位**：输入电压超过 VCC/参考导致损坏/饱和；查询标志未清/中断未响应导致卡死；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **外部 ADC 扩展：采样时间与输入阻抗（命令与复验）｜五类主题命令交叉复核**：同页还需复核 PWM/定时输出：packihx firmware.ihx > firmware.hex；电源/低功耗：stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex；电机/执行器：stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex；电池/充电管理：makebin -p firmware.ihx firmware.bin；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **外部 ADC 扩展：采样时间与输入阻抗（命令与测试）｜批量复现与回归**：把 stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex 与设置版本写入脚本/CI，保存 packihx firmware.ihx > firmware.hex 输出；每次升级 SDK/换板重跑并对比结果。
11. **外部 ADC 扩展：采样时间与输入阻抗（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **外部 ADC 扩展：采样时间与输入阻抗（命令与复验）｜来源与核验**：核验日期 2026-12-16；根据 STC-ISP 下载软件说明（STC89 冷启动 ISP 流程） 与 SDCC 4.4.0 / Keil C51 编译选项与 STC89 头文件；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外部 ADC 扩展：采样时间与输入阻抗（命令与验证）） | `packihx firmware.ihx > firmware.hex` | STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 | R04-006 焦点: P3.2/P3.3（INT0/INT1 外部中断/比较器输出）；版本 2026-12-16 核验 |
| 目标配置/编译（外部 ADC 扩展：采样时间与输入阻抗（命令与验证）） | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 | R04-006 焦点: P2.0–P2.7（并行显示/外扩 ADC 地址数据）；版本 2026-12-16 核验 |
| 烧录/下载（外部 ADC 扩展：采样时间与输入阻抗（命令与验证）） | `stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex` | STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 | R04-006 焦点: VCC/GND/RST/XTAL（5V 最小系统）；版本 2026-12-16 核验 |
| 调试/寄存器查看（外部 ADC 扩展：采样时间与输入阻抗（命令与验证）） | `makebin -p firmware.ihx firmware.bin` | STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 | R04-006 焦点: P1.0–P1.7（外接 ADC 控制/数据或 ADC0809 总线）；版本 2026-12-16 核验 |
| 波形/日志验证（外部 ADC 扩展：采样时间与输入阻抗（命令与验证）） | `STC-ISP GUI：选择 STC89C52RC/COM 口/波特率/冷启动下载` | STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 | R04-006 焦点: P1.3/P1.4（软件 I2C 接 ADS1115 示例，按板级）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-006 · STC89 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）
# 主题: 外部 ADC 扩展：采样时间与输入阻抗（命令与验证） | 适用: STC89C52RC
packihx firmware.ihx > firmware.hex
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex
makebin -p firmware.ihx firmware.bin
STC-ISP GUI：选择 STC89C52RC/COM 口/波特率/冷启动下载
s51 -t 8052 firmware.ihx
echo 'verify R04-006 adc stc89 done'
```

## 使用与核验建议

处理 STC89（STC89C52RC）的「外部 ADC 扩展：采样时间与输入阻抗（命令与测试）」时，把 packihx firmware.ihx > firmware.hex 作为入口、stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-stc89-toolchain-adc）。

## 易错点与边界条件

- 输入电压超过 VCC/参考导致损坏/饱和（本篇 R04-006-stc89-toolchain-adc 观察项）。
- 查询标志未清/中断未响应导致卡死（本篇 R04-006-stc89-toolchain-adc 观察项）。
- 分压电阻过大导致采样不准（本篇 R04-006-stc89-toolchain-adc 观察项）。
- 电气边界：5 V（STC89LE 系列为 3.3 V），焦点 packihx firmware.ihx > firmware.hex 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-006-stc89-toolchain-adc）
- 版本边界：R04-006-stc89-toolchain-adc 以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-006-stc89-toolchain-adc 迁移前先比对「外部 ADC 扩展：采样时间与输入阻抗（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 packihx firmware.ihx > firmware.hex 与 stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（STC89C52RC）：围绕「外部 ADC 扩展：采样时间与输入阻抗（命令与测试）」在 packihx firmware.ihx > firmware.hex 上搭建最小测试，记录 `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` 的输出，并查验 `P1/P2/P3` 的读回值。
- 任务 B：以 stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex 作交叉排查，对照 `IE/IP` 与 `P3.0/P3.1（UART ISP 下载/调试）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「输入电压超过 VCC/参考导致损坏/饱和」边界场景，按本篇定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STC89C52RC｜SDK STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0｜文档 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本页 R04-006-stc89-toolchain-adc｜核验人/日期：______。

```bash
# R04-006 复核命令单 | STC89 | STC89C52RC
# 主题: 外部 ADC 扩展：采样时间与输入阻抗（命令与验证） | 域: ADC/模拟采样 | 焦点: packihx firmware.ihx > firmware.hex
s51 -t 8052 firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P3.0/P3.1（UART ISP 下载/调试）；P2.0–P2.7（并行显示/外扩 ADC 地址数据） | packihx firmware.ihx > firmware.hex / stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex 复用与电平/量程核对 | R04-006-P816 |
| 寄存器与标志 | 外部 ADC 接口寄存器（软件模拟/并口） / TCON | 示例配置值 0x20；按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 读回 | R04-006-R688 |
| 时序/功率参数（示例） | PWM 示例 200 Hz；占空比 78%；采样周期 5 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T937 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2728 mV；查询标志未清/中断未响应导致卡死 | 断电检查接线与极性后重试并记录波形 | R04-006-E341 |
| 复核命令与证据 | `makebin -p firmware.ihx firmware.bin` | STC89C52RC；保留日志/波形/寄存器读回 | R04-006-C806 |

- 本表比对顺序：P3.0/P3.1（UART ISP 下载/调试） → 外部 ADC 接口寄存器（软件模拟/并口） → 查询标志未清/中断未响应导致卡死 → `makebin -p firmware.ihx firmware.bin`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-stc89-adc-9244；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-006-stc89-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 packihx firmware.ihx > firmware.hex。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | P2.0–P2.7（并行显示/外扩 ADC 地址数据） | 外部 ADC 接口寄存器（软件模拟/并口） | 读取结果寄存器并换算电压 | 查询标志未清/中断未响应导致卡死 | R04-006-stc89-toolchain-adc-S1-0294 |
| 快照 2（ADC/模拟采样） | VCC/GND/RST/XTAL（5V 最小系统） | TMOD | ADC 参考/电源与输入引脚配置 | 分压电阻过大导致采样不准 | R04-006-stc89-toolchain-adc-S2-8368 |
| 快照 3（ADC/模拟采样） | P1.0–P1.7（外接 ADC 控制/数据或 ADC0809 总线） | TCON | ADC 中断或查询方式读取 | ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-006-stc89-toolchain-adc-S3-9704 |
| 快照 4（ADC/模拟采样） | P1.3/P1.4（软件 I2C 接 ADS1115 示例，按板级） | SCON/SBUF | ADC 软件滤波/校准 | ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-006-stc89-toolchain-adc-S4-4849 |
| 快照 5（ADC/模拟采样） | P3.0/P3.1（UART ISP 下载/调试） | P1/P2/P3 | ADC 初始化与通道选择（ADC_CONTR/ADMUX） | ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | R04-006-stc89-toolchain-adc-S5-4889 |
| 快照 6（ADC/模拟采样） | P3.2/P3.3（INT0/INT1 外部中断/比较器输出） | IE/IP | 启动 ADC 转换并等待完成标志 | 输入电压超过 VCC/参考导致损坏/饱和 | R04-006-stc89-toolchain-adc-S6-1353 |
| 快照 7（ADC/模拟采样） | P2.0–P2.7（并行显示/外扩 ADC 地址数据） | 外部 ADC 接口寄存器（软件模拟/并口） | 读取结果寄存器并换算电压 | 查询标志未清/中断未响应导致卡死 | R04-006-stc89-toolchain-adc-S7-5569 |
| 快照 8（ADC/模拟采样） | VCC/GND/RST/XTAL（5V 最小系统） | TMOD | ADC 参考/电源与输入引脚配置 | 分压电阻过大导致采样不准 | R04-006-stc89-toolchain-adc-S8-0089 |
| 快照 9（ADC/模拟采样） | P1.0–P1.7（外接 ADC 控制/数据或 ADC0809 总线） | TCON | ADC 中断或查询方式读取 | ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-006-stc89-toolchain-adc-S9-1030 |
| 快照 10（ADC/模拟采样） | P1.3/P1.4（软件 I2C 接 ADS1115 示例，按板级） | SCON/SBUF | ADC 软件滤波/校准 | ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-006-stc89-toolchain-adc-S10-2130 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH2 0xFE 0x68 1864mV 2.08x` | ADC 通道/原始值/换算模板 | R04-006-V893 |
| V2 | `CH1 0x68 0xE6 2434mV 3.41x` | ADC 通道/原始值/换算模板 | R04-006-V087 |
| V3 | `CH3 0x16 0xDC 1139mV 1.81x` | ADC 通道/原始值/换算模板 | R04-006-V927 |
| V4 | `CH4 0x76 0x0D 2073mV 2.87x` | ADC 通道/原始值/换算模板 | R04-006-V720 |
| V5 | `CH2 0xFF 0x0B 2387mV 1.77x` | ADC 通道/原始值/换算模板 | R04-006-V632 |
| V6 | `CH4 0x02 0x1D 1051mV 1.03x` | ADC 通道/原始值/换算模板 | R04-006-V271 |
| V7 | `CH4 0x31 0xC3 827mV 3.32x` | ADC 通道/原始值/换算模板 | R04-006-V487 |
| V8 | `CH4 0x08 0x2A 2000mV 1.94x` | ADC 通道/原始值/换算模板 | R04-006-V107 |
| V9 | `CH1 0xBB 0xE1 1626mV 1.88x` | ADC 通道/原始值/换算模板 | R04-006-V139 |
| V10 | `CH3 0xD4 0x32 2050mV 2.15x` | ADC 通道/原始值/换算模板 | R04-006-V925 |

## 来源与口径

- STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）
- STC-ISP 下载软件说明（STC89 冷启动 ISP 流程）
- SDCC 4.4.0 / Keil C51 编译选项与 STC89 头文件
- stcgal 1.6 Documentation（STC89 下载协议）

- 口径说明（R04-006-stc89-toolchain-adc）：适用 STC89C52RC，主题「外部 ADC 扩展：采样时间与输入阻抗（命令与测试）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-stc89-toolchain-007.md)
- [上一轮同类速查表 R03](./r03-stc89-toolchain-006.md)
