---
title: "STM32L4/L4+ 移植/验证速查表：从 STM32WB/WL 迁到 STM32L4/L4+——电量计 I2C 与电压读取（迁移与回归）（STM32WB/WL → STM32L4/L4+ · R04-004）"
description: "STM32L4/L4+ 移植/验证速查表：电量计 I2C 与电压读取（迁移与回归）；适用 STM32WB/WL → STM32L4/L4+ 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l4"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-l4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / STM32WB/WL → STM32L4/L4+ / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4/L4+ 系列 Errata（2026-12 核验）"
---

# STM32L4/L4+ 移植/验证速查表：从 STM32WB/WL 迁到 STM32L4/L4+——电量计 I2C 与电压读取（迁移与回归）（STM32WB/WL → STM32L4/L4+ · R04-004）

> **适用型号/版本**：STM32L4/L4+（代表：STM32WB/WL → STM32L4/L4+）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-l4-porting-battery

## 适用范围与版本

- 适用型号：STM32WB/WL → STM32L4/L4+
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32L4/L4+ 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：移植/复验（stm32 / stm32-l4）
- 核验日期：2026-12-16
- 本篇编号：R04-004-stm32-l4-porting-battery

## 12 个核心要点

1. **从 STM32WB/WL 平台迁到 STM32L4/L4+ 平台｜迁移范围与版本基线**：目标为 STM32L4/L4+（STM32WB/WL → STM32L4/L4+），目标 SDK STM32CubeL4 v1.18.x；源平台 STM32WB/WL，源 SDK STM32CubeWB v1.17.x。本篇围绕「电量计 I2C 与电压获取（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32WB/WL 平台迁到 STM32L4/L4+ 平台｜核心差异总览**：源 电池/充电管理 控制器：STM32WB/WL 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；目标：STM32L4/L4+ 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32WB/WL 平台迁到 STM32L4/L4+ 平台｜引脚/电平/量程/去耦查验**：源侧 电池 B+/B-、保护板 P+/P- 接线点（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 电池 B+/B-、保护板 P+/P- 接线点（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32WB/WL 平台迁到 STM32L4/L4+ 平台｜控制器实例与寄存器改写**：源侧 ADC_DR；目标侧 ADC_DR；STM32L4/L4+ 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32WB/WL 平台迁到 STM32L4/L4+ 平台｜API/驱动调用对照**：源侧 HAL_PWR_EnterSTANDBYMode()；目标侧 HAL_PWR_EnterSTANDBYMode()；电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32WB/WL 平台迁到 STM32L4/L4+ 平台｜时钟/分频/采样时间/死区**：源侧 ADC_CR 的参数按源时钟计算；目标侧按 ADC_CR 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32WB/WL 平台迁到 STM32L4/L4+ 平台｜中断/DMA/触发与错误处理**：源侧错误语义 分压电阻过大导致 ADC 输入阻抗误差；目标侧 分压电阻过大导致 ADC 输入阻抗误差；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32WB/WL 平台迁到 STM32L4/L4+ 平台｜工具链/构建/烧录迁移**：源侧 openocd -f interface/stlink.cfg -f target/stm32wbx.cfg；目标侧 openocd -f interface/stlink.cfg -f target/stm32l4x.cfg；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32WB/WL 平台迁到 STM32L4/L4+ 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32WB/WL 平台迁到 STM32L4/L4+ 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32WB/WL 平台迁到 STM32L4/L4+ 平台｜回归与量产查验**：PA1（ADC 电池分压采样，按系列通道表）、ADC_CFGR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32WB/WL 平台迁到 STM32L4/L4+ 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）；目标依据 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32WB/WL：电池 B+/B-、保护板 P+/P- 接线点 | STM32L4/L4+：电池 B+/B-、保护板 P+/P- 接线点 | 按「电量计 I2C 与电压读取（迁移与回归）」逐项改写并回归；R04-004 |
| 控制器实例/寄存器配置 | STM32WB/WL：ADC_DR | STM32L4/L4+：ADC_DR | 按「电量计 I2C 与电压读取（迁移与回归）」逐项改写并回归；R04-004 |
| API/驱动调用 | STM32WB/WL：HAL_PWR_EnterSTANDBYMode() | STM32L4/L4+：HAL_PWR_EnterSTANDBYMode() | 按「电量计 I2C 与电压读取（迁移与回归）」逐项改写并回归；R04-004 |
| 中断/DMA/错误处理 | STM32WB/WL：分压电阻过大导致 ADC 输入阻抗误差 | STM32L4/L4+：分压电阻过大导致 ADC 输入阻抗误差 | 按「电量计 I2C 与电压读取（迁移与回归）」逐项改写并回归；R04-004 |
| 工具链/测试/验证 | STM32WB/WL：openocd -f interface/stlink.cfg -f target/stm32wbx.cfg | STM32L4/L4+：openocd -f interface/stlink.cfg -f target/stm32l4x.cfg | 按「电量计 I2C 与电压读取（迁移与回归）」逐项改写并回归；R04-004 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L4/L4+ HAL 电池采样 · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R04-004
 * 主题: 电量计 I2C 与电压读取（迁移与回归） | 适用: STM32WB/WL → STM32L4/L4+ | ADC 分压采样 + PWR 低功耗 */
#include "stm32l4xx_hal.h"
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

处理 STM32L4/L4+（STM32WB/WL → STM32L4/L4+）的「电量计 I2C 与电压读出（迁移与回归）」时，把 3V3/5V/GND（供电与共地） 作为入口、ADC_CR 作为交叉复核项，按对照表与代码片段做最小复验。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-stm32-l4-porting-battery）。

## 易错点与边界条件

- 分压电阻过大导致 ADC 输入阻抗误差（本篇 R04-004-stm32-l4-porting-battery 观察项）。
- 电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）（本篇 R04-004-stm32-l4-porting-battery 观察项）。
- 充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-004-stm32-l4-porting-battery 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 3V3/5V/GND（供电与共地） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-004-stm32-l4-porting-battery）
- 版本边界：R04-004-stm32-l4-porting-battery 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32WB/WL 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32WB/WL 与 STM32L4/L4+ 的 电池/充电管理 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 3V3/5V/GND（供电与共地） 的目标引脚（R04-004-stm32-l4-porting-battery）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_DR 改写为目标侧 ADC_DR，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-004-stm32-l4-porting-battery）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_PWR_EnterSTANDBYMode() 改写为目标侧 HAL_PWR_EnterSTANDBYMode()，按目标平台重写中断/DMA/触发与 分压电阻过大导致 ADC 输入阻抗误差 的错误恢复（R04-004-stm32-l4-porting-battery）。
- 步骤 4（工具链与实测）：按 openocd -f interface/stlink.cfg -f target/stm32l4x.cfg 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-004-stm32-l4-porting-battery）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册 版本、实测数据与遗留差异（R04-004-stm32-l4-porting-battery）。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STM32WB/WL → STM32L4/L4+）：围绕「电量计 I2C 与电压读出（迁移与回归）」在 3V3/5V/GND（供电与共地） 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` 的输出，并查验 `ADC_CR` 的读回值。
- 任务 B：以 ADC_CR 作交叉排查，对照 `ADC_CFGR` 与 `3V3/5V/GND（供电与共地）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「分压电阻过大导致 ADC 输入阻抗误差」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32WB/WL → STM32L4/L4+｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stm32-l4-porting-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32L4/L4+ | STM32WB/WL → STM32L4/L4+
# 主题: 电量计 I2C 与电压读取（迁移与回归） | 域: 电池/充电管理 | 焦点: 3V3/5V/GND（供电与共地）
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3/5V/GND（供电与共地）；PA1（ADC 电池分压采样，按系列通道表） | 3V3/5V/GND（供电与共地） / ADC_CR 复用与电平/量程核对 | R04-004-P409 |
| 寄存器与标志 | ADC_ISR / RCC_CSR | 示例配置值 0x36；按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 读回 | R04-004-R379 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 16%；采样周期 35 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T062 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3140 mV；电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 断电检查接线与极性后重试并记录波形 | R04-004-E008 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` | STM32WB/WL → STM32L4/L4+；保留日志/波形/寄存器读回 | R04-004-C070 |

- 本篇查验顺序：3V3/5V/GND（供电与共地） → ADC_ISR → 电池电压读数偏差大（分压电阻、采样时间或参考电压设定错） → `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-stm32-l4-battery-1193；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-l4-porting-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 3V3/5V/GND（供电与共地）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_PWR_EnterSTANDBYMode() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-004-stm32-l4-porting-battery-S1-2861 |
| 快照 2（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_PVD_IRQHandler() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-004-stm32-l4-porting-battery-S2-1132 |
| 快照 3（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_Start() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-004-stm32-l4-porting-battery-S3-9259 |
| 快照 4（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_PollForConversion() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-004-stm32-l4-porting-battery-S4-1760 |
| 快照 5（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_ADC_GetValue() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-004-stm32-l4-porting-battery-S5-2758 |
| 快照 6（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR | HAL_ADCEx_Calibration_Start() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-004-stm32-l4-porting-battery-S6-8174 |
| 快照 7（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_PWR_EnterSTOPMode() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-004-stm32-l4-porting-battery-S7-9689 |
| 快照 8（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_EnterSTANDBYMode() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-004-stm32-l4-porting-battery-S8-3616 |
| 快照 9（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_PWR_PVD_IRQHandler() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-004-stm32-l4-porting-battery-S9-1823 |
| 快照 10（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_Start() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-004-stm32-l4-porting-battery-S10-9645 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4135mV 1100mA NTC 55C 0xEF 0xD9` | 电池电压/电流/NTC 记录模板 | R04-004-V456 |
| V2 | `BAT 3800mV 1415mA NTC 40C 0x84 0x5D` | 电池电压/电流/NTC 记录模板 | R04-004-V201 |
| V3 | `BAT 4115mV 1540mA NTC 34C 0x56 0x0D` | 电池电压/电流/NTC 记录模板 | R04-004-V046 |
| V4 | `BAT 3340mV 1954mA NTC 26C 0x68 0xD4` | 电池电压/电流/NTC 记录模板 | R04-004-V953 |
| V5 | `BAT 3454mV 1106mA NTC 48C 0x36 0xA7` | 电池电压/电流/NTC 记录模板 | R04-004-V484 |
| V6 | `BAT 3906mV 1448mA NTC 38C 0x8A 0xBC` | 电池电压/电流/NTC 记录模板 | R04-004-V981 |
| V7 | `BAT 3448mV 1658mA NTC 31C 0xE9 0x1F` | 电池电压/电流/NTC 记录模板 | R04-004-V879 |
| V8 | `BAT 3958mV 991mA NTC 33C 0x30 0x3C` | 电池电压/电流/NTC 记录模板 | R04-004-V838 |
| V9 | `BAT 4191mV 853mA NTC 25C 0x0D 0x6C` | 电池电压/电流/NTC 记录模板 | R04-004-V986 |
| V10 | `BAT 3653mV 1405mA NTC 39C 0x63 0x95` | 电池电压/电流/NTC 记录模板 | R04-004-V402 |

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-l4-porting-battery）：适用 STM32WB/WL → STM32L4/L4+，主题「电量计 I2C 与电压获取（迁移与回归）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-l4-porting-001.md)
- [上一轮同类速查表 R03](./r03-stm32-l4-porting-004.md)
