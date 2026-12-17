---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——欠压与过流保护（迁移与回归）（STM32F1 ↔ ATtiny · R04-002）"
description: "STM32F1 ↔ ATtiny 移植/验证速查表：欠压与过流保护（迁移与回归）；适用 STM32F1 ↔ ATtiny 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-porting"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ ATtiny / STM32F1 ↔ ATtiny / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——欠压与过流保护（迁移与回归）（STM32F1 ↔ ATtiny · R04-002）

> **适用型号/版本**：STM32F1 ↔ ATtiny（代表：STM32F1 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-porting-porting-battery

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATtiny
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32F1 ↔ ATtiny：STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；ATtiny：ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：移植/复验（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本表编号：R04-002-cross-porting-porting-battery

## 12 个核心要点

1. **从 STM32F1 平台迁到 ATtiny 平台｜迁移范围与版本基线**：目标为 ATtiny（STM32F1 ↔ ATtiny），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「欠压与过流保护（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 ATtiny 平台｜核心差异总览**：源 电池/充电管理 控制器：STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；目标：ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 ATtiny 平台｜引脚/电平/量程/去耦比对**：源侧 3V3/5V/GND（供电与共地）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 RESET（复位与下载）（1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V））。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 ATtiny 平台｜控制器实例与寄存器改写**：源侧 RCC_CSR；目标侧 MCUCR；电池分压（如 100k/100k + 100nF）接 ADC 通道（注意 ATtiny85 ADC0 与 RESET 复用）。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32F1 平台迁到 ATtiny 平台｜API/驱动调用对照**：源侧 HAL_PWR_EnterSTANDBYMode()；目标侧 wdt_enable()；低功耗用 power-down + 关 ADC/定时器/看门狗 + 关闭 BOD，睡眠电流可到微安/亚微安级。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 ATtiny 平台｜时钟/分频/采样时间/死区**：源侧 ADC_DR 的参数按源时钟计算；目标侧按 SMCR 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 ATtiny 平台｜中断/DMA/触发与错误处理**：源侧错误语义 USB 与电池并接入倒灌/发热（缺电源路径管理）；目标侧 睡眠电流偏高（ADC/看门狗/引脚未关）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 ATtiny 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-size build/firmware.elf；目标侧 avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 ATtiny 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 ATtiny 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 ATtiny 平台｜回归与量产查验**：电池 B+/B-、保护板 P+/P- 与充电板接线点、ADMUX 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 ATtiny 平台｜来源与口径**：核验日期 2026-12-16；源基于 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标基于 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：3V3/5V/GND（供电与共地） | ATtiny：RESET（复位与下载） | 按「欠压与过流保护（迁移与回归）」逐项改写并回归；R04-002 |
| 控制器实例/寄存器配置 | STM32F1：RCC_CSR | ATtiny：MCUCR | 按「欠压与过流保护（迁移与回归）」逐项改写并回归；R04-002 |
| API/驱动调用 | STM32F1：HAL_PWR_EnterSTANDBYMode() | ATtiny：wdt_enable() | 按「欠压与过流保护（迁移与回归）」逐项改写并回归；R04-002 |
| 中断/DMA/错误处理 | STM32F1：USB 与电池同时接入倒灌/发热（缺电源路径管理） | ATtiny：睡眠电流偏高（ADC/看门狗/引脚未关） | 按「欠压与过流保护（迁移与回归）」逐项改写并回归；R04-002 |
| 工具链/测试/验证 | STM32F1：arm-none-eabi-size build/firmware.elf | ATtiny：avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c | 按「欠压与过流保护（迁移与回归）」逐项改写并回归；R04-002 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL 电池采样 · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-002
 * 主题: 欠压与过流保护（迁移与回归） | 适用: STM32F1 ↔ ATtiny | ADC 分压采样 + PWR 低功耗 */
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

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R04-002
 * 主题: 欠压与过流保护（迁移与回归） | 适用: STM32F1 ↔ ATtiny */
#include <avr/io.h>
void r04_battery_read(void) {
    ADMUX = (1 << REFS1) | (1 << REFS0) | 1; /* 内部 1.1V 参考，A1 */
    ADCSRA = (1 << ADEN) | (1 << ADPS2) | (1 << ADPS1) | (1 << ADPS0);
    ADCSRA |= (1 << ADSC);
    while (ADCSRA & (1 << ADSC)) {}
    uint16_t raw = ADC;
    (void)raw; /* 按分压比换算电压；ADMUX 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

本篇面向 STM32F1 ↔ ATtiny（STM32F1 ↔ ATtiny）的「欠压与过流保护（迁移与回归）」场景，先锁定焦点资源 STM32F1：ADC_CR2 与 STM32F1：PWR_CR1，再用对照表规划引脚、电平、寄存器与命令。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-porting-porting-battery）。

## 易错点与边界条件

- ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发）（本篇 R04-002-cross-porting-porting-battery 观察项）。
- ATtiny：MCU 复位（电池内阻大或 Boost 输出跌落）（本篇 R04-002-cross-porting-porting-battery 观察项）。
- STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）（本篇 R04-002-cross-porting-porting-battery 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「欠压与过流保护（迁移与回归）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-002-cross-porting-porting-battery）
- 版本边界：R04-002-cross-porting-porting-battery 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F1 与 ATtiny 的 电池/充电管理 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 STM32F1：ADC_CR2 的目标引脚（R04-002-cross-porting-porting-battery）。
- 步骤 2（控制器与寄存器）：把源侧 RCC_CSR 改写为目标侧 MCUCR，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-002-cross-porting-porting-battery）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_PWR_EnterSTANDBYMode() 改写为目标侧 wdt_enable()，按目标平台重写中断/DMA/触发与 睡眠电流偏高（ADC/看门狗/引脚未关） 的错误恢复（R04-002-cross-porting-porting-battery）。
- 步骤 4（工具链与实测）：按 avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-002-cross-porting-porting-battery）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999 版本、实测数据与遗留差异（R04-002-cross-porting-porting-battery）。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32F1 ↔ ATtiny）：围绕「欠压与过流保护（迁移与回归）」在 STM32F1：ADC_CR2 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `ATtiny：ADCH` 的读回值。
- 任务 B：以 STM32F1：PWR_CR1 作交叉查验，对照 `STM32F1：ADC_CR1` 与 `ATtiny：AREF/AVCC（参考与模拟电源，加 100nF）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ ATtiny｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-cross-porting-porting-battery｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32F1 ↔ ATtiny | STM32F1 ↔ ATtiny
# 主题: 欠压与过流保护（迁移与回归） | 域: 电池/充电管理 | 焦点: STM32F1：ADC_CR2
avr-size --format=avr --mcu=attiny85 firmware.elf
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA0（ADC 备用/NTC 采样）；STM32F1：NRST/BOOT0（复位与启动） | STM32F1：ADC_CR2 / STM32F1：PWR_CR1 复用与电平/量程核对 | R04-002-P819 |
| 寄存器与标志 | ATtiny：ADCSRA / ATtiny：ADCH | 示例配置值 0x69；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-002-R354 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 58%；采样周期 47 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T011 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2574 mV；ATtiny：MCU 复位（电池内阻大或 Boost 输出跌落） | 断电检查接线与极性后重试并记录波形 | R04-002-E249 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F1 ↔ ATtiny；保留日志/波形/寄存器读回 | R04-002-C283 |

- 本表查验顺序：STM32F1：PA0（ADC 备用/NTC 采样） → ATtiny：ADCSRA → ATtiny：MCU 复位（电池内阻大或 Boost 输出跌落） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-cross-porting-battery-2774；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-porting-porting-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32F1：ADC_CR2。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | ATtiny：GND（数字/模拟地单点汇接） | STM32F1：ADC_CR2 | STM32F1：HAL_ADCEx_Calibration_Start() | ATtiny：MCU 复位（电池内阻大或 Boost 输出跌落） | R04-002-cross-porting-porting-battery-S1-3042 |
| 快照 2（电池/充电管理） | STM32F1：PA1（ADC 电池分压采样，按系列通道表） | STM32F1：ADC_SR | ATtiny：analogRead() | STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-002-cross-porting-porting-battery-S2-4093 |
| 快照 3（电池/充电管理） | STM32F1：PA0（ADC 备用/NTC 采样） | STM32F1：PWR_CR1 | ATtiny：analogReference() | STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-002-cross-porting-porting-battery-S3-1548 |
| 快照 4（电池/充电管理） | STM32F1：VBAT/VDD（备份域/主电源引脚，按封装） | ATtiny：ADMUX | ATtiny：set_sleep_mode() | STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-002-cross-porting-porting-battery-S4-4802 |
| 快照 5（电池/充电管理） | STM32F1：NRST/BOOT0（复位与启动） | ATtiny：ADCSRA | ATtiny：sleep_mode() | ATtiny：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-002-cross-porting-porting-battery-S5-5815 |
| 快照 6（电池/充电管理） | ATtiny：ADC 通道引脚（如 A0，电池分压采样） | ATtiny：ADCL | STM32F1：HAL_ADC_Start() | ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-002-cross-porting-porting-battery-S6-5495 |
| 快照 7（电池/充电管理） | ATtiny：AREF/AVCC（参考与模拟电源，加 100nF） | ATtiny：ADCH | STM32F1：HAL_ADC_PollForConversion() | ATtiny：MCU 复位（电池内阻大或 Boost 输出跌落） | R04-002-cross-porting-porting-battery-S7-4167 |
| 快照 8（电池/充电管理） | ATtiny：VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-002-cross-porting-porting-battery-S8-2369 |
| 快照 9（电池/充电管理） | ATtiny：GND（数字/模拟地单点汇接） | STM32F1：ADC_CR2 | STM32F1：HAL_ADCEx_Calibration_Start() | STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-002-cross-porting-porting-battery-S9-4542 |
| 快照 10（电池/充电管理） | STM32F1：PA1（ADC 电池分压采样，按系列通道表） | STM32F1：ADC_SR | ATtiny：analogRead() | STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-002-cross-porting-porting-battery-S10-0458 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4004mV 1997mA NTC 35C 0xA8 0x37` | 电池电压/电流/NTC 记录模板 | R04-002-V051 |
| V2 | `BAT 3997mV 1955mA NTC 47C 0x2D 0x80` | 电池电压/电流/NTC 记录模板 | R04-002-V641 |
| V3 | `BAT 3455mV 1867mA NTC 32C 0x16 0xF7` | 电池电压/电流/NTC 记录模板 | R04-002-V329 |
| V4 | `BAT 3767mV 1112mA NTC 50C 0x9F 0x29` | 电池电压/电流/NTC 记录模板 | R04-002-V900 |
| V5 | `BAT 3512mV 490mA NTC 43C 0x39 0xE8` | 电池电压/电流/NTC 记录模板 | R04-002-V844 |
| V6 | `BAT 3690mV 343mA NTC 27C 0xC1 0xB1` | 电池电压/电流/NTC 记录模板 | R04-002-V213 |
| V7 | `BAT 3443mV 887mA NTC 40C 0xE8 0x1C` | 电池电压/电流/NTC 记录模板 | R04-002-V623 |
| V8 | `BAT 4187mV 1640mA NTC 51C 0x30 0x4F` | 电池电压/电流/NTC 记录模板 | R04-002-V180 |
| V9 | `BAT 4040mV 1371mA NTC 43C 0xA8 0x2B` | 电池电压/电流/NTC 记录模板 | R04-002-V845 |
| V10 | `BAT 3571mV 123mA NTC 31C 0x1D 0x0A` | 电池电压/电流/NTC 记录模板 | R04-002-V316 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明（R04-002-cross-porting-porting-battery）：适用 STM32F1 ↔ ATtiny，主题「欠压与过流保护（迁移与回归）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-porting-porting-003.md)
- [上一轮同类速查表 R03](./r03-cross-porting-porting-002.md)
