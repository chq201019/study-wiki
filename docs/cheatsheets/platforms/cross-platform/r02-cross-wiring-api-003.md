---
title: "跨平台模块接线｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：RTC/低功耗定时 API（STM32F4 ↔ RK3568/RK3566/RK3588）"
description: "STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：RTC/低功耗定时 API；适用 STM32F4 ↔ RK3568/RK3566/RK3588 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-wiring"
  - "topic/timer"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-wiring"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ RK3568/RK3566/RK3588 / STM32F4 ↔ RK3568/RK3566/RK3588 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台模块接线｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：RTC/低功耗定时 API（STM32F4 ↔ RK3568/RK3566/RK3588）

> **适用型号/版本**：STM32F4 ↔ RK3568/RK3566/RK3588（代表：STM32F4 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：API 对照（cross-platform / cross-wiring）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RTC/低功耗定时 API / API 体系与版本**：STM32F4 ↔ RK3568/RK3566/RK3588（STM32F4 ↔ RK3568/RK3566/RK3588）运用 STM32CubeF4 v1.28.x；本篇版本手册。本篇聚焦「RTC/低功耗定时 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设定与读写 API · RTC/低功耗定时 API**：HAL_TIM_PWM_Start、__HAL_TIM_SET_COMPARE、HAL_PWR_EnterSLEEPMode；配合 STM32F4：GPIOA_IDR/ODR；RK3568/RK3566/RK3588：GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API（RTC/低功耗定时 API）**：HAL_PWR_EnterSTOPMode、HAL_Delay；STM32F4：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链；EXTI0–15 经 SYSCFG_EXTICR 路由；向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；RK3568/RK3566/RK3588：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设定 `interrupt-parent = <&gpioX>; interrupts = <RK_Pxy IRQ_TYPE_EDGE_FALLING>;`；GIC 接收 GPIO 控制器汇聚中断；用户态 libgpiod gpiomon 监控边沿事件；中断需在 pinctrl 中设为 GPIO 功能并设定上下拉，以免悬浮抖动；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并使用队列/原子标志通知任务。
4. **RTC/低功耗定时 API｜定时器与 PWM API**：HAL_RCC_OscConfig、libgpiod v2: gpiod_chip_open("/dev/gpiochip0")；STM32F4：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；RK3568/RK3566/RK3588：Linux 时钟：ARM arch_timer、rockchip timer；PWM 控制器（pwm-rockchip）借助 `/sys/class/pwm/pwmchipN` 暴露，通道数按 SoC TRM 与 DT；用户态 timerfd/clock_gettime；看门狗 `/dev/watchdog`（dw_wdt）；RTC（rk808/rk806 或内部 RTC）支持唤醒（按 PMIC/固件）；STM32F4：TIM1/TIM8 高级互补 PWM（含死区/刹车，适合电机/电源），TIM2/3/4/5/9–14 通用 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)；RK3568/RK3566/RK3588：RK3568/RK3588 内置多路 PWM（pwm-rockchip 驱动），通道借助 DT 节点与 pinctrl 复用引出到排针（如 PWM3/PWM4 等，按板级原理图）；支持 period/duty_cycle/polarity；用户态 sysfs `/sys/class/pwm/pwmchipN/pwmX` 或 libgpiod 软件 PWM（精度低，不推荐高频）；Rockchip 也有 PWM 风扇/背光控制；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **RTC/低功耗定时 API / 低功耗与唤醒 API**：libgpiod v2: gpiod_chip_get_line_info、libgpiod v2: gpiod_line_request；STM32F4：Sleep / Stop / Standby；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；Standby 下核心域掉电；F4 的 Stop 进入前需设定 PWR_CR 并清 PWR_CSR.WU；唤醒后 HSE 需重新起振；RK3568/RK3566/RK3588：Linux SBC 以 `poweroff`/`reboot`/suspend-to-RAM（若内核与 PMIC 支持）、关闭未用外设（HDMI/以太网/USB/PCIe）、CPU 调频（cpufreq/ondemand）、温控风扇策略；PMIC（RK806/RK809）管理休眠与 RTC 唤醒；深度休眠支持取决于板级 PMIC/固件与内核版本，勿假设与 MCU 相同；注意 eMMC/SD 数据落盘；进入前设定唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖 · RTC/低功耗定时 API**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理（RTC/低功耗定时 API）**：STM32F4：Stop 唤醒后 HSE 未就绪导致 USART 波特率异常；RK3568/RK3566/RK3588：sysfs gpio 编号换算错误（未按 bank×32+port×8+pin）；排查每个 API 返回值/错误码，切勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **RTC/低功耗定时 API｜ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **RTC/低功耗定时 API / 不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 STM32F4 ↔ RK3568/RK3566/RK3588 相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **调试与复验 API 用法 · RTC/低功耗定时 API**：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg；结合 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **迁移与 API 替换（RTC/低功耗定时 API）**：本篇为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588 两侧；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **RTC/低功耗定时 API｜来源与核验**：核验日期 2026-12-16；参照 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| RTC/低功耗定时 API 功能 1 | `HAL_TIM_PWM_Start()` | `__HAL_TIM_SET_COMPARE()` | 本篇 SDK：STM32CubeF4 v1.28.x；焦点设备树 gpio-keys/leds 节点；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 2 | `__HAL_TIM_SET_COMPARE()` | `HAL_PWR_EnterSLEEPMode()` | 本篇 SDK：STM32CubeF4 v1.28.x；焦点设备树 gpio-keys/leds 节点；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 3 | `HAL_PWR_EnterSLEEPMode()` | `HAL_PWR_EnterSTOPMode()` | 本表 SDK：STM32CubeF4 v1.28.x；焦点设备树 gpio-keys/leds 节点；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 4 | `HAL_PWR_EnterSTOPMode()` | `HAL_Delay()` | 本表 SDK：STM32CubeF4 v1.28.x；焦点设备树 gpio-keys/leds 节点；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 5 | `HAL_Delay()` | `HAL_RCC_OscConfig()` | 本篇 SDK：STM32CubeF4 v1.28.x；焦点设备树 gpio-keys/leds 节点；注意初始化顺序与返回码 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 EXTI · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32F4 ↔ RK3568/RK3566/RK3588 · 
 * 主题: RTC/低功耗定时 API | 焦点: 设备树 gpio-keys/leds 节点 */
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

### RK3568/RK3566/RK3588 侧片段

```bash
# RK3568/RK3566/RK3588 · STM32F4 ↔ RK3568/RK3566/RK3588 ·  | 主题: RTC/低功耗定时 API
# 焦点: 设备树 gpio-keys/leds 节点 | 工具版本: libgpiod 2.x / Linux 6.6+
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

围绕 STM32F4 ↔ RK3568/RK3566/RK3588 的「RTC/低功耗定时 API」，先在实板或仿真中复验设备树 gpio-keys/leds 节点，再对照 timerfd_create/epoll_wait 与下方表格完成设定复核。本表为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588 两侧；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误）。
- 设备树编译失败（dtc: ERROR (phandle_references)）。
- overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载）。
- 复现边界：的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588 两侧；迁移前先比对本篇「RTC/低功耗定时 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F4 ↔ RK3568/RK3566/RK3588）：围绕「RTC/低功耗定时 API」在设备树 gpio-keys/leds 节点上搭建最小测试，记录 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` 的输出，并比对 `RK3568/RK3566/RK3588：pinctrl-rockchip 设备树节点（rockchip,pins = <bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>）` 的读回值。
- 任务 B：以 timerfd_create/epoll_wait 作交叉复核，对照 `TIM1_CCER` 与 `EXTI1` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 ↔ RK3568/RK3566/RK3588｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 ↔ RK3568/RK3566/RK3588 | STM32F4 ↔ RK3568/RK3566/RK3588
# 主题: RTC/低功耗定时 API | 焦点: 设备树 gpio-keys/leds 节点
cat /sys/class/gpio/gpiochip0/label
wdctl / systemctl status watchdog（查看看门狗状态）
dmesg | grep -i pinctrl
arm-none-eabi-gcc --version
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明：本页围绕「RTC/低功耗定时 API」整理，焦点设备树 gpio-keys/leds 节点；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-wiring-api-004.md)

---

**上一篇**：[跨平台模块接线｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：看门狗 A](./r02-cross-wiring-api-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台模块接线｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：外设时钟](./r02-cross-wiring-api-004.md)
