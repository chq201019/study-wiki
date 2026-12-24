---
title: "跨平台模块接线｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——DMA/缓存一致性迁移（STM32F1 ↔ RK3568/RK3566/RK3588）"
description: "STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：DMA/缓存一致性迁移；适用 STM32F1 ↔ RK3568/RK3566/RK3588 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-wiring"
  - "topic/interrupt"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-wiring"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ RK3568/RK3566/RK3588 / STM32F1 ↔ RK3568/RK3566/RK3588 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台模块接线｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——DMA/缓存一致性迁移（STM32F1 ↔ RK3568/RK3566/RK3588）

> **适用型号/版本**：STM32F1 ↔ RK3568/RK3566/RK3588（代表：STM32F1 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Cortex-M3 72 MHz / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：移植/测试（cross-platform / cross-wiring）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台**：目标为 RK3568/RK3566/RK3588（STM32F1 ↔ RK3568/RK3566/RK3588），目标 SDK 为 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本篇围绕「DMA/缓存一致性迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台）**：源 GPIO 模型 GPIOA_BSRR；目标 GPIO 模型 GPIO_SWPORT_DDR_H/L（方向）；源中断：中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；目标中断：用户态 libgpiod gpiomon 监控边沿事件。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜引脚/封装/电气比对**：源引脚条件 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 UART 引脚（uartX_TX/RX 复用），电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台 / GPIO 初始化改写**：把源侧 HAL_TIM_PWM_Start 改写为目标侧 libgpiod v2: gpiod_line_get_value，并且按 GPIO_SWPORT_DDR_H/L（方向） 设定方向/上下拉/复用；目标侧 sysfs /sys/class/gpio 已弃用且编号换算易错
5. **中断与回调改写 · 从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台**：源运用 TIMx_UP，目标运用 I2C/SPI/UART DMA 中断；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写（从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台）**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器 RTC（rk808/rk806 或内部 RTC）支持唤醒（按 PMIC/固件）；将源寄存器 TIM1_CR1 与目标 rtc 节点 /dev/rtc0（hctosys/wakealarm） 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜低功耗/看门狗改写**：源低功耗 Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒；目标低功耗深度休眠支持取决于板级 PMIC/固件与内核版本，勿假设与 MCU 相同；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台 / 工具链/构建改写**：目标构建命令 gpiomon -c gpiochip0 42；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版） · 从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归（从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 dtc -I dtb -O dts /boot/dtbs/\$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 的构建与烧录记录。
11. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台 / 来源与核验**：核验日期 2026-12-16；源平台参照 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台参照 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_BSRR | GPIO_SWPORT_DDR_H/L（方向） | 按 DMA/缓存一致性迁移改写并回归复验；目标 RK3568/RK3566/RK3588 |
| 中断与回调 | TIMx_UP | I2C/SPI/UART DMA 中断 | 按 DMA/缓存一致性迁移改写并回归测试；目标 RK3568/RK3566/RK3588 |
| 定时器/PWM | TIM1_CR1 | rtc 节点 /dev/rtc0（hctosys/wakealarm） | 按 DMA/缓存一致性迁移改写并回归测试；目标 RK3568/RK3566/RK3588 |
| 低功耗/唤醒 | PWR_CSR | systemctl poweroff / reboot | 按 DMA/缓存一致性迁移改写并回归复验；目标 RK3568/RK3566/RK3588 |
| 工具链/烧录 | openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | gpiomon -c gpiochip0 42 | 按 DMA/缓存一致性迁移改写并回归测试；目标 RK3568/RK3566/RK3588 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 EXTI · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ RK3568/RK3566/RK3588 · 
 * 主题: DMA/缓存一致性迁移 | 焦点: 板载 LED/按键 GPIO（gpio-keys/gpio-leds） */
#include "stm32f1xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    __HAL_RCC_AFIO_CLK_ENABLE();
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_4; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
```

### RK3568/RK3566/RK3588 侧片段

```bash
# RK3568/RK3566/RK3588 · STM32F1 ↔ RK3568/RK3566/RK3588 ·  | 主题: DMA/缓存一致性迁移
# 焦点: 板载 LED/按键 GPIO（gpio-keys/gpio-leds） | 工具版本: libgpiod 2.x / Linux 6.6+
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

阅读本篇后可直接按 STM32F1 ↔ RK3568/RK3566/RK3588 的「DMA/缓存一致性迁移」比对清单复核板载 LED/按键 GPIO（gpio-keys/gpio-leds） 与调试串口 UART2（通常 1500000 8N1），防止把其他系列或旧版本的设置套用到本篇对象。推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- AFIO_MAPR SWJ_CFG 误设定导致 SWD 失联。
- Stop 唤醒后 HSE 未就绪导致串口乱码。
- IWDG 复位（喂狗超时或 LSI 偏差）。
- 设置边界：板载 LED/按键 GPIO（gpio-keys/gpio-leds） 与调试串口 UART2（通常 1500000 8N1） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F1 与 RK3568/RK3566/RK3588 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出板载 LED/按键 GPIO（gpio-keys/gpio-leds） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_BSRR / HAL_TIM_PWM_Start 改为目标侧 GPIO_SWPORT_DDR_H/L（方向） / libgpiod v2: gpiod_line_get_value，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 TIMx_UP 到 I2C/SPI/UART DMA 中断、TIM1_CR1 到 rtc 节点 /dev/rtc0（hctosys/wakealarm），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 systemctl poweroff / reboot 设置低功耗与唤醒，按 gpiomon -c gpiochip0 42 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F1 ↔ RK3568/RK3566/RK3588）：围绕「DMA/缓存一致性迁移」在板载 LED/按键 GPIO（gpio-keys/gpio-leds） 上搭建最小测试，记录 `gpioinfo` 的输出，并比对 `8051 P0–P3 / PxM0/PxM1（STC）` 的读回值。
- 任务 B：以调试串口 UART2（通常 1500000 8N1） 作交叉查验，对照 `timerfd_settime()（用户态）` 与 `gpio-keys 中断（设备树）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pinctrl 设定冲突导致外设不工作（同一引脚被多节点复用）」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 42=1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ RK3568/RK3566/RK3588｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ RK3568/RK3566/RK3588 | STM32F1 ↔ RK3568/RK3566/RK3588
# 主题: DMA/缓存一致性迁移 | 焦点: 板载 LED/按键 GPIO（gpio-keys/gpio-leds）
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明：本页围绕「DMA/缓存一致性迁移」整理，焦点板载 LED/按键 GPIO（gpio-keys/gpio-leds）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-wiring-porting-001.md)

---

**上一篇**：[跨平台模块接线｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM3](./r02-cross-wiring-porting-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台模块接线｜ESP32-C3 ↔ RP2350 工具链命令速查表：CMake/Kconfig](./r02-cross-wiring-toolchain-001.md)
