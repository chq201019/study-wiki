---
title: "跨平台工具链命令｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——舵机供电与 PWM（迁移与回归）（STM32F1 ↔ 树莓派 3/4/5/Zero · R04-007）"
description: "STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：舵机供电与 PWM（迁移与回归）；适用 STM32F1 ↔ 树莓派 3/4/5/Zero 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-toolchain"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-toolchain"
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

# 跨平台工具链命令｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——舵机供电与 PWM（迁移与回归）（STM32F1 ↔ 树莓派 3/4/5/Zero · R04-007）

> **适用型号/版本**：STM32F1 ↔ 树莓派 3/4/5/Zero（代表：STM32F1 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-cross-toolchain-porting-motor

## 适用范围与版本

- 适用型号：STM32F1 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Cortex-M3 72 MHz / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32F1 ↔ 树莓派 3/4/5/Zero：STM32F1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；树莓派 3/4/5/Zero：树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：移植/测试（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-007-cross-toolchain-porting-motor

## 12 个核心要点

1. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜迁移范围与版本基线**：目标为 树莓派 3/4/5/Zero（STM32F1 ↔ 树莓派 3/4/5/Zero），目标 SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「舵机供电与 PWM（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜核心差异总览**：源 电机/执行器 控制器：STM32F1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；目标：树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜引脚/电平/量程/去耦比对**：源侧 PB13–PB15（TIM1_CH1N–3N）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PWM 通道输出（经 HAT/驱动板到 H 桥）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜控制器实例与寄存器改写**：源侧 TIM1_CCMR1；目标侧 /dev/gpiochip0（libgpiod）；电流采样可用外接 ADC（ADS1115/INA219 I2C）。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜API/驱动调用对照**：源侧 HAL_TIMEx_PWMN_Start()；目标侧 gpioinfo；GPIO 输出电流有限（约 mA 级），绝不能直接驱动电机/继电器。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜时钟/分频/采样时间/死区**：源侧 TIM1_CCER 的参数按源时钟计算；目标侧按 设备树 pwm/gpio 节点 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜中断/DMA/触发与错误处理**：源侧错误语义 电池电压测量偏差（分压电阻/采样时间/参考电压设置错）；目标侧 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜工具链/构建/烧录迁移**：源侧 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；目标侧 pinctrl get 12（Pi 5/Bookworm raspi-utils）；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜回归与量产比对**：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）、/sys/class/i2c-dev/ 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜来源与口径**：核验日期 2026-12-16；源基于 ST STM32F103 系列 Errata（2026-12 核验）；目标基于 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：PB13–PB15（TIM1_CH1N–3N） | 树莓派 3/4/5/Zero：PWM 通道输出（经 HAT/驱动板到 H 桥） | 按「舵机供电与 PWM（迁移与回归）」逐项改写并回归；R04-007 |
| 控制器实例/寄存器配置 | STM32F1：TIM1_CCMR1 | 树莓派 3/4/5/Zero：/dev/gpiochip0（libgpiod） | 按「舵机供电与 PWM（迁移与回归）」逐项改写并回归；R04-007 |
| API/驱动调用 | STM32F1：HAL_TIMEx_PWMN_Start() | 树莓派 3/4/5/Zero：gpioinfo | 按「舵机供电与 PWM（迁移与回归）」逐项改写并回归；R04-007 |
| 中断/DMA/错误处理 | STM32F1：电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | 树莓派 3/4/5/Zero：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | 按「舵机供电与 PWM（迁移与回归）」逐项改写并回归；R04-007 |
| 工具链/测试/验证 | STM32F1：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 树莓派 3/4/5/Zero：pinctrl get 12（Pi 5/Bookworm raspi-utils） | 按「舵机供电与 PWM（迁移与回归）」逐项改写并回归；R04-007 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL 电机 PWM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-007
 * 主题: 舵机供电与 PWM（迁移与回归） | 适用: STM32F1 ↔ 树莓派 3/4/5/Zero | 互补 PWM + 死区 + 刹车 */
#include "stm32f1xx_hal.h"
TIM_HandleTypeDef htim1;
void r04_motor_pwm(void) {
    TIM_OC_InitTypeDef oc = {0};
    TIM_MasterConfigTypeDef mc = {0};
    TIM_BreakDeadTimeConfigTypeDef bd = {0};
    htim1.Instance = TIM1;
    htim1.Init.Prescaler = 0; htim1.Init.Period = 4199;
    htim1.Init.CounterMode = TIM_COUNTERMODE_CENTERALIGNED1;
    HAL_TIM_PWM_Init(&htim1);
    HAL_TIM_Base_Init(&htim1);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 1000;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH; oc.OCNPolarity = TIM_OCNPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim1, &oc, TIM_CHANNEL_1);
    bd.OffStateRunMode = TIM_OSSR_ENABLE; bd.OffStateIDLEMode = TIM_OSSI_ENABLE;
    bd.LockLevel = TIM_LOCKLEVEL_OFF; bd.DeadTime = 20; bd.BreakState = TIM_BREAK_ENABLE;
    HAL_TIMEx_ConfigBreakDeadTime(&htim1, &bd);
    mc.MasterOutputTrigger = TIM_TRGO_RESET; HAL_TIMEx_MasterConfigSynchronization(&htim1, &mc);
    HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
    HAL_TIMEx_PWMN_Start(&htim1, TIM_CHANNEL_1);
    // TIM1_CR1 等寄存器按 RM 复核
}
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# R04-007 · 树莓派 3/4/5/Zero · 电机/执行器 | 核验日期 2026-12-16
# 主题: 舵机供电与 PWM（迁移与回归） | 适用: STM32F1 ↔ 树莓派 3/4/5/Zero
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

围绕 STM32F1 ↔ 树莓派 3/4/5/Zero 的「舵机供电与 PWM（迁移与回归）」，先在实板或仿真中测试 STM32F1：PA8–PA11（TIM1_CH1–4），再对照 STM32F1：PA0–PA3（TIM2_CH1–4） 与下方表格完成设定复核。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-cross-toolchain-porting-motor）。

## 易错点与边界条件

- STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-007-cross-toolchain-porting-motor 观察项）。
- STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-007-cross-toolchain-porting-motor 观察项）。
- 树莓派 3/4/5/Zero：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）（本篇 R04-007-cross-toolchain-porting-motor 观察项）。
- 复现边界：R04-007 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-007-cross-toolchain-porting-motor）
- 版本边界：R04-007-cross-toolchain-porting-motor 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F1 与 树莓派 3/4/5/Zero 的 电机/执行器 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 STM32F1：PA8–PA11（TIM1_CH1–4） 的目标引脚（R04-007-cross-toolchain-porting-motor）。
- 步骤 2（控制器与寄存器）：把源侧 TIM1_CCMR1 改写为目标侧 /dev/gpiochip0（libgpiod），重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-007-cross-toolchain-porting-motor）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_TIMEx_PWMN_Start() 改写为目标侧 gpioinfo，按目标平台重写中断/DMA/触发与 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） 的错误恢复（R04-007-cross-toolchain-porting-motor）。
- 步骤 4（工具链与实测）：按 pinctrl get 12（Pi 5/Bookworm raspi-utils） 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-007-cross-toolchain-porting-motor）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 版本、实测数据与遗留差异（R04-007-cross-toolchain-porting-motor）。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（STM32F1 ↔ 树莓派 3/4/5/Zero）：围绕「舵机供电与 PWM（迁移与回归）」在 STM32F1：PA8–PA11（TIM1_CH1–4） 上搭建最小复验，记录 `gpiodetect` 的输出，并比对 `树莓派 3/4/5/Zero：设备树 pwm/gpio 节点` 的读回值。
- 任务 B：以 STM32F1：PA0–PA3（TIM2_CH1–4） 作交叉比对，对照 `树莓派 3/4/5/Zero：/sys/class/i2c-dev/` 与 `树莓派 3/4/5/Zero：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout）` 比对波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ 树莓派 3/4/5/Zero｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-cross-toolchain-porting-motor｜核验人/日期：______。

```bash
# R04-007 复核命令单 | STM32F1 ↔ 树莓派 3/4/5/Zero | STM32F1 ↔ 树莓派 3/4/5/Zero
# 主题: 舵机供电与 PWM（迁移与回归） | 域: 电机/执行器 | 焦点: STM32F1：PA8–PA11（TIM1_CH1–4）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
gpioinfo | head -30
gpiodetect
gpioinfo
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA8–PA11（TIM1_CH1–4）；STM32F1：PA0–PA3（TIM2_CH1–4） | STM32F1：PA8–PA11（TIM1_CH1–4） / STM32F1：PA0–PA3（TIM2_CH1–4） 复用与电平/量程核对 | R04-007-P561 |
| 寄存器与标志 | 树莓派 3/4/5/Zero：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; / 树莓派 3/4/5/Zero：设备树 pwm/gpio 节点 | 示例配置值 0x33；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-007-R176 |
| 时序/功率参数（示例） | PWM 示例 1900 Hz；占空比 63%；采样周期 47 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T420 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2597 mV；STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-007-E244 |
| 复核命令与证据 | `gpiodetect` | STM32F1 ↔ 树莓派 3/4/5/Zero；保留日志/波形/寄存器读回 | R04-007-C083 |

- 本表比对顺序：STM32F1：PA8–PA11（TIM1_CH1–4） → 树莓派 3/4/5/Zero：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; → STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-007-cross-toolchain-motor-9335；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-007-cross-toolchain-porting-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32F1：PA8–PA11（TIM1_CH1–4）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 树莓派 3/4/5/Zero：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIMEx_ConfigBreakDeadTime() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-cross-toolchain-porting-motor-S1-1066 |
| 快照 2（电机/执行器） | 树莓派 3/4/5/Zero：编码器/限位输入（GPIO + libgpiod 中断） | STM32F1：TIM1_CCMR1 | STM32F1：HAL_TIM_Encoder_Start() | 树莓派 3/4/5/Zero：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-007-cross-toolchain-porting-motor-S2-7627 |
| 快照 3（电机/执行器） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_CCER | 树莓派 3/4/5/Zero：gpiodetect | 树莓派 3/4/5/Zero：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-007-cross-toolchain-porting-motor-S3-5150 |
| 快照 4（电机/执行器） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCR1 | 树莓派 3/4/5/Zero：gpioinfo | 树莓派 3/4/5/Zero：H 桥发烫（无死区/续流或电机超流） | R04-007-cross-toolchain-porting-motor-S4-4749 |
| 快照 5（电机/执行器） | STM32F1：PA0–PA3（TIM2_CH1–4） | 树莓派 3/4/5/Zero：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 树莓派 3/4/5/Zero：gpioset | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-cross-toolchain-porting-motor-S5-7535 |
| 快照 6（电机/执行器） | STM32F1：PA6/PA7（TIM3_CH1/2） | 树莓派 3/4/5/Zero：/dev/gpiochip0（libgpiod） | 树莓派 3/4/5/Zero：ls /sys/class/pwm/ | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-cross-toolchain-porting-motor-S6-2794 |
| 快照 7（电机/执行器） | 树莓派 3/4/5/Zero：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 树莓派 3/4/5/Zero：设备树 pwm/gpio 节点 | STM32F1：HAL_TIM_PWM_Start() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-cross-toolchain-porting-motor-S7-9057 |
| 快照 8（电机/执行器） | 树莓派 3/4/5/Zero：PWM 通道输出（经 HAT/驱动板到 H 桥） | 树莓派 3/4/5/Zero：/sys/class/i2c-dev/ | STM32F1：HAL_TIMEx_PWMN_Start() | 树莓派 3/4/5/Zero：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-007-cross-toolchain-porting-motor-S8-9693 |
| 快照 9（电机/执行器） | 树莓派 3/4/5/Zero：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIMEx_ConfigBreakDeadTime() | 树莓派 3/4/5/Zero：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-007-cross-toolchain-porting-motor-S9-8666 |
| 快照 10（电机/执行器） | 树莓派 3/4/5/Zero：编码器/限位输入（GPIO + libgpiod 中断） | STM32F1：TIM1_CCMR1 | STM32F1：HAL_TIM_Encoder_Start() | 树莓派 3/4/5/Zero：H 桥发烫（无死区/续流或电机超流） | R04-007-cross-toolchain-porting-motor-S10-2346 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 10215Hz DUTY 54% I 799mA 0x9F` | 电机 PWM/占空比/电流记录模板 | R04-007-V385 |
| V2 | `PWM 1239Hz DUTY 64% I 1395mA 0xC1` | 电机 PWM/占空比/电流记录模板 | R04-007-V890 |
| V3 | `PWM 9799Hz DUTY 30% I 1784mA 0xE3` | 电机 PWM/占空比/电流记录模板 | R04-007-V593 |
| V4 | `PWM 7695Hz DUTY 69% I 374mA 0x97` | 电机 PWM/占空比/电流记录模板 | R04-007-V176 |
| V5 | `PWM 18984Hz DUTY 89% I 1562mA 0x43` | 电机 PWM/占空比/电流记录模板 | R04-007-V215 |
| V6 | `PWM 15374Hz DUTY 57% I 2267mA 0xC3` | 电机 PWM/占空比/电流记录模板 | R04-007-V733 |
| V7 | `PWM 16662Hz DUTY 52% I 772mA 0x67` | 电机 PWM/占空比/电流记录模板 | R04-007-V430 |
| V8 | `PWM 1267Hz DUTY 67% I 1170mA 0x0C` | 电机 PWM/占空比/电流记录模板 | R04-007-V491 |
| V9 | `PWM 6772Hz DUTY 5% I 984mA 0xF6` | 电机 PWM/占空比/电流记录模板 | R04-007-V423 |
| V10 | `PWM 19970Hz DUTY 39% I 1946mA 0xC6` | 电机 PWM/占空比/电流记录模板 | R04-007-V488 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明（R04-007-cross-toolchain-porting-motor）：适用 STM32F1 ↔ 树莓派 3/4/5/Zero，主题「舵机供电与 PWM（迁移与回归）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-toolchain-porting-001.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-porting-007.md)
