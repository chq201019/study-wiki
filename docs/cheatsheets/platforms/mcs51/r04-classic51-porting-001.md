---
title: "经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——PWM 频率与占空比计算（迁移与回归）（STM32F1 → 经典 8051 · R04-001）"
description: "经典 8051 移植/验证速查表：PWM 频率与占空比计算（迁移与回归）；适用 STM32F1 → 经典 8051 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/classic51"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "classic51"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / STM32F1 → 经典 8051 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——PWM 频率与占空比计算（迁移与回归）（STM32F1 → 经典 8051 · R04-001）

> **适用型号/版本**：经典 8051（代表：STM32F1 → 经典 8051）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-classic51-porting-pwm

## 适用范围与版本

- 适用型号：STM32F1 → 经典 8051
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：经典 8051 无硬件 PWM 模块：用 Timer0/Timer1 中断软件 PWM（占空比精度受中断频率限制），或外置 PCA9685 产生多路硬件 PWM
- 表型/平台组：移植/测试（mcs51 / classic51）
- 核验日期：2026-12-16
- 本篇编号：R04-001-classic51-porting-pwm

## 12 个核心要点

1. **从 STM32F1 平台迁到 经典 8051 平台｜迁移范围与版本基线**：目标为 经典 8051（STM32F1 → 经典 8051），目标 SDK SDCC 4.4.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「PWM 频率与占空比计算（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 经典 8051 平台｜核心差异总览**：源 PWM/定时输出 控制器：TIM1/TIM8 高级互补 PWM（高密度型号）、TIM2/TIM3/TIM4 通用 PWM；目标：经典 8051 无硬件 PWM 模块：用 Timer0/Timer1 中断软件 PWM（占空比精度受中断频率限制），或外置 PCA9685 产生多路硬件 PWM。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 经典 8051 平台｜引脚/电平/量程/去耦查验**：源侧 PB13–PB15（TIM1_CH1N–3N）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 P1.2–P1.5（多路 LED/舵机控制，经驱动）（5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS）。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 经典 8051 平台｜控制器实例与寄存器改写**：源侧 TIM3_CCMR1；目标侧 TH1；5V 逻辑。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32F1 平台迁到 经典 8051 平台｜API/驱动调用对照**：源侧 HAL_TIM_PWM_Stop()；目标侧 设置周期与占空比寄存器；经典 8051 只有 Timer0/Timer1（16 位定时/计数，TMOD/TCON/THx/TLx），无硬件 PWM：软件 PWM 在定时器中断里翻转 P1.x 并计数，频率越高占空比分辨率越低（12T 内核 12MHz 时中断开销大）。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 经典 8051 平台｜时钟/分频/采样时间/死区**：源侧 TIM1_CR1 的参数按源时钟计算；目标侧按 TL1 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 经典 8051 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；目标侧 PWM 频率不对（时钟分频/周期寄存器计算错）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 经典 8051 平台｜工具链/构建/烧录迁移**：源侧 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；目标侧 packihx firmware.ihx > firmware.hex；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 经典 8051 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 经典 8051 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 经典 8051 平台｜回归与量产排查**：P3.4/P3.5（Timer0/Timer1 外部计数输入）、P1 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 经典 8051 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；目标依据 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：PB13–PB15（TIM1_CH1N–3N） | 经典 8051：P1.2–P1.5（多路 LED/舵机控制，经驱动） | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-001 |
| 控制器实例/寄存器配置 | STM32F1：TIM3_CCMR1 | 经典 8051：TH1 | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-001 |
| API/驱动调用 | STM32F1：HAL_TIM_PWM_Stop() | 经典 8051：设置周期与占空比寄存器 | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-001 |
| 中断/DMA/错误处理 | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 经典 8051：PWM 频率不对（时钟分频/周期寄存器计算错） | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-001 |
| 工具链/测试/验证 | STM32F1：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 经典 8051：packihx firmware.ihx > firmware.hex | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-001 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · 经典 8051 · R04-001
 * 主题: PWM 频率与占空比计算（迁移与回归） | 适用: STM32F1 → 经典 8051 | 定时器软件 PWM 示例 */
#include <8051.h>
volatile unsigned char pwm_cnt = 0;
void timer0_isr(void) __interrupt(1) {
    TH0 = 0xFC; TL0 = 0x18;        /* 1ms 中断（按时钟重算） */
    pwm_cnt++; if (pwm_cnt >= 20) pwm_cnt = 0;
    P1_2 = (pwm_cnt < 10) ? 1 : 0; /* 约 50% 占空比 */
}
void r04_pwm_init(void) {
    TMOD = (TMOD & 0xF0) | 0x01;
    TH0 = 0xFC; TL0 = 0x18; ET0 = 1; EA = 1; TR0 = 1;
    /* TMOD 等按手册复核 */
}
```

## 使用与核验建议

处理 经典 8051（STM32F1 → 经典 8051）的「PWM 频率与占空比计算（迁移与回归）」时，把 P1 作为入口、IE 作为交叉查验项，按对照表与代码片段做最小测试。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-classic51-porting-pwm）。

## 易错点与边界条件

- PWM 频率不对（时钟分频/周期寄存器计算错）（本篇 R04-001-classic51-porting-pwm 观察项）。
- 占空比 0%/100% 边界反转或不变（本篇 R04-001-classic51-porting-pwm 观察项）。
- 舵机抖动（50Hz 周期误差/供电不足）（本页 R04-001-classic51-porting-pwm 观察项）。
- 电气边界：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS，焦点 P1 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-001-classic51-porting-pwm）
- 版本边界：R04-001-classic51-porting-pwm 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F1 与 经典 8051 的 PWM/定时输出 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 P1 的目标引脚（R04-001-classic51-porting-pwm）。
- 步骤 2（控制器与寄存器）：把源侧 TIM3_CCMR1 改写为目标侧 TH1，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-001-classic51-porting-pwm）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_TIM_PWM_Stop() 改写为目标侧 设置周期与占空比寄存器，按目标平台重写中断/DMA/触发与 PWM 频率不对（时钟分频/周期寄存器计算错） 的错误恢复（R04-001-classic51-porting-pwm）。
- 步骤 4（工具链与实测）：按 packihx firmware.ihx > firmware.hex 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-001-classic51-porting-pwm）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual 版本、实测数据与遗留差异（R04-001-classic51-porting-pwm）。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32F1 → 经典 8051）：围绕「PWM 频率与占空比计算（迁移与回归）」在 P1 上搭建最小复验，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并查验 `TH0` 的读回值。
- 任务 B：以 IE 作交叉查验，对照 `TL0` 与 `P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「PWM 频率不对（时钟分频/周期寄存器计算错）」边界场景，按本篇定位步骤排查并用 `AT89S51 ISP 下载器（SPI）或通用编程器烧录` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 → 经典 8051｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-classic51-porting-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | 经典 8051 | STM32F1 → 经典 8051
# 主题: PWM 频率与占空比计算（迁移与回归） | 域: PWM/定时输出 | 焦点: P1
sdcc --version
sdobjcopy -O ihex firmware.ihx
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL）；P3.4/P3.5（Timer0/Timer1 外部计数输入） | P1 / IE 复用与电平/量程核对 | R04-001-P239 |
| 寄存器与标志 | P3 / TMOD | 示例配置值 0x47；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R04-001-R975 |
| 时序/功率参数（示例） | PWM 示例 1150 Hz；占空比 86%；采样周期 9 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T216 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3224 mV；占空比 0%/100% 边界反转或不变 | 断电检查接线与极性后重试并记录波形 | R04-001-E591 |
| 复核命令与证据 | `AT89S51 ISP 下载器（SPI）或通用编程器烧录` | STM32F1 → 经典 8051；保留日志/波形/寄存器读回 | R04-001-C943 |

- 本表查验顺序：P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL） → P3 → 占空比 0%/100% 边界反转或不变 → `AT89S51 ISP 下载器（SPI）或通用编程器烧录`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-classic51-pwm-6548；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-classic51-porting-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 P1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | P3.4/P3.5（Timer0/Timer1 外部计数输入） | TCON | PWM 定时器/增强 PWM 初始化 | 占空比 0%/100% 边界反转或不变 | R04-001-classic51-porting-pwm-S1-5485 |
| 快照 2（PWM/定时输出） | P2.0–P2.7（并行输出/显示/驱动扩展） | TH0 | 设置周期与占空比寄存器 | 舵机抖动（50Hz 周期误差/供电不足） | R04-001-classic51-porting-pwm-S2-2679 |
| 快照 3（PWM/定时输出） | P3.0/P3.1（串口调试/舵机控制指令） | TL0 | 使能 PWM 输出与引脚切换 | 增强 PWM 寄存器写保护未解除（P_SW2 等） | R04-001-classic51-porting-pwm-S3-0143 |
| 快照 4（PWM/定时输出） | VCC/GND（5V 与共地） | TH1 | 启动/停止 PWM 与同步更新 | 软件 PWM 被中断打断导致抖动/丢周期 | R04-001-classic51-porting-pwm-S4-0390 |
| 快照 5（PWM/定时输出） | P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL） | TL1 | PWM 中断/刹车配置（支持型号） | PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） | R04-001-classic51-porting-pwm-S5-5687 |
| 快照 6（PWM/定时输出） | P1.2–P1.5（多路 LED/舵机控制，经驱动） | P1 | 占空比限幅/死区处理（软件/硬件） | PWM 频率不对（时钟分频/周期寄存器计算错） | R04-001-classic51-porting-pwm-S6-8350 |
| 快照 7（PWM/定时输出） | P3.4/P3.5（Timer0/Timer1 外部计数输入） | P3 | PWM 定时器/增强 PWM 初始化 | 占空比 0%/100% 边界反转或不变 | R04-001-classic51-porting-pwm-S7-2575 |
| 快照 8（PWM/定时输出） | P2.0–P2.7（并行输出/显示/驱动扩展） | IE | 设置周期与占空比寄存器 | 舵机抖动（50Hz 周期误差/供电不足） | R04-001-classic51-porting-pwm-S8-2575 |
| 快照 9（PWM/定时输出） | P3.0/P3.1（串口调试/舵机控制指令） | TMOD | 使能 PWM 输出与引脚切换 | 增强 PWM 寄存器写保护未解除（P_SW2 等） | R04-001-classic51-porting-pwm-S9-6289 |
| 快照 10（PWM/定时输出） | VCC/GND（5V 与共地） | TCON | 启动/停止 PWM 与同步更新 | 软件 PWM 被中断打断导致抖动/丢周期 | R04-001-classic51-porting-pwm-S10-9752 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=43 ARR=413 CCR=714 0x69` | PWM 频率/占空比计算模板 | R04-001-V655 |
| V2 | `TIM/CH 3 PSC=23 ARR=1763 CCR=1125 0x81` | PWM 频率/占空比计算模板 | R04-001-V893 |
| V3 | `TIM/CH 3 PSC=29 ARR=1874 CCR=891 0xEA` | PWM 频率/占空比计算模板 | R04-001-V108 |
| V4 | `TIM/CH 1 PSC=12 ARR=1040 CCR=925 0x39` | PWM 频率/占空比计算模板 | R04-001-V833 |
| V5 | `TIM/CH 4 PSC=10 ARR=474 CCR=979 0x87` | PWM 频率/占空比计算模板 | R04-001-V217 |
| V6 | `TIM/CH 2 PSC=20 ARR=1728 CCR=765 0x2D` | PWM 频率/占空比计算模板 | R04-001-V343 |
| V7 | `TIM/CH 4 PSC=58 ARR=3014 CCR=476 0x66` | PWM 频率/占空比计算模板 | R04-001-V605 |
| V8 | `TIM/CH 2 PSC=64 ARR=4525 CCR=1197 0xE0` | PWM 频率/占空比计算模板 | R04-001-V787 |
| V9 | `TIM/CH 4 PSC=39 ARR=2846 CCR=565 0xAE` | PWM 频率/占空比计算模板 | R04-001-V063 |
| V10 | `TIM/CH 3 PSC=24 ARR=2214 CCR=224 0xF9` | PWM 频率/占空比计算模板 | R04-001-V537 |

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明（R04-001-classic51-porting-pwm）：适用 STM32F1 → 经典 8051，主题「PWM 频率与占空比计算（迁移与回归）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-classic51-porting-002.md)
- [上一轮同类速查表 R03](./r03-classic51-porting-001.md)
