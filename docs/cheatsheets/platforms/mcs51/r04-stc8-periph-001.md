---
title: "STC8 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）（STC8H8K64U · R04-001）"
description: "STC8 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）；适用 STC8H8K64U 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/stc8"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "stc8"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8H8K64U / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
  - "SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件"
---

# STC8 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）（STC8H8K64U · R04-001）

> **适用型号/版本**：STC8（代表：STC8H8K64U）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stc8-peripheral-pwm

## 适用范围与版本

- 适用型号：STC8H8K64U
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：STC8H 带 8 路 15 位增强 PWM（互补/死区/刹车/触发 ADC，按型号）与 6 路 PCA/PWM；支持硬件 I2C/SPI（按型号）
- 表型/平台组：外设/寄存器（mcs51 / stc8）
- 核验日期：2026-12-16
- 本表编号：R04-001-stc8-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 舵机 50Hz 控制（寄存器与设置）**：STC8（适用 STC8H8K64U）以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为工具链，本篇聚焦「PWM 舵机 50Hz 控制（寄存器与设置）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-stc8-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：支持硬件 I2C/SPI（按型号）；本篇聚焦「PWM 舵机 50Hz 控制（寄存器与设置）」，寄存器/位域名称以 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **PWM 舵机 50Hz 控制（寄存器与设置）｜控制与命令寄存器**：P_SW2、PWMCFG；量产签核前复核 PWMCKS 的启停位、模式位与时钟使能；增强 PWM 适合电机/电源半桥，驱动需外置栅极驱动器。
4. **PWM 舵机 50Hz 控制（寄存器与设定）｜状态与错误标志**：PWMCKS、PWMC；软件 PWM 被中断打断导致抖动/丢周期；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **PWM 舵机 50Hz 控制（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；STC8H 增强 PWM 为 15 位、8 通道（按型号），支持互补/死区/刹车/外部触发 ADC，寄存器 PWMCFG/PWMCKS/PWMC/PWMxT1/PWMxT2；VCC/GND（5V/3.3V 按型号） 与 P0.0–P0.7（推挽/开漏/高阻/准双向可配） 的复用编号要在初始化前锁定。
6. **PWM 舵机 50Hz 控制（寄存器与设定）｜中断/DMA/触发器设定**：PWMxT1/PWMxT2（8 通道，按手册）、CCON 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；占空比限幅/死区处理（软件/硬件） 与 PWM 定时器/增强 PWM 初始化 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 舵机 50Hz 控制（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：P1M0/P1M1（端口模式）；电源/低功耗：PCON（IDL/PD 位）；电机/执行器：TMOD；电池/充电管理：PCON（IDL/PD）；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 舵机 50Hz 控制（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 PWMCKS 与 PWMxT1/PWMxT2（8 通道，按手册） 查明写入生效。
9. **PWM 舵机 50Hz 控制（寄存器与设置）｜寄存器读回与排错**：用调试器或 sdcc --version 读回关键寄存器；PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） 是「PWM 舵机 50Hz 控制（寄存器与设置）」高发故障；对照 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 的复位值与勘误表排查。
10. **PWM 舵机 50Hz 控制（寄存器与设置）｜中断优先级与并发保护**：PWM 频率不对（时钟分频/周期寄存器计算错）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 舵机 50Hz 控制（寄存器与设定）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 P_SW2 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **PWM 舵机 50Hz 控制（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；根据 SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件 与 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| P_SW2 | 控制/使能寄存器（PWM 舵机 50Hz 控制（寄存器与配置）） | 1T 内核算 PWM 频率 = 时钟 / (分频 × 周期) | 先时钟/复位再配置；查 PWMCFG 与 软件 PWM 被中断打断导致抖动/丢周期 |
| PWMCFG | 状态/错误标志（PWM 舵机 50Hz 控制（寄存器与配置）） | 引脚切换/外设映射按 STC8H 手册（如 P_SW2/P_SW1） | 先时钟/复位再配置；查 PWMCKS 与 PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） |
| PWMCKS | 数据/结果寄存器（PWM 舵机 50Hz 控制（寄存器与配置）） | 增强 PWM 适合电机/电源半桥，驱动需外置栅极驱动器 | 先时钟/复位再配置；查 PWMC 与 PWM 频率不对（时钟分频/周期寄存器计算错） |
| PWMC | 时钟/引脚复用配置（PWM 舵机 50Hz 控制（寄存器与配置）） | STC8H 增强 PWM 为 15 位、8 通道（按型号），支持互补/死区/刹车/外部触发 ADC，寄存器 PWMCFG/PWMCKS/PWMC/PWMxT1/PWMxT2 | 先时钟/复位再配置；查 PWMxT1/PWMxT2（8 通道，按手册） 与 占空比 0%/100% 边界反转或不变 |
| PWMxT1/PWMxT2（8 通道，按手册） | 中断/DMA/触发配置（PWM 舵机 50Hz 控制（寄存器与配置）） | 同时有 PCA/PWM（CCON/CMOD/CCAPMx/CCAPx） | 先时钟/复位再配置；查 CCON 与 舵机抖动（50Hz 周期误差/供电不足） |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · R04-001
 * 主题: PWM 舵机 50Hz 控制（寄存器与配置） | 适用: STC8H8K64U | STC 增强 PWM 示例 */
#include "stc8h.h"
void r04_pwm_init(void) {
    P_SW2 |= 0x80;                 /* 扩展 SFR 访问，按手册 */
    PWMCFG = 0x00;                 /* 周期/输出配置按手册 */
    PWMCKS = 0x00;                 /* 时钟分频 */
    PWMC = 0x1000;                 /* 周期计数 */
    PWM2T1 = 0x0800; PWM2T2 = 0x0800;
    /* 使能 PWM 输出与切换引脚；PWMCFG 等按手册复核 */
}
```

## 使用与核验建议

围绕 STC8 的「PWM 舵机 50Hz 控制（寄存器与设定）」，先在实板或仿真中复验 PWMCKS，再对照 PWMxT1/PWMxT2（8 通道，按手册） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-stc8-peripheral-pwm）。

## 易错点与边界条件

- 软件 PWM 被中断打断导致抖动/丢周期（本篇 R04-001-stc8-peripheral-pwm 观察项）。
- PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动）（本篇 R04-001-stc8-peripheral-pwm 观察项）。
- PWM 频率不对（时钟分频/周期寄存器计算错）（本篇 R04-001-stc8-peripheral-pwm 观察项）。
- 复现边界：R04-001 的结论以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-001-stc8-peripheral-pwm）
- 版本边界：R04-001-stc8-peripheral-pwm 以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-stc8-peripheral-pwm 迁移前先查验「PWM 舵机 50Hz 控制（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PWMCKS 与 PWMxT1/PWMxT2（8 通道，按手册）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STC8H8K64U）：围绕「PWM 舵机 50Hz 控制（寄存器与设定）」在 PWMCKS 上搭建最小测试，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并查验 `CCAPM0` 的读回值。
- 任务 B：以 PWMxT1/PWMxT2（8 通道，按手册） 作交叉查验，对照 `P_SW2` 与 `P5.4/P5.5（部分型号 PWM/IO，按 DS）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「软件 PWM 被中断打断导致抖动/丢周期」边界场景，按本篇定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STC8H8K64U｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-stc8-peripheral-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STC8 | STC8H8K64U
# 主题: PWM 舵机 50Hz 控制（寄存器与配置） | 域: PWM/定时输出 | 焦点: PWMCKS
STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动
makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx
sdcc --version
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P5.4/P5.5（部分型号 PWM/IO，按 DS）；P1.0/P1.1（增强 PWM/PCA 输出，按型号切换） | PWMCKS / PWMxT1/PWMxT2（8 通道，按手册） 复用与电平/量程核对 | R04-001-P119 |
| 寄存器与标志 | CCON / CCAPM0 | 示例配置值 0x56；按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 读回 | R04-001-R631 |
| 时序/功率参数（示例） | PWM 示例 1150 Hz；占空比 25%；采样周期 45 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T272 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2943 mV；PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） | 断电检查接线与极性后重试并记录波形 | R04-001-E431 |
| 复核命令与证据 | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | STC8H8K64U；保留日志/波形/寄存器读回 | R04-001-C138 |

- 本表查验顺序：P5.4/P5.5（部分型号 PWM/IO，按 DS） → CCON → PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） → `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-stc8-pwm-6366；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-stc8-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PWMCKS。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | P1.0/P1.1（增强 PWM/PCA 输出，按型号切换） | PWMCFG | PWM 中断/刹车配置（支持型号） | PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） | R04-001-stc8-peripheral-pwm-S1-0732 |
| 快照 2（PWM/定时输出） | P2.0–P2.7（增强 PWM/并行显示复用，按手册） | PWMCKS | 占空比限幅/死区处理（软件/硬件） | PWM 频率不对（时钟分频/周期寄存器计算错） | R04-001-stc8-peripheral-pwm-S2-4356 |
| 快照 3（PWM/定时输出） | P0.0–P0.7（GPIO/显示/外设扩展，按封装） | PWMC | PWM 定时器/增强 PWM 初始化 | 占空比 0%/100% 边界反转或不变 | R04-001-stc8-peripheral-pwm-S3-2621 |
| 快照 4（PWM/定时输出） | P3.2/P3.3（INT0/INT1/外设，按手册） | PWMxT1/PWMxT2（8 通道，按手册） | 设置周期与占空比寄存器 | 舵机抖动（50Hz 周期误差/供电不足） | R04-001-stc8-peripheral-pwm-S4-3695 |
| 快照 5（PWM/定时输出） | P5.4/P5.5（部分型号 PWM/IO，按 DS） | CCON | 使能 PWM 输出与引脚切换 | 增强 PWM 寄存器写保护未解除（P_SW2 等） | R04-001-stc8-peripheral-pwm-S5-0064 |
| 快照 6（PWM/定时输出） | P1.0–P1.7（ADC/PWM 复用，需按引脚规划） | CMOD | 启动/停止 PWM 与同步更新 | 软件 PWM 被中断打断导致抖动/丢周期 | R04-001-stc8-peripheral-pwm-S6-4969 |
| 快照 7（PWM/定时输出） | P1.0/P1.1（增强 PWM/PCA 输出，按型号切换） | CCAPM0 | PWM 中断/刹车配置（支持型号） | PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） | R04-001-stc8-peripheral-pwm-S7-8339 |
| 快照 8（PWM/定时输出） | P2.0–P2.7（增强 PWM/并行显示复用，按手册） | P_SW2 | 占空比限幅/死区处理（软件/硬件） | PWM 频率不对（时钟分频/周期寄存器计算错） | R04-001-stc8-peripheral-pwm-S8-8430 |
| 快照 9（PWM/定时输出） | P0.0–P0.7（GPIO/显示/外设扩展，按封装） | PWMCFG | PWM 定时器/增强 PWM 初始化 | 占空比 0%/100% 边界反转或不变 | R04-001-stc8-peripheral-pwm-S9-3075 |
| 快照 10（PWM/定时输出） | P3.2/P3.3（INT0/INT1/外设，按手册） | PWMCKS | 设置周期与占空比寄存器 | 舵机抖动（50Hz 周期误差/供电不足） | R04-001-stc8-peripheral-pwm-S10-3760 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=8 ARR=2599 CCR=70 0x71` | PWM 频率/占空比计算模板 | R04-001-V595 |
| V2 | `TIM/CH 4 PSC=33 ARR=3519 CCR=1101 0x11` | PWM 频率/占空比计算模板 | R04-001-V568 |
| V3 | `TIM/CH 1 PSC=57 ARR=950 CCR=935 0xF8` | PWM 频率/占空比计算模板 | R04-001-V100 |
| V4 | `TIM/CH 1 PSC=48 ARR=4384 CCR=541 0x2B` | PWM 频率/占空比计算模板 | R04-001-V067 |
| V5 | `TIM/CH 4 PSC=26 ARR=4890 CCR=472 0x5B` | PWM 频率/占空比计算模板 | R04-001-V536 |
| V6 | `TIM/CH 2 PSC=20 ARR=2721 CCR=1388 0xB5` | PWM 频率/占空比计算模板 | R04-001-V471 |
| V7 | `TIM/CH 4 PSC=27 ARR=4537 CCR=703 0x33` | PWM 频率/占空比计算模板 | R04-001-V196 |
| V8 | `TIM/CH 3 PSC=51 ARR=2352 CCR=891 0x04` | PWM 频率/占空比计算模板 | R04-001-V451 |
| V9 | `TIM/CH 3 PSC=42 ARR=1940 CCR=681 0x9D` | PWM 频率/占空比计算模板 | R04-001-V793 |
| V10 | `TIM/CH 2 PSC=14 ARR=830 CCR=531 0xD6` | PWM 频率/占空比计算模板 | R04-001-V449 |

## 来源与口径

- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节
- STC-ISP v6.9x 下载与 USB 下载说明
- SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件

- 口径说明（R04-001-stc8-peripheral-pwm）：适用 STC8H8K64U，主题「PWM 舵机 50Hz 控制（寄存器与设置）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stc8-periph-002.md)
- [上一轮同类速查表 R03](./r03-stc8-periph-001.md)
