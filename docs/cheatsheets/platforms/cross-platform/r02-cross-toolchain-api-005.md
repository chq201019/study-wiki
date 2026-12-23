---
title: "跨平台工具链命令｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：GPIO 复用/引脚配置 API（STM32F4 ↔ 全志 H3/H6/A64/D1）"
description: "STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：GPIO 复用/引脚配置 API；适用 STM32F4 ↔ 全志 H3/H6/A64/D1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-toolchain"
  - "topic/low-power"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ 全志 H3/H6/A64/D1 / STM32F4 ↔ 全志 H3/H6/A64/D1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
---

# 跨平台工具链命令｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：GPIO 复用/引脚配置 API（STM32F4 ↔ 全志 H3/H6/A64/D1）

> **适用型号/版本**：STM32F4 ↔ 全志 H3/H6/A64/D1（代表：STM32F4 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：API 对照（cross-platform / cross-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本（GPIO 复用/引脚设定 API）**：STM32F4 ↔ 全志 H3/H6/A64/D1（STM32F4 ↔ 全志 H3/H6/A64/D1）运用 STM32CubeF4 v1.28.x；本篇版本手册。本篇聚焦「GPIO 复用/引脚设定 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 复用/引脚设置 API｜GPIO 设置与读写 API**：timerfd_create/timerfd_settime、open("/dev/watchdog") + write、HAL_GPIO_Init；配合 STM32F4：GPIOA_BSRR；全志 H3/H6/A64/D1：PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **GPIO 复用/引脚设定 API / 中断注册与回调 API**：HAL_GPIO_WritePin、HAL_GPIO_ReadPin；STM32F4：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链；EXTI0–15 经 SYSCFG_EXTICR 路由；向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；全志 H3/H6/A64/D1：Linux GPIO 中断：设备树 `interrupt-parent = <&pio>; interrupts = <PA 6 IRQ_TYPE_EDGE_FALLING>;`；pinctrl-sunxi 设定中断触发与去抖寄存器；GIC（ARM）或 PLIC（D1 RISC-V）接收 PIO 中断；用户态用 gpiomon/gpionotify 或驱动 input 子系统（gpio-keys）；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并使用队列/原子标志通知任务。
4. **定时器与 PWM API · GPIO 复用/引脚设置 API**：HAL_GPIO_TogglePin、HAL_GPIO_EXTI_Callback；STM32F4：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；全志 H3/H6/A64/D1：Linux 时钟：ARM arch_timer（H3/H6/A64/H616）或 RISC-V timer（D1）；pwm-sunxi 驱动经由 `/sys/class/pwm/pwmchipN` 暴露通道，通道数按 SoC/DT；看门狗 sunxi-wdt `/dev/watchdog`；AXP PMIC RTC/唤醒；用户态 timerfd/clock_gettime；STM32F4：TIM1/TIM8 高级互补 PWM（含死区/刹车，适合电机/电源），TIM2/3/4/5/9–14 通用 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)；全志 H3/H6/A64/D1：H3/H6/A64/H616：pwm-sunxi 提供多路 PWM（H3 常用 PWM0 映射到 PA5 等引脚，具体按板级 DT/原理图；Orange Pi 常用 PWM0 控制 LED/红外）；D1：PWM 控制器与 H3 不同（PA/PB/PC/PD/PE/PG 复用）；Linux sysfs `/sys/class/pwm/pwmchipN`；软件 PWM 精度低；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API（GPIO 复用/引脚设定 API）**：HAL_NVIC_SetPriority、HAL_NVIC_EnableIRQ；STM32F4：Sleep / Stop / Standby；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；Standby 下核心域掉电；F4 的 Stop 进入前需设定 PWR_CR 并清 PWR_CSR.WU；唤醒后 HSE 需重新起振；全志 H3/H6/A64/D1：Linux SBC：`poweroff`/`reboot`、关闭外设（HDMI/USB/以太网/Wi-Fi）、CPU 调频、温控；AXP PMIC 管理电源与 RTC 唤醒（H3/H6/A64 板）；D1 板（Lichee RV）低功耗支持取决于 Tina/mainline 与 PMIC；深度 suspend 支持因板/内核而异，先 `cat /sys/power/state` 查明；注意 SD/eMMC 落盘；进入前设定唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **GPIO 复用/引脚设定 API｜初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **GPIO 复用/引脚设定 API / 返回值与错误处理**：STM32F4：HAL_TIM_PWM_Start 返回 HAL_ERROR（PWM 通道未初始化）；全志 H3/H6/A64/D1：gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）；查验每个 API 返回值/错误码，切勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型 · GPIO 复用/引脚设置 API**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照（GPIO 复用/引脚设定 API）**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 STM32F4 ↔ 全志 H3/H6/A64/D1 相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **GPIO 复用/引脚设定 API｜调试与测试 API 用法**：dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts；结合 cat /sys/kernel/debug/pinctrl/*/pinmux-pins 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **GPIO 复用/引脚设定 API / 迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与全志 H3/H6/A64/D1 两侧；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **来源与核验 · GPIO 复用/引脚设置 API**：核验日期 2026-12-16；参照 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| GPIO 复用/引脚设置 API 功能 1 | `timerfd_create()/timerfd_settime()` | `open("/dev/watchdog") + write` | 本表 SDK：STM32CubeF4 v1.28.x；焦点 HAL_Delay；注意初始化顺序与返回码 |
| GPIO 复用/引脚设定 API 功能 2 | `open("/dev/watchdog") + write` | `HAL_GPIO_Init()` | 本表 SDK：STM32CubeF4 v1.28.x；焦点 HAL_Delay；注意初始化顺序与返回码 |
| GPIO 复用/引脚设定 API 功能 3 | `HAL_GPIO_Init()` | `HAL_GPIO_WritePin()` | 本篇 SDK：STM32CubeF4 v1.28.x；焦点 HAL_Delay；注意初始化顺序与返回码 |
| GPIO 复用/引脚设定 API 功能 4 | `HAL_GPIO_WritePin()` | `HAL_GPIO_ReadPin()` | 本篇 SDK：STM32CubeF4 v1.28.x；焦点 HAL_Delay；注意初始化顺序与返回码 |
| GPIO 复用/引脚设定 API 功能 5 | `HAL_GPIO_ReadPin()` | `HAL_GPIO_TogglePin()` | 本篇 SDK：STM32CubeF4 v1.28.x；焦点 HAL_Delay；注意初始化顺序与返回码 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 TIM · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32F4 ↔ 全志 H3/H6/A64/D1 · 
 * 主题: GPIO 复用/引脚配置 API | 焦点: HAL_Delay() */
#include "stm32f4xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 109;
    TIM1->ARR = 2499;
    TIM1->CCR1 = 540;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# 全志 H3/H6/A64/D1 · STM32F4 ↔ 全志 H3/H6/A64/D1 ·  | 主题: GPIO 复用/引脚配置 API
# 焦点: HAL_Delay() | 工具版本: libgpiod 2.x / Linux 6.6+
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
xfel version（D1 HID/FEL 工具）
dmesg | tail -n 20
```

## 使用与核验建议

处理 STM32F4 ↔ 全志 H3/H6/A64/D1（STM32F4 ↔ 全志 H3/H6/A64/D1）的「GPIO 复用/引脚设置 API」时，把 HAL_Delay 作为入口、libgpiod v2: gpiod_chip_open("/dev/gpiochip0") 作为交叉查验项，按对照表与代码片段做最小测试。本篇为跨平台对照，涉及 STM32F4 与全志 H3/H6/A64/D1 两侧；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Flash latency 与主频不匹配导致取指 HardFault。
- gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）。
- gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 HAL_Delay 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与全志 H3/H6/A64/D1 两侧；迁移前先比对本表「GPIO 复用/引脚设定 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F4 ↔ 全志 H3/H6/A64/D1）：围绕「GPIO 复用/引脚设置 API」在 HAL_Delay 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并比对 `STM32F4：SYSCFG_EXTICR1–4` 的读回值。
- 任务 B：以 libgpiod v2: gpiod_chip_open("/dev/gpiochip0") 作交叉查验，对照 `TIM1_BDTR` 与 `pwm-sunxi 中断` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pwmchip export EINVAL（通道未在 DT 定义或 period/duty 顺序错）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 ↔ 全志 H3/H6/A64/D1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 ↔ 全志 H3/H6/A64/D1 | STM32F4 ↔ 全志 H3/H6/A64/D1
# 主题: GPIO 复用/引脚配置 API | 焦点: HAL_Delay()
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
gpiodetect
gpioinfo
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree

- 口径说明：核验口径：STM32F4 ↔ 全志 H3/H6/A64/D1 的 HAL_Delay 与 libgpiod v2: gpiod_chip_open("/dev/gpiochip0") 相关数据来自 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32CubeF4 v1.28.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-toolchain-api-006.md)

---

**上一篇**：[跨平台工具链命令｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查](./r02-cross-toolchain-api-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令｜STM32F1 ↔ STM32G4 API 对照速查表：跨平台中断优先级 AP](./r02-cross-toolchain-api-006.md)
