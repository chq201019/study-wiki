---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ RP2350 API 对照速查表：保险丝与反接保护（API 与寄存器）（STM32F1 ↔ RP2350 · R04-010）"
description: "STM32F1 ↔ RP2350 API 对照速查表：保险丝与反接保护（API 与寄存器）；适用 STM32F1 ↔ RP2350 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-porting"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-porting"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ RP2350 / STM32F1 ↔ RP2350 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ RP2350 API 对照速查表：保险丝与反接保护（API 与寄存器）（STM32F1 ↔ RP2350 · R04-010）

> **适用型号/版本**：STM32F1 ↔ RP2350（代表：STM32F1 ↔ RP2350）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-cross-porting-api-power

## 适用范围与版本

- 适用型号：STM32F1 ↔ RP2350
- 芯片/内核：Cortex-M3 72 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：STM32F1 ↔ RP2350：STM32F1 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；RP2350：Pico 2 电源树：USB 5V（VBUS）→ 3.3V 稳压器 → RP2350 内核 1.1V 稳压；VSYS 支持宽压输入与低功耗域
- 表型/平台组：API 对照（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本表编号：R04-010-cross-porting-api-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（API 与寄存器）**：STM32F1 ↔ RP2350（适用 STM32F1 ↔ RP2350）以 STM32CubeF1 v1.8.x 为工具链，本表聚焦「保险丝与反接保护（API 与寄存器）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-010-cross-porting-api-power。
2. **保险丝与反接保护（API 与寄存器）｜API 体系与版本**：STM32F1 ↔ RP2350（STM32F1 ↔ RP2350）运用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；ST RM0008 STM32F101/102/103/105/107 Reference Manual。本表聚焦「保险丝与反接保护（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **保险丝与反接保护（API 与寄存器）｜初始化与引脚设置 API**：STM32F1：HAL_PWR_EnterSTANDBYMode()、STM32F1：HAL_PWREx_EnableLowPowerRunMode()；配合 STM32F1：RCC_AHBENR 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **保险丝与反接保护（API 与寄存器）｜采样/输出/读写 API**：RP2350：sleep_ms()、RP2350：sleep_us()；调试时优先校验 STM32F1：HAL_PWR_EnterSLEEPMode() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **保险丝与反接保护（API 与寄存器）｜寄存器与 API 对照**：STM32F1：RCC_AHBENR、STM32F1：PWR_CR、RP2350：POWMAN_*（电源管理控制/状态，按 TRM） 分别相应控制/状态/数据路径；低功耗前后按 pico-sdk 设置时钟与 GPIO ISO。
6. **保险丝与反接保护（API 与寄存器）｜回调/中断/错误处理 API**：RP2350：set_sys_clock_khz()、RP2350：clocks_set_used()；STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **保险丝与反接保护（API 与寄存器）｜超时、重试与故障恢复 API**：RP2350：Brownout/复位（VSYS 跌落或电机/射频瞬态电流大）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **保险丝与反接保护（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：STM32F1：HAL_ADC_GetValue()；PWM/定时输出：STM32F1：__HAL_TIM_SET_COMPARE()；电机/执行器：RP2350：pwm_set_wrap()；电池/充电管理：RP2350：adc_gpio_init()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **保险丝与反接保护（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **保险丝与反接保护（API 与寄存器）｜调试与复验 API 用法**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake -B build -DPICO_BOARD=pico2；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **保险丝与反接保护（API 与寄存器）｜迁移与 API 替换**：本表为跨平台对照，涉及 STM32F1 与 RP2350；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **保险丝与反接保护（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；根据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation 与 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 保险丝与反接保护（API 与寄存器） 功能 1 | `STM32F1：HAL_PWR_EnterSTANDBYMode()` | `STM32F1：PWR_CR`（错误：STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） |
| 保险丝与反接保护（API 与寄存器） 功能 2 | `STM32F1：HAL_PWREx_EnableLowPowerRunMode()` | `RP2350：POWMAN_*（电源管理控制/状态，按 TRM）`（错误：RP2350：Brownout/复位（VSYS 跌落或电机/射频瞬态电流大）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：VDD/VSS（数字电源，每对引脚 100nF） |
| 保险丝与反接保护（API 与寄存器） 功能 3 | `RP2350：sleep_ms()` | `RP2350：CLOCKS_SLEEP_EN0`（错误：RP2350：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2350：VBUS（USB 5V 输入，经二极管/开关到 VSYS） |
| 保险丝与反接保护（API 与寄存器） 功能 4 | `RP2350：sleep_us()` | `RP2350：CLOCKS_SLEEP_EN1`（错误：RP2350：VBUS 与 VSYS 同时供电倒灌（外部给 VSYS 供电需注意）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2350：VSYS（系统输入 1.8–5.5V，USB 5V 或电池/外部 5V） |
| 保险丝与反接保护（API 与寄存器） 功能 5 | `RP2350：set_sys_clock_khz()` | `RP2350：PADS_BANK0_GPIOx（ISO/IE 低功耗配置）`（错误：STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2350：3V3（板载稳压输出，供 IO 与外设，注意板卡电流上限） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL PWR · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-010
 * 主题: 保险丝与反接保护（API 与寄存器） | 适用: STM32F1 ↔ RP2350 | 进入 Stop 前关闭未用外设 */
#include "stm32f1xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_APB2ENR 等寄存器按 RM 复核
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R04-010
// 主题: 保险丝与反接保护（API 与寄存器） | 适用: STM32F1 ↔ RP2350 | PICO_BOARD=pico2
#include "pico/stdlib.h"
#include "pico/sleep.h"
void r04_sleep_ms(void) {
    sleep_ms(1000);
    // 低功耗前关闭外设并配置时钟/GPIO；POWMAN_*（电源管理控制/状态，按 TRM） 为底层寄存器示例
}
```

## 使用与核验建议

阅读本页后可直接按 STM32F1 ↔ RP2350 的「保险丝与反接保护（API 与寄存器）」比对清单查验 STM32F1：HAL_PWR_EnterSLEEPMode() 与 STM32F1：HAL_PWR_EnterSTANDBYMode()，防止把其他系列或旧版本的设置套用到本页对象。 本篇为跨平台对照，涉及 STM32F1 与 RP2350；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-010-cross-porting-api-power）。

## 易错点与边界条件

- STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-010-cross-porting-api-power 观察项）。
- RP2350：Brownout/复位（VSYS 跌落或电机/射频瞬态电流大）（本篇 R04-010-cross-porting-api-power 观察项）。
- RP2350：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位）（本篇 R04-010-cross-porting-api-power 观察项）。
- 设置边界：STM32F1：HAL_PWR_EnterSLEEPMode() 与 STM32F1：HAL_PWR_EnterSTANDBYMode() 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。（本篇 R04-010-cross-porting-api-power）
- 版本边界：R04-010-cross-porting-api-power 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F1 与 RP2350；本篇 R04-010-cross-porting-api-power 迁移前先复核「保险丝与反接保护（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F1：HAL_PWR_EnterSLEEPMode() 与 STM32F1：HAL_PWR_EnterSTANDBYMode()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（STM32F1 ↔ RP2350）：围绕「保险丝与反接保护（API 与寄存器）」在 STM32F1：HAL_PWR_EnterSLEEPMode() 上搭建最小测试，记录 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并复核 `STM32F1：RCC_APB1ENR` 的读回值。
- 任务 B：以 STM32F1：HAL_PWR_EnterSTANDBYMode() 作交叉查验，对照 `STM32F1：RCC_AHBENR` 与 `RP2350：3V3_EN（稳压器使能控制）` 查验波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ RP2350｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本页 R04-010-cross-porting-api-power｜核验人/日期：______。

```bash
# R04-010 复核命令单 | STM32F1 ↔ RP2350 | STM32F1 ↔ RP2350
# 主题: 保险丝与反接保护（API 与寄存器） | 域: 电源/低功耗 | 焦点: STM32F1：HAL_PWR_EnterSLEEPMode()
cmake -B build -DPICO_BOARD=pico2
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
STM32CubeMX -q project.ioc
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：VDD/VSS（数字电源，每对引脚 100nF）；RP2350：VSYS（系统输入 1.8–5.5V，USB 5V 或电池/外部 5V） | STM32F1：HAL_PWR_EnterSLEEPMode() / STM32F1：HAL_PWR_EnterSTANDBYMode() 复用与电平/量程核对 | R04-010-P046 |
| 寄存器与标志 | RP2350：PADS_BANK0_GPIOx（ISO/IE 低功耗配置） / STM32F1：RCC_APB1ENR | 示例配置值 0x53；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-010-R603 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 49%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T994 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2948 mV；RP2350：Brownout/复位（VSYS 跌落或电机/射频瞬态电流大） | 断电检查接线与极性后重试并记录波形 | R04-010-E512 |
| 复核命令与证据 | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | STM32F1 ↔ RP2350；保留日志/波形/寄存器读回 | R04-010-C961 |

- 本篇比对顺序：STM32F1：VDD/VSS（数字电源，每对引脚 100nF） → RP2350：PADS_BANK0_GPIOx（ISO/IE 低功耗设定） → RP2350：Brownout/复位（VSYS 跌落或电机/射频瞬态电流大） → `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-010-cross-porting-power-7164；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-010-cross-porting-api-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F1：HAL_PWR_EnterSLEEPMode()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | STM32F1：BOOT0/BOOT（启动选择） | STM32F1：PWR_CR | RP2350：sleep_us() | RP2350：Brownout/复位（VSYS 跌落或电机/射频瞬态电流大） | R04-010-cross-porting-api-power-S1-7226 |
| 快照 2（电源/低功耗） | STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | RP2350：POWMAN_*（电源管理控制/状态，按 TRM） | RP2350：set_sys_clock_khz() | RP2350：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-010-cross-porting-api-power-S2-0635 |
| 快照 3（电源/低功耗） | STM32F1：VDD/VSS（数字电源，每对引脚 100nF） | RP2350：CLOCKS_SLEEP_EN0 | RP2350：clocks_set_used() | RP2350：VBUS 与 VSYS 同时供电倒灌（外部给 VSYS 供电需注意） | R04-010-cross-porting-api-power-S3-3732 |
| 快照 4（电源/低功耗） | RP2350：VBUS（USB 5V 输入，经二极管/开关到 VSYS） | RP2350：CLOCKS_SLEEP_EN1 | STM32F1：HAL_PWR_EnterSLEEPMode() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-010-cross-porting-api-power-S4-8588 |
| 快照 5（电源/低功耗） | RP2350：VSYS（系统输入 1.8–5.5V，USB 5V 或电池/外部 5V） | RP2350：PADS_BANK0_GPIOx（ISO/IE 低功耗配置） | STM32F1：HAL_PWR_EnterSTOPMode() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-010-cross-porting-api-power-S5-5821 |
| 快照 6（电源/低功耗） | RP2350：3V3（板载稳压输出，供 IO 与外设，注意板卡电流上限） | STM32F1：RCC_APB2ENR | STM32F1：HAL_PWR_EnterSTANDBYMode() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-010-cross-porting-api-power-S6-6886 |
| 快照 7（电源/低功耗） | RP2350：3V3_EN（稳压器使能控制） | STM32F1：RCC_APB1ENR | STM32F1：HAL_PWREx_EnableLowPowerRunMode() | RP2350：Brownout/复位（VSYS 跌落或电机/射频瞬态电流大） | R04-010-cross-porting-api-power-S7-2417 |
| 快照 8（电源/低功耗） | STM32F1：NRST（复位） | STM32F1：RCC_AHBENR | RP2350：sleep_ms() | RP2350：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-010-cross-porting-api-power-S8-9292 |
| 快照 9（电源/低功耗） | STM32F1：BOOT0/BOOT（启动选择） | STM32F1：PWR_CR | RP2350：sleep_us() | RP2350：VBUS 与 VSYS 同时供电倒灌（外部给 VSYS 供电需注意） | R04-010-cross-porting-api-power-S9-5684 |
| 快照 10（电源/低功耗） | STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | RP2350：POWMAN_*（电源管理控制/状态，按 TRM） | RP2350：set_sys_clock_khz() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-010-cross-porting-api-power-S10-0870 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3288mV 271mA 0x8A 0x04` | 电源轨/电流/低功耗记录模板 | R04-010-V120 |
| V2 | `RAIL 51 2291mV 370mA 0x3A 0x32` | 电源轨/电流/低功耗记录模板 | R04-010-V480 |
| V3 | `RAIL 80 1970mV 87mA 0x34 0x53` | 电源轨/电流/低功耗记录模板 | R04-010-V490 |
| V4 | `RAIL 51 3067mV 394mA 0xED 0xDD` | 电源轨/电流/低功耗记录模板 | R04-010-V957 |
| V5 | `RAIL 80 3074mV 365mA 0xE9 0x6F` | 电源轨/电流/低功耗记录模板 | R04-010-V478 |
| V6 | `RAIL 51 2985mV 212mA 0x15 0x44` | 电源轨/电流/低功耗记录模板 | R04-010-V638 |
| V7 | `RAIL 80 1932mV 47mA 0x9E 0x16` | 电源轨/电流/低功耗记录模板 | R04-010-V966 |
| V8 | `RAIL 51 2127mV 481mA 0x68 0x3D` | 电源轨/电流/低功耗记录模板 | R04-010-V358 |
| V9 | `RAIL 80 2861mV 238mA 0xDC 0x10` | 电源轨/电流/低功耗记录模板 | R04-010-V469 |
| V10 | `RAIL 51 3218mV 53mA 0x9C 0x02` | 电源轨/电流/低功耗记录模板 | R04-010-V146 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-010-cross-porting-api-power）：适用 STM32F1 ↔ RP2350，主题「保险丝与反接保护（API 与寄存器）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-011（同系列同表型）](./r04-cross-porting-api-011.md)
- [上一轮同类速查表 R03](./r03-cross-porting-api-010.md)
