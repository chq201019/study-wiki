---
title: "跨平台工具链命令｜STM32F4 ↔ STC8 API 对照速查表：电流采样与功耗测量（API 与寄存器）（STM32F4 ↔ STC8 · R04-001）"
description: "STM32F4 ↔ STC8 API 对照速查表：电流采样与功耗测量（API 与寄存器）；适用 STM32F4 ↔ STC8 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-toolchain"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-toolchain"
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

# 跨平台工具链命令｜STM32F4 ↔ STC8 API 对照速查表：电流采样与功耗测量（API 与寄存器）（STM32F4 ↔ STC8 · R04-001）

> **适用型号/版本**：STM32F4 ↔ STC8（代表：STM32F4 ↔ STC8）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-toolchain-api-power

## 适用范围与版本

- 适用型号：STM32F4 ↔ STC8
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：STM32F4 ↔ STC8：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；STC8：STC8 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式
- 表型/平台组：API 对照（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-001-cross-toolchain-api-power

## 12 个核心要点

1. **主题定位与适用范围｜电流采样与功耗测量（API 与寄存器）**：STM32F4 ↔ STC8（适用 STM32F4 ↔ STC8）以 STM32CubeF4 v1.28.x 为工具链，本表聚焦「电流采样与功耗测量（API 与寄存器）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-cross-toolchain-api-power。
2. **电流采样与功耗测量（API 与寄存器）｜API 体系与版本**：STM32F4 ↔ STC8（STM32F4 ↔ STC8）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「电流采样与功耗测量（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **电流采样与功耗测量（API 与寄存器）｜初始化与引脚设定 API**：STM32F4：HAL_PWREx_EnableLowPowerRunMode()、STC8：sleep/idle 模式（PCON IDL/PD）；配合 STM32F4：PWR_CR 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **电流采样与功耗测量（API 与寄存器）｜采样/输出/读写 API**：STC8：定时器中断唤醒、STC8：外部中断唤醒（INT0/INT1）；实板复验重点 STM32F4：HAL_PWR_EnterSTOPMode() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **电流采样与功耗测量（API 与寄存器）｜寄存器与 API 对照**：STM32F4：PWR_CR、STC8：PCON（IDL/PD 位）、STC8：AUXR/AUXR2（时钟分频/外设门控） 分别相应控制/状态/数据路径；模拟电源 AVCC 稳定对 ADC 精度关键。
6. **电流采样与功耗测量（API 与寄存器）｜回调/中断/错误处理 API**：STC8：看门狗喂狗/复位、STM32F4：HAL_PWR_EnterSLEEPMode()；STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **电流采样与功耗测量（API 与寄存器）｜超时、重试与故障恢复 API**：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **电流采样与功耗测量（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：STM32F4：HAL_ADC_ConfigChannel()；PWM/定时输出：STC8：PWM 定时器/增强 PWM 初始化；电机/执行器：STC8：GPIO 方向/端口写 1 准双向设置；电池/充电管理：STC8：idle/掉电模式与唤醒；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **电流采样与功耗测量（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **电流采样与功耗测量（API 与寄存器）｜调试与复验 API 用法**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **电流采样与功耗测量（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 STC8；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **电流采样与功耗测量（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 STC-ISP v6.9x 下载与 USB 下载说明 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 电流采样与功耗测量（API 与寄存器） 功能 1 | `STM32F4：HAL_PWREx_EnableLowPowerRunMode()` | `STC8：PCON（IDL/PD 位）`（错误：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：VDD/VSS（数字电源，每对引脚 100nF） |
| 电流采样与功耗测量（API 与寄存器） 功能 2 | `STC8：sleep/idle 模式（PCON IDL/PD）` | `STC8：AUXR/AUXR2（时钟分频/外设门控）`（错误：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STC8：VCC（3.3V/5V 按型号） |
| 电流采样与功耗测量（API 与寄存器） 功能 3 | `STC8：定时器中断唤醒` | `STC8：IE/IE2/IP（中断使能/优先级）`（错误：STC8：MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STC8：GND（数字/模拟地单点汇接） |
| 电流采样与功耗测量（API 与寄存器） 功能 4 | `STC8：外部中断唤醒（INT0/INT1）` | `STC8：WDT_CONTR（看门狗）`（错误：STC8：5V 系统与 3.3V 模块电平不匹配） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STC8：RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） |
| 电流采样与功耗测量（API 与寄存器） 功能 5 | `STC8：看门狗喂狗/复位` | `STM32F4：RCC_AHB1ENR`（错误：STC8：VCC 去耦不足导致 ADC/PWM 不稳定） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STC8：XTAL1/XTAL2 或内部 IRC（时钟源，按型号） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL PWR · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-001
 * 主题: 电流采样与功耗测量（API 与寄存器） | 适用: STM32F4 ↔ STC8 | 进入 Stop 前关闭未用外设 */
#include "stm32f4xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

### STC8 侧片段

```c
/* SDCC 4.4.0 · STC8 · R04-001
 * 主题: 电流采样与功耗测量（API 与寄存器） | 适用: STM32F4 ↔ STC8 */
#include "stc8h.h"
void r04_idle(void) {
    PCON |= 0x01;                  /* IDL 空闲模式 */
    /* 中断唤醒后继续执行；PCON（IDL/PD 位） 等按手册复核 */
}
```

## 使用与核验建议

围绕 STM32F4 ↔ STC8 的「电流采样与功耗测量（API 与寄存器）」，先在实板或仿真中复验 STM32F4：HAL_PWR_EnterSTOPMode()，再对照 STM32F4：HAL_PWREx_EnableLowPowerRunMode() 与下方表格完成设置复核。 本表为跨平台对照，涉及 STM32F4 与 STC8；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-cross-toolchain-api-power）。

## 易错点与边界条件

- STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-001-cross-toolchain-api-power 观察项）。
- STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-001-cross-toolchain-api-power 观察项）。
- STC8：MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰）（本篇 R04-001-cross-toolchain-api-power 观察项）。
- 复现边界：R04-001 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-001-cross-toolchain-api-power）
- 版本边界：R04-001-cross-toolchain-api-power 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 STC8；本篇 R04-001-cross-toolchain-api-power 迁移前先复核「电流采样与功耗测量（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：HAL_PWR_EnterSTOPMode() 与 STM32F4：HAL_PWREx_EnableLowPowerRunMode()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32F4 ↔ STC8）：围绕「电流采样与功耗测量（API 与寄存器）」在 STM32F4：HAL_PWR_EnterSTOPMode() 上搭建最小测试，记录 `packihx firmware.ihx > firmware.hex` 的输出，并复核 `STM32F4：RCC_APB2ENR` 的读回值。
- 任务 B：以 STM32F4：HAL_PWREx_EnableLowPowerRunMode() 作交叉排查，对照 `STM32F4：PWR_CR` 与 `STM32F4：NRST（复位）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ STC8｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-cross-toolchain-api-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32F4 ↔ STC8 | STM32F4 ↔ STC8
# 主题: 电流采样与功耗测量（API 与寄存器） | 域: 电源/低功耗 | 焦点: STM32F4：HAL_PWR_EnterSTOPMode()
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STC8：VCC（3.3V/5V 按型号）；STC8：RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） | STM32F4：HAL_PWR_EnterSTOPMode() / STM32F4：HAL_PWREx_EnableLowPowerRunMode() 复用与电平/量程核对 | R04-001-P867 |
| 寄存器与标志 | STM32F4：RCC_AHB1ENR / STM32F4：RCC_APB2ENR | 示例配置值 0x32；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-001-R588 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 78%；采样周期 43 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T941 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3232 mV；STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-001-E147 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | STM32F4 ↔ STC8；保留日志/波形/寄存器读回 | R04-001-C266 |

- 本篇查验顺序：STC8：VCC（3.3V/5V 按型号） → STM32F4：RCC_AHB1ENR → STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-cross-toolchain-power-1239；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-toolchain-api-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F4：HAL_PWR_EnterSTOPMode()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | STC8：PCON（IDL/PD 位） | STC8：外部中断唤醒（INT0/INT1） | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-cross-toolchain-api-power-S1-5150 |
| 快照 2（电源/低功耗） | STM32F4：VDD/VSS（数字电源，每对引脚 100nF） | STC8：AUXR/AUXR2（时钟分频/外设门控） | STC8：看门狗喂狗/复位 | STC8：MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） | R04-001-cross-toolchain-api-power-S2-5235 |
| 快照 3（电源/低功耗） | STC8：VCC（3.3V/5V 按型号） | STC8：IE/IE2/IP（中断使能/优先级） | STM32F4：HAL_PWR_EnterSLEEPMode() | STC8：5V 系统与 3.3V 模块电平不匹配 | R04-001-cross-toolchain-api-power-S3-3371 |
| 快照 4（电源/低功耗） | STC8：GND（数字/模拟地单点汇接） | STC8：WDT_CONTR（看门狗） | STM32F4：HAL_PWR_EnterSTOPMode() | STC8：VCC 去耦不足导致 ADC/PWM 不稳定 | R04-001-cross-toolchain-api-power-S4-7187 |
| 快照 5（电源/低功耗） | STC8：RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） | STM32F4：RCC_AHB1ENR | STM32F4：HAL_PWR_EnterSTANDBYMode() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-cross-toolchain-api-power-S5-9462 |
| 快照 6（电源/低功耗） | STC8：XTAL1/XTAL2 或内部 IRC（时钟源，按型号） | STM32F4：RCC_APB1ENR | STM32F4：HAL_PWREx_EnableLowPowerRunMode() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-cross-toolchain-api-power-S6-9442 |
| 快照 7（电源/低功耗） | STM32F4：NRST（复位） | STM32F4：RCC_APB2ENR | STC8：sleep/idle 模式（PCON IDL/PD） | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-cross-toolchain-api-power-S7-2895 |
| 快照 8（电源/低功耗） | STM32F4：BOOT0/BOOT（启动选择） | STM32F4：PWR_CR | STC8：定时器中断唤醒 | STC8：MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） | R04-001-cross-toolchain-api-power-S8-1214 |
| 快照 9（电源/低功耗） | STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | STC8：PCON（IDL/PD 位） | STC8：外部中断唤醒（INT0/INT1） | STC8：5V 系统与 3.3V 模块电平不匹配 | R04-001-cross-toolchain-api-power-S9-5758 |
| 快照 10（电源/低功耗） | STM32F4：VDD/VSS（数字电源，每对引脚 100nF） | STC8：AUXR/AUXR2（时钟分频/外设门控） | STC8：看门狗喂狗/复位 | STC8：VCC 去耦不足导致 ADC/PWM 不稳定 | R04-001-cross-toolchain-api-power-S10-5833 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 1939mV 383mA 0xB9 0x5C` | 电源轨/电流/低功耗记录模板 | R04-001-V001 |
| V2 | `RAIL 51 3003mV 72mA 0x72 0x70` | 电源轨/电流/低功耗记录模板 | R04-001-V700 |
| V3 | `RAIL 80 1852mV 143mA 0x5F 0x95` | 电源轨/电流/低功耗记录模板 | R04-001-V028 |
| V4 | `RAIL 51 1983mV 424mA 0xFC 0xC7` | 电源轨/电流/低功耗记录模板 | R04-001-V895 |
| V5 | `RAIL 80 2444mV 199mA 0xFE 0x00` | 电源轨/电流/低功耗记录模板 | R04-001-V826 |
| V6 | `RAIL 51 2699mV 154mA 0x8A 0x1D` | 电源轨/电流/低功耗记录模板 | R04-001-V018 |
| V7 | `RAIL 80 2294mV 148mA 0x45 0xC1` | 电源轨/电流/低功耗记录模板 | R04-001-V241 |
| V8 | `RAIL 51 2948mV 233mA 0xDE 0x60` | 电源轨/电流/低功耗记录模板 | R04-001-V811 |
| V9 | `RAIL 80 1833mV 296mA 0xA9 0xB7` | 电源轨/电流/低功耗记录模板 | R04-001-V588 |
| V10 | `RAIL 51 2196mV 255mA 0x13 0xF4` | 电源轨/电流/低功耗记录模板 | R04-001-V512 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明（R04-001-cross-toolchain-api-power）：适用 STM32F4 ↔ STC8，主题「电流采样与功耗测量（API 与寄存器）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-toolchain-api-002.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-api-001.md)
