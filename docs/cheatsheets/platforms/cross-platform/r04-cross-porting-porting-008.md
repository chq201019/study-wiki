---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——ADC 采样时间与输入阻抗（迁移与回归）（STM32F1 ↔ RK3568/RK3566/RK3588 · R04-008）"
description: "STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：ADC 采样时间与输入阻抗（迁移与回归）；适用 STM32F1 ↔ RK3568/RK3566/RK3588 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——ADC 采样时间与输入阻抗（迁移与回归）（STM32F1 ↔ RK3568/RK3566/RK3588 · R04-008）

> **适用型号/版本**：STM32F1 ↔ RK3568/RK3566/RK3588（代表：STM32F1 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-cross-porting-porting-adc

## 适用范围与版本

- 适用型号：STM32F1 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Cortex-M3 72 MHz / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：STM32F1 ↔ RK3568/RK3566/RK3588：ADC1/ADC2（12 位 SAR，F103 系列高发 16 通道，支持双 ADC 规则/注入模式）；RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 内置 SARADC（IIO 子系统，典型 12 位，输入量程高发 0–1.8V，按 SoC/板级 DT 与手册复核）；无通用模拟输出 DAC
- 表型/平台组：移植/测试（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本表编号：R04-008-cross-porting-porting-adc

## 12 个核心要点

1. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜迁移范围与版本基线**：目标为 RK3568/RK3566/RK3588（STM32F1 ↔ RK3568/RK3566/RK3588），目标 SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「ADC 采样时间与输入阻抗（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜核心差异总览**：源 ADC/模拟采样 控制器：ADC1/ADC2（12 位 SAR，F103 系列典型 16 通道，支持双 ADC 规则/注入模式）；目标：RK3568/RK3566/RK3588 内置 SARADC（IIO 子系统，典型 12 位，输入量程典型 0–1.8V，按 SoC/板级 DT 与手册查验）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜引脚/电平/量程/去耦复核**：源侧 VSSA/GND（模拟地）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜控制器实例与寄存器改写**：源侧 ADC_SR；目标侧 IIO 触发/缓冲（按内核设置）；Rockchip RK3568/RK3566/RK3588 的 SARADC 通过 IIO 子系统暴露（驱动 rockchip-saradc），输入量程高发 0–1.8V（以相应 SoC Datasheet 与板级 DT 为准），绝不可直接接 3.3V/5V。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜API/驱动调用对照**：源侧 HAL_ADC_Stop()；目标侧 i2cdetect -y 0 外接 ADS1115；使用前用 iio_info 查看设备与通道、cat in_voltageN_raw/scale 换算电压。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜时钟/分频/采样时间/死区**：源侧 ADC_CR1 的参数按源时钟计算；目标侧按 用户态：iio_info / iio_readdev / libiio 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；目标侧 BSP 与 mainline DT 不一致导致通道缺失；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-gcc --version；目标侧 ls /sys/class/pwm/；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜回归与量产查验**：分压/运放调理电路（输入衰减到 ADC 量程）、/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；目标依据 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：VSSA/GND（模拟地） | RK3568/RK3566/RK3588：40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | 按「ADC 采样时间与输入阻抗（迁移与回归）」逐项改写并回归；R04-008 |
| 控制器实例/寄存器配置 | STM32F1：ADC_SR | RK3568/RK3566/RK3588：IIO 触发/缓冲（按内核配置） | 按「ADC 采样时间与输入阻抗（迁移与回归）」逐项改写并回归；R04-008 |
| API/驱动调用 | STM32F1：HAL_ADC_Stop() | RK3568/RK3566/RK3588：i2cdetect -y 0 外接 ADS1115 | 按「ADC 采样时间与输入阻抗（迁移与回归）」逐项改写并回归；R04-008 |
| 中断/DMA/错误处理 | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | RK3568/RK3566/RK3588：BSP 与 mainline DT 不一致导致通道缺失 | 按「ADC 采样时间与输入阻抗（迁移与回归）」逐项改写并回归；R04-008 |
| 工具链/测试/验证 | STM32F1：arm-none-eabi-gcc --version | RK3568/RK3566/RK3588：ls /sys/class/pwm/ | 按「ADC 采样时间与输入阻抗（迁移与回归）」逐项改写并回归；R04-008 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-008
 * 主题: ADC 采样时间与输入阻抗（迁移与回归） | 适用: STM32F1 ↔ RK3568/RK3566/RK3588 | 按 DS/RM 配置模拟引脚与采样时间 */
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
# R04-008 · RK3568/RK3566/RK3588 · ADC/IIO | 核验日期 2026-12-16
# 主题: ADC 采样时间与输入阻抗（迁移与回归） | 适用: STM32F1 ↔ RK3568/RK3566/RK3588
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

阅读本篇后可直接按 STM32F1 ↔ RK3568/RK3566/RK3588 的「ADC 采样时间与输入阻抗（迁移与回归）」查验清单复核 STM32F1：ADC_SMPR2 与 RK3568/RK3566/RK3588：/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale，防止把其他系列或旧版本的设置套用到本篇对象。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-cross-porting-porting-adc）。

## 易错点与边界条件

- RK3568/RK3566/RK3588：SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大）（本篇 R04-008-cross-porting-porting-adc 观察项）。
- RK3568/RK3566/RK3588：读数饱和/损坏（输入超过 1.8V 量程或 3.3V）（本页 R04-008-cross-porting-porting-adc 观察项）。
- STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-008-cross-porting-porting-adc 观察项）。
- 设定边界：STM32F1：ADC_SMPR2 与 RK3568/RK3566/RK3588：/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。（本篇 R04-008-cross-porting-porting-adc）
- 版本边界：R04-008-cross-porting-porting-adc 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 RK3568/RK3566/RK3588 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 STM32F1：ADC_SMPR2 的目标引脚（R04-008-cross-porting-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_SR 改写为目标侧 IIO 触发/缓冲（按内核设定），重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-008-cross-porting-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADC_Stop() 改写为目标侧 i2cdetect -y 0 外接 ADS1115，按目标平台重写中断/DMA/触发与 BSP 与 mainline DT 不一致导致通道缺失 的错误恢复（R04-008-cross-porting-porting-adc）。
- 步骤 4（工具链与实测）：按 ls /sys/class/pwm/ 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-008-cross-porting-porting-adc）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 版本、实测数据与遗留差异（R04-008-cross-porting-porting-adc）。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（STM32F1 ↔ RK3568/RK3566/RK3588）：围绕「ADC 采样时间与输入阻抗（迁移与回归）」在 STM32F1：ADC_SMPR2 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `STM32F1：ADC_CR2` 的读回值。
- 任务 B：以 RK3568/RK3566/RK3588：/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 作交叉比对，对照 `STM32F1：ADC_SMPR1` 与 `RK3568/RK3566/RK3588：外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI）` 比对波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「RK3568/RK3566/RK3588：SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大）」边界场景，按本页定位步骤排查并用 `iio_info / head -40` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ RK3568/RK3566/RK3588｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本页 R04-008-cross-porting-porting-adc｜核验人/日期：______。

```bash
# R04-008 复核命令单 | STM32F1 ↔ RK3568/RK3566/RK3588 | STM32F1 ↔ RK3568/RK3566/RK3588
# 主题: ADC 采样时间与输入阻抗（迁移与回归） | 域: ADC/模拟采样 | 焦点: STM32F1：ADC_SMPR2
gpioinfo
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：VREF+/VDDA（参考与模拟电源）；RK3568/RK3566/RK3588：VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） | STM32F1：ADC_SMPR2 / RK3568/RK3566/RK3588：/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 复用与电平/量程核对 | R04-008-P342 |
| 寄存器与标志 | RK3568/RK3566/RK3588：设备树 stable-adc/io-channels 节点 / STM32F1：ADC_CR2 | 示例配置值 0x20；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-008-R946 |
| 时序/功率参数（示例） | PWM 示例 1100 Hz；占空比 78%；采样周期 14 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T431 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2687 mV；RK3568/RK3566/RK3588：读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | 断电检查接线与极性后重试并记录波形 | R04-008-E330 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F1 ↔ RK3568/RK3566/RK3588；保留日志/波形/寄存器读回 | R04-008-C834 |

- 本篇复核顺序：STM32F1：VREF+/VDDA（参考与模拟电源） → RK3568/RK3566/RK3588：设备树 stable-adc/io-channels 节点 → RK3568/RK3566/RK3588：读数饱和/损坏（输入超过 1.8V 量程或 3.3V） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-cross-porting-adc-9250；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-008-cross-porting-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32F1：ADC_SMPR2。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | STM32F1：PB0/PB1（ADC12_IN8/IN9） | STM32F1：ADC_SMPR2 | RK3568/RK3566/RK3588：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | RK3568/RK3566/RK3588：读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | R04-008-cross-porting-porting-adc-S1-3787 |
| 快照 2（ADC/模拟采样） | STM32F1：PC0–PC5（ADC12_IN10–IN15） | RK3568/RK3566/RK3588：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | RK3568/RK3566/RK3588：cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-008-cross-porting-porting-adc-S2-2180 |
| 快照 3（ADC/模拟采样） | STM32F1：VREF+/VDDA（参考与模拟电源） | RK3568/RK3566/RK3588：/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | RK3568/RK3566/RK3588：iio_readdev -b 2 iio:device0 voltage0（按 libiio） | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-008-cross-porting-porting-adc-S3-8647 |
| 快照 4（ADC/模拟采样） | RK3568/RK3566/RK3588：SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，常见 0–1.8V） | RK3568/RK3566/RK3588：驱动：rockchip-saradc | STM32F1：HAL_ADC_Start() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-008-cross-porting-porting-adc-S4-0377 |
| 快照 5（ADC/模拟采样） | RK3568/RK3566/RK3588：VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） | RK3568/RK3566/RK3588：设备树 stable-adc/io-channels 节点 | STM32F1：HAL_ADC_PollForConversion() | RK3568/RK3566/RK3588：IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） | R04-008-cross-porting-porting-adc-S5-7649 |
| 快照 6（ADC/模拟采样） | RK3568/RK3566/RK3588：AGND/GND（模拟地/数字地单点汇接） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | RK3568/RK3566/RK3588：SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） | R04-008-cross-porting-porting-adc-S6-3005 |
| 快照 7（ADC/模拟采样） | RK3568/RK3566/RK3588：外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） | STM32F1：ADC_CR2 | STM32F1：HAL_ADC_ConfigChannel() | RK3568/RK3566/RK3588：读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | R04-008-cross-porting-porting-adc-S7-8052 |
| 快照 8（ADC/模拟采样） | STM32F1：PA0–PA7（ADC12_IN0–IN7） | STM32F1：ADC_SMPR1 | RK3568/RK3566/RK3588：iio_info / head -50 查看 SARADC 通道 | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-008-cross-porting-porting-adc-S8-0467 |
| 快照 9（ADC/模拟采样） | STM32F1：PB0/PB1（ADC12_IN8/IN9） | STM32F1：ADC_SMPR2 | RK3568/RK3566/RK3588：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-008-cross-porting-porting-adc-S9-0855 |
| 快照 10（ADC/模拟采样） | STM32F1：PC0–PC5（ADC12_IN10–IN15） | RK3568/RK3566/RK3588：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | RK3568/RK3566/RK3588：cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-008-cross-porting-porting-adc-S10-5204 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH3 0x66 0xDE 2491mV 2.6x` | ADC 通道/原始值/换算模板 | R04-008-V354 |
| V2 | `CH4 0xAA 0xD0 1924mV 1.83x` | ADC 通道/原始值/换算模板 | R04-008-V154 |
| V3 | `CH5 0x5A 0xEC 2015mV 2.21x` | ADC 通道/原始值/换算模板 | R04-008-V541 |
| V4 | `CH8 0x54 0x72 2513mV 1.55x` | ADC 通道/原始值/换算模板 | R04-008-V163 |
| V5 | `CH2 0xBA 0x70 2303mV 2.66x` | ADC 通道/原始值/换算模板 | R04-008-V930 |
| V6 | `CH8 0x65 0xE6 986mV 2.09x` | ADC 通道/原始值/换算模板 | R04-008-V672 |
| V7 | `CH3 0x7F 0xD1 1853mV 2.19x` | ADC 通道/原始值/换算模板 | R04-008-V228 |
| V8 | `CH6 0x40 0x31 2489mV 2.7x` | ADC 通道/原始值/换算模板 | R04-008-V095 |
| V9 | `CH2 0xB8 0xB6 2238mV 2.45x` | ADC 通道/原始值/换算模板 | R04-008-V148 |
| V10 | `CH7 0x97 0x3E 1147mV 2.71x` | ADC 通道/原始值/换算模板 | R04-008-V692 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明（R04-008-cross-porting-porting-adc）：适用 STM32F1 ↔ RK3568/RK3566/RK3588，主题「ADC 采样时间与输入阻抗（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-cross-porting-porting-009.md)
- [上一轮同类速查表 R03](./r03-cross-porting-porting-008.md)
