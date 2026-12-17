---
title: "跨平台 API 对照｜STM32F4 ↔ ATtiny 错误码速查表：电池电压采样与分压（定位与恢复）（STM32F4 ↔ ATtiny · R04-009）"
description: "STM32F4 ↔ ATtiny 错误码速查表：电池电压采样与分压（定位与恢复）；适用 STM32F4 ↔ ATtiny 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-api"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-api"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ ATtiny / STM32F4 ↔ ATtiny / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
---

# 跨平台 API 对照｜STM32F4 ↔ ATtiny 错误码速查表：电池电压采样与分压（定位与恢复）（STM32F4 ↔ ATtiny · R04-009）

> **适用型号/版本**：STM32F4 ↔ ATtiny（代表：STM32F4 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-cross-api-error-battery

## 适用范围与版本

- 适用型号：STM32F4 ↔ ATtiny
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32F4 ↔ ATtiny：STM32F4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；ATtiny：ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：错误码（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本篇编号：R04-009-cross-api-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池电压采样与分压（定位与恢复）**：STM32F4 ↔ ATtiny（适用 STM32F4 ↔ ATtiny）以 STM32CubeF4 v1.28.x 为工具链，本表聚焦「电池电压采样与分压（定位与恢复）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-009-cross-api-error-battery。
2. **电池电压采样与分压（定位与恢复）｜错误域与排查总览**：STM32F4 ↔ ATtiny（STM32F4 ↔ ATtiny）在 STM32CubeF4 v1.28.x 下排查「电池电压采样与分压（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；ATtiny：ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；入口错误：ATtiny：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）。
3. **电池电压采样与分压（定位与恢复）｜典型错误与触发条件**：ATtiny：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）；ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **电池电压采样与分压（定位与恢复）｜状态与寄存器定位**：量产签核前复核 STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 与 ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发） 的状态/错误标志；ATtiny：ADCH、STM32F4：ADC_CR1 需回读；ATtiny：MCU 复位（电池内阻大或 Boost 输出跌落）。
5. **电池电压采样与分压（定位与恢复）｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电池电压采样与分压（定位与恢复）｜时钟/分频/采样时间复核**：STM32F4：ADC_CR2 与 ATtiny：sleep_mode() 相应的时钟源/分频/量程按数据手册重算；ATtiny：MCU 复位（电池内阻大或 Boost 输出跌落） 常由时钟误差、预分频或晶振负载电容引起。
7. **电池电压采样与分压（定位与恢复）｜中断/DMA/标志清除边界**：STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电池电压采样与分压（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ATtiny：ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高）；PWM/定时输出：ATtiny：PWM 频率不对（WGM 模式/预分频/TOP 计算错）；电源/低功耗：ATtiny：睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）；电机/执行器：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电池电压采样与分压（定位与恢复）｜定位命令与日志**：avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电池电压采样与分压（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **电池电压采样与分压（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 ATtiny；SDK/芯片升级后重新测试 ATtiny：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） 是否仍存在、STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置 参数是否变化，并对比修改前后寄存器/波形。
12. **电池电压采样与分压（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列） 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ATtiny：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | 通道/参考配置不匹配（电池电压采样与分压（定位与恢复）） | 查 ATtiny：ADCH 与日志；avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c | 先查接线与电平；ATtiny：GND（数字/模拟地单点汇接） |
| ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发） | 供电/去耦/地回流问题（电池电压采样与分压（定位与恢复）） | 查 STM32F4：ADC_CR1 与日志；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 回读状态寄存器；STM32F4：PA1（ADC 电池分压采样，按系列通道表） |
| ATtiny：MCU 复位（电池内阻大或 Boost 输出跌落） | 时钟/预分频/采样时间误差（电池电压采样与分压（定位与恢复）） | 查 STM32F4：ADC_CR2 与日志；avr-size --format=avr --mcu=attiny85 firmware.elf | 重算时钟/分频；STM32F4：PA0（ADC 备用/NTC 采样） |
| STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 标志未清/FIFO 溢出（电池电压采样与分压（定位与恢复）） | 查 STM32F4：ADC_SR 与日志；STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置 | 清标志后重测；STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） |
| STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 引脚复用/驱动配置错（电池电压采样与分压（定位与恢复）） | 查 STM32F4：PWR_CR1 与日志；arm-none-eabi-gcc --version | 对照勘误与手册；STM32F4：NRST/BOOT0（复位与启动） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL 电池采样 · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-009
 * 主题: 电池电压采样与分压（定位与恢复） | 适用: STM32F4 ↔ ATtiny | ADC 分压采样 + PWR 低功耗 */
#include "stm32f4xx_hal.h"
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
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R04-009
 * 主题: 电池电压采样与分压（定位与恢复） | 适用: STM32F4 ↔ ATtiny */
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

围绕 STM32F4 ↔ ATtiny 的「电池电压采样与分压（定位与恢复）」，先在实板或仿真中测试 STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现），再对照 ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发） 与下方表格完成设定复核。 本篇为跨平台对照，涉及 STM32F4 与 ATtiny；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-009-cross-api-error-battery）。

## 易错点与边界条件

- ATtiny：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）（本页 R04-009-cross-api-error-battery 观察项）。
- ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发）（本篇 R04-009-cross-api-error-battery 观察项）。
- ATtiny：MCU 复位（电池内阻大或 Boost 输出跌落）（本篇 R04-009-cross-api-error-battery 观察项）。
- 复现边界：R04-009 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-009-cross-api-error-battery）
- 版本边界：R04-009-cross-api-error-battery 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 ATtiny；本篇 R04-009-cross-api-error-battery 迁移前先查验「电池电压采样与分压（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 与 ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（STM32F4 ↔ ATtiny）：围绕「电池电压采样与分压（定位与恢复）」在 STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定` 的输出，并比对 `ATtiny：ADCL` 的读回值。
- 任务 B：以 ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发） 作交叉排查，对照 `ATtiny：ADCH` 与 `ATtiny：ADC 通道引脚（如 A0，电池分压采样）` 排查波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「ATtiny：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ ATtiny｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本篇 R04-009-cross-api-error-battery｜核验人/日期：______。

```bash
# R04-009 复核命令单 | STM32F4 ↔ ATtiny | STM32F4 ↔ ATtiny
# 主题: 电池电压采样与分压（定位与恢复） | 域: 电池/充电管理 | 焦点: STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PA1（ADC 电池分压采样，按系列通道表）；STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） | STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） / ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发） 复用与电平/量程核对 | R04-009-P983 |
| 寄存器与标志 | ATtiny：ADMUX / ATtiny：ADCL | 示例配置值 0x18；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-009-R705 |
| 时序/功率参数（示例） | PWM 示例 1000 Hz；占空比 54%；采样周期 5 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T413 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2793 mV；ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-009-E979 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置` | STM32F4 ↔ ATtiny；保留日志/波形/寄存器读回 | R04-009-C984 |

- 本表查验顺序：STM32F4：PA1（ADC 电池分压采样，按系列通道表） → ATtiny：ADMUX → ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发） → `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-009-cross-api-battery-1890；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-009-cross-api-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | ATtiny：VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | STM32F4：ADC_CR1 | STM32F4：HAL_ADC_GetValue() | ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-009-cross-api-error-battery-S1-5417 |
| 快照 2（电池/充电管理） | ATtiny：GND（数字/模拟地单点汇接） | STM32F4：ADC_CR2 | STM32F4：HAL_ADCEx_Calibration_Start() | ATtiny：MCU 复位（电池内阻大或 Boost 输出跌落） | R04-009-cross-api-error-battery-S2-4178 |
| 快照 3（电池/充电管理） | STM32F4：PA1（ADC 电池分压采样，按系列通道表） | STM32F4：ADC_SR | ATtiny：analogRead() | STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-009-cross-api-error-battery-S3-7476 |
| 快照 4（电池/充电管理） | STM32F4：PA0（ADC 备用/NTC 采样） | STM32F4：PWR_CR1 | ATtiny：analogReference() | STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-009-cross-api-error-battery-S4-4725 |
| 快照 5（电池/充电管理） | STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） | ATtiny：ADMUX | ATtiny：set_sleep_mode() | STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-009-cross-api-error-battery-S5-4875 |
| 快照 6（电池/充电管理） | STM32F4：NRST/BOOT0（复位与启动） | ATtiny：ADCSRA | ATtiny：sleep_mode() | ATtiny：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-009-cross-api-error-battery-S6-9393 |
| 快照 7（电池/充电管理） | ATtiny：ADC 通道引脚（如 A0，电池分压采样） | ATtiny：ADCL | STM32F4：HAL_ADC_Start() | ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-009-cross-api-error-battery-S7-8405 |
| 快照 8（电池/充电管理） | ATtiny：AREF/AVCC（参考与模拟电源，加 100nF） | ATtiny：ADCH | STM32F4：HAL_ADC_PollForConversion() | ATtiny：MCU 复位（电池内阻大或 Boost 输出跌落） | R04-009-cross-api-error-battery-S8-9649 |
| 快照 9（电池/充电管理） | ATtiny：VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | STM32F4：ADC_CR1 | STM32F4：HAL_ADC_GetValue() | STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-009-cross-api-error-battery-S9-8909 |
| 快照 10（电池/充电管理） | ATtiny：GND（数字/模拟地单点汇接） | STM32F4：ADC_CR2 | STM32F4：HAL_ADCEx_Calibration_Start() | STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-009-cross-api-error-battery-S10-5056 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3999mV 611mA NTC 54C 0x40 0xFC` | 电池电压/电流/NTC 记录模板 | R04-009-V463 |
| V2 | `BAT 3911mV 854mA NTC 45C 0xF8 0xAC` | 电池电压/电流/NTC 记录模板 | R04-009-V975 |
| V3 | `BAT 3354mV 1685mA NTC 45C 0x4F 0x5B` | 电池电压/电流/NTC 记录模板 | R04-009-V254 |
| V4 | `BAT 4085mV 1685mA NTC 34C 0xFA 0xB8` | 电池电压/电流/NTC 记录模板 | R04-009-V049 |
| V5 | `BAT 4085mV 774mA NTC 54C 0x78 0x8D` | 电池电压/电流/NTC 记录模板 | R04-009-V314 |
| V6 | `BAT 3674mV 334mA NTC 26C 0x37 0x9B` | 电池电压/电流/NTC 记录模板 | R04-009-V164 |
| V7 | `BAT 3834mV 1046mA NTC 56C 0x01 0x7C` | 电池电压/电流/NTC 记录模板 | R04-009-V483 |
| V8 | `BAT 3546mV 1356mA NTC 45C 0xDA 0x05` | 电池电压/电流/NTC 记录模板 | R04-009-V960 |
| V9 | `BAT 3556mV 965mA NTC 31C 0xD6 0xA9` | 电池电压/电流/NTC 记录模板 | R04-009-V331 |
| V10 | `BAT 3365mV 131mA NTC 30C 0xA9 0x79` | 电池电压/电流/NTC 记录模板 | R04-009-V582 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明（R04-009-cross-api-error-battery）：适用 STM32F4 ↔ ATtiny，主题「电池电压采样与分压（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-010（同系列同表型）](./r04-cross-api-error-010.md)
- [上一轮同类速查表 R03](./r03-cross-api-error-009.md)
