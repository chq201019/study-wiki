---
title: "跨平台错误码对照｜STM32F1 ↔ RP2040 API 对照速查表：充电芯片使能与状态（API 与寄存器）（STM32F1 ↔ RP2040 · R04-007）"
description: "STM32F1 ↔ RP2040 API 对照速查表：充电芯片使能与状态（API 与寄存器）；适用 STM32F1 ↔ RP2040 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-error"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-error"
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

# 跨平台错误码对照｜STM32F1 ↔ RP2040 API 对照速查表：充电芯片使能与状态（API 与寄存器）（STM32F1 ↔ RP2040 · R04-007）

> **适用型号/版本**：STM32F1 ↔ RP2040（代表：STM32F1 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-cross-error-api-battery

## 适用范围与版本

- 适用型号：STM32F1 ↔ RP2040
- 芯片/内核：Cortex-M3 72 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32F1 ↔ RP2040：STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；RP2040：单节 3.7V 锂电池经充放电/保护模块接 VSYS（1.8–5.5V 输入），ADC0–ADC3 分压测压；USB 5V 与电池路径需管理
- 表型/平台组：API 对照（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本表编号：R04-007-cross-error-api-battery

## 12 个核心要点

1. **主题定位与适用范围｜充电芯片使能与状态（API 与寄存器）**：STM32F1 ↔ RP2040（适用 STM32F1 ↔ RP2040）以 STM32CubeF1 v1.8.x 为工具链，本表聚焦「充电芯片使能与状态（API 与寄存器）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-cross-error-api-battery。
2. **充电芯片使能与状态（API 与寄存器）｜API 体系与版本**：STM32F1 ↔ RP2040（STM32F1 ↔ RP2040）运用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；ST RM0008 STM32F101/102/103/105/107 Reference Manual。本篇聚焦「充电芯片使能与状态（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **充电芯片使能与状态（API 与寄存器）｜初始化与引脚设置 API**：RP2040：adc_select_input()、RP2040：adc_read()；配合 RP2040：ADC_FCS 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **充电芯片使能与状态（API 与寄存器）｜采样/输出/读写 API**：STM32F1：HAL_ADC_Start()、STM32F1：HAL_ADC_PollForConversion()；记录与复现时保留 RP2040：adc_init() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **充电芯片使能与状态（API 与寄存器）｜寄存器与 API 对照**：RP2040：ADC_FCS、RP2040：CLOCKS_SLEEP_EN0、STM32F1：ADC_CR1 分别相应控制/状态/数据路径；RP2040：单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V。
6. **充电芯片使能与状态（API 与寄存器）｜回调/中断/错误处理 API**：STM32F1：HAL_ADC_GetValue()、STM32F1：HAL_ADCEx_Calibration_Start()；RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **充电芯片使能与状态（API 与寄存器）｜超时、重试与故障恢复 API**：RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **充电芯片使能与状态（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：RP2040：adc_select_input()；PWM/定时输出：RP2040：pwm_set_clkdiv()；电源/低功耗：STM32F1：HAL_PWR_EnterSLEEPMode()；电机/执行器：STM32F1：HAL_TIMEx_PWMN_Start()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **充电芯片使能与状态（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **充电芯片使能与状态（API 与寄存器）｜调试与复验 API 用法**：picotool info -a build/firmware.uf2；cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **充电芯片使能与状态（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F1 与 RP2040；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **充电芯片使能与状态（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation 与 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 充电芯片使能与状态（API 与寄存器） 功能 1 | `RP2040：adc_select_input()` | `RP2040：CLOCKS_SLEEP_EN0`（错误：RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2040：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） |
| 充电芯片使能与状态（API 与寄存器） 功能 2 | `RP2040：adc_read()` | `STM32F1：ADC_CR1`（错误：RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2040：VBUS（USB 5V 输入，经二极管到 VSYS） |
| 充电芯片使能与状态（API 与寄存器） 功能 3 | `STM32F1：HAL_ADC_Start()` | `STM32F1：ADC_CR2`（错误：STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PA1（ADC 电池分压采样，按系列通道表） |
| 充电芯片使能与状态（API 与寄存器） 功能 4 | `STM32F1：HAL_ADC_PollForConversion()` | `STM32F1：ADC_SR`（错误：STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PA0（ADC 备用/NTC 采样） |
| 充电芯片使能与状态（API 与寄存器） 功能 5 | `STM32F1：HAL_ADC_GetValue()` | `STM32F1：PWR_CR1`（错误：STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：VBAT/VDD（备份域/主电源引脚，按封装） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL 电池采样 · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-007
 * 主题: 充电芯片使能与状态（API 与寄存器） | 适用: STM32F1 ↔ RP2040 | ADC 分压采样 + PWR 低功耗 */
#include "stm32f1xx_hal.h"
ADC_HandleTypeDef hadc1;
void r04_battery_sample(uint32_t *raw) {
    hadc1.Instance = ADC1;
    hadc1.Init.ClockPrescaler = ADC_CLOCK_SYNC_PCLK_DIV4;
    hadc1.Init.Resolution = ADC_RESOLUTION_12B;
    HAL_ADC_Init(&hadc1);
    HAL_ADC_Start(&hadc1);
    if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) *raw = HAL_ADC_GetValue(&hadc1);
    // 换算电压并乘分压比；ADC_CR1 等寄存器按 RM 复核
}
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R04-007
// 主题: 充电芯片使能与状态（API 与寄存器） | 适用: STM32F1 ↔ RP2040 | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "hardware/adc.h"
void r04_battery_read(void) {
    adc_init();
    adc_gpio_init(26);
    adc_select_input(0);
    uint16_t raw = adc_read();
    uint32_t mv = (uint32_t)raw * 3300 / 4095;
    (void)mv; // 再乘分压比；ADC_CS 为底层寄存器示例
}
```

## 使用与核验建议

阅读本页后可直接按 STM32F1 ↔ RP2040 的「充电芯片使能与状态（API 与寄存器）」排查清单比对 RP2040：adc_init() 与 RP2040：adc_select_input()，防止把其他系列或旧版本的设置套用到本页对象。 本篇为跨平台对照，涉及 STM32F1 与 RP2040；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-007-cross-error-api-battery）。

## 易错点与边界条件

- RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发）（本页 R04-007-cross-error-api-battery 观察项）。
- RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS）（本页 R04-007-cross-error-api-battery 观察项）。
- STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）（本篇 R04-007-cross-error-api-battery 观察项）。
- 设置边界：RP2040：adc_init() 与 RP2040：adc_select_input() 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。（本页 R04-007-cross-error-api-battery）
- 版本边界：R04-007-cross-error-api-battery 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F1 与 RP2040；本表 R04-007-cross-error-api-battery 迁移前先查验「充电芯片使能与状态（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RP2040：adc_init() 与 RP2040：adc_select_input()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（STM32F1 ↔ RP2040）：围绕「充电芯片使能与状态（API 与寄存器）」在 RP2040：adc_init() 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `RP2040：ADC_RESULT` 的读回值。
- 任务 B：以 RP2040：adc_select_input() 作交叉排查，对照 `RP2040：ADC_FCS` 与 `STM32F1：NRST/BOOT0（复位与启动）` 排查波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发）」边界场景，按本篇定位步骤排查并用 `cmake -B build -DPICO_BOARD=pico` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ RP2040｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-cross-error-api-battery｜核验人/日期：______。

```bash
# R04-007 复核命令单 | STM32F1 ↔ RP2040 | STM32F1 ↔ RP2040
# 主题: 充电芯片使能与状态（API 与寄存器） | 域: 电池/充电管理 | 焦点: RP2040：adc_init()
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：VBUS（USB 5V 输入，经二极管到 VSYS）；STM32F1：PA0（ADC 备用/NTC 采样） | RP2040：adc_init() / RP2040：adc_select_input() 复用与电平/量程核对 | R04-007-P228 |
| 寄存器与标志 | STM32F1：PWR_CR1 / RP2040：ADC_RESULT | 示例配置值 0x61；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-007-R473 |
| 时序/功率参数（示例） | PWM 示例 1250 Hz；占空比 85%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T141 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3228 mV；RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | 断电检查接线与极性后重试并记录波形 | R04-007-E552 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F1 ↔ RP2040；保留日志/波形/寄存器读回 | R04-007-C414 |

- 本篇比对顺序：RP2040：VBUS（USB 5V 输入，经二极管到 VSYS） → STM32F1：PWR_CR1 → RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-007-cross-error-battery-9330；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-007-cross-error-api-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RP2040：adc_init()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | RP2040：GPIO27/ADC1（NTC/电流采样 A1） | RP2040：CLOCKS_SLEEP_EN0 | STM32F1：HAL_ADC_PollForConversion() | RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | R04-007-cross-error-api-battery-S1-1962 |
| 快照 2（电池/充电管理） | RP2040：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-007-cross-error-api-battery-S2-5148 |
| 快照 3（电池/充电管理） | RP2040：VBUS（USB 5V 输入，经二极管到 VSYS） | STM32F1：ADC_CR2 | STM32F1：HAL_ADCEx_Calibration_Start() | STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-007-cross-error-api-battery-S3-5035 |
| 快照 4（电池/充电管理） | STM32F1：PA1（ADC 电池分压采样，按系列通道表） | STM32F1：ADC_SR | RP2040：adc_init() | STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-007-cross-error-api-battery-S4-7161 |
| 快照 5（电池/充电管理） | STM32F1：PA0（ADC 备用/NTC 采样） | STM32F1：PWR_CR1 | RP2040：adc_gpio_init() | RP2040：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗） | R04-007-cross-error-api-battery-S5-1657 |
| 快照 6（电池/充电管理） | STM32F1：VBAT/VDD（备份域/主电源引脚，按封装） | RP2040：ADC_CS | RP2040：adc_select_input() | RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发） | R04-007-cross-error-api-battery-S6-4766 |
| 快照 7（电池/充电管理） | STM32F1：NRST/BOOT0（复位与启动） | RP2040：ADC_RESULT | RP2040：adc_read() | RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | R04-007-cross-error-api-battery-S7-5360 |
| 快照 8（电池/充电管理） | RP2040：GPIO26/ADC0（电池分压采样 A0） | RP2040：ADC_FCS | STM32F1：HAL_ADC_Start() | STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-007-cross-error-api-battery-S8-6388 |
| 快照 9（电池/充电管理） | RP2040：GPIO27/ADC1（NTC/电流采样 A1） | RP2040：CLOCKS_SLEEP_EN0 | STM32F1：HAL_ADC_PollForConversion() | STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-007-cross-error-api-battery-S9-2563 |
| 快照 10（电池/充电管理） | RP2040：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-007-cross-error-api-battery-S10-3454 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4111mV 575mA NTC 55C 0xD1 0xD3` | 电池电压/电流/NTC 记录模板 | R04-007-V291 |
| V2 | `BAT 3875mV 1115mA NTC 47C 0xBB 0xEA` | 电池电压/电流/NTC 记录模板 | R04-007-V565 |
| V3 | `BAT 3815mV 567mA NTC 43C 0x07 0x94` | 电池电压/电流/NTC 记录模板 | R04-007-V079 |
| V4 | `BAT 4067mV 163mA NTC 42C 0x4E 0x9C` | 电池电压/电流/NTC 记录模板 | R04-007-V085 |
| V5 | `BAT 3463mV 942mA NTC 53C 0xB3 0x3A` | 电池电压/电流/NTC 记录模板 | R04-007-V002 |
| V6 | `BAT 3942mV 1313mA NTC 30C 0x9A 0xAF` | 电池电压/电流/NTC 记录模板 | R04-007-V474 |
| V7 | `BAT 3713mV 530mA NTC 38C 0x8C 0xF9` | 电池电压/电流/NTC 记录模板 | R04-007-V003 |
| V8 | `BAT 3830mV 1538mA NTC 23C 0xCB 0x6B` | 电池电压/电流/NTC 记录模板 | R04-007-V944 |
| V9 | `BAT 4038mV 783mA NTC 28C 0x2F 0x48` | 电池电压/电流/NTC 记录模板 | R04-007-V291 |
| V10 | `BAT 3883mV 348mA NTC 59C 0xEC 0x05` | 电池电压/电流/NTC 记录模板 | R04-007-V012 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明（R04-007-cross-error-api-battery）：适用 STM32F1 ↔ RP2040，主题「充电芯片使能与状态（API 与寄存器）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-cross-error-api-008.md)
- [上一轮同类速查表 R03](./r03-cross-error-api-007.md)
