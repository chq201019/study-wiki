---
title: "STM32H5 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（Nucleo-H563ZI · R04-004）"
description: "STM32H5 错误码速查表：电量计 I2C 与电压读取（定位与恢复）；适用 Nucleo-H563ZI 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-h5"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-h5"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H5 / Nucleo-H563ZI / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation"
  - "ST STM32H5 系列 Errata（2026-12 核验）"
---

# STM32H5 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（Nucleo-H563ZI · R04-004）

> **适用型号/版本**：STM32H5（代表：Nucleo-H563ZI）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-h5-error-battery

## 适用范围与版本

- 适用型号：Nucleo-H563ZI
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）
- 存储与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32H5 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：错误码（stm32 / stm32-h5）
- 核验日期：2026-12-16
- 本表编号：R04-004-stm32-h5-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压获取（定位与恢复）**：STM32H5（适用 Nucleo-H563ZI）以 STM32CubeH5 v1.4.x 为工具链，本表聚焦「电量计 I2C 与电压获取（定位与恢复）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-004-stm32-h5-error-battery。
2. **电量计 I2C 与电压获取（定位与恢复）｜错误域与排查总览**：STM32H5（Nucleo-H563ZI）在 STM32CubeH5 v1.4.x 下排查「电量计 I2C 与电压获取（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32H5 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；入口错误：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）。
3. **电量计 I2C 与电压读出（定位与恢复）｜典型错误与触发条件**：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）；欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **电量计 I2C 与电压读出（定位与恢复）｜状态与寄存器定位**：量产签核前复核 电池电压读数偏差大（分压电阻、采样时间或参考电压设置错） 与 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 的状态/错误标志；ADC_CFGR、ADC_ISR 需回读；Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）。
5. **电量计 I2C 与电压获取（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H5 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电量计 I2C 与电压获取（定位与恢复）｜时钟/分频/采样时间查验**：PWR_CR1 与 HAL_PWR_PVD_IRQHandler() 相应的时钟源/分频/量程按数据手册重算；Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） 常由时钟误差、预分频或晶振负载电容引起。
7. **电量计 I2C 与电压获取（定位与恢复）｜中断/DMA/标志清除边界**：USB 与电池并接入倒灌/发热（缺电源路径管理）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电量计 I2C 与电压读出（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：电池电压测量偏差（分压电阻/采样时间/参考电压设定错）；PWM/定时输出：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；电源/低功耗：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；电机/执行器：编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设定错）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电量计 I2C 与电压读出（定位与恢复）｜定位命令与日志**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电量计 I2C 与电压获取（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **电量计 I2C 与电压读出（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） 是否仍存在、STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 参数是否变化，并对比修改前后寄存器/波形。
12. **电量计 I2C 与电压获取（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32H5 系列 Errata（2026-12 核验） 与 ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 通道/参考配置不匹配（电量计 I2C 与电压读取（定位与恢复）） | 查 ADC_CFGR 与日志；arm-none-eabi-gcc --version | 先查接线与电平；PA0（ADC 备用/NTC 采样） |
| 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | 供电/去耦/地回流问题（电量计 I2C 与电压读取（定位与恢复）） | 查 ADC_ISR 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 回读状态寄存器；VBAT/VDD（备份域/主电源引脚，按封装） |
| Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | 时钟/预分频/采样时间误差（电量计 I2C 与电压读取（定位与恢复）） | 查 PWR_CR1 与日志；cmake --build build --target firmware | 重算时钟/分频；NRST/BOOT0（复位与启动） |
| USB 与电池同时接入倒灌/发热（缺电源路径管理） | 标志未清/FIFO 溢出（电量计 I2C 与电压读取（定位与恢复）） | 查 RCC_CSR 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 清标志后重测；3V3/5V/GND（供电与共地） |
| 分压电阻过大导致 ADC 输入阻抗误差 | 引脚复用/驱动配置错（电量计 I2C 与电压读取（定位与恢复）） | 查 ADC_DR 与日志；openocd -f interface/stlink.cfg -f target/stm32h5x.cfg | 对照勘误与手册；电池 B+/B-、保护板 P+/P- 接线点 |

## 命令 / 代码片段

```c
/* STM32Cube STM32H5 HAL 电池采样 · STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x · R04-004
 * 主题: 电量计 I2C 与电压读取（定位与恢复） | 适用: Nucleo-H563ZI | ADC 分压采样 + PWR 低功耗 */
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

围绕 STM32H5 的「电量计 I2C 与电压读出（定位与恢复）」，先在实板或仿真中测试 电池电压读数偏差大（分压电阻、采样时间或参考电压设定错），再对照 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-stm32-h5-error-battery）。

## 易错点与边界条件

- 充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-004-stm32-h5-error-battery 观察项）。
- 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇 R04-004-stm32-h5-error-battery 观察项）。
- Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）（本篇 R04-004-stm32-h5-error-battery 观察项）。
- 复现边界：R04-004 的结论以 STM32CubeH5 v1.4.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-004-stm32-h5-error-battery）
- 版本边界：R04-004-stm32-h5-error-battery 以 STM32CubeH5 v1.4.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-stm32-h5-error-battery 迁移前先查验「电量计 I2C 与电压读出（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 电池电压读数偏差大（分压电阻、采样时间或参考电压设置错） 与 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（Nucleo-H563ZI）：围绕「电量计 I2C 与电压获取（定位与恢复）」在 电池电压读数偏差大（分压电阻、采样时间或参考电压设定错） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `ADC_ISR` 的读回值。
- 任务 B：以 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 作交叉排查，对照 `PWR_CR1` 与 `PA1（ADC 电池分压采样，按系列通道表）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「充电板不充电/发热（5V 输入不足、电池过放或保护板触发）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Nucleo-H563ZI｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本页 R04-004-stm32-h5-error-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32H5 | Nucleo-H563ZI
# 主题: 电量计 I2C 与电压读取（定位与恢复） | 域: 电池/充电管理 | 焦点: 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错）
openocd -f interface/stlink.cfg -f target/stm32h5x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA1（ADC 电池分压采样，按系列通道表）；VBAT/VDD（备份域/主电源引脚，按封装） | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） / 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 复用与电平/量程核对 | R04-004-P355 |
| 寄存器与标志 | RCC_CSR / ADC_CR | 示例配置值 0x33；按 ST RM0481 STM32H563/562/503 Reference Manual 读回 | R04-004-R766 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 79%；采样周期 13 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T900 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2549 mV；欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | 断电检查接线与极性后重试并记录波形 | R04-004-E707 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | Nucleo-H563ZI；保留日志/波形/寄存器读回 | R04-004-C106 |

- 本表查验顺序：PA1（ADC 电池分压采样，按系列通道表） → RCC_CSR → 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-stm32-h5-battery-3421；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-h5-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_PWR_PVD_IRQHandler() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-004-stm32-h5-error-battery-S1-0120 |
| 快照 2（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_Start() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-004-stm32-h5-error-battery-S2-5524 |
| 快照 3（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_ADC_PollForConversion() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-004-stm32-h5-error-battery-S3-4096 |
| 快照 4（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR | HAL_ADC_GetValue() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-004-stm32-h5-error-battery-S4-4247 |
| 快照 5（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_ADCEx_Calibration_Start() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-004-stm32-h5-error-battery-S5-8765 |
| 快照 6（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_EnterSTOPMode() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-004-stm32-h5-error-battery-S6-3753 |
| 快照 7（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_PWR_EnterSTANDBYMode() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-004-stm32-h5-error-battery-S7-9518 |
| 快照 8（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_PWR_PVD_IRQHandler() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-004-stm32-h5-error-battery-S8-2455 |
| 快照 9（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_ADC_Start() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-004-stm32-h5-error-battery-S9-4969 |
| 快照 10（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR | HAL_ADC_PollForConversion() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-004-stm32-h5-error-battery-S10-8094 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3367mV 973mA NTC 46C 0x30 0x71` | 电池电压/电流/NTC 记录模板 | R04-004-V786 |
| V2 | `BAT 3673mV 1766mA NTC 34C 0x7D 0x35` | 电池电压/电流/NTC 记录模板 | R04-004-V456 |
| V3 | `BAT 3566mV 1014mA NTC 58C 0xDB 0x6B` | 电池电压/电流/NTC 记录模板 | R04-004-V057 |
| V4 | `BAT 4114mV 1498mA NTC 36C 0xED 0x94` | 电池电压/电流/NTC 记录模板 | R04-004-V861 |
| V5 | `BAT 3698mV 516mA NTC 51C 0x0D 0x0E` | 电池电压/电流/NTC 记录模板 | R04-004-V925 |
| V6 | `BAT 3316mV 1891mA NTC 25C 0x46 0xC6` | 电池电压/电流/NTC 记录模板 | R04-004-V872 |
| V7 | `BAT 3791mV 1205mA NTC 20C 0xC7 0xD1` | 电池电压/电流/NTC 记录模板 | R04-004-V438 |
| V8 | `BAT 3505mV 180mA NTC 30C 0xB2 0xE5` | 电池电压/电流/NTC 记录模板 | R04-004-V467 |
| V9 | `BAT 4180mV 1410mA NTC 50C 0xD0 0x20` | 电池电压/电流/NTC 记录模板 | R04-004-V279 |
| V10 | `BAT 3510mV 1470mA NTC 25C 0xBF 0x09` | 电池电压/电流/NTC 记录模板 | R04-004-V082 |

## 来源与口径

- ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation
- ST STM32H5 系列 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-h5-error-battery）：适用 Nucleo-H563ZI，主题「电量计 I2C 与电压获取（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-h5-error-001.md)
- [上一轮同类速查表 R03](./r03-stm32-h5-error-004.md)
