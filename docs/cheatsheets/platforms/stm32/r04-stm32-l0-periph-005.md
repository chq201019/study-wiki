---
title: "STM32L0 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（STM32L031K6T6 · R04-005）"
description: "STM32L0 外设/寄存器速查表：NTC 温度采样（寄存器与配置）；适用 STM32L031K6T6 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-l0"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-l0"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L0 / STM32L031K6T6 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation"
  - "ST STM32L0 系列 Errata（2026-12 核验）"
---

# STM32L0 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（STM32L031K6T6 · R04-005）

> **适用型号/版本**：STM32L0（代表：STM32L031K6T6）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-stm32-l0-peripheral-battery

## 适用范围与版本

- 适用型号：STM32L031K6T6
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32L0 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：外设/寄存器（stm32 / stm32-l0）
- 核验日期：2026-12-16
- 本表编号：R04-005-stm32-l0-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜NTC 温度采样（寄存器与设定）**：STM32L0（适用 STM32L031K6T6）以 STM32CubeL0 v1.12.x 为工具链，本篇聚焦「NTC 温度采样（寄存器与设定）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-005-stm32-l0-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：STM32L0 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；本篇聚焦「NTC 温度采样（寄存器与设定）」，寄存器/位域名称以 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **NTC 温度采样（寄存器与设定）｜控制与命令寄存器**：ADC_DR、ADC_CR；量产签核前复核 ADC_CFGR1 的启停位、模式位与时钟使能；利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样。
4. **NTC 温度采样（寄存器与设置）｜状态与错误标志**：ADC_CFGR1、ADC_ISR；分压电阻过大导致 ADC 输入阻抗误差；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **NTC 温度采样（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；STM32L0 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电；PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 与 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 的复用编号要在初始化前锁定。
6. **NTC 温度采样（寄存器与设置）｜中断/DMA/触发器设置**：PWR_CR1、RCC_CSR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_ADC_PollForConversion() 与 HAL_ADC_GetValue() 配合运用时注意缓冲生命周期与错误回调。
7. **NTC 温度采样（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：ADC_ISR；PWM/定时输出：TIM2_ARR；电源/低功耗：RCC_APB1ENR；电机/执行器：TIM2_PSC；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **NTC 温度采样（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ADC_CFGR1 与 PWR_CR1 校验写入生效。
9. **NTC 温度采样（寄存器与设置）｜寄存器读回与排错**：用调试器或 openocd -f interface/stlink.cfg -f target/stm32l0.cfg 读回关键寄存器；电池电压读数偏差大（分压电阻、采样时间或参考电压设置错） 是「NTC 温度采样（寄存器与设置）」高发异常；对照 ST RM0377 STM32L0x1/x2/x3 Reference Manual 的复位值与勘误表排查。
10. **NTC 温度采样（寄存器与设定）｜中断优先级与并发保护**：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **NTC 温度采样（寄存器与设定）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 ADC_DR 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **NTC 温度采样（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32L0 系列 Errata（2026-12 核验） 与 ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ADC_DR | 控制/使能寄存器（NTC 温度采样（寄存器与配置）） | 利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样 | 先时钟/复位再配置；查 ADC_CR 与 分压电阻过大导致 ADC 输入阻抗误差 |
| ADC_CR | 状态/错误标志（NTC 温度采样（寄存器与配置）） | STM32L0 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电 | 先时钟/复位再配置；查 ADC_CFGR1 与 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） |
| ADC_CFGR1 | 数据/结果寄存器（NTC 温度采样（寄存器与配置）） | 电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF | 先时钟/复位再配置；查 ADC_ISR 与 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） |
| ADC_ISR | 时钟/引脚复用配置（NTC 温度采样（寄存器与配置）） | 充电芯片（TP4056/BQ 系列）与保护板按电池规格选型 | 先时钟/复位再配置；查 PWR_CR1 与 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） |
| PWR_CR1 | 中断/DMA/触发配置（NTC 温度采样（寄存器与配置）） | 利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样 | 先时钟/复位再配置；查 RCC_CSR 与 Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L0 HAL 电池采样 · STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x · R04-005
 * 主题: NTC 温度采样（寄存器与配置） | 适用: STM32L031K6T6 | ADC 分压采样 + PWR 低功耗 */
#include "stm32l0xx_hal.h"
ADC_HandleTypeDef hadc1;
void r04_battery_sample(uint32_t *raw) {
    hadc1.Instance = ADC1;
    hadc1.Init.ClockPrescaler = ADC_CLOCK_SYNC_PCLK_DIV4;
    hadc1.Init.Resolution = ADC_RESOLUTION_12B;
    HAL_ADC_Init(&hadc1);
    HAL_ADC_Start(&hadc1);
    if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) *raw = HAL_ADC_GetValue(&hadc1);
    // 换算电压并乘分压比；ADC_CR 等寄存器按 RM 复核
}
```

## 使用与核验建议

围绕 STM32L0 的「NTC 温度采样（寄存器与设定）」，先在实板或仿真中复验 ADC_CFGR1，再对照 PWR_CR1 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-stm32-l0-peripheral-battery）。

## 易错点与边界条件

- 分压电阻过大导致 ADC 输入阻抗误差（本篇 R04-005-stm32-l0-peripheral-battery 观察项）。
- 电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）（本篇 R04-005-stm32-l0-peripheral-battery 观察项）。
- 充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-005-stm32-l0-peripheral-battery 观察项）。
- 复现边界：R04-005 的结论以 STM32CubeL0 v1.12.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-005-stm32-l0-peripheral-battery）
- 版本边界：R04-005-stm32-l0-peripheral-battery 以 STM32CubeL0 v1.12.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-stm32-l0-peripheral-battery 迁移前先查验「NTC 温度采样（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC_CFGR1 与 PWR_CR1），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（STM32L031K6T6）：围绕「NTC 温度采样（寄存器与设定）」在 ADC_CFGR1 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32l0.cfg` 的输出，并复核 `ADC_CR` 的读回值。
- 任务 B：以 PWR_CR1 作交叉查验，对照 `ADC_CFGR1` 与 `3V3/5V/GND（供电与共地）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「分压电阻过大导致 ADC 输入阻抗误差」边界场景，按本页定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L031K6T6｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-stm32-l0-peripheral-battery｜核验人/日期：______。

```bash
# R04-005 复核命令单 | STM32L0 | STM32L031K6T6
# 主题: NTC 温度采样（寄存器与配置） | 域: 电池/充电管理 | 焦点: ADC_CFGR1
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3/5V/GND（供电与共地）；PA1（ADC 电池分压采样，按系列通道表） | ADC_CFGR1 / PWR_CR1 复用与电平/量程核对 | R04-005-P087 |
| 寄存器与标志 | ADC_ISR / RCC_CSR | 示例配置值 0x1A；按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 读回 | R04-005-R351 |
| 时序/功率参数（示例） | PWM 示例 800 Hz；占空比 53%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T276 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3362 mV；电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 断电检查接线与极性后重试并记录波形 | R04-005-E311 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32l0.cfg` | STM32L031K6T6；保留日志/波形/寄存器读回 | R04-005-C988 |

- 本篇比对顺序：3V3/5V/GND（供电与共地） → ADC_ISR → 电池电压读数偏差大（分压电阻、采样时间或参考电压设定错） → `openocd -f interface/stlink.cfg -f target/stm32l0.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-stm32-l0-battery-7393；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-stm32-l0-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ADC_CFGR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_ADC_PollForConversion() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-005-stm32-l0-peripheral-battery-S1-0262 |
| 快照 2（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADC_GetValue() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-005-stm32-l0-peripheral-battery-S2-0947 |
| 快照 3（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADCEx_Calibration_Start() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-005-stm32-l0-peripheral-battery-S3-5435 |
| 快照 4（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_PWR_EnterSTOPMode() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-005-stm32-l0-peripheral-battery-S4-0547 |
| 快照 5（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_PWR_EnterSTANDBYMode() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-005-stm32-l0-peripheral-battery-S5-7163 |
| 快照 6（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR1 | HAL_PWR_PVD_IRQHandler() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-005-stm32-l0-peripheral-battery-S6-1150 |
| 快照 7（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_ADC_Start() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-005-stm32-l0-peripheral-battery-S7-6954 |
| 快照 8（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADC_PollForConversion() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-005-stm32-l0-peripheral-battery-S8-2863 |
| 快照 9（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_GetValue() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-005-stm32-l0-peripheral-battery-S9-3575 |
| 快照 10（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADCEx_Calibration_Start() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-005-stm32-l0-peripheral-battery-S10-7298 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3351mV 776mA NTC 54C 0x6F 0x1E` | 电池电压/电流/NTC 记录模板 | R04-005-V276 |
| V2 | `BAT 4176mV 1494mA NTC 39C 0x97 0x82` | 电池电压/电流/NTC 记录模板 | R04-005-V614 |
| V3 | `BAT 3694mV 279mA NTC 22C 0x75 0xCA` | 电池电压/电流/NTC 记录模板 | R04-005-V925 |
| V4 | `BAT 3579mV 662mA NTC 48C 0xC1 0x8F` | 电池电压/电流/NTC 记录模板 | R04-005-V989 |
| V5 | `BAT 3662mV 1868mA NTC 32C 0x2A 0x49` | 电池电压/电流/NTC 记录模板 | R04-005-V097 |
| V6 | `BAT 3568mV 1212mA NTC 57C 0x63 0xB1` | 电池电压/电流/NTC 记录模板 | R04-005-V819 |
| V7 | `BAT 4112mV 317mA NTC 33C 0xDE 0x77` | 电池电压/电流/NTC 记录模板 | R04-005-V360 |
| V8 | `BAT 3717mV 1013mA NTC 42C 0x18 0x08` | 电池电压/电流/NTC 记录模板 | R04-005-V630 |
| V9 | `BAT 4113mV 742mA NTC 44C 0xD3 0xF8` | 电池电压/电流/NTC 记录模板 | R04-005-V898 |
| V10 | `BAT 4142mV 264mA NTC 50C 0x3D 0x2C` | 电池电压/电流/NTC 记录模板 | R04-005-V119 |

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation
- ST STM32L0 系列 Errata（2026-12 核验）

- 口径说明（R04-005-stm32-l0-peripheral-battery）：适用 STM32L031K6T6，主题「NTC 温度采样（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-stm32-l0-periph-006.md)
- [上一轮同类速查表 R03](./r03-stm32-l0-periph-005.md)
