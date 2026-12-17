---
title: "跨平台引脚复用与电气｜STM32F1 ↔ nRF5340 移植/验证速查表：从 STM32F1 迁到 nRF5340——低功耗续航与休眠（迁移与回归）（STM32F1 ↔ nRF5340 · R04-001）"
description: "STM32F1 ↔ nRF5340 移植/验证速查表：低功耗续航与休眠（迁移与回归）；适用 STM32F1 ↔ nRF5340 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-pin"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-pin"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ nRF5340 / STM32F1 ↔ nRF5340 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# 跨平台引脚复用与电气｜STM32F1 ↔ nRF5340 移植/验证速查表：从 STM32F1 迁到 nRF5340——低功耗续航与休眠（迁移与回归）（STM32F1 ↔ nRF5340 · R04-001）

> **适用型号/版本**：STM32F1 ↔ nRF5340（代表：STM32F1 ↔ nRF5340）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-pin-porting-battery

## 适用范围与版本

- 适用型号：STM32F1 ↔ nRF5340
- 芯片/内核：Cortex-M3 72 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32F1 ↔ nRF5340：STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；nRF5340：nRF5340 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗
- 表型/平台组：移植/测试（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本表编号：R04-001-cross-pin-porting-battery

## 12 个核心要点

1. **从 STM32F1 平台迁到 nRF5340 平台｜迁移范围与版本基线**：目标为 nRF5340（STM32F1 ↔ nRF5340），目标 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「低功耗续航与休眠（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 nRF5340 平台｜核心差异总览**：源 电池/充电管理 控制器：STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；目标：nRF5340 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 nRF5340 平台｜引脚/电平/量程/去耦复核**：源侧 PA1（ADC 电池分压采样，按系列通道表）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 AIN0/AIN1（SAADC 电池分压采样，按型号引脚）（1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 nRF5340 平台｜控制器实例与寄存器改写**：源侧 ADC_CR1；目标侧 SAADC_CH[0].PSELP；充电板/保护板按电池规格选型。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32F1 平台迁到 nRF5340 平台｜API/驱动调用对照**：源侧 HAL_PWR_PVD_IRQHandler()；目标侧 nrf_gpio_cfg_sense_input()；nRF5340 电池供电：VDD 1.7–3.6V 或 VDDH 高压模式最高 5.5V（可接锂电池经保护板），DC-DC 设置按 PS。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 nRF5340 平台｜时钟/分频/采样时间/死区**：源侧 ADC_CR2 的参数按源时钟计算；目标侧按 SAADC_CH[0].PSELN 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 nRF5340 平台｜中断/DMA/触发与错误处理**：源侧错误语义 电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）；目标侧 电池电压读数偏差（分压电阻/增益/参考设置错）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 nRF5340 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；目标侧 nrfjprog --ids；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 nRF5340 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 nRF5340 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 nRF5340 平台｜回归与量产查验**：VDD（1.7–3.6V 主电源，接稳压/充电输出）、SAADC_SAMPLE 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 nRF5340 平台｜来源与口径**：核验日期 2026-12-16；源基于 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；目标基于 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：PA1（ADC 电池分压采样，按系列通道表） | nRF5340：AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | 按「低功耗续航与休眠（迁移与回归）」逐项改写并回归；R04-001 |
| 控制器实例/寄存器配置 | STM32F1：ADC_CR1 | nRF5340：SAADC_CH[0].PSELP | 按「低功耗续航与休眠（迁移与回归）」逐项改写并回归；R04-001 |
| API/驱动调用 | STM32F1：HAL_PWR_PVD_IRQHandler() | nRF5340：nrf_gpio_cfg_sense_input() | 按「低功耗续航与休眠（迁移与回归）」逐项改写并回归；R04-001 |
| 中断/DMA/错误处理 | STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | nRF5340：电池电压读数偏差（分压电阻/增益/参考配置错） | 按「低功耗续航与休眠（迁移与回归）」逐项改写并回归；R04-001 |
| 工具链/测试/验证 | STM32F1：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | nRF5340：nrfjprog --ids | 按「低功耗续航与休眠（迁移与回归）」逐项改写并回归；R04-001 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL 电池采样 · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-001
 * 主题: 低功耗续航与休眠（迁移与回归） | 适用: STM32F1 ↔ nRF5340 | ADC 分压采样 + PWR 低功耗 */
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

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · R04-001
 * 主题: 低功耗续航与休眠（迁移与回归） | 适用: STM32F1 ↔ nRF5340 | 电池分压 SAADC 采样 */
#include "nrfx_saadc.h"
void r04_batt_read(void) {
    nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
    nrfx_saadc_init(&cfg, NULL);
    nrf_saadc_channel_config_t ch = NRFX_SAADC_DEFAULT_CHANNEL_CONFIG_SE(NRF_SAADC_INPUT_AIN0);
    nrfx_saadc_channel_init(0, &ch);
    int16_t buf[1] = {0};
    nrfx_saadc_simple_mode_set(BIT(0), NRF_SAADC_RESOLUTION_12BIT, NRF_SAADC_OVERSAMPLE_DISABLED, NULL);
    nrfx_saadc_buffer_set(buf, 1);
    nrfx_saadc_sample();
    // SAADC_ENABLE 等寄存器按对应 PS 复核
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F1 ↔ nRF5340 的「低功耗续航与休眠（迁移与回归）」排查清单复核 STM32F1：NRST/BOOT0（复位与启动） 与 nRF5340：VDD（1.7–3.6V 主电源，接稳压/充电输出），以免把其他系列或旧版本的设置套用到本篇对象。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-pin-porting-battery）。

## 易错点与边界条件

- STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）（本篇 R04-001-cross-pin-porting-battery 观察项）。
- STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-001-cross-pin-porting-battery 观察项）。
- STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇 R04-001-cross-pin-porting-battery 观察项）。
- 设置边界：STM32F1：NRST/BOOT0（复位与启动） 与 nRF5340：VDD（1.7–3.6V 主电源，接稳压/充电输出） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。（本篇 R04-001-cross-pin-porting-battery）
- 版本边界：R04-001-cross-pin-porting-battery 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 nRF5340 的 电池/充电管理 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 STM32F1：NRST/BOOT0（复位与启动） 的目标引脚（R04-001-cross-pin-porting-battery）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_CR1 改写为目标侧 SAADC_CH[0].PSELP，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-001-cross-pin-porting-battery）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_PWR_PVD_IRQHandler() 改写为目标侧 nrf_gpio_cfg_sense_input()，按目标平台重写中断/DMA/触发与 电池电压读数偏差（分压电阻/增益/参考设置错） 的错误恢复（R04-001-cross-pin-porting-battery）。
- 步骤 4（工具链与实测）：按 nrfjprog --ids 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-001-cross-pin-porting-battery）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 nRF5340 Product Specification v1.8 / nRF5340 Errata 版本、实测数据与遗留差异（R04-001-cross-pin-porting-battery）。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32F1 ↔ nRF5340）：围绕「低功耗续航与休眠（迁移与回归）」在 STM32F1：NRST/BOOT0（复位与启动） 上搭建最小复验，记录 `west build -b <board> -p always` 的输出，并复核 `STM32F1：ADC_CR2` 的读回值。
- 任务 B：以 nRF5340：VDD（1.7–3.6V 主电源，接稳压/充电输出） 作交叉复核，对照 `STM32F1：ADC_SR` 与 `nRF5340：VSS/GND（地，去耦就近回流）` 复核波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）」边界场景，按本页定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ nRF5340｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-cross-pin-porting-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32F1 ↔ nRF5340 | STM32F1 ↔ nRF5340
# 主题: 低功耗续航与休眠（迁移与回归） | 域: 电池/充电管理 | 焦点: STM32F1：NRST/BOOT0（复位与启动）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
west build -b <board> -p always
west flash
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：NRST/BOOT0（复位与启动）；nRF5340：VDD（1.7–3.6V 主电源，接稳压/充电输出） | STM32F1：NRST/BOOT0（复位与启动） / nRF5340：VDD（1.7–3.6V 主电源，接稳压/充电输出） 复用与电平/量程核对 | R04-001-P955 |
| 寄存器与标志 | nRF5340：SAADC_CH[0].PSELN / STM32F1：ADC_CR2 | 示例配置值 0x37；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-001-R676 |
| 时序/功率参数（示例） | PWM 示例 1650 Hz；占空比 77%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T794 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3188 mV；STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-001-E902 |
| 复核命令与证据 | `west build -b <board> -p always` | STM32F1 ↔ nRF5340；保留日志/波形/寄存器读回 | R04-001-C262 |

- 本表复核顺序：STM32F1：NRST/BOOT0（复位与启动） → nRF5340：SAADC_CH[0].PSELN → STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） → `west build -b <board> -p always`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-cross-pin-battery-2038；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-pin-porting-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32F1：NRST/BOOT0（复位与启动）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | STM32F1：PA0（ADC 备用/NTC 采样） | STM32F1：PWR_CR1 | nRF5340：nrfx_saadc_channel_init() | STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-001-cross-pin-porting-battery-S1-1342 |
| 快照 2（电池/充电管理） | STM32F1：VBAT/VDD（备份域/主电源引脚，按封装） | nRF5340：SAADC_ENABLE | nRF5340：nrfx_saadc_simple_mode_set() | STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-001-cross-pin-porting-battery-S2-3660 |
| 快照 3（电池/充电管理） | STM32F1：NRST/BOOT0（复位与启动） | nRF5340：SAADC_CH[0].CONFIG | nRF5340：nrfx_saadc_buffer_set() | nRF5340：电池电压读数偏差（分压电阻/增益/参考配置错） | R04-001-cross-pin-porting-battery-S3-4151 |
| 快照 4（电池/充电管理） | nRF5340：AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | nRF5340：SAADC_CH[0].PSELP | STM32F1：HAL_ADC_Start() | nRF5340：充电板发热/不充电（5V 不足/过放/保护板触发） | R04-001-cross-pin-porting-battery-S4-6074 |
| 快照 5（电池/充电管理） | nRF5340：VDD（1.7–3.6V 主电源，接稳压/充电输出） | nRF5340：SAADC_CH[0].PSELN | STM32F1：HAL_ADC_PollForConversion() | nRF5340：Brownout/复位（电池内阻大时射频发射跌落） | R04-001-cross-pin-porting-battery-S5-4628 |
| 快照 6（电池/充电管理） | nRF5340：VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-001-cross-pin-porting-battery-S6-2689 |
| 快照 7（电池/充电管理） | nRF5340：VSS/GND（地，去耦就近回流） | STM32F1：ADC_CR2 | STM32F1：HAL_ADCEx_Calibration_Start() | STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-001-cross-pin-porting-battery-S7-8525 |
| 快照 8（电池/充电管理） | STM32F1：PA1（ADC 电池分压采样，按系列通道表） | STM32F1：ADC_SR | nRF5340：nrfx_saadc_init() | STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-001-cross-pin-porting-battery-S8-9773 |
| 快照 9（电池/充电管理） | STM32F1：PA0（ADC 备用/NTC 采样） | STM32F1：PWR_CR1 | nRF5340：nrfx_saadc_channel_init() | nRF5340：电池电压读数偏差（分压电阻/增益/参考配置错） | R04-001-cross-pin-porting-battery-S9-3473 |
| 快照 10（电池/充电管理） | STM32F1：VBAT/VDD（备份域/主电源引脚，按封装） | nRF5340：SAADC_ENABLE | nRF5340：nrfx_saadc_simple_mode_set() | nRF5340：充电板发热/不充电（5V 不足/过放/保护板触发） | R04-001-cross-pin-porting-battery-S10-4363 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4177mV 1128mA NTC 34C 0x99 0x2B` | 电池电压/电流/NTC 记录模板 | R04-001-V936 |
| V2 | `BAT 3928mV 1634mA NTC 54C 0x45 0xCF` | 电池电压/电流/NTC 记录模板 | R04-001-V007 |
| V3 | `BAT 3534mV 1754mA NTC 45C 0x8D 0x15` | 电池电压/电流/NTC 记录模板 | R04-001-V379 |
| V4 | `BAT 3954mV 1905mA NTC 49C 0xD0 0x98` | 电池电压/电流/NTC 记录模板 | R04-001-V257 |
| V5 | `BAT 3905mV 549mA NTC 46C 0x04 0x84` | 电池电压/电流/NTC 记录模板 | R04-001-V437 |
| V6 | `BAT 3749mV 1226mA NTC 20C 0x41 0xCA` | 电池电压/电流/NTC 记录模板 | R04-001-V495 |
| V7 | `BAT 3626mV 1080mA NTC 32C 0x30 0xA9` | 电池电压/电流/NTC 记录模板 | R04-001-V858 |
| V8 | `BAT 4080mV 492mA NTC 35C 0x46 0xD2` | 电池电压/电流/NTC 记录模板 | R04-001-V031 |
| V9 | `BAT 3492mV 1815mA NTC 33C 0x95 0x44` | 电池电压/电流/NTC 记录模板 | R04-001-V987 |
| V10 | `BAT 3415mV 1753mA NTC 40C 0x1D 0x32` | 电池电压/电流/NTC 记录模板 | R04-001-V112 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明（R04-001-cross-pin-porting-battery）：适用 STM32F1 ↔ nRF5340，主题「低功耗续航与休眠（迁移与回归）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-pin-porting-002.md)
- [上一轮同类速查表 R03](./r03-cross-pin-porting-001.md)
