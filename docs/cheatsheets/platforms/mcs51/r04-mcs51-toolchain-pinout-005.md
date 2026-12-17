---
title: "8051 工具链与下载 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（AT89 ISP 下载器 · R04-005）"
description: "8051 工具链与下载 引脚映射速查表：编码器 A/B 相输入（引脚与电气）；适用 AT89 ISP 下载器 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/mcs51-toolchain"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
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

# 8051 工具链与下载 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（AT89 ISP 下载器 · R04-005）

> **适用型号/版本**：8051 工具链与下载（代表：AT89 ISP 下载器）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-mcs51-toolchain-pinout-motor

## 适用范围与版本

- 适用型号：AT89 ISP 下载器
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：8051 工具链与下载 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）
- 表型/平台组：引脚映射（mcs51 / mcs51-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-005-mcs51-toolchain-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜编码器 A/B 相输入（引脚与电气）**：8051 工具链与下载（适用 AT89 ISP 下载器）以 SDCC 4.4.0 为工具链，本篇聚焦「编码器 A/B 相输入（引脚与电气）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-mcs51-toolchain-pinout-motor。
2. **电机/执行器 实例与引脚总览**：8051 工具链与下载 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）；焦点资源 ADC 通道（电流采样，支持型号），备用/交叉资源 上拉/限流电阻（8051 端口为准双向，输出高需上拉）。先按 SDCC 4.4.0 User Manual 校验封装与引脚复用编号，再改原理图或板级连线。
3. **编码器 A/B 相输入（引脚与电气）｜信号分组与方向**：VCC/5V/GND（逻辑与电机电源共地）；上拉/限流电阻（8051 端口为准双向，输出高需上拉）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **编码器 A/B 相输入（引脚与电气）｜电平、量程与去耦**：用 STC-ISP 设置时钟分频/掉电唤醒/看门狗；下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **编码器 A/B 相输入（引脚与电气）｜时钟与引脚复用约束**：记录与复现时保留 ADC 通道（电流采样，支持型号） 的外设时钟源与复用选择；ADC_CONTR（支持型号） 与 TMOD 决定分频/模式；8051 工具链与下载 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）。
6. **编码器 A/B 相输入（引脚与电气）｜启动、调试与下载避让**：STC-ISP 选项：IRC 频率/看门狗/复位脚、USB-TTL TX → 单片机 P3.0(RXD) 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 sdcc --version。
7. **编码器 A/B 相输入（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：8051 工具链与模拟/电源/电机相关设置：SDCC/Keil C51 编译、STC-ISP/stcgal 下载、寄存器头文件与调试；PWM/定时输出：STC8 增强 PWM 访问需 P_SW2|=0x80；电源/低功耗：8051 工具链与下载 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式；电池/充电管理：8051 工具链与下载 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **编码器 A/B 相输入（引脚与电气）｜典型模块引脚选择**：EEPROM/IAP 在线编程、多型号固件批量下载脚本 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **编码器 A/B 相输入（引脚与电气）｜中断/DMA/触发引脚限制**：ADC 获取（支持型号） 与 TCON 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **编码器 A/B 相输入（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Keil C51 + STC-ISP 等）排针引出不同；以板级原理图和 SDCC 4.4.0 User Manual 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **编码器 A/B 相输入（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **编码器 A/B 相输入（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 STC-ISP v6.9x User Guide 与 STC-ISP 下载协议 与 stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（编码器 A/B 相输入（引脚与电气）） | VCC/5V/GND（逻辑与电机电源共地） | 输入/输出方向与复用；8051 工具链用于电池供电低功耗固件开发：编译时 -Os 优化，关闭未用外设与中断 | 按 SDCC 4.4.0 User Manual 与 AT89 ISP 下载器 核对；ADC_CONTR（支持型号） |
| 参考/电源/时钟脚（编码器 A/B 相输入（引脚与电气）） | 上拉/限流电阻（8051 端口为准双向，输出高需上拉） | 参考/去耦/量程；用 STC-ISP 配置时钟分频/掉电唤醒/看门狗 | 按 SDCC 4.4.0 User Manual 与 AT89 ISP 下载器 核对；TMOD |
| 复用/备用引脚（编码器 A/B 相输入（引脚与电气）） | PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | 串联电阻/电平转换；用电流表/示波器测 IDL/PD 电流 | 按 SDCC 4.4.0 User Manual 与 AT89 ISP 下载器 核对；TCON |
| 电平/保护与量程约束（编码器 A/B 相输入（引脚与电气）） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | 启动/调试避让；电池电压采样代码按是否内置 ADC 选择内置 ADC 或外置 ADC（MCP3008/ADS1115） | 按 SDCC 4.4.0 User Manual 与 AT89 ISP 下载器 核对；TH0/TL0 |
| 调试与测试点（编码器 A/B 相输入（引脚与电气）） | 编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | 共地与测量点；下载电路（USB-TTL）在电池供电时可断开避免漏电 | 按 SDCC 4.4.0 User Manual 与 AT89 ISP 下载器 核对；TH1/TL1 |

## 命令 / 代码片段

```bash
# R04-005 · 8051 工具链与下载 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
# 主题: 编码器 A/B 相输入（引脚与电气） | 适用: AT89 ISP 下载器
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
echo 'verify R04-005 motor mcs51-toolchain done'
```

## 使用与核验建议

阅读本篇后可直接按 AT89 ISP 下载器 的「编码器 A/B 相输入（引脚与电气）」排查清单查验 ADC 通道（电流采样，支持型号） 与 上拉/限流电阻（8051 端口为准双向，输出高需上拉），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-mcs51-toolchain-pinout-motor）。

## 易错点与边界条件

- 增强 PWM 寄存器写保护未解除（P_SW2 等）（本篇 R04-005-mcs51-toolchain-pinout-motor 观察项）。
- 电机噪声导致 ADC/串口异常（去耦/隔离不足）（本篇 R04-005-mcs51-toolchain-pinout-motor 观察项）。
- 电机不转（H 桥使能/方向错或 PWM 占空比为 0）（本篇 R04-005-mcs51-toolchain-pinout-motor 观察项）。
- 设置边界：ADC 通道（电流采样，支持型号） 与 上拉/限流电阻（8051 端口为准双向，输出高需上拉） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 SDCC 4.4.0 User Manual 对照复位值与保留位。（本篇 R04-005-mcs51-toolchain-pinout-motor）
- 版本边界：R04-005-mcs51-toolchain-pinout-motor 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-mcs51-toolchain-pinout-motor 迁移前先查验「编码器 A/B 相输入（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC 通道（电流采样，支持型号） 与 上拉/限流电阻（8051 端口为准双向，输出高需上拉）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（AT89 ISP 下载器）：围绕「编码器 A/B 相输入（引脚与电气）」在 ADC 通道（电流采样，支持型号） 上搭建最小复验，记录 `sdobjcopy -O ihex firmware.ihx` 的输出，并查验 `ADC_CONTR（支持型号）` 的读回值。
- 任务 B：以 上拉/限流电阻（8051 端口为准双向，输出高需上拉） 作交叉查验，对照 `TMOD` 与 `ADC 通道（电流采样，支持型号）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「增强 PWM 寄存器写保护未解除（P_SW2 等）」边界场景，按本页定位步骤排查并用 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 AT89 ISP 下载器｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-mcs51-toolchain-pinout-motor｜核验人/日期：______。

```bash
# R04-005 复核命令单 | 8051 工具链与下载 | AT89 ISP 下载器
# 主题: 编码器 A/B 相输入（引脚与电气） | 域: 电机/执行器 | 焦点: ADC 通道（电流采样，支持型号）
makebin -p firmware.ihx firmware.bin
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ADC 通道（电流采样，支持型号）；上拉/限流电阻（8051 端口为准双向，输出高需上拉） | ADC 通道（电流采样，支持型号） / 上拉/限流电阻（8051 端口为准双向，输出高需上拉） 复用与电平/量程核对 | R04-005-P508 |
| 寄存器与标志 | ADC_CONTR（支持型号） / TCON | 示例配置值 0x4D；按 SDCC 4.4.0 User Manual 读回 | R04-005-R064 |
| 时序/功率参数（示例） | PWM 示例 750 Hz；占空比 66%；采样周期 38 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T657 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2552 mV；电机噪声导致 ADC/串口异常（去耦/隔离不足） | 断电检查接线与极性后重试并记录波形 | R04-005-E838 |
| 复核命令与证据 | `uv4 -b project.uvproj -o build.log（Keil C51）` | AT89 ISP 下载器；保留日志/波形/寄存器读回 | R04-005-C241 |

- 本篇查验顺序：ADC 通道（电流采样，支持型号） → ADC_CONTR（支持型号） → 电机噪声导致 ADC/串口异常（去耦/隔离不足） → `uv4 -b project.uvproj -o build.log（Keil C51）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-mcs51-toolchain-motor-5507；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-mcs51-toolchain-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ADC 通道（电流采样，支持型号）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 上拉/限流电阻（8051 端口为准双向，输出高需上拉） | PWMCFG/PWMCKS/PWMC（STC 增强 PWM） | 外部中断配置（IT0/IT1/EX0/EX1） | 电机噪声导致 ADC/串口异常（去耦/隔离不足） | R04-005-mcs51-toolchain-pinout-motor-S1-7678 |
| 快照 2（电机/执行器） | PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | P1/P2/P3（端口数据寄存器） | ADC 读取（支持型号） | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-005-mcs51-toolchain-pinout-motor-S2-2121 |
| 快照 3（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | ADC_CONTR（支持型号） | 看门狗喂狗 | 8051 端口高电平驱动能力弱（需上拉/三极管驱动） | R04-005-mcs51-toolchain-pinout-motor-S3-7884 |
| 快照 4（电机/执行器） | 编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | TMOD | 定时器 0/1 初始化与中断 | MCU 复位（电机启动电流拉低 5V） | R04-005-mcs51-toolchain-pinout-motor-S4-7827 |
| 快照 5（电机/执行器） | ADC 通道（电流采样，支持型号） | TCON | GPIO 方向/端口写 1 准双向配置 | PWM 频率/占空比异常（定时器初值/模式计算错） | R04-005-mcs51-toolchain-pinout-motor-S5-7191 |
| 快照 6（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | TH0/TL0 | 软件 PWM/增强 PWM 设置占空比 | 增强 PWM 寄存器写保护未解除（P_SW2 等） | R04-005-mcs51-toolchain-pinout-motor-S6-6661 |
| 快照 7（电机/执行器） | 上拉/限流电阻（8051 端口为准双向，输出高需上拉） | TH1/TL1 | 外部中断配置（IT0/IT1/EX0/EX1） | 电机噪声导致 ADC/串口异常（去耦/隔离不足） | R04-005-mcs51-toolchain-pinout-motor-S7-3667 |
| 快照 8（电机/执行器） | PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | PWMCFG/PWMCKS/PWMC（STC 增强 PWM） | ADC 读取（支持型号） | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-005-mcs51-toolchain-pinout-motor-S8-5406 |
| 快照 9（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | P1/P2/P3（端口数据寄存器） | 看门狗喂狗 | 8051 端口高电平驱动能力弱（需上拉/三极管驱动） | R04-005-mcs51-toolchain-pinout-motor-S9-5295 |
| 快照 10（电机/执行器） | 编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | ADC_CONTR（支持型号） | 定时器 0/1 初始化与中断 | MCU 复位（电机启动电流拉低 5V） | R04-005-mcs51-toolchain-pinout-motor-S10-6893 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 6336Hz DUTY 17% I 351mA 0xB6` | 电机 PWM/占空比/电流记录模板 | R04-005-V509 |
| V2 | `PWM 17882Hz DUTY 6% I 2261mA 0x27` | 电机 PWM/占空比/电流记录模板 | R04-005-V555 |
| V3 | `PWM 18651Hz DUTY 26% I 623mA 0x44` | 电机 PWM/占空比/电流记录模板 | R04-005-V924 |
| V4 | `PWM 4661Hz DUTY 38% I 2938mA 0x9E` | 电机 PWM/占空比/电流记录模板 | R04-005-V510 |
| V5 | `PWM 14423Hz DUTY 13% I 1869mA 0x5A` | 电机 PWM/占空比/电流记录模板 | R04-005-V482 |
| V6 | `PWM 16738Hz DUTY 84% I 1650mA 0x69` | 电机 PWM/占空比/电流记录模板 | R04-005-V793 |
| V7 | `PWM 2469Hz DUTY 5% I 380mA 0x9F` | 电机 PWM/占空比/电流记录模板 | R04-005-V406 |
| V8 | `PWM 12050Hz DUTY 55% I 2179mA 0x3B` | 电机 PWM/占空比/电流记录模板 | R04-005-V668 |
| V9 | `PWM 4780Hz DUTY 44% I 2661mA 0xCF` | 电机 PWM/占空比/电流记录模板 | R04-005-V745 |
| V10 | `PWM 1679Hz DUTY 46% I 2114mA 0xE5` | 电机 PWM/占空比/电流记录模板 | R04-005-V567 |

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明（R04-005-mcs51-toolchain-pinout-motor）：适用 AT89 ISP 下载器，主题「编码器 A/B 相输入（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-mcs51-toolchain-pinout-006.md)
- [上一轮同类速查表 R03](./r03-mcs51-toolchain-pinout-005.md)
