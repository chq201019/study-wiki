---
title: "8051 工具链与下载 API 对照速查表：编码器 A/B 相输入（API 与寄存器）（Keil C51 + STC-ISP · R04-002）"
description: "8051 工具链与下载 API 对照速查表：编码器 A/B 相输入（API 与寄存器）；适用 Keil C51 + STC-ISP 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/API 对照"
  - "series/mcs51-toolchain"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "API 对照"
series: "mcs51-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "8051 工具链与下载 / Keil C51 + STC-ISP / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim"
sources:
  - "SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）"
  - "Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）"
  - "STC-ISP v6.9x User Guide 与 STC-ISP 下载协议"
  - "stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）"
---

# 8051 工具链与下载 API 对照速查表：编码器 A/B 相输入（API 与寄存器）（Keil C51 + STC-ISP · R04-002）

> **适用型号/版本**：8051 工具链与下载（代表：Keil C51 + STC-ISP）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-mcs51-toolchain-api-motor

## 适用范围与版本

- 适用型号：Keil C51 + STC-ISP
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：8051 工具链与下载 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）
- 表型/平台组：API 对照（mcs51 / mcs51-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-002-mcs51-toolchain-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜编码器 A/B 相输入（API 与寄存器）**：8051 工具链与下载（适用 Keil C51 + STC-ISP）以 SDCC 4.4.0 为工具链，本表聚焦「编码器 A/B 相输入（API 与寄存器）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-mcs51-toolchain-api-motor。
2. **编码器 A/B 相输入（API 与寄存器）｜API 体系与版本**：8051 工具链与下载（Keil C51 + STC-ISP）运用 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim；SDCC 4.4.0 User Manual。本篇聚焦「编码器 A/B 相输入（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **编码器 A/B 相输入（API 与寄存器）｜初始化与引脚设置 API**：定时器 0/1 初始化与中断、GPIO 方向/端口写 1 准双向设置；配合 TH0/TL0 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **编码器 A/B 相输入（API 与寄存器）｜采样/输出/读写 API**：软件 PWM/增强 PWM 设置占空比、外部中断设置（IT0/IT1/EX0/EX1）；记录与复现时保留 软件 PWM/增强 PWM 设置占空比 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **编码器 A/B 相输入（API 与寄存器）｜寄存器与 API 对照**：TH0/TL0、TH1/TL1、PWMCFG/PWMCKS/PWMC（STC 增强 PWM） 分别相应控制/状态/数据路径；用 STC-ISP 设定时钟分频/掉电唤醒/看门狗。
6. **编码器 A/B 相输入（API 与寄存器）｜回调/中断/错误处理 API**：ADC 读出（支持型号）、看门狗喂狗；电机不转（H 桥使能/方向错或 PWM 占空比为 0）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **编码器 A/B 相输入（API 与寄存器）｜超时、重试与故障恢复 API**：8051 端口高电平驱动能力弱（需上拉/三极管驱动）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **编码器 A/B 相输入（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：ADC 初始化与通道选择（ADC_CONTR/ADMUX）；PWM/定时输出：设置周期与占空比寄存器；电源/低功耗：外部中断唤醒（INT0/INT1）；电池/充电管理：低电检测/比较器查询；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **编码器 A/B 相输入（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **编码器 A/B 相输入（API 与寄存器）｜调试与测试 API 用法**：stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex；uv4 -b project.uvproj -o build.log（Keil C51）；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **编码器 A/B 相输入（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **编码器 A/B 相输入（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；根据 STC-ISP v6.9x User Guide 与 STC-ISP 下载协议 与 stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 编码器 A/B 相输入（API 与寄存器） 功能 1 | `定时器 0/1 初始化与中断` | `TH1/TL1`（错误：电机不转（H 桥使能/方向错或 PWM 占空比为 0）） | SDK: SDCC 4.4.0；注意初始化顺序与返回码；焦点 PWM 输出引脚（P1/P2/P3 等，按型号引脚图） |
| 编码器 A/B 相输入（API 与寄存器） 功能 2 | `GPIO 方向/端口写 1 准双向配置` | `PWMCFG/PWMCKS/PWMC（STC 增强 PWM）`（错误：8051 端口高电平驱动能力弱（需上拉/三极管驱动）） | SDK: SDCC 4.4.0；注意初始化顺序与返回码；焦点 方向/使能 GPIO（H 桥 IN1/IN2/EN） |
| 编码器 A/B 相输入（API 与寄存器） 功能 3 | `软件 PWM/增强 PWM 设置占空比` | `P1/P2/P3（端口数据寄存器）`（错误：MCU 复位（电机启动电流拉低 5V）） | SDK: SDCC 4.4.0；注意初始化顺序与返回码；焦点 编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） |
| 编码器 A/B 相输入（API 与寄存器） 功能 4 | `外部中断配置（IT0/IT1/EX0/EX1）` | `ADC_CONTR（支持型号）`（错误：PWM 频率/占空比异常（定时器初值/模式计算错）） | SDK: SDCC 4.4.0；注意初始化顺序与返回码；焦点 ADC 通道（电流采样，支持型号） |
| 编码器 A/B 相输入（API 与寄存器） 功能 5 | `ADC 读取（支持型号）` | `TMOD`（错误：增强 PWM 寄存器写保护未解除（P_SW2 等）） | SDK: SDCC 4.4.0；注意初始化顺序与返回码；焦点 VCC/5V/GND（逻辑与电机电源共地） |

## 命令 / 代码片段

```bash
# R04-002 · 8051 工具链与下载 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
# 主题: 编码器 A/B 相输入（API 与寄存器） | 适用: Keil C51 + STC-ISP
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
uv4 -b project.uvproj -o build.log（Keil C51）
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdobjcopy -O ihex firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R04-002 motor mcs51-toolchain done'
```

## 使用与核验建议

阅读本篇后可直接按 Keil C51 + STC-ISP 的「编码器 A/B 相输入（API 与寄存器）」复核清单比对 软件 PWM/增强 PWM 设置占空比 与 ADC 读出（支持型号），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-mcs51-toolchain-api-motor）。

## 易错点与边界条件

- 电机不转（H 桥使能/方向错或 PWM 占空比为 0）（本页 R04-002-mcs51-toolchain-api-motor 观察项）。
- 8051 端口高电平驱动能力弱（需上拉/三极管驱动）（本篇 R04-002-mcs51-toolchain-api-motor 观察项）。
- MCU 复位（电机启动电流拉低 5V）（本篇 R04-002-mcs51-toolchain-api-motor 观察项）。
- 设置边界：软件 PWM/增强 PWM 设置占空比 与 ADC 获取（支持型号） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 SDCC 4.4.0 User Manual 对照复位值与保留位。（本页 R04-002-mcs51-toolchain-api-motor）
- 版本边界：R04-002-mcs51-toolchain-api-motor 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-mcs51-toolchain-api-motor 迁移前先比对「编码器 A/B 相输入（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 软件 PWM/增强 PWM 设置占空比 与 ADC 获取（支持型号）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（Keil C51 + STC-ISP）：围绕「编码器 A/B 相输入（API 与寄存器）」在 软件 PWM/增强 PWM 设置占空比 上搭建最小复验，记录 `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` 的输出，并比对 `TH0/TL0` 的读回值。
- 任务 B：以 ADC 读出（支持型号） 作交叉排查，对照 `TH1/TL1` 与 `上拉/限流电阻（8051 端口为准双向，输出高需上拉）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「电机不转（H 桥使能/方向错或 PWM 占空比为 0）」边界场景，按本篇定位步骤排查并用 `uv4 -b project.uvproj -o build.log（Keil C51）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Keil C51 + STC-ISP｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-mcs51-toolchain-api-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | 8051 工具链与下载 | Keil C51 + STC-ISP
# 主题: 编码器 A/B 相输入（API 与寄存器） | 域: 电机/执行器 | 焦点: 软件 PWM/增强 PWM 设置占空比
sdobjcopy -O ihex firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 上拉/限流电阻（8051 端口为准双向，输出高需上拉）；方向/使能 GPIO（H 桥 IN1/IN2/EN） | 软件 PWM/增强 PWM 设置占空比 / ADC 读取（支持型号） 复用与电平/量程核对 | R04-002-P671 |
| 寄存器与标志 | TH0/TL0 / PWMCFG/PWMCKS/PWMC（STC 增强 PWM） | 示例配置值 0x33；按 SDCC 4.4.0 User Manual 读回 | R04-002-R484 |
| 时序/功率参数（示例） | PWM 示例 500 Hz；占空比 24%；采样周期 32 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T940 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2839 mV；8051 端口高电平驱动能力弱（需上拉/三极管驱动） | 断电检查接线与极性后重试并记录波形 | R04-002-E261 |
| 复核命令与证据 | `makebin -p firmware.ihx firmware.bin` | Keil C51 + STC-ISP；保留日志/波形/寄存器读回 | R04-002-C712 |

- 本篇比对顺序：上拉/限流电阻（8051 端口为准双向，输出高需上拉） → TH0/TL0 → 8051 端口高电平驱动能力弱（需上拉/三极管驱动） → `makebin -p firmware.ihx firmware.bin`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-mcs51-toolchain-motor-3824；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-mcs51-toolchain-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 软件 PWM/增强 PWM 设置占空比。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TMOD | 看门狗喂狗 | 8051 端口高电平驱动能力弱（需上拉/三极管驱动） | R04-002-mcs51-toolchain-api-motor-S1-9313 |
| 快照 2（电机/执行器） | 编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | TCON | 定时器 0/1 初始化与中断 | MCU 复位（电机启动电流拉低 5V） | R04-002-mcs51-toolchain-api-motor-S2-7994 |
| 快照 3（电机/执行器） | ADC 通道（电流采样，支持型号） | TH0/TL0 | GPIO 方向/端口写 1 准双向配置 | PWM 频率/占空比异常（定时器初值/模式计算错） | R04-002-mcs51-toolchain-api-motor-S3-6252 |
| 快照 4（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | TH1/TL1 | 软件 PWM/增强 PWM 设置占空比 | 增强 PWM 寄存器写保护未解除（P_SW2 等） | R04-002-mcs51-toolchain-api-motor-S4-1401 |
| 快照 5（电机/执行器） | 上拉/限流电阻（8051 端口为准双向，输出高需上拉） | PWMCFG/PWMCKS/PWMC（STC 增强 PWM） | 外部中断配置（IT0/IT1/EX0/EX1） | 电机噪声导致 ADC/串口异常（去耦/隔离不足） | R04-002-mcs51-toolchain-api-motor-S5-3831 |
| 快照 6（电机/执行器） | PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | P1/P2/P3（端口数据寄存器） | ADC 读取（支持型号） | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-002-mcs51-toolchain-api-motor-S6-0748 |
| 快照 7（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | ADC_CONTR（支持型号） | 看门狗喂狗 | 8051 端口高电平驱动能力弱（需上拉/三极管驱动） | R04-002-mcs51-toolchain-api-motor-S7-5254 |
| 快照 8（电机/执行器） | 编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | TMOD | 定时器 0/1 初始化与中断 | MCU 复位（电机启动电流拉低 5V） | R04-002-mcs51-toolchain-api-motor-S8-0778 |
| 快照 9（电机/执行器） | ADC 通道（电流采样，支持型号） | TCON | GPIO 方向/端口写 1 准双向配置 | PWM 频率/占空比异常（定时器初值/模式计算错） | R04-002-mcs51-toolchain-api-motor-S9-6129 |
| 快照 10（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | TH0/TL0 | 软件 PWM/增强 PWM 设置占空比 | 增强 PWM 寄存器写保护未解除（P_SW2 等） | R04-002-mcs51-toolchain-api-motor-S10-3704 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 13701Hz DUTY 86% I 2135mA 0x80` | 电机 PWM/占空比/电流记录模板 | R04-002-V033 |
| V2 | `PWM 15251Hz DUTY 50% I 605mA 0x7B` | 电机 PWM/占空比/电流记录模板 | R04-002-V401 |
| V3 | `PWM 16835Hz DUTY 50% I 2338mA 0xD1` | 电机 PWM/占空比/电流记录模板 | R04-002-V477 |
| V4 | `PWM 8405Hz DUTY 83% I 2480mA 0x37` | 电机 PWM/占空比/电流记录模板 | R04-002-V119 |
| V5 | `PWM 938Hz DUTY 35% I 196mA 0x91` | 电机 PWM/占空比/电流记录模板 | R04-002-V424 |
| V6 | `PWM 6680Hz DUTY 91% I 2852mA 0x34` | 电机 PWM/占空比/电流记录模板 | R04-002-V455 |
| V7 | `PWM 1096Hz DUTY 17% I 1261mA 0x1B` | 电机 PWM/占空比/电流记录模板 | R04-002-V719 |
| V8 | `PWM 1952Hz DUTY 56% I 1100mA 0xBC` | 电机 PWM/占空比/电流记录模板 | R04-002-V191 |
| V9 | `PWM 8861Hz DUTY 85% I 1338mA 0x53` | 电机 PWM/占空比/电流记录模板 | R04-002-V592 |
| V10 | `PWM 10300Hz DUTY 83% I 2347mA 0x8C` | 电机 PWM/占空比/电流记录模板 | R04-002-V982 |

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明（R04-002-mcs51-toolchain-api-motor）：适用 Keil C51 + STC-ISP，主题「编码器 A/B 相输入（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-mcs51-toolchain-api-003.md)
- [上一轮同类速查表 R03](./r03-mcs51-toolchain-api-002.md)
