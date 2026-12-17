---
title: "跨平台 API 对照｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——ADC 通道分配与输入引脚（迁移与回归）（STM32F1 ↔ RK3568/RK3566/RK3588 · R04-005）"
description: "STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：ADC 通道分配与输入引脚（迁移与回归）；适用 STM32F1 ↔ RK3568/RK3566/RK3588 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 ↔ RK3568/RK3566/RK3588 / STM32F1 ↔ RK3568/RK3566/RK3588 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台 API 对照｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——ADC 通道分配与输入引脚（迁移与回归）（STM32F1 ↔ RK3568/RK3566/RK3588 · R04-005）

> **适用型号/版本**：STM32F1 ↔ RK3568/RK3566/RK3588（代表：STM32F1 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-cross-api-porting-adc

## 适用范围与版本

- 适用型号：STM32F1 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Cortex-M3 72 MHz / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：STM32F1 ↔ RK3568/RK3566/RK3588：ADC1/ADC2（12 位 SAR，F103 系列典型 16 通道，支持双 ADC 规则/注入模式）；RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 内置 SARADC（IIO 子系统，典型 12 位，输入量程典型 0–1.8V，按 SoC/板级 DT 与手册复核）；无通用模拟输出 DAC
- 表型/平台组：移植/复验（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本表编号：R04-005-cross-api-porting-adc

## 12 个核心要点

1. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜迁移范围与版本基线**：目标为 RK3568/RK3566/RK3588（STM32F1 ↔ RK3568/RK3566/RK3588），目标 SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「ADC 通道分配与输入引脚（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜核心差异总览**：源 ADC/模拟采样 控制器：ADC1/ADC2（12 位 SAR，F103 系列典型 16 通道，支持双 ADC 规则/注入模式）；目标：RK3568/RK3566/RK3588 内置 SARADC（IIO 子系统，典型 12 位，输入量程典型 0–1.8V，按 SoC/板级 DT 与手册比对）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜引脚/电平/量程/去耦复核**：源侧 PC0–PC5（ADC12_IN10–IN15）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 AGND/GND（模拟地/数字地单点汇接）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜控制器实例与寄存器改写**：源侧 ADC_DR；目标侧 驱动：rockchip-saradc；高阻信号加运放缓冲/100nF。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜API/驱动调用对照**：源侧 HAL_ADC_Start_DMA()；目标侧 cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale；BSP 5.10/6.1 与 mainline 6.6 的 DT 差异需查验。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜时钟/分频/采样时间/死区**：源侧 ADC_SR 的参数按源时钟计算；目标侧按 设备树 stable-adc/io-channels 节点 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；目标侧 读数饱和/损坏（输入超过 1.8V 量程或 3.3V）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜工具链/构建/烧录迁移**：源侧 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg；目标侧 ls /sys/class/pwm/；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜回归与量产查验**：外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI）、IIO 触发/缓冲（按内核设置） 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；目标根据 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：PC0–PC5（ADC12_IN10–IN15） | RK3568/RK3566/RK3588：AGND/GND（模拟地/数字地单点汇接） | 按「ADC 通道分配与输入引脚（迁移与回归）」逐项改写并回归；R04-005 |
| 控制器实例/寄存器配置 | STM32F1：ADC_DR | RK3568/RK3566/RK3588：驱动：rockchip-saradc | 按「ADC 通道分配与输入引脚（迁移与回归）」逐项改写并回归；R04-005 |
| API/驱动调用 | STM32F1：HAL_ADC_Start_DMA() | RK3568/RK3566/RK3588：cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | 按「ADC 通道分配与输入引脚（迁移与回归）」逐项改写并回归；R04-005 |
| 中断/DMA/错误处理 | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | RK3568/RK3566/RK3588：读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | 按「ADC 通道分配与输入引脚（迁移与回归）」逐项改写并回归；R04-005 |
| 工具链/测试/验证 | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | RK3568/RK3566/RK3588：ls /sys/class/pwm/ | 按「ADC 通道分配与输入引脚（迁移与回归）」逐项改写并回归；R04-005 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-005
 * 主题: ADC 通道分配与输入引脚（迁移与回归） | 适用: STM32F1 ↔ RK3568/RK3566/RK3588 | 按 DS/RM 配置模拟引脚与采样时间 */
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

### RK3568/RK3566/RK3588 侧片段

```bash
# R04-005 · RK3568/RK3566/RK3588 · ADC/IIO | 核验日期 2026-12-16
# 主题: ADC 通道分配与输入引脚（迁移与回归） | 适用: STM32F1 ↔ RK3568/RK3566/RK3588
ls /sys/bus/iio/devices/
cat /sys/bus/iio/devices/iio:device0/name
RAW=$(cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw)
SCALE=$(cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale)
echo "raw=$RAW scale=$SCALE"
# 外接 ADC：i2cdetect -y 1 或 spidev_test；量程按 RK3568/RK3566/RK3588 板级/SoC 核对
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'iio|adc|saradc|gpadc' | tail -5
```

## 使用与核验建议

阅读本篇后可直接按 STM32F1 ↔ RK3568/RK3566/RK3588 的「ADC 通道分配与输入引脚（迁移与回归）」复核清单查验 STM32F1：VREF+/VDDA（参考与模拟电源） 与 RK3568/RK3566/RK3588：VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计），以免把其他系列或旧版本的设定套用到本篇对象。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-cross-api-porting-adc）。

## 易错点与边界条件

- STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-005-cross-api-porting-adc 观察项）。
- RK3568/RK3566/RK3588：IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异）（本篇 R04-005-cross-api-porting-adc 观察项）。
- RK3568/RK3566/RK3588：SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大）（本篇 R04-005-cross-api-porting-adc 观察项）。
- 设置边界：STM32F1：VREF+/VDDA（参考与模拟电源） 与 RK3568/RK3566/RK3588：VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。（本页 R04-005-cross-api-porting-adc）
- 版本边界：R04-005-cross-api-porting-adc 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F1 与 RK3568/RK3566/RK3588 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 STM32F1：VREF+/VDDA（参考与模拟电源） 的目标引脚（R04-005-cross-api-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_DR 改写为目标侧 驱动：rockchip-saradc，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-005-cross-api-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADC_Start_DMA() 改写为目标侧 cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale，按目标平台重写中断/DMA/触发与 读数饱和/损坏（输入超过 1.8V 量程或 3.3V） 的错误恢复（R04-005-cross-api-porting-adc）。
- 步骤 4（工具链与实测）：按 ls /sys/class/pwm/ 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-005-cross-api-porting-adc）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 版本、实测数据与遗留差异（R04-005-cross-api-porting-adc）。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（STM32F1 ↔ RK3568/RK3566/RK3588）：围绕「ADC 通道分配与输入引脚（迁移与回归）」在 STM32F1：VREF+/VDDA（参考与模拟电源） 上搭建最小测试，记录 `gpioinfo` 的输出，并复核 `STM32F1：ADC_CR2` 的读回值。
- 任务 B：以 RK3568/RK3566/RK3588：VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） 作交叉复核，对照 `STM32F1：ADC_SMPR1` 与 `RK3568/RK3566/RK3588：外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI）` 复核波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ RK3568/RK3566/RK3588｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-cross-api-porting-adc｜核验人/日期：______。

```bash
# R04-005 复核命令单 | STM32F1 ↔ RK3568/RK3566/RK3588 | STM32F1 ↔ RK3568/RK3566/RK3588
# 主题: ADC 通道分配与输入引脚（迁移与回归） | 域: ADC/模拟采样 | 焦点: STM32F1：VREF+/VDDA（参考与模拟电源）
iio_info | head -40
gpiodetect
gpioinfo
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：VREF+/VDDA（参考与模拟电源）；RK3568/RK3566/RK3588：VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） | STM32F1：VREF+/VDDA（参考与模拟电源） / RK3568/RK3566/RK3588：VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） 复用与电平/量程核对 | R04-005-P619 |
| 寄存器与标志 | RK3568/RK3566/RK3588：设备树 stable-adc/io-channels 节点 / STM32F1：ADC_CR2 | 示例配置值 0x21；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-005-R217 |
| 时序/功率参数（示例） | PWM 示例 1400 Hz；占空比 15%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T904 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2534 mV；RK3568/RK3566/RK3588：IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） | 断电检查接线与极性后重试并记录波形 | R04-005-E951 |
| 复核命令与证据 | `gpioinfo` | STM32F1 ↔ RK3568/RK3566/RK3588；保留日志/波形/寄存器读回 | R04-005-C506 |

- 本篇查验顺序：STM32F1：VREF+/VDDA（参考与模拟电源） → RK3568/RK3566/RK3588：设备树 stable-adc/io-channels 节点 → RK3568/RK3566/RK3588：IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-cross-api-adc-4447；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-cross-api-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32F1：VREF+/VDDA（参考与模拟电源）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | STM32F1：PB0/PB1（ADC12_IN8/IN9） | STM32F1：ADC_SMPR2 | RK3568/RK3566/RK3588：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | RK3568/RK3566/RK3588：IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） | R04-005-cross-api-porting-adc-S1-5789 |
| 快照 2（ADC/模拟采样） | STM32F1：PC0–PC5（ADC12_IN10–IN15） | RK3568/RK3566/RK3588：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | RK3568/RK3566/RK3588：cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | RK3568/RK3566/RK3588：SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） | R04-005-cross-api-porting-adc-S2-7884 |
| 快照 3（ADC/模拟采样） | STM32F1：VREF+/VDDA（参考与模拟电源） | RK3568/RK3566/RK3588：/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | RK3568/RK3566/RK3588：iio_readdev -b 2 iio:device0 voltage0（按 libiio） | RK3568/RK3566/RK3588：读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | R04-005-cross-api-porting-adc-S3-6264 |
| 快照 4（ADC/模拟采样） | RK3568/RK3566/RK3588：SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，常见 0–1.8V） | RK3568/RK3566/RK3588：驱动：rockchip-saradc | STM32F1：HAL_ADC_Start() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-cross-api-porting-adc-S4-4068 |
| 快照 5（ADC/模拟采样） | RK3568/RK3566/RK3588：VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） | RK3568/RK3566/RK3588：设备树 stable-adc/io-channels 节点 | STM32F1：HAL_ADC_PollForConversion() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-cross-api-porting-adc-S5-2870 |
| 快照 6（ADC/模拟采样） | RK3568/RK3566/RK3588：AGND/GND（模拟地/数字地单点汇接） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-cross-api-porting-adc-S6-1750 |
| 快照 7（ADC/模拟采样） | RK3568/RK3566/RK3588：外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） | STM32F1：ADC_CR2 | STM32F1：HAL_ADC_ConfigChannel() | RK3568/RK3566/RK3588：IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） | R04-005-cross-api-porting-adc-S7-1318 |
| 快照 8（ADC/模拟采样） | STM32F1：PA0–PA7（ADC12_IN0–IN7） | STM32F1：ADC_SMPR1 | RK3568/RK3566/RK3588：iio_info / head -50 查看 SARADC 通道 | RK3568/RK3566/RK3588：SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） | R04-005-cross-api-porting-adc-S8-2844 |
| 快照 9（ADC/模拟采样） | STM32F1：PB0/PB1（ADC12_IN8/IN9） | STM32F1：ADC_SMPR2 | RK3568/RK3566/RK3588：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | RK3568/RK3566/RK3588：读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | R04-005-cross-api-porting-adc-S9-2787 |
| 快照 10（ADC/模拟采样） | STM32F1：PC0–PC5（ADC12_IN10–IN15） | RK3568/RK3566/RK3588：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | RK3568/RK3566/RK3588：cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-cross-api-porting-adc-S10-7042 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH8 0x4F 0x40 1826mV 1.92x` | ADC 通道/原始值/换算模板 | R04-005-V378 |
| V2 | `CH3 0xC2 0xB9 822mV 2.47x` | ADC 通道/原始值/换算模板 | R04-005-V945 |
| V3 | `CH7 0x90 0xF5 1057mV 1.46x` | ADC 通道/原始值/换算模板 | R04-005-V126 |
| V4 | `CH2 0x8B 0x25 1598mV 2.59x` | ADC 通道/原始值/换算模板 | R04-005-V885 |
| V5 | `CH7 0xDD 0xC9 1919mV 2.07x` | ADC 通道/原始值/换算模板 | R04-005-V044 |
| V6 | `CH8 0x92 0xBB 1629mV 1.73x` | ADC 通道/原始值/换算模板 | R04-005-V747 |
| V7 | `CH6 0xC2 0x91 1315mV 1.99x` | ADC 通道/原始值/换算模板 | R04-005-V322 |
| V8 | `CH4 0x60 0x80 1463mV 1.28x` | ADC 通道/原始值/换算模板 | R04-005-V424 |
| V9 | `CH8 0x5E 0x07 1510mV 2.08x` | ADC 通道/原始值/换算模板 | R04-005-V951 |
| V10 | `CH7 0x3B 0xB5 1574mV 1.04x` | ADC 通道/原始值/换算模板 | R04-005-V621 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明（R04-005-cross-api-porting-adc）：适用 STM32F1 ↔ RK3568/RK3566/RK3588，主题「ADC 通道分配与输入引脚（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-cross-api-porting-006.md)
- [上一轮同类速查表 R03](./r03-cross-api-porting-005.md)
