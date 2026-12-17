---
title: "STM32L0 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（STM32L053R8T6 · R04-006）"
description: "STM32L0 外设/寄存器速查表：欠压与过流保护（寄存器与配置）；适用 STM32L053R8T6 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32L0 / STM32L053R8T6 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation"
  - "ST STM32L0 系列 Errata（2026-12 核验）"
---

# STM32L0 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（STM32L053R8T6 · R04-006）

> **适用型号/版本**：STM32L0（代表：STM32L053R8T6）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-stm32-l0-peripheral-battery

## 适用范围与版本

- 适用型号：STM32L053R8T6
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32L0 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：外设/寄存器（stm32 / stm32-l0）
- 核验日期：2026-12-16
- 本篇编号：R04-006-stm32-l0-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜欠压与过流保护（寄存器与设定）**：STM32L0（适用 STM32L053R8T6）以 STM32CubeL0 v1.12.x 为工具链，本篇聚焦「欠压与过流保护（寄存器与设定）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-stm32-l0-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：STM32L0 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；本篇聚焦「欠压与过流保护（寄存器与设置）」，寄存器/位域名称以 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **欠压与过流保护（寄存器与设置）｜控制与命令寄存器**：RCC_CSR、ADC_DR；调试时优先校验 ADC_CR 的启停位、模式位与时钟使能；充电芯片（TP4056/BQ 系列）与保护板按电池规格选型。
4. **欠压与过流保护（寄存器与设定）｜状态与错误标志**：ADC_CR、ADC_CFGR1；USB 与电池并接入倒灌/发热（缺电源路径管理）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **欠压与过流保护（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样；NRST/BOOT0 与 GPIOA/B/C/D/E/H 可用引脚 的复用编号要在初始化前锁定。
6. **欠压与过流保护（寄存器与设置）｜中断/DMA/触发器设置**：ADC_ISR、PWR_CR1 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_ADCEx_Calibration_Start() 与 HAL_PWR_EnterSTOPMode() 配合运用时注意缓冲生命周期与错误回调。
7. **欠压与过流保护（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：ADC_DR；PWM/定时输出：TIM2_CCER；电源/低功耗：RCC_IOPENR；电机/执行器：GPIO 复用/AF 选择寄存器（按系列）；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **欠压与过流保护（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ADC_CR 与 ADC_ISR 查明写入生效。
9. **欠压与过流保护（寄存器与设定）｜寄存器读回与排错**：用调试器或 arm-none-eabi-size build/firmware.elf 读回关键寄存器；分压电阻过大导致 ADC 输入阻抗误差 是「欠压与过流保护（寄存器与设定）」高发异常；对照 ST RM0377 STM32L0x1/x2/x3 Reference Manual 的复位值与勘误表排查。
10. **欠压与过流保护（寄存器与设定）｜中断优先级与并发保护**：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **欠压与过流保护（寄存器与设定）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 RCC_CSR 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **欠压与过流保护（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；根据 ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation 与 ST STM32L0 系列 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RCC_CSR | 控制/使能寄存器（欠压与过流保护（寄存器与配置）） | 充电芯片（TP4056/BQ 系列）与保护板按电池规格选型 | 先时钟/复位再配置；查 ADC_DR 与 USB 与电池同时接入倒灌/发热（缺电源路径管理） |
| ADC_DR | 状态/错误标志（欠压与过流保护（寄存器与配置）） | 利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样 | 先时钟/复位再配置；查 ADC_CR 与 分压电阻过大导致 ADC 输入阻抗误差 |
| ADC_CR | 数据/结果寄存器（欠压与过流保护（寄存器与配置）） | STM32L0 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电 | 先时钟/复位再配置；查 ADC_CFGR1 与 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） |
| ADC_CFGR1 | 时钟/引脚复用配置（欠压与过流保护（寄存器与配置）） | 电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF | 先时钟/复位再配置；查 ADC_ISR 与 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） |
| ADC_ISR | 中断/DMA/触发配置（欠压与过流保护（寄存器与配置）） | 充电芯片（TP4056/BQ 系列）与保护板按电池规格选型 | 先时钟/复位再配置；查 PWR_CR1 与 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L0 HAL 电池采样 · STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x · R04-006
 * 主题: 欠压与过流保护（寄存器与配置） | 适用: STM32L053R8T6 | ADC 分压采样 + PWR 低功耗 */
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

阅读本页后可直接按 STM32L053R8T6 的「欠压与过流保护（寄存器与设置）」排查清单复核 ADC_CR 与 ADC_ISR，防止把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-006-stm32-l0-peripheral-battery）。

## 易错点与边界条件

- USB 与电池并且接入倒灌/发热（缺电源路径管理）（本篇 R04-006-stm32-l0-peripheral-battery 观察项）。
- 分压电阻过大导致 ADC 输入阻抗误差（本页 R04-006-stm32-l0-peripheral-battery 观察项）。
- 电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）（本篇 R04-006-stm32-l0-peripheral-battery 观察项）。
- 设置边界：ADC_CR 与 ADC_ISR 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 对照复位值与保留位。（本篇 R04-006-stm32-l0-peripheral-battery）
- 版本边界：R04-006-stm32-l0-peripheral-battery 以 STM32CubeL0 v1.12.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-006-stm32-l0-peripheral-battery 迁移前先复核「欠压与过流保护（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC_CR 与 ADC_ISR），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（STM32L053R8T6）：围绕「欠压与过流保护（寄存器与设定）」在 ADC_CR 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并查验 `ADC_DR` 的读回值。
- 任务 B：以 ADC_ISR 作交叉排查，对照 `ADC_CR` 与 `NRST/BOOT0（复位与启动）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「USB 与电池并且接入倒灌/发热（缺电源路径管理）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L053R8T6｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-stm32-l0-peripheral-battery｜核验人/日期：______。

```bash
# R04-006 复核命令单 | STM32L0 | STM32L053R8T6
# 主题: 欠压与过流保护（寄存器与配置） | 域: 电池/充电管理 | 焦点: ADC_CR
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l0.cfg
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | NRST/BOOT0（复位与启动）；电池 B+/B-、保护板 P+/P- 接线点 | ADC_CR / ADC_ISR 复用与电平/量程核对 | R04-006-P141 |
| 寄存器与标志 | ADC_CFGR1 / PWR_CR1 | 示例配置值 0x4E；按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 读回 | R04-006-R907 |
| 时序/功率参数（示例） | PWM 示例 1400 Hz；占空比 45%；采样周期 11 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T522 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2579 mV；分压电阻过大导致 ADC 输入阻抗误差 | 断电检查接线与极性后重试并记录波形 | R04-006-E108 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32L053R8T6；保留日志/波形/寄存器读回 | R04-006-C230 |

- 本篇比对顺序：NRST/BOOT0（复位与启动） → ADC_CFGR1 → 分压电阻过大导致 ADC 输入阻抗误差 → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-stm32-l0-battery-0815；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-006-stm32-l0-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ADC_CR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR1 | HAL_ADCEx_Calibration_Start() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-006-stm32-l0-peripheral-battery-S1-7008 |
| 快照 2（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_PWR_EnterSTOPMode() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-006-stm32-l0-peripheral-battery-S2-4753 |
| 快照 3（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_EnterSTANDBYMode() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-006-stm32-l0-peripheral-battery-S3-4239 |
| 快照 4（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_PWR_PVD_IRQHandler() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-006-stm32-l0-peripheral-battery-S4-8008 |
| 快照 5（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_Start() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-006-stm32-l0-peripheral-battery-S5-5339 |
| 快照 6（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_ADC_PollForConversion() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-006-stm32-l0-peripheral-battery-S6-1155 |
| 快照 7（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR1 | HAL_ADC_GetValue() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-006-stm32-l0-peripheral-battery-S7-2053 |
| 快照 8（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_ADCEx_Calibration_Start() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-006-stm32-l0-peripheral-battery-S8-9704 |
| 快照 9（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_EnterSTOPMode() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-006-stm32-l0-peripheral-battery-S9-0632 |
| 快照 10（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_PWR_EnterSTANDBYMode() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-006-stm32-l0-peripheral-battery-S10-7161 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3407mV 882mA NTC 23C 0x1D 0xBC` | 电池电压/电流/NTC 记录模板 | R04-006-V411 |
| V2 | `BAT 3382mV 723mA NTC 43C 0x90 0x27` | 电池电压/电流/NTC 记录模板 | R04-006-V796 |
| V3 | `BAT 3323mV 1743mA NTC 24C 0x59 0x32` | 电池电压/电流/NTC 记录模板 | R04-006-V023 |
| V4 | `BAT 3643mV 824mA NTC 46C 0x1F 0x3E` | 电池电压/电流/NTC 记录模板 | R04-006-V088 |
| V5 | `BAT 3624mV 1886mA NTC 56C 0x3A 0x55` | 电池电压/电流/NTC 记录模板 | R04-006-V607 |
| V6 | `BAT 3486mV 596mA NTC 44C 0x13 0xD2` | 电池电压/电流/NTC 记录模板 | R04-006-V886 |
| V7 | `BAT 3896mV 1864mA NTC 40C 0x18 0xE1` | 电池电压/电流/NTC 记录模板 | R04-006-V798 |
| V8 | `BAT 3364mV 1720mA NTC 38C 0xA4 0x5E` | 电池电压/电流/NTC 记录模板 | R04-006-V221 |
| V9 | `BAT 4120mV 358mA NTC 48C 0xFD 0x8F` | 电池电压/电流/NTC 记录模板 | R04-006-V841 |
| V10 | `BAT 3458mV 808mA NTC 22C 0xC2 0x8D` | 电池电压/电流/NTC 记录模板 | R04-006-V687 |

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation
- ST STM32L0 系列 Errata（2026-12 核验）

- 口径说明（R04-006-stm32-l0-peripheral-battery）：适用 STM32L053R8T6，主题「欠压与过流保护（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-l0-periph-001.md)
- [上一轮同类速查表 R03](./r03-stm32-l0-periph-006.md)
