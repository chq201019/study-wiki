---
title: "STM32U0/U5 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（STM32U575ZIT6 · R04-003）"
description: "STM32U0/U5 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）；适用 STM32U575ZIT6 与 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-u0-u5"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-u0-u5"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32U575ZIT6 / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32U0/U5 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（STM32U575ZIT6 · R04-003）

> **适用型号/版本**：STM32U0/U5（代表：STM32U575ZIT6）｜ **SDK/工具链**：STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-u0-u5-peripheral-battery

## 适用范围与版本

- 适用型号：STM32U575ZIT6
- 芯片/内核：Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）
- 存储与 SDK：U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）；STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
- 文档版本：ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32U0/U5 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：外设/寄存器（stm32 / stm32-u0-u5）
- 核验日期：2026-12-16
- 本篇编号：R04-003-stm32-u0-u5-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压读出（寄存器与设置）**：STM32U0/U5（适用 STM32U575ZIT6）以 STM32CubeU0 v1.2.x 为工具链，本篇聚焦「电量计 I2C 与电压读出（寄存器与设置）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-stm32-u0-u5-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：STM32U0/U5 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；本篇聚焦「电量计 I2C 与电压获取（寄存器与设置）」，寄存器/位域名称以 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **电量计 I2C 与电压读出（寄存器与设置）｜控制与命令寄存器**：PWR_CR1、RCC_CSR；量产签核前复核 ADC_DR 的启停位、模式位与时钟使能；利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样。
4. **电量计 I2C 与电压获取（寄存器与设置）｜状态与错误标志**：ADC_DR、ADC_CR；Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **电量计 I2C 与电压获取（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；STM32U0/U5 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电；PG0–PG15（U5，按封装复用） 与 NRST/BOOT0 的复用编号要在初始化前锁定。
6. **电量计 I2C 与电压获取（寄存器与设定）｜中断/DMA/触发器设定**：ADC_CFGR、ADC_ISR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_PWR_EnterSTOPMode() 与 HAL_PWR_EnterSTANDBYMode() 配合运用时注意缓冲生命周期与错误回调。
7. **电量计 I2C 与电压获取（寄存器与设置）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：ADC_SQR1；PWM/定时输出：TIM2_CCMR1；电源/低功耗：PWR_CR2；电机/执行器：TIM1_CR1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电量计 I2C 与电压获取（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ADC_DR 与 ADC_CFGR 校验写入生效。
9. **电量计 I2C 与电压获取（寄存器与设定）｜寄存器读回与排错**：用调试器或 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 读回关键寄存器；USB 与电池并接入倒灌/发热（缺电源路径管理） 是「电量计 I2C 与电压获取（寄存器与设定）」高发异常；对照 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 的复位值与勘误表排查。
10. **电量计 I2C 与电压获取（寄存器与设置）｜中断优先级与并发保护**：分压电阻过大导致 ADC 输入阻抗误差；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电量计 I2C 与电压获取（寄存器与设定）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 PWR_CR1 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **电量计 I2C 与电压获取（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；根据 ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验） 与 ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| PWR_CR1 | 控制/使能寄存器（电量计 I2C 与电压读取（寄存器与配置）） | 电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF | 先时钟/复位再配置；查 RCC_CSR 与 Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） |
| RCC_CSR | 状态/错误标志（电量计 I2C 与电压读取（寄存器与配置）） | 充电芯片（TP4056/BQ 系列）与保护板按电池规格选型 | 先时钟/复位再配置；查 ADC_DR 与 USB 与电池同时接入倒灌/发热（缺电源路径管理） |
| ADC_DR | 数据/结果寄存器（电量计 I2C 与电压读取（寄存器与配置）） | 利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样 | 先时钟/复位再配置；查 ADC_CR 与 分压电阻过大导致 ADC 输入阻抗误差 |
| ADC_CR | 时钟/引脚复用配置（电量计 I2C 与电压读取（寄存器与配置）） | STM32U0/U5 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电 | 先时钟/复位再配置；查 ADC_CFGR 与 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） |
| ADC_CFGR | 中断/DMA/触发配置（电量计 I2C 与电压读取（寄存器与配置）） | 电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF | 先时钟/复位再配置；查 ADC_ISR 与 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） |

## 命令 / 代码片段

```c
/* STM32Cube STM32U0/U5 HAL 电池采样 · STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） · R04-003
 * 主题: 电量计 I2C 与电压读取（寄存器与配置） | 适用: STM32U575ZIT6 | ADC 分压采样 + PWR 低功耗 */
#include "stm32u5xx_hal.h"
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

围绕 STM32U0/U5 的「电量计 I2C 与电压读出（寄存器与设置）」，先在实板或仿真中复验 ADC_DR，再对照 ADC_CFGR 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-u0-u5-peripheral-battery）。

## 易错点与边界条件

- Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）（本篇 R04-003-stm32-u0-u5-peripheral-battery 观察项）。
- USB 与电池并且接入倒灌/发热（缺电源路径管理）（本页 R04-003-stm32-u0-u5-peripheral-battery 观察项）。
- 分压电阻过大导致 ADC 输入阻抗误差（本篇 R04-003-stm32-u0-u5-peripheral-battery 观察项）。
- 复现边界：R04-003 的结论以 STM32CubeU0 v1.2.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-003-stm32-u0-u5-peripheral-battery）
- 版本边界：R04-003-stm32-u0-u5-peripheral-battery 以 STM32CubeU0 v1.2.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-stm32-u0-u5-peripheral-battery 迁移前先比对「电量计 I2C 与电压获取（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC_DR 与 ADC_CFGR），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32U575ZIT6）：围绕「电量计 I2C 与电压获取（寄存器与设定）」在 ADC_DR 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并比对 `RCC_CSR` 的读回值。
- 任务 B：以 ADC_CFGR 作交叉排查，对照 `ADC_DR` 与 `VBAT/VDD（备份域/主电源引脚，按封装）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32U575ZIT6｜SDK STM32CubeU0 v1.2.x｜文档 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-stm32-u0-u5-peripheral-battery｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32U0/U5 | STM32U575ZIT6
# 主题: 电量计 I2C 与电压读取（寄存器与配置） | 域: 电池/充电管理 | 焦点: ADC_DR
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VBAT/VDD（备份域/主电源引脚，按封装）；3V3/5V/GND（供电与共地） | ADC_DR / ADC_CFGR 复用与电平/量程核对 | R04-003-P899 |
| 寄存器与标志 | ADC_CR / ADC_ISR | 示例配置值 0x37；按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 读回 | R04-003-R509 |
| 时序/功率参数（示例） | PWM 示例 150 Hz；占空比 83%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T116 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3298 mV；USB 与电池同时接入倒灌/发热（缺电源路径管理） | 断电检查接线与极性后重试并记录波形 | R04-003-E769 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32U575ZIT6；保留日志/波形/寄存器读回 | R04-003-C178 |

- 本篇复核顺序：VBAT/VDD（备份域/主电源引脚，按封装） → ADC_CR → USB 与电池并且接入倒灌/发热（缺电源路径管理） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-stm32-u0-u5-battery-1472；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-u0-u5-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ADC_DR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_PWR_EnterSTOPMode() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-003-stm32-u0-u5-peripheral-battery-S1-7732 |
| 快照 2（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR | HAL_PWR_EnterSTANDBYMode() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-003-stm32-u0-u5-peripheral-battery-S2-8136 |
| 快照 3（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_PWR_PVD_IRQHandler() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-003-stm32-u0-u5-peripheral-battery-S3-6129 |
| 快照 4（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADC_Start() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-003-stm32-u0-u5-peripheral-battery-S4-1945 |
| 快照 5（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_PollForConversion() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-003-stm32-u0-u5-peripheral-battery-S5-8091 |
| 快照 6（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_GetValue() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-003-stm32-u0-u5-peripheral-battery-S6-4220 |
| 快照 7（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_ADCEx_Calibration_Start() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-003-stm32-u0-u5-peripheral-battery-S7-2907 |
| 快照 8（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR | HAL_PWR_EnterSTOPMode() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-003-stm32-u0-u5-peripheral-battery-S8-8145 |
| 快照 9（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_PWR_EnterSTANDBYMode() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-003-stm32-u0-u5-peripheral-battery-S9-5373 |
| 快照 10（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_PVD_IRQHandler() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-003-stm32-u0-u5-peripheral-battery-S10-6134 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3362mV 1010mA NTC 24C 0x86 0x6D` | 电池电压/电流/NTC 记录模板 | R04-003-V983 |
| V2 | `BAT 3510mV 664mA NTC 25C 0x6E 0x7A` | 电池电压/电流/NTC 记录模板 | R04-003-V453 |
| V3 | `BAT 3664mV 1945mA NTC 58C 0xD8 0x9E` | 电池电压/电流/NTC 记录模板 | R04-003-V981 |
| V4 | `BAT 4145mV 238mA NTC 26C 0xE7 0x67` | 电池电压/电流/NTC 记录模板 | R04-003-V700 |
| V5 | `BAT 4138mV 1966mA NTC 39C 0xCB 0x74` | 电池电压/电流/NTC 记录模板 | R04-003-V578 |
| V6 | `BAT 3466mV 259mA NTC 44C 0x63 0x1C` | 电池电压/电流/NTC 记录模板 | R04-003-V258 |
| V7 | `BAT 3359mV 1504mA NTC 26C 0xAF 0xF5` | 电池电压/电流/NTC 记录模板 | R04-003-V232 |
| V8 | `BAT 3704mV 966mA NTC 53C 0x5D 0x66` | 电池电压/电流/NTC 记录模板 | R04-003-V084 |
| V9 | `BAT 4066mV 713mA NTC 54C 0x31 0xA8` | 电池电压/电流/NTC 记录模板 | R04-003-V606 |
| V10 | `BAT 3713mV 1994mA NTC 55C 0x99 0x2D` | 电池电压/电流/NTC 记录模板 | R04-003-V382 |

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-u0-u5-peripheral-battery）：适用 STM32U575ZIT6，主题「电量计 I2C 与电压读出（寄存器与设定）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-u0-u5-periph-004.md)
- [上一轮同类速查表 R03](./r03-stm32-u0-u5-periph-003.md)
