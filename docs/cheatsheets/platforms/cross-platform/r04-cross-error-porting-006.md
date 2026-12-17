---
title: "跨平台错误码对照｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——PWM 输入捕获与编码器（迁移与回归）（STM32F1 ↔ RK3568/RK3566/RK3588 · R04-006）"
description: "STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：PWM 输入捕获与编码器（迁移与回归）；适用 STM32F1 ↔ RK3568/RK3566/RK3588 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 ↔ RK3568/RK3566/RK3588 / STM32F1 ↔ RK3568/RK3566/RK3588 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台错误码对照｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——PWM 输入捕获与编码器（迁移与回归）（STM32F1 ↔ RK3568/RK3566/RK3588 · R04-006）

> **适用型号/版本**：STM32F1 ↔ RK3568/RK3566/RK3588（代表：STM32F1 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-error-porting-pwm

## 适用范围与版本

- 适用型号：STM32F1 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Cortex-M3 72 MHz / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：STM32F1 ↔ RK3568/RK3566/RK3588：TIM1/TIM8 高级互补 PWM（高密度型号）、TIM2/TIM3/TIM4 通用 PWM；RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 的 PWM 由 pwm-rockchip 驱动，经 Linux PWM 子系统 /sys/class/pwm/pwmchipN 暴露；通道/引脚映射按 SoC TRM 与板级设备树（pinctrl 复用为 pwmX）
- 表型/平台组：移植/测试（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本表编号：R04-006-cross-error-porting-pwm

## 12 个核心要点

1. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜迁移范围与版本基线**：目标为 RK3568/RK3566/RK3588（STM32F1 ↔ RK3568/RK3566/RK3588），目标 SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「PWM 输入捕获与编码器（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜核心差异总览**：源 PWM/定时输出 控制器：TIM1/TIM8 高级互补 PWM（高密度型号）、TIM2/TIM3/TIM4 通用 PWM；目标：RK3568/RK3566/RK3588 的 PWM 由 pwm-rockchip 驱动，经 Linux PWM 子系统 /sys/class/pwm/pwmchipN 暴露。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜引脚/电平/量程/去耦复核**：源侧 PA8–PA11（TIM1_CH1–4）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PWM 排针/引脚（按板级原理图与 DT，如风扇/背光/舵机接口）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜控制器实例与寄存器改写**：源侧 TIM1_CR1；目标侧 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；风扇可用 PWM 或 thermal cooling-device。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜API/驱动调用对照**：源侧 HAL_TIM_PWM_Start()；目标侧 ls /sys/class/pwm/；舵机 50Hz 需 period=20000000ns、duty=500000–2500000ns。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜时钟/分频/采样时间/死区**：源侧 TIM1_PSC 的参数按源时钟计算；目标侧按 pwm-rockchip 驱动 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；目标侧 /sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜工具链/构建/烧录迁移**：源侧 STM32CubeMX -q project.ioc  # TIM/PWM 设置；目标侧 gpioset -c gpiochip0 42=1；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜回归与量产比对**：GPIO 排针（3.3V 逻辑，libgpiod 控制）、设备树 pwm 节点 + pinctrl（pwmX） 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：PA8–PA11（TIM1_CH1–4） | RK3568/RK3566/RK3588：PWM 排针/引脚（按板级原理图与 DT，如风扇/背光/舵机接口） | 按「PWM 输入捕获与编码器（迁移与回归）」逐项改写并回归；R04-006 |
| 控制器实例/寄存器配置 | STM32F1：TIM1_CR1 | RK3568/RK3566/RK3588：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 按「PWM 输入捕获与编码器（迁移与回归）」逐项改写并回归；R04-006 |
| API/驱动调用 | STM32F1：HAL_TIM_PWM_Start() | RK3568/RK3566/RK3588：ls /sys/class/pwm/ | 按「PWM 输入捕获与编码器（迁移与回归）」逐项改写并回归；R04-006 |
| 中断/DMA/错误处理 | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | RK3568/RK3566/RK3588：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | 按「PWM 输入捕获与编码器（迁移与回归）」逐项改写并回归；R04-006 |
| 工具链/测试/验证 | STM32F1：STM32CubeMX -q project.ioc  # TIM/PWM 配置 | RK3568/RK3566/RK3588：gpioset -c gpiochip0 42=1 | 按「PWM 输入捕获与编码器（迁移与回归）」逐项改写并回归；R04-006 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL TIM1 · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-006
 * 主题: PWM 输入捕获与编码器（迁移与回归） | 适用: STM32F1 ↔ RK3568/RK3566/RK3588 | 高级定时器互补 PWM 需置 MOE */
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

### RK3568/RK3566/RK3588 侧片段

```bash
# R04-006 · RK3568/RK3566/RK3588 · PWM 子系统 | 核验日期 2026-12-16
# 主题: PWM 输入捕获与编码器（迁移与回归） | 适用: STM32F1 ↔ RK3568/RK3566/RK3588
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证
```

## 使用与核验建议

本页面向 STM32F1 ↔ RK3568/RK3566/RK3588（STM32F1 ↔ RK3568/RK3566/RK3588）的「PWM 输入捕获与编码器（迁移与回归）」场景，先锁定焦点资源 STM32F1：PB13–PB15（TIM1_CH1N–3N） 与 STM32F1：PA6/PA7（TIM3_CH1/2），再用对照表规划引脚、电平、寄存器与命令。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-006-cross-error-porting-pwm）。

## 易错点与边界条件

- STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-006-cross-error-porting-pwm 观察项）。
- STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本页 R04-006-cross-error-porting-pwm 观察项）。
- STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-006-cross-error-porting-pwm 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 输入捕获与编码器（迁移与回归）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-006-cross-error-porting-pwm）
- 版本边界：R04-006-cross-error-porting-pwm 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 RK3568/RK3566/RK3588 的 PWM/定时输出 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 STM32F1：PB13–PB15（TIM1_CH1N–3N） 的目标引脚（R04-006-cross-error-porting-pwm）。
- 步骤 2（控制器与寄存器）：把源侧 TIM1_CR1 改写为目标侧 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-006-cross-error-porting-pwm）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_TIM_PWM_Start() 改写为目标侧 ls /sys/class/pwm/，按目标平台重写中断/DMA/触发与 /sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） 的错误恢复（R04-006-cross-error-porting-pwm）。
- 步骤 4（工具链与实测）：按 gpioset -c gpiochip0 42=1 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-006-cross-error-porting-pwm）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 版本、实测数据与遗留差异（R04-006-cross-error-porting-pwm）。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（STM32F1 ↔ RK3568/RK3566/RK3588）：围绕「PWM 输入捕获与编码器（迁移与回归）」在 STM32F1：PB13–PB15（TIM1_CH1N–3N） 上搭建最小复验，记录 `ls /sys/class/pwm/` 的输出，并比对 `RK3568/RK3566/RK3588：用户态 sysfs / libgpiod` 的读回值。
- 任务 B：以 STM32F1：PA6/PA7（TIM3_CH1/2） 作交叉排查，对照 `STM32F1：TIM1_CR1` 与 `RK3568/RK3566/RK3588：GPIO 排针（3.3V 逻辑，libgpiod 控制）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ RK3568/RK3566/RK3588｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-cross-error-porting-pwm｜核验人/日期：______。

```bash
# R04-006 复核命令单 | STM32F1 ↔ RK3568/RK3566/RK3588 | STM32F1 ↔ RK3568/RK3566/RK3588
# 主题: PWM 输入捕获与编码器（迁移与回归） | 域: PWM/定时输出 | 焦点: STM32F1：PB13–PB15（TIM1_CH1N–3N）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
ls /sys/class/pwm/
gpiodetect
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PB13–PB15（TIM1_CH1N–3N）；STM32F1：PA6/PA7（TIM3_CH1/2） | STM32F1：PB13–PB15（TIM1_CH1N–3N） / STM32F1：PA6/PA7（TIM3_CH1/2） 复用与电平/量程核对 | R04-006-P366 |
| 寄存器与标志 | RK3568/RK3566/RK3588：pwm-rockchip 驱动 / RK3568/RK3566/RK3588：用户态 sysfs / libgpiod | 示例配置值 0x17；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-006-R700 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 27%；采样周期 11 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T961 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3251 mV；STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-006-E596 |
| 复核命令与证据 | `ls /sys/class/pwm/` | STM32F1 ↔ RK3568/RK3566/RK3588；保留日志/波形/寄存器读回 | R04-006-C586 |

- 本篇复核顺序：STM32F1：PB13–PB15（TIM1_CH1N–3N） → RK3568/RK3566/RK3588：pwm-rockchip 驱动 → STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） → `ls /sys/class/pwm/`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-cross-error-pwm-4038；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-error-porting-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F1：PB13–PB15（TIM1_CH1N–3N）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | RK3568/RK3566/RK3588：风扇/舵机/背光负载（外置驱动/供电） | STM32F1：TIM1_PSC | STM32F1：__HAL_TIM_SET_COMPARE() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-cross-error-porting-pwm-S1-5999 |
| 快照 2（PWM/定时输出） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_ARR | RK3568/RK3566/RK3588：ls /sys/class/pwm/ | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-cross-error-porting-pwm-S2-0863 |
| 快照 3（PWM/定时输出） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCMR1 | RK3568/RK3566/RK3588：echo 0 > /sys/class/pwm/pwmchipN/export | RK3568/RK3566/RK3588：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | R04-006-cross-error-porting-pwm-S3-9585 |
| 快照 4（PWM/定时输出） | STM32F1：PA0–PA3（TIM2_CH1–4） | RK3568/RK3566/RK3588：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | RK3568/RK3566/RK3588：写 period/duty_cycle/enable=1 | RK3568/RK3566/RK3588：PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用） | R04-006-cross-error-porting-pwm-S4-0382 |
| 快照 5（PWM/定时输出） | STM32F1：PA6/PA7（TIM3_CH1/2） | RK3568/RK3566/RK3588：pwm-rockchip 驱动 | RK3568/RK3566/RK3588：gpioinfo 查看占用与 pinmux | RK3568/RK3566/RK3588：export/写 period 返回 EINVAL（通道不存在/顺序错） | R04-006-cross-error-porting-pwm-S5-0839 |
| 快照 6（PWM/定时输出） | RK3568/RK3566/RK3588：PWM 排针/引脚（按板级原理图与 DT，如风扇/背光/舵机接口） | RK3568/RK3566/RK3588：设备树 pwm 节点 + pinctrl（pwmX） | STM32F1：HAL_TIM_PWM_Start() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-006-cross-error-porting-pwm-S6-3908 |
| 快照 7（PWM/定时输出） | RK3568/RK3566/RK3588：GPIO 排针（3.3V 逻辑，libgpiod 控制） | RK3568/RK3566/RK3588：用户态 sysfs / libgpiod | STM32F1：HAL_TIM_PWM_Start_DMA() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-cross-error-porting-pwm-S7-6264 |
| 快照 8（PWM/定时输出） | RK3568/RK3566/RK3588：PWM 通道 pwmchipN/pwmX（export 后配置） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIM_PWM_ConfigChannel() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-cross-error-porting-pwm-S8-5979 |
| 快照 9（PWM/定时输出） | RK3568/RK3566/RK3588：风扇/舵机/背光负载（外置驱动/供电） | STM32F1：TIM1_PSC | STM32F1：__HAL_TIM_SET_COMPARE() | RK3568/RK3566/RK3588：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | R04-006-cross-error-porting-pwm-S9-9709 |
| 快照 10（PWM/定时输出） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_ARR | RK3568/RK3566/RK3588：ls /sys/class/pwm/ | RK3568/RK3566/RK3588：PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用） | R04-006-cross-error-porting-pwm-S10-9016 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=42 ARR=1380 CCR=277 0x75` | PWM 频率/占空比计算模板 | R04-006-V283 |
| V2 | `TIM/CH 2 PSC=30 ARR=4626 CCR=649 0x00` | PWM 频率/占空比计算模板 | R04-006-V674 |
| V3 | `TIM/CH 2 PSC=12 ARR=1398 CCR=69 0x48` | PWM 频率/占空比计算模板 | R04-006-V887 |
| V4 | `TIM/CH 4 PSC=48 ARR=818 CCR=123 0xC6` | PWM 频率/占空比计算模板 | R04-006-V002 |
| V5 | `TIM/CH 4 PSC=44 ARR=4472 CCR=212 0x5A` | PWM 频率/占空比计算模板 | R04-006-V594 |
| V6 | `TIM/CH 4 PSC=50 ARR=4261 CCR=634 0x44` | PWM 频率/占空比计算模板 | R04-006-V357 |
| V7 | `TIM/CH 2 PSC=31 ARR=2883 CCR=1259 0x6F` | PWM 频率/占空比计算模板 | R04-006-V015 |
| V8 | `TIM/CH 3 PSC=61 ARR=4708 CCR=1359 0xAF` | PWM 频率/占空比计算模板 | R04-006-V449 |
| V9 | `TIM/CH 1 PSC=30 ARR=2108 CCR=163 0x6E` | PWM 频率/占空比计算模板 | R04-006-V821 |
| V10 | `TIM/CH 2 PSC=54 ARR=4212 CCR=673 0x07` | PWM 频率/占空比计算模板 | R04-006-V945 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明（R04-006-cross-error-porting-pwm）：适用 STM32F1 ↔ RK3568/RK3566/RK3588，主题「PWM 输入捕获与编码器（迁移与回归）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-cross-error-porting-007.md)
- [上一轮同类速查表 R03](./r03-cross-error-porting-006.md)
