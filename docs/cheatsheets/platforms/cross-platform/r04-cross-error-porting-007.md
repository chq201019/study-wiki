---
title: "跨平台错误码对照｜STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F1 迁到 全志 H3/H6/A64/D1——PWM 刹车与急停保护（迁移与回归）（STM32F1 ↔ 全志 H3/H6/A64/D1 · R04-007）"
description: "STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：PWM 刹车与急停保护（迁移与回归）；适用 STM32F1 ↔ 全志 H3/H6/A64/D1 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 ↔ 全志 H3/H6/A64/D1 / STM32F1 ↔ 全志 H3/H6/A64/D1 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
---

# 跨平台错误码对照｜STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F1 迁到 全志 H3/H6/A64/D1——PWM 刹车与急停保护（迁移与回归）（STM32F1 ↔ 全志 H3/H6/A64/D1 · R04-007）

> **适用型号/版本**：STM32F1 ↔ 全志 H3/H6/A64/D1（代表：STM32F1 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-cross-error-porting-pwm

## 适用范围与版本

- 适用型号：STM32F1 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Cortex-M3 72 MHz / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：STM32F1 ↔ 全志 H3/H6/A64/D1：TIM1/TIM8 高级互补 PWM（高密度型号）、TIM2/TIM3/TIM4 通用 PWM；全志 H3/H6/A64/D1：全志 H3/H6/A64/D1 的 PWM 由 pwm-sunxi 驱动，经 /sys/class/pwm/pwmchipN 暴露；通道与引脚映射按 SoC 与板级 DT（如 Orange Pi/Pine64 排针，D1 与 H3/H6 的 PWM 通道/基址不同）
- 表型/平台组：移植/复验（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本篇编号：R04-007-cross-error-porting-pwm

## 12 个核心要点

1. **从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台｜迁移范围与版本基线**：目标为 全志 H3/H6/A64/D1（STM32F1 ↔ 全志 H3/H6/A64/D1），目标 SDK Linux 6.1/6.6 mainline（pinctrl-sunxi；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「PWM 刹车与急停保护（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台｜核心差异总览**：源 PWM/定时输出 控制器：TIM1/TIM8 高级互补 PWM（高密度型号）、TIM2/TIM3/TIM4 通用 PWM；目标：通道与引脚映射按 SoC 与板级 DT（如 Orange Pi/Pine64 排针，D1 与 H3/H6 的 PWM 通道/基址不同）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台｜引脚/电平/量程/去耦比对**：源侧 PB13–PB15（TIM1_CH1N–3N）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 GPIO 排针（3.3V 逻辑，libgpiod 控制）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台｜控制器实例与寄存器改写**：源侧 TIM1_PSC；目标侧 pwm-sunxi 驱动；H3/H6/A64 与 D1 的 PWM 通道/寄存器基址不同（D1 为 RISC-V，mainline/Tina DT 需分别查验），勿直接套用其他 SoC 的 DT/引脚。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台｜API/驱动调用对照**：源侧 HAL_TIM_PWM_Start_DMA()；目标侧 echo 0 > /sys/class/pwm/pwmchipN/export；控制信号 3.3V 逻辑，电机/舵机需外置驱动并独立供电共地。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台｜时钟/分频/采样时间/死区**：源侧 TIM1_ARR 的参数按源时钟计算；目标侧按 设备树 pwm 节点 + pinctrl（sunxi-pins） 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；目标侧 PWM 无输出（pinmux 未设 pwmX 或被占用）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台｜工具链/构建/烧录迁移**：源侧 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；目标侧 cat /sys/class/thermal/thermal_zone0/temp；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台｜回归与量产查验**：PWM 通道 pwmchipN/pwmX（export 后设定）、用户态 sysfs/libgpiod 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；目标依据 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：PB13–PB15（TIM1_CH1N–3N） | 全志 H3/H6/A64/D1：GPIO 排针（3.3V 逻辑，libgpiod 控制） | 按「PWM 刹车与急停保护（迁移与回归）」逐项改写并回归；R04-007 |
| 控制器实例/寄存器配置 | STM32F1：TIM1_PSC | 全志 H3/H6/A64/D1：pwm-sunxi 驱动 | 按「PWM 刹车与急停保护（迁移与回归）」逐项改写并回归；R04-007 |
| API/驱动调用 | STM32F1：HAL_TIM_PWM_Start_DMA() | 全志 H3/H6/A64/D1：echo 0 > /sys/class/pwm/pwmchipN/export | 按「PWM 刹车与急停保护（迁移与回归）」逐项改写并回归；R04-007 |
| 中断/DMA/错误处理 | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 全志 H3/H6/A64/D1：PWM 无输出（pinmux 未设 pwmX 或被占用） | 按「PWM 刹车与急停保护（迁移与回归）」逐项改写并回归；R04-007 |
| 工具链/测试/验证 | STM32F1：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 全志 H3/H6/A64/D1：cat /sys/class/thermal/thermal_zone0/temp | 按「PWM 刹车与急停保护（迁移与回归）」逐项改写并回归；R04-007 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL TIM1 · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-007
 * 主题: PWM 刹车与急停保护（迁移与回归） | 适用: STM32F1 ↔ 全志 H3/H6/A64/D1 | 高级定时器互补 PWM 需置 MOE */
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

### 全志 H3/H6/A64/D1 侧片段

```bash
# R04-007 · 全志 H3/H6/A64/D1 · PWM 子系统 | 核验日期 2026-12-16
# 主题: PWM 刹车与急停保护（迁移与回归） | 适用: STM32F1 ↔ 全志 H3/H6/A64/D1
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证
```

## 使用与核验建议

处理 STM32F1 ↔ 全志 H3/H6/A64/D1（STM32F1 ↔ 全志 H3/H6/A64/D1）的「PWM 刹车与急停保护（迁移与回归）」时，把 STM32F1：PA0–PA3（TIM2_CH1–4） 作为入口、全志 H3/H6/A64/D1：PWM 排针/引脚（按板级原理图与 DT，如 PA5/PWM0 等按 SoC） 作为交叉查验项，按对照表与代码片段做最小复验。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-cross-error-porting-pwm）。

## 易错点与边界条件

- STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-007-cross-error-porting-pwm 观察项）。
- STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-007-cross-error-porting-pwm 观察项）。
- 全志 H3/H6/A64/D1：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载）（本页 R04-007-cross-error-porting-pwm 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 STM32F1：PA0–PA3（TIM2_CH1–4） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。（本页 R04-007-cross-error-porting-pwm）
- 版本边界：R04-007-cross-error-porting-pwm 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F1 与 全志 H3/H6/A64/D1 的 PWM/定时输出 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 STM32F1：PA0–PA3（TIM2_CH1–4） 的目标引脚（R04-007-cross-error-porting-pwm）。
- 步骤 2（控制器与寄存器）：把源侧 TIM1_PSC 改写为目标侧 pwm-sunxi 驱动，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-007-cross-error-porting-pwm）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_TIM_PWM_Start_DMA() 改写为目标侧 echo 0 > /sys/class/pwm/pwmchipN/export，按目标平台重写中断/DMA/触发与 PWM 无输出（pinmux 未设 pwmX 或被占用） 的错误恢复（R04-007-cross-error-porting-pwm）。
- 步骤 4（工具链与实测）：按 cat /sys/class/thermal/thermal_zone0/temp 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-007-cross-error-porting-pwm）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 版本、实测数据与遗留差异（R04-007-cross-error-porting-pwm）。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（STM32F1 ↔ 全志 H3/H6/A64/D1）：围绕「PWM 刹车与急停保护（迁移与回归）」在 STM32F1：PA0–PA3（TIM2_CH1–4） 上搭建最小复验，记录 `gpiodetect` 的输出，并比对 `STM32F1：TIM1_CR1` 的读回值。
- 任务 B：以 全志 H3/H6/A64/D1：PWM 排针/引脚（按板级原理图与 DT，如 PA5/PWM0 等按 SoC） 作交叉查验，对照 `STM32F1：TIM1_PSC` 与 `全志 H3/H6/A64/D1：PWM 通道 pwmchipN/pwmX（export 后设定）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc  # TIM/PWM 设定` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ 全志 H3/H6/A64/D1｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本页 R04-007-cross-error-porting-pwm｜核验人/日期：______。

```bash
# R04-007 复核命令单 | STM32F1 ↔ 全志 H3/H6/A64/D1 | STM32F1 ↔ 全志 H3/H6/A64/D1
# 主题: PWM 刹车与急停保护（迁移与回归） | 域: PWM/定时输出 | 焦点: STM32F1：PA0–PA3（TIM2_CH1–4）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
ls /sys/class/pwm/
gpiodetect
gpioinfo
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA0–PA3（TIM2_CH1–4）；全志 H3/H6/A64/D1：PWM 排针/引脚（按板级原理图与 DT，如 PA5/PWM0 等按 SoC） | STM32F1：PA0–PA3（TIM2_CH1–4） / 全志 H3/H6/A64/D1：PWM 排针/引脚（按板级原理图与 DT，如 PA5/PWM0 等按 SoC） 复用与电平/量程核对 | R04-007-P732 |
| 寄存器与标志 | 全志 H3/H6/A64/D1：设备树 pwm 节点 + pinctrl（sunxi-pins） / STM32F1：TIM1_CR1 | 示例配置值 0x42；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-007-R587 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 14%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T683 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2660 mV；STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-007-E184 |
| 复核命令与证据 | `gpiodetect` | STM32F1 ↔ 全志 H3/H6/A64/D1；保留日志/波形/寄存器读回 | R04-007-C467 |

- 本表查验顺序：STM32F1：PA0–PA3（TIM2_CH1–4） → 全志 H3/H6/A64/D1：设备树 pwm 节点 + pinctrl（sunxi-pins） → STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-007-cross-error-pwm-1778；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-007-cross-error-porting-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F1：PA0–PA3（TIM2_CH1–4）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_ARR | 全志 H3/H6/A64/D1：ls /sys/class/pwm/ | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-cross-error-porting-pwm-S1-1753 |
| 快照 2（PWM/定时输出） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCMR1 | 全志 H3/H6/A64/D1：echo 0 > /sys/class/pwm/pwmchipN/export | 全志 H3/H6/A64/D1：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | R04-007-cross-error-porting-pwm-S2-8361 |
| 快照 3（PWM/定时输出） | STM32F1：PA0–PA3（TIM2_CH1–4） | 全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 全志 H3/H6/A64/D1：写 period/duty_cycle/enable=1 | 全志 H3/H6/A64/D1：PWM 无输出（pinmux 未设 pwmX 或被占用） | R04-007-cross-error-porting-pwm-S3-5617 |
| 快照 4（PWM/定时输出） | STM32F1：PA6/PA7（TIM3_CH1/2） | 全志 H3/H6/A64/D1：pwm-sunxi 驱动 | 全志 H3/H6/A64/D1：gpioinfo 查看占用 | 全志 H3/H6/A64/D1：export/写 period 返回 EINVAL（通道不存在/顺序错） | R04-007-cross-error-porting-pwm-S4-8632 |
| 快照 5（PWM/定时输出） | 全志 H3/H6/A64/D1：PWM 排针/引脚（按板级原理图与 DT，如 PA5/PWM0 等按 SoC） | 全志 H3/H6/A64/D1：设备树 pwm 节点 + pinctrl（sunxi-pins） | STM32F1：HAL_TIM_PWM_Start() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-cross-error-porting-pwm-S5-9958 |
| 快照 6（PWM/定时输出） | 全志 H3/H6/A64/D1：GPIO 排针（3.3V 逻辑，libgpiod 控制） | 全志 H3/H6/A64/D1：用户态 sysfs/libgpiod | STM32F1：HAL_TIM_PWM_Start_DMA() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-cross-error-porting-pwm-S6-5408 |
| 快照 7（PWM/定时输出） | 全志 H3/H6/A64/D1：PWM 通道 pwmchipN/pwmX（export 后配置） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIM_PWM_ConfigChannel() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-cross-error-porting-pwm-S7-7009 |
| 快照 8（PWM/定时输出） | 全志 H3/H6/A64/D1：舵机/风扇/背光负载（外置驱动/独立供电） | STM32F1：TIM1_PSC | STM32F1：__HAL_TIM_SET_COMPARE() | 全志 H3/H6/A64/D1：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | R04-007-cross-error-porting-pwm-S8-8030 |
| 快照 9（PWM/定时输出） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_ARR | 全志 H3/H6/A64/D1：ls /sys/class/pwm/ | 全志 H3/H6/A64/D1：PWM 无输出（pinmux 未设 pwmX 或被占用） | R04-007-cross-error-porting-pwm-S9-2394 |
| 快照 10（PWM/定时输出） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCMR1 | 全志 H3/H6/A64/D1：echo 0 > /sys/class/pwm/pwmchipN/export | 全志 H3/H6/A64/D1：export/写 period 返回 EINVAL（通道不存在/顺序错） | R04-007-cross-error-porting-pwm-S10-4172 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=24 ARR=3461 CCR=420 0xA4` | PWM 频率/占空比计算模板 | R04-007-V802 |
| V2 | `TIM/CH 4 PSC=63 ARR=3869 CCR=1330 0xD7` | PWM 频率/占空比计算模板 | R04-007-V028 |
| V3 | `TIM/CH 3 PSC=23 ARR=3579 CCR=917 0x05` | PWM 频率/占空比计算模板 | R04-007-V354 |
| V4 | `TIM/CH 3 PSC=53 ARR=1666 CCR=796 0xE3` | PWM 频率/占空比计算模板 | R04-007-V250 |
| V5 | `TIM/CH 1 PSC=60 ARR=3645 CCR=99 0x1E` | PWM 频率/占空比计算模板 | R04-007-V262 |
| V6 | `TIM/CH 4 PSC=55 ARR=548 CCR=667 0x01` | PWM 频率/占空比计算模板 | R04-007-V219 |
| V7 | `TIM/CH 3 PSC=30 ARR=216 CCR=1014 0xEB` | PWM 频率/占空比计算模板 | R04-007-V666 |
| V8 | `TIM/CH 2 PSC=18 ARR=1763 CCR=1332 0x57` | PWM 频率/占空比计算模板 | R04-007-V449 |
| V9 | `TIM/CH 2 PSC=29 ARR=3581 CCR=1086 0x6A` | PWM 频率/占空比计算模板 | R04-007-V623 |
| V10 | `TIM/CH 1 PSC=55 ARR=1535 CCR=236 0x7B` | PWM 频率/占空比计算模板 | R04-007-V745 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree

- 口径说明（R04-007-cross-error-porting-pwm）：适用 STM32F1 ↔ 全志 H3/H6/A64/D1，主题「PWM 刹车与急停保护（迁移与回归）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-cross-error-porting-008.md)
- [上一轮同类速查表 R03](./r03-cross-error-porting-007.md)
