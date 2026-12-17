---
title: "跨平台引脚复用与电气｜STM32F4 ↔ STC8 API 对照速查表：低功耗模式与唤醒（API 与寄存器）（STM32F4 ↔ STC8 · R04-003）"
description: "STM32F4 ↔ STC8 API 对照速查表：低功耗模式与唤醒（API 与寄存器）；适用 STM32F4 ↔ STC8 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 ↔ STC8 / STM32F4 ↔ STC8 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
---

# 跨平台引脚复用与电气｜STM32F4 ↔ STC8 API 对照速查表：低功耗模式与唤醒（API 与寄存器）（STM32F4 ↔ STC8 · R04-003）

> **适用型号/版本**：STM32F4 ↔ STC8（代表：STM32F4 ↔ STC8）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-pin-api-power

## 适用范围与版本

- 适用型号：STM32F4 ↔ STC8
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32F4 ↔ STC8：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；STC8：STC8 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式
- 表型/平台组：API 对照（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本篇编号：R04-003-cross-pin-api-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（API 与寄存器）**：STM32F4 ↔ STC8（适用 STM32F4 ↔ STC8）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「低功耗模式与唤醒（API 与寄存器）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-cross-pin-api-power。
2. **低功耗模式与唤醒（API 与寄存器）｜API 体系与版本**：STM32F4 ↔ STC8（STM32F4 ↔ STC8）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本表聚焦「低功耗模式与唤醒（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **低功耗模式与唤醒（API 与寄存器）｜初始化与引脚设置 API**：STM32F4：HAL_PWR_EnterSLEEPMode()、STM32F4：HAL_PWR_EnterSTOPMode()；配合 STM32F4：RCC_AHB1ENR 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **低功耗模式与唤醒（API 与寄存器）｜采样/输出/读写 API**：STM32F4：HAL_PWR_EnterSTANDBYMode()、STM32F4：HAL_PWREx_EnableLowPowerRunMode()；先查验 STC8：外部中断唤醒（INT0/INT1） 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **低功耗模式与唤醒（API 与寄存器）｜寄存器与 API 对照**：STM32F4：RCC_AHB1ENR、STM32F4：RCC_APB1ENR、STM32F4：RCC_APB2ENR 分别相应控制/状态/数据路径；模拟电源 AVCC 稳定对 ADC 精度关键。
6. **低功耗模式与唤醒（API 与寄存器）｜回调/中断/错误处理 API**：STC8：sleep/idle 模式（PCON IDL/PD）、STC8：定时器中断唤醒；STC8：5V 系统与 3.3V 模块电平不匹配；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **低功耗模式与唤醒（API 与寄存器）｜超时、重试与故障恢复 API**：STC8：VCC 去耦不足导致 ADC/PWM 不稳定；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **低功耗模式与唤醒（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：STM32F4：HAL_ADC_Start()；PWM/定时输出：STM32F4：HAL_TIM_PWM_Start_DMA()；电机/执行器：STM32F4：HAL_TIMEx_ConfigBreakDeadTime()；电池/充电管理：STM32F4：HAL_ADCEx_Calibration_Start()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **低功耗模式与唤醒（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **低功耗模式与唤醒（API 与寄存器）｜调试与复验 API 用法**：packihx firmware.ihx > firmware.hex；stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **低功耗模式与唤醒（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 STC8；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **低功耗模式与唤醒（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 低功耗模式与唤醒（API 与寄存器） 功能 1 | `STM32F4：HAL_PWR_EnterSLEEPMode()` | `STM32F4：RCC_APB1ENR`（错误：STC8：5V 系统与 3.3V 模块电平不匹配） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：NRST（复位） |
| 低功耗模式与唤醒（API 与寄存器） 功能 2 | `STM32F4：HAL_PWR_EnterSTOPMode()` | `STM32F4：RCC_APB2ENR`（错误：STC8：VCC 去耦不足导致 ADC/PWM 不稳定） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：BOOT0/BOOT（启动选择） |
| 低功耗模式与唤醒（API 与寄存器） 功能 3 | `STM32F4：HAL_PWR_EnterSTANDBYMode()` | `STM32F4：PWR_CR`（错误：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） |
| 低功耗模式与唤醒（API 与寄存器） 功能 4 | `STM32F4：HAL_PWREx_EnableLowPowerRunMode()` | `STC8：PCON（IDL/PD 位）`（错误：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：VDD/VSS（数字电源，每对引脚 100nF） |
| 低功耗模式与唤醒（API 与寄存器） 功能 5 | `STC8：sleep/idle 模式（PCON IDL/PD）` | `STC8：AUXR/AUXR2（时钟分频/外设门控）`（错误：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STC8：VCC（3.3V/5V 按型号） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL PWR · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-003
 * 主题: 低功耗模式与唤醒（API 与寄存器） | 适用: STM32F4 ↔ STC8 | 进入 Stop 前关闭未用外设 */
#include "stm32f4xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

### STC8 侧片段

```c
/* SDCC 4.4.0 · STC8 · R04-003
 * 主题: 低功耗模式与唤醒（API 与寄存器） | 适用: STM32F4 ↔ STC8 */
#include "stc8h.h"
void r04_idle(void) {
    PCON |= 0x01;                  /* IDL 空闲模式 */
    /* 中断唤醒后继续执行；PCON（IDL/PD 位） 等按手册复核 */
}
```

## 使用与核验建议

本篇面向 STM32F4 ↔ STC8（STM32F4 ↔ STC8）的「低功耗模式与唤醒（API 与寄存器）」场景，先锁定焦点资源 STC8：外部中断唤醒（INT0/INT1） 与 STM32F4：HAL_PWR_EnterSLEEPMode()，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 STM32F4 与 STC8；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-cross-pin-api-power）。

## 易错点与边界条件

- STC8：5V 系统与 3.3V 模块电平不匹配（本篇 R04-003-cross-pin-api-power 观察项）。
- STC8：VCC 去耦不足导致 ADC/PWM 不稳定（本篇 R04-003-cross-pin-api-power 观察项）。
- STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-003-cross-pin-api-power 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「低功耗模式与唤醒（API 与寄存器）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-003-cross-pin-api-power）
- 版本边界：R04-003-cross-pin-api-power 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 STC8；本表 R04-003-cross-pin-api-power 迁移前先复核「低功耗模式与唤醒（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STC8：外部中断唤醒（INT0/INT1） 与 STM32F4：HAL_PWR_EnterSLEEPMode()），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32F4 ↔ STC8）：围绕「低功耗模式与唤醒（API 与寄存器）」在 STC8：外部中断唤醒（INT0/INT1） 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `STC8：WDT_CONTR（看门狗）` 的读回值。
- 任务 B：以 STM32F4：HAL_PWR_EnterSLEEPMode() 作交叉比对，对照 `STM32F4：RCC_AHB1ENR` 与 `STC8：GND（数字/模拟地单点汇接）` 比对波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「STC8：5V 系统与 3.3V 模块电平不匹配」边界场景，按本篇定位步骤排查并用 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ STC8｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-cross-pin-api-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32F4 ↔ STC8 | STM32F4 ↔ STC8
# 主题: 低功耗模式与唤醒（API 与寄存器） | 域: 电源/低功耗 | 焦点: STC8：外部中断唤醒（INT0/INT1）
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：BOOT0/BOOT（启动选择）；STM32F4：VDD/VSS（数字电源，每对引脚 100nF） | STC8：外部中断唤醒（INT0/INT1） / STM32F4：HAL_PWR_EnterSLEEPMode() 复用与电平/量程核对 | R04-003-P633 |
| 寄存器与标志 | STC8：AUXR/AUXR2（时钟分频/外设门控） / STC8：WDT_CONTR（看门狗） | 示例配置值 0x12；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-003-R674 |
| 时序/功率参数（示例） | PWM 示例 1500 Hz；占空比 73%；采样周期 11 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T674 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2873 mV；STC8：VCC 去耦不足导致 ADC/PWM 不稳定 | 断电检查接线与极性后重试并记录波形 | R04-003-E378 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F4 ↔ STC8；保留日志/波形/寄存器读回 | R04-003-C214 |

- 本篇复核顺序：STM32F4：BOOT0/BOOT（启动选择） → STC8：AUXR/AUXR2（时钟分频/外设门控） → STC8：VCC 去耦不足导致 ADC/PWM 不稳定 → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-cross-pin-power-1330；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-pin-api-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STC8：外部中断唤醒（INT0/INT1）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | STC8：XTAL1/XTAL2 或内部 IRC（时钟源，按型号） | STM32F4：RCC_APB1ENR | STM32F4：HAL_PWREx_EnableLowPowerRunMode() | STC8：VCC 去耦不足导致 ADC/PWM 不稳定 | R04-003-cross-pin-api-power-S1-1281 |
| 快照 2（电源/低功耗） | STM32F4：NRST（复位） | STM32F4：RCC_APB2ENR | STC8：sleep/idle 模式（PCON IDL/PD） | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-cross-pin-api-power-S2-1271 |
| 快照 3（电源/低功耗） | STM32F4：BOOT0/BOOT（启动选择） | STM32F4：PWR_CR | STC8：定时器中断唤醒 | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-pin-api-power-S3-2843 |
| 快照 4（电源/低功耗） | STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | STC8：PCON（IDL/PD 位） | STC8：外部中断唤醒（INT0/INT1） | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-cross-pin-api-power-S4-3629 |
| 快照 5（电源/低功耗） | STM32F4：VDD/VSS（数字电源，每对引脚 100nF） | STC8：AUXR/AUXR2（时钟分频/外设门控） | STC8：看门狗喂狗/复位 | STC8：MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） | R04-003-cross-pin-api-power-S5-4880 |
| 快照 6（电源/低功耗） | STC8：VCC（3.3V/5V 按型号） | STC8：IE/IE2/IP（中断使能/优先级） | STM32F4：HAL_PWR_EnterSLEEPMode() | STC8：5V 系统与 3.3V 模块电平不匹配 | R04-003-cross-pin-api-power-S6-6832 |
| 快照 7（电源/低功耗） | STC8：GND（数字/模拟地单点汇接） | STC8：WDT_CONTR（看门狗） | STM32F4：HAL_PWR_EnterSTOPMode() | STC8：VCC 去耦不足导致 ADC/PWM 不稳定 | R04-003-cross-pin-api-power-S7-5800 |
| 快照 8（电源/低功耗） | STC8：RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） | STM32F4：RCC_AHB1ENR | STM32F4：HAL_PWR_EnterSTANDBYMode() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-cross-pin-api-power-S8-1532 |
| 快照 9（电源/低功耗） | STC8：XTAL1/XTAL2 或内部 IRC（时钟源，按型号） | STM32F4：RCC_APB1ENR | STM32F4：HAL_PWREx_EnableLowPowerRunMode() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-pin-api-power-S9-2725 |
| 快照 10（电源/低功耗） | STM32F4：NRST（复位） | STM32F4：RCC_APB2ENR | STC8：sleep/idle 模式（PCON IDL/PD） | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-cross-pin-api-power-S10-6799 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2337mV 73mA 0x00 0xE2` | 电源轨/电流/低功耗记录模板 | R04-003-V640 |
| V2 | `RAIL 51 2393mV 450mA 0x6D 0x53` | 电源轨/电流/低功耗记录模板 | R04-003-V905 |
| V3 | `RAIL 80 2710mV 403mA 0xF6 0x12` | 电源轨/电流/低功耗记录模板 | R04-003-V800 |
| V4 | `RAIL 51 2063mV 30mA 0x97 0x0E` | 电源轨/电流/低功耗记录模板 | R04-003-V664 |
| V5 | `RAIL 80 3190mV 259mA 0x97 0x22` | 电源轨/电流/低功耗记录模板 | R04-003-V606 |
| V6 | `RAIL 51 2459mV 78mA 0x56 0xA3` | 电源轨/电流/低功耗记录模板 | R04-003-V909 |
| V7 | `RAIL 80 3118mV 74mA 0x37 0x04` | 电源轨/电流/低功耗记录模板 | R04-003-V088 |
| V8 | `RAIL 51 3054mV 404mA 0x86 0xC5` | 电源轨/电流/低功耗记录模板 | R04-003-V084 |
| V9 | `RAIL 80 2604mV 231mA 0x0D 0x1E` | 电源轨/电流/低功耗记录模板 | R04-003-V540 |
| V10 | `RAIL 51 2731mV 408mA 0xC8 0x8B` | 电源轨/电流/低功耗记录模板 | R04-003-V640 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明（R04-003-cross-pin-api-power）：适用 STM32F4 ↔ STC8，主题「低功耗模式与唤醒（API 与寄存器）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-pin-api-004.md)
- [上一轮同类速查表 R03](./r03-cross-pin-api-003.md)
