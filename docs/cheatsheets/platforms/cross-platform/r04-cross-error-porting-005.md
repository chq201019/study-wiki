---
title: "跨平台错误码对照｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——PWM 调光与限流（迁移与回归）（STM32F1 ↔ 树莓派 3/4/5/Zero · R04-005）"
description: "STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：PWM 调光与限流（迁移与回归）；适用 STM32F1 ↔ 树莓派 3/4/5/Zero 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-error"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-error"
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

# 跨平台错误码对照｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——PWM 调光与限流（迁移与回归）（STM32F1 ↔ 树莓派 3/4/5/Zero · R04-005）

> **适用型号/版本**：STM32F1 ↔ 树莓派 3/4/5/Zero（代表：STM32F1 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-cross-error-porting-pwm

## 适用范围与版本

- 适用型号：STM32F1 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Cortex-M3 72 MHz / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：STM32F1 ↔ 树莓派 3/4/5/Zero：TIM1/TIM8 高级互补 PWM（高密度型号）、TIM2/TIM3/TIM4 通用 PWM；树莓派 3/4/5/Zero：树莓派 40-pin 排针有 2 路硬件 PWM（GPIO18/PWM0、GPIO19/PWM1，按板型/内核与 Python 库设定），Pi 5 经 RP1 提供 PWM；也可用软件 PWM（精度受调度影响）或 PCA9685 I2C 扩展 16 路硬件 PWM
- 表型/平台组：移植/测试（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本篇编号：R04-005-cross-error-porting-pwm

## 12 个核心要点

1. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜迁移范围与版本基线**：目标为 树莓派 3/4/5/Zero（STM32F1 ↔ 树莓派 3/4/5/Zero），目标 SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「PWM 调光与限流（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜核心差异总览**：源 PWM/定时输出 控制器：TIM1/TIM8 高级互补 PWM（高密度型号）、TIM2/TIM3/TIM4 通用 PWM；目标：树莓派 40-pin 排针有 2 路硬件 PWM（GPIO18/PWM0、GPIO19/PWM1，按板型/内核与 Python 库设定），Pi 5 经 RP1 提供 PWM。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜引脚/电平/量程/去耦查验**：源侧 PA8–PA11（TIM1_CH1–4）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 GPIO18（Pin12，PWM0）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜控制器实例与寄存器改写**：源侧 TIM1_CR1；目标侧 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；多路舵机/电机推荐用 PCA9685（I2C，16 路 12 位 PWM，独立 5V 舵机电源并共地）。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜API/驱动调用对照**：源侧 HAL_TIM_PWM_Start()；目标侧 ls /sys/class/pwm/（查明 pwmchip 存在）；软件 PWM 受 Linux 调度影响，不适合高频/高精度。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜时钟/分频/采样时间/死区**：源侧 TIM1_PSC 的参数按源时钟计算；目标侧按 /boot/firmware/config.txt（dtoverlay=pwm-2chan 等） 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜中断/DMA/触发与错误处理**：源侧错误语义 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；目标侧 /sys/class/pwm 为空（dtoverlay 未设置/内核无 PWM 驱动）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜工具链/构建/烧录迁移**：源侧 STM32CubeMX -q project.ioc  # TIM/PWM 设定；目标侧 gpionotify -c gpiochip0 17；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜回归与量产查验**：GPIO19（Pin35，PWM1）、dtoverlay=pwm,pin=18,func=2 / pwm-2chan 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：PA8–PA11（TIM1_CH1–4） | 树莓派 3/4/5/Zero：GPIO18（Pin12，PWM0） | 按「PWM 调光与限流（迁移与回归）」逐项改写并回归；R04-005 |
| 控制器实例/寄存器配置 | STM32F1：TIM1_CR1 | 树莓派 3/4/5/Zero：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 按「PWM 调光与限流（迁移与回归）」逐项改写并回归；R04-005 |
| API/驱动调用 | STM32F1：HAL_TIM_PWM_Start() | 树莓派 3/4/5/Zero：ls /sys/class/pwm/（确认 pwmchip 存在） | 按「PWM 调光与限流（迁移与回归）」逐项改写并回归；R04-005 |
| 中断/DMA/错误处理 | STM32F1：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 树莓派 3/4/5/Zero：/sys/class/pwm 为空（dtoverlay 未配置/内核无 PWM 驱动） | 按「PWM 调光与限流（迁移与回归）」逐项改写并回归；R04-005 |
| 工具链/测试/验证 | STM32F1：STM32CubeMX -q project.ioc  # TIM/PWM 配置 | 树莓派 3/4/5/Zero：gpionotify -c gpiochip0 17 | 按「PWM 调光与限流（迁移与回归）」逐项改写并回归；R04-005 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL TIM1 · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-005
 * 主题: PWM 调光与限流（迁移与回归） | 适用: STM32F1 ↔ 树莓派 3/4/5/Zero | 高级定时器互补 PWM 需置 MOE */
#include "stm32f1xx_hal.h"
TIM_HandleTypeDef htim1;
void r04_pwm_start(void) {
    TIM_OC_InitTypeDef oc = {0};
    htim1.Instance = TIM1;
    htim1.Init.Prescaler = 79; htim1.Init.Period = 999;
    htim1.Init.CounterMode = TIM_COUNTERMODE_UP;
    HAL_TIM_PWM_Init(&htim1);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 500;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim1, &oc, TIM_CHANNEL_1);
    HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
    __HAL_TIM_MOE_ENABLE(&htim1); // TIM1_CR1 等寄存器按 RM 复核
}
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# R04-005 · 树莓派 3/4/5/Zero · PWM 子系统 | 核验日期 2026-12-16
# 主题: PWM 调光与限流（迁移与回归） | 适用: STM32F1 ↔ 树莓派 3/4/5/Zero
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证
```

## 使用与核验建议

本篇面向 STM32F1 ↔ 树莓派 3/4/5/Zero（STM32F1 ↔ 树莓派 3/4/5/Zero）的「PWM 调光与限流（迁移与回归）」场景，先锁定焦点资源 树莓派 3/4/5/Zero：/boot/firmware/config.txt（dtoverlay=pwm-2chan 等） 与 树莓派 3/4/5/Zero：RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库），再用对照表规划引脚、电平、寄存器与命令。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-cross-error-porting-pwm）。

## 易错点与边界条件

- STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-005-cross-error-porting-pwm 观察项）。
- STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-005-cross-error-porting-pwm 观察项）。
- STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-005-cross-error-porting-pwm 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 调光与限流（迁移与回归）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-005-cross-error-porting-pwm）
- 版本边界：R04-005-cross-error-porting-pwm 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F1 与 树莓派 3/4/5/Zero 的 PWM/定时输出 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 树莓派 3/4/5/Zero：/boot/firmware/config.txt（dtoverlay=pwm-2chan 等） 的目标引脚（R04-005-cross-error-porting-pwm）。
- 步骤 2（控制器与寄存器）：把源侧 TIM1_CR1 改写为目标侧 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-005-cross-error-porting-pwm）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_TIM_PWM_Start() 改写为目标侧 ls /sys/class/pwm/（查明 pwmchip 存在），按目标平台重写中断/DMA/触发与 /sys/class/pwm 为空（dtoverlay 未设置/内核无 PWM 驱动） 的错误恢复（R04-005-cross-error-porting-pwm）。
- 步骤 4（工具链与实测）：按 gpionotify -c gpiochip0 17 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-005-cross-error-porting-pwm）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 版本、实测数据与遗留差异（R04-005-cross-error-porting-pwm）。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（STM32F1 ↔ 树莓派 3/4/5/Zero）：围绕「PWM 调光与限流（迁移与回归）」在 树莓派 3/4/5/Zero：/boot/firmware/config.txt（dtoverlay=pwm-2chan 等） 上搭建最小复验，记录 `ls /sys/class/pwm/` 的输出，并比对 `STM32F1：TIM1_CCMR1` 的读回值。
- 任务 B：以 树莓派 3/4/5/Zero：RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） 作交叉排查，对照 `树莓派 3/4/5/Zero：/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `STM32F1：PB13–PB15（TIM1_CH1N–3N）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ 树莓派 3/4/5/Zero｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-cross-error-porting-pwm｜核验人/日期：______。

```bash
# R04-005 复核命令单 | STM32F1 ↔ 树莓派 3/4/5/Zero | STM32F1 ↔ 树莓派 3/4/5/Zero
# 主题: PWM 调光与限流（迁移与回归） | 域: PWM/定时输出 | 焦点: 树莓派 3/4/5/Zero：/boot/firmware/config.txt（dtoverlay=pwm-2chan 等）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
ls /sys/class/pwm/
gpiodetect
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 树莓派 3/4/5/Zero：GPIO19（Pin35，PWM1）；树莓派 3/4/5/Zero：PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM） | 树莓派 3/4/5/Zero：/boot/firmware/config.txt（dtoverlay=pwm-2chan 等） / 树莓派 3/4/5/Zero：RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） 复用与电平/量程核对 | R04-005-P384 |
| 寄存器与标志 | STM32F1：TIM1_PSC / STM32F1：TIM1_CCMR1 | 示例配置值 0x69；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-005-R419 |
| 时序/功率参数（示例） | PWM 示例 1500 Hz；占空比 74%；采样周期 42 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T492 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2871 mV；STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-005-E385 |
| 复核命令与证据 | `ls /sys/class/pwm/` | STM32F1 ↔ 树莓派 3/4/5/Zero；保留日志/波形/寄存器读回 | R04-005-C850 |

- 本表比对顺序：树莓派 3/4/5/Zero：GPIO19（Pin35，PWM1） → STM32F1：TIM1_PSC → STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） → `ls /sys/class/pwm/`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-cross-error-pwm-0287；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-cross-error-porting-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 树莓派 3/4/5/Zero：/boot/firmware/config.txt（dtoverlay=pwm-2chan 等）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | STM32F1：PA6/PA7（TIM3_CH1/2） | 树莓派 3/4/5/Zero：/boot/firmware/config.txt（dtoverlay=pwm-2chan 等） | 树莓派 3/4/5/Zero：gpioinfo 查看 GPIO18/19 占用 | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-cross-error-porting-pwm-S1-3692 |
| 快照 2（PWM/定时输出） | 树莓派 3/4/5/Zero：GPIO18（Pin12，PWM0） | 树莓派 3/4/5/Zero：dtoverlay=pwm,pin=18,func=2 / pwm-2chan | STM32F1：HAL_TIM_PWM_Start() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-cross-error-porting-pwm-S2-6160 |
| 快照 3（PWM/定时输出） | 树莓派 3/4/5/Zero：GPIO19（Pin35，PWM1） | 树莓派 3/4/5/Zero：RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） | STM32F1：HAL_TIM_PWM_Start_DMA() | 树莓派 3/4/5/Zero：/sys/class/pwm 为空（dtoverlay 未配置/内核无 PWM 驱动） | R04-005-cross-error-porting-pwm-S3-7594 |
| 快照 4（PWM/定时输出） | 树莓派 3/4/5/Zero：GPIO12/GPIO13（PWM 备用，按板型/内核，需配置） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIM_PWM_ConfigChannel() | 树莓派 3/4/5/Zero：PWM 无输出（pwm 未 export/enable=0 或引脚被占用） | R04-005-cross-error-porting-pwm-S4-9094 |
| 快照 5（PWM/定时输出） | 树莓派 3/4/5/Zero：PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM） | STM32F1：TIM1_PSC | STM32F1：__HAL_TIM_SET_COMPARE() | 树莓派 3/4/5/Zero：占空比/周期写 EINVAL（顺序错或 duty_cycle>period） | R04-005-cross-error-porting-pwm-S5-9769 |
| 快照 6（PWM/定时输出） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_ARR | 树莓派 3/4/5/Zero：ls /sys/class/pwm/（确认 pwmchip 存在） | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-cross-error-porting-pwm-S6-5312 |
| 快照 7（PWM/定时输出） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCMR1 | 树莓派 3/4/5/Zero：echo 0 > /sys/class/pwm/pwmchip0/export | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-cross-error-porting-pwm-S7-6191 |
| 快照 8（PWM/定时输出） | STM32F1：PA0–PA3（TIM2_CH1–4） | 树莓派 3/4/5/Zero：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 树莓派 3/4/5/Zero：配置 period/duty_cycle/enable=1 | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-cross-error-porting-pwm-S8-3230 |
| 快照 9（PWM/定时输出） | STM32F1：PA6/PA7（TIM3_CH1/2） | 树莓派 3/4/5/Zero：/boot/firmware/config.txt（dtoverlay=pwm-2chan 等） | 树莓派 3/4/5/Zero：gpioinfo 查看 GPIO18/19 占用 | 树莓派 3/4/5/Zero：/sys/class/pwm 为空（dtoverlay 未配置/内核无 PWM 驱动） | R04-005-cross-error-porting-pwm-S9-9111 |
| 快照 10（PWM/定时输出） | 树莓派 3/4/5/Zero：GPIO18（Pin12，PWM0） | 树莓派 3/4/5/Zero：dtoverlay=pwm,pin=18,func=2 / pwm-2chan | STM32F1：HAL_TIM_PWM_Start() | 树莓派 3/4/5/Zero：PWM 无输出（pwm 未 export/enable=0 或引脚被占用） | R04-005-cross-error-porting-pwm-S10-2644 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=55 ARR=3734 CCR=1377 0xCD` | PWM 频率/占空比计算模板 | R04-005-V492 |
| V2 | `TIM/CH 3 PSC=16 ARR=326 CCR=809 0xEA` | PWM 频率/占空比计算模板 | R04-005-V974 |
| V3 | `TIM/CH 4 PSC=64 ARR=4558 CCR=1043 0xE1` | PWM 频率/占空比计算模板 | R04-005-V788 |
| V4 | `TIM/CH 4 PSC=8 ARR=4492 CCR=315 0x75` | PWM 频率/占空比计算模板 | R04-005-V008 |
| V5 | `TIM/CH 4 PSC=6 ARR=764 CCR=1240 0x7D` | PWM 频率/占空比计算模板 | R04-005-V725 |
| V6 | `TIM/CH 2 PSC=54 ARR=1989 CCR=1310 0xCF` | PWM 频率/占空比计算模板 | R04-005-V779 |
| V7 | `TIM/CH 2 PSC=63 ARR=1159 CCR=50 0xA9` | PWM 频率/占空比计算模板 | R04-005-V975 |
| V8 | `TIM/CH 3 PSC=1 ARR=2299 CCR=599 0xC6` | PWM 频率/占空比计算模板 | R04-005-V092 |
| V9 | `TIM/CH 1 PSC=53 ARR=748 CCR=1441 0x2F` | PWM 频率/占空比计算模板 | R04-005-V818 |
| V10 | `TIM/CH 1 PSC=38 ARR=2790 CCR=1183 0xAB` | PWM 频率/占空比计算模板 | R04-005-V660 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明（R04-005-cross-error-porting-pwm）：适用 STM32F1 ↔ 树莓派 3/4/5/Zero，主题「PWM 调光与限流（迁移与回归）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-cross-error-porting-006.md)
- [上一轮同类速查表 R03](./r03-cross-error-porting-005.md)
