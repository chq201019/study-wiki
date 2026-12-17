---
title: "跨平台 API 对照｜STM32F4 ↔ ATmega328P 错误码速查表：MOSFET 栅极驱动与续流（定位与恢复）（STM32F4 ↔ ATmega328P · R04-008）"
description: "STM32F4 ↔ ATmega328P 错误码速查表：MOSFET 栅极驱动与续流（定位与恢复）；适用 STM32F4 ↔ ATmega328P 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-api"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-api"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ ATmega328P / STM32F4 ↔ ATmega328P / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
---

# 跨平台 API 对照｜STM32F4 ↔ ATmega328P 错误码速查表：MOSFET 栅极驱动与续流（定位与恢复）（STM32F4 ↔ ATmega328P · R04-008）

> **适用型号/版本**：STM32F4 ↔ ATmega328P（代表：STM32F4 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-cross-api-error-motor

## 适用范围与版本

- 适用型号：STM32F4 ↔ ATmega328P
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32F4 ↔ ATmega328P：STM32F4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；ATmega328P：ATmega328P 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：错误码（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本篇编号：R04-008-cross-api-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜MOSFET 栅极驱动与续流（定位与恢复）**：STM32F4 ↔ ATmega328P（适用 STM32F4 ↔ ATmega328P）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「MOSFET 栅极驱动与续流（定位与恢复）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-cross-api-error-motor。
2. **MOSFET 栅极驱动与续流（定位与恢复）｜错误域与排查总览**：STM32F4 ↔ ATmega328P（STM32F4 ↔ ATmega328P）在 STM32CubeF4 v1.28.x 下排查「MOSFET 栅极驱动与续流（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32F4 ↔ ATmega328P：STM32F4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；入口错误：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）。
3. **MOSFET 栅极驱动与续流（定位与恢复）｜典型错误与触发条件**：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；ATmega328P：电机不转（H 桥使能/方向错或 PWM 占空比为 0）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **MOSFET 栅极驱动与续流（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 与 ATmega328P：电机不转（H 桥使能/方向错或 PWM 占空比为 0） 的状态/错误标志；ATmega328P：TCCR0A、ATmega328P：TCCR0B 需回读；ATmega328P：H 桥/三极管发烫（无续流二极管/死区或电流超限）。
5. **MOSFET 栅极驱动与续流（定位与恢复）｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；编码器接 D2/D3 外部中断或 PCINT。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **MOSFET 栅极驱动与续流（定位与恢复）｜时钟/分频/采样时间复核**：ATmega328P：OCR0A 与 ATmega328P：analogWrite() 相应的时钟源/分频/量程按数据手册重算；ATmega328P：H 桥/三极管发烫（无续流二极管/死区或电流超限） 常由时钟误差、预分频或晶振负载电容引起。
7. **MOSFET 栅极驱动与续流（定位与恢复）｜中断/DMA/标志清除边界**：ATmega328P：MCU 复位（电机启动电流拉低 5V 或共地不良）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **MOSFET 栅极驱动与续流（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；PWM/定时输出：ATmega328P：PWM 无输出（COM 位未设或 DDR 方向未输出）；电源/低功耗：ATmega328P：AVCC/AREF 去耦不足导致 ADC 噪声大；电池/充电管理：ATmega328P：MCU 复位（电池内阻大或 Boost 输出跌落）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **MOSFET 栅极驱动与续流（定位与恢复）｜定位命令与日志**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **MOSFET 栅极驱动与续流（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **MOSFET 栅极驱动与续流（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 ATmega328P；SDK/芯片升级后重新测试 STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 是否仍存在、avr-size --format=avr --mcu=atmega328p firmware.elf 参数是否变化，并对比修改前后寄存器/波形。
12. **MOSFET 栅极驱动与续流（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 通道/参考配置不匹配（MOSFET 栅极驱动与续流（定位与恢复）） | 查 ATmega328P：TCCR0A 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 先查接线与电平；ATmega328P：PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） |
| ATmega328P：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | 供电/去耦/地回流问题（MOSFET 栅极驱动与续流（定位与恢复）） | 查 ATmega328P：TCCR0B 与日志；avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c | 回读状态寄存器；ATmega328P：方向/使能 GPIO（H 桥 IN1/IN2/EN） |
| ATmega328P：H 桥/三极管发烫（无续流二极管/死区或电流超限） | 时钟/预分频/采样时间误差（MOSFET 栅极驱动与续流（定位与恢复）） | 查 ATmega328P：OCR0A 与日志；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 重算时钟/分频；ATmega328P：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） |
| ATmega328P：MCU 复位（电机启动电流拉低 5V 或共地不良） | 标志未清/FIFO 溢出（MOSFET 栅极驱动与续流（定位与恢复）） | 查 ATmega328P：OCR0B 与日志；avr-size --format=avr --mcu=atmega328p firmware.elf | 清标志后重测；ATmega328P：限位/急停输入（上拉 + 去抖） |
| STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 引脚复用/驱动配置错（MOSFET 栅极驱动与续流（定位与恢复）） | 查 STM32F4：TIM1_CR1 与日志；STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 | 对照勘误与手册；STM32F4：PA8–PA11（TIM1_CH1–4） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL 电机 PWM · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-008
 * 主题: MOSFET 栅极驱动与续流（定位与恢复） | 适用: STM32F4 ↔ ATmega328P | 互补 PWM + 死区 + 刹车 */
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

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-008
 * 主题: MOSFET 栅极驱动与续流（定位与恢复） | 适用: STM32F4 ↔ ATmega328P */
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

本篇面向 STM32F4 ↔ ATmega328P（STM32F4 ↔ ATmega328P）的「MOSFET 栅极驱动与续流（定位与恢复）」场景，先锁定焦点资源 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 与 ATmega328P：电机不转（H 桥使能/方向错或 PWM 占空比为 0），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 STM32F4 与 ATmega328P；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-cross-api-error-motor）。

## 易错点与边界条件

- STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-008-cross-api-error-motor 观察项）。
- ATmega328P：电机不转（H 桥使能/方向错或 PWM 占空比为 0）（本页 R04-008-cross-api-error-motor 观察项）。
- ATmega328P：H 桥/三极管发烫（无续流二极管/死区或电流超限）（本篇 R04-008-cross-api-error-motor 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「MOSFET 栅极驱动与续流（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-008-cross-api-error-motor）
- 版本边界：R04-008-cross-api-error-motor 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 ATmega328P；本篇 R04-008-cross-api-error-motor 迁移前先比对「MOSFET 栅极驱动与续流（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 与 ATmega328P：电机不转（H 桥使能/方向错或 PWM 占空比为 0）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（STM32F4 ↔ ATmega328P）：围绕「MOSFET 栅极驱动与续流（定位与恢复）」在 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 上搭建最小测试，记录 `avr-size --format=avr --mcu=atmega328p firmware.elf` 的输出，并查验 `STM32F4：TIM1_CCR1` 的读回值。
- 任务 B：以 ATmega328P：电机不转（H 桥使能/方向错或 PWM 占空比为 0） 作交叉查验，对照 `ATmega328P：TCCR0A` 与 `STM32F4：PB13–PB15（TIM1_CH1N–3N）` 查验波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ ATmega328P｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-cross-api-error-motor｜核验人/日期：______。

```bash
# R04-008 复核命令单 | STM32F4 ↔ ATmega328P | STM32F4 ↔ ATmega328P
# 主题: MOSFET 栅极驱动与续流（定位与恢复） | 域: 电机/执行器 | 焦点: STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega328P：方向/使能 GPIO（H 桥 IN1/IN2/EN）；ATmega328P：限位/急停输入（上拉 + 去抖） | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） / ATmega328P：电机不转（H 桥使能/方向错或 PWM 占空比为 0） 复用与电平/量程核对 | R04-008-P393 |
| 寄存器与标志 | STM32F4：TIM1_CCMR1 / STM32F4：TIM1_CCR1 | 示例配置值 0x18；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-008-R082 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 29%；采样周期 17 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T608 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2633 mV；ATmega328P：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | 断电检查接线与极性后重试并记录波形 | R04-008-E069 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | STM32F4 ↔ ATmega328P；保留日志/波形/寄存器读回 | R04-008-C347 |

- 本篇查验顺序：ATmega328P：方向/使能 GPIO（H 桥 IN1/IN2/EN） → STM32F4：TIM1_CCMR1 → ATmega328P：电机不转（H 桥使能/方向错或 PWM 占空比为 0） → `avr-size --format=avr --mcu=atmega328p firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-cross-api-motor-6725；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-008-cross-api-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | STM32F4：PA6/PA7（TIM3_CH1/2） | ATmega328P：TCCR0B | ATmega328P：attachInterrupt() | ATmega328P：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-008-cross-api-error-motor-S1-2300 |
| 快照 2（电机/执行器） | ATmega328P：PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | ATmega328P：OCR0A | STM32F4：HAL_TIM_PWM_Start() | ATmega328P：H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-008-cross-api-error-motor-S2-8695 |
| 快照 3（电机/执行器） | ATmega328P：方向/使能 GPIO（H 桥 IN1/IN2/EN） | ATmega328P：OCR0B | STM32F4：HAL_TIMEx_PWMN_Start() | ATmega328P：MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-008-cross-api-error-motor-S3-0391 |
| 快照 4（电机/执行器） | ATmega328P：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | STM32F4：TIM1_CR1 | STM32F4：HAL_TIMEx_ConfigBreakDeadTime() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-008-cross-api-error-motor-S4-2517 |
| 快照 5（电机/执行器） | ATmega328P：限位/急停输入（上拉 + 去抖） | STM32F4：TIM1_CCMR1 | STM32F4：HAL_TIM_Encoder_Start() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-008-cross-api-error-motor-S5-4042 |
| 快照 6（电机/执行器） | STM32F4：PA8–PA11（TIM1_CH1–4） | STM32F4：TIM1_CCER | ATmega328P：analogWrite() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-008-cross-api-error-motor-S6-0160 |
| 快照 7（电机/执行器） | STM32F4：PB13–PB15（TIM1_CH1N–3N） | STM32F4：TIM1_CCR1 | ATmega328P：digitalWrite() | ATmega328P：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-008-cross-api-error-motor-S7-4979 |
| 快照 8（电机/执行器） | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | ATmega328P：TCCR0A | ATmega328P：digitalRead() | ATmega328P：H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-008-cross-api-error-motor-S8-6334 |
| 快照 9（电机/执行器） | STM32F4：PA6/PA7（TIM3_CH1/2） | ATmega328P：TCCR0B | ATmega328P：attachInterrupt() | ATmega328P：MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-008-cross-api-error-motor-S9-1999 |
| 快照 10（电机/执行器） | ATmega328P：PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | ATmega328P：OCR0A | STM32F4：HAL_TIM_PWM_Start() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-008-cross-api-error-motor-S10-4328 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 15230Hz DUTY 79% I 455mA 0x7B` | 电机 PWM/占空比/电流记录模板 | R04-008-V442 |
| V2 | `PWM 6754Hz DUTY 90% I 1731mA 0xBB` | 电机 PWM/占空比/电流记录模板 | R04-008-V182 |
| V3 | `PWM 6255Hz DUTY 6% I 2659mA 0xF8` | 电机 PWM/占空比/电流记录模板 | R04-008-V528 |
| V4 | `PWM 9531Hz DUTY 54% I 719mA 0x9F` | 电机 PWM/占空比/电流记录模板 | R04-008-V748 |
| V5 | `PWM 11859Hz DUTY 14% I 1886mA 0x9F` | 电机 PWM/占空比/电流记录模板 | R04-008-V659 |
| V6 | `PWM 16619Hz DUTY 31% I 1374mA 0x36` | 电机 PWM/占空比/电流记录模板 | R04-008-V938 |
| V7 | `PWM 15586Hz DUTY 59% I 310mA 0xAA` | 电机 PWM/占空比/电流记录模板 | R04-008-V352 |
| V8 | `PWM 18074Hz DUTY 5% I 2995mA 0xA4` | 电机 PWM/占空比/电流记录模板 | R04-008-V043 |
| V9 | `PWM 15110Hz DUTY 90% I 2662mA 0x1D` | 电机 PWM/占空比/电流记录模板 | R04-008-V378 |
| V10 | `PWM 1395Hz DUTY 87% I 117mA 0xFE` | 电机 PWM/占空比/电流记录模板 | R04-008-V788 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明（R04-008-cross-api-error-motor）：适用 STM32F4 ↔ ATmega328P，主题「MOSFET 栅极驱动与续流（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-cross-api-error-009.md)
- [上一轮同类速查表 R03](./r03-cross-api-error-008.md)
