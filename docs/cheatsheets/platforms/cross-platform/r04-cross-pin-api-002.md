---
title: "跨平台引脚复用与电气｜STM32F4 ↔ 经典 8051 API 对照速查表：模拟电源 AVCC/VDDA 与参考（API 与寄存器）（STM32F4 ↔ 经典 8051 · R04-002）"
description: "STM32F4 ↔ 经典 8051 API 对照速查表：模拟电源 AVCC/VDDA 与参考（API 与寄存器）；适用 STM32F4 ↔ 经典 8051 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 ↔ 经典 8051 / STM32F4 ↔ 经典 8051 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
---

# 跨平台引脚复用与电气｜STM32F4 ↔ 经典 8051 API 对照速查表：模拟电源 AVCC/VDDA 与参考（API 与寄存器）（STM32F4 ↔ 经典 8051 · R04-002）

> **适用型号/版本**：STM32F4 ↔ 经典 8051（代表：STM32F4 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-pin-api-power

## 适用范围与版本

- 适用型号：STM32F4 ↔ 经典 8051
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32F4 ↔ 经典 8051：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；经典 8051：经典 8051 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式
- 表型/平台组：API 对照（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本表编号：R04-002-cross-pin-api-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（API 与寄存器）**：STM32F4 ↔ 经典 8051（适用 STM32F4 ↔ 经典 8051）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「模拟电源 AVCC/VDDA 与参考（API 与寄存器）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-cross-pin-api-power。
2. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜API 体系与版本**：STM32F4 ↔ 经典 8051（STM32F4 ↔ 经典 8051）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「模拟电源 AVCC/VDDA 与参考（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜初始化与引脚设定 API**：STM32F4：HAL_PWR_EnterSTANDBYMode()、STM32F4：HAL_PWREx_EnableLowPowerRunMode()；配合 STM32F4：RCC_APB2ENR 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜采样/输出/读写 API**：经典 8051：sleep/idle 模式（PCON IDL/PD）、经典 8051：定时器中断唤醒；调试时优先查明 STM32F4：HAL_PWR_EnterSLEEPMode() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜寄存器与 API 对照**：STM32F4：RCC_APB2ENR、STM32F4：PWR_CR、经典 8051：PCON（IDL/PD 位） 分别相应控制/状态/数据路径；进入低功耗前断开调试器以免漏电。
6. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜回调/中断/错误处理 API**：经典 8051：外部中断唤醒（INT0/INT1）、经典 8051：看门狗喂狗/复位；STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜超时、重试与故障恢复 API**：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：STM32F4：HAL_ADC_GetValue()；PWM/定时输出：STM32F4：__HAL_TIM_SET_COMPARE()；电机/执行器：经典 8051：定时器 0/1 初始化与中断；电池/充电管理：经典 8051：软件/硬件滤波；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜调试与测试 API 用法**：STM32CubeMX -q project.ioc；arm-none-eabi-gcc --version；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 经典 8051；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 模拟电源 AVCC/VDDA 与参考（API 与寄存器） 功能 1 | `STM32F4：HAL_PWR_EnterSTANDBYMode()` | `STM32F4：PWR_CR`（错误：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） |
| 模拟电源 AVCC/VDDA 与参考（API 与寄存器） 功能 2 | `STM32F4：HAL_PWREx_EnableLowPowerRunMode()` | `经典 8051：PCON（IDL/PD 位）`（错误：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：VDD/VSS（数字电源，每对引脚 100nF） |
| 模拟电源 AVCC/VDDA 与参考（API 与寄存器） 功能 3 | `经典 8051：sleep/idle 模式（PCON IDL/PD）` | `经典 8051：AUXR/AUXR2（时钟分频/外设门控）`（错误：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 经典 8051：VCC（3.3V/5V 按型号） |
| 模拟电源 AVCC/VDDA 与参考（API 与寄存器） 功能 4 | `经典 8051：定时器中断唤醒` | `经典 8051：IE/IE2/IP（中断使能/优先级）`（错误：经典 8051：MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 经典 8051：GND（数字/模拟地单点汇接） |
| 模拟电源 AVCC/VDDA 与参考（API 与寄存器） 功能 5 | `经典 8051：外部中断唤醒（INT0/INT1）` | `经典 8051：WDT_CONTR（看门狗）`（错误：经典 8051：5V 系统与 3.3V 模块电平不匹配） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 经典 8051：RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL PWR · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-002
 * 主题: 模拟电源 AVCC/VDDA 与参考（API 与寄存器） | 适用: STM32F4 ↔ 经典 8051 | 进入 Stop 前关闭未用外设 */
#include "stm32f4xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 · 经典 8051 · R04-002
 * 主题: 模拟电源 AVCC/VDDA 与参考（API 与寄存器） | 适用: STM32F4 ↔ 经典 8051 */
#include "8051.h"
void r04_idle(void) {
    PCON |= 0x01;                  /* IDL 空闲模式 */
    /* 中断唤醒后继续执行；PCON（IDL/PD 位） 等按手册复核 */
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F4 ↔ 经典 8051 的「模拟电源 AVCC/VDDA 与参考（API 与寄存器）」查验清单复核 STM32F4：HAL_PWR_EnterSLEEPMode() 与 STM32F4：HAL_PWR_EnterSTANDBYMode()，防止把其他系列或旧版本的设置套用到本篇对象。 本表为跨平台对照，涉及 STM32F4 与 经典 8051；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-pin-api-power）。

## 易错点与边界条件

- STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-002-cross-pin-api-power 观察项）。
- STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-002-cross-pin-api-power 观察项）。
- STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-002-cross-pin-api-power 观察项）。
- 设置边界：STM32F4：HAL_PWR_EnterSLEEPMode() 与 STM32F4：HAL_PWR_EnterSTANDBYMode() 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本篇 R04-002-cross-pin-api-power）
- 版本边界：R04-002-cross-pin-api-power 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 经典 8051；本篇 R04-002-cross-pin-api-power 迁移前先复核「模拟电源 AVCC/VDDA 与参考（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：HAL_PWR_EnterSLEEPMode() 与 STM32F4：HAL_PWR_EnterSTANDBYMode()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32F4 ↔ 经典 8051）：围绕「模拟电源 AVCC/VDDA 与参考（API 与寄存器）」在 STM32F4：HAL_PWR_EnterSLEEPMode() 上搭建最小测试，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并查验 `STM32F4：RCC_APB1ENR` 的读回值。
- 任务 B：以 STM32F4：HAL_PWR_EnterSTANDBYMode() 作交叉排查，对照 `STM32F4：RCC_APB2ENR` 与 `经典 8051：XTAL1/XTAL2 或内部 IRC（时钟源，按型号）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ 经典 8051｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-cross-pin-api-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32F4 ↔ 经典 8051 | STM32F4 ↔ 经典 8051
# 主题: 模拟电源 AVCC/VDDA 与参考（API 与寄存器） | 域: 电源/低功耗 | 焦点: STM32F4：HAL_PWR_EnterSLEEPMode()
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：VDD/VSS（数字电源，每对引脚 100nF）；经典 8051：GND（数字/模拟地单点汇接） | STM32F4：HAL_PWR_EnterSLEEPMode() / STM32F4：HAL_PWR_EnterSTANDBYMode() 复用与电平/量程核对 | R04-002-P302 |
| 寄存器与标志 | 经典 8051：WDT_CONTR（看门狗） / STM32F4：RCC_APB1ENR | 示例配置值 0x69；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-002-R215 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 25%；采样周期 20 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T974 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3173 mV；STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-002-E905 |
| 复核命令与证据 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | STM32F4 ↔ 经典 8051；保留日志/波形/寄存器读回 | R04-002-C386 |

- 本篇复核顺序：STM32F4：VDD/VSS（数字电源，每对引脚 100nF） → 经典 8051：WDT_CONTR（看门狗） → STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） → `sdcc -mmcs51 --model-large -o firmware.ihx main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-cross-pin-power-1752；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-pin-api-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F4：HAL_PWR_EnterSLEEPMode()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | STM32F4：BOOT0/BOOT（启动选择） | STM32F4：PWR_CR | 经典 8051：定时器中断唤醒 | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-cross-pin-api-power-S1-7031 |
| 快照 2（电源/低功耗） | STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | 经典 8051：PCON（IDL/PD 位） | 经典 8051：外部中断唤醒（INT0/INT1） | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-cross-pin-api-power-S2-7652 |
| 快照 3（电源/低功耗） | STM32F4：VDD/VSS（数字电源，每对引脚 100nF） | 经典 8051：AUXR/AUXR2（时钟分频/外设门控） | 经典 8051：看门狗喂狗/复位 | 经典 8051：MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） | R04-002-cross-pin-api-power-S3-2303 |
| 快照 4（电源/低功耗） | 经典 8051：VCC（3.3V/5V 按型号） | 经典 8051：IE/IE2/IP（中断使能/优先级） | STM32F4：HAL_PWR_EnterSLEEPMode() | 经典 8051：5V 系统与 3.3V 模块电平不匹配 | R04-002-cross-pin-api-power-S4-3811 |
| 快照 5（电源/低功耗） | 经典 8051：GND（数字/模拟地单点汇接） | 经典 8051：WDT_CONTR（看门狗） | STM32F4：HAL_PWR_EnterSTOPMode() | 经典 8051：VCC 去耦不足导致 ADC/PWM 不稳定 | R04-002-cross-pin-api-power-S5-5745 |
| 快照 6（电源/低功耗） | 经典 8051：RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） | STM32F4：RCC_AHB1ENR | STM32F4：HAL_PWR_EnterSTANDBYMode() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-cross-pin-api-power-S6-3970 |
| 快照 7（电源/低功耗） | 经典 8051：XTAL1/XTAL2 或内部 IRC（时钟源，按型号） | STM32F4：RCC_APB1ENR | STM32F4：HAL_PWREx_EnableLowPowerRunMode() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-cross-pin-api-power-S7-2996 |
| 快照 8（电源/低功耗） | STM32F4：NRST（复位） | STM32F4：RCC_APB2ENR | 经典 8051：sleep/idle 模式（PCON IDL/PD） | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-cross-pin-api-power-S8-5914 |
| 快照 9（电源/低功耗） | STM32F4：BOOT0/BOOT（启动选择） | STM32F4：PWR_CR | 经典 8051：定时器中断唤醒 | 经典 8051：MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） | R04-002-cross-pin-api-power-S9-5542 |
| 快照 10（电源/低功耗） | STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | 经典 8051：PCON（IDL/PD 位） | 经典 8051：外部中断唤醒（INT0/INT1） | 经典 8051：5V 系统与 3.3V 模块电平不匹配 | R04-002-cross-pin-api-power-S10-4822 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2837mV 336mA 0xE8 0xFB` | 电源轨/电流/低功耗记录模板 | R04-002-V001 |
| V2 | `RAIL 51 2776mV 482mA 0x00 0x03` | 电源轨/电流/低功耗记录模板 | R04-002-V089 |
| V3 | `RAIL 80 3042mV 334mA 0xFB 0xEF` | 电源轨/电流/低功耗记录模板 | R04-002-V294 |
| V4 | `RAIL 51 1994mV 77mA 0x2E 0x9E` | 电源轨/电流/低功耗记录模板 | R04-002-V161 |
| V5 | `RAIL 80 2037mV 491mA 0x52 0x5E` | 电源轨/电流/低功耗记录模板 | R04-002-V274 |
| V6 | `RAIL 51 3171mV 148mA 0x53 0xB9` | 电源轨/电流/低功耗记录模板 | R04-002-V741 |
| V7 | `RAIL 80 2468mV 230mA 0x85 0x25` | 电源轨/电流/低功耗记录模板 | R04-002-V361 |
| V8 | `RAIL 51 2790mV 225mA 0xDC 0x45` | 电源轨/电流/低功耗记录模板 | R04-002-V833 |
| V9 | `RAIL 80 2305mV 145mA 0x50 0x1E` | 电源轨/电流/低功耗记录模板 | R04-002-V731 |
| V10 | `RAIL 51 3245mV 135mA 0xF3 0x50` | 电源轨/电流/低功耗记录模板 | R04-002-V577 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明（R04-002-cross-pin-api-power）：适用 STM32F4 ↔ 经典 8051，主题「模拟电源 AVCC/VDDA 与参考（API 与寄存器）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-pin-api-003.md)
- [上一轮同类速查表 R03](./r03-cross-pin-api-002.md)
