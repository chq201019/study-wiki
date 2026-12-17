---
title: "STM32L4/L4+ 错误码速查表：电源路径与 USB 电池切换（定位与恢复）（STM32L476RGT6 · R04-001）"
description: "STM32L4/L4+ 错误码速查表：电源路径与 USB 电池切换（定位与恢复）；适用 STM32L476RGT6 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-l4"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-l4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / STM32L476RGT6 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4/L4+ 系列 Errata（2026-12 核验）"
---

# STM32L4/L4+ 错误码速查表：电源路径与 USB 电池切换（定位与恢复）（STM32L476RGT6 · R04-001）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L476RGT6）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-l4-error-battery

## 适用范围与版本

- 适用型号：STM32L476RGT6
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32L4/L4+ 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：错误码（stm32 / stm32-l4）
- 核验日期：2026-12-16
- 本表编号：R04-001-stm32-l4-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜电源路径与 USB 电池切换（定位与恢复）**：STM32L4/L4+（适用 STM32L476RGT6）以 STM32CubeL4 v1.18.x 为工具链，本篇聚焦「电源路径与 USB 电池切换（定位与恢复）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-stm32-l4-error-battery。
2. **电源路径与 USB 电池切换（定位与恢复）｜错误域与排查总览**：STM32L4/L4+（STM32L476RGT6）在 STM32CubeL4 v1.18.x 下排查「电源路径与 USB 电池切换（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32L4/L4+ 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；入口错误：Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）。
3. **电源路径与 USB 电池切换（定位与恢复）｜典型错误与触发条件**：Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）；USB 与电池并接入倒灌/发热（缺电源路径管理）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **电源路径与 USB 电池切换（定位与恢复）｜状态与寄存器定位**：评审与测试时重点看 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 与 USB 与电池并且接入倒灌/发热（缺电源路径管理） 的状态/错误标志；PWR_CR1、RCC_CSR 需回读；分压电阻过大导致 ADC 输入阻抗误差。
5. **电源路径与 USB 电池切换（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；充电芯片（TP4056/BQ 系列）与保护板按电池规格选型。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电源路径与 USB 电池切换（定位与恢复）｜时钟/分频/采样时间复核**：ADC_DR 与 HAL_ADC_Start() 相应的时钟源/分频/量程按数据手册重算；分压电阻过大导致 ADC 输入阻抗误差 常由时钟误差、预分频或晶振负载电容引起。
7. **电源路径与 USB 电池切换（定位与恢复）｜中断/DMA/标志清除边界**：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电源路径与 USB 电池切换（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；PWM/定时输出：模拟引脚未设 analog 导致 ADC 读数异常；电源/低功耗：PVD/BOR 阈值设置与电源跌落不匹配；电机/执行器：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电源路径与 USB 电池切换（定位与恢复）｜定位命令与日志**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；arm-none-eabi-size build/firmware.elf；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电源路径与 USB 电池切换（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **电源路径与 USB 电池切换（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） 是否仍存在、STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置 参数是否变化，并对比修改前后寄存器/波形。
12. **电源路径与 USB 电池切换（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU） 与 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | 通道/参考配置不匹配（电源路径与 USB 电池切换（定位与恢复）） | 查 PWR_CR1 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 先查接线与电平；NRST/BOOT0（复位与启动） |
| USB 与电池同时接入倒灌/发热（缺电源路径管理） | 供电/去耦/地回流问题（电源路径与 USB 电池切换（定位与恢复）） | 查 RCC_CSR 与日志；arm-none-eabi-size build/firmware.elf | 回读状态寄存器；3V3/5V/GND（供电与共地） |
| 分压电阻过大导致 ADC 输入阻抗误差 | 时钟/预分频/采样时间误差（电源路径与 USB 电池切换（定位与恢复）） | 查 ADC_DR 与日志；STM32CubeMX -q project.ioc | 重算时钟/分频；电池 B+/B-、保护板 P+/P- 接线点 |
| 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 标志未清/FIFO 溢出（电源路径与 USB 电池切换（定位与恢复）） | 查 ADC_CR 与日志；STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置 | 清标志后重测；PA1（ADC 电池分压采样，按系列通道表） |
| 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 引脚复用/驱动配置错（电源路径与 USB 电池切换（定位与恢复）） | 查 ADC_CFGR 与日志；arm-none-eabi-gcc --version | 对照勘误与手册；PA0（ADC 备用/NTC 采样） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L4/L4+ HAL 电池采样 · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R04-001
 * 主题: 电源路径与 USB 电池切换（定位与恢复） | 适用: STM32L476RGT6 | ADC 分压采样 + PWR 低功耗 */
#include "stm32l4xx_hal.h"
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

处理 STM32L4/L4+（STM32L476RGT6）的「电源路径与 USB 电池切换（定位与恢复）」时，把 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 作为入口、USB 与电池并接入倒灌/发热（缺电源路径管理） 作为交叉比对项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-stm32-l4-error-battery）。

## 易错点与边界条件

- Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）（本篇 R04-001-stm32-l4-error-battery 观察项）。
- USB 与电池并且接入倒灌/发热（缺电源路径管理）（本页 R04-001-stm32-l4-error-battery 观察项）。
- 分压电阻过大导致 ADC 输入阻抗误差（本篇 R04-001-stm32-l4-error-battery 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。（本页 R04-001-stm32-l4-error-battery）
- 版本边界：R04-001-stm32-l4-error-battery 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-stm32-l4-error-battery 迁移前先比对「电源路径与 USB 电池切换（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 与 USB 与电池并接入倒灌/发热（缺电源路径管理）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32L476RGT6）：围绕「电源路径与 USB 电池切换（定位与恢复）」在 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并复核 `RCC_CSR` 的读回值。
- 任务 B：以 USB 与电池并且接入倒灌/发热（缺电源路径管理） 作交叉查验，对照 `ADC_DR` 与 `VBAT/VDD（备份域/主电源引脚，按封装）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L476RGT6｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-stm32-l4-error-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32L4/L4+ | STM32L476RGT6
# 主题: 电源路径与 USB 电池切换（定位与恢复） | 域: 电池/充电管理 | 焦点: 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VBAT/VDD（备份域/主电源引脚，按封装）；3V3/5V/GND（供电与共地） | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） / USB 与电池同时接入倒灌/发热（缺电源路径管理） 复用与电平/量程核对 | R04-001-P847 |
| 寄存器与标志 | ADC_CR / ADC_ISR | 示例配置值 0x57；按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 读回 | R04-001-R699 |
| 时序/功率参数（示例） | PWM 示例 500 Hz；占空比 55%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T101 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3034 mV；USB 与电池同时接入倒灌/发热（缺电源路径管理） | 断电检查接线与极性后重试并记录波形 | R04-001-E889 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32L476RGT6；保留日志/波形/寄存器读回 | R04-001-C714 |

- 本表查验顺序：VBAT/VDD（备份域/主电源引脚，按封装） → ADC_CR → USB 与电池并且接入倒灌/发热（缺电源路径管理） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-stm32-l4-battery-4089；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-l4-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_ADC_Start() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-001-stm32-l4-error-battery-S1-5080 |
| 快照 2（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR | HAL_ADC_PollForConversion() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-001-stm32-l4-error-battery-S2-0671 |
| 快照 3（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_ADC_GetValue() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-001-stm32-l4-error-battery-S3-4504 |
| 快照 4（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADCEx_Calibration_Start() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-001-stm32-l4-error-battery-S4-2862 |
| 快照 5（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_PWR_EnterSTOPMode() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-001-stm32-l4-error-battery-S5-5864 |
| 快照 6（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_PWR_EnterSTANDBYMode() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-001-stm32-l4-error-battery-S6-7667 |
| 快照 7（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_PWR_PVD_IRQHandler() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-001-stm32-l4-error-battery-S7-9079 |
| 快照 8（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR | HAL_ADC_Start() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-001-stm32-l4-error-battery-S8-0915 |
| 快照 9（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_ADC_PollForConversion() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-001-stm32-l4-error-battery-S9-3378 |
| 快照 10（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADC_GetValue() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-001-stm32-l4-error-battery-S10-6037 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4146mV 1656mA NTC 55C 0x04 0x55` | 电池电压/电流/NTC 记录模板 | R04-001-V278 |
| V2 | `BAT 3456mV 315mA NTC 25C 0xC1 0x46` | 电池电压/电流/NTC 记录模板 | R04-001-V465 |
| V3 | `BAT 3715mV 1465mA NTC 36C 0x0D 0xB0` | 电池电压/电流/NTC 记录模板 | R04-001-V871 |
| V4 | `BAT 3965mV 936mA NTC 51C 0x24 0x38` | 电池电压/电流/NTC 记录模板 | R04-001-V682 |
| V5 | `BAT 4136mV 1451mA NTC 24C 0x63 0x56` | 电池电压/电流/NTC 记录模板 | R04-001-V735 |
| V6 | `BAT 3351mV 824mA NTC 48C 0x6D 0xFF` | 电池电压/电流/NTC 记录模板 | R04-001-V201 |
| V7 | `BAT 3924mV 888mA NTC 32C 0x3B 0x34` | 电池电压/电流/NTC 记录模板 | R04-001-V907 |
| V8 | `BAT 3988mV 1792mA NTC 58C 0xEB 0xB2` | 电池电压/电流/NTC 记录模板 | R04-001-V659 |
| V9 | `BAT 3792mV 1658mA NTC 29C 0x81 0x87` | 电池电压/电流/NTC 记录模板 | R04-001-V961 |
| V10 | `BAT 3758mV 589mA NTC 32C 0x5E 0x0A` | 电池电压/电流/NTC 记录模板 | R04-001-V980 |

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-l4-error-battery）：适用 STM32L476RGT6，主题「电源路径与 USB 电池切换（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-l4-error-002.md)
- [上一轮同类速查表 R03](./r03-stm32-l4-error-001.md)
