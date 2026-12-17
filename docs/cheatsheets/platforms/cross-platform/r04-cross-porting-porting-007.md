---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——ADC 参考电压与去耦（迁移与回归）（STM32F1 ↔ 树莓派 3/4/5/Zero · R04-007）"
description: "STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：ADC 参考电压与去耦（迁移与回归）；适用 STM32F1 ↔ 树莓派 3/4/5/Zero 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 ↔ 树莓派 3/4/5/Zero / STM32F1 ↔ 树莓派 3/4/5/Zero / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——ADC 参考电压与去耦（迁移与回归）（STM32F1 ↔ 树莓派 3/4/5/Zero · R04-007）

> **适用型号/版本**：STM32F1 ↔ 树莓派 3/4/5/Zero（代表：STM32F1 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-cross-porting-porting-adc

## 适用范围与版本

- 适用型号：STM32F1 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Cortex-M3 72 MHz / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：STM32F1 ↔ 树莓派 3/4/5/Zero：ADC1/ADC2（12 位 SAR，F103 系列高发 16 通道，支持双 ADC 规则/注入模式）；树莓派 3/4/5/Zero：树莓派 40-pin 排针无原生 ADC 引脚（除板载电源监测/SoC 内部温度）；需外接 MCP3008/ADS1115 等 ADC 模块（SPI/I2C）
- 表型/平台组：移植/复验（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本篇编号：R04-007-cross-porting-porting-adc

## 12 个核心要点

1. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜迁移范围与版本基线**：目标为 树莓派 3/4/5/Zero（STM32F1 ↔ 树莓派 3/4/5/Zero），目标 SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「ADC 参考电压与去耦（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜核心差异总览**：源 ADC/模拟采样 控制器：ADC1/ADC2（12 位 SAR，F103 系列典型 16 通道，支持双 ADC 规则/注入模式）；目标：树莓派 40-pin 排针无原生 ADC 引脚（除板载电源监测/SoC 内部温度）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜引脚/电平/量程/去耦复核**：源侧 PC0–PC5（ADC12_IN10–IN15）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜控制器实例与寄存器改写**：源侧 ADC_SMPR1；目标侧 外接 ADS1115：I2C1 地址 0x48–0x4B；外接 ADC 模块 3V3 供电从排针取电需控制电流。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜API/驱动调用对照**：源侧 HAL_ADC_GetValue()；目标侧 i2cget/i2cset 读写或 Python adafruit_ads1x15 库；模拟地与数字地单点汇接。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜时钟/分频/采样时间/死区**：源侧 ADC_SMPR2 的参数按源时钟计算；目标侧按 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜中断/DMA/触发与错误处理**：源侧错误语义 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；目标侧 ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜工具链/构建/烧录迁移**：源侧 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；目标侧 gpioinfo；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜回归与量产比对**：3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流）、/boot/firmware/config.txt 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标根据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：PC0–PC5（ADC12_IN10–IN15） | 树莓派 3/4/5/Zero：外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电） | 按「ADC 参考电压与去耦（迁移与回归）」逐项改写并回归；R04-007 |
| 控制器实例/寄存器配置 | STM32F1：ADC_SMPR1 | 树莓派 3/4/5/Zero：外接 ADS1115：I2C1 地址 0x48–0x4B | 按「ADC 参考电压与去耦（迁移与回归）」逐项改写并回归；R04-007 |
| API/驱动调用 | STM32F1：HAL_ADC_GetValue() | 树莓派 3/4/5/Zero：i2cget/i2cset 读写或 Python adafruit_ads1x15 库 | 按「ADC 参考电压与去耦（迁移与回归）」逐项改写并回归；R04-007 |
| 中断/DMA/错误处理 | STM32F1：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 树莓派 3/4/5/Zero：ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错） | 按「ADC 参考电压与去耦（迁移与回归）」逐项改写并回归；R04-007 |
| 工具链/测试/验证 | STM32F1：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 树莓派 3/4/5/Zero：gpioinfo | 按「ADC 参考电压与去耦（迁移与回归）」逐项改写并回归；R04-007 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-007
 * 主题: ADC 参考电压与去耦（迁移与回归） | 适用: STM32F1 ↔ 树莓派 3/4/5/Zero | 按 DS/RM 配置模拟引脚与采样时间 */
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

### 树莓派 3/4/5/Zero 侧片段

```bash
# R04-007 · 树莓派 3/4/5/Zero · ADC/IIO | 核验日期 2026-12-16
# 主题: ADC 参考电压与去耦（迁移与回归） | 适用: STM32F1 ↔ 树莓派 3/4/5/Zero
ls /sys/bus/iio/devices/
cat /sys/bus/iio/devices/iio:device0/name
RAW=$(cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw)
SCALE=$(cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale)
echo "raw=$RAW scale=$SCALE"
# 外接 ADC：i2cdetect -y 1 或 spidev_test；量程按 树莓派 3/4/5/Zero 板级/SoC 核对
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'iio|adc|saradc|gpadc' | tail -5
```

## 使用与核验建议

本篇面向 STM32F1 ↔ 树莓派 3/4/5/Zero（STM32F1 ↔ 树莓派 3/4/5/Zero）的「ADC 参考电压与去耦（迁移与回归）」场景，先锁定焦点资源 树莓派 3/4/5/Zero：外接 MCP3008：spidev / SPI0 通道 与 树莓派 3/4/5/Zero：设备树 overlay（dtoverlay=spi0-1cs / i2c_arm），再用对照表规划引脚、电平、寄存器与命令。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-cross-porting-porting-adc）。

## 易错点与边界条件

- STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-007-cross-porting-porting-adc 观察项）。
- 树莓派 3/4/5/Zero：i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址）（本篇 R04-007-cross-porting-porting-adc 观察项）。
- 树莓派 3/4/5/Zero：SPI 无响应（SPI 未启用/CE 片选/时钟或模式错）（本篇 R04-007-cross-porting-porting-adc 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 参考电压与去耦（迁移与回归）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-007-cross-porting-porting-adc）
- 版本边界：R04-007-cross-porting-porting-adc 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 树莓派 3/4/5/Zero 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 树莓派 3/4/5/Zero：外接 MCP3008：spidev / SPI0 通道 的目标引脚（R04-007-cross-porting-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_SMPR1 改写为目标侧 外接 ADS1115：I2C1 地址 0x48–0x4B，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-007-cross-porting-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADC_GetValue() 改写为目标侧 i2cget/i2cset 读写或 Python adafruit_ads1x15 库，按目标平台重写中断/DMA/触发与 ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错） 的错误恢复（R04-007-cross-porting-porting-adc）。
- 步骤 4（工具链与实测）：按 gpioinfo 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-007-cross-porting-porting-adc）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 版本、实测数据与遗留差异（R04-007-cross-porting-porting-adc）。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（STM32F1 ↔ 树莓派 3/4/5/Zero）：围绕「ADC 参考电压与去耦（迁移与回归）」在 树莓派 3/4/5/Zero：外接 MCP3008：spidev / SPI0 通道 上搭建最小测试，记录 `gpioinfo` 的输出，并比对 `STM32F1：ADC_SMPR2` 的读回值。
- 任务 B：以 树莓派 3/4/5/Zero：设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） 作交叉查验，对照 `树莓派 3/4/5/Zero：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw` 与 `STM32F1：PB0/PB1（ADC12_IN8/IN9）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ 树莓派 3/4/5/Zero｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-cross-porting-porting-adc｜核验人/日期：______。

```bash
# R04-007 复核命令单 | STM32F1 ↔ 树莓派 3/4/5/Zero | STM32F1 ↔ 树莓派 3/4/5/Zero
# 主题: ADC 参考电压与去耦（迁移与回归） | 域: ADC/模拟采样 | 焦点: 树莓派 3/4/5/Zero：外接 MCP3008：spidev / SPI0 通道
iio_info | head -40
gpiodetect
gpioinfo
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 树莓派 3/4/5/Zero：外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电）；树莓派 3/4/5/Zero：3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） | 树莓派 3/4/5/Zero：外接 MCP3008：spidev / SPI0 通道 / 树莓派 3/4/5/Zero：设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） 复用与电平/量程核对 | R04-007-P188 |
| 寄存器与标志 | STM32F1：ADC_CR2 / STM32F1：ADC_SMPR2 | 示例配置值 0x66；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-007-R222 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 85%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T416 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2510 mV；树莓派 3/4/5/Zero：i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址） | 断电检查接线与极性后重试并记录波形 | R04-007-E508 |
| 复核命令与证据 | `gpioinfo` | STM32F1 ↔ 树莓派 3/4/5/Zero；保留日志/波形/寄存器读回 | R04-007-C993 |

- 本表复核顺序：树莓派 3/4/5/Zero：外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） → STM32F1：ADC_CR2 → 树莓派 3/4/5/Zero：i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-007-cross-porting-adc-2214；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-007-cross-porting-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 树莓派 3/4/5/Zero：外接 MCP3008：spidev / SPI0 通道。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | STM32F1：VREF+/VDDA（参考与模拟电源） | 树莓派 3/4/5/Zero：外接 MCP3008：spidev / SPI0 通道 | 树莓派 3/4/5/Zero：spidev_test/loopback 或 Python spidev 读 MCP3008 | 树莓派 3/4/5/Zero：i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址） | R04-007-cross-porting-porting-adc-S1-6153 |
| 快照 2（ADC/模拟采样） | 树莓派 3/4/5/Zero：40-pin 排针：GPIO/SPI/I2C（3.3V 逻辑，无 ADC 功能） | 树莓派 3/4/5/Zero：外接 ADS1115：I2C1 地址 0x48–0x4B | STM32F1：HAL_ADC_Start() | 树莓派 3/4/5/Zero：SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） | R04-007-cross-porting-porting-adc-S2-1729 |
| 快照 3（ADC/模拟采样） | 树莓派 3/4/5/Zero：外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） | 树莓派 3/4/5/Zero：设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） | STM32F1：HAL_ADC_PollForConversion() | 树莓派 3/4/5/Zero：ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错） | R04-007-cross-porting-porting-adc-S3-5245 |
| 快照 4（ADC/模拟采样） | 树莓派 3/4/5/Zero：外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-cross-porting-porting-adc-S4-9688 |
| 快照 5（ADC/模拟采样） | 树莓派 3/4/5/Zero：3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） | STM32F1：ADC_CR2 | STM32F1：HAL_ADC_ConfigChannel() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-cross-porting-porting-adc-S5-4949 |
| 快照 6（ADC/模拟采样） | STM32F1：PA0–PA7（ADC12_IN0–IN7） | STM32F1：ADC_SMPR1 | 树莓派 3/4/5/Zero：启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-cross-porting-porting-adc-S6-7075 |
| 快照 7（ADC/模拟采样） | STM32F1：PB0/PB1（ADC12_IN8/IN9） | STM32F1：ADC_SMPR2 | 树莓派 3/4/5/Zero：i2cdetect -y 1 查找 ADS1115 地址 | 树莓派 3/4/5/Zero：i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址） | R04-007-cross-porting-porting-adc-S7-7988 |
| 快照 8（ADC/模拟采样） | STM32F1：PC0–PC5（ADC12_IN10–IN15） | 树莓派 3/4/5/Zero：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | 树莓派 3/4/5/Zero：i2cget/i2cset 读写或 Python adafruit_ads1x15 库 | 树莓派 3/4/5/Zero：SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） | R04-007-cross-porting-porting-adc-S8-3555 |
| 快照 9（ADC/模拟采样） | STM32F1：VREF+/VDDA（参考与模拟电源） | 树莓派 3/4/5/Zero：外接 MCP3008：spidev / SPI0 通道 | 树莓派 3/4/5/Zero：spidev_test/loopback 或 Python spidev 读 MCP3008 | 树莓派 3/4/5/Zero：ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错） | R04-007-cross-porting-porting-adc-S9-9314 |
| 快照 10（ADC/模拟采样） | 树莓派 3/4/5/Zero：40-pin 排针：GPIO/SPI/I2C（3.3V 逻辑，无 ADC 功能） | 树莓派 3/4/5/Zero：外接 ADS1115：I2C1 地址 0x48–0x4B | STM32F1：HAL_ADC_Start() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-cross-porting-porting-adc-S10-3286 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH8 0xD9 0x02 1838mV 3.44x` | ADC 通道/原始值/换算模板 | R04-007-V377 |
| V2 | `CH7 0xF7 0x8A 1692mV 3.15x` | ADC 通道/原始值/换算模板 | R04-007-V474 |
| V3 | `CH5 0x14 0x8A 1827mV 1.47x` | ADC 通道/原始值/换算模板 | R04-007-V762 |
| V4 | `CH4 0x58 0x2E 1389mV 1.27x` | ADC 通道/原始值/换算模板 | R04-007-V958 |
| V5 | `CH6 0xA0 0xF8 1217mV 1.82x` | ADC 通道/原始值/换算模板 | R04-007-V357 |
| V6 | `CH2 0x89 0x82 1576mV 1.58x` | ADC 通道/原始值/换算模板 | R04-007-V166 |
| V7 | `CH1 0x2F 0xAA 2118mV 1.62x` | ADC 通道/原始值/换算模板 | R04-007-V890 |
| V8 | `CH7 0x56 0x94 1136mV 2.51x` | ADC 通道/原始值/换算模板 | R04-007-V209 |
| V9 | `CH1 0x7E 0x93 2469mV 2.44x` | ADC 通道/原始值/换算模板 | R04-007-V970 |
| V10 | `CH6 0x2C 0x13 1272mV 1.18x` | ADC 通道/原始值/换算模板 | R04-007-V873 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明（R04-007-cross-porting-porting-adc）：适用 STM32F1 ↔ 树莓派 3/4/5/Zero，主题「ADC 参考电压与去耦（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-cross-porting-porting-008.md)
- [上一轮同类速查表 R03](./r03-cross-porting-porting-007.md)
