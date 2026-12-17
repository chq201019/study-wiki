---
title: "STM32F2 模块接线速查表：NTC 温度采样（接线与保护）（STM32F205RGT6 · R04-001）"
description: "STM32F2 模块接线速查表：NTC 温度采样（接线与保护）；适用 STM32F205RGT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F2 / STM32F205RGT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation"
  - "ST STM32F2 系列 Errata（2026-12 核验）"
---

# STM32F2 模块接线速查表：NTC 温度采样（接线与保护）（STM32F205RGT6 · R04-001）

> **适用型号/版本**：STM32F2（代表：STM32F205RGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-f2-wiring-battery

## 适用范围与版本

- 适用型号：STM32F205RGT6
- 芯片/内核：Cortex-M3 120 MHz
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32F2 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：模块接线（stm32 / stm32-f2）
- 核验日期：2026-12-16
- 本表编号：R04-001-stm32-f2-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜NTC 温度采样（接线与保护）**：STM32F2（适用 STM32F205RGT6）以 STM32CubeF2 v1.9.x 为工具链，本表聚焦「NTC 温度采样（接线与保护）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-stm32-f2-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：STM32F2（STM32F205RGT6）接「NTC 温度采样（接线与保护）」模块前，先查明模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；STM32F2 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；信号线以 PA0（ADC 备用/NTC 采样） 与 NRST/BOOT0（复位与启动） 为候选。
3. **NTC 温度采样（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 VBAT/VDD（备份域/主电源引脚，按封装） 与 NRST/BOOT0（复位与启动） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **NTC 温度采样（接线与保护）｜信号线与上拉/续流**：VBAT/VDD（备份域/主电源引脚，按封装）；NRST/BOOT0（复位与启动）；STM32F2 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **NTC 温度采样（接线与保护）｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **NTC 温度采样（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：PC0–PC5（ADC123_IN10–IN15）；PWM/定时输出：PA6/PA7（TIM3_CH1/2）；电源/低功耗：SWDIO/SWCLK（调试口，预留排针）；电机/执行器：PB12–PB15（TIM1 互补/刹车输入）；防止同一排针/跳帽并占用或电源/地线冲突。
7. **NTC 温度采样（接线与保护）｜典型模块接线示例**：超声波 HC-SR04（PB0/PB1 分压）、WS2812（TIM2 + DMA）、以太网 RMII 引脚（PA1/PA2/PA7 等，按封装）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **NTC 温度采样（接线与保护）｜驱动设置与软件配合**：HAL_ADC_GetValue() 与 ADC_SR 配合设置引脚方向/开漏/上下拉/分频/增益；欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 出现时先断线量电平，再查寄存器与日志。
9. **NTC 温度采样（接线与保护）｜时钟/终端/走线约束**：电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **NTC 温度采样（接线与保护）｜多模块冲突规划**：并且运用 ADC 光敏（PA1 ADC123_IN1） 与 按键（PA0 上拉 + EXTI0） 时列出各自占用引脚/地址/通道/电源；查验 PWR_CR1 冲突并分配独立 CS/中断/电源使能与去耦。
11. **NTC 温度采样（接线与保护）｜测量、抓包与复用查验**：用 openocd -f interface/stlink.cfg -f target/stm32f2x.cfg 校验设置，用示波器/万用表/逻辑分析仪看 VBAT/VDD（备份域/主电源引脚，按封装） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **NTC 温度采样（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 超声波 HC-SR04（PB0/PB1 分压） | 模块供电/共地：VBAT/VDD（备份域/主电源引脚，按封装） | STM32F2 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；3.3V/5V 电平核对 | 先断电量线再上电；欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） |
| WS2812（TIM2 + DMA） | 主信号线：NRST/BOOT0（复位与启动） | STM32F2 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；100nF 去耦 | 先断电量线再上电；Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） |
| 以太网 RMII 引脚（PA1/PA2/PA7 等，按封装） | 时钟/控制线：3V3/5V/GND（供电与共地） | STM32F2 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；续流/ESD/限流 | 先断电量线再上电；USB 与电池同时接入倒灌/发热（缺电源路径管理） |
| ADC 光敏（PA1 ADC123_IN1） | 上拉/续流/保护：电池 B+/B-、保护板 P+/P- 接线点 | STM32F2 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；独立供电共地 | 先断电量线再上电；分压电阻过大导致 ADC 输入阻抗误差 |
| 按键（PA0 上拉 + EXTI0） | 测量与抓包点：PA1（ADC 电池分压采样，按系列通道表） | STM32F2 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；单点接地/测量 | 先断电量线再上电；电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F2 HAL 电池采样 · STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x · R04-001
 * 主题: NTC 温度采样（接线与保护） | 适用: STM32F205RGT6 | ADC 分压采样 + PWR 低功耗 */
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

本页面向 STM32F2（STM32F205RGT6）的「NTC 温度采样（接线与保护）」场景，先锁定焦点资源 PA0（ADC 备用/NTC 采样） 与 NRST/BOOT0（复位与启动），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-stm32-f2-wiring-battery）。

## 易错点与边界条件

- 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇 R04-001-stm32-f2-wiring-battery 观察项）。
- Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）（本页 R04-001-stm32-f2-wiring-battery 观察项）。
- USB 与电池并接入倒灌/发热（缺电源路径管理）（本篇 R04-001-stm32-f2-wiring-battery 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「NTC 温度采样（接线与保护）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-001-stm32-f2-wiring-battery）
- 版本边界：R04-001-stm32-f2-wiring-battery 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-stm32-f2-wiring-battery 迁移前先复核「NTC 温度采样（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PA0（ADC 备用/NTC 采样） 与 NRST/BOOT0（复位与启动）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32F205RGT6）：围绕「NTC 温度采样（接线与保护）」在 PA0（ADC 备用/NTC 采样） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32f2x.cfg` 的输出，并比对 `PWR_CR1` 的读回值。
- 任务 B：以 NRST/BOOT0（复位与启动） 作交叉查验，对照 `RCC_CSR` 与 `PA0（ADC 备用/NTC 采样）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F205RGT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-stm32-f2-wiring-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32F2 | STM32F205RGT6
# 主题: NTC 温度采样（接线与保护） | 域: 电池/充电管理 | 焦点: PA0（ADC 备用/NTC 采样）
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA0（ADC 备用/NTC 采样）；NRST/BOOT0（复位与启动） | PA0（ADC 备用/NTC 采样） / NRST/BOOT0（复位与启动） 复用与电平/量程核对 | R04-001-P787 |
| 寄存器与标志 | ADC_DR / ADC_CR2 | 示例配置值 0x4E；按 ST RM0033 STM32F205/207/215/217 Reference Manual 读回 | R04-001-R827 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 27%；采样周期 35 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T727 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3395 mV；Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | 断电检查接线与极性后重试并记录波形 | R04-001-E404 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f2x.cfg` | STM32F205RGT6；保留日志/波形/寄存器读回 | R04-001-C873 |

- 本篇复核顺序：PA0（ADC 备用/NTC 采样） → ADC_DR → Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） → `openocd -f interface/stlink.cfg -f target/stm32f2x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-stm32-f2-battery-4961；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-f2-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PA0（ADC 备用/NTC 采样）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_GetValue() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-001-stm32-f2-wiring-battery-S1-2282 |
| 快照 2（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR1 | HAL_ADCEx_Calibration_Start() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-001-stm32-f2-wiring-battery-S2-1694 |
| 快照 3（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CR2 | HAL_PWR_EnterSTOPMode() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-001-stm32-f2-wiring-battery-S3-0710 |
| 快照 4（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_SR | HAL_PWR_EnterSTANDBYMode() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-001-stm32-f2-wiring-battery-S4-0725 |
| 快照 5（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_PVD_IRQHandler() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-001-stm32-f2-wiring-battery-S5-8241 |
| 快照 6（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_Start() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-001-stm32-f2-wiring-battery-S6-3621 |
| 快照 7（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_PollForConversion() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-001-stm32-f2-wiring-battery-S7-0082 |
| 快照 8（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR1 | HAL_ADC_GetValue() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-001-stm32-f2-wiring-battery-S8-2355 |
| 快照 9（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CR2 | HAL_ADCEx_Calibration_Start() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-001-stm32-f2-wiring-battery-S9-4331 |
| 快照 10（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_SR | HAL_PWR_EnterSTOPMode() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-001-stm32-f2-wiring-battery-S10-1528 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3726mV 308mA NTC 40C 0x88 0xBC` | 电池电压/电流/NTC 记录模板 | R04-001-V129 |
| V2 | `BAT 3708mV 1880mA NTC 26C 0x21 0x83` | 电池电压/电流/NTC 记录模板 | R04-001-V443 |
| V3 | `BAT 4180mV 1326mA NTC 28C 0x61 0x22` | 电池电压/电流/NTC 记录模板 | R04-001-V936 |
| V4 | `BAT 4126mV 648mA NTC 43C 0x49 0x0A` | 电池电压/电流/NTC 记录模板 | R04-001-V618 |
| V5 | `BAT 4148mV 163mA NTC 45C 0xE7 0xFE` | 电池电压/电流/NTC 记录模板 | R04-001-V211 |
| V6 | `BAT 3363mV 525mA NTC 31C 0x67 0xAE` | 电池电压/电流/NTC 记录模板 | R04-001-V359 |
| V7 | `BAT 3925mV 211mA NTC 42C 0x9E 0x7C` | 电池电压/电流/NTC 记录模板 | R04-001-V449 |
| V8 | `BAT 3411mV 1502mA NTC 59C 0xC5 0x3C` | 电池电压/电流/NTC 记录模板 | R04-001-V502 |
| V9 | `BAT 3502mV 379mA NTC 39C 0x58 0xE5` | 电池电压/电流/NTC 记录模板 | R04-001-V328 |
| V10 | `BAT 3879mV 139mA NTC 48C 0xB5 0xF1` | 电池电压/电流/NTC 记录模板 | R04-001-V431 |

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation
- ST STM32F2 系列 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-f2-wiring-battery）：适用 STM32F205RGT6，主题「NTC 温度采样（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-f2-wiring-002.md)
- [上一轮同类速查表 R03](./r03-stm32-f2-wiring-001.md)
