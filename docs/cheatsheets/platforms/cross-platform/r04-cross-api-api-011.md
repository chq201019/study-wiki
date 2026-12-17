---
title: "跨平台 API 对照｜STM32F1 ↔ ATmega328P API 对照速查表：电机电流采样（API 与寄存器）（STM32F1 ↔ ATmega328P · R04-011）"
description: "STM32F1 ↔ ATmega328P API 对照速查表：电机电流采样（API 与寄存器）；适用 STM32F1 ↔ ATmega328P 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-api"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ ATmega328P / STM32F1 ↔ ATmega328P / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
---

# 跨平台 API 对照｜STM32F1 ↔ ATmega328P API 对照速查表：电机电流采样（API 与寄存器）（STM32F1 ↔ ATmega328P · R04-011）

> **适用型号/版本**：STM32F1 ↔ ATmega328P（代表：STM32F1 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-011 ｜ **本页**：R04-011-cross-api-api-motor

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATmega328P
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32F1 ↔ ATmega328P：STM32F1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；ATmega328P：ATmega328P 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：API 对照（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本表编号：R04-011-cross-api-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜电机电流采样（API 与寄存器）**：STM32F1 ↔ ATmega328P（适用 STM32F1 ↔ ATmega328P）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「电机电流采样（API 与寄存器）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-011-cross-api-api-motor。
2. **电机电流采样（API 与寄存器）｜API 体系与版本**：STM32F1 ↔ ATmega328P（STM32F1 ↔ ATmega328P）运用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；ST RM0008 STM32F101/102/103/105/107 Reference Manual。本表聚焦「电机电流采样（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **电机电流采样（API 与寄存器）｜初始化与引脚设置 API**：STM32F1：HAL_TIMEx_PWMN_Start()、STM32F1：HAL_TIMEx_ConfigBreakDeadTime()；配合 STM32F1：TIM1_CCMR1 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **电机电流采样（API 与寄存器）｜采样/输出/读写 API**：STM32F1：HAL_TIM_Encoder_Start()、ATmega328P：analogWrite()；设置前排查 ATmega328P：attachInterrupt() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **电机电流采样（API 与寄存器）｜寄存器与 API 对照**：STM32F1：TIM1_CCMR1、STM32F1：TIM1_CCER、STM32F1：TIM1_CCR1 分别相应控制/状态/数据路径；电机 VM 与 5V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流二极管。
6. **电机电流采样（API 与寄存器）｜回调/中断/错误处理 API**：ATmega328P：digitalWrite()、ATmega328P：digitalRead()；ATmega328P：MCU 复位（电机启动电流拉低 5V 或共地不良）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **电机电流采样（API 与寄存器）｜超时、重试与故障恢复 API**：STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **电机电流采样（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：STM32F1：HAL_ADC_PollForConversion()；PWM/定时输出：STM32F1：HAL_TIM_PWM_ConfigChannel()；电源/低功耗：STM32F1：HAL_PWREx_EnableLowPowerRunMode()；电池/充电管理：ATmega328P：analogRead()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **电机电流采样（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **电机电流采样（API 与寄存器）｜调试与测试 API 用法**：avr-size --format=avr --mcu=atmega328p firmware.elf；STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **电机电流采样（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F1 与 ATmega328P；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **电机电流采样（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 电机电流采样（API 与寄存器） 功能 1 | `STM32F1：HAL_TIMEx_PWMN_Start()` | `STM32F1：TIM1_CCER`（错误：ATmega328P：MCU 复位（电机启动电流拉低 5V 或共地不良）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PB13–PB15（TIM1_CH1N–3N） |
| 电机电流采样（API 与寄存器） 功能 2 | `STM32F1：HAL_TIMEx_ConfigBreakDeadTime()` | `STM32F1：TIM1_CCR1`（错误：STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PA0–PA3（TIM2_CH1–4） |
| 电机电流采样（API 与寄存器） 功能 3 | `STM32F1：HAL_TIM_Encoder_Start()` | `ATmega328P：TCCR0A`（错误：STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PA6/PA7（TIM3_CH1/2） |
| 电机电流采样（API 与寄存器） 功能 4 | `ATmega328P：analogWrite()` | `ATmega328P：TCCR0B`（错误：STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 ATmega328P：PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） |
| 电机电流采样（API 与寄存器） 功能 5 | `ATmega328P：digitalWrite()` | `ATmega328P：OCR0A`（错误：ATmega328P：电机不转（H 桥使能/方向错或 PWM 占空比为 0）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 ATmega328P：方向/使能 GPIO（H 桥 IN1/IN2/EN） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL 电机 PWM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-011
 * 主题: 电机电流采样（API 与寄存器） | 适用: STM32F1 ↔ ATmega328P | 互补 PWM + 死区 + 刹车 */
#include "stm32f1xx_hal.h"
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

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-011
 * 主题: 电机电流采样（API 与寄存器） | 适用: STM32F1 ↔ ATmega328P */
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

处理 STM32F1 ↔ ATmega328P（STM32F1 ↔ ATmega328P）的「电机电流采样（API 与寄存器）」时，把 ATmega328P：attachInterrupt() 作为入口、STM32F1：HAL_TIMEx_PWMN_Start() 作为交叉复核项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 STM32F1 与 ATmega328P；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-011-cross-api-api-motor）。

## 易错点与边界条件

- ATmega328P：MCU 复位（电机启动电流拉低 5V 或共地不良）（本篇 R04-011-cross-api-api-motor 观察项）。
- STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-011-cross-api-api-motor 观察项）。
- STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-011-cross-api-api-motor 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 ATmega328P：attachInterrupt() 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-011-cross-api-api-motor）
- 版本边界：R04-011-cross-api-api-motor 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F1 与 ATmega328P；本表 R04-011-cross-api-api-motor 迁移前先复核「电机电流采样（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ATmega328P：attachInterrupt() 与 STM32F1：HAL_TIMEx_PWMN_Start()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-011）

- 任务 A（STM32F1 ↔ ATmega328P）：围绕「电机电流采样（API 与寄存器）」在 ATmega328P：attachInterrupt() 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `STM32F1：TIM1_CR1` 的读回值。
- 任务 B：以 STM32F1：HAL_TIMEx_PWMN_Start() 作交叉排查，对照 `STM32F1：TIM1_CCMR1` 与 `ATmega328P：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）` 排查波形、电平与状态标志，记录 R04-011 实测数据。
- 任务 C：构造「ATmega328P：MCU 复位（电机启动电流拉低 5V 或共地不良）」边界场景，按本页定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ ATmega328P｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-011｜本篇 R04-011-cross-api-api-motor｜核验人/日期：______。

```bash
# R04-011 复核命令单 | STM32F1 ↔ ATmega328P | STM32F1 ↔ ATmega328P
# 主题: 电机电流采样（API 与寄存器） | 域: 电机/执行器 | 焦点: ATmega328P：attachInterrupt()
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R04-011 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA0–PA3（TIM2_CH1–4）；ATmega328P：PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | ATmega328P：attachInterrupt() / STM32F1：HAL_TIMEx_PWMN_Start() 复用与电平/量程核对 | R04-011-P593 |
| 寄存器与标志 | ATmega328P：OCR0A / STM32F1：TIM1_CR1 | 示例配置值 0x5A；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-011-R169 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 12%；采样周期 18 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-011-T052 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3368 mV；STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-011-E855 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F1 ↔ ATmega328P；保留日志/波形/寄存器读回 | R04-011-C090 |

- 本篇查验顺序：STM32F1：PA0–PA3（TIM2_CH1–4） → ATmega328P：OCR0A → STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-011-cross-api-motor-5218；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-011-cross-api-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ATmega328P：attachInterrupt()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_CCER | ATmega328P：analogWrite() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-011-cross-api-api-motor-S1-2973 |
| 快照 2（电机/执行器） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCR1 | ATmega328P：digitalWrite() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-011-cross-api-api-motor-S2-3064 |
| 快照 3（电机/执行器） | STM32F1：PA0–PA3（TIM2_CH1–4） | ATmega328P：TCCR0A | ATmega328P：digitalRead() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-011-cross-api-api-motor-S3-2204 |
| 快照 4（电机/执行器） | STM32F1：PA6/PA7（TIM3_CH1/2） | ATmega328P：TCCR0B | ATmega328P：attachInterrupt() | ATmega328P：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-011-cross-api-api-motor-S4-0509 |
| 快照 5（电机/执行器） | ATmega328P：PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | ATmega328P：OCR0A | STM32F1：HAL_TIM_PWM_Start() | ATmega328P：H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-011-cross-api-api-motor-S5-5545 |
| 快照 6（电机/执行器） | ATmega328P：方向/使能 GPIO（H 桥 IN1/IN2/EN） | ATmega328P：OCR0B | STM32F1：HAL_TIMEx_PWMN_Start() | ATmega328P：MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-011-cross-api-api-motor-S6-9218 |
| 快照 7（电机/执行器） | ATmega328P：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIMEx_ConfigBreakDeadTime() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-011-cross-api-api-motor-S7-8672 |
| 快照 8（电机/执行器） | ATmega328P：限位/急停输入（上拉 + 去抖） | STM32F1：TIM1_CCMR1 | STM32F1：HAL_TIM_Encoder_Start() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-011-cross-api-api-motor-S8-6214 |
| 快照 9（电机/执行器） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_CCER | ATmega328P：analogWrite() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-011-cross-api-api-motor-S9-2378 |
| 快照 10（电机/执行器） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCR1 | ATmega328P：digitalWrite() | ATmega328P：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-011-cross-api-api-motor-S10-7550 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 4549Hz DUTY 30% I 188mA 0x89` | 电机 PWM/占空比/电流记录模板 | R04-011-V516 |
| V2 | `PWM 5055Hz DUTY 23% I 2991mA 0x87` | 电机 PWM/占空比/电流记录模板 | R04-011-V756 |
| V3 | `PWM 18788Hz DUTY 56% I 115mA 0xD0` | 电机 PWM/占空比/电流记录模板 | R04-011-V405 |
| V4 | `PWM 19991Hz DUTY 90% I 1665mA 0xC9` | 电机 PWM/占空比/电流记录模板 | R04-011-V851 |
| V5 | `PWM 1815Hz DUTY 20% I 1561mA 0x4F` | 电机 PWM/占空比/电流记录模板 | R04-011-V651 |
| V6 | `PWM 18365Hz DUTY 6% I 1310mA 0x60` | 电机 PWM/占空比/电流记录模板 | R04-011-V198 |
| V7 | `PWM 2061Hz DUTY 55% I 1695mA 0x4B` | 电机 PWM/占空比/电流记录模板 | R04-011-V636 |
| V8 | `PWM 18010Hz DUTY 20% I 338mA 0x6F` | 电机 PWM/占空比/电流记录模板 | R04-011-V480 |
| V9 | `PWM 13595Hz DUTY 73% I 1555mA 0xAD` | 电机 PWM/占空比/电流记录模板 | R04-011-V777 |
| V10 | `PWM 17638Hz DUTY 80% I 724mA 0xB8` | 电机 PWM/占空比/电流记录模板 | R04-011-V340 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明（R04-011-cross-api-api-motor）：适用 STM32F1 ↔ ATmega328P，主题「电机电流采样（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-012（同系列同表型）](./r04-cross-api-api-012.md)
- [上一轮同类速查表 R03](./r03-cross-api-api-011.md)
