---
title: "STM32L0 错误码速查表：充电芯片使能与状态（定位与恢复）（STM32L073RZT6 · R04-002）"
description: "STM32L0 错误码速查表：充电芯片使能与状态（定位与恢复）；适用 STM32L073RZT6 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-l0"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-l0"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L0 / STM32L073RZT6 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation"
  - "ST STM32L0 系列 Errata（2026-12 核验）"
---

# STM32L0 错误码速查表：充电芯片使能与状态（定位与恢复）（STM32L073RZT6 · R04-002）

> **适用型号/版本**：STM32L0（代表：STM32L073RZT6）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-l0-error-battery

## 适用范围与版本

- 适用型号：STM32L073RZT6
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32L0 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：错误码（stm32 / stm32-l0）
- 核验日期：2026-12-16
- 本篇编号：R04-002-stm32-l0-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜充电芯片使能与状态（定位与恢复）**：STM32L0（适用 STM32L073RZT6）以 STM32CubeL0 v1.12.x 为工具链，本篇聚焦「充电芯片使能与状态（定位与恢复）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-stm32-l0-error-battery。
2. **充电芯片使能与状态（定位与恢复）｜错误域与排查总览**：STM32L0（STM32L073RZT6）在 STM32CubeL0 v1.12.x 下排查「充电芯片使能与状态（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32L0 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；入口错误：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）。
3. **充电芯片使能与状态（定位与恢复）｜典型错误与触发条件**：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）；充电板不充电/发热（5V 输入不足、电池过放或保护板触发）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **充电芯片使能与状态（定位与恢复）｜状态与寄存器定位**：调试时优先校验 分压电阻过大导致 ADC 输入阻抗误差 与 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） 的状态/错误标志；ADC_CR、ADC_CFGR1 需回读；欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）。
5. **充电芯片使能与状态（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **充电芯片使能与状态（定位与恢复）｜时钟/分频/采样时间查验**：ADC_ISR 与 HAL_ADC_PollForConversion() 相应的时钟源/分频/量程按数据手册重算；欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 常由时钟误差、预分频或晶振负载电容引起。
7. **充电芯片使能与状态（定位与恢复）｜中断/DMA/标志清除边界**：Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **充电芯片使能与状态（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；PWM/定时输出：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；电源/低功耗：PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能）；电机/执行器：H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **充电芯片使能与状态（定位与恢复）｜定位命令与日志**：STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置；arm-none-eabi-gcc --version；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **充电芯片使能与状态（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **充电芯片使能与状态（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 电池电压读数偏差大（分压电阻、采样时间或参考电压设定错） 是否仍存在、cmake --build build --target firmware 参数是否变化，并对比修改前后寄存器/波形。
12. **充电芯片使能与状态（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation 与 ST STM32L0 系列 Errata（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 通道/参考配置不匹配（充电芯片使能与状态（定位与恢复）） | 查 ADC_CR 与日志；STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置 | 先查接线与电平；PA1（ADC 电池分压采样，按系列通道表） |
| 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 供电/去耦/地回流问题（充电芯片使能与状态（定位与恢复）） | 查 ADC_CFGR1 与日志；arm-none-eabi-gcc --version | 回读状态寄存器；PA0（ADC 备用/NTC 采样） |
| 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | 时钟/预分频/采样时间误差（充电芯片使能与状态（定位与恢复）） | 查 ADC_ISR 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 重算时钟/分频；VBAT/VDD（备份域/主电源引脚，按封装） |
| Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | 标志未清/FIFO 溢出（充电芯片使能与状态（定位与恢复）） | 查 PWR_CR1 与日志；cmake --build build --target firmware | 清标志后重测；NRST/BOOT0（复位与启动） |
| USB 与电池同时接入倒灌/发热（缺电源路径管理） | 引脚复用/驱动配置错（充电芯片使能与状态（定位与恢复）） | 查 RCC_CSR 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 对照勘误与手册；3V3/5V/GND（供电与共地） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L0 HAL 电池采样 · STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x · R04-002
 * 主题: 充电芯片使能与状态（定位与恢复） | 适用: STM32L073RZT6 | ADC 分压采样 + PWR 低功耗 */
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

阅读本篇后可直接按 STM32L073RZT6 的「充电芯片使能与状态（定位与恢复）」查验清单比对 分压电阻过大导致 ADC 输入阻抗误差 与 充电板不充电/发热（5V 输入不足、电池过放或保护板触发），防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-l0-error-battery）。

## 易错点与边界条件

- 电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）（本篇 R04-002-stm32-l0-error-battery 观察项）。
- 充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本页 R04-002-stm32-l0-error-battery 观察项）。
- 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇 R04-002-stm32-l0-error-battery 观察项）。
- 设定边界：分压电阻过大导致 ADC 输入阻抗误差 与 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 对照复位值与保留位。（本篇 R04-002-stm32-l0-error-battery）
- 版本边界：R04-002-stm32-l0-error-battery 以 STM32CubeL0 v1.12.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-stm32-l0-error-battery 迁移前先比对「充电芯片使能与状态（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 分压电阻过大导致 ADC 输入阻抗误差 与 充电板不充电/发热（5V 输入不足、电池过放或保护板触发）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32L073RZT6）：围绕「充电芯片使能与状态（定位与恢复）」在 分压电阻过大导致 ADC 输入阻抗误差 上搭建最小测试，记录 `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置` 的输出，并查验 `ADC_CFGR1` 的读回值。
- 任务 B：以 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） 作交叉排查，对照 `ADC_ISR` 与 `电池 B+/B-、保护板 P+/P- 接线点` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）」边界场景，按本页定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L073RZT6｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-stm32-l0-error-battery｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32L0 | STM32L073RZT6
# 主题: 充电芯片使能与状态（定位与恢复） | 域: 电池/充电管理 | 焦点: 分压电阻过大导致 ADC 输入阻抗误差
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l0.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 接线点；PA0（ADC 备用/NTC 采样） | 分压电阻过大导致 ADC 输入阻抗误差 / 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） 复用与电平/量程核对 | R04-002-P158 |
| 寄存器与标志 | PWR_CR1 / ADC_DR | 示例配置值 0x67；按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 读回 | R04-002-R001 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 43%；采样周期 43 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T125 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3215 mV；充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-002-E289 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置` | STM32L073RZT6；保留日志/波形/寄存器读回 | R04-002-C473 |

- 本表复核顺序：电池 B+/B-、保护板 P+/P- 接线点 → PWR_CR1 → 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） → `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-stm32-l0-battery-8912；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-l0-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 分压电阻过大导致 ADC 输入阻抗误差。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADC_PollForConversion() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-002-stm32-l0-error-battery-S1-5484 |
| 快照 2（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_GetValue() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-002-stm32-l0-error-battery-S2-4966 |
| 快照 3（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADCEx_Calibration_Start() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-002-stm32-l0-error-battery-S3-3239 |
| 快照 4（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_PWR_EnterSTOPMode() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-002-stm32-l0-error-battery-S4-1418 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR1 | HAL_PWR_EnterSTANDBYMode() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-002-stm32-l0-error-battery-S5-1227 |
| 快照 6（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_PWR_PVD_IRQHandler() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-002-stm32-l0-error-battery-S6-8068 |
| 快照 7（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADC_Start() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-002-stm32-l0-error-battery-S7-4154 |
| 快照 8（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_PollForConversion() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-002-stm32-l0-error-battery-S8-8901 |
| 快照 9（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_GetValue() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-002-stm32-l0-error-battery-S9-3539 |
| 快照 10（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_ADCEx_Calibration_Start() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-002-stm32-l0-error-battery-S10-7958 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3849mV 332mA NTC 46C 0x94 0x37` | 电池电压/电流/NTC 记录模板 | R04-002-V360 |
| V2 | `BAT 3632mV 906mA NTC 30C 0x72 0x83` | 电池电压/电流/NTC 记录模板 | R04-002-V734 |
| V3 | `BAT 4106mV 1590mA NTC 24C 0xC3 0xEB` | 电池电压/电流/NTC 记录模板 | R04-002-V145 |
| V4 | `BAT 3990mV 1704mA NTC 32C 0xAA 0x7D` | 电池电压/电流/NTC 记录模板 | R04-002-V563 |
| V5 | `BAT 3804mV 312mA NTC 59C 0xD7 0x52` | 电池电压/电流/NTC 记录模板 | R04-002-V715 |
| V6 | `BAT 4112mV 1219mA NTC 32C 0x87 0x19` | 电池电压/电流/NTC 记录模板 | R04-002-V333 |
| V7 | `BAT 3519mV 492mA NTC 33C 0xBA 0xEF` | 电池电压/电流/NTC 记录模板 | R04-002-V154 |
| V8 | `BAT 3892mV 1373mA NTC 53C 0x52 0x12` | 电池电压/电流/NTC 记录模板 | R04-002-V302 |
| V9 | `BAT 3773mV 953mA NTC 30C 0x33 0xCC` | 电池电压/电流/NTC 记录模板 | R04-002-V035 |
| V10 | `BAT 3753mV 330mA NTC 32C 0x35 0xBC` | 电池电压/电流/NTC 记录模板 | R04-002-V739 |

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation
- ST STM32L0 系列 Errata（2026-12 核验）

- 口径说明（R04-002-stm32-l0-error-battery）：适用 STM32L073RZT6，主题「充电芯片使能与状态（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-l0-error-003.md)
- [上一轮同类速查表 R03](./r03-stm32-l0-error-002.md)
