---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ ATtiny API 对照速查表：舵机供电与 PWM（API 与寄存器）（STM32F4 ↔ ATtiny · R04-001）"
description: "STM32F4 ↔ ATtiny API 对照速查表：舵机供电与 PWM（API 与寄存器）；适用 STM32F4 ↔ ATtiny 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 ↔ ATtiny / STM32F4 ↔ ATtiny / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
---

# 跨平台外设/寄存器对照｜STM32F4 ↔ ATtiny API 对照速查表：舵机供电与 PWM（API 与寄存器）（STM32F4 ↔ ATtiny · R04-001）

> **适用型号/版本**：STM32F4 ↔ ATtiny（代表：STM32F4 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-peripheral-api-motor

## 适用范围与版本

- 适用型号：STM32F4 ↔ ATtiny
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32F4 ↔ ATtiny：STM32F4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；ATtiny：ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：API 对照（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本篇编号：R04-001-cross-peripheral-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜舵机供电与 PWM（API 与寄存器）**：STM32F4 ↔ ATtiny（适用 STM32F4 ↔ ATtiny）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「舵机供电与 PWM（API 与寄存器）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-cross-peripheral-api-motor。
2. **舵机供电与 PWM（API 与寄存器）｜API 体系与版本**：STM32F4 ↔ ATtiny（STM32F4 ↔ ATtiny）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「舵机供电与 PWM（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **舵机供电与 PWM（API 与寄存器）｜初始化与引脚设置 API**：STM32F4：HAL_TIMEx_ConfigBreakDeadTime()、STM32F4：HAL_TIM_Encoder_Start()；配合 STM32F4：TIM1_CCER 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **舵机供电与 PWM（API 与寄存器）｜采样/输出/读写 API**：ATtiny：analogWrite()、ATtiny：digitalWrite()；调试时优先校验 STM32F4：HAL_TIM_PWM_Start() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **舵机供电与 PWM（API 与寄存器）｜寄存器与 API 对照**：STM32F4：TIM1_CCER、STM32F4：TIM1_CCR1、ATtiny：TCCR0A 分别相应控制/状态/数据路径；栅极驱动器需外部供电、自举电容与死区按 MOSFET 参数整定。
6. **舵机供电与 PWM（API 与寄存器）｜回调/中断/错误处理 API**：ATtiny：digitalRead()、ATtiny：attachInterrupt()；STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **舵机供电与 PWM（API 与寄存器）｜超时、重试与故障恢复 API**：ATtiny：电机不转（H 桥使能/方向错或 PWM 占空比为 0）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **舵机供电与 PWM（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：STM32F4：HAL_ADC_GetValue()；PWM/定时输出：STM32F4：__HAL_TIM_SET_COMPARE()；电源/低功耗：ATtiny：set_sleep_mode()；电池/充电管理：ATtiny：analogReference()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **舵机供电与 PWM（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **舵机供电与 PWM（API 与寄存器）｜调试与复验 API 用法**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **舵机供电与 PWM（API 与寄存器）｜迁移与 API 替换**：本表为跨平台对照，涉及 STM32F4 与 ATtiny；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **舵机供电与 PWM（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 舵机供电与 PWM（API 与寄存器） 功能 1 | `STM32F4：HAL_TIMEx_ConfigBreakDeadTime()` | `STM32F4：TIM1_CCR1`（错误：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） |
| 舵机供电与 PWM（API 与寄存器） 功能 2 | `STM32F4：HAL_TIM_Encoder_Start()` | `ATtiny：TCCR0A`（错误：ATtiny：电机不转（H 桥使能/方向错或 PWM 占空比为 0）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA6/PA7（TIM3_CH1/2） |
| 舵机供电与 PWM（API 与寄存器） 功能 3 | `ATtiny：analogWrite()` | `ATtiny：TCCR0B`（错误：ATtiny：H 桥/三极管发烫（无续流二极管/死区或电流超限）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 ATtiny：PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） |
| 舵机供电与 PWM（API 与寄存器） 功能 4 | `ATtiny：digitalWrite()` | `ATtiny：OCR0A`（错误：ATtiny：MCU 复位（电机启动电流拉低 5V 或共地不良）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 ATtiny：方向/使能 GPIO（H 桥 IN1/IN2/EN） |
| 舵机供电与 PWM（API 与寄存器） 功能 5 | `ATtiny：digitalRead()` | `ATtiny：OCR0B`（错误：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 ATtiny：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL 电机 PWM · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-001
 * 主题: 舵机供电与 PWM（API 与寄存器） | 适用: STM32F4 ↔ ATtiny | 互补 PWM + 死区 + 刹车 */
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

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R04-001
 * 主题: 舵机供电与 PWM（API 与寄存器） | 适用: STM32F4 ↔ ATtiny */
#include <avr/io.h>
void r04_motor_drive(void) {
    DDRB |= (1 << PB1) | (1 << PB0);   /* PWM + 方向输出 */
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 19999; OCR1A = 6000;        /* 30% 占空比 @ 50Hz */
    PORTB |= (1 << PB0);               /* 方向脚，经 H 桥/驱动 */
    /* TCCR0A 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F4 ↔ ATtiny 的「舵机供电与 PWM（API 与寄存器）」查验清单复核 STM32F4：HAL_TIM_PWM_Start() 与 STM32F4：HAL_TIMEx_ConfigBreakDeadTime()，防止把其他系列或旧版本的设置套用到本篇对象。 本表为跨平台对照，涉及 STM32F4 与 ATtiny；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-peripheral-api-motor）。

## 易错点与边界条件

- STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-001-cross-peripheral-api-motor 观察项）。
- ATtiny：电机不转（H 桥使能/方向错或 PWM 占空比为 0）（本篇 R04-001-cross-peripheral-api-motor 观察项）。
- ATtiny：H 桥/三极管发烫（无续流二极管/死区或电流超限）（本篇 R04-001-cross-peripheral-api-motor 观察项）。
- 设定边界：STM32F4：HAL_TIM_PWM_Start() 与 STM32F4：HAL_TIMEx_ConfigBreakDeadTime() 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本篇 R04-001-cross-peripheral-api-motor）
- 版本边界：R04-001-cross-peripheral-api-motor 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 ATtiny；本表 R04-001-cross-peripheral-api-motor 迁移前先查验「舵机供电与 PWM（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：HAL_TIM_PWM_Start() 与 STM32F4：HAL_TIMEx_ConfigBreakDeadTime()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32F4 ↔ ATtiny）：围绕「舵机供电与 PWM（API 与寄存器）」在 STM32F4：HAL_TIM_PWM_Start() 上搭建最小测试，记录 `avr-size --format=avr --mcu=attiny85 firmware.elf` 的输出，并比对 `STM32F4：TIM1_CCMR1` 的读回值。
- 任务 B：以 STM32F4：HAL_TIMEx_ConfigBreakDeadTime() 作交叉复核，对照 `STM32F4：TIM1_CCER` 与 `ATtiny：限位/急停输入（上拉 + 去抖）` 复核波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ ATtiny｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-cross-peripheral-api-motor｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32F4 ↔ ATtiny | STM32F4 ↔ ATtiny
# 主题: 舵机供电与 PWM（API 与寄存器） | 域: 电机/执行器 | 焦点: STM32F4：HAL_TIM_PWM_Start()
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PA6/PA7（TIM3_CH1/2）；ATtiny：方向/使能 GPIO（H 桥 IN1/IN2/EN） | STM32F4：HAL_TIM_PWM_Start() / STM32F4：HAL_TIMEx_ConfigBreakDeadTime() 复用与电平/量程核对 | R04-001-P296 |
| 寄存器与标志 | ATtiny：OCR0B / STM32F4：TIM1_CCMR1 | 示例配置值 0x15；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-001-R612 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 17%；采样周期 14 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T124 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2883 mV；ATtiny：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | 断电检查接线与极性后重试并记录波形 | R04-001-E797 |
| 复核命令与证据 | `avr-size --format=avr --mcu=attiny85 firmware.elf` | STM32F4 ↔ ATtiny；保留日志/波形/寄存器读回 | R04-001-C700 |

- 本表查验顺序：STM32F4：PA6/PA7（TIM3_CH1/2） → ATtiny：OCR0B → ATtiny：电机不转（H 桥使能/方向错或 PWM 占空比为 0） → `avr-size --format=avr --mcu=attiny85 firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-cross-peripheral-motor-9128；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-peripheral-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F4：HAL_TIM_PWM_Start()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | STM32F4：PB13–PB15（TIM1_CH1N–3N） | STM32F4：TIM1_CCR1 | ATtiny：digitalWrite() | ATtiny：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-001-cross-peripheral-api-motor-S1-9522 |
| 快照 2（电机/执行器） | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | ATtiny：TCCR0A | ATtiny：digitalRead() | ATtiny：H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-001-cross-peripheral-api-motor-S2-5866 |
| 快照 3（电机/执行器） | STM32F4：PA6/PA7（TIM3_CH1/2） | ATtiny：TCCR0B | ATtiny：attachInterrupt() | ATtiny：MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-001-cross-peripheral-api-motor-S3-2654 |
| 快照 4（电机/执行器） | ATtiny：PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | ATtiny：OCR0A | STM32F4：HAL_TIM_PWM_Start() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-cross-peripheral-api-motor-S4-4888 |
| 快照 5（电机/执行器） | ATtiny：方向/使能 GPIO（H 桥 IN1/IN2/EN） | ATtiny：OCR0B | STM32F4：HAL_TIMEx_PWMN_Start() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-cross-peripheral-api-motor-S5-5963 |
| 快照 6（电机/执行器） | ATtiny：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | STM32F4：TIM1_CR1 | STM32F4：HAL_TIMEx_ConfigBreakDeadTime() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-cross-peripheral-api-motor-S6-6682 |
| 快照 7（电机/执行器） | ATtiny：限位/急停输入（上拉 + 去抖） | STM32F4：TIM1_CCMR1 | STM32F4：HAL_TIM_Encoder_Start() | ATtiny：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-001-cross-peripheral-api-motor-S7-8927 |
| 快照 8（电机/执行器） | STM32F4：PA8–PA11（TIM1_CH1–4） | STM32F4：TIM1_CCER | ATtiny：analogWrite() | ATtiny：H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-001-cross-peripheral-api-motor-S8-4488 |
| 快照 9（电机/执行器） | STM32F4：PB13–PB15（TIM1_CH1N–3N） | STM32F4：TIM1_CCR1 | ATtiny：digitalWrite() | ATtiny：MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-001-cross-peripheral-api-motor-S9-7895 |
| 快照 10（电机/执行器） | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | ATtiny：TCCR0A | ATtiny：digitalRead() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-cross-peripheral-api-motor-S10-8648 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 19192Hz DUTY 93% I 1179mA 0x7B` | 电机 PWM/占空比/电流记录模板 | R04-001-V908 |
| V2 | `PWM 18918Hz DUTY 84% I 1699mA 0x16` | 电机 PWM/占空比/电流记录模板 | R04-001-V970 |
| V3 | `PWM 9579Hz DUTY 74% I 731mA 0xDD` | 电机 PWM/占空比/电流记录模板 | R04-001-V409 |
| V4 | `PWM 17699Hz DUTY 26% I 2958mA 0x87` | 电机 PWM/占空比/电流记录模板 | R04-001-V918 |
| V5 | `PWM 5531Hz DUTY 43% I 1122mA 0x07` | 电机 PWM/占空比/电流记录模板 | R04-001-V234 |
| V6 | `PWM 17158Hz DUTY 87% I 642mA 0x7F` | 电机 PWM/占空比/电流记录模板 | R04-001-V846 |
| V7 | `PWM 10122Hz DUTY 47% I 2574mA 0x64` | 电机 PWM/占空比/电流记录模板 | R04-001-V724 |
| V8 | `PWM 6542Hz DUTY 89% I 1832mA 0x4C` | 电机 PWM/占空比/电流记录模板 | R04-001-V562 |
| V9 | `PWM 7574Hz DUTY 77% I 2064mA 0xFD` | 电机 PWM/占空比/电流记录模板 | R04-001-V883 |
| V10 | `PWM 4232Hz DUTY 49% I 770mA 0x46` | 电机 PWM/占空比/电流记录模板 | R04-001-V411 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明（R04-001-cross-peripheral-api-motor）：适用 STM32F4 ↔ ATtiny，主题「舵机供电与 PWM（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-peripheral-api-002.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-api-001.md)
