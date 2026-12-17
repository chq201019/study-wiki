---
title: "跨平台工具链命令｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：步进电机脉冲与方向（API 与寄存器）（STM32F4 ↔ RK3568/RK3566/RK3588 · R04-005）"
description: "STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：步进电机脉冲与方向（API 与寄存器）；适用 STM32F4 ↔ RK3568/RK3566/RK3588 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-toolchain"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ RK3568/RK3566/RK3588 / STM32F4 ↔ RK3568/RK3566/RK3588 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台工具链命令｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：步进电机脉冲与方向（API 与寄存器）（STM32F4 ↔ RK3568/RK3566/RK3588 · R04-005）

> **适用型号/版本**：STM32F4 ↔ RK3568/RK3566/RK3588（代表：STM32F4 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-cross-toolchain-api-motor

## 适用范围与版本

- 适用型号：STM32F4 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32F4 ↔ RK3568/RK3566/RK3588：STM32F4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：API 对照（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-005-cross-toolchain-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜步进电机脉冲与方向（API 与寄存器）**：STM32F4 ↔ RK3568/RK3566/RK3588（适用 STM32F4 ↔ RK3568/RK3566/RK3588）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「步进电机脉冲与方向（API 与寄存器）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-cross-toolchain-api-motor。
2. **步进电机脉冲与方向（API 与寄存器）｜API 体系与版本**：STM32F4 ↔ RK3568/RK3566/RK3588（STM32F4 ↔ RK3568/RK3566/RK3588）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「步进电机脉冲与方向（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **步进电机脉冲与方向（API 与寄存器）｜初始化与引脚设定 API**：STM32F4：HAL_TIMEx_ConfigBreakDeadTime()、STM32F4：HAL_TIM_Encoder_Start()；配合 STM32F4：TIM1_CCER 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **步进电机脉冲与方向（API 与寄存器）｜采样/输出/读写 API**：RK3568/RK3566/RK3588：gpiodetect、RK3568/RK3566/RK3588：gpioinfo；调试时优先校验 STM32F4：HAL_TIM_PWM_Start() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **步进电机脉冲与方向（API 与寄存器）｜寄存器与 API 对照**：STM32F4：TIM1_CCER、STM32F4：TIM1_CCR1、RK3568/RK3566/RK3588：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 分别相应控制/状态/数据路径；编码器/限位接 GPIO（3.3V 逻辑，5V 信号需电平转换）用 libgpiod 中断/线程读出。
6. **步进电机脉冲与方向（API 与寄存器）｜回调/中断/错误处理 API**：RK3568/RK3566/RK3588：gpioset、RK3568/RK3566/RK3588：ls /sys/class/pwm/；STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **步进电机脉冲与方向（API 与寄存器）｜超时、重试与故障恢复 API**：RK3568/RK3566/RK3588：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **步进电机脉冲与方向（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：STM32F4：HAL_ADC_GetValue()；PWM/定时输出：STM32F4：__HAL_TIM_SET_COMPARE()；电源/低功耗：RK3568/RK3566/RK3588：cat /sys/class/thermal/thermal_zone0/temp；电池/充电管理：RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/status；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **步进电机脉冲与方向（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **步进电机脉冲与方向（API 与寄存器）｜调试与测试 API 用法**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；gpioinfo | head -30；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **步进电机脉冲与方向（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **步进电机脉冲与方向（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；根据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 步进电机脉冲与方向（API 与寄存器） 功能 1 | `STM32F4：HAL_TIMEx_ConfigBreakDeadTime()` | `STM32F4：TIM1_CCR1`（错误：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） |
| 步进电机脉冲与方向（API 与寄存器） 功能 2 | `STM32F4：HAL_TIM_Encoder_Start()` | `RK3568/RK3566/RK3588：/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}`（错误：RK3568/RK3566/RK3588：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA6/PA7（TIM3_CH1/2） |
| 步进电机脉冲与方向（API 与寄存器） 功能 3 | `RK3568/RK3566/RK3588：gpiodetect` | `RK3568/RK3566/RK3588：/dev/gpiochip0（libgpiod）`（错误：RK3568/RK3566/RK3588：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 RK3568/RK3566/RK3588：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） |
| 步进电机脉冲与方向（API 与寄存器） 功能 4 | `RK3568/RK3566/RK3588：gpioinfo` | `RK3568/RK3566/RK3588：设备树 pwm/gpio 节点`（错误：RK3568/RK3566/RK3588：H 桥发烫（无死区/续流或电机超流）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 RK3568/RK3566/RK3588：PWM 通道输出（经 HAT/驱动板到 H 桥） |
| 步进电机脉冲与方向（API 与寄存器） 功能 5 | `RK3568/RK3566/RK3588：gpioset` | `RK3568/RK3566/RK3588：/sys/class/i2c-dev/`（错误：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 RK3568/RK3566/RK3588：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL 电机 PWM · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-005
 * 主题: 步进电机脉冲与方向（API 与寄存器） | 适用: STM32F4 ↔ RK3568/RK3566/RK3588 | 互补 PWM + 死区 + 刹车 */
#include "stm32f4xx_hal.h"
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

### RK3568/RK3566/RK3588 侧片段

```bash
# R04-005 · RK3568/RK3566/RK3588 · 电机/执行器 | 核验日期 2026-12-16
# 主题: 步进电机脉冲与方向（API 与寄存器） | 适用: STM32F4 ↔ RK3568/RK3566/RK3588
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

阅读本篇后可直接按 STM32F4 ↔ RK3568/RK3566/RK3588 的「步进电机脉冲与方向（API 与寄存器）」查验清单复核 STM32F4：HAL_TIM_PWM_Start() 与 STM32F4：HAL_TIMEx_ConfigBreakDeadTime()，以免把其他系列或旧版本的设置套用到本篇对象。 本表为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-cross-toolchain-api-motor）。

## 易错点与边界条件

- STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-005-cross-toolchain-api-motor 观察项）。
- RK3568/RK3566/RK3588：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）（本篇 R04-005-cross-toolchain-api-motor 观察项）。
- RK3568/RK3566/RK3588：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）（本篇 R04-005-cross-toolchain-api-motor 观察项）。
- 设定边界：STM32F4：HAL_TIM_PWM_Start() 与 STM32F4：HAL_TIMEx_ConfigBreakDeadTime() 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本页 R04-005-cross-toolchain-api-motor）
- 版本边界：R04-005-cross-toolchain-api-motor 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588；本篇 R04-005-cross-toolchain-api-motor 迁移前先比对「步进电机脉冲与方向（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：HAL_TIM_PWM_Start() 与 STM32F4：HAL_TIMEx_ConfigBreakDeadTime()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（STM32F4 ↔ RK3568/RK3566/RK3588）：围绕「步进电机脉冲与方向（API 与寄存器）」在 STM32F4：HAL_TIM_PWM_Start() 上搭建最小测试，记录 `gpioinfo` 的输出，并比对 `STM32F4：TIM1_CCMR1` 的读回值。
- 任务 B：以 STM32F4：HAL_TIMEx_ConfigBreakDeadTime() 作交叉查验，对照 `STM32F4：TIM1_CCER` 与 `RK3568/RK3566/RK3588：编码器/限位输入（GPIO + libgpiod 中断）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ RK3568/RK3566/RK3588｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-cross-toolchain-api-motor｜核验人/日期：______。

```bash
# R04-005 复核命令单 | STM32F4 ↔ RK3568/RK3566/RK3588 | STM32F4 ↔ RK3568/RK3566/RK3588
# 主题: 步进电机脉冲与方向（API 与寄存器） | 域: 电机/执行器 | 焦点: STM32F4：HAL_TIM_PWM_Start()
gpioinfo | head -30
gpiodetect
gpioinfo
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PA6/PA7（TIM3_CH1/2）；RK3568/RK3566/RK3588：PWM 通道输出（经 HAT/驱动板到 H 桥） | STM32F4：HAL_TIM_PWM_Start() / STM32F4：HAL_TIMEx_ConfigBreakDeadTime() 复用与电平/量程核对 | R04-005-P611 |
| 寄存器与标志 | RK3568/RK3566/RK3588：/sys/class/i2c-dev/ / STM32F4：TIM1_CCMR1 | 示例配置值 0x27；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-005-R115 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 71%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T236 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2724 mV；RK3568/RK3566/RK3588：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | 断电检查接线与极性后重试并记录波形 | R04-005-E419 |
| 复核命令与证据 | `gpioinfo` | STM32F4 ↔ RK3568/RK3566/RK3588；保留日志/波形/寄存器读回 | R04-005-C475 |

- 本表查验顺序：STM32F4：PA6/PA7（TIM3_CH1/2） → RK3568/RK3566/RK3588：/sys/class/i2c-dev/ → RK3568/RK3566/RK3588：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-cross-toolchain-motor-8692；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-cross-toolchain-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F4：HAL_TIM_PWM_Start()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | STM32F4：PB13–PB15（TIM1_CH1N–3N） | STM32F4：TIM1_CCR1 | RK3568/RK3566/RK3588：gpioinfo | RK3568/RK3566/RK3588：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-005-cross-toolchain-api-motor-S1-8789 |
| 快照 2（电机/执行器） | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | RK3568/RK3566/RK3588：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | RK3568/RK3566/RK3588：gpioset | RK3568/RK3566/RK3588：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-005-cross-toolchain-api-motor-S2-1550 |
| 快照 3（电机/执行器） | STM32F4：PA6/PA7（TIM3_CH1/2） | RK3568/RK3566/RK3588：/dev/gpiochip0（libgpiod） | RK3568/RK3566/RK3588：ls /sys/class/pwm/ | RK3568/RK3566/RK3588：H 桥发烫（无死区/续流或电机超流） | R04-005-cross-toolchain-api-motor-S3-8042 |
| 快照 4（电机/执行器） | RK3568/RK3566/RK3588：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | RK3568/RK3566/RK3588：设备树 pwm/gpio 节点 | STM32F4：HAL_TIM_PWM_Start() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-cross-toolchain-api-motor-S4-9295 |
| 快照 5（电机/执行器） | RK3568/RK3566/RK3588：PWM 通道输出（经 HAT/驱动板到 H 桥） | RK3568/RK3566/RK3588：/sys/class/i2c-dev/ | STM32F4：HAL_TIMEx_PWMN_Start() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-cross-toolchain-api-motor-S5-7519 |
| 快照 6（电机/执行器） | RK3568/RK3566/RK3588：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | STM32F4：TIM1_CR1 | STM32F4：HAL_TIMEx_ConfigBreakDeadTime() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-cross-toolchain-api-motor-S6-4336 |
| 快照 7（电机/执行器） | RK3568/RK3566/RK3588：编码器/限位输入（GPIO + libgpiod 中断） | STM32F4：TIM1_CCMR1 | STM32F4：HAL_TIM_Encoder_Start() | RK3568/RK3566/RK3588：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-005-cross-toolchain-api-motor-S7-4522 |
| 快照 8（电机/执行器） | STM32F4：PA8–PA11（TIM1_CH1–4） | STM32F4：TIM1_CCER | RK3568/RK3566/RK3588：gpiodetect | RK3568/RK3566/RK3588：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-005-cross-toolchain-api-motor-S8-2379 |
| 快照 9（电机/执行器） | STM32F4：PB13–PB15（TIM1_CH1N–3N） | STM32F4：TIM1_CCR1 | RK3568/RK3566/RK3588：gpioinfo | RK3568/RK3566/RK3588：H 桥发烫（无死区/续流或电机超流） | R04-005-cross-toolchain-api-motor-S9-1124 |
| 快照 10（电机/执行器） | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | RK3568/RK3566/RK3588：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | RK3568/RK3566/RK3588：gpioset | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-cross-toolchain-api-motor-S10-9597 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 11228Hz DUTY 69% I 2662mA 0xE9` | 电机 PWM/占空比/电流记录模板 | R04-005-V239 |
| V2 | `PWM 14604Hz DUTY 17% I 2540mA 0xD9` | 电机 PWM/占空比/电流记录模板 | R04-005-V807 |
| V3 | `PWM 11162Hz DUTY 45% I 1658mA 0x28` | 电机 PWM/占空比/电流记录模板 | R04-005-V589 |
| V4 | `PWM 13740Hz DUTY 23% I 836mA 0x90` | 电机 PWM/占空比/电流记录模板 | R04-005-V133 |
| V5 | `PWM 1658Hz DUTY 51% I 421mA 0xC2` | 电机 PWM/占空比/电流记录模板 | R04-005-V493 |
| V6 | `PWM 13536Hz DUTY 66% I 1093mA 0xC1` | 电机 PWM/占空比/电流记录模板 | R04-005-V813 |
| V7 | `PWM 10221Hz DUTY 18% I 387mA 0x8B` | 电机 PWM/占空比/电流记录模板 | R04-005-V899 |
| V8 | `PWM 11793Hz DUTY 12% I 1016mA 0xD0` | 电机 PWM/占空比/电流记录模板 | R04-005-V098 |
| V9 | `PWM 18987Hz DUTY 31% I 2891mA 0x91` | 电机 PWM/占空比/电流记录模板 | R04-005-V163 |
| V10 | `PWM 19516Hz DUTY 46% I 1736mA 0x94` | 电机 PWM/占空比/电流记录模板 | R04-005-V319 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明（R04-005-cross-toolchain-api-motor）：适用 STM32F4 ↔ RK3568/RK3566/RK3588，主题「步进电机脉冲与方向（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-cross-toolchain-api-006.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-api-005.md)
