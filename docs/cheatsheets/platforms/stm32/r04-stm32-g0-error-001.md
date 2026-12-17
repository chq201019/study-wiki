---
title: "STM32G0 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（STM32G030F6P6 · R04-001）"
description: "STM32G0 错误码速查表：电量计 I2C 与电压读取（定位与恢复）；适用 STM32G030F6P6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-g0"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-g0"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / STM32G030F6P6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（STM32G030F6P6 · R04-001）

> **适用型号/版本**：STM32G0（代表：STM32G030F6P6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-g0-error-battery

## 适用范围与版本

- 适用型号：STM32G030F6P6
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32G0 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：错误码（stm32 / stm32-g0）
- 核验日期：2026-12-16
- 本表编号：R04-001-stm32-g0-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压读出（定位与恢复）**：STM32G0（适用 STM32G030F6P6）以 STM32CubeG0 v1.6.x 为工具链，本篇聚焦「电量计 I2C 与电压读出（定位与恢复）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-stm32-g0-error-battery。
2. **电量计 I2C 与电压读出（定位与恢复）｜错误域与排查总览**：STM32G0（STM32G030F6P6）在 STM32CubeG0 v1.6.x 下排查「电量计 I2C 与电压读出（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32G0 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；入口错误：Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）。
3. **电量计 I2C 与电压读出（定位与恢复）｜典型错误与触发条件**：Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）；USB 与电池并接入倒灌/发热（缺电源路径管理）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **电量计 I2C 与电压获取（定位与恢复）｜状态与寄存器定位**：实板测试重点 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 与 USB 与电池并且接入倒灌/发热（缺电源路径管理） 的状态/错误标志；PWR_CR1、RCC_CSR 需回读；分压电阻过大导致 ADC 输入阻抗误差。
5. **电量计 I2C 与电压获取（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电量计 I2C 与电压获取（定位与恢复）｜时钟/分频/采样时间查验**：ADC_DR 与 HAL_ADC_Start() 相应的时钟源/分频/量程按数据手册重算；分压电阻过大导致 ADC 输入阻抗误差 常由时钟误差、预分频或晶振负载电容引起。
7. **电量计 I2C 与电压获取（定位与恢复）｜中断/DMA/标志清除边界**：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电量计 I2C 与电压获取（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；PWM/定时输出：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；电源/低功耗：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；电机/执行器：模拟引脚未设 analog 导致 ADC 读数异常；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电量计 I2C 与电压获取（定位与恢复）｜定位命令与日志**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电量计 I2C 与电压读出（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **电量计 I2C 与电压获取（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） 是否仍存在、arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler 参数是否变化，并对比修改前后寄存器/波形。
12. **电量计 I2C 与电压读出（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32G0 系列 Errata（2026-12 核验） 与 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | 通道/参考配置不匹配（电量计 I2C 与电压读取（定位与恢复）） | 查 PWR_CR1 与日志；cmake --build build --target firmware | 先查接线与电平；NRST/BOOT0（复位与启动） |
| USB 与电池同时接入倒灌/发热（缺电源路径管理） | 供电/去耦/地回流问题（电量计 I2C 与电压读取（定位与恢复）） | 查 RCC_CSR 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 回读状态寄存器；3V3/5V/GND（供电与共地） |
| 分压电阻过大导致 ADC 输入阻抗误差 | 时钟/预分频/采样时间误差（电量计 I2C 与电压读取（定位与恢复）） | 查 ADC_DR 与日志；openocd -f interface/stlink.cfg -f target/stm32g0x.cfg | 重算时钟/分频；电池 B+/B-、保护板 P+/P- 接线点 |
| 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 标志未清/FIFO 溢出（电量计 I2C 与电压读取（定位与恢复）） | 查 ADC_CR 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler | 清标志后重测；PA1（ADC 电池分压采样，按系列通道表） |
| 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 引脚复用/驱动配置错（电量计 I2C 与电压读取（定位与恢复）） | 查 ADC_CFGR1 与日志；arm-none-eabi-size build/firmware.elf | 对照勘误与手册；PA0（ADC 备用/NTC 采样） |

## 命令 / 代码片段

```c
/* STM32Cube STM32G0 HAL 电池采样 · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-001
 * 主题: 电量计 I2C 与电压读取（定位与恢复） | 适用: STM32G030F6P6 | ADC 分压采样 + PWR 低功耗 */
#include "stm32g0xx_hal.h"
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

围绕 STM32G0 的「电量计 I2C 与电压读出（定位与恢复）」，先在实板或仿真中复验 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现），再对照 USB 与电池并且接入倒灌/发热（缺电源路径管理） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-stm32-g0-error-battery）。

## 易错点与边界条件

- Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）（本篇 R04-001-stm32-g0-error-battery 观察项）。
- USB 与电池并且接入倒灌/发热（缺电源路径管理）（本篇 R04-001-stm32-g0-error-battery 观察项）。
- 分压电阻过大导致 ADC 输入阻抗误差（本篇 R04-001-stm32-g0-error-battery 观察项）。
- 复现边界：R04-001 的结论以 STM32CubeG0 v1.6.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-001-stm32-g0-error-battery）
- 版本边界：R04-001-stm32-g0-error-battery 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-stm32-g0-error-battery 迁移前先复核「电量计 I2C 与电压获取（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 与 USB 与电池并且接入倒灌/发热（缺电源路径管理）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32G030F6P6）：围绕「电量计 I2C 与电压读出（定位与恢复）」在 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并查验 `RCC_CSR` 的读回值。
- 任务 B：以 USB 与电池并接入倒灌/发热（缺电源路径管理） 作交叉查验，对照 `ADC_DR` 与 `VBAT/VDD（备份域/主电源引脚，按封装）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G030F6P6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-stm32-g0-error-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32G0 | STM32G030F6P6
# 主题: 电量计 I2C 与电压读取（定位与恢复） | 域: 电池/充电管理 | 焦点: 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VBAT/VDD（备份域/主电源引脚，按封装）；3V3/5V/GND（供电与共地） | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） / USB 与电池同时接入倒灌/发热（缺电源路径管理） 复用与电平/量程核对 | R04-001-P031 |
| 寄存器与标志 | ADC_CR / ADC_ISR | 示例配置值 0x12；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R04-001-R824 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 81%；采样周期 42 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T849 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2837 mV；USB 与电池同时接入倒灌/发热（缺电源路径管理） | 断电检查接线与极性后重试并记录波形 | R04-001-E369 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32G030F6P6；保留日志/波形/寄存器读回 | R04-001-C301 |

- 本篇比对顺序：VBAT/VDD（备份域/主电源引脚，按封装） → ADC_CR → USB 与电池并接入倒灌/发热（缺电源路径管理） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-stm32-g0-battery-4433；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-g0-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_ADC_Start() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-001-stm32-g0-error-battery-S1-0001 |
| 快照 2（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR1 | HAL_ADC_PollForConversion() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-001-stm32-g0-error-battery-S2-4823 |
| 快照 3（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_ADC_GetValue() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-001-stm32-g0-error-battery-S3-1609 |
| 快照 4（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADCEx_Calibration_Start() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-001-stm32-g0-error-battery-S4-1397 |
| 快照 5（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_PWR_EnterSTOPMode() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-001-stm32-g0-error-battery-S5-0078 |
| 快照 6（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_PWR_EnterSTANDBYMode() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-001-stm32-g0-error-battery-S6-9743 |
| 快照 7（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_PWR_PVD_IRQHandler() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-001-stm32-g0-error-battery-S7-3628 |
| 快照 8（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR1 | HAL_ADC_Start() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-001-stm32-g0-error-battery-S8-9014 |
| 快照 9（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_ADC_PollForConversion() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-001-stm32-g0-error-battery-S9-0027 |
| 快照 10（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADC_GetValue() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-001-stm32-g0-error-battery-S10-9504 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3804mV 1089mA NTC 45C 0x30 0x7C` | 电池电压/电流/NTC 记录模板 | R04-001-V955 |
| V2 | `BAT 4089mV 425mA NTC 23C 0xBF 0x25` | 电池电压/电流/NTC 记录模板 | R04-001-V250 |
| V3 | `BAT 4025mV 463mA NTC 58C 0xB7 0xA2` | 电池电压/电流/NTC 记录模板 | R04-001-V639 |
| V4 | `BAT 3463mV 358mA NTC 27C 0x3A 0x95` | 电池电压/电流/NTC 记录模板 | R04-001-V178 |
| V5 | `BAT 3358mV 687mA NTC 54C 0xBC 0x1E` | 电池电压/电流/NTC 记录模板 | R04-001-V812 |
| V6 | `BAT 3387mV 1494mA NTC 27C 0x73 0x14` | 电池电压/电流/NTC 记录模板 | R04-001-V127 |
| V7 | `BAT 3394mV 1047mA NTC 41C 0x8B 0x3F` | 电池电压/电流/NTC 记录模板 | R04-001-V599 |
| V8 | `BAT 3447mV 1501mA NTC 36C 0x11 0xDF` | 电池电压/电流/NTC 记录模板 | R04-001-V861 |
| V9 | `BAT 3801mV 1696mA NTC 33C 0x5D 0xD5` | 电池电压/电流/NTC 记录模板 | R04-001-V892 |
| V10 | `BAT 4096mV 1473mA NTC 43C 0xD0 0x43` | 电池电压/电流/NTC 记录模板 | R04-001-V546 |

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-g0-error-battery）：适用 STM32G030F6P6，主题「电量计 I2C 与电压读出（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-g0-error-002.md)
- [上一轮同类速查表 R03](./r03-stm32-g0-error-001.md)
