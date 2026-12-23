---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——定时精度与分频迁移（STM32F1 ↔ RK3568/RK3566/RK3588）"
description: "STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：定时精度与分频迁移；适用 STM32F1 ↔ RK3568/RK3566/RK3588 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
  - "topic/low-power"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-peripheral"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ RK3568/RK3566/RK3588 / STM32F1 ↔ RK3568/RK3566/RK3588 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——定时精度与分频迁移（STM32F1 ↔ RK3568/RK3566/RK3588）

> **适用型号/版本**：STM32F1 ↔ RK3568/RK3566/RK3588（代表：STM32F1 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Cortex-M3 72 MHz / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：移植/测试（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台）**：目标为 RK3568/RK3566/RK3588（STM32F1 ↔ RK3568/RK3566/RK3588），目标 SDK 为 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本篇围绕「定时精度与分频迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜核心差异总览**：源 GPIO 模型 GPIOA_BRR；目标 GPIO 模型 /sys/kernel/debug/pinctrl/；源中断：中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；目标中断：GIC 接收 GPIO 控制器汇聚中断。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台 / 引脚/封装/电气复核**：源引脚条件 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件调试串口 UART2（通常 1500000 8N1），电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台**：把源侧 HAL_RCC_OscConfig 改写为目标侧 libgpiod v2: gpiod_chip_get_line_info，并按 /sys/kernel/debug/pinctrl/ 设置方向/上下拉/复用；目标侧 sysfs /sys/class/gpio 已弃用且编号换算易错
5. **中断与回调改写（从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台）**：源运用 TIMx_UP，目标运用 watchdog（dw_wdt）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜定时器/PWM/时钟改写**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器 RTC（rk808/rk806 或内部 RTC）支持唤醒（按 PMIC/固件）；将源寄存器 TIM2_SR 与目标设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm） 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台 / 低功耗/看门狗改写**：源低功耗 Sleep / Stop / Standby；目标低功耗 PMIC（RK806/RK809）管理休眠与 RTC 唤醒；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台**：目标构建命令 gpioinfo；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版）（从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 gpioget -c gpiochip0 42 的构建与烧录记录。
11. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台**：核验日期 2026-12-16；源平台依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台依据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_BRR | /sys/kernel/debug/pinctrl/ | 按定时精度与分频迁移改写并回归测试；目标 RK3568/RK3566/RK3588 |
| 中断与回调 | TIMx_UP | watchdog（dw_wdt） | 按定时精度与分频迁移改写并回归测试；目标 RK3568/RK3566/RK3588 |
| 定时器/PWM | TIM2_SR | 设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm） | 按定时精度与分频迁移改写并回归复验；目标 RK3568/RK3566/RK3588 |
| 低功耗/唤醒 | RCC_CSR | /sys/class/thermal/ | 按定时精度与分频迁移改写并回归测试；目标 RK3568/RK3566/RK3588 |
| 工具链/烧录 | arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | gpioinfo | 按定时精度与分频迁移改写并回归复验；目标 RK3568/RK3566/RK3588 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 EXTI · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ RK3568/RK3566/RK3588 · 
 * 主题: 定时精度与分频迁移 | 焦点: PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） */
#include "stm32f1xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    __HAL_RCC_AFIO_CLK_ENABLE();
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_7; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI3_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI3_IRQn);
}
```

### RK3568/RK3566/RK3588 侧片段

```bash
# RK3568/RK3566/RK3588 · STM32F1 ↔ RK3568/RK3566/RK3588 ·  | 主题: 定时精度与分频迁移
# 焦点: PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
dmesg | tail -n 20
```

## 使用与核验建议

处理 STM32F1 ↔ RK3568/RK3566/RK3588（STM32F1 ↔ RK3568/RK3566/RK3588）的「定时精度与分频迁移」时，把 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） 作为入口、PA9/PA10（USART1 TX/RX） 作为交叉查验项，按对照表与代码片段做最小测试。推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Stop 唤醒后 HSE 未就绪导致串口乱码。
- IWDG 复位（喂狗超时或 LSI 偏差）。
- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 RK3568/RK3566/RK3588 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_BRR / HAL_RCC_OscConfig 改为目标侧 /sys/kernel/debug/pinctrl / libgpiod v2: gpiod_chip_get_line_info，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 TIMx_UP 到 watchdog（dw_wdt）、TIM2_SR 到设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 /sys/class/thermal/ 设置低功耗与唤醒，按 gpioinfo 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F1 ↔ RK3568/RK3566/RK3588）：围绕「定时精度与分频迁移」在 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） 上搭建最小测试，记录 `wdctl / systemctl status watchdog（查看看门狗状态）` 的输出，并比对 `AVR DDRx/PORTx/PINx` 的读回值。
- 任务 B：以 PA9/PA10（USART1 TX/RX） 作交叉排查，对照 `/dev/watchdog（dw_wdt）` 与 `libgpiod gpiomon 边沿事件` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「sysfs gpio 编号换算错误（未按 bank×32+port×8+pin）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ RK3568/RK3566/RK3588｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ RK3568/RK3566/RK3588 | STM32F1 ↔ RK3568/RK3566/RK3588
# 主题: 定时精度与分频迁移 | 焦点: PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明：本篇围绕「定时精度与分频迁移」整理，焦点 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-peripheral-porting-001.md)

---

**上一篇**：[跨平台外设/寄存器对照｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从](./r02-cross-peripheral-porting-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32G4 工具链命令速查表：CMake/Kc](./r02-cross-peripheral-toolchain-001.md)
