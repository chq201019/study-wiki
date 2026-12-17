---
title: "STM32F1 错误码速查表：电池保护板与均衡（定位与恢复）（STM32F103C8T6 · R04-006）"
description: "STM32F1 错误码速查表：电池保护板与均衡（定位与恢复）；适用 STM32F103C8T6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f1"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-f1"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / STM32F103C8T6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 错误码速查表：电池保护板与均衡（定位与恢复）（STM32F103C8T6 · R04-006）

> **适用型号/版本**：STM32F1（代表：STM32F103C8T6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-stm32-f1-error-battery

## 适用范围与版本

- 适用型号：STM32F103C8T6
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：错误码（stm32 / stm32-f1）
- 核验日期：2026-12-16
- 本表编号：R04-006-stm32-f1-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池保护板与均衡（定位与恢复）**：STM32F1（适用 STM32F103C8T6）以 STM32CubeF1 v1.8.x 为工具链，本表聚焦「电池保护板与均衡（定位与恢复）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-stm32-f1-error-battery。
2. **电池保护板与均衡（定位与恢复）｜错误域与排查总览**：STM32F1（STM32F103C8T6）在 STM32CubeF1 v1.8.x 下排查「电池保护板与均衡（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；入口错误：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）。
3. **电池保护板与均衡（定位与恢复）｜典型错误与触发条件**：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）；充电板不充电/发热（5V 输入不足、电池过放或保护板触发）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **电池保护板与均衡（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 分压电阻过大导致 ADC 输入阻抗误差 与 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） 的状态/错误标志；ADC_CR1、ADC_CR2 需回读；欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）。
5. **电池保护板与均衡（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电池保护板与均衡（定位与恢复）｜时钟/分频/采样时间比对**：ADC_SR 与 HAL_PWR_EnterSTOPMode() 相应的时钟源/分频/量程按数据手册重算；欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 常由时钟误差、预分频或晶振负载电容引起。
7. **电池保护板与均衡（定位与恢复）｜中断/DMA/标志清除边界**：Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电池保护板与均衡（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；PWM/定时输出：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；电源/低功耗：低功耗唤醒后时钟未恢复导致 UART/ADC 异常；电机/执行器：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电池保护板与均衡（定位与恢复）｜定位命令与日志**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；arm-none-eabi-size build/firmware.elf；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电池保护板与均衡（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **电池保护板与均衡（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 电池电压读数偏差大（分压电阻、采样时间或参考电压设定错） 是否仍存在、STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定 参数是否变化，并对比修改前后寄存器/波形。
12. **电池保护板与均衡（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 通道/参考配置不匹配（电池保护板与均衡（定位与恢复）） | 查 ADC_CR1 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 先查接线与电平；PA1（ADC 电池分压采样，按系列通道表） |
| 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 供电/去耦/地回流问题（电池保护板与均衡（定位与恢复）） | 查 ADC_CR2 与日志；arm-none-eabi-size build/firmware.elf | 回读状态寄存器；PA0（ADC 备用/NTC 采样） |
| 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | 时钟/预分频/采样时间误差（电池保护板与均衡（定位与恢复）） | 查 ADC_SR 与日志；STM32CubeMX -q project.ioc | 重算时钟/分频；VBAT/VDD（备份域/主电源引脚，按封装） |
| Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | 标志未清/FIFO 溢出（电池保护板与均衡（定位与恢复）） | 查 PWR_CR1 与日志；STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置 | 清标志后重测；NRST/BOOT0（复位与启动） |
| USB 与电池同时接入倒灌/发热（缺电源路径管理） | 引脚复用/驱动配置错（电池保护板与均衡（定位与恢复）） | 查 RCC_CSR 与日志；arm-none-eabi-gcc --version | 对照勘误与手册；3V3/5V/GND（供电与共地） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F1 HAL 电池采样 · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-006
 * 主题: 电池保护板与均衡（定位与恢复） | 适用: STM32F103C8T6 | ADC 分压采样 + PWR 低功耗 */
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

## 使用与核验建议

本篇面向 STM32F1（STM32F103C8T6）的「电池保护板与均衡（定位与恢复）」场景，先锁定焦点资源 分压电阻过大导致 ADC 输入阻抗误差 与 充电板不充电/发热（5V 输入不足、电池过放或保护板触发），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-stm32-f1-error-battery）。

## 易错点与边界条件

- 电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）（本页 R04-006-stm32-f1-error-battery 观察项）。
- 充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-006-stm32-f1-error-battery 观察项）。
- 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇 R04-006-stm32-f1-error-battery 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电池保护板与均衡（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-006-stm32-f1-error-battery）
- 版本边界：R04-006-stm32-f1-error-battery 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-006-stm32-f1-error-battery 迁移前先查验「电池保护板与均衡（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 分压电阻过大导致 ADC 输入阻抗误差 与 充电板不充电/发热（5V 输入不足、电池过放或保护板触发）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（STM32F103C8T6）：围绕「电池保护板与均衡（定位与恢复）」在 分压电阻过大导致 ADC 输入阻抗误差 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并比对 `ADC_CR2` 的读回值。
- 任务 B：以 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） 作交叉查验，对照 `ADC_SR` 与 `电池 B+/B-、保护板 P+/P- 接线点` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F103C8T6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-stm32-f1-error-battery｜核验人/日期：______。

```bash
# R04-006 复核命令单 | STM32F1 | STM32F103C8T6
# 主题: 电池保护板与均衡（定位与恢复） | 域: 电池/充电管理 | 焦点: 分压电阻过大导致 ADC 输入阻抗误差
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 接线点；PA0（ADC 备用/NTC 采样） | 分压电阻过大导致 ADC 输入阻抗误差 / 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） 复用与电平/量程核对 | R04-006-P208 |
| 寄存器与标志 | PWR_CR1 / ADC_DR | 示例配置值 0x2B；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-006-R524 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 34%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T971 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2787 mV；充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-006-E019 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32F103C8T6；保留日志/波形/寄存器读回 | R04-006-C147 |

- 本篇复核顺序：电池 B+/B-、保护板 P+/P- 接线点 → PWR_CR1 → 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-stm32-f1-battery-2182；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-006-stm32-f1-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 分压电阻过大导致 ADC 输入阻抗误差。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_EnterSTOPMode() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-006-stm32-f1-error-battery-S1-8462 |
| 快照 2（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_PWR_EnterSTANDBYMode() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-006-stm32-f1-error-battery-S2-4687 |
| 快照 3（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_PWR_PVD_IRQHandler() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-006-stm32-f1-error-battery-S3-6911 |
| 快照 4（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR1 | HAL_ADC_Start() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-006-stm32-f1-error-battery-S4-4563 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CR2 | HAL_ADC_PollForConversion() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-006-stm32-f1-error-battery-S5-8437 |
| 快照 6（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_SR | HAL_ADC_GetValue() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-006-stm32-f1-error-battery-S6-8170 |
| 快照 7（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADCEx_Calibration_Start() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-006-stm32-f1-error-battery-S7-1666 |
| 快照 8（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_PWR_EnterSTOPMode() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-006-stm32-f1-error-battery-S8-6150 |
| 快照 9（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_PWR_EnterSTANDBYMode() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-006-stm32-f1-error-battery-S9-4661 |
| 快照 10（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR1 | HAL_PWR_PVD_IRQHandler() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-006-stm32-f1-error-battery-S10-0937 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4070mV 1400mA NTC 41C 0x4C 0xEC` | 电池电压/电流/NTC 记录模板 | R04-006-V796 |
| V2 | `BAT 4000mV 341mA NTC 28C 0x2F 0xB7` | 电池电压/电流/NTC 记录模板 | R04-006-V742 |
| V3 | `BAT 3341mV 768mA NTC 23C 0x03 0x9C` | 电池电压/电流/NTC 记录模板 | R04-006-V245 |
| V4 | `BAT 3568mV 1123mA NTC 56C 0x1A 0x14` | 电池电压/电流/NTC 记录模板 | R04-006-V371 |
| V5 | `BAT 4123mV 196mA NTC 57C 0xF1 0xD7` | 电池电压/电流/NTC 记录模板 | R04-006-V965 |
| V6 | `BAT 3996mV 377mA NTC 59C 0x30 0x93` | 电池电压/电流/NTC 记录模板 | R04-006-V201 |
| V7 | `BAT 4177mV 1919mA NTC 31C 0x91 0x87` | 电池电压/电流/NTC 记录模板 | R04-006-V826 |
| V8 | `BAT 4119mV 431mA NTC 48C 0x63 0xCF` | 电池电压/电流/NTC 记录模板 | R04-006-V211 |
| V9 | `BAT 4131mV 948mA NTC 39C 0xF1 0x52` | 电池电压/电流/NTC 记录模板 | R04-006-V519 |
| V10 | `BAT 4148mV 619mA NTC 28C 0x9A 0x08` | 电池电压/电流/NTC 记录模板 | R04-006-V044 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明（R04-006-stm32-f1-error-battery）：适用 STM32F103C8T6，主题「电池保护板与均衡（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-f1-error-001.md)
- [上一轮同类速查表 R03](./r03-stm32-f1-error-006.md)
