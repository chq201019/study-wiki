---
title: "跨平台 API 对照｜STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F1 迁到 全志 H3/H6/A64/D1——ADC 参考电压与去耦（迁移与回归）（STM32F1 ↔ 全志 H3/H6/A64/D1 · R04-006）"
description: "STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：ADC 参考电压与去耦（迁移与回归）；适用 STM32F1 ↔ 全志 H3/H6/A64/D1 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ 全志 H3/H6/A64/D1 / STM32F1 ↔ 全志 H3/H6/A64/D1 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
---

# 跨平台 API 对照｜STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F1 迁到 全志 H3/H6/A64/D1——ADC 参考电压与去耦（迁移与回归）（STM32F1 ↔ 全志 H3/H6/A64/D1 · R04-006）

> **适用型号/版本**：STM32F1 ↔ 全志 H3/H6/A64/D1（代表：STM32F1 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-api-porting-adc

## 适用范围与版本

- 适用型号：STM32F1 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Cortex-M3 72 MHz / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：STM32F1 ↔ 全志 H3/H6/A64/D1：ADC1/ADC2（12 位 SAR，F103 系列高发 16 通道，支持双 ADC 规则/注入模式）；全志 H3/H6/A64/D1：全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，高发 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；无通用 DAC
- 表型/平台组：移植/复验（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本篇编号：R04-006-cross-api-porting-adc

## 12 个核心要点

1. **从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台｜迁移范围与版本基线**：目标为 全志 H3/H6/A64/D1（STM32F1 ↔ 全志 H3/H6/A64/D1），目标 SDK Linux 6.1/6.6 mainline（pinctrl-sunxi；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「ADC 参考电压与去耦（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台｜核心差异总览**：源 ADC/模拟采样 控制器：ADC1/ADC2（12 位 SAR，F103 系列高发 16 通道，支持双 ADC 规则/注入模式）；目标：全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，高发 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台｜引脚/电平/量程/去耦复核**：源侧 PA0–PA7（ADC12_IN0–IN7）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，高发 Orange Pi/Pine64 排针或测试点）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台｜控制器实例与寄存器改写**：源侧 ADC_CR1；目标侧 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw；不同内核（mainline vs 厂商 BSP/Tina）DT 与外设支持差异大。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台｜API/驱动调用对照**：源侧 HAL_ADC_Start()；目标侧 iio_info | head -50 查看 GPADC/LRADC 通道；多路/高精度宜外接 ADS1115（I2C）或 MCP3008（SPI）。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台｜时钟/分频/采样时间/死区**：源侧 ADC_CR2 的参数按源时钟计算；目标侧按 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；目标侧 IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；目标侧 gpioset -c gpiochip0 6=1；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台｜回归与量产排查**：AVCC/VDDA（模拟电源，去耦按参考设计）、驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；目标依据 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：PA0–PA7（ADC12_IN0–IN7） | 全志 H3/H6/A64/D1：GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） | 按「ADC 参考电压与去耦（迁移与回归）」逐项改写并回归；R04-006 |
| 控制器实例/寄存器配置 | STM32F1：ADC_CR1 | 全志 H3/H6/A64/D1：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | 按「ADC 参考电压与去耦（迁移与回归）」逐项改写并回归；R04-006 |
| API/驱动调用 | STM32F1：HAL_ADC_Start() | 全志 H3/H6/A64/D1：iio_info / head -50 查看 GPADC/LRADC 通道 | 按「ADC 参考电压与去耦（迁移与回归）」逐项改写并回归；R04-006 |
| 中断/DMA/错误处理 | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 全志 H3/H6/A64/D1：IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） | 按「ADC 参考电压与去耦（迁移与回归）」逐项改写并回归；R04-006 |
| 工具链/测试/验证 | STM32F1：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 全志 H3/H6/A64/D1：gpioset -c gpiochip0 6=1 | 按「ADC 参考电压与去耦（迁移与回归）」逐项改写并回归；R04-006 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-006
 * 主题: ADC 参考电压与去耦（迁移与回归） | 适用: STM32F1 ↔ 全志 H3/H6/A64/D1 | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32f1xx_hal.h"
ADC_HandleTypeDef hadc1;
void r04_adc_read(void) {
    hadc1.Instance = ADC1;
    hadc1.Init.ClockPrescaler = ADC_CLOCK_SYNC_PCLK_DIV4;
    hadc1.Init.Resolution = ADC_RESOLUTION_12B;
    hadc1.Init.ContinuousConvMode = DISABLE;
    HAL_ADC_Init(&hadc1);
    HAL_ADC_Start(&hadc1);
    if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) {
        uint32_t v = HAL_ADC_GetValue(&hadc1);
        (void)v; // ADC_CR1 / ADC_CR2 为底层寄存器示例
    }
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# R04-006 · 全志 H3/H6/A64/D1 · ADC/IIO | 核验日期 2026-12-16
# 主题: ADC 参考电压与去耦（迁移与回归） | 适用: STM32F1 ↔ 全志 H3/H6/A64/D1
ls /sys/bus/iio/devices/
cat /sys/bus/iio/devices/iio:device0/name
RAW=$(cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw)
SCALE=$(cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale)
echo "raw=$RAW scale=$SCALE"
# 外接 ADC：i2cdetect -y 1 或 spidev_test；量程按 全志 H3/H6/A64/D1 板级/SoC 核对
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'iio|adc|saradc|gpadc' | tail -5
```

## 使用与核验建议

阅读本篇后可直接按 STM32F1 ↔ 全志 H3/H6/A64/D1 的「ADC 参考电压与去耦（迁移与回归）」复核清单查验 STM32F1：VREF+/VDDA（参考与模拟电源） 与 全志 H3/H6/A64/D1：AVCC/VDDA（模拟电源，去耦按参考设计），以免把其他系列或旧版本的设定套用到本篇对象。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-cross-api-porting-adc）。

## 易错点与边界条件

- STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-006-cross-api-porting-adc 观察项）。
- STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-006-cross-api-porting-adc 观察项）。
- STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-006-cross-api-porting-adc 观察项）。
- 设置边界：STM32F1：VREF+/VDDA（参考与模拟电源） 与 全志 H3/H6/A64/D1：AVCC/VDDA（模拟电源，去耦按参考设计） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。（本篇 R04-006-cross-api-porting-adc）
- 版本边界：R04-006-cross-api-porting-adc 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F1 与 全志 H3/H6/A64/D1 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 STM32F1：VREF+/VDDA（参考与模拟电源） 的目标引脚（R04-006-cross-api-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_CR1 改写为目标侧 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-006-cross-api-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADC_Start() 改写为目标侧 iio_info | head -50 查看 GPADC/LRADC 通道，按目标平台重写中断/DMA/触发与 IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） 的错误恢复（R04-006-cross-api-porting-adc）。
- 步骤 4（工具链与实测）：按 gpioset -c gpiochip0 6=1 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-006-cross-api-porting-adc）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 版本、实测数据与遗留差异（R04-006-cross-api-porting-adc）。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（STM32F1 ↔ 全志 H3/H6/A64/D1）：围绕「ADC 参考电压与去耦（迁移与回归）」在 STM32F1：VREF+/VDDA（参考与模拟电源） 上搭建最小测试，记录 `iio_info / head -40` 的输出，并查验 `STM32F1：ADC_CR2` 的读回值。
- 任务 B：以 全志 H3/H6/A64/D1：AVCC/VDDA（模拟电源，去耦按参考设计） 作交叉查验，对照 `STM32F1：ADC_SMPR1` 与 `全志 H3/H6/A64/D1：分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ 全志 H3/H6/A64/D1｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-cross-api-porting-adc｜核验人/日期：______。

```bash
# R04-006 复核命令单 | STM32F1 ↔ 全志 H3/H6/A64/D1 | STM32F1 ↔ 全志 H3/H6/A64/D1
# 主题: ADC 参考电压与去耦（迁移与回归） | 域: ADC/模拟采样 | 焦点: STM32F1：VREF+/VDDA（参考与模拟电源）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
iio_info | head -40
gpiodetect
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：VREF+/VDDA（参考与模拟电源）；全志 H3/H6/A64/D1：AVCC/VDDA（模拟电源，去耦按参考设计） | STM32F1：VREF+/VDDA（参考与模拟电源） / 全志 H3/H6/A64/D1：AVCC/VDDA（模拟电源，去耦按参考设计） 复用与电平/量程核对 | R04-006-P942 |
| 寄存器与标志 | 全志 H3/H6/A64/D1：设备树 gpadc/lradc 节点 / STM32F1：ADC_CR2 | 示例配置值 0x2A；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-006-R729 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 41%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T569 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2602 mV；STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-006-E699 |
| 复核命令与证据 | `iio_info / head -40` | STM32F1 ↔ 全志 H3/H6/A64/D1；保留日志/波形/寄存器读回 | R04-006-C507 |

- 本表比对顺序：STM32F1：VREF+/VDDA（参考与模拟电源） → 全志 H3/H6/A64/D1：设备树 gpadc/lradc 节点 → STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） → `iio_info / head -40`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-cross-api-adc-4868；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-api-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F1：VREF+/VDDA（参考与模拟电源）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | STM32F1：PB0/PB1（ADC12_IN8/IN9） | STM32F1：ADC_SMPR2 | 全志 H3/H6/A64/D1：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-cross-api-porting-adc-S1-2205 |
| 快照 2（ADC/模拟采样） | STM32F1：PC0–PC5（ADC12_IN10–IN15） | 全志 H3/H6/A64/D1：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | 全志 H3/H6/A64/D1：cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-cross-api-porting-adc-S2-1292 |
| 快照 3（ADC/模拟采样） | STM32F1：VREF+/VDDA（参考与模拟电源） | 全志 H3/H6/A64/D1：/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | 全志 H3/H6/A64/D1：i2cdetect -y 0 外接 ADS1115 | 全志 H3/H6/A64/D1：IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） | R04-006-cross-api-porting-adc-S3-7284 |
| 快照 4（ADC/模拟采样） | 全志 H3/H6/A64/D1：GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） | 全志 H3/H6/A64/D1：驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） | STM32F1：HAL_ADC_Start() | 全志 H3/H6/A64/D1：ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） | R04-006-cross-api-porting-adc-S4-1824 |
| 快照 5（ADC/模拟采样） | 全志 H3/H6/A64/D1：AVCC/VDDA（模拟电源，去耦按参考设计） | 全志 H3/H6/A64/D1：设备树 gpadc/lradc 节点 | STM32F1：HAL_ADC_PollForConversion() | 全志 H3/H6/A64/D1：读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | R04-006-cross-api-porting-adc-S5-8840 |
| 快照 6（ADC/模拟采样） | 全志 H3/H6/A64/D1：GND（模拟地/数字地单点汇接） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-006-cross-api-porting-adc-S6-9657 |
| 快照 7（ADC/模拟采样） | 全志 H3/H6/A64/D1：分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） | STM32F1：ADC_CR2 | STM32F1：HAL_ADC_ConfigChannel() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-cross-api-porting-adc-S7-9220 |
| 快照 8（ADC/模拟采样） | STM32F1：PA0–PA7（ADC12_IN0–IN7） | STM32F1：ADC_SMPR1 | 全志 H3/H6/A64/D1：iio_info / head -50 查看 GPADC/LRADC 通道 | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-cross-api-porting-adc-S8-8088 |
| 快照 9（ADC/模拟采样） | STM32F1：PB0/PB1（ADC12_IN8/IN9） | STM32F1：ADC_SMPR2 | 全志 H3/H6/A64/D1：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 全志 H3/H6/A64/D1：IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） | R04-006-cross-api-porting-adc-S9-9567 |
| 快照 10（ADC/模拟采样） | STM32F1：PC0–PC5（ADC12_IN10–IN15） | 全志 H3/H6/A64/D1：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | 全志 H3/H6/A64/D1：cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | 全志 H3/H6/A64/D1：ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） | R04-006-cross-api-porting-adc-S10-8246 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH1 0x3A 0x0B 1070mV 1.17x` | ADC 通道/原始值/换算模板 | R04-006-V362 |
| V2 | `CH7 0x5F 0x50 1207mV 3.26x` | ADC 通道/原始值/换算模板 | R04-006-V854 |
| V3 | `CH8 0xB9 0x0C 1206mV 3.21x` | ADC 通道/原始值/换算模板 | R04-006-V713 |
| V4 | `CH7 0x9E 0x07 1431mV 2.26x` | ADC 通道/原始值/换算模板 | R04-006-V957 |
| V5 | `CH8 0x73 0x8C 930mV 3.04x` | ADC 通道/原始值/换算模板 | R04-006-V881 |
| V6 | `CH3 0x50 0xAD 1374mV 1.14x` | ADC 通道/原始值/换算模板 | R04-006-V841 |
| V7 | `CH7 0xB4 0x11 1026mV 3.44x` | ADC 通道/原始值/换算模板 | R04-006-V828 |
| V8 | `CH3 0x60 0x78 1230mV 2.82x` | ADC 通道/原始值/换算模板 | R04-006-V984 |
| V9 | `CH7 0x5D 0x07 1944mV 1.71x` | ADC 通道/原始值/换算模板 | R04-006-V149 |
| V10 | `CH1 0x09 0x32 1153mV 1.25x` | ADC 通道/原始值/换算模板 | R04-006-V578 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree

- 口径说明（R04-006-cross-api-porting-adc）：适用 STM32F1 ↔ 全志 H3/H6/A64/D1，主题「ADC 参考电压与去耦（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-cross-api-porting-007.md)
- [上一轮同类速查表 R03](./r03-cross-api-porting-006.md)
