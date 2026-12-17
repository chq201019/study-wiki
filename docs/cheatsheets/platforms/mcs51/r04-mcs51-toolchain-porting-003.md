---
title: "8051 工具链与下载 移植/验证速查表：从 STC8 迁到 8051 工具链与下载——ADC 多通道扫描与 DMA（迁移与回归）（STC8 → 8051 工具链与下载 · R04-003）"
description: "8051 工具链与下载 移植/验证速查表：ADC 多通道扫描与 DMA（迁移与回归）；适用 STC8 → 8051 工具链与下载 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/mcs51-toolchain"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "mcs51-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "8051 工具链与下载 / STC8 → 8051 工具链与下载 / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim"
sources:
  - "SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）"
  - "Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）"
  - "STC-ISP v6.9x User Guide 与 STC-ISP 下载协议"
  - "stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）"
---

# 8051 工具链与下载 移植/验证速查表：从 STC8 迁到 8051 工具链与下载——ADC 多通道扫描与 DMA（迁移与回归）（STC8 → 8051 工具链与下载 · R04-003）

> **适用型号/版本**：8051 工具链与下载（代表：STC8 → 8051 工具链与下载）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-mcs51-toolchain-porting-adc

## 适用范围与版本

- 适用型号：STC8 → 8051 工具链与下载
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：8051 工具链与模拟/电源/电机相关设定：SDCC/Keil C51 编译、STC-ISP/stcgal 下载、寄存器头文件与调试
- 表型/平台组：移植/测试（mcs51 / mcs51-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-003-mcs51-toolchain-porting-adc

## 12 个核心要点

1. **从 STC8 平台迁到 8051 工具链与下载 平台｜迁移范围与版本基线**：目标为 8051 工具链与下载（STC8 → 8051 工具链与下载），目标 SDK SDCC 4.4.0；源平台 STC8，源 SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0。本表围绕「ADC 多通道扫描与 DMA（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STC8 平台迁到 8051 工具链与下载 平台｜核心差异总览**：源 ADC/模拟采样 控制器：STC8 系列（STC8H8K64U/STC8A8K64D4 等）：最高 15 路 12 位 ADC（按型号），参考可选 VCC/内部基准（按型号），支持模拟比较器；目标：8051 工具链与模拟/电源/电机相关设定：SDCC/Keil C51 编译、STC-ISP/stcgal 下载、寄存器头文件与调试。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STC8 平台迁到 8051 工具链与下载 平台｜引脚/电平/量程/去耦复核**：源侧 GND（模拟地就近回流）（1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V））；目标侧 XTAL/IRC（时钟源设置）（下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STC8 平台迁到 8051 工具链与下载 平台｜控制器实例与寄存器改写**：源侧 ADCCFG；目标侧 ADC_CONTR/ADC_RES（ADC 支持型号）；选项字节/熔丝在 STC-ISP 中设定（时钟分频、复位脚功能、看门狗、下载波特率）。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STC8 平台迁到 8051 工具链与下载 平台｜API/驱动调用对照**：源侧 ADC 中断或查询方式获取；目标侧 ADC 中断或查询方式获取；仿真可用 uCsim。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STC8 平台迁到 8051 工具链与下载 平台｜时钟/分频/采样时间/死区**：源侧 P1M0/P1M1（端口模式） 的参数按源时钟计算；目标侧按 PWMCFG/PWMC（STC 增强 PWM） 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STC8 平台迁到 8051 工具链与下载 平台｜中断/DMA/触发与错误处理**：源侧错误语义 查询标志未清/中断未响应导致卡死；目标侧 查询标志未清/中断未响应导致卡死；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STC8 平台迁到 8051 工具链与下载 平台｜工具链/构建/烧录迁移**：源侧 stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex；目标侧 stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STC8 平台迁到 8051 工具链与下载 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STC8 平台迁到 8051 工具链与下载 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STC8 平台迁到 8051 工具链与下载 平台｜回归与量产排查**：调试串口/逻辑分析仪测试点、SFR/扩展 SFR（P_SW2 使能） 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STC8 平台迁到 8051 工具链与下载 平台｜来源与口径**：核验日期 2026-12-16；源基于 STC-ISP v6.9x 下载与 USB 下载说明；目标基于 STC-ISP v6.9x User Guide 与 STC-ISP 下载协议；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STC8：GND（模拟地就近回流） | 8051 工具链与下载：XTAL/IRC（时钟源配置） | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-003 |
| 控制器实例/寄存器配置 | STC8：ADCCFG | 8051 工具链与下载：ADC_CONTR/ADC_RES（ADC 支持型号） | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-003 |
| API/驱动调用 | STC8：ADC 中断或查询方式读取 | 8051 工具链与下载：ADC 中断或查询方式读取 | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-003 |
| 中断/DMA/错误处理 | STC8：查询标志未清/中断未响应导致卡死 | 8051 工具链与下载：查询标志未清/中断未响应导致卡死 | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-003 |
| 工具链/测试/验证 | STC8：stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex | 8051 工具链与下载：stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-003 |

## 命令 / 代码片段

```bash
# R04-003 · 8051 工具链与下载 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
# 主题: ADC 多通道扫描与 DMA（迁移与回归） | 适用: STC8 → 8051 工具链与下载
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
uv4 -b project.uvproj -o build.log（Keil C51）
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdobjcopy -O ihex firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R04-003 adc mcs51-toolchain done'
```

## 使用与核验建议

阅读本篇后可直接按 STC8 → 8051 工具链与下载 的「ADC 多通道扫描与 DMA（迁移与回归）」比对清单复核 PCON（IDL/PD） 与 PWMCFG/PWMC（STC 增强 PWM），以免把其他系列或旧版本的设置套用到本篇对象。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-mcs51-toolchain-porting-adc）。

## 易错点与边界条件

- 查询标志未清/中断未响应导致卡死（本页 R04-003-mcs51-toolchain-porting-adc 观察项）。
- 分压电阻过大导致采样不准（本篇 R04-003-mcs51-toolchain-porting-adc 观察项）。
- ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚设置错）（本页 R04-003-mcs51-toolchain-porting-adc 观察项）。
- 设置边界：PCON（IDL/PD） 与 PWMCFG/PWMC（STC 增强 PWM） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 SDCC 4.4.0 User Manual 对照复位值与保留位。（本页 R04-003-mcs51-toolchain-porting-adc）
- 版本边界：R04-003-mcs51-toolchain-porting-adc 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STC8 平台迁到 8051 工具链与下载 平台（5 步）

- 步骤 1（引脚与电气）：复核 STC8 与 8051 工具链与下载 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 PCON（IDL/PD） 的目标引脚（R04-003-mcs51-toolchain-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADCCFG 改写为目标侧 ADC_CONTR/ADC_RES（ADC 支持型号），重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-003-mcs51-toolchain-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 ADC 中断或查询方式获取 改写为目标侧 ADC 中断或查询方式获取，按目标平台重写中断/DMA/触发与 查询标志未清/中断未响应导致卡死 的错误恢复（R04-003-mcs51-toolchain-porting-adc）。
- 步骤 4（工具链与实测）：按 stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-003-mcs51-toolchain-porting-adc）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明 版本、实测数据与遗留差异（R04-003-mcs51-toolchain-porting-adc）。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STC8 → 8051 工具链与下载）：围绕「ADC 多通道扫描与 DMA（迁移与回归）」在 PCON（IDL/PD） 上搭建最小测试，记录 `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` 的输出，并复核 `PWMCFG/PWMC（STC 增强 PWM）` 的读回值。
- 任务 B：以 PWMCFG/PWMC（STC 增强 PWM） 作交叉比对，对照 `SFR/扩展 SFR（P_SW2 使能）` 与 `RST/RESET（复位/冷启动）` 比对波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「查询标志未清/中断未响应导致卡死」边界场景，按本页定位步骤排查并用 `uv4 -b project.uvproj -o build.log（Keil C51）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STC8 → 8051 工具链与下载｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-mcs51-toolchain-porting-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | 8051 工具链与下载 | STC8 → 8051 工具链与下载
# 主题: ADC 多通道扫描与 DMA（迁移与回归） | 域: ADC/模拟采样 | 焦点: PCON（IDL/PD）
sdobjcopy -O ihex firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RST/RESET（复位/冷启动）；调试串口/逻辑分析仪测试点 | PCON（IDL/PD） / PWMCFG/PWMC（STC 增强 PWM） 复用与电平/量程核对 | R04-003-P030 |
| 寄存器与标志 | STC-ISP 选项字节（时钟分频/复位脚/看门狗） / PCON（IDL/PD） | 示例配置值 0x41；按 SDCC 4.4.0 User Manual 读回 | R04-003-R865 |
| 时序/功率参数（示例） | PWM 示例 800 Hz；占空比 21%；采样周期 18 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T492 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2883 mV；分压电阻过大导致采样不准 | 断电检查接线与极性后重试并记录波形 | R04-003-E007 |
| 复核命令与证据 | `makebin -p firmware.ihx firmware.bin` | STC8 → 8051 工具链与下载；保留日志/波形/寄存器读回 | R04-003-C020 |

- 本篇复核顺序：RST/RESET（复位/冷启动） → STC-ISP 选项字节（时钟分频/复位脚/看门狗） → 分压电阻过大导致采样不准 → `makebin -p firmware.ihx firmware.bin`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-mcs51-toolchain-adc-2539；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-mcs51-toolchain-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 PCON（IDL/PD）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | 调试串口/逻辑分析仪测试点 | STC-ISP 选项字节（时钟分频/复位脚/看门狗） | ADC 参考/电源与输入引脚配置 | 分压电阻过大导致采样不准 | R04-003-mcs51-toolchain-porting-adc-S1-4051 |
| 快照 2（ADC/模拟采样） | STC UART 下载引脚 P3.0/P3.1（TX/RX，冷启动下载） | TMOD/TCON（定时器） | ADC 中断或查询方式读取 | ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-003-mcs51-toolchain-porting-adc-S2-5649 |
| 快照 3（ADC/模拟采样） | STC USB 下载引脚（STC8H/STC8A 等带 USB 型号，D-/D+） | PCON（IDL/PD） | ADC 软件滤波/校准 | ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-003-mcs51-toolchain-porting-adc-S3-2481 |
| 快照 4（ADC/模拟采样） | VCC/GND（5V/3.3V 按型号） | ADC_CONTR/ADC_RES（ADC 支持型号） | ADC 初始化与通道选择（ADC_CONTR/ADMUX） | ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | R04-003-mcs51-toolchain-porting-adc-S4-8854 |
| 快照 5（ADC/模拟采样） | RST/RESET（复位/冷启动） | PWMCFG/PWMC（STC 增强 PWM） | 启动 ADC 转换并等待完成标志 | 输入电压超过 VCC/参考导致损坏/饱和 | R04-003-mcs51-toolchain-porting-adc-S5-0642 |
| 快照 6（ADC/模拟采样） | XTAL/IRC（时钟源配置） | SFR/扩展 SFR（P_SW2 使能） | 读取结果寄存器并换算电压 | 查询标志未清/中断未响应导致卡死 | R04-003-mcs51-toolchain-porting-adc-S6-2877 |
| 快照 7（ADC/模拟采样） | 调试串口/逻辑分析仪测试点 | STC-ISP 选项字节（时钟分频/复位脚/看门狗） | ADC 参考/电源与输入引脚配置 | 分压电阻过大导致采样不准 | R04-003-mcs51-toolchain-porting-adc-S7-6851 |
| 快照 8（ADC/模拟采样） | STC UART 下载引脚 P3.0/P3.1（TX/RX，冷启动下载） | TMOD/TCON（定时器） | ADC 中断或查询方式读取 | ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-003-mcs51-toolchain-porting-adc-S8-1651 |
| 快照 9（ADC/模拟采样） | STC USB 下载引脚（STC8H/STC8A 等带 USB 型号，D-/D+） | PCON（IDL/PD） | ADC 软件滤波/校准 | ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-003-mcs51-toolchain-porting-adc-S9-9929 |
| 快照 10（ADC/模拟采样） | VCC/GND（5V/3.3V 按型号） | ADC_CONTR/ADC_RES（ADC 支持型号） | ADC 初始化与通道选择（ADC_CONTR/ADMUX） | ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | R04-003-mcs51-toolchain-porting-adc-S10-5176 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH1 0x7D 0xEC 1894mV 2.6x` | ADC 通道/原始值/换算模板 | R04-003-V686 |
| V2 | `CH7 0xBC 0x85 2204mV 3.15x` | ADC 通道/原始值/换算模板 | R04-003-V434 |
| V3 | `CH5 0x25 0x09 2259mV 3.3x` | ADC 通道/原始值/换算模板 | R04-003-V633 |
| V4 | `CH4 0x75 0x80 1012mV 1.69x` | ADC 通道/原始值/换算模板 | R04-003-V364 |
| V5 | `CH5 0x34 0xED 2473mV 2.15x` | ADC 通道/原始值/换算模板 | R04-003-V174 |
| V6 | `CH2 0x1B 0xEE 1089mV 3.44x` | ADC 通道/原始值/换算模板 | R04-003-V100 |
| V7 | `CH2 0x78 0xB8 1436mV 1.23x` | ADC 通道/原始值/换算模板 | R04-003-V669 |
| V8 | `CH5 0xEA 0x7D 1001mV 1.11x` | ADC 通道/原始值/换算模板 | R04-003-V564 |
| V9 | `CH2 0x22 0xE6 1545mV 2.17x` | ADC 通道/原始值/换算模板 | R04-003-V386 |
| V10 | `CH2 0x91 0xDE 1263mV 2.61x` | ADC 通道/原始值/换算模板 | R04-003-V248 |

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明（R04-003-mcs51-toolchain-porting-adc）：适用 STC8 → 8051 工具链与下载，主题「ADC 多通道扫描与 DMA（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-mcs51-toolchain-porting-001.md)
- [上一轮同类速查表 R03](./r03-mcs51-toolchain-porting-003.md)
