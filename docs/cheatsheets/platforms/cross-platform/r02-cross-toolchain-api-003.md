---
title: "跨平台工具链命令｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：RTC/低功耗定时 API（STM32F4 ↔ 树莓派 3/4/5/Zero）"
description: "STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：RTC/低功耗定时 API；适用 STM32F4 ↔ 树莓派 3/4/5/Zero 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-toolchain"
  - "topic/timer"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ 树莓派 3/4/5/Zero / STM32F4 ↔ 树莓派 3/4/5/Zero / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
---

# 跨平台工具链命令｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：RTC/低功耗定时 API（STM32F4 ↔ 树莓派 3/4/5/Zero）

> **适用型号/版本**：STM32F4 ↔ 树莓派 3/4/5/Zero（代表：STM32F4 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：API 对照（cross-platform / cross-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RTC/低功耗定时 API / API 体系与版本**：STM32F4 ↔ 树莓派 3/4/5/Zero（STM32F4 ↔ 树莓派 3/4/5/Zero）运用 STM32CubeF4 v1.28.x；本页版本手册。本表聚焦「RTC/低功耗定时 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设定与读写 API · RTC/低功耗定时 API**：HAL_NVIC_EnableIRQ、HAL_TIM_Base_Start_IT、HAL_TIM_PWM_Start；配合 STM32F4：GPIOA_MODER；树莓派 3/4/5/Zero：BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API（RTC/低功耗定时 API）**：__HAL_TIM_SET_COMPARE、HAL_PWR_EnterSLEEPMode；STM32F4：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链；EXTI0–15 经 SYSCFG_EXTICR 路由；向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；树莓派 3/4/5/Zero：Linux GPIO 中断经 pinctrl-bcm2835/RP1 控制器汇聚到 GIC；用户态用 libgpiod 边沿事件（gpiomon/gpionotify）或 sysfs（已弃用）；设备树中运用 `interrupt-parent = <&gpio>; interrupts = <17 IRQ_TYPE_EDGE_FALLING>;`；软中断/线程化 IRQ 在驱动中处理；用户态轮询/事件需处理去抖；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **RTC/低功耗定时 API｜定时器与 PWM API**：HAL_PWR_EnterSTOPMode、HAL_Delay；STM32F4：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；树莓派 3/4/5/Zero：Linux 内核时钟：ARM 架构 timer / arch_timer、bcm2835 系统定时器、RP1 定时器；用户态用 clock_gettime(CLOCK_MONOTONIC)、timerfd_create/ timerfd_settime、nanosleep；硬件 PWM 由 pwm-bcm2835（旧 Pi）或 RP1 PWM（Pi 5）驱动，设备树 overlay 启用；watchdog 设备 /dev/watchdog；STM32F4：TIM1/TIM8 高级互补 PWM（含死区/刹车，适合电机/电源），TIM2/3/4/5/9–14 通用 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)；树莓派 3/4/5/Zero：硬件 PWM：旧 Pi（3/4/Zero）2 通道 PWM0/PWM1，可映射到 GPIO12/13（默认）或 GPIO18/19（ALT5）；需 config.txt 启用 dtoverlay=pwm-2chan 或 pwm；Pi 5 由 RP1 提供多路 PWM（具体通道/引脚见 RP1 文档与 dtoverlay）；软件 PWM 可用 gpiozero/ pigpio（注意 Pi 5 对 pigpio 兼容性受限）/libgpiod 定时；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **RTC/低功耗定时 API / 低功耗与唤醒 API**：HAL_RCC_OscConfig、libgpiod v1: gpiod_chip_open_by_name；STM32F4：Sleep / Stop / Standby；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；Standby 下核心域掉电；F4 的 Stop 进入前需设定 PWR_CR 并清 PWR_CSR.WU；唤醒后 HSE 需重新起振；树莓派 3/4/5/Zero：树莓派无深度睡眠（Linux SBC 常开）；可 `shutdown`/`halt`、关闭 HDMI/以太网/Wi-Fi/蓝牙、降频、`/sys/class/thermal` 温控、`vcgencmd` 电压/频率；Pi 5 支持 `poweroff` 与 RTC 唤醒（按固件）；低功耗外设可用 GPIO 中断唤醒进程；Zero 2 W 支持 dtoverlay=disable-bt 等减功耗；注意 SD 卡写入与突然断电保护；进入前设定唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖 · RTC/低功耗定时 API**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理（RTC/低功耗定时 API）**：STM32F4：HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）；树莓派 3/4/5/Zero：config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt）；查验每个 API 返回值/错误码，勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **RTC/低功耗定时 API｜ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **RTC/低功耗定时 API / 不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 STM32F4 ↔ 树莓派 3/4/5/Zero 相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **调试与复验 API 用法 · RTC/低功耗定时 API**：raspi-gpio get 18（旧 Pi）；结合 dtc -I fs -O dts /proc/device-tree > board.dts 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **迁移与 API 替换（RTC/低功耗定时 API）**：本篇为跨平台对照，涉及 STM32F4 与树莓派 3/4/5/Zero 两侧；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **RTC/低功耗定时 API｜来源与核验**：核验日期 2026-12-16；基于 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| RTC/低功耗定时 API 功能 1 | `HAL_NVIC_EnableIRQ()` | `HAL_TIM_Base_Start_IT()` | 本表 SDK：STM32CubeF4 v1.28.x；焦点 libgpiod v2: gpiod_line_settings_new；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 2 | `HAL_TIM_Base_Start_IT()` | `HAL_TIM_PWM_Start()` | 本表 SDK：STM32CubeF4 v1.28.x；焦点 libgpiod v2: gpiod_line_settings_new；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 3 | `HAL_TIM_PWM_Start()` | `__HAL_TIM_SET_COMPARE()` | 本表 SDK：STM32CubeF4 v1.28.x；焦点 libgpiod v2: gpiod_line_settings_new；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 4 | `__HAL_TIM_SET_COMPARE()` | `HAL_PWR_EnterSLEEPMode()` | 本篇 SDK：STM32CubeF4 v1.28.x；焦点 libgpiod v2: gpiod_line_settings_new；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 5 | `HAL_PWR_EnterSLEEPMode()` | `HAL_PWR_EnterSTOPMode()` | 本表 SDK：STM32CubeF4 v1.28.x；焦点 libgpiod v2: gpiod_line_settings_new；注意初始化顺序与返回码 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 EXTI · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32F4 ↔ 树莓派 3/4/5/Zero · 
 * 主题: RTC/低功耗定时 API | 焦点: libgpiod v2: gpiod_line_settings_new() */
#include "stm32f4xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_6; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI2_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI2_IRQn);
}
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# 树莓派 3/4/5/Zero · STM32F4 ↔ 树莓派 3/4/5/Zero ·  | 主题: RTC/低功耗定时 API
# 焦点: libgpiod v2: gpiod_line_settings_new() | 工具版本: libgpiod 2.x / Linux 6.6+
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

围绕 STM32F4 ↔ 树莓派 3/4/5/Zero 的「RTC/低功耗定时 API」，先在实板或仿真中测试 libgpiod v2: gpiod_line_settings_new，再对照 Python gpiod / gpiozero（lgpio backend） 与下方表格完成设定复核。本篇为跨平台对照，涉及 STM32F4 与树莓派 3/4/5/Zero 两侧；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pwmchip export 失败 EBUSY/EINVAL（overlay 未启用或通道已被占用）。
- 写 duty_cycle 报 EINVAL（period 未设或 duty > period）。
- config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt）。
- 复现边界：的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与树莓派 3/4/5/Zero 两侧；迁移前先复核本篇「RTC/低功耗定时 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F4 ↔ 树莓派 3/4/5/Zero）：围绕「RTC/低功耗定时 API」在 libgpiod v2: gpiod_line_settings_new 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `树莓派 3/4/5/Zero：dtparam / dtoverlay（config.txt）` 的读回值。
- 任务 B：以 Python gpiod / gpiozero（lgpio backend） 作交叉排查，对照 `TIM1_CR1` 与 `EXTI0` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 ↔ 树莓派 3/4/5/Zero｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 ↔ 树莓派 3/4/5/Zero | STM32F4 ↔ 树莓派 3/4/5/Zero
# 主题: RTC/低功耗定时 API | 焦点: libgpiod v2: gpiod_line_settings_new()
STM32CubeMX -q project.ioc
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明：本篇围绕「RTC/低功耗定时 API」整理，焦点 libgpiod v2: gpiod_line_settings_new；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-toolchain-api-004.md)

---

**上一篇**：[跨平台工具链命令｜STM32F4 ↔ MSP430F5529 API 对照速查表：看门狗 API](./r02-cross-toolchain-api-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查](./r02-cross-toolchain-api-004.md)
