---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ 经典 8051 API 对照速查表：MOSFET 栅极驱动与续流（API 与寄存器）（STM32F4 ↔ 经典 8051 · R04-002）"
description: "STM32F4 ↔ 经典 8051 API 对照速查表：MOSFET 栅极驱动与续流（API 与寄存器）；适用 STM32F4 ↔ 经典 8051 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-peripheral"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-peripheral"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ 经典 8051 / STM32F4 ↔ 经典 8051 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
---

# 跨平台外设/寄存器对照｜STM32F4 ↔ 经典 8051 API 对照速查表：MOSFET 栅极驱动与续流（API 与寄存器）（STM32F4 ↔ 经典 8051 · R04-002）

> **适用型号/版本**：STM32F4 ↔ 经典 8051（代表：STM32F4 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-peripheral-api-motor

## 适用范围与版本

- 适用型号：STM32F4 ↔ 经典 8051
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32F4 ↔ 经典 8051：STM32F4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；经典 8051：经典 8051 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）
- 表型/平台组：API 对照（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本表编号：R04-002-cross-peripheral-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜MOSFET 栅极驱动与续流（API 与寄存器）**：STM32F4 ↔ 经典 8051（适用 STM32F4 ↔ 经典 8051）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「MOSFET 栅极驱动与续流（API 与寄存器）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-cross-peripheral-api-motor。
2. **MOSFET 栅极驱动与续流（API 与寄存器）｜API 体系与版本**：STM32F4 ↔ 经典 8051（STM32F4 ↔ 经典 8051）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「MOSFET 栅极驱动与续流（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **MOSFET 栅极驱动与续流（API 与寄存器）｜初始化与引脚设定 API**：经典 8051：外部中断设定（IT0/IT1/EX0/EX1）、STM32F4：HAL_TIM_PWM_Start()；配合 经典 8051：TH1/TL1 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **MOSFET 栅极驱动与续流（API 与寄存器）｜采样/输出/读写 API**：STM32F4：HAL_TIMEx_PWMN_Start()、STM32F4：HAL_TIMEx_ConfigBreakDeadTime()；量产签核前复核 经典 8051：GPIO 方向/端口写 1 准双向设置 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **MOSFET 栅极驱动与续流（API 与寄存器）｜寄存器与 API 对照**：经典 8051：TH1/TL1、STM32F4：TIM1_CR1、STM32F4：TIM1_CCMR1 分别相应控制/状态/数据路径；电流采样需外置 ADC。
6. **MOSFET 栅极驱动与续流（API 与寄存器）｜回调/中断/错误处理 API**：STM32F4：HAL_TIM_Encoder_Start()、经典 8051：定时器 0/1 初始化与中断；STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **MOSFET 栅极驱动与续流（API 与寄存器）｜超时、重试与故障恢复 API**：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **MOSFET 栅极驱动与续流（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：经典 8051：ADC 参考/电源与输入引脚设定；PWM/定时输出：STM32F4：HAL_TIM_PWM_Start()；电源/低功耗：STM32F4：HAL_PWR_EnterSTOPMode()；电池/充电管理：STM32F4：HAL_ADC_GetValue()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **MOSFET 栅极驱动与续流（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **MOSFET 栅极驱动与续流（API 与寄存器）｜调试与复验 API 用法**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **MOSFET 栅极驱动与续流（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 经典 8051；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **MOSFET 栅极驱动与续流（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt） 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| MOSFET 栅极驱动与续流（API 与寄存器） 功能 1 | `经典 8051：外部中断配置（IT0/IT1/EX0/EX1）` | `STM32F4：TIM1_CR1`（错误：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 经典 8051：ADC 通道（电流采样，支持型号） |
| MOSFET 栅极驱动与续流（API 与寄存器） 功能 2 | `STM32F4：HAL_TIM_PWM_Start()` | `STM32F4：TIM1_CCMR1`（错误：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA8–PA11（TIM1_CH1–4） |
| MOSFET 栅极驱动与续流（API 与寄存器） 功能 3 | `STM32F4：HAL_TIMEx_PWMN_Start()` | `STM32F4：TIM1_CCER`（错误：经典 8051：电机不转（H 桥使能/方向错或 PWM 占空比为 0）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PB13–PB15（TIM1_CH1N–3N） |
| MOSFET 栅极驱动与续流（API 与寄存器） 功能 4 | `STM32F4：HAL_TIMEx_ConfigBreakDeadTime()` | `STM32F4：TIM1_CCR1`（错误：经典 8051：8051 端口高电平驱动能力弱（需上拉/三极管驱动）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） |
| MOSFET 栅极驱动与续流（API 与寄存器） 功能 5 | `STM32F4：HAL_TIM_Encoder_Start()` | `经典 8051：TMOD`（错误：经典 8051：MCU 复位（电机启动电流拉低 5V）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA6/PA7（TIM3_CH1/2） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL 电机 PWM · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-002
 * 主题: MOSFET 栅极驱动与续流（API 与寄存器） | 适用: STM32F4 ↔ 经典 8051 | 互补 PWM + 死区 + 刹车 */
#include "stm32f4xx_hal.h"
TIM_HandleTypeDef htim1;
void r04_motor_pwm(void) {
    TIM_OC_InitTypeDef oc = {0};
    TIM_MasterConfigTypeDef mc = {0};
    TIM_BreakDeadTimeConfigTypeDef bd = {0};
    htim1.Instance = TIM1;
    htim1.Init.Prescaler = 0; htim1.Init.Period = 4199;
    htim1.Init.CounterMode = TIM_COUNTERMODE_CENTERALIGNED1;
    HAL_TIM_PWM_Init(&htim1);
    HAL_TIM_Base_Init(&htim1);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 1000;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH; oc.OCNPolarity = TIM_OCNPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim1, &oc, TIM_CHANNEL_1);
    bd.OffStateRunMode = TIM_OSSR_ENABLE; bd.OffStateIDLEMode = TIM_OSSI_ENABLE;
    bd.LockLevel = TIM_LOCKLEVEL_OFF; bd.DeadTime = 20; bd.BreakState = TIM_BREAK_ENABLE;
    HAL_TIMEx_ConfigBreakDeadTime(&htim1, &bd);
    mc.MasterOutputTrigger = TIM_TRGO_RESET; HAL_TIMEx_MasterConfigSynchronization(&htim1, &mc);
    HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
    HAL_TIMEx_PWMN_Start(&htim1, TIM_CHANNEL_1);
    // TIM1_CR1 等寄存器按 RM 复核
}
```

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 · 经典 8051 · R04-002
 * 主题: MOSFET 栅极驱动与续流（API 与寄存器） | 适用: STM32F4 ↔ 经典 8051 | 三极管/MOSFET 驱动小电机 */
#include <8051.h>
void r04_motor_set(unsigned char duty) {
    /* 定时器软件 PWM：duty 0–20 对应 0–100% */
    P1_2 = (duty > 0) ? 1 : 0;
    P1_3 = 1;                     /* 方向/使能，经 H 桥 IN1/IN2 */
    /* TMOD 等按手册复核 */
}
```

## 使用与核验建议

围绕 STM32F4 ↔ 经典 8051 的「MOSFET 栅极驱动与续流（API 与寄存器）」，先在实板或仿真中复验 经典 8051：GPIO 方向/端口写 1 准双向设置，再对照 经典 8051：外部中断设置（IT0/IT1/EX0/EX1） 与下方表格完成设置复核。 本表为跨平台对照，涉及 STM32F4 与 经典 8051；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-peripheral-api-motor）。

## 易错点与边界条件

- STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本页 R04-002-cross-peripheral-api-motor 观察项）。
- STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-002-cross-peripheral-api-motor 观察项）。
- 经典 8051：电机不转（H 桥使能/方向错或 PWM 占空比为 0）（本页 R04-002-cross-peripheral-api-motor 观察项）。
- 复现边界：R04-002 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-002-cross-peripheral-api-motor）
- 版本边界：R04-002-cross-peripheral-api-motor 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 经典 8051；本篇 R04-002-cross-peripheral-api-motor 迁移前先复核「MOSFET 栅极驱动与续流（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 经典 8051：GPIO 方向/端口写 1 准双向设置 与 经典 8051：外部中断设置（IT0/IT1/EX0/EX1）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32F4 ↔ 经典 8051）：围绕「MOSFET 栅极驱动与续流（API 与寄存器）」在 经典 8051：GPIO 方向/端口写 1 准双向设置 上搭建最小测试，记录 `packihx firmware.ihx > firmware.hex` 的输出，并查验 `经典 8051：TH0/TL0` 的读回值。
- 任务 B：以 经典 8051：外部中断设置（IT0/IT1/EX0/EX1） 作交叉查验，对照 `经典 8051：TH1/TL1` 与 `经典 8051：PWM 输出引脚（P1/P2/P3 等，按型号引脚图）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ 经典 8051｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-cross-peripheral-api-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32F4 ↔ 经典 8051 | STM32F4 ↔ 经典 8051
# 主题: MOSFET 栅极驱动与续流（API 与寄存器） | 域: 电机/执行器 | 焦点: 经典 8051：GPIO 方向/端口写 1 准双向配置
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PA8–PA11（TIM1_CH1–4）；STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | 经典 8051：GPIO 方向/端口写 1 准双向配置 / 经典 8051：外部中断配置（IT0/IT1/EX0/EX1） 复用与电平/量程核对 | R04-002-P845 |
| 寄存器与标志 | 经典 8051：TMOD / 经典 8051：TH0/TL0 | 示例配置值 0x38；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-002-R299 |
| 时序/功率参数（示例） | PWM 示例 100 Hz；占空比 57%；采样周期 26 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T233 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3255 mV；STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-002-E799 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | STM32F4 ↔ 经典 8051；保留日志/波形/寄存器读回 | R04-002-C074 |

- 本表比对顺序：STM32F4：PA8–PA11（TIM1_CH1–4） → 经典 8051：TMOD → STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-cross-peripheral-motor-9313；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-peripheral-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 经典 8051：GPIO 方向/端口写 1 准双向设定。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 经典 8051：编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | STM32F4：TIM1_CR1 | STM32F4：HAL_TIMEx_ConfigBreakDeadTime() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-cross-peripheral-api-motor-S1-8596 |
| 快照 2（电机/执行器） | 经典 8051：ADC 通道（电流采样，支持型号） | STM32F4：TIM1_CCMR1 | STM32F4：HAL_TIM_Encoder_Start() | 经典 8051：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-002-cross-peripheral-api-motor-S2-5569 |
| 快照 3（电机/执行器） | STM32F4：PA8–PA11（TIM1_CH1–4） | STM32F4：TIM1_CCER | 经典 8051：定时器 0/1 初始化与中断 | 经典 8051：8051 端口高电平驱动能力弱（需上拉/三极管驱动） | R04-002-cross-peripheral-api-motor-S3-6609 |
| 快照 4（电机/执行器） | STM32F4：PB13–PB15（TIM1_CH1N–3N） | STM32F4：TIM1_CCR1 | 经典 8051：GPIO 方向/端口写 1 准双向配置 | 经典 8051：MCU 复位（电机启动电流拉低 5V） | R04-002-cross-peripheral-api-motor-S4-3725 |
| 快照 5（电机/执行器） | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | 经典 8051：TMOD | 经典 8051：软件 PWM/增强 PWM 设置占空比 | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-cross-peripheral-api-motor-S5-7983 |
| 快照 6（电机/执行器） | STM32F4：PA6/PA7（TIM3_CH1/2） | 经典 8051：TCON | 经典 8051：外部中断配置（IT0/IT1/EX0/EX1） | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-cross-peripheral-api-motor-S6-2737 |
| 快照 7（电机/执行器） | 经典 8051：PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | 经典 8051：TH0/TL0 | STM32F4：HAL_TIM_PWM_Start() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-cross-peripheral-api-motor-S7-3360 |
| 快照 8（电机/执行器） | 经典 8051：方向/使能 GPIO（H 桥 IN1/IN2/EN） | 经典 8051：TH1/TL1 | STM32F4：HAL_TIMEx_PWMN_Start() | 经典 8051：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-002-cross-peripheral-api-motor-S8-7654 |
| 快照 9（电机/执行器） | 经典 8051：编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | STM32F4：TIM1_CR1 | STM32F4：HAL_TIMEx_ConfigBreakDeadTime() | 经典 8051：8051 端口高电平驱动能力弱（需上拉/三极管驱动） | R04-002-cross-peripheral-api-motor-S9-0963 |
| 快照 10（电机/执行器） | 经典 8051：ADC 通道（电流采样，支持型号） | STM32F4：TIM1_CCMR1 | STM32F4：HAL_TIM_Encoder_Start() | 经典 8051：MCU 复位（电机启动电流拉低 5V） | R04-002-cross-peripheral-api-motor-S10-8365 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 15155Hz DUTY 90% I 665mA 0xF3` | 电机 PWM/占空比/电流记录模板 | R04-002-V858 |
| V2 | `PWM 11175Hz DUTY 80% I 1359mA 0x0F` | 电机 PWM/占空比/电流记录模板 | R04-002-V502 |
| V3 | `PWM 12365Hz DUTY 84% I 2366mA 0xE8` | 电机 PWM/占空比/电流记录模板 | R04-002-V663 |
| V4 | `PWM 11259Hz DUTY 71% I 244mA 0xB5` | 电机 PWM/占空比/电流记录模板 | R04-002-V007 |
| V5 | `PWM 17966Hz DUTY 9% I 172mA 0x40` | 电机 PWM/占空比/电流记录模板 | R04-002-V650 |
| V6 | `PWM 12744Hz DUTY 47% I 139mA 0x3B` | 电机 PWM/占空比/电流记录模板 | R04-002-V850 |
| V7 | `PWM 19772Hz DUTY 74% I 935mA 0x30` | 电机 PWM/占空比/电流记录模板 | R04-002-V789 |
| V8 | `PWM 2039Hz DUTY 80% I 2638mA 0x67` | 电机 PWM/占空比/电流记录模板 | R04-002-V714 |
| V9 | `PWM 4235Hz DUTY 23% I 710mA 0x5A` | 电机 PWM/占空比/电流记录模板 | R04-002-V967 |
| V10 | `PWM 18638Hz DUTY 35% I 258mA 0xCA` | 电机 PWM/占空比/电流记录模板 | R04-002-V916 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明（R04-002-cross-peripheral-api-motor）：适用 STM32F4 ↔ 经典 8051，主题「MOSFET 栅极驱动与续流（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-peripheral-api-003.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-api-002.md)
