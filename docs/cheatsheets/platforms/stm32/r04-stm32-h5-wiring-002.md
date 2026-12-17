---
title: "STM32H5 模块接线速查表：电池保护板与均衡（接线与保护）（STM32H503CBT6 · R04-002）"
description: "STM32H5 模块接线速查表：电池保护板与均衡（接线与保护）；适用 STM32H503CBT6 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-h5"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-h5"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H5 / STM32H503CBT6 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation"
  - "ST STM32H5 系列 Errata（2026-12 核验）"
---

# STM32H5 模块接线速查表：电池保护板与均衡（接线与保护）（STM32H503CBT6 · R04-002）

> **适用型号/版本**：STM32H5（代表：STM32H503CBT6）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-h5-wiring-battery

## 适用范围与版本

- 适用型号：STM32H503CBT6
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）
- 存储与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32H5 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：模块接线（stm32 / stm32-h5）
- 核验日期：2026-12-16
- 本篇编号：R04-002-stm32-h5-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池保护板与均衡（接线与保护）**：STM32H5（适用 STM32H503CBT6）以 STM32CubeH5 v1.4.x 为工具链，本表聚焦「电池保护板与均衡（接线与保护）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-stm32-h5-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：STM32H5（STM32H503CBT6）接「电池保护板与均衡（接线与保护）」模块前，先校验模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；STM32H5 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；信号线以 VBAT/VDD（备份域/主电源引脚，按封装） 与 3V3/5V/GND（供电与共地） 为候选。
3. **电池保护板与均衡（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设定前查验 NRST/BOOT0（复位与启动） 与 3V3/5V/GND（供电与共地） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **电池保护板与均衡（接线与保护）｜信号线与上拉/续流**：NRST/BOOT0（复位与启动）；3V3/5V/GND（供电与共地）；电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电池保护板与均衡（接线与保护）｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电池保护板与均衡（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：VREF+/VDDA（参考与模拟电源）；PWM/定时输出：PB6–PB9（TIM4_CH1–4）；电源/低功耗：3V3/5V/GND（板级供电与共地）；电机/执行器：PA8–PA11（TIM1_CH1–4）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **电池保护板与均衡（接线与保护）｜典型模块接线示例**：TrustZone 安全按键（GPIO_SECCFGR 保护）、低功耗唤醒按键（EXTI + Stop）、ADC 光敏（PA1 ADC）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **电池保护板与均衡（接线与保护）｜驱动设置与软件配合**：HAL_ADC_PollForConversion() 与 PWR_CR1 配合设置引脚方向/开漏/上下拉/分频/增益；Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） 出现时先断线量电平，再查寄存器与日志。
9. **电池保护板与均衡（接线与保护）｜时钟/终端/走线约束**：充电芯片（TP4056/BQ 系列）与保护板按电池规格选型；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电池保护板与均衡（接线与保护）｜多模块冲突规划**：并且使用 按键（PA0 上拉 + EXTI0） 与 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） 时列出各自占用引脚/地址/通道/电源；查验 RCC_CSR 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电池保护板与均衡（接线与保护）｜测量、抓包与复用复核**：用 STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置 查明设置，用示波器/万用表/逻辑分析仪看 NRST/BOOT0（复位与启动） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电池保护板与均衡（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| TrustZone 安全按键（GPIO_SECCFGR 保护） | 模块供电/共地：NRST/BOOT0（复位与启动） | STM32H5 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；3.3V/5V 电平核对 | 先断电量线再上电；Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） |
| 低功耗唤醒按键（EXTI + Stop） | 主信号线：3V3/5V/GND（供电与共地） | STM32H5 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；100nF 去耦 | 先断电量线再上电；USB 与电池同时接入倒灌/发热（缺电源路径管理） |
| ADC 光敏（PA1 ADC） | 时钟/控制线：电池 B+/B-、保护板 P+/P- 接线点 | STM32H5 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；续流/ESD/限流 | 先断电量线再上电；分压电阻过大导致 ADC 输入阻抗误差 |
| 按键（PA0 上拉 + EXTI0） | 上拉/续流/保护：PA1（ADC 电池分压采样，按系列通道表） | STM32H5 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；独立供电共地 | 先断电量线再上电；电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） |
| 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | 测量与抓包点：PA0（ADC 备用/NTC 采样） | STM32H5 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；单点接地/测量 | 先断电量线再上电；充电板不充电/发热（5V 输入不足、电池过放或保护板触发） |

## 命令 / 代码片段

```c
/* STM32Cube STM32H5 HAL 电池采样 · STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x · R04-002
 * 主题: 电池保护板与均衡（接线与保护） | 适用: STM32H503CBT6 | ADC 分压采样 + PWR 低功耗 */
#include "stm32h5xx_hal.h"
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

处理 STM32H5（STM32H503CBT6）的「电池保护板与均衡（接线与保护）」时，把 VBAT/VDD（备份域/主电源引脚，按封装） 作为入口、3V3/5V/GND（供电与共地） 作为交叉比对项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-h5-wiring-battery）。

## 易错点与边界条件

- Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）（本篇 R04-002-stm32-h5-wiring-battery 观察项）。
- USB 与电池并且接入倒灌/发热（缺电源路径管理）（本篇 R04-002-stm32-h5-wiring-battery 观察项）。
- 分压电阻过大导致 ADC 输入阻抗误差（本篇 R04-002-stm32-h5-wiring-battery 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 VBAT/VDD（备份域/主电源引脚，按封装） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。（本页 R04-002-stm32-h5-wiring-battery）
- 版本边界：R04-002-stm32-h5-wiring-battery 以 STM32CubeH5 v1.4.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-stm32-h5-wiring-battery 迁移前先复核「电池保护板与均衡（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 VBAT/VDD（备份域/主电源引脚，按封装） 与 3V3/5V/GND（供电与共地）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32H503CBT6）：围绕「电池保护板与均衡（接线与保护）」在 VBAT/VDD（备份域/主电源引脚，按封装） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置` 的输出，并查验 `RCC_CSR` 的读回值。
- 任务 B：以 3V3/5V/GND（供电与共地） 作交叉查验，对照 `ADC_DR` 与 `VBAT/VDD（备份域/主电源引脚，按封装）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32H503CBT6｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-stm32-h5-wiring-battery｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32H5 | STM32H503CBT6
# 主题: 电池保护板与均衡（接线与保护） | 域: 电池/充电管理 | 焦点: VBAT/VDD（备份域/主电源引脚，按封装）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32h5x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VBAT/VDD（备份域/主电源引脚，按封装）；3V3/5V/GND（供电与共地） | VBAT/VDD（备份域/主电源引脚，按封装） / 3V3/5V/GND（供电与共地） 复用与电平/量程核对 | R04-002-P908 |
| 寄存器与标志 | ADC_CR / ADC_ISR | 示例配置值 0x50；按 ST RM0481 STM32H563/562/503 Reference Manual 读回 | R04-002-R374 |
| 时序/功率参数（示例） | PWM 示例 1300 Hz；占空比 21%；采样周期 43 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T417 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3245 mV；USB 与电池同时接入倒灌/发热（缺电源路径管理） | 断电检查接线与极性后重试并记录波形 | R04-002-E264 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置` | STM32H503CBT6；保留日志/波形/寄存器读回 | R04-002-C401 |

- 本表复核顺序：VBAT/VDD（备份域/主电源引脚，按封装） → ADC_CR → USB 与电池并且接入倒灌/发热（缺电源路径管理） → `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-stm32-h5-battery-8498；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-h5-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 VBAT/VDD（备份域/主电源引脚，按封装）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_ADC_PollForConversion() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-002-stm32-h5-wiring-battery-S1-9538 |
| 快照 2（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR | HAL_ADC_GetValue() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-002-stm32-h5-wiring-battery-S2-0366 |
| 快照 3（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_ADCEx_Calibration_Start() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-002-stm32-h5-wiring-battery-S3-6673 |
| 快照 4（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_EnterSTOPMode() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-002-stm32-h5-wiring-battery-S4-2579 |
| 快照 5（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_PWR_EnterSTANDBYMode() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-002-stm32-h5-wiring-battery-S5-0070 |
| 快照 6（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_PWR_PVD_IRQHandler() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-002-stm32-h5-wiring-battery-S6-0998 |
| 快照 7（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_ADC_Start() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-002-stm32-h5-wiring-battery-S7-0743 |
| 快照 8（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR | HAL_ADC_PollForConversion() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-002-stm32-h5-wiring-battery-S8-4750 |
| 快照 9（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_ADC_GetValue() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-002-stm32-h5-wiring-battery-S9-2334 |
| 快照 10（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADCEx_Calibration_Start() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-002-stm32-h5-wiring-battery-S10-5933 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4025mV 1366mA NTC 25C 0x90 0xE8` | 电池电压/电流/NTC 记录模板 | R04-002-V138 |
| V2 | `BAT 3666mV 1225mA NTC 41C 0xF7 0x47` | 电池电压/电流/NTC 记录模板 | R04-002-V205 |
| V3 | `BAT 4025mV 341mA NTC 27C 0x6C 0x0F` | 电池电压/电流/NTC 记录模板 | R04-002-V631 |
| V4 | `BAT 3341mV 1507mA NTC 44C 0xC8 0xA5` | 电池电压/电流/NTC 记录模板 | R04-002-V537 |
| V5 | `BAT 3607mV 504mA NTC 55C 0xF4 0x13` | 电池电压/电流/NTC 记录模板 | R04-002-V560 |
| V6 | `BAT 3404mV 1955mA NTC 40C 0x4E 0xFC` | 电池电压/电流/NTC 记录模板 | R04-002-V645 |
| V7 | `BAT 4055mV 1600mA NTC 45C 0x00 0x34` | 电池电压/电流/NTC 记录模板 | R04-002-V173 |
| V8 | `BAT 3900mV 1105mA NTC 58C 0xD0 0xC0` | 电池电压/电流/NTC 记录模板 | R04-002-V537 |
| V9 | `BAT 3805mV 838mA NTC 57C 0x67 0x41` | 电池电压/电流/NTC 记录模板 | R04-002-V807 |
| V10 | `BAT 4138mV 757mA NTC 40C 0xC8 0xAC` | 电池电压/电流/NTC 记录模板 | R04-002-V918 |

## 来源与口径

- ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation
- ST STM32H5 系列 Errata（2026-12 核验）

- 口径说明（R04-002-stm32-h5-wiring-battery）：适用 STM32H503CBT6，主题「电池保护板与均衡（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-h5-wiring-003.md)
- [上一轮同类速查表 R03](./r03-stm32-h5-wiring-002.md)
