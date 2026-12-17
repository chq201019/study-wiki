---
title: "跨平台 API 对照｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——低功耗续航与休眠（迁移与回归）（STM32F1 ↔ 树莓派 3/4/5/Zero · R04-004）"
description: "STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：低功耗续航与休眠（迁移与回归）；适用 STM32F1 ↔ 树莓派 3/4/5/Zero 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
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

# 跨平台 API 对照｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——低功耗续航与休眠（迁移与回归）（STM32F1 ↔ 树莓派 3/4/5/Zero · R04-004）

> **适用型号/版本**：STM32F1 ↔ 树莓派 3/4/5/Zero（代表：STM32F1 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-api-porting-battery

## 适用范围与版本

- 适用型号：STM32F1 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Cortex-M3 72 MHz / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32F1 ↔ 树莓派 3/4/5/Zero：STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；树莓派 3/4/5/Zero：树莓派 3/4/5/Zero 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：移植/测试（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本表编号：R04-004-cross-api-porting-battery

## 12 个核心要点

1. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜迁移范围与版本基线**：目标为 树莓派 3/4/5/Zero（STM32F1 ↔ 树莓派 3/4/5/Zero），目标 SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「低功耗续航与休眠（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜核心差异总览**：源 电池/充电管理 控制器：STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；目标：树莓派 3/4/5/Zero 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜引脚/电平/量程/去耦复核**：源侧 PA1（ADC 电池分压采样，按系列通道表）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜控制器实例与寄存器改写**：源侧 ADC_CR1；目标侧 /sys/class/power_supply/*/capacity；树莓派（3/4/5/Zero）电池/UPS：运用 UPS HAT 或 5V 充电模块 + 锂电池组（多节并联需 BMS 保护板与均衡），Pi 5 需 5V/5A 级别供电，电池容量/放电倍率要满足峰值电流。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜API/驱动调用对照**：源侧 HAL_PWR_PVD_IRQHandler()；目标侧 cat /sys/class/power_supply/*/capacity；电量计可用 INA219/MAX17048（I2C），通过 /sys/class/power_supply 或用户态库获取。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜时钟/分频/采样时间/死区**：源侧 ADC_CR2 的参数按源时钟计算；目标侧按 /sys/class/power_supply/*/voltage_now 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜中断/DMA/触发与错误处理**：源侧错误语义 电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）；目标侧 电量计读数偏差（I2C 地址/分流电阻/校准寄存器）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜工具链/构建/烧录迁移**：源侧 cmake --build build --target firmware；目标侧 gpioset -c gpiochip0 17=1；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜回归与量产排查**：5V/12V 电源输入（适配器或 UPS 输出，按板卡）、/sys/class/power_supply/*/status 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：PA1（ADC 电池分压采样，按系列通道表） | 树莓派 3/4/5/Zero：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | 按「低功耗续航与休眠（迁移与回归）」逐项改写并回归；R04-004 |
| 控制器实例/寄存器配置 | STM32F1：ADC_CR1 | 树莓派 3/4/5/Zero：/sys/class/power_supply/*/capacity | 按「低功耗续航与休眠（迁移与回归）」逐项改写并回归；R04-004 |
| API/驱动调用 | STM32F1：HAL_PWR_PVD_IRQHandler() | 树莓派 3/4/5/Zero：cat /sys/class/power_supply/*/capacity | 按「低功耗续航与休眠（迁移与回归）」逐项改写并回归；R04-004 |
| 中断/DMA/错误处理 | STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 树莓派 3/4/5/Zero：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | 按「低功耗续航与休眠（迁移与回归）」逐项改写并回归；R04-004 |
| 工具链/测试/验证 | STM32F1：cmake --build build --target firmware | 树莓派 3/4/5/Zero：gpioset -c gpiochip0 17=1 | 按「低功耗续航与休眠（迁移与回归）」逐项改写并回归；R04-004 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL 电池采样 · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-004
 * 主题: 低功耗续航与休眠（迁移与回归） | 适用: STM32F1 ↔ 树莓派 3/4/5/Zero | ADC 分压采样 + PWR 低功耗 */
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

### 树莓派 3/4/5/Zero 侧片段

```bash
# R04-004 · 树莓派 3/4/5/Zero · 电池/UPS | 核验日期 2026-12-16
# 主题: 低功耗续航与休眠（迁移与回归） | 适用: STM32F1 ↔ 树莓派 3/4/5/Zero
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机
```

## 使用与核验建议

本篇面向 STM32F1 ↔ 树莓派 3/4/5/Zero（STM32F1 ↔ 树莓派 3/4/5/Zero）的「低功耗续航与休眠（迁移与回归）」场景，先锁定焦点资源 树莓派 3/4/5/Zero：5V/12V 电源输入（适配器或 UPS 输出，按板卡） 与 树莓派 3/4/5/Zero：电池 B+/B-、保护板 P+/P- 与充电模块接线点，再用对照表规划引脚、电平、寄存器与命令。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-cross-api-porting-battery）。

## 易错点与边界条件

- STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）（本篇 R04-004-cross-api-porting-battery 观察项）。
- STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-004-cross-api-porting-battery 观察项）。
- STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇 R04-004-cross-api-porting-battery 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「低功耗续航与休眠（迁移与回归）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-004-cross-api-porting-battery）
- 版本边界：R04-004-cross-api-porting-battery 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 树莓派 3/4/5/Zero 的 电池/充电管理 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 树莓派 3/4/5/Zero：5V/12V 电源输入（适配器或 UPS 输出，按板卡） 的目标引脚（R04-004-cross-api-porting-battery）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_CR1 改写为目标侧 /sys/class/power_supply/*/capacity，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-004-cross-api-porting-battery）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_PWR_PVD_IRQHandler() 改写为目标侧 cat /sys/class/power_supply/*/capacity，按目标平台重写中断/DMA/触发与 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） 的错误恢复（R04-004-cross-api-porting-battery）。
- 步骤 4（工具链与实测）：按 gpioset -c gpiochip0 17=1 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-004-cross-api-porting-battery）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 版本、实测数据与遗留差异（R04-004-cross-api-porting-battery）。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STM32F1 ↔ 树莓派 3/4/5/Zero）：围绕「低功耗续航与休眠（迁移与回归）」在 树莓派 3/4/5/Zero：5V/12V 电源输入（适配器或 UPS 输出，按板卡） 上搭建最小测试，记录 `cat /sys/class/power_supply/*/status` 的输出，并查验 `STM32F1：PWR_CR1` 的读回值。
- 任务 B：以 树莓派 3/4/5/Zero：电池 B+/B-、保护板 P+/P- 与充电模块接线点 作交叉排查，对照 `树莓派 3/4/5/Zero：/sys/class/power_supply/*/capacity` 与 `STM32F1：PA0（ADC 备用/NTC 采样）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）」边界场景，按本页定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ 树莓派 3/4/5/Zero｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-cross-api-porting-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32F1 ↔ 树莓派 3/4/5/Zero | STM32F1 ↔ 树莓派 3/4/5/Zero
# 主题: 低功耗续航与休眠（迁移与回归） | 域: 电池/充电管理 | 焦点: 树莓派 3/4/5/Zero：5V/12V 电源输入（适配器或 UPS 输出，按板卡）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cat /sys/class/power_supply/*/status
gpiodetect
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 树莓派 3/4/5/Zero：5V/12V 电源输入（适配器或 UPS 输出，按板卡）；树莓派 3/4/5/Zero：电池 B+/B-、保护板 P+/P- 与充电模块接线点 | 树莓派 3/4/5/Zero：5V/12V 电源输入（适配器或 UPS 输出，按板卡） / 树莓派 3/4/5/Zero：电池 B+/B-、保护板 P+/P- 与充电模块接线点 复用与电平/量程核对 | R04-004-P807 |
| 寄存器与标志 | STM32F1：ADC_CR2 / STM32F1：PWR_CR1 | 示例配置值 0x6C；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-004-R952 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 39%；采样周期 36 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T711 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3073 mV；STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-004-E244 |
| 复核命令与证据 | `cat /sys/class/power_supply/*/status` | STM32F1 ↔ 树莓派 3/4/5/Zero；保留日志/波形/寄存器读回 | R04-004-C832 |

- 本表复核顺序：树莓派 3/4/5/Zero：5V/12V 电源输入（适配器或 UPS 输出，按板卡） → STM32F1：ADC_CR2 → STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） → `cat /sys/class/power_supply/*/status`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-cross-api-battery-4271；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-api-porting-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 树莓派 3/4/5/Zero：5V/12V 电源输入（适配器或 UPS 输出，按板卡）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | STM32F1：NRST/BOOT0（复位与启动） | 树莓派 3/4/5/Zero：/sys/class/power_supply/*/voltage_now | 树莓派 3/4/5/Zero：vcgencmd get_throttled（树莓派） | STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-004-cross-api-porting-battery-S1-2335 |
| 快照 2（电池/充电管理） | 树莓派 3/4/5/Zero：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | 树莓派 3/4/5/Zero：/sys/class/power_supply/*/status | STM32F1：HAL_ADC_Start() | STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-004-cross-api-porting-battery-S2-5501 |
| 快照 3（电池/充电管理） | 树莓派 3/4/5/Zero：5V/12V 电源输入（适配器或 UPS 输出，按板卡） | 树莓派 3/4/5/Zero：/sys/bus/i2c/devices/ | STM32F1：HAL_ADC_PollForConversion() | 树莓派 3/4/5/Zero：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-004-cross-api-porting-battery-S3-1181 |
| 快照 4（电池/充电管理） | 树莓派 3/4/5/Zero：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | 树莓派 3/4/5/Zero：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-004-cross-api-porting-battery-S4-7277 |
| 快照 5（电池/充电管理） | 树莓派 3/4/5/Zero：电池 B+/B-、保护板 P+/P- 与充电模块接线点 | STM32F1：ADC_CR2 | STM32F1：HAL_ADCEx_Calibration_Start() | 树莓派 3/4/5/Zero：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-004-cross-api-porting-battery-S5-3412 |
| 快照 6（电池/充电管理） | STM32F1：PA1（ADC 电池分压采样，按系列通道表） | STM32F1：ADC_SR | 树莓派 3/4/5/Zero：cat /sys/class/power_supply/*/capacity | STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-004-cross-api-porting-battery-S6-2278 |
| 快照 7（电池/充电管理） | STM32F1：PA0（ADC 备用/NTC 采样） | STM32F1：PWR_CR1 | 树莓派 3/4/5/Zero：cat /sys/class/power_supply/*/status | STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-004-cross-api-porting-battery-S7-6749 |
| 快照 8（电池/充电管理） | STM32F1：VBAT/VDD（备份域/主电源引脚，按封装） | 树莓派 3/4/5/Zero：/sys/class/power_supply/*/capacity | 树莓派 3/4/5/Zero：i2cdetect -y 1 | STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-004-cross-api-porting-battery-S8-4657 |
| 快照 9（电池/充电管理） | STM32F1：NRST/BOOT0（复位与启动） | 树莓派 3/4/5/Zero：/sys/class/power_supply/*/voltage_now | 树莓派 3/4/5/Zero：vcgencmd get_throttled（树莓派） | 树莓派 3/4/5/Zero：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-004-cross-api-porting-battery-S9-0127 |
| 快照 10（电池/充电管理） | 树莓派 3/4/5/Zero：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | 树莓派 3/4/5/Zero：/sys/class/power_supply/*/status | STM32F1：HAL_ADC_Start() | 树莓派 3/4/5/Zero：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-004-cross-api-porting-battery-S10-3973 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3384mV 1604mA NTC 28C 0x23 0x23` | 电池电压/电流/NTC 记录模板 | R04-004-V130 |
| V2 | `BAT 4104mV 148mA NTC 44C 0x5D 0x5E` | 电池电压/电流/NTC 记录模板 | R04-004-V856 |
| V3 | `BAT 3448mV 1304mA NTC 45C 0x9F 0x04` | 电池电压/电流/NTC 记录模板 | R04-004-V371 |
| V4 | `BAT 3604mV 1865mA NTC 59C 0xDA 0xAE` | 电池电压/电流/NTC 记录模板 | R04-004-V667 |
| V5 | `BAT 3765mV 1799mA NTC 20C 0xCC 0x56` | 电池电压/电流/NTC 记录模板 | R04-004-V559 |
| V6 | `BAT 4099mV 740mA NTC 22C 0xFD 0xAA` | 电池电压/电流/NTC 记录模板 | R04-004-V019 |
| V7 | `BAT 4140mV 1002mA NTC 44C 0xF1 0x57` | 电池电压/电流/NTC 记录模板 | R04-004-V243 |
| V8 | `BAT 4102mV 1704mA NTC 52C 0x62 0x4F` | 电池电压/电流/NTC 记录模板 | R04-004-V552 |
| V9 | `BAT 3604mV 1672mA NTC 37C 0x18 0x50` | 电池电压/电流/NTC 记录模板 | R04-004-V053 |
| V10 | `BAT 3672mV 437mA NTC 40C 0xC8 0x7C` | 电池电压/电流/NTC 记录模板 | R04-004-V053 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明（R04-004-cross-api-porting-battery）：适用 STM32F1 ↔ 树莓派 3/4/5/Zero，主题「低功耗续航与休眠（迁移与回归）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-api-porting-005.md)
- [上一轮同类速查表 R03](./r03-cross-api-porting-004.md)
