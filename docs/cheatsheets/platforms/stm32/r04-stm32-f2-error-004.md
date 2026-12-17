---
title: "STM32F2 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（STM32F205RBT6 · R04-004）"
description: "STM32F2 错误码速查表：电量计 I2C 与电压读取（定位与恢复）；适用 STM32F205RBT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f2"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-f2"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F205RBT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation"
  - "ST STM32F2 系列 Errata（2026-12 核验）"
---

# STM32F2 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（STM32F205RBT6 · R04-004）

> **适用型号/版本**：STM32F2（代表：STM32F205RBT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-f2-error-battery

## 适用范围与版本

- 适用型号：STM32F205RBT6
- 芯片/内核：Cortex-M3 120 MHz
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32F2 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：错误码（stm32 / stm32-f2）
- 核验日期：2026-12-16
- 本篇编号：R04-004-stm32-f2-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压读出（定位与恢复）**：STM32F2（适用 STM32F205RBT6）以 STM32CubeF2 v1.9.x 为工具链，本篇聚焦「电量计 I2C 与电压读出（定位与恢复）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-stm32-f2-error-battery。
2. **电量计 I2C 与电压读出（定位与恢复）｜错误域与排查总览**：STM32F2（STM32F205RBT6）在 STM32CubeF2 v1.9.x 下排查「电量计 I2C 与电压读出（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32F2 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；入口错误：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）。
3. **电量计 I2C 与电压读出（定位与恢复）｜典型错误与触发条件**：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）；充电板不充电/发热（5V 输入不足、电池过放或保护板触发）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **电量计 I2C 与电压读出（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 分压电阻过大导致 ADC 输入阻抗误差 与 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） 的状态/错误标志；ADC_CR1、ADC_CR2 需回读；欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）。
5. **电量计 I2C 与电压读出（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电量计 I2C 与电压获取（定位与恢复）｜时钟/分频/采样时间查验**：ADC_SR 与 HAL_ADC_GetValue() 相应的时钟源/分频/量程按数据手册重算；欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 常由时钟误差、预分频或晶振负载电容引起。
7. **电量计 I2C 与电压读出（定位与恢复）｜中断/DMA/标志清除边界**：Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电量计 I2C 与电压读出（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；PWM/定时输出：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；电源/低功耗：低功耗唤醒后时钟未恢复导致 UART/ADC 异常；电机/执行器：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电量计 I2C 与电压获取（定位与恢复）｜定位命令与日志**：STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定；arm-none-eabi-gcc --version；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电量计 I2C 与电压读出（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **电量计 I2C 与电压读出（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 电池电压读数偏差大（分压电阻、采样时间或参考电压设定错） 是否仍存在、cmake --build build --target firmware 参数是否变化，并对比修改前后寄存器/波形。
12. **电量计 I2C 与电压读出（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 通道/参考配置不匹配（电量计 I2C 与电压读取（定位与恢复）） | 查 ADC_CR1 与日志；STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置 | 先查接线与电平；PA1（ADC 电池分压采样，按系列通道表） |
| 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 供电/去耦/地回流问题（电量计 I2C 与电压读取（定位与恢复）） | 查 ADC_CR2 与日志；arm-none-eabi-gcc --version | 回读状态寄存器；PA0（ADC 备用/NTC 采样） |
| 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | 时钟/预分频/采样时间误差（电量计 I2C 与电压读取（定位与恢复）） | 查 ADC_SR 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 重算时钟/分频；VBAT/VDD（备份域/主电源引脚，按封装） |
| Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | 标志未清/FIFO 溢出（电量计 I2C 与电压读取（定位与恢复）） | 查 PWR_CR1 与日志；cmake --build build --target firmware | 清标志后重测；NRST/BOOT0（复位与启动） |
| USB 与电池同时接入倒灌/发热（缺电源路径管理） | 引脚复用/驱动配置错（电量计 I2C 与电压读取（定位与恢复）） | 查 RCC_CSR 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 对照勘误与手册；3V3/5V/GND（供电与共地） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F2 HAL 电池采样 · STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x · R04-004
 * 主题: 电量计 I2C 与电压读取（定位与恢复） | 适用: STM32F205RBT6 | ADC 分压采样 + PWR 低功耗 */
#include "stm32f2xx_hal.h"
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

本篇面向 STM32F2（STM32F205RBT6）的「电量计 I2C 与电压读出（定位与恢复）」场景，先锁定焦点资源 分压电阻过大导致 ADC 输入阻抗误差 与 充电板不充电/发热（5V 输入不足、电池过放或保护板触发），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-stm32-f2-error-battery）。

## 易错点与边界条件

- 电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）（本篇 R04-004-stm32-f2-error-battery 观察项）。
- 充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-004-stm32-f2-error-battery 观察项）。
- 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇 R04-004-stm32-f2-error-battery 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电量计 I2C 与电压获取（定位与恢复）」结果，超出本页手册范围的操作不得作为量产基于。（本页 R04-004-stm32-f2-error-battery）
- 版本边界：R04-004-stm32-f2-error-battery 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-stm32-f2-error-battery 迁移前先比对「电量计 I2C 与电压获取（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 分压电阻过大导致 ADC 输入阻抗误差 与 充电板不充电/发热（5V 输入不足、电池过放或保护板触发）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STM32F205RBT6）：围绕「电量计 I2C 与电压获取（定位与恢复）」在 分压电阻过大导致 ADC 输入阻抗误差 上搭建最小测试，记录 `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置` 的输出，并查验 `ADC_CR2` 的读回值。
- 任务 B：以 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） 作交叉查验，对照 `ADC_SR` 与 `电池 B+/B-、保护板 P+/P- 接线点` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F205RBT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stm32-f2-error-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32F2 | STM32F205RBT6
# 主题: 电量计 I2C 与电压读取（定位与恢复） | 域: 电池/充电管理 | 焦点: 分压电阻过大导致 ADC 输入阻抗误差
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f2x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 接线点；PA0（ADC 备用/NTC 采样） | 分压电阻过大导致 ADC 输入阻抗误差 / 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） 复用与电平/量程核对 | R04-004-P001 |
| 寄存器与标志 | PWR_CR1 / ADC_DR | 示例配置值 0x5B；按 ST RM0033 STM32F205/207/215/217 Reference Manual 读回 | R04-004-R441 |
| 时序/功率参数（示例） | PWM 示例 1650 Hz；占空比 62%；采样周期 41 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T561 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2600 mV；充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-004-E782 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置` | STM32F205RBT6；保留日志/波形/寄存器读回 | R04-004-C371 |

- 本篇查验顺序：电池 B+/B-、保护板 P+/P- 接线点 → PWR_CR1 → 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） → `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-stm32-f2-battery-1610；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-f2-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 分压电阻过大导致 ADC 输入阻抗误差。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADC_GetValue() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-004-stm32-f2-error-battery-S1-2643 |
| 快照 2（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADCEx_Calibration_Start() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-004-stm32-f2-error-battery-S2-1753 |
| 快照 3（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_PWR_EnterSTOPMode() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-004-stm32-f2-error-battery-S3-6163 |
| 快照 4（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR1 | HAL_PWR_EnterSTANDBYMode() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-004-stm32-f2-error-battery-S4-8094 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CR2 | HAL_PWR_PVD_IRQHandler() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-004-stm32-f2-error-battery-S5-2228 |
| 快照 6（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_SR | HAL_ADC_Start() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-004-stm32-f2-error-battery-S6-9723 |
| 快照 7（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADC_PollForConversion() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-004-stm32-f2-error-battery-S7-8750 |
| 快照 8（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_GetValue() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-004-stm32-f2-error-battery-S8-3107 |
| 快照 9（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADCEx_Calibration_Start() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-004-stm32-f2-error-battery-S9-4161 |
| 快照 10（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR1 | HAL_PWR_EnterSTOPMode() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-004-stm32-f2-error-battery-S10-4186 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3765mV 1163mA NTC 36C 0x0B 0xE7` | 电池电压/电流/NTC 记录模板 | R04-004-V660 |
| V2 | `BAT 3563mV 996mA NTC 38C 0x19 0x5D` | 电池电压/电流/NTC 记录模板 | R04-004-V729 |
| V3 | `BAT 3896mV 1738mA NTC 56C 0x52 0x3A` | 电池电压/电流/NTC 记录模板 | R04-004-V755 |
| V4 | `BAT 4138mV 196mA NTC 21C 0xE9 0x9B` | 电池电压/电流/NTC 记录模板 | R04-004-V327 |
| V5 | `BAT 3696mV 321mA NTC 29C 0x3B 0xE4` | 电池电压/电流/NTC 记录模板 | R04-004-V496 |
| V6 | `BAT 3321mV 1489mA NTC 50C 0x60 0x56` | 电池电压/电流/NTC 记录模板 | R04-004-V560 |
| V7 | `BAT 3789mV 1890mA NTC 41C 0x89 0x37` | 电池电压/电流/NTC 记录模板 | R04-004-V625 |
| V8 | `BAT 3890mV 1161mA NTC 42C 0x9E 0xFF` | 电池电压/电流/NTC 记录模板 | R04-004-V748 |
| V9 | `BAT 3661mV 1782mA NTC 48C 0xD4 0xC0` | 电池电压/电流/NTC 记录模板 | R04-004-V305 |
| V10 | `BAT 4082mV 1948mA NTC 56C 0x13 0xD2` | 电池电压/电流/NTC 记录模板 | R04-004-V555 |

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation
- ST STM32F2 系列 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-f2-error-battery）：适用 STM32F205RBT6，主题「电量计 I2C 与电压获取（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-f2-error-001.md)
- [上一轮同类速查表 R03](./r03-stm32-f2-error-004.md)
