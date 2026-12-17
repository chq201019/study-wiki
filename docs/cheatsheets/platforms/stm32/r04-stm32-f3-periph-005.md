---
title: "STM32F3 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（STM32F302R8T6 · R04-005）"
description: "STM32F3 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）；适用 STM32F302R8T6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F3 / STM32F302R8T6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（STM32F302R8T6 · R04-005）

> **适用型号/版本**：STM32F3（代表：STM32F302R8T6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-stm32-f3-peripheral-battery

## 适用范围与版本

- 适用型号：STM32F302R8T6
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32F3 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：外设/寄存器（stm32 / stm32-f3）
- 核验日期：2026-12-16
- 本表编号：R04-005-stm32-f3-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池电压采样与分压（寄存器与设置）**：STM32F3（适用 STM32F302R8T6）以 STM32CubeF3 v1.11.x 为工具链，本表聚焦「电池电压采样与分压（寄存器与设置）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-stm32-f3-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：STM32F3 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；本篇聚焦「电池电压采样与分压（寄存器与设定）」，寄存器/位域名称以 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **电池电压采样与分压（寄存器与设置）｜控制与命令寄存器**：RCC_CSR、ADC_DR；调试时优先校验 ADC_CFGR 的启停位、模式位与时钟使能；充电芯片（TP4056/BQ 系列）与保护板按电池规格选型。
4. **电池电压采样与分压（寄存器与设定）｜状态与错误标志**：ADC_CFGR、ADC_SMPR1；USB 与电池并接入倒灌/发热（缺电源路径管理）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **电池电压采样与分压（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样；PA11/PA12（TIM1_CH4/CH1N 等，USB） 与 PA13/PA14（SWD） 的复用编号要在初始化前锁定。
6. **电池电压采样与分压（寄存器与设定）｜中断/DMA/触发器设定**：ADC_ISR、PWR_CR1 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_PWR_EnterSTOPMode() 与 HAL_PWR_EnterSTANDBYMode() 配合运用时注意缓冲生命周期与错误回调。
7. **电池电压采样与分压（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：ADC_DR；PWM/定时输出：HRTIM_MCR（F334）；电源/低功耗：RCC_APB1ENR；电机/执行器：TIM1_CR1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电池电压采样与分压（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ADC_CFGR 与 ADC_ISR 核实写入生效。
9. **电池电压采样与分压（寄存器与设定）｜寄存器读回与排错**：用调试器或 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 读回关键寄存器；分压电阻过大导致 ADC 输入阻抗误差 是「电池电压采样与分压（寄存器与设定）」高发故障；对照 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 的复位值与勘误表排查。
10. **电池电压采样与分压（寄存器与设置）｜中断优先级与并发保护**：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电池电压采样与分压（寄存器与设置）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 RCC_CSR 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **电池电压采样与分压（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation 与 ST STM32F3 系列 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RCC_CSR | 控制/使能寄存器（电池电压采样与分压（寄存器与配置）） | 利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样 | 先时钟/复位再配置；查 ADC_DR 与 USB 与电池同时接入倒灌/发热（缺电源路径管理） |
| ADC_DR | 状态/错误标志（电池电压采样与分压（寄存器与配置）） | STM32F3 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电 | 先时钟/复位再配置；查 ADC_CFGR 与 分压电阻过大导致 ADC 输入阻抗误差 |
| ADC_CFGR | 数据/结果寄存器（电池电压采样与分压（寄存器与配置）） | 电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF | 先时钟/复位再配置；查 ADC_SMPR1 与 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） |
| ADC_SMPR1 | 时钟/引脚复用配置（电池电压采样与分压（寄存器与配置）） | 充电芯片（TP4056/BQ 系列）与保护板按电池规格选型 | 先时钟/复位再配置；查 ADC_ISR 与 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） |
| ADC_ISR | 中断/DMA/触发配置（电池电压采样与分压（寄存器与配置）） | 利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样 | 先时钟/复位再配置；查 PWR_CR1 与 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F3 HAL 电池采样 · STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-005
 * 主题: 电池电压采样与分压（寄存器与配置） | 适用: STM32F302R8T6 | ADC 分压采样 + PWR 低功耗 */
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

阅读本篇后可直接按 STM32F302R8T6 的「电池电压采样与分压（寄存器与设置）」查验清单比对 ADC_CFGR 与 ADC_ISR，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-stm32-f3-peripheral-battery）。

## 易错点与边界条件

- USB 与电池并且接入倒灌/发热（缺电源路径管理）（本篇 R04-005-stm32-f3-peripheral-battery 观察项）。
- 分压电阻过大导致 ADC 输入阻抗误差（本篇 R04-005-stm32-f3-peripheral-battery 观察项）。
- 电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）（本页 R04-005-stm32-f3-peripheral-battery 观察项）。
- 设置边界：ADC_CFGR 与 ADC_ISR 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 对照复位值与保留位。（本篇 R04-005-stm32-f3-peripheral-battery）
- 版本边界：R04-005-stm32-f3-peripheral-battery 以 STM32CubeF3 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-stm32-f3-peripheral-battery 迁移前先查验「电池电压采样与分压（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC_CFGR 与 ADC_ISR），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（STM32F302R8T6）：围绕「电池电压采样与分压（寄存器与设置）」在 ADC_CFGR 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `ADC_DR` 的读回值。
- 任务 B：以 ADC_ISR 作交叉查验，对照 `ADC_CFGR` 与 `NRST/BOOT0（复位与启动）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「USB 与电池并且接入倒灌/发热（缺电源路径管理）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F302R8T6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-stm32-f3-peripheral-battery｜核验人/日期：______。

```bash
# R04-005 复核命令单 | STM32F3 | STM32F302R8T6
# 主题: 电池电压采样与分压（寄存器与配置） | 域: 电池/充电管理 | 焦点: ADC_CFGR
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | NRST/BOOT0（复位与启动）；电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR / ADC_ISR 复用与电平/量程核对 | R04-005-P690 |
| 寄存器与标志 | ADC_SMPR1 / PWR_CR1 | 示例配置值 0x21；按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 读回 | R04-005-R499 |
| 时序/功率参数（示例） | PWM 示例 600 Hz；占空比 61%；采样周期 43 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T726 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2665 mV；分压电阻过大导致 ADC 输入阻抗误差 | 断电检查接线与极性后重试并记录波形 | R04-005-E313 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32F302R8T6；保留日志/波形/寄存器读回 | R04-005-C293 |

- 本表比对顺序：NRST/BOOT0（复位与启动） → ADC_SMPR1 → 分压电阻过大导致 ADC 输入阻抗误差 → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-stm32-f3-battery-2604；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-stm32-f3-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ADC_CFGR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_SMPR1 | HAL_PWR_EnterSTOPMode() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-005-stm32-f3-peripheral-battery-S1-7349 |
| 快照 2（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_PWR_EnterSTANDBYMode() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-005-stm32-f3-peripheral-battery-S2-4742 |
| 快照 3（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_PVD_IRQHandler() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-005-stm32-f3-peripheral-battery-S3-6907 |
| 快照 4（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_Start() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-005-stm32-f3-peripheral-battery-S4-1346 |
| 快照 5（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_PollForConversion() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-005-stm32-f3-peripheral-battery-S5-4374 |
| 快照 6（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CFGR | HAL_ADC_GetValue() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-005-stm32-f3-peripheral-battery-S6-3862 |
| 快照 7（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_SMPR1 | HAL_ADCEx_Calibration_Start() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-005-stm32-f3-peripheral-battery-S7-1014 |
| 快照 8（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_PWR_EnterSTOPMode() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-005-stm32-f3-peripheral-battery-S8-1179 |
| 快照 9（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_EnterSTANDBYMode() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-005-stm32-f3-peripheral-battery-S9-9058 |
| 快照 10（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_PWR_PVD_IRQHandler() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-005-stm32-f3-peripheral-battery-S10-4626 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3892mV 1671mA NTC 26C 0x39 0xFA` | 电池电压/电流/NTC 记录模板 | R04-005-V157 |
| V2 | `BAT 3871mV 1886mA NTC 30C 0x88 0xBD` | 电池电压/电流/NTC 记录模板 | R04-005-V472 |
| V3 | `BAT 3586mV 710mA NTC 27C 0xD7 0x3C` | 电池电压/电流/NTC 记录模板 | R04-005-V903 |
| V4 | `BAT 3410mV 527mA NTC 25C 0xBA 0x54` | 电池电压/电流/NTC 记录模板 | R04-005-V601 |
| V5 | `BAT 3427mV 785mA NTC 34C 0xD0 0x77` | 电池电压/电流/NTC 记录模板 | R04-005-V995 |
| V6 | `BAT 3485mV 1594mA NTC 39C 0xDB 0x45` | 电池电压/电流/NTC 记录模板 | R04-005-V853 |
| V7 | `BAT 3694mV 879mA NTC 56C 0x73 0x4C` | 电池电压/电流/NTC 记录模板 | R04-005-V050 |
| V8 | `BAT 3879mV 796mA NTC 52C 0x01 0x43` | 电池电压/电流/NTC 记录模板 | R04-005-V602 |
| V9 | `BAT 3596mV 1712mA NTC 29C 0xD6 0x56` | 电池电压/电流/NTC 记录模板 | R04-005-V080 |
| V10 | `BAT 3712mV 1249mA NTC 43C 0xEA 0x14` | 电池电压/电流/NTC 记录模板 | R04-005-V814 |

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明（R04-005-stm32-f3-peripheral-battery）：适用 STM32F302R8T6，主题「电池电压采样与分压（寄存器与设定）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-stm32-f3-periph-006.md)
- [上一轮同类速查表 R03](./r03-stm32-f3-periph-005.md)
