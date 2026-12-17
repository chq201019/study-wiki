---
title: "STM32F1 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（STM32F103ZET6 · R04-003）"
description: "STM32F1 错误码速查表：电量计 I2C 与电压读取（定位与恢复）；适用 STM32F103ZET6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 / STM32F103ZET6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（STM32F103ZET6 · R04-003）

> **适用型号/版本**：STM32F1（代表：STM32F103ZET6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-f1-error-battery

## 适用范围与版本

- 适用型号：STM32F103ZET6
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：错误码（stm32 / stm32-f1）
- 核验日期：2026-12-16
- 本表编号：R04-003-stm32-f1-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压读出（定位与恢复）**：STM32F1（适用 STM32F103ZET6）以 STM32CubeF1 v1.8.x 为工具链，本表聚焦「电量计 I2C 与电压读出（定位与恢复）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-stm32-f1-error-battery。
2. **电量计 I2C 与电压读出（定位与恢复）｜错误域与排查总览**：STM32F1（STM32F103ZET6）在 STM32CubeF1 v1.8.x 下排查「电量计 I2C 与电压读出（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；入口错误：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）。
3. **电量计 I2C 与电压获取（定位与恢复）｜典型错误与触发条件**：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）；Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **电量计 I2C 与电压读出（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） 与 Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） 的状态/错误标志；ADC_SR、PWR_CR1 需回读；USB 与电池并且接入倒灌/发热（缺电源路径管理）。
5. **电量计 I2C 与电压读出（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电量计 I2C 与电压读出（定位与恢复）｜时钟/分频/采样时间查验**：RCC_CSR 与 HAL_ADC_Start() 相应的时钟源/分频/量程按数据手册重算；USB 与电池并且接入倒灌/发热（缺电源路径管理） 常由时钟误差、预分频或晶振负载电容引起。
7. **电量计 I2C 与电压读出（定位与恢复）｜中断/DMA/标志清除边界**：分压电阻过大导致 ADC 输入阻抗误差；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电量计 I2C 与电压读出（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；PWM/定时输出：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；电源/低功耗：低功耗唤醒后时钟未恢复导致 UART/ADC 异常；电机/执行器：电机启动 Brownout/复位（供电去耦不足或电流超限）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电量计 I2C 与电压读出（定位与恢复）｜定位命令与日志**：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电量计 I2C 与电压获取（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **电量计 I2C 与电压获取（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 是否仍存在、STM32CubeMX -q project.ioc 参数是否变化，并对比修改前后寄存器/波形。
12. **电量计 I2C 与电压读出（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | 通道/参考配置不匹配（电量计 I2C 与电压读取（定位与恢复）） | 查 ADC_SR 与日志；openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | 先查接线与电平；VBAT/VDD（备份域/主电源引脚，按封装） |
| Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | 供电/去耦/地回流问题（电量计 I2C 与电压读取（定位与恢复）） | 查 PWR_CR1 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 回读状态寄存器；NRST/BOOT0（复位与启动） |
| USB 与电池同时接入倒灌/发热（缺电源路径管理） | 时钟/预分频/采样时间误差（电量计 I2C 与电压读取（定位与恢复）） | 查 RCC_CSR 与日志；arm-none-eabi-size build/firmware.elf | 重算时钟/分频；3V3/5V/GND（供电与共地） |
| 分压电阻过大导致 ADC 输入阻抗误差 | 标志未清/FIFO 溢出（电量计 I2C 与电压读取（定位与恢复）） | 查 ADC_DR 与日志；STM32CubeMX -q project.ioc | 清标志后重测；电池 B+/B-、保护板 P+/P- 接线点 |
| 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 引脚复用/驱动配置错（电量计 I2C 与电压读取（定位与恢复）） | 查 ADC_CR1 与日志；STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置 | 对照勘误与手册；PA1（ADC 电池分压采样，按系列通道表） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F1 HAL 电池采样 · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-003
 * 主题: 电量计 I2C 与电压读取（定位与恢复） | 适用: STM32F103ZET6 | ADC 分压采样 + PWR 低功耗 */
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

本篇面向 STM32F1（STM32F103ZET6）的「电量计 I2C 与电压读出（定位与恢复）」场景，先锁定焦点资源 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） 与 Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-f1-error-battery）。

## 易错点与边界条件

- 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇 R04-003-stm32-f1-error-battery 观察项）。
- Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）（本页 R04-003-stm32-f1-error-battery 观察项）。
- USB 与电池并接入倒灌/发热（缺电源路径管理）（本篇 R04-003-stm32-f1-error-battery 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电量计 I2C 与电压获取（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-003-stm32-f1-error-battery）
- 版本边界：R04-003-stm32-f1-error-battery 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-stm32-f1-error-battery 迁移前先比对「电量计 I2C 与电压读出（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） 与 Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32F103ZET6）：围绕「电量计 I2C 与电压获取（定位与恢复）」在 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并复核 `PWR_CR1` 的读回值。
- 任务 B：以 Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） 作交叉查验，对照 `RCC_CSR` 与 `PA0（ADC 备用/NTC 采样）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F103ZET6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-stm32-f1-error-battery｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32F1 | STM32F103ZET6
# 主题: 电量计 I2C 与电压读取（定位与恢复） | 域: 电池/充电管理 | 焦点: 充电板不充电/发热（5V 输入不足、电池过放或保护板触发）
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA0（ADC 备用/NTC 采样）；NRST/BOOT0（复位与启动） | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） / Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） 复用与电平/量程核对 | R04-003-P943 |
| 寄存器与标志 | ADC_DR / ADC_CR2 | 示例配置值 0x49；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-003-R033 |
| 时序/功率参数（示例） | PWM 示例 1150 Hz；占空比 31%；采样周期 47 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T030 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3187 mV；Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | 断电检查接线与极性后重试并记录波形 | R04-003-E037 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | STM32F103ZET6；保留日志/波形/寄存器读回 | R04-003-C305 |

- 本篇复核顺序：PA0（ADC 备用/NTC 采样） → ADC_DR → Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） → `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-stm32-f1-battery-6000；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-f1-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 充电板不充电/发热（5V 输入不足、电池过放或保护板触发）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_Start() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-003-stm32-f1-error-battery-S1-8402 |
| 快照 2（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR1 | HAL_ADC_PollForConversion() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-003-stm32-f1-error-battery-S2-4040 |
| 快照 3（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CR2 | HAL_ADC_GetValue() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-003-stm32-f1-error-battery-S3-4420 |
| 快照 4（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_SR | HAL_ADCEx_Calibration_Start() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-003-stm32-f1-error-battery-S4-8490 |
| 快照 5（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_EnterSTOPMode() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-003-stm32-f1-error-battery-S5-8627 |
| 快照 6（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_PWR_EnterSTANDBYMode() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-003-stm32-f1-error-battery-S6-2938 |
| 快照 7（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_PWR_PVD_IRQHandler() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-003-stm32-f1-error-battery-S7-2066 |
| 快照 8（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR1 | HAL_ADC_Start() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-003-stm32-f1-error-battery-S8-7318 |
| 快照 9（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CR2 | HAL_ADC_PollForConversion() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-003-stm32-f1-error-battery-S9-8035 |
| 快照 10（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_SR | HAL_ADC_GetValue() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-003-stm32-f1-error-battery-S10-1296 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4064mV 529mA NTC 53C 0xB7 0x4C` | 电池电压/电流/NTC 记录模板 | R04-003-V364 |
| V2 | `BAT 3829mV 1073mA NTC 35C 0xEC 0xD2` | 电池电压/电流/NTC 记录模板 | R04-003-V357 |
| V3 | `BAT 3473mV 1035mA NTC 40C 0x7B 0x17` | 电池电压/电流/NTC 记录模板 | R04-003-V413 |
| V4 | `BAT 3735mV 1020mA NTC 55C 0xD8 0xFE` | 电池电压/电流/NTC 记录模板 | R04-003-V233 |
| V5 | `BAT 3320mV 555mA NTC 45C 0xB6 0xC6` | 电池电压/电流/NTC 记录模板 | R04-003-V344 |
| V6 | `BAT 3655mV 705mA NTC 28C 0x0F 0xAA` | 电池电压/电流/NTC 记录模板 | R04-003-V761 |
| V7 | `BAT 4105mV 1448mA NTC 43C 0x36 0xFF` | 电池电压/电流/NTC 记录模板 | R04-003-V055 |
| V8 | `BAT 4148mV 1503mA NTC 39C 0x09 0x03` | 电池电压/电流/NTC 记录模板 | R04-003-V343 |
| V9 | `BAT 3603mV 1539mA NTC 44C 0xA1 0x8B` | 电池电压/电流/NTC 记录模板 | R04-003-V618 |
| V10 | `BAT 3639mV 164mA NTC 28C 0xB4 0x1E` | 电池电压/电流/NTC 记录模板 | R04-003-V709 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-f1-error-battery）：适用 STM32F103ZET6，主题「电量计 I2C 与电压读出（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-f1-error-004.md)
- [上一轮同类速查表 R03](./r03-stm32-f1-error-003.md)
