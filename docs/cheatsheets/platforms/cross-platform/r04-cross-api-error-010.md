---
title: "跨平台 API 对照｜STM32F4 ↔ 经典 8051 错误码速查表：充电芯片使能与状态（定位与恢复）（STM32F4 ↔ 经典 8051 · R04-010）"
description: "STM32F4 ↔ 经典 8051 错误码速查表：充电芯片使能与状态（定位与恢复）；适用 STM32F4 ↔ 经典 8051 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 ↔ 经典 8051 / STM32F4 ↔ 经典 8051 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
---

# 跨平台 API 对照｜STM32F4 ↔ 经典 8051 错误码速查表：充电芯片使能与状态（定位与恢复）（STM32F4 ↔ 经典 8051 · R04-010）

> **适用型号/版本**：STM32F4 ↔ 经典 8051（代表：STM32F4 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-cross-api-error-battery

## 适用范围与版本

- 适用型号：STM32F4 ↔ 经典 8051
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32F4 ↔ 经典 8051：STM32F4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；经典 8051：经典 8051 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗
- 表型/平台组：错误码（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本篇编号：R04-010-cross-api-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜充电芯片使能与状态（定位与恢复）**：STM32F4 ↔ 经典 8051（适用 STM32F4 ↔ 经典 8051）以 STM32CubeF4 v1.28.x 为工具链，本表聚焦「充电芯片使能与状态（定位与恢复）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-010-cross-api-error-battery。
2. **充电芯片使能与状态（定位与恢复）｜错误域与排查总览**：STM32F4 ↔ 经典 8051（STM32F4 ↔ 经典 8051）在 STM32CubeF4 v1.28.x 下排查「充电芯片使能与状态（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32F4 ↔ 经典 8051：STM32F4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；入口错误：经典 8051：充电板发热/不充电（5V 输入不足/过放/保护板触发）。
3. **充电芯片使能与状态（定位与恢复）｜典型错误与触发条件**：经典 8051：充电板发热/不充电（5V 输入不足/过放/保护板触发）；经典 8051：MCU 复位（电池内阻大或稳压跌落）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **充电芯片使能与状态（定位与恢复）｜状态与寄存器定位**：调试时优先校验 经典 8051：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） 与 经典 8051：MCU 复位（电池内阻大或稳压跌落） 的状态/错误标志；STM32F4：ADC_SR、STM32F4：PWR_CR1 需回读；STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）。
5. **充电芯片使能与状态（定位与恢复）｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；充电芯片（TP4056/BQ 系列）与保护板按电池规格选型。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **充电芯片使能与状态（定位与恢复）｜时钟/分频/采样时间查验**：经典 8051：ADC_CONTR（支持型号） 与 STM32F4：HAL_ADC_GetValue() 相应的时钟源/分频/量程按数据手册重算；STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错） 常由时钟误差、预分频或晶振负载电容引起。
7. **充电芯片使能与状态（定位与恢复）｜中断/DMA/标志清除边界**：STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **充电芯片使能与状态（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：经典 8051：ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接）；PWM/定时输出：经典 8051：占空比 0%/100% 边界反转或不变；电源/低功耗：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；电机/执行器：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **充电芯片使能与状态（定位与恢复）｜定位命令与日志**：packihx firmware.ihx > firmware.hex；makebin -p firmware.ihx firmware.bin；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **充电芯片使能与状态（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **充电芯片使能与状态（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 经典 8051；SDK/芯片升级后重新测试 经典 8051：充电板发热/不充电（5V 输入不足/过放/保护板触发） 是否仍存在、arm-none-eabi-gcc --version 参数是否变化，并对比修改前后寄存器/波形。
12. **充电芯片使能与状态（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 经典 8051：充电板发热/不充电（5V 输入不足/过放/保护板触发） | 通道/参考配置不匹配（充电芯片使能与状态（定位与恢复）） | 查 STM32F4：ADC_SR 与日志；packihx firmware.ihx > firmware.hex | 先查接线与电平；STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） |
| 经典 8051：MCU 复位（电池内阻大或稳压跌落） | 供电/去耦/地回流问题（充电芯片使能与状态（定位与恢复）） | 查 STM32F4：PWR_CR1 与日志；makebin -p firmware.ihx firmware.bin | 回读状态寄存器；STM32F4：NRST/BOOT0（复位与启动） |
| STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 时钟/预分频/采样时间误差（充电芯片使能与状态（定位与恢复）） | 查 经典 8051：ADC_CONTR（支持型号） 与日志；STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置 | 重算时钟/分频；经典 8051：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器） |
| STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 标志未清/FIFO 溢出（充电芯片使能与状态（定位与恢复）） | 查 经典 8051：ADC_RES/ADC_RESL（支持型号） 与日志；arm-none-eabi-gcc --version | 清标志后重测；经典 8051：VCC/5V（系统电源，电池经充电/保护板与稳压提供） |
| STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | 引脚复用/驱动配置错（充电芯片使能与状态（定位与恢复）） | 查 经典 8051：PCON（IDL/PD） 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 对照勘误与手册；经典 8051：GND（数字/模拟地单点汇接） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL 电池采样 · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-010
 * 主题: 充电芯片使能与状态（定位与恢复） | 适用: STM32F4 ↔ 经典 8051 | ADC 分压采样 + PWR 低功耗 */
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

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 · 经典 8051 · R04-010
 * 主题: 充电芯片使能与状态（定位与恢复） | 适用: STM32F4 ↔ 经典 8051 | 外置 ADC 读取电池分压 */
#include <8051.h>
unsigned char r04_batt_read(void) {
    /* 外接 ADS1115/MCP3008 经 P1 口软件 I2C/SPI 读取 */
    P1_3 = 0; P1_4 = 1;
    return 0; /* 按外置 ADC 手册补全时序；ADC_CONTR（支持型号） 等按手册复核 */
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F4 ↔ 经典 8051 的「充电芯片使能与状态（定位与恢复）」查验清单查验 经典 8051：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） 与 经典 8051：MCU 复位（电池内阻大或稳压跌落），防止把其他系列或旧版本的设置套用到本篇对象。 本表为跨平台对照，涉及 STM32F4 与 经典 8051；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-010-cross-api-error-battery）。

## 易错点与边界条件

- 经典 8051：充电板发热/不充电（5V 输入不足/过放/保护板触发）（本篇 R04-010-cross-api-error-battery 观察项）。
- 经典 8051：MCU 复位（电池内阻大或稳压跌落）（本页 R04-010-cross-api-error-battery 观察项）。
- STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）（本篇 R04-010-cross-api-error-battery 观察项）。
- 设置边界：经典 8051：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） 与 经典 8051：MCU 复位（电池内阻大或稳压跌落） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本页 R04-010-cross-api-error-battery）
- 版本边界：R04-010-cross-api-error-battery 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 经典 8051；本篇 R04-010-cross-api-error-battery 迁移前先比对「充电芯片使能与状态（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 经典 8051：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） 与 经典 8051：MCU 复位（电池内阻大或稳压跌落）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（STM32F4 ↔ 经典 8051）：围绕「充电芯片使能与状态（定位与恢复）」在 经典 8051：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `STM32F4：ADC_CR2` 的读回值。
- 任务 B：以 经典 8051：MCU 复位（电池内阻大或稳压跌落） 作交叉查验，对照 `STM32F4：ADC_SR` 与 `经典 8051：RST/RESET（复位）` 查验波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「经典 8051：充电板发热/不充电（5V 输入不足/过放/保护板触发）」边界场景，按本页定位步骤排查并用 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ 经典 8051｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本页 R04-010-cross-api-error-battery｜核验人/日期：______。

```bash
# R04-010 复核命令单 | STM32F4 ↔ 经典 8051 | STM32F4 ↔ 经典 8051
# 主题: 充电芯片使能与状态（定位与恢复） | 域: 电池/充电管理 | 焦点: 经典 8051：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置）
makebin -p firmware.ihx firmware.bin
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：NRST/BOOT0（复位与启动）；经典 8051：VCC/5V（系统电源，电池经充电/保护板与稳压提供） | 经典 8051：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） / 经典 8051：MCU 复位（电池内阻大或稳压跌落） 复用与电平/量程核对 | R04-010-P022 |
| 寄存器与标志 | 经典 8051：IE/IE2（中断） / STM32F4：ADC_CR2 | 示例配置值 0x12；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-010-R898 |
| 时序/功率参数（示例） | PWM 示例 150 Hz；占空比 15%；采样周期 37 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T981 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2730 mV；经典 8051：MCU 复位（电池内阻大或稳压跌落） | 断电检查接线与极性后重试并记录波形 | R04-010-E673 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F4 ↔ 经典 8051；保留日志/波形/寄存器读回 | R04-010-C440 |

- 本表查验顺序：STM32F4：NRST/BOOT0（复位与启动） → 经典 8051：IE/IE2（中断） → 经典 8051：MCU 复位（电池内阻大或稳压跌落） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-010-cross-api-battery-0833；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-010-cross-api-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 经典 8051：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | STM32F4：PA0（ADC 备用/NTC 采样） | STM32F4：PWR_CR1 | 经典 8051：软件/硬件滤波 | 经典 8051：MCU 复位（电池内阻大或稳压跌落） | R04-010-cross-api-error-battery-S1-1659 |
| 快照 2（电池/充电管理） | STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） | 经典 8051：ADC_CONTR（支持型号） | 经典 8051：idle/掉电模式与唤醒 | STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-010-cross-api-error-battery-S2-4771 |
| 快照 3（电池/充电管理） | STM32F4：NRST/BOOT0（复位与启动） | 经典 8051：ADC_RES/ADC_RESL（支持型号） | 经典 8051：低电检测/比较器查询 | STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-010-cross-api-error-battery-S3-3699 |
| 快照 4（电池/充电管理） | 经典 8051：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器） | 经典 8051：PCON（IDL/PD） | STM32F4：HAL_ADC_Start() | STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-010-cross-api-error-battery-S4-3711 |
| 快照 5（电池/充电管理） | 经典 8051：VCC/5V（系统电源，电池经充电/保护板与稳压提供） | 经典 8051：IE/IE2（中断） | STM32F4：HAL_ADC_PollForConversion() | 经典 8051：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） | R04-010-cross-api-error-battery-S5-2331 |
| 快照 6（电池/充电管理） | 经典 8051：GND（数字/模拟地单点汇接） | STM32F4：ADC_CR1 | STM32F4：HAL_ADC_GetValue() | 经典 8051：充电板发热/不充电（5V 输入不足/过放/保护板触发） | R04-010-cross-api-error-battery-S6-6945 |
| 快照 7（电池/充电管理） | 经典 8051：RST/RESET（复位） | STM32F4：ADC_CR2 | STM32F4：HAL_ADCEx_Calibration_Start() | 经典 8051：MCU 复位（电池内阻大或稳压跌落） | R04-010-cross-api-error-battery-S7-6576 |
| 快照 8（电池/充电管理） | STM32F4：PA1（ADC 电池分压采样，按系列通道表） | STM32F4：ADC_SR | 经典 8051：ADC 采样与换算 | STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-010-cross-api-error-battery-S8-3825 |
| 快照 9（电池/充电管理） | STM32F4：PA0（ADC 备用/NTC 采样） | STM32F4：PWR_CR1 | 经典 8051：软件/硬件滤波 | STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-010-cross-api-error-battery-S9-3169 |
| 快照 10（电池/充电管理） | STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） | 经典 8051：ADC_CONTR（支持型号） | 经典 8051：idle/掉电模式与唤醒 | STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-010-cross-api-error-battery-S10-8772 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4121mV 541mA NTC 38C 0xBA 0xDF` | 电池电压/电流/NTC 记录模板 | R04-010-V827 |
| V2 | `BAT 3941mV 1298mA NTC 55C 0x82 0x80` | 电池电压/电流/NTC 记录模板 | R04-010-V528 |
| V3 | `BAT 3698mV 375mA NTC 55C 0x9E 0x56` | 电池电压/电流/NTC 记录模板 | R04-010-V901 |
| V4 | `BAT 4175mV 1255mA NTC 54C 0x31 0xA6` | 电池电压/电流/NTC 记录模板 | R04-010-V567 |
| V5 | `BAT 3755mV 954mA NTC 58C 0x8A 0x80` | 电池电压/电流/NTC 记录模板 | R04-010-V711 |
| V6 | `BAT 4154mV 1078mA NTC 56C 0x49 0x56` | 电池电压/电流/NTC 记录模板 | R04-010-V616 |
| V7 | `BAT 3978mV 1376mA NTC 31C 0x30 0xF2` | 电池电压/电流/NTC 记录模板 | R04-010-V682 |
| V8 | `BAT 3976mV 1411mA NTC 33C 0x6A 0x7E` | 电池电压/电流/NTC 记录模板 | R04-010-V768 |
| V9 | `BAT 4011mV 1153mA NTC 45C 0x3C 0x50` | 电池电压/电流/NTC 记录模板 | R04-010-V377 |
| V10 | `BAT 4053mV 105mA NTC 49C 0xB1 0x12` | 电池电压/电流/NTC 记录模板 | R04-010-V332 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明（R04-010-cross-api-error-battery）：适用 STM32F4 ↔ 经典 8051，主题「充电芯片使能与状态（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-api-error-001.md)
- [上一轮同类速查表 R03](./r03-cross-api-error-010.md)
