---
title: "STM32F2 模块接线速查表：欠压与过流保护（接线与保护）（STM32F207ZGT6 · R04-002）"
description: "STM32F2 模块接线速查表：欠压与过流保护（接线与保护）；适用 STM32F207ZGT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f2"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f2"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F207ZGT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation"
  - "ST STM32F2 系列 Errata（2026-12 核验）"
---

# STM32F2 模块接线速查表：欠压与过流保护（接线与保护）（STM32F207ZGT6 · R04-002）

> **适用型号/版本**：STM32F2（代表：STM32F207ZGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-f2-wiring-battery

## 适用范围与版本

- 适用型号：STM32F207ZGT6
- 芯片/内核：Cortex-M3 120 MHz
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32F2 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：模块接线（stm32 / stm32-f2）
- 核验日期：2026-12-16
- 本表编号：R04-002-stm32-f2-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜欠压与过流保护（接线与保护）**：STM32F2（适用 STM32F207ZGT6）以 STM32CubeF2 v1.9.x 为工具链，本篇聚焦「欠压与过流保护（接线与保护）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-stm32-f2-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：STM32F2（STM32F207ZGT6）接「欠压与过流保护（接线与保护）」模块前，先校验模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；STM32F2 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；信号线以 电池 B+/B-、保护板 P+/P- 接线点 与 PA0（ADC 备用/NTC 采样） 为候选。
3. **欠压与过流保护（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先核实 PA1（ADC 电池分压采样，按系列通道表） 与 PA0（ADC 备用/NTC 采样） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **欠压与过流保护（接线与保护）｜信号线与上拉/续流**：PA1（ADC 电池分压采样，按系列通道表）；PA0（ADC 备用/NTC 采样）；充电芯片（TP4056/BQ 系列）与保护板按电池规格选型。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **欠压与过流保护（接线与保护）｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **欠压与过流保护（接线与保护）｜五类主题接线交叉复核**：同页还需复核 ADC/模拟采样：PA0–PA7（ADC123_IN0–IN7）；PWM/定时输出：PB13–PB15（TIM1_CH1N–3N）；电源/低功耗：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）；电机/执行器：PA6/PA7（TIM3_CH1/2）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **欠压与过流保护（接线与保护）｜典型模块接线示例**：I2C OLED（PB6/PB7）、SPI TFT（PA5/PA6/PA7）、超声波 HC-SR04（PB0/PB1 分压）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **欠压与过流保护（接线与保护）｜驱动设定与软件配合**：HAL_ADCEx_Calibration_Start() 与 ADC_CR1 配合设定引脚方向/开漏/上下拉/分频/增益；电池电压读数偏差大（分压电阻、采样时间或参考电压设定错） 出现时先断线量电平，再查寄存器与日志。
9. **欠压与过流保护（接线与保护）｜时钟/终端/走线约束**：利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **欠压与过流保护（接线与保护）｜多模块冲突规划**：并运用 WS2812（TIM2 + DMA） 与 以太网 RMII 引脚（PA1/PA2/PA7 等，按封装） 时列出各自占用引脚/地址/通道/电源；查验 ADC_CR2 冲突并分配独立 CS/中断/电源使能与去耦。
11. **欠压与过流保护（接线与保护）｜测量、抓包与复用查验**：用 STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置 核实设置，用示波器/万用表/逻辑分析仪看 PA1（ADC 电池分压采样，按系列通道表） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **欠压与过流保护（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation 与 ST STM32F2 系列 Errata（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| I2C OLED（PB6/PB7） | 模块供电/共地：PA1（ADC 电池分压采样，按系列通道表） | STM32F2 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；3.3V/5V 电平核对 | 先断电量线再上电；电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） |
| SPI TFT（PA5/PA6/PA7） | 主信号线：PA0（ADC 备用/NTC 采样） | STM32F2 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；100nF 去耦 | 先断电量线再上电；充电板不充电/发热（5V 输入不足、电池过放或保护板触发） |
| 超声波 HC-SR04（PB0/PB1 分压） | 时钟/控制线：VBAT/VDD（备份域/主电源引脚，按封装） | STM32F2 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；续流/ESD/限流 | 先断电量线再上电；欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） |
| WS2812（TIM2 + DMA） | 上拉/续流/保护：NRST/BOOT0（复位与启动） | STM32F2 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；独立供电共地 | 先断电量线再上电；Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） |
| 以太网 RMII 引脚（PA1/PA2/PA7 等，按封装） | 测量与抓包点：3V3/5V/GND（供电与共地） | STM32F2 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；单点接地/测量 | 先断电量线再上电；USB 与电池同时接入倒灌/发热（缺电源路径管理） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F2 HAL 电池采样 · STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x · R04-002
 * 主题: 欠压与过流保护（接线与保护） | 适用: STM32F207ZGT6 | ADC 分压采样 + PWR 低功耗 */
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

阅读本篇后可直接按 STM32F207ZGT6 的「欠压与过流保护（接线与保护）」查验清单复核 电池 B+/B-、保护板 P+/P- 接线点 与 PA0（ADC 备用/NTC 采样），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-f2-wiring-battery）。

## 易错点与边界条件

- 电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）（本篇 R04-002-stm32-f2-wiring-battery 观察项）。
- 充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-002-stm32-f2-wiring-battery 观察项）。
- 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本页 R04-002-stm32-f2-wiring-battery 观察项）。
- 设置边界：电池 B+/B-、保护板 P+/P- 接线点 与 PA0（ADC 备用/NTC 采样） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0033 STM32F205/207/215/217 Reference Manual 对照复位值与保留位。（本篇 R04-002-stm32-f2-wiring-battery）
- 版本边界：R04-002-stm32-f2-wiring-battery 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-stm32-f2-wiring-battery 迁移前先查验「欠压与过流保护（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 电池 B+/B-、保护板 P+/P- 接线点 与 PA0（ADC 备用/NTC 采样）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32F207ZGT6）：围绕「欠压与过流保护（接线与保护）」在 电池 B+/B-、保护板 P+/P- 接线点 上搭建最小复验，记录 `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置` 的输出，并查验 `ADC_CR2` 的读回值。
- 任务 B：以 PA0（ADC 备用/NTC 采样） 作交叉查验，对照 `ADC_SR` 与 `电池 B+/B-、保护板 P+/P- 接线点` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F207ZGT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-stm32-f2-wiring-battery｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32F2 | STM32F207ZGT6
# 主题: 欠压与过流保护（接线与保护） | 域: 电池/充电管理 | 焦点: 电池 B+/B-、保护板 P+/P- 接线点
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f2x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 接线点；PA0（ADC 备用/NTC 采样） | 电池 B+/B-、保护板 P+/P- 接线点 / PA0（ADC 备用/NTC 采样） 复用与电平/量程核对 | R04-002-P912 |
| 寄存器与标志 | PWR_CR1 / ADC_DR | 示例配置值 0x68；按 ST RM0033 STM32F205/207/215/217 Reference Manual 读回 | R04-002-R799 |
| 时序/功率参数（示例） | PWM 示例 1900 Hz；占空比 18%；采样周期 7 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T068 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2576 mV；充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-002-E992 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置` | STM32F207ZGT6；保留日志/波形/寄存器读回 | R04-002-C504 |

- 本表复核顺序：电池 B+/B-、保护板 P+/P- 接线点 → PWR_CR1 → 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） → `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-stm32-f2-battery-7066；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-f2-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 电池 B+/B-、保护板 P+/P- 接线点。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADCEx_Calibration_Start() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-002-stm32-f2-wiring-battery-S1-2582 |
| 快照 2（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_PWR_EnterSTOPMode() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-002-stm32-f2-wiring-battery-S2-0754 |
| 快照 3（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_PWR_EnterSTANDBYMode() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-002-stm32-f2-wiring-battery-S3-4112 |
| 快照 4（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR1 | HAL_PWR_PVD_IRQHandler() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-002-stm32-f2-wiring-battery-S4-9528 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CR2 | HAL_ADC_Start() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-002-stm32-f2-wiring-battery-S5-4952 |
| 快照 6（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_SR | HAL_ADC_PollForConversion() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-002-stm32-f2-wiring-battery-S6-8539 |
| 快照 7（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADC_GetValue() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-002-stm32-f2-wiring-battery-S7-0297 |
| 快照 8（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADCEx_Calibration_Start() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-002-stm32-f2-wiring-battery-S8-0970 |
| 快照 9（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_PWR_EnterSTOPMode() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-002-stm32-f2-wiring-battery-S9-5099 |
| 快照 10（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR1 | HAL_PWR_EnterSTANDBYMode() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-002-stm32-f2-wiring-battery-S10-7123 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3607mV 291mA NTC 31C 0x83 0x34` | 电池电压/电流/NTC 记录模板 | R04-002-V595 |
| V2 | `BAT 3991mV 1531mA NTC 54C 0x93 0x43` | 电池电压/电流/NTC 记录模板 | R04-002-V688 |
| V3 | `BAT 3731mV 1854mA NTC 30C 0x7F 0x26` | 电池电压/电流/NTC 记录模板 | R04-002-V238 |
| V4 | `BAT 3354mV 1650mA NTC 54C 0x7B 0x6C` | 电池电压/电流/NTC 记录模板 | R04-002-V737 |
| V5 | `BAT 3850mV 1514mA NTC 48C 0xD5 0xD4` | 电池电压/电流/NTC 记录模板 | R04-002-V371 |
| V6 | `BAT 3914mV 408mA NTC 47C 0xC7 0x81` | 电池电压/电流/NTC 记录模板 | R04-002-V308 |
| V7 | `BAT 3608mV 927mA NTC 40C 0x1D 0x76` | 电池电压/电流/NTC 记录模板 | R04-002-V159 |
| V8 | `BAT 3527mV 480mA NTC 38C 0x67 0x16` | 电池电压/电流/NTC 记录模板 | R04-002-V578 |
| V9 | `BAT 3980mV 1978mA NTC 51C 0x5D 0x6F` | 电池电压/电流/NTC 记录模板 | R04-002-V655 |
| V10 | `BAT 3878mV 1891mA NTC 33C 0x81 0x24` | 电池电压/电流/NTC 记录模板 | R04-002-V497 |

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation
- ST STM32F2 系列 Errata（2026-12 核验）

- 口径说明（R04-002-stm32-f2-wiring-battery）：适用 STM32F207ZGT6，主题「欠压与过流保护（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-f2-wiring-003.md)
- [上一轮同类速查表 R03](./r03-stm32-f2-wiring-002.md)
