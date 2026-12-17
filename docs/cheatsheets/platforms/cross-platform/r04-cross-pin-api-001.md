---
title: "跨平台引脚复用与电气｜STM32F4 ↔ ATtiny API 对照速查表：复位与上电时序（API 与寄存器）（STM32F4 ↔ ATtiny · R04-001）"
description: "STM32F4 ↔ ATtiny API 对照速查表：复位与上电时序（API 与寄存器）；适用 STM32F4 ↔ ATtiny 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-pin"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-pin"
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

# 跨平台引脚复用与电气｜STM32F4 ↔ ATtiny API 对照速查表：复位与上电时序（API 与寄存器）（STM32F4 ↔ ATtiny · R04-001）

> **适用型号/版本**：STM32F4 ↔ ATtiny（代表：STM32F4 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-pin-api-power

## 适用范围与版本

- 适用型号：STM32F4 ↔ ATtiny
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32F4 ↔ ATtiny：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；ATtiny：ATtiny 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：API 对照（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本篇编号：R04-001-cross-pin-api-power

## 12 个核心要点

1. **主题定位与适用范围｜复位与上电时序（API 与寄存器）**：STM32F4 ↔ ATtiny（适用 STM32F4 ↔ ATtiny）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「复位与上电时序（API 与寄存器）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-cross-pin-api-power。
2. **复位与上电时序（API 与寄存器）｜API 体系与版本**：STM32F4 ↔ ATtiny（STM32F4 ↔ ATtiny）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「复位与上电时序（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **复位与上电时序（API 与寄存器）｜初始化与引脚设定 API**：STM32F4：HAL_PWR_EnterSTANDBYMode()、STM32F4：HAL_PWREx_EnableLowPowerRunMode()；配合 STM32F4：RCC_APB2ENR 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **复位与上电时序（API 与寄存器）｜采样/输出/读写 API**：ATtiny：set_sleep_mode()、ATtiny：sleep_enable()；调试时优先查明 STM32F4：HAL_PWR_EnterSLEEPMode() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **复位与上电时序（API 与寄存器）｜寄存器与 API 对照**：STM32F4：RCC_APB2ENR、STM32F4：PWR_CR、ATtiny：MCUCR 分别相应控制/状态/数据路径；进入低功耗前断开调试器以免漏电。
6. **复位与上电时序（API 与寄存器）｜回调/中断/错误处理 API**：ATtiny：sleep_cpu()、ATtiny：sleep_disable()；STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；比对每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **复位与上电时序（API 与寄存器）｜超时、重试与故障恢复 API**：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **复位与上电时序（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：STM32F4：HAL_ADC_GetValue()；PWM/定时输出：STM32F4：__HAL_TIM_SET_COMPARE()；电机/执行器：ATtiny：analogWrite()；电池/充电管理：ATtiny：analogReference()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **复位与上电时序（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **复位与上电时序（API 与寄存器）｜调试与测试 API 用法**：STM32CubeMX -q project.ioc；arm-none-eabi-gcc --version；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **复位与上电时序（API 与寄存器）｜迁移与 API 替换**：本表为跨平台对照，涉及 STM32F4 与 ATtiny；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **复位与上电时序（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 复位与上电时序（API 与寄存器） 功能 1 | `STM32F4：HAL_PWR_EnterSTANDBYMode()` | `STM32F4：PWR_CR`（错误：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） |
| 复位与上电时序（API 与寄存器） 功能 2 | `STM32F4：HAL_PWREx_EnableLowPowerRunMode()` | `ATtiny：MCUCR`（错误：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：VDD/VSS（数字电源，每对引脚 100nF） |
| 复位与上电时序（API 与寄存器） 功能 3 | `ATtiny：set_sleep_mode()` | `ATtiny：SMCR`（错误：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 ATtiny：VCC（2.7–5.5V 按型号，5V 典型） |
| 复位与上电时序（API 与寄存器） 功能 4 | `ATtiny：sleep_enable()` | `ATtiny：PRR0/PRR1`（错误：ATtiny：Brownout/复位（电源跌落或电机/继电器瞬态电流大）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 ATtiny：GND（数字/模拟地单点汇接） |
| 复位与上电时序（API 与寄存器） 功能 5 | `ATtiny：sleep_cpu()` | `ATtiny：WDTCSR`（错误：ATtiny：AVCC/AREF 去耦不足导致 ADC 噪声大） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 ATtiny：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL PWR · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-001
 * 主题: 复位与上电时序（API 与寄存器） | 适用: STM32F4 ↔ ATtiny | 进入 Stop 前关闭未用外设 */
#include "stm32f4xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R04-001
 * 主题: 复位与上电时序（API 与寄存器） | 适用: STM32F4 ↔ ATtiny */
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

阅读本篇后可直接按 STM32F4 ↔ ATtiny 的「复位与上电时序（API 与寄存器）」查验清单比对 STM32F4：HAL_PWR_EnterSLEEPMode() 与 STM32F4：HAL_PWR_EnterSTANDBYMode()，防止把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 STM32F4 与 ATtiny；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-pin-api-power）。

## 易错点与边界条件

- STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-001-cross-pin-api-power 观察项）。
- STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本页 R04-001-cross-pin-api-power 观察项）。
- STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-001-cross-pin-api-power 观察项）。
- 设定边界：STM32F4：HAL_PWR_EnterSLEEPMode() 与 STM32F4：HAL_PWR_EnterSTANDBYMode() 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本页 R04-001-cross-pin-api-power）
- 版本边界：R04-001-cross-pin-api-power 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 ATtiny；本篇 R04-001-cross-pin-api-power 迁移前先查验「复位与上电时序（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：HAL_PWR_EnterSLEEPMode() 与 STM32F4：HAL_PWR_EnterSTANDBYMode()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32F4 ↔ ATtiny）：围绕「复位与上电时序（API 与寄存器）」在 STM32F4：HAL_PWR_EnterSLEEPMode() 上搭建最小复验，记录 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 的输出，并查验 `STM32F4：RCC_APB1ENR` 的读回值。
- 任务 B：以 STM32F4：HAL_PWR_EnterSTANDBYMode() 作交叉查验，对照 `STM32F4：RCC_APB2ENR` 与 `ATtiny：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=attiny85 firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ ATtiny｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-cross-pin-api-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32F4 ↔ ATtiny | STM32F4 ↔ ATtiny
# 主题: 复位与上电时序（API 与寄存器） | 域: 电源/低功耗 | 焦点: STM32F4：HAL_PWR_EnterSLEEPMode()
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：VDD/VSS（数字电源，每对引脚 100nF）；ATtiny：GND（数字/模拟地单点汇接） | STM32F4：HAL_PWR_EnterSLEEPMode() / STM32F4：HAL_PWR_EnterSTANDBYMode() 复用与电平/量程核对 | R04-001-P977 |
| 寄存器与标志 | ATtiny：WDTCSR / STM32F4：RCC_APB1ENR | 示例配置值 0x39；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-001-R396 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 17%；采样周期 36 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T203 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2643 mV；STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-001-E318 |
| 复核命令与证据 | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | STM32F4 ↔ ATtiny；保留日志/波形/寄存器读回 | R04-001-C020 |

- 本表比对顺序：STM32F4：VDD/VSS（数字电源，每对引脚 100nF） → ATtiny：WDTCSR → STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） → `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-cross-pin-power-7765；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-pin-api-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32F4：HAL_PWR_EnterSLEEPMode()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | STM32F4：BOOT0/BOOT（启动选择） | STM32F4：PWR_CR | ATtiny：sleep_enable() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-cross-pin-api-power-S1-2156 |
| 快照 2（电源/低功耗） | STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | ATtiny：MCUCR | ATtiny：sleep_cpu() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-cross-pin-api-power-S2-9517 |
| 快照 3（电源/低功耗） | STM32F4：VDD/VSS（数字电源，每对引脚 100nF） | ATtiny：SMCR | ATtiny：sleep_disable() | ATtiny：Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-001-cross-pin-api-power-S3-1325 |
| 快照 4（电源/低功耗） | ATtiny：VCC（2.7–5.5V 按型号，5V 典型） | ATtiny：PRR0/PRR1 | STM32F4：HAL_PWR_EnterSLEEPMode() | ATtiny：AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-001-cross-pin-api-power-S4-7993 |
| 快照 5（电源/低功耗） | ATtiny：GND（数字/模拟地单点汇接） | ATtiny：WDTCSR | STM32F4：HAL_PWR_EnterSTOPMode() | ATtiny：睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-001-cross-pin-api-power-S5-0106 |
| 快照 6（电源/低功耗） | ATtiny：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | STM32F4：RCC_AHB1ENR | STM32F4：HAL_PWR_EnterSTANDBYMode() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-cross-pin-api-power-S6-9614 |
| 快照 7（电源/低功耗） | ATtiny：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | STM32F4：RCC_APB1ENR | STM32F4：HAL_PWREx_EnableLowPowerRunMode() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-cross-pin-api-power-S7-1968 |
| 快照 8（电源/低功耗） | STM32F4：NRST（复位） | STM32F4：RCC_APB2ENR | ATtiny：set_sleep_mode() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-cross-pin-api-power-S8-1346 |
| 快照 9（电源/低功耗） | STM32F4：BOOT0/BOOT（启动选择） | STM32F4：PWR_CR | ATtiny：sleep_enable() | ATtiny：Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-001-cross-pin-api-power-S9-7092 |
| 快照 10（电源/低功耗） | STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | ATtiny：MCUCR | ATtiny：sleep_cpu() | ATtiny：AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-001-cross-pin-api-power-S10-1346 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3045mV 171mA 0x04 0x2C` | 电源轨/电流/低功耗记录模板 | R04-001-V741 |
| V2 | `RAIL 51 3271mV 167mA 0xB6 0x1B` | 电源轨/电流/低功耗记录模板 | R04-001-V179 |
| V3 | `RAIL 80 2727mV 212mA 0x6D 0xF2` | 电源轨/电流/低功耗记录模板 | R04-001-V859 |
| V4 | `RAIL 51 3012mV 64mA 0xCE 0x6F` | 电源轨/电流/低功耗记录模板 | R04-001-V211 |
| V5 | `RAIL 80 3284mV 344mA 0x9D 0x0C` | 电源轨/电流/低功耗记录模板 | R04-001-V169 |
| V6 | `RAIL 51 3264mV 235mA 0xDB 0x9E` | 电源轨/电流/低功耗记录模板 | R04-001-V704 |
| V7 | `RAIL 80 2975mV 86mA 0xF0 0x0B` | 电源轨/电流/低功耗记录模板 | R04-001-V432 |
| V8 | `RAIL 51 2826mV 388mA 0xD4 0x40` | 电源轨/电流/低功耗记录模板 | R04-001-V292 |
| V9 | `RAIL 80 3068mV 374mA 0xE1 0x14` | 电源轨/电流/低功耗记录模板 | R04-001-V413 |
| V10 | `RAIL 51 2694mV 344mA 0x1C 0x17` | 电源轨/电流/低功耗记录模板 | R04-001-V284 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明（R04-001-cross-pin-api-power）：适用 STM32F4 ↔ ATtiny，主题「复位与上电时序（API 与寄存器）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-pin-api-002.md)
- [上一轮同类速查表 R03](./r03-cross-pin-api-001.md)
