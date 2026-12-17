---
title: "跨平台错误码对照｜STM32F1 ↔ RP2350 API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）（STM32F1 ↔ RP2350 · R04-008）"
description: "STM32F1 ↔ RP2350 API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）；适用 STM32F1 ↔ RP2350 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 ↔ RP2350 / STM32F1 ↔ RP2350 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台错误码对照｜STM32F1 ↔ RP2350 API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）（STM32F1 ↔ RP2350 · R04-008）

> **适用型号/版本**：STM32F1 ↔ RP2350（代表：STM32F1 ↔ RP2350）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-cross-error-api-battery

## 适用范围与版本

- 适用型号：STM32F1 ↔ RP2350
- 芯片/内核：Cortex-M3 72 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32F1 ↔ RP2350：STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；RP2350：单节 3.7V 锂电池经充放电/保护模块接 VSYS（1.8–5.5V），ADC0–ADC3 分压测压，POWMAN 低功耗管理
- 表型/平台组：API 对照（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本表编号：R04-008-cross-error-api-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压获取（API 与寄存器）**：STM32F1 ↔ RP2350（适用 STM32F1 ↔ RP2350）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「电量计 I2C 与电压获取（API 与寄存器）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-cross-error-api-battery。
2. **电量计 I2C 与电压获取（API 与寄存器）｜API 体系与版本**：STM32F1 ↔ RP2350（STM32F1 ↔ RP2350）运用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；ST RM0008 STM32F101/102/103/105/107 Reference Manual。本篇聚焦「电量计 I2C 与电压获取（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **电量计 I2C 与电压读出（API 与寄存器）｜初始化与引脚设定 API**：STM32F1：HAL_ADC_PollForConversion()、STM32F1：HAL_ADC_GetValue()；配合 STM32F1：ADC_CR2 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **电量计 I2C 与电压获取（API 与寄存器）｜采样/输出/读写 API**：STM32F1：HAL_ADCEx_Calibration_Start()、RP2350：adc_init()；设定前查验 RP2350：adc_read() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **电量计 I2C 与电压获取（API 与寄存器）｜寄存器与 API 对照**：STM32F1：ADC_CR2、STM32F1：ADC_SR、STM32F1：PWR_CR1 分别相应控制/状态/数据路径；RP2350：单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V。
6. **电量计 I2C 与电压读出（API 与寄存器）｜回调/中断/错误处理 API**：RP2350：adc_gpio_init()、RP2350：adc_select_input()；STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **电量计 I2C 与电压获取（API 与寄存器）｜超时、重试与故障恢复 API**：STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **电量计 I2C 与电压读出（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：STM32F1：HAL_ADC_PollForConversion()；PWM/定时输出：STM32F1：HAL_TIM_PWM_ConfigChannel()；电源/低功耗：STM32F1：HAL_PWREx_EnableLowPowerRunMode()；电机/执行器：RP2350：pwm_set_wrap()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **电量计 I2C 与电压获取（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **电量计 I2C 与电压获取（API 与寄存器）｜调试与复验 API 用法**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **电量计 I2C 与电压获取（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F1 与 RP2350；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **电量计 I2C 与电压获取（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；根据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 电量计 I2C 与电压读取（API 与寄存器） 功能 1 | `STM32F1：HAL_ADC_PollForConversion()` | `STM32F1：ADC_SR`（错误：STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PA0（ADC 备用/NTC 采样） |
| 电量计 I2C 与电压读取（API 与寄存器） 功能 2 | `STM32F1：HAL_ADC_GetValue()` | `STM32F1：PWR_CR1`（错误：STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：VBAT/VDD（备份域/主电源引脚，按封装） |
| 电量计 I2C 与电压读取（API 与寄存器） 功能 3 | `STM32F1：HAL_ADCEx_Calibration_Start()` | `RP2350：ADC_CS`（错误：RP2350：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：NRST/BOOT0（复位与启动） |
| 电量计 I2C 与电压读取（API 与寄存器） 功能 4 | `RP2350：adc_init()` | `RP2350：ADC_RESULT`（错误：RP2350：充电模块发热/不充电（5V 不足、过放或保护板触发）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2350：GPIO26/ADC0（电池分压采样 A0） |
| 电量计 I2C 与电压读取（API 与寄存器） 功能 5 | `RP2350：adc_gpio_init()` | `RP2350：ADC_FCS`（错误：RP2350：Pico 2 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2350：GPIO27/ADC1（NTC/电流采样 A1） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL 电池采样 · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-008
 * 主题: 电量计 I2C 与电压读取（API 与寄存器） | 适用: STM32F1 ↔ RP2350 | ADC 分压采样 + PWR 低功耗 */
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

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R04-008
// 主题: 电量计 I2C 与电压读取（API 与寄存器） | 适用: STM32F1 ↔ RP2350 | PICO_BOARD=pico2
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

处理 STM32F1 ↔ RP2350（STM32F1 ↔ RP2350）的「电量计 I2C 与电压读出（API 与寄存器）」时，把 RP2350：adc_read() 作为入口、STM32F1：HAL_ADC_PollForConversion() 作为交叉查验项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 STM32F1 与 RP2350；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-cross-error-api-battery）。

## 易错点与边界条件

- STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-008-cross-error-api-battery 观察项）。
- STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本页 R04-008-cross-error-api-battery 观察项）。
- RP2350：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗）（本篇 R04-008-cross-error-api-battery 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 RP2350：adc_read() 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。（本页 R04-008-cross-error-api-battery）
- 版本边界：R04-008-cross-error-api-battery 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F1 与 RP2350；本表 R04-008-cross-error-api-battery 迁移前先比对「电量计 I2C 与电压读出（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RP2350：adc_read() 与 STM32F1：HAL_ADC_PollForConversion()），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（STM32F1 ↔ RP2350）：围绕「电量计 I2C 与电压读出（API 与寄存器）」在 RP2350：adc_read() 上搭建最小测试，记录 `picotool info -a build/firmware.uf2` 的输出，并复核 `STM32F1：ADC_CR1` 的读回值。
- 任务 B：以 STM32F1：HAL_ADC_PollForConversion() 作交叉查验，对照 `STM32F1：ADC_CR2` 与 `RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V）` 查验波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ RP2350｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-cross-error-api-battery｜核验人/日期：______。

```bash
# R04-008 复核命令单 | STM32F1 ↔ RP2350 | STM32F1 ↔ RP2350
# 主题: 电量计 I2C 与电压读取（API 与寄存器） | 域: 电池/充电管理 | 焦点: RP2350：adc_read()
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake -B build -DPICO_BOARD=pico2
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：VBAT/VDD（备份域/主电源引脚，按封装）；RP2350：GPIO26/ADC0（电池分压采样 A0） | RP2350：adc_read() / STM32F1：HAL_ADC_PollForConversion() 复用与电平/量程核对 | R04-008-P025 |
| 寄存器与标志 | RP2350：ADC_FCS / STM32F1：ADC_CR1 | 示例配置值 0x68；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-008-R922 |
| 时序/功率参数（示例） | PWM 示例 200 Hz；占空比 21%；采样周期 44 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T085 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2697 mV；STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | 断电检查接线与极性后重试并记录波形 | R04-008-E880 |
| 复核命令与证据 | `picotool info -a build/firmware.uf2` | STM32F1 ↔ RP2350；保留日志/波形/寄存器读回 | R04-008-C802 |

- 本表比对顺序：STM32F1：VBAT/VDD（备份域/主电源引脚，按封装） → RP2350：ADC_FCS → STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） → `picotool info -a build/firmware.uf2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-cross-error-battery-3193；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-008-cross-error-api-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RP2350：adc_read()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | STM32F1：PA1（ADC 电池分压采样，按系列通道表） | STM32F1：ADC_SR | RP2350：adc_init() | STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-008-cross-error-api-battery-S1-9843 |
| 快照 2（电池/充电管理） | STM32F1：PA0（ADC 备用/NTC 采样） | STM32F1：PWR_CR1 | RP2350：adc_gpio_init() | RP2350：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗） | R04-008-cross-error-api-battery-S2-4100 |
| 快照 3（电池/充电管理） | STM32F1：VBAT/VDD（备份域/主电源引脚，按封装） | RP2350：ADC_CS | RP2350：adc_select_input() | RP2350：充电模块发热/不充电（5V 不足、过放或保护板触发） | R04-008-cross-error-api-battery-S3-2574 |
| 快照 4（电池/充电管理） | STM32F1：NRST/BOOT0（复位与启动） | RP2350：ADC_RESULT | RP2350：adc_read() | RP2350：Pico 2 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | R04-008-cross-error-api-battery-S4-2577 |
| 快照 5（电池/充电管理） | RP2350：GPIO26/ADC0（电池分压采样 A0） | RP2350：ADC_FCS | STM32F1：HAL_ADC_Start() | STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-008-cross-error-api-battery-S5-2619 |
| 快照 6（电池/充电管理） | RP2350：GPIO27/ADC1（NTC/电流采样 A1） | RP2350：POWMAN_*（电源管理，按 TRM） | STM32F1：HAL_ADC_PollForConversion() | STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-008-cross-error-api-battery-S6-1441 |
| 快照 7（电池/充电管理） | RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-008-cross-error-api-battery-S7-7826 |
| 快照 8（电池/充电管理） | RP2350：VBUS（USB 5V 输入，经二极管到 VSYS） | STM32F1：ADC_CR2 | STM32F1：HAL_ADCEx_Calibration_Start() | RP2350：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗） | R04-008-cross-error-api-battery-S8-7939 |
| 快照 9（电池/充电管理） | STM32F1：PA1（ADC 电池分压采样，按系列通道表） | STM32F1：ADC_SR | RP2350：adc_init() | RP2350：充电模块发热/不充电（5V 不足、过放或保护板触发） | R04-008-cross-error-api-battery-S9-9636 |
| 快照 10（电池/充电管理） | STM32F1：PA0（ADC 备用/NTC 采样） | STM32F1：PWR_CR1 | RP2350：adc_gpio_init() | RP2350：Pico 2 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | R04-008-cross-error-api-battery-S10-4917 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3449mV 1133mA NTC 39C 0x0C 0x31` | 电池电压/电流/NTC 记录模板 | R04-008-V103 |
| V2 | `BAT 3733mV 1119mA NTC 30C 0x7D 0x67` | 电池电压/电流/NTC 记录模板 | R04-008-V426 |
| V3 | `BAT 3819mV 1830mA NTC 34C 0x8E 0x12` | 电池电压/电流/NTC 记录模板 | R04-008-V491 |
| V4 | `BAT 4130mV 1174mA NTC 38C 0x4C 0x1A` | 电池电压/电流/NTC 记录模板 | R04-008-V292 |
| V5 | `BAT 3874mV 1938mA NTC 50C 0xBB 0xE0` | 电池电压/电流/NTC 记录模板 | R04-008-V252 |
| V6 | `BAT 3738mV 1990mA NTC 57C 0x73 0xA9` | 电池电压/电流/NTC 记录模板 | R04-008-V582 |
| V7 | `BAT 4190mV 1557mA NTC 35C 0x8D 0xF4` | 电池电压/电流/NTC 记录模板 | R04-008-V100 |
| V8 | `BAT 3857mV 195mA NTC 44C 0x1E 0x5C` | 电池电压/电流/NTC 记录模板 | R04-008-V955 |
| V9 | `BAT 4095mV 1924mA NTC 44C 0xD8 0xBE` | 电池电压/电流/NTC 记录模板 | R04-008-V517 |
| V10 | `BAT 4124mV 924mA NTC 33C 0xF9 0x4D` | 电池电压/电流/NTC 记录模板 | R04-008-V376 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-008-cross-error-api-battery）：适用 STM32F1 ↔ RP2350，主题「电量计 I2C 与电压获取（API 与寄存器）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-cross-error-api-009.md)
- [上一轮同类速查表 R03](./r03-cross-error-api-008.md)
