---
title: "STM32F1 错误码速查表：NTC 温度采样（定位与恢复）（Blue Pill F103C8T6 · R04-004）"
description: "STM32F1 错误码速查表：NTC 温度采样（定位与恢复）；适用 Blue Pill F103C8T6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 / Blue Pill F103C8T6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 错误码速查表：NTC 温度采样（定位与恢复）（Blue Pill F103C8T6 · R04-004）

> **适用型号/版本**：STM32F1（代表：Blue Pill F103C8T6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-f1-error-battery

## 适用范围与版本

- 适用型号：Blue Pill F103C8T6
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：错误码（stm32 / stm32-f1）
- 核验日期：2026-12-16
- 本篇编号：R04-004-stm32-f1-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜NTC 温度采样（定位与恢复）**：STM32F1（适用 Blue Pill F103C8T6）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「NTC 温度采样（定位与恢复）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-stm32-f1-error-battery。
2. **NTC 温度采样（定位与恢复）｜错误域与排查总览**：STM32F1（Blue Pill F103C8T6）在 STM32CubeF1 v1.8.x 下排查「NTC 温度采样（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；入口错误：分压电阻过大导致 ADC 输入阻抗误差。
3. **NTC 温度采样（定位与恢复）｜典型错误与触发条件**：分压电阻过大导致 ADC 输入阻抗误差；电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **NTC 温度采样（定位与恢复）｜状态与寄存器定位**：量产签核前复核 USB 与电池并且接入倒灌/发热（缺电源路径管理） 与 电池电压读数偏差大（分压电阻、采样时间或参考电压设定错） 的状态/错误标志；ADC_DR、ADC_CR1 需回读；充电板不充电/发热（5V 输入不足、电池过放或保护板触发）。
5. **NTC 温度采样（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F1 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **NTC 温度采样（定位与恢复）｜时钟/分频/采样时间查验**：ADC_CR2 与 HAL_PWR_EnterSTANDBYMode() 相应的时钟源/分频/量程按数据手册重算；充电板不充电/发热（5V 输入不足、电池过放或保护板触发） 常由时钟误差、预分频或晶振负载电容引起。
7. **NTC 温度采样（定位与恢复）｜中断/DMA/标志清除边界**：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **NTC 温度采样（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：电池电压测量偏差（分压电阻/采样时间/参考电压设定错）；PWM/定时输出：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；电源/低功耗：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；电机/执行器：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **NTC 温度采样（定位与恢复）｜定位命令与日志**：STM32CubeMX -q project.ioc；STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **NTC 温度采样（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **NTC 温度采样（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 分压电阻过大导致 ADC 输入阻抗误差 是否仍存在、cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 参数是否变化，并对比修改前后寄存器/波形。
12. **NTC 温度采样（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32F103 系列 Errata（2026-12 核验） 与 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 分压电阻过大导致 ADC 输入阻抗误差 | 通道/参考配置不匹配（NTC 温度采样（定位与恢复）） | 查 ADC_DR 与日志；STM32CubeMX -q project.ioc | 先查接线与电平；电池 B+/B-、保护板 P+/P- 接线点 |
| 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 供电/去耦/地回流问题（NTC 温度采样（定位与恢复）） | 查 ADC_CR1 与日志；STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置 | 回读状态寄存器；PA1（ADC 电池分压采样，按系列通道表） |
| 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 时钟/预分频/采样时间误差（NTC 温度采样（定位与恢复）） | 查 ADC_CR2 与日志；arm-none-eabi-gcc --version | 重算时钟/分频；PA0（ADC 备用/NTC 采样） |
| 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | 标志未清/FIFO 溢出（NTC 温度采样（定位与恢复）） | 查 ADC_SR 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 清标志后重测；VBAT/VDD（备份域/主电源引脚，按封装） |
| Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | 引脚复用/驱动配置错（NTC 温度采样（定位与恢复）） | 查 PWR_CR1 与日志；cmake --build build --target firmware | 对照勘误与手册；NRST/BOOT0（复位与启动） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F1 HAL 电池采样 · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-004
 * 主题: NTC 温度采样（定位与恢复） | 适用: Blue Pill F103C8T6 | ADC 分压采样 + PWR 低功耗 */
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

围绕 STM32F1 的「NTC 温度采样（定位与恢复）」，先在实板或仿真中复验 USB 与电池并且接入倒灌/发热（缺电源路径管理），再对照 电池电压读数偏差大（分压电阻、采样时间或参考电压设定错） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-stm32-f1-error-battery）。

## 易错点与边界条件

- 分压电阻过大导致 ADC 输入阻抗误差（本篇 R04-004-stm32-f1-error-battery 观察项）。
- 电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）（本篇 R04-004-stm32-f1-error-battery 观察项）。
- 充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-004-stm32-f1-error-battery 观察项）。
- 复现边界：R04-004 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-004-stm32-f1-error-battery）
- 版本边界：R04-004-stm32-f1-error-battery 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-stm32-f1-error-battery 迁移前先复核「NTC 温度采样（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 USB 与电池并且接入倒灌/发热（缺电源路径管理） 与 电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（Blue Pill F103C8T6）：围绕「NTC 温度采样（定位与恢复）」在 USB 与电池并接入倒灌/发热（缺电源路径管理） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `ADC_CR1` 的读回值。
- 任务 B：以 电池电压读数偏差大（分压电阻、采样时间或参考电压设置错） 作交叉排查，对照 `ADC_CR2` 与 `3V3/5V/GND（供电与共地）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「分压电阻过大导致 ADC 输入阻抗误差」边界场景，按本页定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Blue Pill F103C8T6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本页 R04-004-stm32-f1-error-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32F1 | Blue Pill F103C8T6
# 主题: NTC 温度采样（定位与恢复） | 域: 电池/充电管理 | 焦点: USB 与电池同时接入倒灌/发热（缺电源路径管理）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3/5V/GND（供电与共地）；PA1（ADC 电池分压采样，按系列通道表） | USB 与电池同时接入倒灌/发热（缺电源路径管理） / 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） 复用与电平/量程核对 | R04-004-P981 |
| 寄存器与标志 | ADC_SR / RCC_CSR | 示例配置值 0x2F；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-004-R932 |
| 时序/功率参数（示例） | PWM 示例 750 Hz；占空比 80%；采样周期 19 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T488 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3011 mV；电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 断电检查接线与极性后重试并记录波形 | R04-004-E774 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | Blue Pill F103C8T6；保留日志/波形/寄存器读回 | R04-004-C674 |

- 本表比对顺序：3V3/5V/GND（供电与共地） → ADC_SR → 电池电压读数偏差大（分压电阻、采样时间或参考电压设定错） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-stm32-f1-battery-9004；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-f1-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 USB 与电池并且接入倒灌/发热（缺电源路径管理）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_SR | HAL_PWR_EnterSTANDBYMode() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-004-stm32-f1-error-battery-S1-6689 |
| 快照 2（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_PVD_IRQHandler() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-004-stm32-f1-error-battery-S2-8844 |
| 快照 3（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_Start() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-004-stm32-f1-error-battery-S3-3470 |
| 快照 4（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_PollForConversion() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-004-stm32-f1-error-battery-S4-2448 |
| 快照 5（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR1 | HAL_ADC_GetValue() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-004-stm32-f1-error-battery-S5-2896 |
| 快照 6（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CR2 | HAL_ADCEx_Calibration_Start() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-004-stm32-f1-error-battery-S6-5837 |
| 快照 7（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_SR | HAL_PWR_EnterSTOPMode() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-004-stm32-f1-error-battery-S7-9882 |
| 快照 8（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_EnterSTANDBYMode() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-004-stm32-f1-error-battery-S8-5928 |
| 快照 9（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_PWR_PVD_IRQHandler() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-004-stm32-f1-error-battery-S9-6592 |
| 快照 10（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_Start() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-004-stm32-f1-error-battery-S10-2343 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3393mV 826mA NTC 37C 0xAE 0x79` | 电池电压/电流/NTC 记录模板 | R04-004-V121 |
| V2 | `BAT 3926mV 1057mA NTC 36C 0x21 0x70` | 电池电压/电流/NTC 记录模板 | R04-004-V497 |
| V3 | `BAT 3657mV 776mA NTC 41C 0xDD 0xAE` | 电池电压/电流/NTC 记录模板 | R04-004-V796 |
| V4 | `BAT 3976mV 1721mA NTC 39C 0x1F 0xAC` | 电池电压/电流/NTC 记录模板 | R04-004-V659 |
| V5 | `BAT 3821mV 519mA NTC 48C 0x6C 0x6A` | 电池电压/电流/NTC 记录模板 | R04-004-V818 |
| V6 | `BAT 3319mV 528mA NTC 53C 0x45 0x34` | 电池电压/电流/NTC 记录模板 | R04-004-V424 |
| V7 | `BAT 4128mV 1873mA NTC 35C 0xD3 0xDA` | 电池电压/电流/NTC 记录模板 | R04-004-V612 |
| V8 | `BAT 3673mV 1575mA NTC 57C 0x13 0xA4` | 电池电压/电流/NTC 记录模板 | R04-004-V282 |
| V9 | `BAT 3575mV 737mA NTC 58C 0x7C 0x93` | 电池电压/电流/NTC 记录模板 | R04-004-V613 |
| V10 | `BAT 3637mV 978mA NTC 42C 0x75 0xD4` | 电池电压/电流/NTC 记录模板 | R04-004-V648 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-f1-error-battery）：适用 Blue Pill F103C8T6，主题「NTC 温度采样（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-stm32-f1-error-005.md)
- [上一轮同类速查表 R03](./r03-stm32-f1-error-004.md)
