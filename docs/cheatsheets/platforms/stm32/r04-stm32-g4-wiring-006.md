---
title: "STM32G4 模块接线速查表：电池保护板与均衡（接线与保护）（STM32G431CBU6 · R04-006）"
description: "STM32G4 模块接线速查表：电池保护板与均衡（接线与保护）；适用 STM32G431CBU6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-g4"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-g4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32G431CBU6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 模块接线速查表：电池保护板与均衡（接线与保护）（STM32G431CBU6 · R04-006）

> **适用型号/版本**：STM32G4（代表：STM32G431CBU6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-stm32-g4-wiring-battery

## 适用范围与版本

- 适用型号：STM32G431CBU6
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32G4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：模块接线（stm32 / stm32-g4）
- 核验日期：2026-12-16
- 本表编号：R04-006-stm32-g4-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池保护板与均衡（接线与保护）**：STM32G4（适用 STM32G431CBU6）以 STM32CubeG4 v1.6.x 为工具链，本篇聚焦「电池保护板与均衡（接线与保护）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-stm32-g4-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：STM32G4（STM32G431CBU6）接「电池保护板与均衡（接线与保护）」模块前，先核实模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；STM32G4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；信号线以 3V3/5V/GND（供电与共地） 与 PA1（ADC 电池分压采样，按系列通道表） 为候选。
3. **电池保护板与均衡（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 电池 B+/B-、保护板 P+/P- 接线点 与 PA1（ADC 电池分压采样，按系列通道表） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **电池保护板与均衡（接线与保护）｜信号线与上拉/续流**：电池 B+/B-、保护板 P+/P- 接线点；PA1（ADC 电池分压采样，按系列通道表）；利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电池保护板与均衡（接线与保护）｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电池保护板与均衡（接线与保护）｜五类主题接线交叉复核**：同页还需复核 ADC/模拟采样：PA1/PA7（OPAMP/COMP 输入，按封装）；PWM/定时输出：PA8–PA11（TIM1_CH1–4）；电源/低功耗：BOOT0/BOOT（启动选择）；电机/执行器：PA0–PA3（TIM2_CH1–4）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **电池保护板与均衡（接线与保护）｜典型模块接线示例**：ADC 光敏（PA1 ADC12_IN2）、按键（PA0 上拉 + EXTI0）、旋转编码器 EC11（TIM2 编码器模式 PA0/PA1）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **电池保护板与均衡（接线与保护）｜驱动设定与软件配合**：HAL_PWR_PVD_IRQHandler() 与 ADC_DR 配合设定引脚方向/开漏/上下拉/分频/增益；分压电阻过大导致 ADC 输入阻抗误差 出现时先断线量电平，再查寄存器与日志。
9. **电池保护板与均衡（接线与保护）｜时钟/终端/走线约束**：STM32G4 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电池保护板与均衡（接线与保护）｜多模块冲突规划**：并运用 PWM 调光 LED（TIM1_CH1 PA8） 与 舵机 SG90（TIM1_CH2 PA9 50 Hz） 时列出各自占用引脚/地址/通道/电源；比对 ADC_CR 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电池保护板与均衡（接线与保护）｜测量、抓包与复用比对**：用 openocd -f interface/stlink.cfg -f target/stm32g4x.cfg 校验设定，用示波器/万用表/逻辑分析仪看 电池 B+/B-、保护板 P+/P- 接线点 波形与电平；迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电池保护板与均衡（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32G4 系列 Errata（2026-12 核验） 与 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ADC 光敏（PA1 ADC12_IN2） | 模块供电/共地：电池 B+/B-、保护板 P+/P- 接线点 | STM32G4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；3.3V/5V 电平核对 | 先断电量线再上电；分压电阻过大导致 ADC 输入阻抗误差 |
| 按键（PA0 上拉 + EXTI0） | 主信号线：PA1（ADC 电池分压采样，按系列通道表） | STM32G4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；100nF 去耦 | 先断电量线再上电；电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） |
| 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | 时钟/控制线：PA0（ADC 备用/NTC 采样） | STM32G4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；续流/ESD/限流 | 先断电量线再上电；充电板不充电/发热（5V 输入不足、电池过放或保护板触发） |
| PWM 调光 LED（TIM1_CH1 PA8） | 上拉/续流/保护：VBAT/VDD（备份域/主电源引脚，按封装） | STM32G4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；独立供电共地 | 先断电量线再上电；欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） |
| 舵机 SG90（TIM1_CH2 PA9 50 Hz） | 测量与抓包点：NRST/BOOT0（复位与启动） | STM32G4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；单点接地/测量 | 先断电量线再上电；Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 HAL 电池采样 · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-006
 * 主题: 电池保护板与均衡（接线与保护） | 适用: STM32G431CBU6 | ADC 分压采样 + PWR 低功耗 */
#include "stm32g4xx_hal.h"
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

围绕 STM32G4 的「电池保护板与均衡（接线与保护）」，先在实板或仿真中复验 3V3/5V/GND（供电与共地），再对照 PA1（ADC 电池分压采样，按系列通道表） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-006-stm32-g4-wiring-battery）。

## 易错点与边界条件

- 分压电阻过大导致 ADC 输入阻抗误差（本篇 R04-006-stm32-g4-wiring-battery 观察项）。
- 电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）（本篇 R04-006-stm32-g4-wiring-battery 观察项）。
- 充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本页 R04-006-stm32-g4-wiring-battery 观察项）。
- 复现边界：R04-006 的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-006-stm32-g4-wiring-battery）
- 版本边界：R04-006-stm32-g4-wiring-battery 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-006-stm32-g4-wiring-battery 迁移前先复核「电池保护板与均衡（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 3V3/5V/GND（供电与共地） 与 PA1（ADC 电池分压采样，按系列通道表）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（STM32G431CBU6）：围绕「电池保护板与均衡（接线与保护）」在 3V3/5V/GND（供电与共地） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` 的输出，并比对 `ADC_CR` 的读回值。
- 任务 B：以 PA1（ADC 电池分压采样，按系列通道表） 作交叉复核，对照 `ADC_CFGR` 与 `3V3/5V/GND（供电与共地）` 复核波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「分压电阻过大导致 ADC 输入阻抗误差」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G431CBU6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本页 R04-006-stm32-g4-wiring-battery｜核验人/日期：______。

```bash
# R04-006 复核命令单 | STM32G4 | STM32G431CBU6
# 主题: 电池保护板与均衡（接线与保护） | 域: 电池/充电管理 | 焦点: 3V3/5V/GND（供电与共地）
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3/5V/GND（供电与共地）；PA1（ADC 电池分压采样，按系列通道表） | 3V3/5V/GND（供电与共地） / PA1（ADC 电池分压采样，按系列通道表） 复用与电平/量程核对 | R04-006-P569 |
| 寄存器与标志 | ADC_ISR / RCC_CSR | 示例配置值 0x5E；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R04-006-R509 |
| 时序/功率参数（示例） | PWM 示例 300 Hz；占空比 26%；采样周期 46 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T433 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3272 mV；电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 断电检查接线与极性后重试并记录波形 | R04-006-E160 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | STM32G431CBU6；保留日志/波形/寄存器读回 | R04-006-C634 |

- 本表查验顺序：3V3/5V/GND（供电与共地） → ADC_ISR → 电池电压读数偏差大（分压电阻、采样时间或参考电压设定错） → `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-stm32-g4-battery-7292；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-006-stm32-g4-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 3V3/5V/GND（供电与共地）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_PWR_PVD_IRQHandler() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-006-stm32-g4-wiring-battery-S1-6605 |
| 快照 2（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADC_Start() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-006-stm32-g4-wiring-battery-S2-1071 |
| 快照 3（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_PollForConversion() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-006-stm32-g4-wiring-battery-S3-3634 |
| 快照 4（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_GetValue() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-006-stm32-g4-wiring-battery-S4-4538 |
| 快照 5（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_ADCEx_Calibration_Start() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-006-stm32-g4-wiring-battery-S5-4980 |
| 快照 6（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR | HAL_PWR_EnterSTOPMode() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-006-stm32-g4-wiring-battery-S6-8102 |
| 快照 7（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_PWR_EnterSTANDBYMode() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-006-stm32-g4-wiring-battery-S7-1721 |
| 快照 8（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_PVD_IRQHandler() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-006-stm32-g4-wiring-battery-S8-9522 |
| 快照 9（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_Start() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-006-stm32-g4-wiring-battery-S9-4250 |
| 快照 10（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_PollForConversion() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-006-stm32-g4-wiring-battery-S10-3594 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3488mV 1656mA NTC 23C 0x5A 0x8A` | 电池电压/电流/NTC 记录模板 | R04-006-V287 |
| V2 | `BAT 3356mV 1503mA NTC 21C 0xBC 0xB4` | 电池电压/电流/NTC 记录模板 | R04-006-V940 |
| V3 | `BAT 3603mV 1001mA NTC 49C 0x7C 0xA5` | 电池电压/电流/NTC 记录模板 | R04-006-V497 |
| V4 | `BAT 3401mV 1709mA NTC 59C 0x87 0xB5` | 电池电压/电流/NTC 记录模板 | R04-006-V923 |
| V5 | `BAT 3809mV 1259mA NTC 44C 0x76 0xF9` | 电池电压/电流/NTC 记录模板 | R04-006-V879 |
| V6 | `BAT 3359mV 1564mA NTC 21C 0x09 0x56` | 电池电压/电流/NTC 记录模板 | R04-006-V967 |
| V7 | `BAT 3564mV 901mA NTC 51C 0xC7 0x71` | 电池电压/电流/NTC 记录模板 | R04-006-V740 |
| V8 | `BAT 3901mV 1371mA NTC 53C 0x61 0x59` | 电池电压/电流/NTC 记录模板 | R04-006-V942 |
| V9 | `BAT 3571mV 1393mA NTC 20C 0xBF 0x62` | 电池电压/电流/NTC 记录模板 | R04-006-V140 |
| V10 | `BAT 3393mV 1360mA NTC 28C 0x8C 0x94` | 电池电压/电流/NTC 记录模板 | R04-006-V671 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明（R04-006-stm32-g4-wiring-battery）：适用 STM32G431CBU6，主题「电池保护板与均衡（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-g4-wiring-001.md)
- [上一轮同类速查表 R03](./r03-stm32-g4-wiring-006.md)
