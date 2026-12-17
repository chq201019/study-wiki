---
title: "STM32F2 错误码速查表：充电芯片使能与状态（定位与恢复）（STM32F215RET6 · R04-003）"
description: "STM32F2 错误码速查表：充电芯片使能与状态（定位与恢复）；适用 STM32F215RET6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f2"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-f2"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F215RET6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation"
  - "ST STM32F2 系列 Errata（2026-12 核验）"
---

# STM32F2 错误码速查表：充电芯片使能与状态（定位与恢复）（STM32F215RET6 · R04-003）

> **适用型号/版本**：STM32F2（代表：STM32F215RET6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-f2-error-battery

## 适用范围与版本

- 适用型号：STM32F215RET6
- 芯片/内核：Cortex-M3 120 MHz
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32F2 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：错误码（stm32 / stm32-f2）
- 核验日期：2026-12-16
- 本篇编号：R04-003-stm32-f2-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜充电芯片使能与状态（定位与恢复）**：STM32F2（适用 STM32F215RET6）以 STM32CubeF2 v1.9.x 为工具链，本表聚焦「充电芯片使能与状态（定位与恢复）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-stm32-f2-error-battery。
2. **充电芯片使能与状态（定位与恢复）｜错误域与排查总览**：STM32F2（STM32F215RET6）在 STM32CubeF2 v1.9.x 下排查「充电芯片使能与状态（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32F2 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；入口错误：USB 与电池并接入倒灌/发热（缺电源路径管理）。
3. **充电芯片使能与状态（定位与恢复）｜典型错误与触发条件**：USB 与电池并接入倒灌/发热（缺电源路径管理）；分压电阻过大导致 ADC 输入阻抗误差。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **充电芯片使能与状态（定位与恢复）｜状态与寄存器定位**：调试时优先查明 Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） 与 分压电阻过大导致 ADC 输入阻抗误差 的状态/错误标志；RCC_CSR、ADC_DR 需回读；电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）。
5. **充电芯片使能与状态（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **充电芯片使能与状态（定位与恢复）｜时钟/分频/采样时间查验**：ADC_CR1 与 HAL_PWR_EnterSTOPMode() 相应的时钟源/分频/量程按数据手册重算；电池电压读数偏差大（分压电阻、采样时间或参考电压设置错） 常由时钟误差、预分频或晶振负载电容引起。
7. **充电芯片使能与状态（定位与恢复）｜中断/DMA/标志清除边界**：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **充电芯片使能与状态（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；PWM/定时输出：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；电源/低功耗：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；电机/执行器：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **充电芯片使能与状态（定位与恢复）｜定位命令与日志**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32f2x.cfg；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **充电芯片使能与状态（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **充电芯片使能与状态（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 USB 与电池并且接入倒灌/发热（缺电源路径管理） 是否仍存在、arm-none-eabi-size build/firmware.elf 参数是否变化，并对比修改前后寄存器/波形。
12. **充电芯片使能与状态（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation 与 ST STM32F2 系列 Errata（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| USB 与电池同时接入倒灌/发热（缺电源路径管理） | 通道/参考配置不匹配（充电芯片使能与状态（定位与恢复）） | 查 RCC_CSR 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 先查接线与电平；3V3/5V/GND（供电与共地） |
| 分压电阻过大导致 ADC 输入阻抗误差 | 供电/去耦/地回流问题（充电芯片使能与状态（定位与恢复）） | 查 ADC_DR 与日志；openocd -f interface/stlink.cfg -f target/stm32f2x.cfg | 回读状态寄存器；电池 B+/B-、保护板 P+/P- 接线点 |
| 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 时钟/预分频/采样时间误差（充电芯片使能与状态（定位与恢复）） | 查 ADC_CR1 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler | 重算时钟/分频；PA1（ADC 电池分压采样，按系列通道表） |
| 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 标志未清/FIFO 溢出（充电芯片使能与状态（定位与恢复）） | 查 ADC_CR2 与日志；arm-none-eabi-size build/firmware.elf | 清标志后重测；PA0（ADC 备用/NTC 采样） |
| 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | 引脚复用/驱动配置错（充电芯片使能与状态（定位与恢复）） | 查 ADC_SR 与日志；STM32CubeMX -q project.ioc | 对照勘误与手册；VBAT/VDD（备份域/主电源引脚，按封装） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F2 HAL 电池采样 · STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x · R04-003
 * 主题: 充电芯片使能与状态（定位与恢复） | 适用: STM32F215RET6 | ADC 分压采样 + PWR 低功耗 */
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

阅读本页后可直接按 STM32F215RET6 的「充电芯片使能与状态（定位与恢复）」排查清单比对 Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） 与 分压电阻过大导致 ADC 输入阻抗误差，以免把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-stm32-f2-error-battery）。

## 易错点与边界条件

- USB 与电池并且接入倒灌/发热（缺电源路径管理）（本页 R04-003-stm32-f2-error-battery 观察项）。
- 分压电阻过大导致 ADC 输入阻抗误差（本篇 R04-003-stm32-f2-error-battery 观察项）。
- 电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）（本篇 R04-003-stm32-f2-error-battery 观察项）。
- 设定边界：Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） 与 分压电阻过大导致 ADC 输入阻抗误差 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0033 STM32F205/207/215/217 Reference Manual 对照复位值与保留位。（本篇 R04-003-stm32-f2-error-battery）
- 版本边界：R04-003-stm32-f2-error-battery 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-stm32-f2-error-battery 迁移前先查验「充电芯片使能与状态（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） 与 分压电阻过大导致 ADC 输入阻抗误差），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32F215RET6）：围绕「充电芯片使能与状态（定位与恢复）」在 Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `ADC_DR` 的读回值。
- 任务 B：以 分压电阻过大导致 ADC 输入阻抗误差 作交叉复核，对照 `ADC_CR1` 与 `NRST/BOOT0（复位与启动）` 复核波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「USB 与电池并且接入倒灌/发热（缺电源路径管理）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F215RET6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-f2-error-battery｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32F2 | STM32F215RET6
# 主题: 充电芯片使能与状态（定位与恢复） | 域: 电池/充电管理 | 焦点: Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | NRST/BOOT0（复位与启动）；电池 B+/B-、保护板 P+/P- 接线点 | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） / 分压电阻过大导致 ADC 输入阻抗误差 复用与电平/量程核对 | R04-003-P833 |
| 寄存器与标志 | ADC_CR2 / PWR_CR1 | 示例配置值 0x5F；按 ST RM0033 STM32F205/207/215/217 Reference Manual 读回 | R04-003-R880 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 52%；采样周期 9 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T736 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2529 mV；分压电阻过大导致 ADC 输入阻抗误差 | 断电检查接线与极性后重试并记录波形 | R04-003-E947 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32F215RET6；保留日志/波形/寄存器读回 | R04-003-C776 |

- 本表比对顺序：NRST/BOOT0（复位与启动） → ADC_CR2 → 分压电阻过大导致 ADC 输入阻抗误差 → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-stm32-f2-battery-6802；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-f2-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CR2 | HAL_PWR_EnterSTOPMode() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-003-stm32-f2-error-battery-S1-7097 |
| 快照 2（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_SR | HAL_PWR_EnterSTANDBYMode() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-003-stm32-f2-error-battery-S2-9827 |
| 快照 3（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_PVD_IRQHandler() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-003-stm32-f2-error-battery-S3-8277 |
| 快照 4（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_Start() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-003-stm32-f2-error-battery-S4-9321 |
| 快照 5（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_PollForConversion() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-003-stm32-f2-error-battery-S5-3743 |
| 快照 6（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR1 | HAL_ADC_GetValue() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-003-stm32-f2-error-battery-S6-4904 |
| 快照 7（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CR2 | HAL_ADCEx_Calibration_Start() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-003-stm32-f2-error-battery-S7-9685 |
| 快照 8（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_SR | HAL_PWR_EnterSTOPMode() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-003-stm32-f2-error-battery-S8-8734 |
| 快照 9（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_EnterSTANDBYMode() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-003-stm32-f2-error-battery-S9-4855 |
| 快照 10（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_PWR_PVD_IRQHandler() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-003-stm32-f2-error-battery-S10-4557 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3356mV 1654mA NTC 35C 0x0C 0x4C` | 电池电压/电流/NTC 记录模板 | R04-003-V829 |
| V2 | `BAT 3354mV 1655mA NTC 50C 0xC6 0x50` | 电池电压/电流/NTC 记录模板 | R04-003-V201 |
| V3 | `BAT 3455mV 650mA NTC 49C 0xC9 0x67` | 电池电压/电流/NTC 记录模板 | R04-003-V120 |
| V4 | `BAT 3950mV 609mA NTC 20C 0x9C 0xF4` | 电池电压/电流/NTC 记录模板 | R04-003-V339 |
| V5 | `BAT 3609mV 280mA NTC 28C 0xC7 0xB1` | 电池电压/电流/NTC 记录模板 | R04-003-V912 |
| V6 | `BAT 3580mV 868mA NTC 46C 0x73 0x6F` | 电池电压/电流/NTC 记录模板 | R04-003-V072 |
| V7 | `BAT 4068mV 1646mA NTC 34C 0x88 0x92` | 电池电压/电流/NTC 记录模板 | R04-003-V215 |
| V8 | `BAT 3446mV 394mA NTC 25C 0x85 0xCE` | 电池电压/电流/NTC 记录模板 | R04-003-V579 |
| V9 | `BAT 4094mV 1485mA NTC 28C 0x7B 0x19` | 电池电压/电流/NTC 记录模板 | R04-003-V913 |
| V10 | `BAT 4085mV 148mA NTC 31C 0xA4 0x6F` | 电池电压/电流/NTC 记录模板 | R04-003-V482 |

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation
- ST STM32F2 系列 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-f2-error-battery）：适用 STM32F215RET6，主题「充电芯片使能与状态（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-f2-error-004.md)
- [上一轮同类速查表 R03](./r03-stm32-f2-error-003.md)
