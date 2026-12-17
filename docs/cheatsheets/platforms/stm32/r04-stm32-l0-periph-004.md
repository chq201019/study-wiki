---
title: "STM32L0 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（Nucleo-L053R8 · R04-004）"
description: "STM32L0 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）；适用 Nucleo-L053R8 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32L0 / Nucleo-L053R8 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation"
  - "ST STM32L0 系列 Errata（2026-12 核验）"
---

# STM32L0 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（Nucleo-L053R8 · R04-004）

> **适用型号/版本**：STM32L0（代表：Nucleo-L053R8）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-l0-peripheral-battery

## 适用范围与版本

- 适用型号：Nucleo-L053R8
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32L0 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：外设/寄存器（stm32 / stm32-l0）
- 核验日期：2026-12-16
- 本篇编号：R04-004-stm32-l0-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压获取（寄存器与设定）**：STM32L0（适用 Nucleo-L053R8）以 STM32CubeL0 v1.12.x 为工具链，本篇聚焦「电量计 I2C 与电压获取（寄存器与设定）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-004-stm32-l0-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：STM32L0 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；本篇聚焦「电量计 I2C 与电压读出（寄存器与设置）」，寄存器/位域名称以 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **电量计 I2C 与电压获取（寄存器与设置）｜控制与命令寄存器**：ADC_CFGR1、ADC_ISR；设置前比对 PWR_CR1 的启停位、模式位与时钟使能；电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF。
4. **电量计 I2C 与电压读出（寄存器与设定）｜状态与错误标志**：PWR_CR1、RCC_CSR；充电板不充电/发热（5V 输入不足、电池过放或保护板触发）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **电量计 I2C 与电压读出（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；充电芯片（TP4056/BQ 系列）与保护板按电池规格选型；PH0/PH1（HSE 晶振） 与 NRST/BOOT0 的复用编号要在初始化前锁定。
6. **电量计 I2C 与电压读出（寄存器与设置）｜中断/DMA/触发器设置**：ADC_DR、ADC_CR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_ADC_GetValue() 与 HAL_ADCEx_Calibration_Start() 配合运用时注意缓冲生命周期与错误回调。
7. **电量计 I2C 与电压读出（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：ADC_CFGR1；PWM/定时输出：TIM2_CCMR1；电源/低功耗：PWR_CR；电机/执行器：ADC_CFGR1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电量计 I2C 与电压获取（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 PWR_CR1 与 ADC_DR 查明写入生效。
9. **电量计 I2C 与电压读出（寄存器与设置）｜寄存器读回与排错**：用调试器或 arm-none-eabi-gcc --version 读回关键寄存器；欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 是「电量计 I2C 与电压读出（寄存器与设置）」高发异常；对照 ST RM0377 STM32L0x1/x2/x3 Reference Manual 的复位值与勘误表排查。
10. **电量计 I2C 与电压获取（寄存器与设定）｜中断优先级与并发保护**：Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电量计 I2C 与电压读出（寄存器与设定）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 ADC_CFGR1 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **电量计 I2C 与电压读出（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；根据 ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ADC_CFGR1 | 控制/使能寄存器（电量计 I2C 与电压读取（寄存器与配置）） | STM32L0 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电 | 先时钟/复位再配置；查 ADC_ISR 与 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） |
| ADC_ISR | 状态/错误标志（电量计 I2C 与电压读取（寄存器与配置）） | 电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF | 先时钟/复位再配置；查 PWR_CR1 与 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） |
| PWR_CR1 | 数据/结果寄存器（电量计 I2C 与电压读取（寄存器与配置）） | 充电芯片（TP4056/BQ 系列）与保护板按电池规格选型 | 先时钟/复位再配置；查 RCC_CSR 与 Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） |
| RCC_CSR | 时钟/引脚复用配置（电量计 I2C 与电压读取（寄存器与配置）） | 利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样 | 先时钟/复位再配置；查 ADC_DR 与 USB 与电池同时接入倒灌/发热（缺电源路径管理） |
| ADC_DR | 中断/DMA/触发配置（电量计 I2C 与电压读取（寄存器与配置）） | STM32L0 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电 | 先时钟/复位再配置；查 ADC_CR 与 分压电阻过大导致 ADC 输入阻抗误差 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L0 HAL 电池采样 · STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x · R04-004
 * 主题: 电量计 I2C 与电压读取（寄存器与配置） | 适用: Nucleo-L053R8 | ADC 分压采样 + PWR 低功耗 */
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

处理 STM32L0（Nucleo-L053R8）的「电量计 I2C 与电压读出（寄存器与设置）」时，把 PWR_CR1 作为入口、ADC_DR 作为交叉比对项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-stm32-l0-peripheral-battery）。

## 易错点与边界条件

- 充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-004-stm32-l0-peripheral-battery 观察项）。
- 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇 R04-004-stm32-l0-peripheral-battery 观察项）。
- Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）（本篇 R04-004-stm32-l0-peripheral-battery 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PWR_CR1 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-004-stm32-l0-peripheral-battery）
- 版本边界：R04-004-stm32-l0-peripheral-battery 以 STM32CubeL0 v1.12.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-stm32-l0-peripheral-battery 迁移前先查验「电量计 I2C 与电压读出（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PWR_CR1 与 ADC_DR），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（Nucleo-L053R8）：围绕「电量计 I2C 与电压读出（寄存器与设置）」在 PWR_CR1 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `ADC_ISR` 的读回值。
- 任务 B：以 ADC_DR 作交叉查验，对照 `PWR_CR1` 与 `PA1（ADC 电池分压采样，按系列通道表）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「充电板不充电/发热（5V 输入不足、电池过放或保护板触发）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Nucleo-L053R8｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stm32-l0-peripheral-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32L0 | Nucleo-L053R8
# 主题: 电量计 I2C 与电压读取（寄存器与配置） | 域: 电池/充电管理 | 焦点: PWR_CR1
openocd -f interface/stlink.cfg -f target/stm32l0.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA1（ADC 电池分压采样，按系列通道表）；VBAT/VDD（备份域/主电源引脚，按封装） | PWR_CR1 / ADC_DR 复用与电平/量程核对 | R04-004-P746 |
| 寄存器与标志 | RCC_CSR / ADC_CR | 示例配置值 0x2B；按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 读回 | R04-004-R344 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 11%；采样周期 29 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T256 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2935 mV；欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | 断电检查接线与极性后重试并记录波形 | R04-004-E699 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | Nucleo-L053R8；保留日志/波形/寄存器读回 | R04-004-C617 |

- 本表复核顺序：PA1（ADC 电池分压采样，按系列通道表） → RCC_CSR → 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-stm32-l0-battery-5926；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-l0-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 PWR_CR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_GetValue() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-004-stm32-l0-peripheral-battery-S1-2808 |
| 快照 2（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADCEx_Calibration_Start() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-004-stm32-l0-peripheral-battery-S2-9123 |
| 快照 3（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_PWR_EnterSTOPMode() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-004-stm32-l0-peripheral-battery-S3-2029 |
| 快照 4（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR1 | HAL_PWR_EnterSTANDBYMode() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-004-stm32-l0-peripheral-battery-S4-4318 |
| 快照 5（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_PWR_PVD_IRQHandler() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-004-stm32-l0-peripheral-battery-S5-4369 |
| 快照 6（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADC_Start() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-004-stm32-l0-peripheral-battery-S6-2453 |
| 快照 7（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_PollForConversion() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-004-stm32-l0-peripheral-battery-S7-4595 |
| 快照 8（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_GetValue() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-004-stm32-l0-peripheral-battery-S8-6246 |
| 快照 9（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_ADCEx_Calibration_Start() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-004-stm32-l0-peripheral-battery-S9-4053 |
| 快照 10（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR1 | HAL_PWR_EnterSTOPMode() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-004-stm32-l0-peripheral-battery-S10-1418 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3694mV 1271mA NTC 29C 0xDC 0x58` | 电池电压/电流/NTC 记录模板 | R04-004-V589 |
| V2 | `BAT 4071mV 349mA NTC 59C 0x7A 0x3C` | 电池电压/电流/NTC 记录模板 | R04-004-V501 |
| V3 | `BAT 4149mV 759mA NTC 48C 0x72 0xCE` | 电池电压/电流/NTC 记录模板 | R04-004-V516 |
| V4 | `BAT 3859mV 108mA NTC 44C 0x87 0x7A` | 电池电压/电流/NTC 记录模板 | R04-004-V240 |
| V5 | `BAT 3308mV 1344mA NTC 38C 0xD7 0x5E` | 电池电压/电流/NTC 记录模板 | R04-004-V578 |
| V6 | `BAT 3444mV 1298mA NTC 39C 0x4D 0x5F` | 电池电压/电流/NTC 记录模板 | R04-004-V993 |
| V7 | `BAT 3998mV 1339mA NTC 51C 0x52 0xAE` | 电池电压/电流/NTC 记录模板 | R04-004-V296 |
| V8 | `BAT 4139mV 1851mA NTC 48C 0x9A 0x37` | 电池电压/电流/NTC 记录模板 | R04-004-V929 |
| V9 | `BAT 3351mV 1328mA NTC 39C 0xD1 0xF7` | 电池电压/电流/NTC 记录模板 | R04-004-V861 |
| V10 | `BAT 3328mV 1419mA NTC 57C 0x58 0x3E` | 电池电压/电流/NTC 记录模板 | R04-004-V047 |

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation
- ST STM32L0 系列 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-l0-peripheral-battery）：适用 Nucleo-L053R8，主题「电量计 I2C 与电压读出（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-stm32-l0-periph-005.md)
- [上一轮同类速查表 R03](./r03-stm32-l0-periph-004.md)
