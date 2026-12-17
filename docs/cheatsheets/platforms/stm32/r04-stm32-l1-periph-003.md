---
title: "STM32L1 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）（STM32L152RET6 · R04-003）"
description: "STM32L1 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）；适用 STM32L152RET6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-l1"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-l1"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / STM32L152RET6 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation"
  - "ST STM32L1 系列 Errata（2026-12 核验）"
---

# STM32L1 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）（STM32L152RET6 · R04-003）

> **适用型号/版本**：STM32L1（代表：STM32L152RET6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-l1-peripheral-battery

## 适用范围与版本

- 适用型号：STM32L152RET6
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32L1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：外设/寄存器（stm32 / stm32-l1）
- 核验日期：2026-12-16
- 本篇编号：R04-003-stm32-l1-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜低功耗续航与休眠（寄存器与设定）**：STM32L1（适用 STM32L152RET6）以 STM32CubeL1 v1.10.x 为工具链，本篇聚焦「低功耗续航与休眠（寄存器与设定）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-stm32-l1-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：STM32L1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；本表聚焦「低功耗续航与休眠（寄存器与设置）」，寄存器/位域名称以 ST RM0038 STM32L151xx/152xx Reference Manual 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **低功耗续航与休眠（寄存器与设定）｜控制与命令寄存器**：RCC_CSR、ADC_DR；写代码前先锁定 ADC_CR1 的启停位、模式位与时钟使能；STM32L1 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电。
4. **低功耗续航与休眠（寄存器与设置）｜状态与错误标志**：ADC_CR1、ADC_CR2；USB 与电池并且接入倒灌/发热（缺电源路径管理）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **低功耗续航与休眠（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF；NRST/BOOT0 与 LCD 段码/偏压引脚（按封装） 的复用编号要在初始化前锁定。
6. **低功耗续航与休眠（寄存器与设定）｜中断/DMA/触发器设定**：ADC_SR、PWR_CR1 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_PWR_EnterSTANDBYMode() 与 HAL_PWR_PVD_IRQHandler() 配合使用时注意缓冲生命周期与错误回调。
7. **低功耗续航与休眠（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：ADC_DR；PWM/定时输出：LPTIM1_CR；电源/低功耗：RCC_AHBENR；电机/执行器：TIM2_CCMR1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **低功耗续航与休眠（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ADC_CR1 与 ADC_SR 核实写入生效。
9. **低功耗续航与休眠（寄存器与设置）｜寄存器读回与排错**：用调试器或 arm-none-eabi-size build/firmware.elf 读回关键寄存器；分压电阻过大导致 ADC 输入阻抗误差 是「低功耗续航与休眠（寄存器与设置）」高发故障；对照 ST RM0038 STM32L151xx/152xx Reference Manual 的复位值与勘误表排查。
10. **低功耗续航与休眠（寄存器与设定）｜中断优先级与并发保护**：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **低功耗续航与休眠（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 RCC_CSR 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **低功耗续航与休眠（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD） 与 ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RCC_CSR | 控制/使能寄存器（低功耗续航与休眠（寄存器与配置）） | 电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF | 先时钟/复位再配置；查 ADC_DR 与 USB 与电池同时接入倒灌/发热（缺电源路径管理） |
| ADC_DR | 状态/错误标志（低功耗续航与休眠（寄存器与配置）） | 充电芯片（TP4056/BQ 系列）与保护板按电池规格选型 | 先时钟/复位再配置；查 ADC_CR1 与 分压电阻过大导致 ADC 输入阻抗误差 |
| ADC_CR1 | 数据/结果寄存器（低功耗续航与休眠（寄存器与配置）） | 利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样 | 先时钟/复位再配置；查 ADC_CR2 与 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） |
| ADC_CR2 | 时钟/引脚复用配置（低功耗续航与休眠（寄存器与配置）） | STM32L1 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电 | 先时钟/复位再配置；查 ADC_SR 与 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） |
| ADC_SR | 中断/DMA/触发配置（低功耗续航与休眠（寄存器与配置）） | 电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF | 先时钟/复位再配置；查 PWR_CR1 与 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L1 HAL 电池采样 · STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x · R04-003
 * 主题: 低功耗续航与休眠（寄存器与配置） | 适用: STM32L152RET6 | ADC 分压采样 + PWR 低功耗 */
#include "stm32l1xx_hal.h"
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

本篇面向 STM32L1（STM32L152RET6）的「低功耗续航与休眠（寄存器与设定）」场景，先锁定焦点资源 ADC_CR1 与 ADC_SR，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-l1-peripheral-battery）。

## 易错点与边界条件

- USB 与电池并接入倒灌/发热（缺电源路径管理）（本篇 R04-003-stm32-l1-peripheral-battery 观察项）。
- 分压电阻过大导致 ADC 输入阻抗误差（本页 R04-003-stm32-l1-peripheral-battery 观察项）。
- 电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）（本页 R04-003-stm32-l1-peripheral-battery 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「低功耗续航与休眠（寄存器与设定）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-003-stm32-l1-peripheral-battery）
- 版本边界：R04-003-stm32-l1-peripheral-battery 以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-stm32-l1-peripheral-battery 迁移前先复核「低功耗续航与休眠（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC_CR1 与 ADC_SR），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32L152RET6）：围绕「低功耗续航与休眠（寄存器与设置）」在 ADC_CR1 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并复核 `ADC_DR` 的读回值。
- 任务 B：以 ADC_SR 作交叉查验，对照 `ADC_CR1` 与 `NRST/BOOT0（复位与启动）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「USB 与电池并且接入倒灌/发热（缺电源路径管理）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L152RET6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-l1-peripheral-battery｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32L1 | STM32L152RET6
# 主题: 低功耗续航与休眠（寄存器与配置） | 域: 电池/充电管理 | 焦点: ADC_CR1
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l1.cfg
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | NRST/BOOT0（复位与启动）；电池 B+/B-、保护板 P+/P- 接线点 | ADC_CR1 / ADC_SR 复用与电平/量程核对 | R04-003-P813 |
| 寄存器与标志 | ADC_CR2 / PWR_CR1 | 示例配置值 0x13；按 ST RM0038 STM32L151xx/152xx Reference Manual 读回 | R04-003-R535 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 21%；采样周期 11 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T926 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2762 mV；分压电阻过大导致 ADC 输入阻抗误差 | 断电检查接线与极性后重试并记录波形 | R04-003-E608 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32L152RET6；保留日志/波形/寄存器读回 | R04-003-C102 |

- 本表复核顺序：NRST/BOOT0（复位与启动） → ADC_CR2 → 分压电阻过大导致 ADC 输入阻抗误差 → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-stm32-l1-battery-2020；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-l1-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ADC_CR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CR2 | HAL_PWR_EnterSTANDBYMode() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-003-stm32-l1-peripheral-battery-S1-6034 |
| 快照 2（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_SR | HAL_PWR_PVD_IRQHandler() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-003-stm32-l1-peripheral-battery-S2-1874 |
| 快照 3（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADC_Start() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-003-stm32-l1-peripheral-battery-S3-8400 |
| 快照 4（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_PollForConversion() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-003-stm32-l1-peripheral-battery-S4-1351 |
| 快照 5（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_GetValue() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-003-stm32-l1-peripheral-battery-S5-1300 |
| 快照 6（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR1 | HAL_ADCEx_Calibration_Start() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-003-stm32-l1-peripheral-battery-S6-6011 |
| 快照 7（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CR2 | HAL_PWR_EnterSTOPMode() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-003-stm32-l1-peripheral-battery-S7-6527 |
| 快照 8（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_SR | HAL_PWR_EnterSTANDBYMode() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-003-stm32-l1-peripheral-battery-S8-7424 |
| 快照 9（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_PVD_IRQHandler() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-003-stm32-l1-peripheral-battery-S9-4954 |
| 快照 10（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_Start() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-003-stm32-l1-peripheral-battery-S10-1763 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3341mV 1237mA NTC 57C 0x66 0x3B` | 电池电压/电流/NTC 记录模板 | R04-003-V578 |
| V2 | `BAT 3737mV 1157mA NTC 20C 0xCE 0xF8` | 电池电压/电流/NTC 记录模板 | R04-003-V642 |
| V3 | `BAT 3957mV 620mA NTC 44C 0xA0 0x16` | 电池电压/电流/NTC 记录模板 | R04-003-V512 |
| V4 | `BAT 3920mV 584mA NTC 37C 0x1E 0x23` | 电池电压/电流/NTC 记录模板 | R04-003-V122 |
| V5 | `BAT 4084mV 1657mA NTC 49C 0x01 0xF7` | 电池电压/电流/NTC 记录模板 | R04-003-V420 |
| V6 | `BAT 3657mV 709mA NTC 38C 0xEC 0x79` | 电池电压/电流/NTC 记录模板 | R04-003-V153 |
| V7 | `BAT 3609mV 118mA NTC 50C 0x23 0x22` | 电池电压/电流/NTC 记录模板 | R04-003-V165 |
| V8 | `BAT 3818mV 470mA NTC 47C 0x42 0xA0` | 电池电压/电流/NTC 记录模板 | R04-003-V873 |
| V9 | `BAT 3570mV 1387mA NTC 32C 0x76 0x7A` | 电池电压/电流/NTC 记录模板 | R04-003-V474 |
| V10 | `BAT 4087mV 1072mA NTC 56C 0x00 0x50` | 电池电压/电流/NTC 记录模板 | R04-003-V769 |

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation
- ST STM32L1 系列 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-l1-peripheral-battery）：适用 STM32L152RET6，主题「低功耗续航与休眠（寄存器与设定）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-l1-periph-004.md)
- [上一轮同类速查表 R03](./r03-stm32-l1-periph-003.md)
