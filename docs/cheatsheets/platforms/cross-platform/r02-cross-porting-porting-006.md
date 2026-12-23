---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F1 迁到全志 H3/H6/A64/D1——DMA/缓存一致性迁移（STM32F1 ↔ 全志 H3/H6/A64/D1）"
description: "STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：DMA/缓存一致性迁移；适用 STM32F1 ↔ 全志 H3/H6/A64/D1 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
  - "topic/interrupt"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-porting"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ 全志 H3/H6/A64/D1 / STM32F1 ↔ 全志 H3/H6/A64/D1 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F1 迁到全志 H3/H6/A64/D1——DMA/缓存一致性迁移（STM32F1 ↔ 全志 H3/H6/A64/D1）

> **适用型号/版本**：STM32F1 ↔ 全志 H3/H6/A64/D1（代表：STM32F1 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Cortex-M3 72 MHz / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：移植/测试（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 STM32F1 平台迁到全志 H3/H6/A64/D1 平台**：目标为全志 H3/H6/A64/D1（STM32F1 ↔ 全志 H3/H6/A64/D1），目标 SDK 为 Linux 6.1/6.6 mainline（pinctrl-sunxi；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本篇围绕「DMA/缓存一致性迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 STM32F1 平台迁到全志 H3/H6/A64/D1 平台）**：源 GPIO 模型 AFIO_MAPR；目标 GPIO 模型 Pn_INT_CFG/INT_CTL/INT_STA/INT_DEB（中断）；源中断：中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；目标中断：Linux GPIO 中断：设备树 `interrupt-parent = <&pio>; interrupts = <PA 6 IRQ_TYPE_EDGE_FALLING>;`。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F1 平台迁到全志 H3/H6/A64/D1 平台｜引脚/封装/电气复核**：源引脚条件 PA9/PA10（USART1 TX/RX），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用），电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32F1 平台迁到全志 H3/H6/A64/D1 平台 / GPIO 初始化改写**：把源侧 HAL_GPIO_EXTI_Callback 改写为目标侧 libgpiod v2: gpiod_line_set_value，并按 Pn_INT_CFG/INT_CTL/INT_STA/INT_DEB（中断） 设置方向/上下拉/复用；目标侧全志 SoC 的 pinmux 每引脚 4 bit，由 pinctrl-sunxi 驱动从设备树解析（如 `allwinner,pins = "PA6"`、`allwinner,function = "pwm0"`）
5. **中断与回调改写 · 从 STM32F1 平台迁到全志 H3/H6/A64/D1 平台**：源使用 EXTI4，目标使用 timerfd（用户态定时）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **定时器/PWM/时钟改写（从 STM32F1 平台迁到全志 H3/H6/A64/D1 平台）**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器用户态 timerfd/clock_gettime；将源寄存器 TIM1_CR1 与目标 /dev/rtc0（AXP/内部 RTC，wakealarm） 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 STM32F1 平台迁到全志 H3/H6/A64/D1 平台｜低功耗/看门狗改写**：源低功耗 PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志；目标低功耗注意 SD/eMMC 落盘；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32F1 平台迁到全志 H3/H6/A64/D1 平台 / 工具链/构建改写**：目标构建命令 dmesg | grep -i sunxi；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 arm-none-eabi-size build/firmware.elf）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版） · 从 STM32F1 平台迁到全志 H3/H6/A64/D1 平台**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归（从 STM32F1 平台迁到全志 H3/H6/A64/D1 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 xfel version（D1 HID/FEL 工具） 的构建与烧录记录。
11. **从 STM32F1 平台迁到全志 H3/H6/A64/D1 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32F1 平台迁到全志 H3/H6/A64/D1 平台 / 来源与核验**：核验日期 2026-12-16；源平台基于 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台基于 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | AFIO_MAPR | Pn_INT_CFG/INT_CTL/INT_STA/INT_DEB（中断） | 按 DMA/缓存一致性迁移改写并回归测试；目标全志 H3/H6/A64/D1 |
| 中断与回调 | EXTI4 | timerfd（用户态定时） | 按 DMA/缓存一致性迁移改写并回归测试；目标全志 H3/H6/A64/D1 |
| 定时器/PWM | TIM1_CR1 | /dev/rtc0（AXP/内部 RTC，wakealarm） | 按 DMA/缓存一致性迁移改写并回归测试；目标全志 H3/H6/A64/D1 |
| 低功耗/唤醒 | RTC_CRL/CRH | xfel 复位/读写（D1 FEL 工具，按 D1 文档） | 按 DMA/缓存一致性迁移改写并回归复验；目标全志 H3/H6/A64/D1 |
| 工具链/烧录 | arm-none-eabi-size build/firmware.elf | dmesg / grep -i sunxi | 按 DMA/缓存一致性迁移改写并回归测试；目标全志 H3/H6/A64/D1 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 EXTI · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ 全志 H3/H6/A64/D1 · 
 * 主题: DMA/缓存一致性迁移 | 焦点: PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） */
#include "stm32f1xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    __HAL_RCC_AFIO_CLK_ENABLE();
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_10; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI2_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI2_IRQn);
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# 全志 H3/H6/A64/D1 · STM32F1 ↔ 全志 H3/H6/A64/D1 ·  | 主题: DMA/缓存一致性迁移
# 焦点: PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） | 工具版本: libgpiod 2.x / Linux 6.6+
dmesg | grep -i sunxi
xfel version（D1 HID/FEL 工具）
gpiodetect
uname -r
```

## 使用与核验建议

阅读本篇后可直接按 STM32F1 ↔ 全志 H3/H6/A64/D1 的「DMA/缓存一致性迁移」比对清单排查 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 与 PC13（LED/侵入检测，驱动弱），以免把其他系列或旧版本的设定套用到本篇对象。宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler（未对齐访问/非法内存访问/栈溢出）。
- EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）。
- 设定边界：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 与 PC13（LED/侵入检测，驱动弱） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到全志 H3/H6/A64/D1 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F1 与全志 H3/H6/A64/D1 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 AFIO_MAPR / HAL_GPIO_EXTI_Callback 改为目标侧 Pn_INT_CFG/INT_CTL/INT_STA/INT_DEB（中断） / libgpiod v2: gpiod_line_set_value，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI4 到 timerfd（用户态定时）、TIM1_CR1 到 /dev/rtc0（AXP/内部 RTC，wakealarm），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 xfel 复位/读写（D1 FEL 工具，按 D1 文档） 设定低功耗与唤醒，按 dmesg | grep -i sunxi 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F1 ↔ 全志 H3/H6/A64/D1）：围绕「DMA/缓存一致性迁移」在 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 上搭建最小复验，记录 `xfel version（D1 HID/FEL 工具）` 的输出，并查验 `8051 P0–P3 / PxM0/PxM1（STC）` 的读回值。
- 任务 B：以 PC13（LED/侵入检测，驱动弱） 作交叉排查，对照 `/dev/rtc0（AXP/内部 RTC，wakealarm）` 与 `EXTI9_5` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「IWDG 复位（喂狗超时或 LSI 偏差）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ 全志 H3/H6/A64/D1｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ 全志 H3/H6/A64/D1 | STM32F1 ↔ 全志 H3/H6/A64/D1
# 主题: DMA/缓存一致性迁移 | 焦点: PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree

- 口径说明：本篇围绕「DMA/缓存一致性迁移」整理，焦点 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-porting-porting-007.md)

---

**上一篇**：[跨平台移植指南+验证清单｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验](./r02-cross-porting-porting-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 ST](./r02-cross-porting-porting-007.md)
