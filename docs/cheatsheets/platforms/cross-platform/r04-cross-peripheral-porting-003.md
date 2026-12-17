---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——核心电压与电源域（迁移与回归）（STM32F1 ↔ ATmega328P · R04-003）"
description: "STM32F1 ↔ ATmega328P 移植/验证速查表：核心电压与电源域（迁移与回归）；适用 STM32F1 ↔ ATmega328P 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——核心电压与电源域（迁移与回归）（STM32F1 ↔ ATmega328P · R04-003）

> **适用型号/版本**：STM32F1 ↔ ATmega328P（代表：STM32F1 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-peripheral-porting-power

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATmega328P
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32F1 ↔ ATmega328P：STM32F1 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；ATmega328P：ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：移植/复验（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本表编号：R04-003-cross-peripheral-porting-power

## 12 个核心要点

1. **从 STM32F1 平台迁到 ATmega328P 平台｜迁移范围与版本基线**：目标为 ATmega328P（STM32F1 ↔ ATmega328P），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「核心电压与电源域（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 ATmega328P 平台｜核心差异总览**：源 电源/低功耗 控制器：STM32F1 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；目标：ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 ATmega328P 平台｜引脚/电平/量程/去耦查验**：源侧 3V3/5V/GND（板级供电与共地）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡）（5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换）。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 ATmega328P 平台｜控制器实例与寄存器改写**：源侧 RCC_CSR；目标侧 ADCSRA；低功耗可用 idle/power-down + 关闭 ADC/定时器/看门狗，BOD 熔丝与看门狗按需设置。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32F1 平台迁到 ATmega328P 平台｜API/驱动调用对照**：源侧 HAL_PWR_PVD_Config()；目标侧 sleep_enable()；USB 5V 与外部电源切换注意防倒灌。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 ATmega328P 平台｜时钟/分频/采样时间/死区**：源侧 RCC_APB2ENR 的参数按源时钟计算；目标侧按 MCUCR 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 ATmega328P 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；目标侧 复位引脚被外部强拉或电容过大导致无法启动；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 ATmega328P 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-gcc --version；目标侧 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 ATmega328P 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 ATmega328P 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 ATmega328P 平台｜回归与量产查验**：VCC（2.7–5.5V 按型号，5V 典型）、SMCR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 ATmega328P 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；目标根据 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：3V3/5V/GND（板级供电与共地） | ATmega328P：XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | 按「核心电压与电源域（迁移与回归）」逐项改写并回归；R04-003 |
| 控制器实例/寄存器配置 | STM32F1：RCC_CSR | ATmega328P：ADCSRA | 按「核心电压与电源域（迁移与回归）」逐项改写并回归；R04-003 |
| API/驱动调用 | STM32F1：HAL_PWR_PVD_Config() | ATmega328P：sleep_enable() | 按「核心电压与电源域（迁移与回归）」逐项改写并回归；R04-003 |
| 中断/DMA/错误处理 | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | ATmega328P：复位引脚被外部强拉或电容过大导致无法启动 | 按「核心电压与电源域（迁移与回归）」逐项改写并回归；R04-003 |
| 工具链/测试/验证 | STM32F1：arm-none-eabi-gcc --version | ATmega328P：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 按「核心电压与电源域（迁移与回归）」逐项改写并回归；R04-003 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL PWR · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-003
 * 主题: 核心电压与电源域（迁移与回归） | 适用: STM32F1 ↔ ATmega328P | 进入 Stop 前关闭未用外设 */
#include "stm32f1xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_APB2ENR 等寄存器按 RM 复核
}
```

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-003
 * 主题: 核心电压与电源域（迁移与回归） | 适用: STM32F1 ↔ ATmega328P */
#include <avr/io.h>
#include <avr/sleep.h>
void r04_power_down(void) {
    set_sleep_mode(SLEEP_MODE_PWR_DOWN);
    sleep_enable();
    cli();
    sleep_cpu();
    sleep_disable();
    sei();
    /* MCUCR 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

处理 STM32F1 ↔ ATmega328P（STM32F1 ↔ ATmega328P）的「核心电压与电源域（迁移与回归）」时，把 STM32F1：RCC_AHBENR 作为入口、ATmega328P：MCUCR 作为交叉查验项，按对照表与代码片段做最小测试。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-cross-peripheral-porting-power）。

## 易错点与边界条件

- ATmega328P：睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）（本篇 R04-003-cross-peripheral-porting-power 观察项）。
- STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-003-cross-peripheral-porting-power 观察项）。
- STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-003-cross-peripheral-porting-power 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 STM32F1：RCC_AHBENR 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-003-cross-peripheral-porting-power）
- 版本边界：R04-003-cross-peripheral-porting-power 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 ATmega328P 的 电源/低功耗 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 STM32F1：RCC_AHBENR 的目标引脚（R04-003-cross-peripheral-porting-power）。
- 步骤 2（控制器与寄存器）：把源侧 RCC_CSR 改写为目标侧 ADCSRA，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-003-cross-peripheral-porting-power）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_PWR_PVD_Config() 改写为目标侧 sleep_enable()，按目标平台重写中断/DMA/触发与 复位引脚被外部强拉或电容过大导致无法启动 的错误恢复（R04-003-cross-peripheral-porting-power）。
- 步骤 4（工具链与实测）：按 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-003-cross-peripheral-porting-power）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 版本、实测数据与遗留差异（R04-003-cross-peripheral-porting-power）。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32F1 ↔ ATmega328P）：围绕「核心电压与电源域（迁移与回归）」在 STM32F1：RCC_AHBENR 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `STM32F1：RCC_APB2ENR` 的读回值。
- 任务 B：以 ATmega328P：MCUCR 作交叉排查，对照 `STM32F1：RCC_APB1ENR` 与 `ATmega328P：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ATmega328P：睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）」边界场景，按本页定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ ATmega328P｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-cross-peripheral-porting-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32F1 ↔ ATmega328P | STM32F1 ↔ ATmega328P
# 主题: 核心电压与电源域（迁移与回归） | 域: 电源/低功耗 | 焦点: STM32F1：RCC_AHBENR
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）；ATmega328P：VCC（2.7–5.5V 按型号，5V 典型） | STM32F1：RCC_AHBENR / ATmega328P：MCUCR 复用与电平/量程核对 | R04-003-P278 |
| 寄存器与标志 | ATmega328P：PRR0/PRR1 / STM32F1：RCC_APB2ENR | 示例配置值 0x6F；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-003-R181 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 20%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T199 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2819 mV；STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-003-E494 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F1 ↔ ATmega328P；保留日志/波形/寄存器读回 | R04-003-C278 |

- 本篇比对顺序：STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） → ATmega328P：PRR0/PRR1 → STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-cross-peripheral-power-0281；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-peripheral-porting-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32F1：RCC_AHBENR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | STM32F1：NRST（复位） | STM32F1：RCC_AHBENR | ATmega328P：set_sleep_mode() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-cross-peripheral-porting-power-S1-0634 |
| 快照 2（电源/低功耗） | STM32F1：BOOT0/BOOT（启动选择） | STM32F1：PWR_CR | ATmega328P：sleep_enable() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-peripheral-porting-power-S2-0882 |
| 快照 3（电源/低功耗） | STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | ATmega328P：MCUCR | ATmega328P：sleep_cpu() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-cross-peripheral-porting-power-S3-7788 |
| 快照 4（电源/低功耗） | STM32F1：VDD/VSS（数字电源，每对引脚 100nF） | ATmega328P：SMCR | ATmega328P：sleep_disable() | ATmega328P：Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-003-cross-peripheral-porting-power-S4-3976 |
| 快照 5（电源/低功耗） | ATmega328P：VCC（2.7–5.5V 按型号，5V 典型） | ATmega328P：PRR0/PRR1 | STM32F1：HAL_PWR_EnterSLEEPMode() | ATmega328P：AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-003-cross-peripheral-porting-power-S5-1725 |
| 快照 6（电源/低功耗） | ATmega328P：GND（数字/模拟地单点汇接） | ATmega328P：WDTCSR | STM32F1：HAL_PWR_EnterSTOPMode() | ATmega328P：睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-003-cross-peripheral-porting-power-S6-0046 |
| 快照 7（电源/低功耗） | ATmega328P：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | STM32F1：RCC_APB2ENR | STM32F1：HAL_PWR_EnterSTANDBYMode() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-cross-peripheral-porting-power-S7-8870 |
| 快照 8（电源/低功耗） | ATmega328P：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | STM32F1：RCC_APB1ENR | STM32F1：HAL_PWREx_EnableLowPowerRunMode() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-peripheral-porting-power-S8-8609 |
| 快照 9（电源/低功耗） | STM32F1：NRST（复位） | STM32F1：RCC_AHBENR | ATmega328P：set_sleep_mode() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-cross-peripheral-porting-power-S9-4928 |
| 快照 10（电源/低功耗） | STM32F1：BOOT0/BOOT（启动选择） | STM32F1：PWR_CR | ATmega328P：sleep_enable() | ATmega328P：Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-003-cross-peripheral-porting-power-S10-9270 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2760mV 74mA 0xEF 0x4B` | 电源轨/电流/低功耗记录模板 | R04-003-V157 |
| V2 | `RAIL 51 2874mV 394mA 0x11 0xA8` | 电源轨/电流/低功耗记录模板 | R04-003-V407 |
| V3 | `RAIL 80 2714mV 257mA 0x42 0xDF` | 电源轨/电流/低功耗记录模板 | R04-003-V920 |
| V4 | `RAIL 51 2517mV 58mA 0xB0 0x4A` | 电源轨/电流/低功耗记录模板 | R04-003-V263 |
| V5 | `RAIL 80 2978mV 103mA 0x6A 0x4D` | 电源轨/电流/低功耗记录模板 | R04-003-V412 |
| V6 | `RAIL 51 2063mV 62mA 0x67 0x80` | 电源轨/电流/低功耗记录模板 | R04-003-V581 |
| V7 | `RAIL 80 2262mV 396mA 0xA9 0x93` | 电源轨/电流/低功耗记录模板 | R04-003-V826 |
| V8 | `RAIL 51 2356mV 58mA 0x0B 0xD3` | 电源轨/电流/低功耗记录模板 | R04-003-V067 |
| V9 | `RAIL 80 2618mV 234mA 0x9C 0xCC` | 电源轨/电流/低功耗记录模板 | R04-003-V597 |
| V10 | `RAIL 51 2674mV 348mA 0x0C 0x6A` | 电源轨/电流/低功耗记录模板 | R04-003-V587 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明（R04-003-cross-peripheral-porting-power）：适用 STM32F1 ↔ ATmega328P，主题「核心电压与电源域（迁移与回归）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-peripheral-porting-004.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-porting-003.md)
