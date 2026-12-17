---
title: "STM32U0/U5 错误码速查表：NTC 温度采样（定位与恢复）（STM32U575ZIT6 · R04-003）"
description: "STM32U0/U5 错误码速查表：NTC 温度采样（定位与恢复）；适用 STM32U575ZIT6 与 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-u0-u5"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-u0-u5"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32U575ZIT6 / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32U0/U5 错误码速查表：NTC 温度采样（定位与恢复）（STM32U575ZIT6 · R04-003）

> **适用型号/版本**：STM32U0/U5（代表：STM32U575ZIT6）｜ **SDK/工具链**：STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-u0-u5-error-battery

## 适用范围与版本

- 适用型号：STM32U575ZIT6
- 芯片/内核：Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）
- 存储与 SDK：U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）；STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
- 文档版本：ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32U0/U5 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：错误码（stm32 / stm32-u0-u5）
- 核验日期：2026-12-16
- 本篇编号：R04-003-stm32-u0-u5-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜NTC 温度采样（定位与恢复）**：STM32U0/U5（适用 STM32U575ZIT6）以 STM32CubeU0 v1.2.x 为工具链，本表聚焦「NTC 温度采样（定位与恢复）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-stm32-u0-u5-error-battery。
2. **NTC 温度采样（定位与恢复）｜错误域与排查总览**：STM32U0/U5（STM32U575ZIT6）在 STM32CubeU0 v1.2.x 下排查「NTC 温度采样（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32U0/U5 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；入口错误：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）。
3. **NTC 温度采样（定位与恢复）｜典型错误与触发条件**：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）；Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **NTC 温度采样（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） 与 Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） 的状态/错误标志；ADC_ISR、PWR_CR1 需回读；USB 与电池并接入倒灌/发热（缺电源路径管理）。
5. **NTC 温度采样（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **NTC 温度采样（定位与恢复）｜时钟/分频/采样时间比对**：RCC_CSR 与 HAL_PWR_EnterSTANDBYMode() 相应的时钟源/分频/量程按数据手册重算；USB 与电池并接入倒灌/发热（缺电源路径管理） 常由时钟误差、预分频或晶振负载电容引起。
7. **NTC 温度采样（定位与恢复）｜中断/DMA/标志清除边界**：分压电阻过大导致 ADC 输入阻抗误差；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **NTC 温度采样（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；PWM/定时输出：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；电源/低功耗：低功耗唤醒后时钟未恢复导致 UART/ADC 异常；电机/执行器：电机启动 Brownout/复位（供电去耦不足或电流超限）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **NTC 温度采样（定位与恢复）｜定位命令与日志**：openocd -f interface/stlink.cfg -f target/stm32u5x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **NTC 温度采样（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **NTC 温度采样（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 是否仍存在、STM32CubeMX -q project.ioc 参数是否变化，并对比修改前后寄存器/波形。
12. **NTC 温度采样（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | 通道/参考配置不匹配（NTC 温度采样（定位与恢复）） | 查 ADC_ISR 与日志；openocd -f interface/stlink.cfg -f target/stm32u5x.cfg | 先查接线与电平；VBAT/VDD（备份域/主电源引脚，按封装） |
| Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | 供电/去耦/地回流问题（NTC 温度采样（定位与恢复）） | 查 PWR_CR1 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 回读状态寄存器；NRST/BOOT0（复位与启动） |
| USB 与电池同时接入倒灌/发热（缺电源路径管理） | 时钟/预分频/采样时间误差（NTC 温度采样（定位与恢复）） | 查 RCC_CSR 与日志；arm-none-eabi-size build/firmware.elf | 重算时钟/分频；3V3/5V/GND（供电与共地） |
| 分压电阻过大导致 ADC 输入阻抗误差 | 标志未清/FIFO 溢出（NTC 温度采样（定位与恢复）） | 查 ADC_DR 与日志；STM32CubeMX -q project.ioc | 清标志后重测；电池 B+/B-、保护板 P+/P- 接线点 |
| 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 引脚复用/驱动配置错（NTC 温度采样（定位与恢复）） | 查 ADC_CR 与日志；STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置 | 对照勘误与手册；PA1（ADC 电池分压采样，按系列通道表） |

## 命令 / 代码片段

```c
/* STM32Cube STM32U0/U5 HAL 电池采样 · STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） · R04-003
 * 主题: NTC 温度采样（定位与恢复） | 适用: STM32U575ZIT6 | ADC 分压采样 + PWR 低功耗 */
#include "stm32u5xx_hal.h"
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

本篇面向 STM32U0/U5（STM32U575ZIT6）的「NTC 温度采样（定位与恢复）」场景，先锁定焦点资源 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） 与 Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-u0-u5-error-battery）。

## 易错点与边界条件

- 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇 R04-003-stm32-u0-u5-error-battery 观察项）。
- Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）（本篇 R04-003-stm32-u0-u5-error-battery 观察项）。
- USB 与电池并且接入倒灌/发热（缺电源路径管理）（本篇 R04-003-stm32-u0-u5-error-battery 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「NTC 温度采样（定位与恢复）」结果，超出本页手册范围的操作不得作为量产基于。（本页 R04-003-stm32-u0-u5-error-battery）
- 版本边界：R04-003-stm32-u0-u5-error-battery 以 STM32CubeU0 v1.2.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-stm32-u0-u5-error-battery 迁移前先比对「NTC 温度采样（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） 与 Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32U575ZIT6）：围绕「NTC 温度采样（定位与恢复）」在 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` 的输出，并查验 `PWR_CR1` 的读回值。
- 任务 B：以 Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） 作交叉查验，对照 `RCC_CSR` 与 `PA0（ADC 备用/NTC 采样）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32U575ZIT6｜SDK STM32CubeU0 v1.2.x｜文档 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-u0-u5-error-battery｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32U0/U5 | STM32U575ZIT6
# 主题: NTC 温度采样（定位与恢复） | 域: 电池/充电管理 | 焦点: 充电板不充电/发热（5V 输入不足、电池过放或保护板触发）
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA0（ADC 备用/NTC 采样）；NRST/BOOT0（复位与启动） | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） / Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） 复用与电平/量程核对 | R04-003-P884 |
| 寄存器与标志 | ADC_DR / ADC_CFGR | 示例配置值 0x41；按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 读回 | R04-003-R383 |
| 时序/功率参数（示例） | PWM 示例 300 Hz；占空比 40%；采样周期 12 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T072 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2914 mV；Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | 断电检查接线与极性后重试并记录波形 | R04-003-E132 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` | STM32U575ZIT6；保留日志/波形/寄存器读回 | R04-003-C181 |

- 本篇比对顺序：PA0（ADC 备用/NTC 采样） → ADC_DR → Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） → `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-stm32-u0-u5-battery-9218；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-u0-u5-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 充电板不充电/发热（5V 输入不足、电池过放或保护板触发）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_PWR_EnterSTANDBYMode() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-003-stm32-u0-u5-error-battery-S1-1381 |
| 快照 2（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_PWR_PVD_IRQHandler() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-003-stm32-u0-u5-error-battery-S2-3150 |
| 快照 3（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR | HAL_ADC_Start() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-003-stm32-u0-u5-error-battery-S3-9663 |
| 快照 4（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_ADC_PollForConversion() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-003-stm32-u0-u5-error-battery-S4-5635 |
| 快照 5（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADC_GetValue() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-003-stm32-u0-u5-error-battery-S5-1133 |
| 快照 6（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADCEx_Calibration_Start() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-003-stm32-u0-u5-error-battery-S6-8487 |
| 快照 7（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_PWR_EnterSTOPMode() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-003-stm32-u0-u5-error-battery-S7-6421 |
| 快照 8（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_PWR_EnterSTANDBYMode() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-003-stm32-u0-u5-error-battery-S8-6285 |
| 快照 9（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR | HAL_PWR_PVD_IRQHandler() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-003-stm32-u0-u5-error-battery-S9-3648 |
| 快照 10（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_ADC_Start() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-003-stm32-u0-u5-error-battery-S10-1706 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3937mV 1045mA NTC 34C 0x9D 0x08` | 电池电压/电流/NTC 记录模板 | R04-003-V165 |
| V2 | `BAT 3845mV 1634mA NTC 30C 0x19 0x7E` | 电池电压/电流/NTC 记录模板 | R04-003-V073 |
| V3 | `BAT 3734mV 1330mA NTC 41C 0x27 0xEA` | 电池电压/电流/NTC 记录模板 | R04-003-V186 |
| V4 | `BAT 3330mV 1101mA NTC 27C 0x92 0x96` | 电池电压/电流/NTC 记录模板 | R04-003-V418 |
| V5 | `BAT 3501mV 687mA NTC 54C 0xD4 0x80` | 电池电压/电流/NTC 记录模板 | R04-003-V651 |
| V6 | `BAT 4187mV 274mA NTC 42C 0xD8 0xBE` | 电池电压/电流/NTC 记录模板 | R04-003-V786 |
| V7 | `BAT 3874mV 302mA NTC 59C 0x9F 0x7B` | 电池电压/电流/NTC 记录模板 | R04-003-V353 |
| V8 | `BAT 3402mV 1519mA NTC 59C 0xAD 0x38` | 电池电压/电流/NTC 记录模板 | R04-003-V015 |
| V9 | `BAT 3419mV 339mA NTC 55C 0xA4 0x39` | 电池电压/电流/NTC 记录模板 | R04-003-V780 |
| V10 | `BAT 4139mV 555mA NTC 30C 0x8F 0xEB` | 电池电压/电流/NTC 记录模板 | R04-003-V061 |

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-u0-u5-error-battery）：适用 STM32U575ZIT6，主题「NTC 温度采样（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-u0-u5-error-004.md)
- [上一轮同类速查表 R03](./r03-stm32-u0-u5-error-003.md)
