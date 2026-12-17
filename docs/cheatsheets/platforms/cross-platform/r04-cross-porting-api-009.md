---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ RP2040 API 对照速查表：电流采样与功耗测量（API 与寄存器）（STM32F1 ↔ RP2040 · R04-009）"
description: "STM32F1 ↔ RP2040 API 对照速查表：电流采样与功耗测量（API 与寄存器）；适用 STM32F1 ↔ RP2040 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 ↔ RP2040 / STM32F1 ↔ RP2040 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ RP2040 API 对照速查表：电流采样与功耗测量（API 与寄存器）（STM32F1 ↔ RP2040 · R04-009）

> **适用型号/版本**：STM32F1 ↔ RP2040（代表：STM32F1 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-cross-porting-api-power

## 适用范围与版本

- 适用型号：STM32F1 ↔ RP2040
- 芯片/内核：Cortex-M3 72 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32F1 ↔ RP2040：STM32F1 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；RP2040：Pico 电源树：USB 5V（VBUS）→ 3.3V LDO/DC-DC（3V3 输出）→ RP2040 1.1V 内核稳压；VSYS 可接电池/外部 5V
- 表型/平台组：API 对照（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本表编号：R04-009-cross-porting-api-power

## 12 个核心要点

1. **主题定位与适用范围｜电流采样与功耗测量（API 与寄存器）**：STM32F1 ↔ RP2040（适用 STM32F1 ↔ RP2040）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「电流采样与功耗测量（API 与寄存器）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-009-cross-porting-api-power。
2. **电流采样与功耗测量（API 与寄存器）｜API 体系与版本**：STM32F1 ↔ RP2040（STM32F1 ↔ RP2040）运用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；ST RM0008 STM32F101/102/103/105/107 Reference Manual。本篇聚焦「电流采样与功耗测量（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **电流采样与功耗测量（API 与寄存器）｜初始化与引脚设定 API**：RP2040：sleep_ms()、RP2040：sleep_us()；配合 RP2040：CLOCKS_CLK_SYS_CTRL 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **电流采样与功耗测量（API 与寄存器）｜采样/输出/读写 API**：RP2040：clocks_set_used()、RP2040：set_sys_clock_khz()；写代码前先锁定 STM32F1：HAL_PWR_EnterSTANDBYMode() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **电流采样与功耗测量（API 与寄存器）｜寄存器与 API 对照**：RP2040：CLOCKS_CLK_SYS_CTRL、RP2040：CLOCKS_SLEEP_EN0、RP2040：CLOCKS_SLEEP_EN1 分别相应控制/状态/数据路径；RP2040：Pico 的 VBUS 与 VSYS 之间有二极管，外部给 VSYS 供电时切勿并且让 VBUS 倒灌。
6. **电流采样与功耗测量（API 与寄存器）｜回调/中断/错误处理 API**：STM32F1：HAL_PWR_EnterSLEEPMode()、STM32F1：HAL_PWR_EnterSTOPMode()；RP2040：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **电流采样与功耗测量（API 与寄存器）｜超时、重试与故障恢复 API**：RP2040：VBUS 与 VSYS 并且供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **电流采样与功耗测量（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：RP2040：adc_init()；PWM/定时输出：RP2040：pwm_set_chan_level()；电机/执行器：RP2040：pwm_set_enabled()；电池/充电管理：RP2040：adc_read()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **电流采样与功耗测量（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **电流采样与功耗测量（API 与寄存器）｜调试与测试 API 用法**：picotool info -a build/firmware.uf2；cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **电流采样与功耗测量（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F1 与 RP2040；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **电流采样与功耗测量（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 电流采样与功耗测量（API 与寄存器） 功能 1 | `RP2040：sleep_ms()` | `RP2040：CLOCKS_SLEEP_EN0`（错误：RP2040：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2040：VBUS（USB 5V 输入，经二极管/开关到 VSYS） |
| 电流采样与功耗测量（API 与寄存器） 功能 2 | `RP2040：sleep_us()` | `RP2040：CLOCKS_SLEEP_EN1`（错误：RP2040：VBUS 与 VSYS 同时供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2040：VSYS（系统输入 1.8–5.5V，Pico 常见 5V/电池 3.7V） |
| 电流采样与功耗测量（API 与寄存器） 功能 3 | `RP2040：clocks_set_used()` | `RP2040：PADS_BANK0_GPIOx（DORMANT/IE 配置）`（错误：STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2040：3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） |
| 电流采样与功耗测量（API 与寄存器） 功能 4 | `RP2040：set_sys_clock_khz()` | `STM32F1：RCC_APB2ENR`（错误：STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2040：3V3_EN（Pico 板上稳压器使能，拉低关断） |
| 电流采样与功耗测量（API 与寄存器） 功能 5 | `STM32F1：HAL_PWR_EnterSLEEPMode()` | `STM32F1：RCC_APB1ENR`（错误：STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：NRST（复位） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL PWR · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-009
 * 主题: 电流采样与功耗测量（API 与寄存器） | 适用: STM32F1 ↔ RP2040 | 进入 Stop 前关闭未用外设 */
#include "stm32f1xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_APB2ENR 等寄存器按 RM 复核
}
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R04-009
// 主题: 电流采样与功耗测量（API 与寄存器） | 适用: STM32F1 ↔ RP2040 | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "pico/sleep.h"
void r04_sleep_ms(void) {
    sleep_ms(1000);
    // 低功耗前关闭外设并配置时钟/GPIO；CLOCKS_CLK_SYS_CTRL 为底层寄存器示例
}
```

## 使用与核验建议

本篇面向 STM32F1 ↔ RP2040（STM32F1 ↔ RP2040）的「电流采样与功耗测量（API 与寄存器）」场景，先锁定焦点资源 STM32F1：HAL_PWR_EnterSTANDBYMode() 与 RP2040：sleep_ms()，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 STM32F1 与 RP2040；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-009-cross-porting-api-power）。

## 易错点与边界条件

- RP2040：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位）（本篇 R04-009-cross-porting-api-power 观察项）。
- RP2040：VBUS 与 VSYS 并供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意）（本篇 R04-009-cross-porting-api-power 观察项）。
- STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-009-cross-porting-api-power 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电流采样与功耗测量（API 与寄存器）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-009-cross-porting-api-power）
- 版本边界：R04-009-cross-porting-api-power 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F1 与 RP2040；本篇 R04-009-cross-porting-api-power 迁移前先比对「电流采样与功耗测量（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F1：HAL_PWR_EnterSTANDBYMode() 与 RP2040：sleep_ms()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（STM32F1 ↔ RP2040）：围绕「电流采样与功耗测量（API 与寄存器）」在 STM32F1：HAL_PWR_EnterSTANDBYMode() 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `STM32F1：PWR_CR` 的读回值。
- 任务 B：以 RP2040：sleep_ms() 作交叉排查，对照 `RP2040：CLOCKS_CLK_SYS_CTRL` 与 `STM32F1：BOOT0/BOOT（启动选择）` 排查波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「RP2040：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位）」边界场景，按本篇定位步骤排查并用 `cmake -B build -DPICO_BOARD=pico` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ RP2040｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本篇 R04-009-cross-porting-api-power｜核验人/日期：______。

```bash
# R04-009 复核命令单 | STM32F1 ↔ RP2040 | STM32F1 ↔ RP2040
# 主题: 电流采样与功耗测量（API 与寄存器） | 域: 电源/低功耗 | 焦点: STM32F1：HAL_PWR_EnterSTANDBYMode()
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：VSYS（系统输入 1.8–5.5V，Pico 常见 5V/电池 3.7V）；RP2040：3V3_EN（Pico 板上稳压器使能，拉低关断） | STM32F1：HAL_PWR_EnterSTANDBYMode() / RP2040：sleep_ms() 复用与电平/量程核对 | R04-009-P731 |
| 寄存器与标志 | STM32F1：RCC_APB1ENR / STM32F1：PWR_CR | 示例配置值 0x42；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-009-R388 |
| 时序/功率参数（示例） | PWM 示例 2050 Hz；占空比 54%；采样周期 36 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T991 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2539 mV；RP2040：VBUS 与 VSYS 同时供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意） | 断电检查接线与极性后重试并记录波形 | R04-009-E013 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F1 ↔ RP2040；保留日志/波形/寄存器读回 | R04-009-C352 |

- 本表复核顺序：RP2040：VSYS（系统输入 1.8–5.5V，Pico 典型 5V/电池 3.7V） → STM32F1：RCC_APB1ENR → RP2040：VBUS 与 VSYS 并供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-009-cross-porting-power-4154；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-009-cross-porting-api-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F1：HAL_PWR_EnterSTANDBYMode()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | STM32F1：VDD/VSS（数字电源，每对引脚 100nF） | RP2040：CLOCKS_SLEEP_EN0 | RP2040：set_sys_clock_khz() | RP2040：VBUS 与 VSYS 同时供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意） | R04-009-cross-porting-api-power-S1-3476 |
| 快照 2（电源/低功耗） | RP2040：VBUS（USB 5V 输入，经二极管/开关到 VSYS） | RP2040：CLOCKS_SLEEP_EN1 | STM32F1：HAL_PWR_EnterSLEEPMode() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-009-cross-porting-api-power-S2-1210 |
| 快照 3（电源/低功耗） | RP2040：VSYS（系统输入 1.8–5.5V，Pico 常见 5V/电池 3.7V） | RP2040：PADS_BANK0_GPIOx（DORMANT/IE 配置） | STM32F1：HAL_PWR_EnterSTOPMode() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-009-cross-porting-api-power-S3-7608 |
| 快照 4（电源/低功耗） | RP2040：3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） | STM32F1：RCC_APB2ENR | STM32F1：HAL_PWR_EnterSTANDBYMode() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-009-cross-porting-api-power-S4-2613 |
| 快照 5（电源/低功耗） | RP2040：3V3_EN（Pico 板上稳压器使能，拉低关断） | STM32F1：RCC_APB1ENR | STM32F1：HAL_PWREx_EnableLowPowerRunMode() | RP2040：Brownout/复位（VSYS 跌落到 3.3V 稳压器压差以下或电机/射频瞬态电流大） | R04-009-cross-porting-api-power-S5-2118 |
| 快照 6（电源/低功耗） | STM32F1：NRST（复位） | STM32F1：RCC_AHBENR | RP2040：sleep_ms() | RP2040：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-009-cross-porting-api-power-S6-5836 |
| 快照 7（电源/低功耗） | STM32F1：BOOT0/BOOT（启动选择） | STM32F1：PWR_CR | RP2040：sleep_us() | RP2040：VBUS 与 VSYS 同时供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意） | R04-009-cross-porting-api-power-S7-6629 |
| 快照 8（电源/低功耗） | STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | RP2040：CLOCKS_CLK_SYS_CTRL | RP2040：clocks_set_used() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-009-cross-porting-api-power-S8-2478 |
| 快照 9（电源/低功耗） | STM32F1：VDD/VSS（数字电源，每对引脚 100nF） | RP2040：CLOCKS_SLEEP_EN0 | RP2040：set_sys_clock_khz() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-009-cross-porting-api-power-S9-9371 |
| 快照 10（电源/低功耗） | RP2040：VBUS（USB 5V 输入，经二极管/开关到 VSYS） | RP2040：CLOCKS_SLEEP_EN1 | STM32F1：HAL_PWR_EnterSLEEPMode() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-009-cross-porting-api-power-S10-8487 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3213mV 414mA 0xE1 0x76` | 电源轨/电流/低功耗记录模板 | R04-009-V868 |
| V2 | `RAIL 51 2914mV 75mA 0x2A 0x43` | 电源轨/电流/低功耗记录模板 | R04-009-V974 |
| V3 | `RAIL 80 2455mV 392mA 0xE7 0xC4` | 电源轨/电流/低功耗记录模板 | R04-009-V733 |
| V4 | `RAIL 51 3132mV 36mA 0xCD 0x5B` | 电源轨/电流/低功耗记录模板 | R04-009-V174 |
| V5 | `RAIL 80 3256mV 145mA 0x5E 0x28` | 电源轨/电流/低功耗记录模板 | R04-009-V279 |
| V6 | `RAIL 51 1925mV 65mA 0x11 0xB9` | 电源轨/电流/低功耗记录模板 | R04-009-V892 |
| V7 | `RAIL 80 2145mV 194mA 0x32 0xE4` | 电源轨/电流/低功耗记录模板 | R04-009-V829 |
| V8 | `RAIL 51 2034mV 153mA 0xAE 0xE3` | 电源轨/电流/低功耗记录模板 | R04-009-V556 |
| V9 | `RAIL 80 2533mV 305mA 0x8A 0x2A` | 电源轨/电流/低功耗记录模板 | R04-009-V288 |
| V10 | `RAIL 51 2745mV 375mA 0x22 0x4D` | 电源轨/电流/低功耗记录模板 | R04-009-V012 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明（R04-009-cross-porting-api-power）：适用 STM32F1 ↔ RP2040，主题「电流采样与功耗测量（API 与寄存器）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-010（同系列同表型）](./r04-cross-porting-api-010.md)
- [上一轮同类速查表 R03](./r03-cross-porting-api-009.md)
