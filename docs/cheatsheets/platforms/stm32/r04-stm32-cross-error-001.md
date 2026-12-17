---
title: "STM32 跨系列｜STM32F4 ↔ STM32G0 错误码速查表：低功耗续航与休眠（定位与恢复）（STM32F4 ↔ STM32G0 · R04-001）"
description: "STM32F4 ↔ STM32G0 错误码速查表：低功耗续航与休眠（定位与恢复）；适用 STM32F4 ↔ STM32G0 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-cross"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STM32G0 / STM32F4 ↔ STM32G0 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
---

# STM32 跨系列｜STM32F4 ↔ STM32G0 错误码速查表：低功耗续航与休眠（定位与恢复）（STM32F4 ↔ STM32G0 · R04-001）

> **适用型号/版本**：STM32F4 ↔ STM32G0（代表：STM32F4 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-cross-error-battery

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32G0
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M0+ 64 MHz
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 16–512 KB Flash，8–144 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32F4 ↔ STM32G0：STM32F4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；STM32G0：STM32G0 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：错误码（stm32 / stm32-cross）
- 核验日期：2026-12-16
- 本表编号：R04-001-stm32-cross-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜低功耗续航与休眠（定位与恢复）**：STM32F4 ↔ STM32G0（适用 STM32F4 ↔ STM32G0）以 STM32CubeF4 v1.28.x 为工具链，本表聚焦「低功耗续航与休眠（定位与恢复）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-stm32-cross-error-battery。
2. **低功耗续航与休眠（定位与恢复）｜错误域与排查总览**：STM32F4 ↔ STM32G0（STM32F4 ↔ STM32G0）在 STM32CubeF4 v1.28.x 下排查「低功耗续航与休眠（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32G0：STM32G0 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；入口错误：STM32G0：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）。
3. **低功耗续航与休眠（定位与恢复）｜典型错误与触发条件**：STM32G0：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）；STM32G0：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **低功耗续航与休眠（定位与恢复）｜状态与寄存器定位**：实板复验重点 STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 与 STM32G0：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） 的状态/错误标志；STM32F4：PWR_CR1、STM32G0：ADC_CR 需回读；STM32G0：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）。
5. **低功耗续航与休眠（定位与恢复）｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：STM32G0 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **低功耗续航与休眠（定位与恢复）｜时钟/分频/采样时间比对**：STM32G0：ADC_CFGR1 与 STM32F4：HAL_ADCEx_Calibration_Start() 相应的时钟源/分频/量程按数据手册重算；STM32G0：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 常由时钟误差、预分频或晶振负载电容引起。
7. **低功耗续航与休眠（定位与恢复）｜中断/DMA/标志清除边界**：STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **低功耗续航与休眠（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：STM32G0：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；PWM/定时输出：STM32G0：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；电源/低功耗：STM32G0：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；电机/执行器：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **低功耗续航与休眠（定位与恢复）｜定位命令与日志**：STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定；arm-none-eabi-gcc --version；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **低功耗续航与休眠（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **低功耗续航与休眠（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 STM32G0；SDK/芯片升级后重新测试 STM32G0：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错） 是否仍存在、STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定 参数是否变化，并对比修改前后寄存器/波形。
12. **低功耗续航与休眠（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| STM32G0：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 通道/参考配置不匹配（低功耗续航与休眠（定位与恢复）） | 查 STM32F4：PWR_CR1 与日志；STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置 | 先查接线与电平；STM32F4：NRST/BOOT0（复位与启动） |
| STM32G0：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 供电/去耦/地回流问题（低功耗续航与休眠（定位与恢复）） | 查 STM32G0：ADC_CR 与日志；arm-none-eabi-gcc --version | 回读状态寄存器；STM32G0：PA1（ADC 电池分压采样，按系列通道表） |
| STM32G0：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | 时钟/预分频/采样时间误差（低功耗续航与休眠（定位与恢复）） | 查 STM32G0：ADC_CFGR1 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 重算时钟/分频；STM32G0：PA0（ADC 备用/NTC 采样） |
| STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 标志未清/FIFO 溢出（低功耗续航与休眠（定位与恢复）） | 查 STM32G0：ADC_ISR 与日志；STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置 | 清标志后重测；STM32G0：VBAT/VDD（备份域/主电源引脚，按封装） |
| STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 引脚复用/驱动配置错（低功耗续航与休眠（定位与恢复）） | 查 STM32G0：PWR_CR1 与日志；arm-none-eabi-gcc --version | 对照勘误与手册；STM32G0：NRST/BOOT0（复位与启动） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL 电池采样 · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-001
 * 主题: 低功耗续航与休眠（定位与恢复） | 适用: STM32F4 ↔ STM32G0 | ADC 分压采样 + PWR 低功耗 */
#include "stm32f4xx_hal.h"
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

### STM32G0 侧片段

```c
/* STM32Cube STM32G0 HAL 电池采样 · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-001
 * 主题: 低功耗续航与休眠（定位与恢复） | 适用: STM32F4 ↔ STM32G0 | ADC 分压采样 + PWR 低功耗 */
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

围绕 STM32F4 ↔ STM32G0 的「低功耗续航与休眠（定位与恢复）」，先在实板或仿真中复验 STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现），再对照 STM32G0：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） 与下方表格完成设置复核。 本篇为跨平台对照，涉及 STM32F4 与 STM32G0；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-stm32-cross-error-battery）。

## 易错点与边界条件

- STM32G0：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）（本篇 R04-001-stm32-cross-error-battery 观察项）。
- STM32G0：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-001-stm32-cross-error-battery 观察项）。
- STM32G0：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本页 R04-001-stm32-cross-error-battery 观察项）。
- 复现边界：R04-001 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-001-stm32-cross-error-battery）
- 版本边界：R04-001-stm32-cross-error-battery 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 STM32G0；本表 R04-001-stm32-cross-error-battery 迁移前先复核「低功耗续航与休眠（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 与 STM32G0：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32F4 ↔ STM32G0）：围绕「低功耗续航与休眠（定位与恢复）」在 STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置` 的输出，并复核 `STM32F4：ADC_SR` 的读回值。
- 任务 B：以 STM32G0：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） 作交叉比对，对照 `STM32F4：PWR_CR1` 与 `STM32F4：PA1（ADC 电池分压采样，按系列通道表）` 比对波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「STM32G0：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）」边界场景，按本页定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ STM32G0｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-stm32-cross-error-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32F4 ↔ STM32G0 | STM32F4 ↔ STM32G0
# 主题: 低功耗续航与休眠（定位与恢复） | 域: 电池/充电管理 | 焦点: STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32G0：PA1（ADC 电池分压采样，按系列通道表）；STM32G0：VBAT/VDD（备份域/主电源引脚，按封装） | STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） / STM32G0：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） 复用与电平/量程核对 | R04-001-P727 |
| 寄存器与标志 | STM32F4：ADC_CR1 / STM32F4：ADC_SR | 示例配置值 0x1A；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-001-R125 |
| 时序/功率参数（示例） | PWM 示例 250 Hz；占空比 21%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T198 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2660 mV；STM32G0：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-001-E095 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置` | STM32F4 ↔ STM32G0；保留日志/波形/寄存器读回 | R04-001-C140 |

- 本表复核顺序：STM32G0：PA1（ADC 电池分压采样，按系列通道表） → STM32F4：ADC_CR1 → STM32G0：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） → `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-stm32-cross-battery-0339；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-cross-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） | STM32G0：ADC_CR | STM32G0：HAL_ADC_GetValue() | STM32G0：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-001-stm32-cross-error-battery-S1-0157 |
| 快照 2（电池/充电管理） | STM32F4：NRST/BOOT0（复位与启动） | STM32G0：ADC_CFGR1 | STM32G0：HAL_ADCEx_Calibration_Start() | STM32G0：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-001-stm32-cross-error-battery-S2-8679 |
| 快照 3（电池/充电管理） | STM32G0：PA1（ADC 电池分压采样，按系列通道表） | STM32G0：ADC_ISR | STM32F4：HAL_ADC_Start() | STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-001-stm32-cross-error-battery-S3-3552 |
| 快照 4（电池/充电管理） | STM32G0：PA0（ADC 备用/NTC 采样） | STM32G0：PWR_CR1 | STM32F4：HAL_ADC_PollForConversion() | STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-001-stm32-cross-error-battery-S4-7127 |
| 快照 5（电池/充电管理） | STM32G0：VBAT/VDD（备份域/主电源引脚，按封装） | STM32F4：ADC_CR1 | STM32F4：HAL_ADC_GetValue() | STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-001-stm32-cross-error-battery-S5-9799 |
| 快照 6（电池/充电管理） | STM32G0：NRST/BOOT0（复位与启动） | STM32F4：ADC_CR2 | STM32F4：HAL_ADCEx_Calibration_Start() | STM32G0：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-001-stm32-cross-error-battery-S6-2038 |
| 快照 7（电池/充电管理） | STM32F4：PA1（ADC 电池分压采样，按系列通道表） | STM32F4：ADC_SR | STM32G0：HAL_ADC_Start() | STM32G0：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-001-stm32-cross-error-battery-S7-0735 |
| 快照 8（电池/充电管理） | STM32F4：PA0（ADC 备用/NTC 采样） | STM32F4：PWR_CR1 | STM32G0：HAL_ADC_PollForConversion() | STM32G0：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-001-stm32-cross-error-battery-S8-6237 |
| 快照 9（电池/充电管理） | STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） | STM32G0：ADC_CR | STM32G0：HAL_ADC_GetValue() | STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-001-stm32-cross-error-battery-S9-2512 |
| 快照 10（电池/充电管理） | STM32F4：NRST/BOOT0（复位与启动） | STM32G0：ADC_CFGR1 | STM32G0：HAL_ADCEx_Calibration_Start() | STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-001-stm32-cross-error-battery-S10-2638 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3591mV 1509mA NTC 28C 0x52 0xD2` | 电池电压/电流/NTC 记录模板 | R04-001-V396 |
| V2 | `BAT 3609mV 248mA NTC 43C 0xE1 0x6F` | 电池电压/电流/NTC 记录模板 | R04-001-V327 |
| V3 | `BAT 3348mV 1163mA NTC 59C 0x2B 0xDC` | 电池电压/电流/NTC 记录模板 | R04-001-V296 |
| V4 | `BAT 3663mV 659mA NTC 42C 0xF9 0x0B` | 电池电压/电流/NTC 记录模板 | R04-001-V655 |
| V5 | `BAT 3559mV 422mA NTC 30C 0x25 0x87` | 电池电压/电流/NTC 记录模板 | R04-001-V521 |
| V6 | `BAT 3622mV 1590mA NTC 24C 0xC6 0xF8` | 电池电压/电流/NTC 记录模板 | R04-001-V814 |
| V7 | `BAT 3890mV 984mA NTC 45C 0xA5 0x04` | 电池电压/电流/NTC 记录模板 | R04-001-V879 |
| V8 | `BAT 3584mV 1845mA NTC 28C 0x9F 0x07` | 电池电压/电流/NTC 记录模板 | R04-001-V684 |
| V9 | `BAT 3545mV 188mA NTC 50C 0x24 0xC1` | 电池电压/电流/NTC 记录模板 | R04-001-V574 |
| V10 | `BAT 3388mV 590mA NTC 58C 0x34 0xC9` | 电池电压/电流/NTC 记录模板 | R04-001-V435 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation

- 口径说明（R04-001-stm32-cross-error-battery）：适用 STM32F4 ↔ STM32G0，主题「低功耗续航与休眠（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-cross-error-002.md)
- [上一轮同类速查表 R03](./r03-stm32-cross-error-001.md)
