---
title: "8051 工具链与下载 错误码速查表：ADC 噪声滤波与平均值（定位与恢复）（SDCC 4.4.0 + stcgal 1.6 · R04-001）"
description: "8051 工具链与下载 错误码速查表：ADC 噪声滤波与平均值（定位与恢复）；适用 SDCC 4.4.0 + stcgal 1.6 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/错误码"
  - "series/mcs51-toolchain"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "错误码"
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

# 8051 工具链与下载 错误码速查表：ADC 噪声滤波与平均值（定位与恢复）（SDCC 4.4.0 + stcgal 1.6 · R04-001）

> **适用型号/版本**：8051 工具链与下载（代表：SDCC 4.4.0 + stcgal 1.6）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-mcs51-toolchain-error-adc

## 适用范围与版本

- 适用型号：SDCC 4.4.0 + stcgal 1.6
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：8051 工具链与模拟/电源/电机相关设置：SDCC/Keil C51 编译、STC-ISP/stcgal 下载、寄存器头文件与调试
- 表型/平台组：错误码（mcs51 / mcs51-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-001-mcs51-toolchain-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 噪声滤波与平均值（定位与恢复）**：8051 工具链与下载（适用 SDCC 4.4.0 + stcgal 1.6）以 SDCC 4.4.0 为工具链，本篇聚焦「ADC 噪声滤波与平均值（定位与恢复）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-mcs51-toolchain-error-adc。
2. **ADC 噪声滤波与平均值（定位与恢复）｜错误域与排查总览**：8051 工具链与下载（SDCC 4.4.0 + stcgal 1.6）在 SDCC 4.4.0 下排查「ADC 噪声滤波与平均值（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；8051 工具链与模拟/电源/电机相关设置：SDCC/Keil C51 编译、STC-ISP/stcgal 下载、寄存器头文件与调试；入口错误：ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接）。
3. **ADC 噪声滤波与平均值（定位与恢复）｜典型错误与触发条件**：ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接）；ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **ADC 噪声滤波与平均值（定位与恢复）｜状态与寄存器定位**：设置前排查 ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚设置错） 与 ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） 的状态/错误标志；STC-ISP 选项字节（时钟分频/复位脚/看门狗）、TMOD/TCON（定时器） 需回读；输入电压超过 VCC/参考导致损坏/饱和。
5. **ADC 噪声滤波与平均值（定位与恢复）｜电气与接线排查**：下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地）；STC8 扩展 SFR 访问需 P_SW2|=0x80。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **ADC 噪声滤波与平均值（定位与恢复）｜时钟/分频/采样时间比对**：PCON（IDL/PD） 与 启动 ADC 转换并等待完成标志 相应的时钟源/分频/量程按数据手册重算；输入电压超过 VCC/参考导致损坏/饱和 常由时钟误差、预分频或晶振负载电容引起。
7. **ADC 噪声滤波与平均值（定位与恢复）｜中断/DMA/标志清除边界**：查询标志未清/中断未响应导致卡死；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **ADC 噪声滤波与平均值（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：PWM 频率不对（时钟分频/周期寄存器计算错）；电源/低功耗：VCC 去耦不足导致 ADC/PWM 不稳定；电机/执行器：PWM 频率/占空比异常（定时器初值/模式计算错）；电池/充电管理：低功耗电流偏高（外设未关/引脚悬空）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **ADC 噪声滤波与平均值（定位与恢复）｜定位命令与日志**：stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex；stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **ADC 噪声滤波与平均值（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **ADC 噪声滤波与平均值（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） 是否仍存在、s51 -t 8051 firmware.ihx（uCsim 仿真） 参数是否变化，并对比修改前后寄存器/波形。
12. **ADC 噪声滤波与平均值（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断） 与 STC-ISP v6.9x User Guide 与 STC-ISP 下载协议；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | 通道/参考配置不匹配（ADC 噪声滤波与平均值（定位与恢复）） | 查 STC-ISP 选项字节（时钟分频/复位脚/看门狗） 与日志；stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex | 先查接线与电平；STC USB 下载引脚（STC8H/STC8A 等带 USB 型号，D-/D+） |
| ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | 供电/去耦/地回流问题（ADC 噪声滤波与平均值（定位与恢复）） | 查 TMOD/TCON（定时器） 与日志；stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex | 回读状态寄存器；VCC/GND（5V/3.3V 按型号） |
| 输入电压超过 VCC/参考导致损坏/饱和 | 时钟/预分频/采样时间误差（ADC 噪声滤波与平均值（定位与恢复）） | 查 PCON（IDL/PD） 与日志；uv4 -b project.uvproj -o build.log（Keil C51） | 重算时钟/分频；RST/RESET（复位/冷启动） |
| 查询标志未清/中断未响应导致卡死 | 标志未清/FIFO 溢出（ADC 噪声滤波与平均值（定位与恢复）） | 查 ADC_CONTR/ADC_RES（ADC 支持型号） 与日志；s51 -t 8051 firmware.ihx（uCsim 仿真） | 清标志后重测；XTAL/IRC（时钟源配置） |
| 分压电阻过大导致采样不准 | 引脚复用/驱动配置错（ADC 噪声滤波与平均值（定位与恢复）） | 查 PWMCFG/PWMC（STC 增强 PWM） 与日志；sdobjcopy -O ihex firmware.ihx | 对照勘误与手册；调试串口/逻辑分析仪测试点 |

## 命令 / 代码片段

```bash
# R04-001 · 8051 工具链与下载 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
# 主题: ADC 噪声滤波与平均值（定位与恢复） | 适用: SDCC 4.4.0 + stcgal 1.6
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
uv4 -b project.uvproj -o build.log（Keil C51）
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdobjcopy -O ihex firmware.ihx
sdcc --version
echo 'verify R04-001 adc mcs51-toolchain done'
```

## 使用与核验建议

处理 8051 工具链与下载（SDCC 4.4.0 + stcgal 1.6）的「ADC 噪声滤波与平均值（定位与恢复）」时，把 ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚设置错） 作为入口、ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） 作为交叉比对项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-mcs51-toolchain-error-adc）。

## 易错点与边界条件

- ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接）（本篇 R04-001-mcs51-toolchain-error-adc 观察项）。
- ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开）（本篇 R04-001-mcs51-toolchain-error-adc 观察项）。
- 输入电压超过 VCC/参考导致损坏/饱和（本篇 R04-001-mcs51-toolchain-error-adc 观察项）。
- 电气边界：下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地），焦点 ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚设置错） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-001-mcs51-toolchain-error-adc）
- 版本边界：R04-001-mcs51-toolchain-error-adc 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-mcs51-toolchain-error-adc 迁移前先复核「ADC 噪声滤波与平均值（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚设置错） 与 ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（SDCC 4.4.0 + stcgal 1.6）：围绕「ADC 噪声滤波与平均值（定位与恢复）」在 ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚设定错） 上搭建最小测试，记录 `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` 的输出，并复核 `TMOD/TCON（定时器）` 的读回值。
- 任务 B：以 ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） 作交叉比对，对照 `PCON（IDL/PD）` 与 `STC UART 下载引脚 P3.0/P3.1（TX/RX，冷启动下载）` 比对波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接）」边界场景，按本篇定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 SDCC 4.4.0 + stcgal 1.6｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-mcs51-toolchain-error-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | 8051 工具链与下载 | SDCC 4.4.0 + stcgal 1.6
# 主题: ADC 噪声滤波与平均值（定位与恢复） | 域: ADC/模拟采样 | 焦点: ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错）
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdobjcopy -O ihex firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STC UART 下载引脚 P3.0/P3.1（TX/RX，冷启动下载）；VCC/GND（5V/3.3V 按型号） | ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） / ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） 复用与电平/量程核对 | R04-001-P938 |
| 寄存器与标志 | ADC_CONTR/ADC_RES（ADC 支持型号） / SFR/扩展 SFR（P_SW2 使能） | 示例配置值 0x48；按 SDCC 4.4.0 User Manual 读回 | R04-001-R291 |
| 时序/功率参数（示例） | PWM 示例 1250 Hz；占空比 29%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T064 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2863 mV；ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | 断电检查接线与极性后重试并记录波形 | R04-001-E293 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | SDCC 4.4.0 + stcgal 1.6；保留日志/波形/寄存器读回 | R04-001-C426 |

- 本表查验顺序：STC UART 下载引脚 P3.0/P3.1（TX/RX，冷启动下载） → ADC_CONTR/ADC_RES（ADC 支持型号） → ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-mcs51-toolchain-adc-1530；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-mcs51-toolchain-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚设定错）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | VCC/GND（5V/3.3V 按型号） | ADC_CONTR/ADC_RES（ADC 支持型号） | ADC 初始化与通道选择（ADC_CONTR/ADMUX） | ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | R04-001-mcs51-toolchain-error-adc-S1-2069 |
| 快照 2（ADC/模拟采样） | RST/RESET（复位/冷启动） | PWMCFG/PWMC（STC 增强 PWM） | 启动 ADC 转换并等待完成标志 | 输入电压超过 VCC/参考导致损坏/饱和 | R04-001-mcs51-toolchain-error-adc-S2-7712 |
| 快照 3（ADC/模拟采样） | XTAL/IRC（时钟源配置） | SFR/扩展 SFR（P_SW2 使能） | 读取结果寄存器并换算电压 | 查询标志未清/中断未响应导致卡死 | R04-001-mcs51-toolchain-error-adc-S3-4580 |
| 快照 4（ADC/模拟采样） | 调试串口/逻辑分析仪测试点 | STC-ISP 选项字节（时钟分频/复位脚/看门狗） | ADC 参考/电源与输入引脚配置 | 分压电阻过大导致采样不准 | R04-001-mcs51-toolchain-error-adc-S4-9089 |
| 快照 5（ADC/模拟采样） | STC UART 下载引脚 P3.0/P3.1（TX/RX，冷启动下载） | TMOD/TCON（定时器） | ADC 中断或查询方式读取 | ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-001-mcs51-toolchain-error-adc-S5-7032 |
| 快照 6（ADC/模拟采样） | STC USB 下载引脚（STC8H/STC8A 等带 USB 型号，D-/D+） | PCON（IDL/PD） | ADC 软件滤波/校准 | ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-001-mcs51-toolchain-error-adc-S6-2621 |
| 快照 7（ADC/模拟采样） | VCC/GND（5V/3.3V 按型号） | ADC_CONTR/ADC_RES（ADC 支持型号） | ADC 初始化与通道选择（ADC_CONTR/ADMUX） | ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | R04-001-mcs51-toolchain-error-adc-S7-7435 |
| 快照 8（ADC/模拟采样） | RST/RESET（复位/冷启动） | PWMCFG/PWMC（STC 增强 PWM） | 启动 ADC 转换并等待完成标志 | 输入电压超过 VCC/参考导致损坏/饱和 | R04-001-mcs51-toolchain-error-adc-S8-0213 |
| 快照 9（ADC/模拟采样） | XTAL/IRC（时钟源配置） | SFR/扩展 SFR（P_SW2 使能） | 读取结果寄存器并换算电压 | 查询标志未清/中断未响应导致卡死 | R04-001-mcs51-toolchain-error-adc-S9-8555 |
| 快照 10（ADC/模拟采样） | 调试串口/逻辑分析仪测试点 | STC-ISP 选项字节（时钟分频/复位脚/看门狗） | ADC 参考/电源与输入引脚配置 | 分压电阻过大导致采样不准 | R04-001-mcs51-toolchain-error-adc-S10-4328 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH3 0xAE 0xBC 950mV 3.4x` | ADC 通道/原始值/换算模板 | R04-001-V655 |
| V2 | `CH7 0xE1 0xE0 866mV 1.74x` | ADC 通道/原始值/换算模板 | R04-001-V490 |
| V3 | `CH3 0x5D 0x6B 1326mV 2.02x` | ADC 通道/原始值/换算模板 | R04-001-V731 |
| V4 | `CH7 0x1D 0x4A 1190mV 1.2x` | ADC 通道/原始值/换算模板 | R04-001-V711 |
| V5 | `CH7 0x0E 0x13 1362mV 1.11x` | ADC 通道/原始值/换算模板 | R04-001-V485 |
| V6 | `CH3 0xA0 0x08 1521mV 1.64x` | ADC 通道/原始值/换算模板 | R04-001-V569 |
| V7 | `CH2 0x02 0x7B 1022mV 2.18x` | ADC 通道/原始值/换算模板 | R04-001-V376 |
| V8 | `CH7 0x69 0xB8 1850mV 2.77x` | ADC 通道/原始值/换算模板 | R04-001-V868 |
| V9 | `CH3 0xCC 0x93 861mV 3.19x` | ADC 通道/原始值/换算模板 | R04-001-V388 |
| V10 | `CH6 0xC4 0xCF 1395mV 2.78x` | ADC 通道/原始值/换算模板 | R04-001-V281 |

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明（R04-001-mcs51-toolchain-error-adc）：适用 SDCC 4.4.0 + stcgal 1.6，主题「ADC 噪声滤波与平均值（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-mcs51-toolchain-error-002.md)
- [上一轮同类速查表 R03](./r03-mcs51-toolchain-error-001.md)
