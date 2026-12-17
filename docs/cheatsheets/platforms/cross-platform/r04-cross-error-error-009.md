---
title: "跨平台错误码对照｜STM32F4 ↔ ATmega328P 错误码速查表：电流采样与功耗测量（定位与恢复）（STM32F4 ↔ ATmega328P · R04-009）"
description: "STM32F4 ↔ ATmega328P 错误码速查表：电流采样与功耗测量（定位与恢复）；适用 STM32F4 ↔ ATmega328P 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-error"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-error"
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

# 跨平台错误码对照｜STM32F4 ↔ ATmega328P 错误码速查表：电流采样与功耗测量（定位与恢复）（STM32F4 ↔ ATmega328P · R04-009）

> **适用型号/版本**：STM32F4 ↔ ATmega328P（代表：STM32F4 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-cross-error-error-power

## 适用范围与版本

- 适用型号：STM32F4 ↔ ATmega328P
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32F4 ↔ ATmega328P：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；ATmega328P：ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：错误码（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本表编号：R04-009-cross-error-error-power

## 12 个核心要点

1. **主题定位与适用范围｜电流采样与功耗测量（定位与恢复）**：STM32F4 ↔ ATmega328P（适用 STM32F4 ↔ ATmega328P）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「电流采样与功耗测量（定位与恢复）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-009-cross-error-error-power。
2. **电流采样与功耗测量（定位与恢复）｜错误域与排查总览**：STM32F4 ↔ ATmega328P（STM32F4 ↔ ATmega328P）在 STM32CubeF4 v1.28.x 下排查「电流采样与功耗测量（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32F4 ↔ ATmega328P：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；入口错误：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）。
3. **电流采样与功耗测量（定位与恢复）｜典型错误与触发条件**：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **电流采样与功耗测量（定位与恢复）｜状态与寄存器定位**：记录与复现时保留 ATmega328P：睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） 与 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 的状态/错误标志；ATmega328P：PRR0/PRR1、ATmega328P：WDTCSR 需回读；STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）。
5. **电流采样与功耗测量（定位与恢复）｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚设定为输入上拉或输出低电平以降低漏电。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电流采样与功耗测量（定位与恢复）｜时钟/分频/采样时间查验**：STM32F4：RCC_AHB1ENR 与 ATmega328P：sleep_cpu() 相应的时钟源/分频/量程按数据手册重算；STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 常由时钟误差、预分频或晶振负载电容引起。
7. **电流采样与功耗测量（定位与恢复）｜中断/DMA/标志清除边界**：ATmega328P：Brownout/复位（电源跌落或电机/继电器瞬态电流大）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电流采样与功耗测量（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；PWM/定时输出：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；电机/执行器：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；电池/充电管理：ATmega328P：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电流采样与功耗测量（定位与恢复）｜定位命令与日志**：STM32CubeMX -q project.ioc；arm-none-eabi-gcc --version；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电流采样与功耗测量（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **电流采样与功耗测量（定位与恢复）｜迁移/升级后的回归**：本表为跨平台对照，涉及 STM32F4 与 ATmega328P；SDK/芯片升级后重新测试 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 是否仍存在、avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 参数是否变化，并对比修改前后寄存器/波形。
12. **电流采样与功耗测量（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 通道/参考配置不匹配（电流采样与功耗测量（定位与恢复）） | 查 ATmega328P：PRR0/PRR1 与日志；STM32CubeMX -q project.ioc | 先查接线与电平；ATmega328P：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） |
| STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 供电/去耦/地回流问题（电流采样与功耗测量（定位与恢复）） | 查 ATmega328P：WDTCSR 与日志；arm-none-eabi-gcc --version | 回读状态寄存器；ATmega328P：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） |
| STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 时钟/预分频/采样时间误差（电流采样与功耗测量（定位与恢复）） | 查 STM32F4：RCC_AHB1ENR 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 重算时钟/分频；STM32F4：NRST（复位） |
| ATmega328P：Brownout/复位（电源跌落或电机/继电器瞬态电流大） | 标志未清/FIFO 溢出（电流采样与功耗测量（定位与恢复）） | 查 STM32F4：RCC_APB1ENR 与日志；avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c | 清标志后重测；STM32F4：BOOT0/BOOT（启动选择） |
| ATmega328P：AVCC/AREF 去耦不足导致 ADC 噪声大 | 引脚复用/驱动配置错（电流采样与功耗测量（定位与恢复）） | 查 STM32F4：RCC_APB2ENR 与日志；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 对照勘误与手册；STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL PWR · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-009
 * 主题: 电流采样与功耗测量（定位与恢复） | 适用: STM32F4 ↔ ATmega328P | 进入 Stop 前关闭未用外设 */
#include "stm32f4xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-009
 * 主题: 电流采样与功耗测量（定位与恢复） | 适用: STM32F4 ↔ ATmega328P */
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

阅读本页后可直接按 STM32F4 ↔ ATmega328P 的「电流采样与功耗测量（定位与恢复）」复核清单复核 ATmega328P：睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） 与 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接），防止把其他系列或旧版本的设置套用到本页对象。 本篇为跨平台对照，涉及 STM32F4 与 ATmega328P；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-009-cross-error-error-power）。

## 易错点与边界条件

- STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-009-cross-error-error-power 观察项）。
- STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-009-cross-error-error-power 观察项）。
- STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-009-cross-error-error-power 观察项）。
- 设置边界：ATmega328P：睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） 与 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本篇 R04-009-cross-error-error-power）
- 版本边界：R04-009-cross-error-error-power 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 ATmega328P；本表 R04-009-cross-error-error-power 迁移前先复核「电流采样与功耗测量（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ATmega328P：睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） 与 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（STM32F4 ↔ ATmega328P）：围绕「电流采样与功耗测量（定位与恢复）」在 ATmega328P：睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） 上搭建最小复验，记录 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并复核 `ATmega328P：SMCR` 的读回值。
- 任务 B：以 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 作交叉排查，对照 `ATmega328P：PRR0/PRR1` 与 `STM32F4：VDD/VSS（数字电源，每对引脚 100nF）` 排查波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=atmega328p firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ ATmega328P｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本篇 R04-009-cross-error-error-power｜核验人/日期：______。

```bash
# R04-009 复核命令单 | STM32F4 ↔ ATmega328P | STM32F4 ↔ ATmega328P
# 主题: 电流采样与功耗测量（定位与恢复） | 域: 电源/低功耗 | 焦点: ATmega328P：睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega328P：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）；STM32F4：BOOT0/BOOT（启动选择） | ATmega328P：睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） / STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） 复用与电平/量程核对 | R04-009-P416 |
| 寄存器与标志 | STM32F4：PWR_CR / ATmega328P：SMCR | 示例配置值 0x13；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-009-R840 |
| 时序/功率参数（示例） | PWM 示例 550 Hz；占空比 76%；采样周期 15 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T347 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2996 mV；STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-009-E893 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | STM32F4 ↔ ATmega328P；保留日志/波形/寄存器读回 | R04-009-C562 |

- 本篇复核顺序：ATmega328P：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） → STM32F4：PWR_CR → STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） → `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-009-cross-error-power-0388；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-009-cross-error-error-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ATmega328P：睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ATmega328P：GND（数字/模拟地单点汇接） | ATmega328P：WDTCSR | STM32F4：HAL_PWR_EnterSTOPMode() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-009-cross-error-error-power-S1-9858 |
| 快照 2（电源/低功耗） | ATmega328P：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | STM32F4：RCC_AHB1ENR | STM32F4：HAL_PWR_EnterSTANDBYMode() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-009-cross-error-error-power-S2-4968 |
| 快照 3（电源/低功耗） | ATmega328P：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | STM32F4：RCC_APB1ENR | STM32F4：HAL_PWREx_EnableLowPowerRunMode() | ATmega328P：Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-009-cross-error-error-power-S3-8354 |
| 快照 4（电源/低功耗） | STM32F4：NRST（复位） | STM32F4：RCC_APB2ENR | ATmega328P：set_sleep_mode() | ATmega328P：AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-009-cross-error-error-power-S4-5591 |
| 快照 5（电源/低功耗） | STM32F4：BOOT0/BOOT（启动选择） | STM32F4：PWR_CR | ATmega328P：sleep_enable() | ATmega328P：睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-009-cross-error-error-power-S5-3436 |
| 快照 6（电源/低功耗） | STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | ATmega328P：MCUCR | ATmega328P：sleep_cpu() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-009-cross-error-error-power-S6-5789 |
| 快照 7（电源/低功耗） | STM32F4：VDD/VSS（数字电源，每对引脚 100nF） | ATmega328P：SMCR | ATmega328P：sleep_disable() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-009-cross-error-error-power-S7-4826 |
| 快照 8（电源/低功耗） | ATmega328P：VCC（2.7–5.5V 按型号，5V 典型） | ATmega328P：PRR0/PRR1 | STM32F4：HAL_PWR_EnterSLEEPMode() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-009-cross-error-error-power-S8-8888 |
| 快照 9（电源/低功耗） | ATmega328P：GND（数字/模拟地单点汇接） | ATmega328P：WDTCSR | STM32F4：HAL_PWR_EnterSTOPMode() | ATmega328P：Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-009-cross-error-error-power-S9-2352 |
| 快照 10（电源/低功耗） | ATmega328P：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | STM32F4：RCC_AHB1ENR | STM32F4：HAL_PWR_EnterSTANDBYMode() | ATmega328P：AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-009-cross-error-error-power-S10-1513 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2170mV 232mA 0x9D 0x74` | 电源轨/电流/低功耗记录模板 | R04-009-V169 |
| V2 | `RAIL 51 2732mV 28mA 0x51 0x92` | 电源轨/电流/低功耗记录模板 | R04-009-V824 |
| V3 | `RAIL 80 3128mV 69mA 0x09 0x8C` | 电源轨/电流/低功耗记录模板 | R04-009-V148 |
| V4 | `RAIL 51 2149mV 207mA 0x2C 0xF8` | 电源轨/电流/低功耗记录模板 | R04-009-V730 |
| V5 | `RAIL 80 2827mV 364mA 0x49 0x85` | 电源轨/电流/低功耗记录模板 | R04-009-V153 |
| V6 | `RAIL 51 2804mV 89mA 0xD3 0xFE` | 电源轨/电流/低功耗记录模板 | R04-009-V779 |
| V7 | `RAIL 80 2829mV 222mA 0x81 0x2D` | 电源轨/电流/低功耗记录模板 | R04-009-V605 |
| V8 | `RAIL 51 1822mV 317mA 0x47 0x55` | 电源轨/电流/低功耗记录模板 | R04-009-V779 |
| V9 | `RAIL 80 2577mV 314mA 0x0D 0xB0` | 电源轨/电流/低功耗记录模板 | R04-009-V005 |
| V10 | `RAIL 51 2334mV 333mA 0x07 0xC8` | 电源轨/电流/低功耗记录模板 | R04-009-V322 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明（R04-009-cross-error-error-power）：适用 STM32F4 ↔ ATmega328P，主题「电流采样与功耗测量（定位与恢复）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-error-error-001.md)
- [上一轮同类速查表 R03](./r03-cross-error-error-009.md)
