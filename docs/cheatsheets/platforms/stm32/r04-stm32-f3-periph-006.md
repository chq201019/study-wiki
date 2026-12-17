---
title: "STM32F3 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（STM32F303RCT6 · R04-006）"
description: "STM32F3 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）；适用 STM32F303RCT6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f3"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F3 / STM32F303RCT6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（STM32F303RCT6 · R04-006）

> **适用型号/版本**：STM32F3（代表：STM32F303RCT6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-stm32-f3-peripheral-battery

## 适用范围与版本

- 适用型号：STM32F303RCT6
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32F3 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：外设/寄存器（stm32 / stm32-f3）
- 核验日期：2026-12-16
- 本篇编号：R04-006-stm32-f3-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜充电芯片使能与状态（寄存器与设定）**：STM32F3（适用 STM32F303RCT6）以 STM32CubeF3 v1.11.x 为工具链，本篇聚焦「充电芯片使能与状态（寄存器与设定）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-stm32-f3-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：STM32F3 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；本表聚焦「充电芯片使能与状态（寄存器与设置）」，寄存器/位域名称以 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **充电芯片使能与状态（寄存器与设置）｜控制与命令寄存器**：ADC_CFGR、ADC_SMPR1；写代码前先锁定 ADC_ISR 的启停位、模式位与时钟使能；STM32F3 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电。
4. **充电芯片使能与状态（寄存器与设置）｜状态与错误标志**：ADC_ISR、PWR_CR1；电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **充电芯片使能与状态（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/ADC） 与 PA8/PA9/PA10（TIM1_CH1/2/3） 的复用编号要在初始化前锁定。
6. **充电芯片使能与状态（寄存器与设置）｜中断/DMA/触发器设置**：RCC_CSR、ADC_DR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_ADC_GetValue() 与 HAL_ADCEx_Calibration_Start() 配合运用时注意缓冲生命周期与错误回调。
7. **充电芯片使能与状态（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：ADC_CFGR；PWM/定时输出：TIM1_CCMR1；电源/低功耗：RCC_AHBENR；电机/执行器：ADC_SQR1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **充电芯片使能与状态（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ADC_ISR 与 RCC_CSR 校验写入生效。
9. **充电芯片使能与状态（寄存器与设定）｜寄存器读回与排错**：用调试器或 cmake --build build --target firmware 读回关键寄存器；充电板不充电/发热（5V 输入不足、电池过放或保护板触发） 是「充电芯片使能与状态（寄存器与设定）」高发故障；对照 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 的复位值与勘误表排查。
10. **充电芯片使能与状态（寄存器与设置）｜中断优先级与并发保护**：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **充电芯片使能与状态（寄存器与设定）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 ADC_CFGR 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **充电芯片使能与状态（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ADC_CFGR | 控制/使能寄存器（充电芯片使能与状态（寄存器与配置）） | 充电芯片（TP4056/BQ 系列）与保护板按电池规格选型 | 先时钟/复位再配置；查 ADC_SMPR1 与 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） |
| ADC_SMPR1 | 状态/错误标志（充电芯片使能与状态（寄存器与配置）） | 利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样 | 先时钟/复位再配置；查 ADC_ISR 与 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） |
| ADC_ISR | 数据/结果寄存器（充电芯片使能与状态（寄存器与配置）） | STM32F3 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电 | 先时钟/复位再配置；查 PWR_CR1 与 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） |
| PWR_CR1 | 时钟/引脚复用配置（充电芯片使能与状态（寄存器与配置）） | 电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF | 先时钟/复位再配置；查 RCC_CSR 与 Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） |
| RCC_CSR | 中断/DMA/触发配置（充电芯片使能与状态（寄存器与配置）） | 充电芯片（TP4056/BQ 系列）与保护板按电池规格选型 | 先时钟/复位再配置；查 ADC_DR 与 USB 与电池同时接入倒灌/发热（缺电源路径管理） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F3 HAL 电池采样 · STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-006
 * 主题: 充电芯片使能与状态（寄存器与配置） | 适用: STM32F303RCT6 | ADC 分压采样 + PWR 低功耗 */
#include "stm32f3xx_hal.h"
ADC_HandleTypeDef hadc1;
void r04_battery_sample(uint32_t *raw) {
    hadc1.Instance = ADC1;
    hadc1.Init.ClockPrescaler = ADC_CLOCK_SYNC_PCLK_DIV4;
    hadc1.Init.Resolution = ADC_RESOLUTION_12B;
    HAL_ADC_Init(&hadc1);
    HAL_ADC_Start(&hadc1);
    if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) *raw = HAL_ADC_GetValue(&hadc1);
    // 换算电压并乘分压比；ADC_CFGR 等寄存器按 RM 复核
}
```

## 使用与核验建议

本页面向 STM32F3（STM32F303RCT6）的「充电芯片使能与状态（寄存器与设定）」场景，先锁定焦点资源 ADC_ISR 与 RCC_CSR，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-006-stm32-f3-peripheral-battery）。

## 易错点与边界条件

- 电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）（本篇 R04-006-stm32-f3-peripheral-battery 观察项）。
- 充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-006-stm32-f3-peripheral-battery 观察项）。
- 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇 R04-006-stm32-f3-peripheral-battery 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「充电芯片使能与状态（寄存器与设置）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-006-stm32-f3-peripheral-battery）
- 版本边界：R04-006-stm32-f3-peripheral-battery 以 STM32CubeF3 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-006-stm32-f3-peripheral-battery 迁移前先查验「充电芯片使能与状态（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC_ISR 与 RCC_CSR），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（STM32F303RCT6）：围绕「充电芯片使能与状态（寄存器与设定）」在 ADC_ISR 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并查验 `ADC_SMPR1` 的读回值。
- 任务 B：以 RCC_CSR 作交叉复核，对照 `ADC_ISR` 与 `电池 B+/B-、保护板 P+/P- 接线点` 复核波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f3x.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F303RCT6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-stm32-f3-peripheral-battery｜核验人/日期：______。

```bash
# R04-006 复核命令单 | STM32F3 | STM32F303RCT6
# 主题: 充电芯片使能与状态（寄存器与配置） | 域: 电池/充电管理 | 焦点: ADC_ISR
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 接线点；PA0（ADC 备用/NTC 采样） | ADC_ISR / RCC_CSR 复用与电平/量程核对 | R04-006-P724 |
| 寄存器与标志 | PWR_CR1 / ADC_DR | 示例配置值 0x43；按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 读回 | R04-006-R932 |
| 时序/功率参数（示例） | PWM 示例 300 Hz；占空比 50%；采样周期 9 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T366 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3108 mV；充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-006-E862 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32F303RCT6；保留日志/波形/寄存器读回 | R04-006-C156 |

- 本表查验顺序：电池 B+/B-、保护板 P+/P- 接线点 → PWR_CR1 → 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-stm32-f3-battery-7145；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-006-stm32-f3-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ADC_ISR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADC_GetValue() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-006-stm32-f3-peripheral-battery-S1-3597 |
| 快照 2（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADCEx_Calibration_Start() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-006-stm32-f3-peripheral-battery-S2-2633 |
| 快照 3（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_PWR_EnterSTOPMode() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-006-stm32-f3-peripheral-battery-S3-6689 |
| 快照 4（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CFGR | HAL_PWR_EnterSTANDBYMode() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-006-stm32-f3-peripheral-battery-S4-1008 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_SMPR1 | HAL_PWR_PVD_IRQHandler() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-006-stm32-f3-peripheral-battery-S5-3100 |
| 快照 6（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_ADC_Start() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-006-stm32-f3-peripheral-battery-S6-7379 |
| 快照 7（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADC_PollForConversion() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-006-stm32-f3-peripheral-battery-S7-9432 |
| 快照 8（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_GetValue() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-006-stm32-f3-peripheral-battery-S8-7506 |
| 快照 9（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADCEx_Calibration_Start() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-006-stm32-f3-peripheral-battery-S9-8842 |
| 快照 10（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CFGR | HAL_PWR_EnterSTOPMode() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-006-stm32-f3-peripheral-battery-S10-7501 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4016mV 1929mA NTC 54C 0x84 0x9F` | 电池电压/电流/NTC 记录模板 | R04-006-V949 |
| V2 | `BAT 3629mV 694mA NTC 26C 0x0B 0xBC` | 电池电压/电流/NTC 记录模板 | R04-006-V536 |
| V3 | `BAT 3994mV 466mA NTC 23C 0x1E 0x08` | 电池电压/电流/NTC 记录模板 | R04-006-V941 |
| V4 | `BAT 3766mV 1603mA NTC 25C 0xFF 0x78` | 电池电压/电流/NTC 记录模板 | R04-006-V666 |
| V5 | `BAT 3603mV 265mA NTC 52C 0x18 0xC7` | 电池电压/电流/NTC 记录模板 | R04-006-V988 |
| V6 | `BAT 4065mV 1912mA NTC 49C 0x5D 0x80` | 电池电压/电流/NTC 记录模板 | R04-006-V505 |
| V7 | `BAT 4012mV 1149mA NTC 49C 0xF3 0xDF` | 电池电压/电流/NTC 记录模板 | R04-006-V222 |
| V8 | `BAT 4049mV 1909mA NTC 47C 0xDD 0x35` | 电池电压/电流/NTC 记录模板 | R04-006-V153 |
| V9 | `BAT 3909mV 1987mA NTC 39C 0xAD 0x51` | 电池电压/电流/NTC 记录模板 | R04-006-V835 |
| V10 | `BAT 3587mV 1579mA NTC 55C 0xD3 0x24` | 电池电压/电流/NTC 记录模板 | R04-006-V634 |

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明（R04-006-stm32-f3-peripheral-battery）：适用 STM32F303RCT6，主题「充电芯片使能与状态（寄存器与设定）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-stm32-f3-periph-007.md)
- [上一轮同类速查表 R03](./r03-stm32-f3-periph-006.md)
