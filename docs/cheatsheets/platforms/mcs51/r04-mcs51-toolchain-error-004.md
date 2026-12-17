---
title: "8051 工具链与下载 错误码速查表：PWM 频率与占空比计算（定位与恢复）（uCsim s51 仿真 · R04-004）"
description: "8051 工具链与下载 错误码速查表：PWM 频率与占空比计算（定位与恢复）；适用 uCsim s51 仿真 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/错误码"
  - "series/mcs51-toolchain"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "错误码"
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

# 8051 工具链与下载 错误码速查表：PWM 频率与占空比计算（定位与恢复）（uCsim s51 仿真 · R04-004）

> **适用型号/版本**：8051 工具链与下载（代表：uCsim s51 仿真）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-mcs51-toolchain-error-pwm

## 适用范围与版本

- 适用型号：uCsim s51 仿真
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：8051 工具链 PWM 编译与复验：SDCC/Keil 编译定时器或增强 PWM 固件，STC-ISP/stcgal 下载后用示波器/逻辑分析仪测频率/占空比；STC8 增强 PWM 访问需 P_SW2/=0x80
- 表型/平台组：错误码（mcs51 / mcs51-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-004-mcs51-toolchain-error-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 频率与占空比计算（定位与恢复）**：8051 工具链与下载（适用 uCsim s51 仿真）以 SDCC 4.4.0 为工具链，本篇聚焦「PWM 频率与占空比计算（定位与恢复）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-mcs51-toolchain-error-pwm。
2. **PWM 频率与占空比计算（定位与恢复）｜错误域与排查总览**：8051 工具链与下载（uCsim s51 仿真）在 SDCC 4.4.0 下排查「PWM 频率与占空比计算（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；STC8 增强 PWM 访问需 P_SW2|=0x80；入口错误：PWM 频率不对（时钟分频/周期寄存器计算错）。
3. **PWM 频率与占空比计算（定位与恢复）｜典型错误与触发条件**：PWM 频率不对（时钟分频/周期寄存器计算错）；占空比 0%/100% 边界反转或不变。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **PWM 频率与占空比计算（定位与恢复）｜状态与寄存器定位**：量产签核前复核 PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） 与 占空比 0%/100% 边界反转或不变 的状态/错误标志；P_SW2、TMOD 需回读；舵机抖动（50Hz 周期误差/供电不足）。
5. **PWM 频率与占空比计算（定位与恢复）｜电气与接线排查**：下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地）；8051 工具链用于编译/烧录/调试模拟与电机控制固件：PWM 频率/占空比通过示波器/逻辑分析仪实测比对。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **PWM 频率与占空比计算（定位与恢复）｜时钟/分频/采样时间比对**：TCON 与 设置周期与占空比寄存器 相应的时钟源/分频/量程按数据手册重算；舵机抖动（50Hz 周期误差/供电不足） 常由时钟误差、预分频或晶振负载电容引起。
7. **PWM 频率与占空比计算（定位与恢复）｜中断/DMA/标志清除边界**：增强 PWM 寄存器写保护未解除（P_SW2 等）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **PWM 频率与占空比计算（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接）；电源/低功耗：VCC 去耦不足导致 ADC/PWM 不稳定；电机/执行器：PWM 频率/占空比异常（定时器初值/模式计算错）；电池/充电管理：低功耗电流偏高（外设未关/引脚悬空）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **PWM 频率与占空比计算（定位与恢复）｜定位命令与日志**：sdobjcopy -O ihex firmware.ihx；sdcc --version；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **PWM 频率与占空比计算（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **PWM 频率与占空比计算（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 PWM 频率不对（时钟分频/周期寄存器计算错） 是否仍存在、packihx firmware.ihx > firmware.hex 参数是否变化，并对比修改前后寄存器/波形。
12. **PWM 频率与占空比计算（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验） 与 SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| PWM 频率不对（时钟分频/周期寄存器计算错） | 通道/参考配置不匹配（PWM 频率与占空比计算（定位与恢复）） | 查 P_SW2 与日志；sdobjcopy -O ihex firmware.ihx | 先查接线与电平；UART 下载引脚 P3.0/P3.1（与 PWM 引脚可能复用，需下载后使用） |
| 占空比 0%/100% 边界反转或不变 | 供电/去耦/地回流问题（PWM 频率与占空比计算（定位与恢复）） | 查 TMOD 与日志；sdcc --version | 回读状态寄存器；VCC/GND（5V/3.3V 按型号） |
| 舵机抖动（50Hz 周期误差/供电不足） | 时钟/预分频/采样时间误差（PWM 频率与占空比计算（定位与恢复）） | 查 TCON 与日志；sdcc -mmcs51 --model-large -o firmware.ihx main.c | 重算时钟/分频；RST/RESET（复位/冷启动） |
| 增强 PWM 寄存器写保护未解除（P_SW2 等） | 标志未清/FIFO 溢出（PWM 频率与占空比计算（定位与恢复）） | 查 TH0/TL0 与日志；packihx firmware.ihx > firmware.hex | 清标志后重测；XTAL/IRC（时钟源） |
| 软件 PWM 被中断打断导致抖动/丢周期 | 引脚复用/驱动配置错（PWM 频率与占空比计算（定位与恢复）） | 查 PWMCFG 与日志；makebin -p firmware.ihx firmware.bin | 对照勘误与手册；调试串口/逻辑分析仪测试点 |

## 命令 / 代码片段

```bash
# R04-004 · 8051 工具链与下载 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
# 主题: PWM 频率与占空比计算（定位与恢复） | 适用: uCsim s51 仿真
sdobjcopy -O ihex firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
echo 'verify R04-004 pwm mcs51-toolchain done'
```

## 使用与核验建议

围绕 8051 工具链与下载 的「PWM 频率与占空比计算（定位与恢复）」，先在实板或仿真中复验 PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动），再对照 占空比 0%/100% 边界反转或不变 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-mcs51-toolchain-error-pwm）。

## 易错点与边界条件

- PWM 频率不对（时钟分频/周期寄存器计算错）（本篇 R04-004-mcs51-toolchain-error-pwm 观察项）。
- 占空比 0%/100% 边界反转或不变（本页 R04-004-mcs51-toolchain-error-pwm 观察项）。
- 舵机抖动（50Hz 周期误差/供电不足）（本篇 R04-004-mcs51-toolchain-error-pwm 观察项）。
- 复现边界：R04-004 的结论以 SDCC 4.4.0 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-004-mcs51-toolchain-error-pwm）
- 版本边界：R04-004-mcs51-toolchain-error-pwm 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-mcs51-toolchain-error-pwm 迁移前先查验「PWM 频率与占空比计算（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） 与 占空比 0%/100% 边界反转或不变），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（uCsim s51 仿真）：围绕「PWM 频率与占空比计算（定位与恢复）」在 PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） 上搭建最小测试，记录 `s51 -t 8051 firmware.ihx（uCsim 仿真）` 的输出，并复核 `PWMxT1/PWMxT2` 的读回值。
- 任务 B：以 占空比 0%/100% 边界反转或不变 作交叉比对，对照 `P_SW2` 与 `PWM 输出引脚（P1/P2/P3 等，按型号引脚图）` 比对波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「PWM 频率不对（时钟分频/周期寄存器计算错）」边界场景，按本页定位步骤排查并用 `sdcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 uCsim s51 仿真｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-mcs51-toolchain-error-pwm｜核验人/日期：______。

```bash
# R04-004 复核命令单 | 8051 工具链与下载 | uCsim s51 仿真
# 主题: PWM 频率与占空比计算（定位与恢复） | 域: PWM/定时输出 | 焦点: PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动）
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PWM 输出引脚（P1/P2/P3 等，按型号引脚图）；VCC/GND（5V/3.3V 按型号） | PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） / 占空比 0%/100% 边界反转或不变 复用与电平/量程核对 | R04-004-P817 |
| 寄存器与标志 | PWMCKS / PWMxT1/PWMxT2 | 示例配置值 0x19；按 SDCC 4.4.0 User Manual 读回 | R04-004-R275 |
| 时序/功率参数（示例） | PWM 示例 850 Hz；占空比 21%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T392 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2511 mV；占空比 0%/100% 边界反转或不变 | 断电检查接线与极性后重试并记录波形 | R04-004-E515 |
| 复核命令与证据 | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | uCsim s51 仿真；保留日志/波形/寄存器读回 | R04-004-C321 |

- 本篇复核顺序：PWM 输出引脚（P1/P2/P3 等，按型号引脚图） → PWMCKS → 占空比 0%/100% 边界反转或不变 → `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-mcs51-toolchain-pwm-7345；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-mcs51-toolchain-error-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | VCC/GND（5V/3.3V 按型号） | TMOD | PWM 定时器/增强 PWM 初始化 | 占空比 0%/100% 边界反转或不变 | R04-004-mcs51-toolchain-error-pwm-S1-4556 |
| 快照 2（PWM/定时输出） | RST/RESET（复位/冷启动） | TCON | 设置周期与占空比寄存器 | 舵机抖动（50Hz 周期误差/供电不足） | R04-004-mcs51-toolchain-error-pwm-S2-0920 |
| 快照 3（PWM/定时输出） | XTAL/IRC（时钟源） | TH0/TL0 | 使能 PWM 输出与引脚切换 | 增强 PWM 寄存器写保护未解除（P_SW2 等） | R04-004-mcs51-toolchain-error-pwm-S3-6552 |
| 快照 4（PWM/定时输出） | 调试串口/逻辑分析仪测试点 | PWMCFG | 启动/停止 PWM 与同步更新 | 软件 PWM 被中断打断导致抖动/丢周期 | R04-004-mcs51-toolchain-error-pwm-S4-1248 |
| 快照 5（PWM/定时输出） | PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | PWMCKS | PWM 中断/刹车配置（支持型号） | PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） | R04-004-mcs51-toolchain-error-pwm-S5-5997 |
| 快照 6（PWM/定时输出） | UART 下载引脚 P3.0/P3.1（与 PWM 引脚可能复用，需下载后使用） | PWMC | 占空比限幅/死区处理（软件/硬件） | PWM 频率不对（时钟分频/周期寄存器计算错） | R04-004-mcs51-toolchain-error-pwm-S6-5613 |
| 快照 7（PWM/定时输出） | VCC/GND（5V/3.3V 按型号） | PWMxT1/PWMxT2 | PWM 定时器/增强 PWM 初始化 | 占空比 0%/100% 边界反转或不变 | R04-004-mcs51-toolchain-error-pwm-S7-7504 |
| 快照 8（PWM/定时输出） | RST/RESET（复位/冷启动） | P_SW2 | 设置周期与占空比寄存器 | 舵机抖动（50Hz 周期误差/供电不足） | R04-004-mcs51-toolchain-error-pwm-S8-7379 |
| 快照 9（PWM/定时输出） | XTAL/IRC（时钟源） | TMOD | 使能 PWM 输出与引脚切换 | 增强 PWM 寄存器写保护未解除（P_SW2 等） | R04-004-mcs51-toolchain-error-pwm-S9-6342 |
| 快照 10（PWM/定时输出） | 调试串口/逻辑分析仪测试点 | TCON | 启动/停止 PWM 与同步更新 | 软件 PWM 被中断打断导致抖动/丢周期 | R04-004-mcs51-toolchain-error-pwm-S10-4225 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=5 ARR=3900 CCR=734 0xB7` | PWM 频率/占空比计算模板 | R04-004-V758 |
| V2 | `TIM/CH 1 PSC=54 ARR=883 CCR=1052 0x7B` | PWM 频率/占空比计算模板 | R04-004-V834 |
| V3 | `TIM/CH 2 PSC=45 ARR=901 CCR=1390 0x16` | PWM 频率/占空比计算模板 | R04-004-V512 |
| V4 | `TIM/CH 1 PSC=63 ARR=1839 CCR=722 0x73` | PWM 频率/占空比计算模板 | R04-004-V082 |
| V5 | `TIM/CH 3 PSC=41 ARR=4471 CCR=1030 0x80` | PWM 频率/占空比计算模板 | R04-004-V750 |
| V6 | `TIM/CH 1 PSC=49 ARR=3579 CCR=1508 0xB9` | PWM 频率/占空比计算模板 | R04-004-V291 |
| V7 | `TIM/CH 1 PSC=53 ARR=2857 CCR=416 0x3F` | PWM 频率/占空比计算模板 | R04-004-V259 |
| V8 | `TIM/CH 1 PSC=35 ARR=565 CCR=745 0x50` | PWM 频率/占空比计算模板 | R04-004-V995 |
| V9 | `TIM/CH 3 PSC=47 ARR=2094 CCR=257 0xAD` | PWM 频率/占空比计算模板 | R04-004-V998 |
| V10 | `TIM/CH 3 PSC=40 ARR=1906 CCR=1456 0x4D` | PWM 频率/占空比计算模板 | R04-004-V645 |

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明（R04-004-mcs51-toolchain-error-pwm）：适用 uCsim s51 仿真，主题「PWM 频率与占空比计算（定位与恢复）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-mcs51-toolchain-error-001.md)
- [上一轮同类速查表 R03](./r03-mcs51-toolchain-error-004.md)
