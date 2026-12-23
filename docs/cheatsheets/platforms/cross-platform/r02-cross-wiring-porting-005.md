---
title: "跨平台模块接线｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到树莓派 3/4/5/Zero——ADC/比较器迁移（STM32F1 ↔ 树莓派 3/4/5/Zero）"
description: "STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：ADC/比较器迁移；适用 STM32F1 ↔ 树莓派 3/4/5/Zero 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-wiring"
  - "topic/gpio"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-wiring"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ 树莓派 3/4/5/Zero / STM32F1 ↔ 树莓派 3/4/5/Zero / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
---

# 跨平台模块接线｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到树莓派 3/4/5/Zero——ADC/比较器迁移（STM32F1 ↔ 树莓派 3/4/5/Zero）

> **适用型号/版本**：STM32F1 ↔ 树莓派 3/4/5/Zero（代表：STM32F1 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Cortex-M3 72 MHz / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：移植/复验（cross-platform / cross-wiring）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 STM32F1 平台迁到树莓派 3/4/5/Zero 平台）**：目标为树莓派 3/4/5/Zero（STM32F1 ↔ 树莓派 3/4/5/Zero），目标 SDK 为 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本篇围绕「ADC/比较器迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到树莓派 3/4/5/Zero 平台｜核心差异总览**：源 GPIO 模型 GPIOA_ODR；目标 GPIO 模型 sysfs /sys/class/gpio（已弃用）；源中断：EXTI0–EXTI15 经 AFIO_EXTICR 选择端口；目标中断：设备树中运用 `interrupt-parent = <&gpio>; interrupts = <17 IRQ_TYPE_EDGE_FALLING>;`。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F1 平台迁到树莓派 3/4/5/Zero 平台 / 引脚/封装/电气比对**：源引脚条件 PA1/PA2/PA3（TIM2_CH2/3/4，USART2），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件物理 11/13：GPIO17/GPIO27，电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 STM32F1 平台迁到树莓派 3/4/5/Zero 平台**：把源侧 HAL_GPIO_WritePin 改写为目标侧 libgpiod v1: gpiod_line_event_wait，并且按 sysfs /sys/class/gpio（已弃用） 设定方向/上下拉/复用；目标侧 UART0（GPIO14/15）默认用于串口控制台需用 raspi-config 关闭
5. **中断与回调改写（从 STM32F1 平台迁到树莓派 3/4/5/Zero 平台）**：源运用 EXTI9_5，目标运用 I2C/SPI/UART 中断（Linux 驱动）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 STM32F1 平台迁到树莓派 3/4/5/Zero 平台｜定时器/PWM/时钟改写**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器 watchdog 设备 /dev/watchdog；将源寄存器 TIM1_CCER 与目标 clock_gettime(CLOCK_MONOTONIC) 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 STM32F1 平台迁到树莓派 3/4/5/Zero 平台 / 低功耗/看门狗改写**：源低功耗 Standby 最低功耗，退出复位；目标低功耗注意 SD 卡写入与突然断电保护；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 STM32F1 平台迁到树莓派 3/4/5/Zero 平台**：目标构建命令 gpiomon -c gpiochip0 17；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版）（从 STM32F1 平台迁到树莓派 3/4/5/Zero 平台）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32F1 平台迁到树莓派 3/4/5/Zero 平台｜测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 gpionotify -c gpiochip0 17 的构建与烧录记录。
11. **从 STM32F1 平台迁到树莓派 3/4/5/Zero 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 STM32F1 平台迁到树莓派 3/4/5/Zero 平台**：核验日期 2026-12-16；源平台依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台依据 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_ODR | sysfs /sys/class/gpio（已弃用） | 按 ADC/比较器迁移改写并回归测试；目标树莓派 3/4/5/Zero |
| 中断与回调 | EXTI9_5 | I2C/SPI/UART 中断（Linux 驱动） | 按 ADC/比较器迁移改写并回归测试；目标树莓派 3/4/5/Zero |
| 定时器/PWM | TIM1_CCER | clock_gettime(CLOCK_MONOTONIC) | 按 ADC/比较器迁移改写并回归复验；目标树莓派 3/4/5/Zero |
| 低功耗/唤醒 | PWR_CR | /sys/class/gpio（已弃用，改用 libgpiod） | 按 ADC/比较器迁移改写并回归测试；目标树莓派 3/4/5/Zero |
| 工具链/烧录 | STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | gpiomon -c gpiochip0 17 | 按 ADC/比较器迁移改写并回归复验；目标树莓派 3/4/5/Zero |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 TIM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ 树莓派 3/4/5/Zero · 
 * 主题: ADC/比较器迁移 | 焦点: PA9/PA10（USART1 TX/RX） */
#include "stm32f1xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 79;
    TIM1->ARR = 1499;
    TIM1->CCR1 = 300;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# 树莓派 3/4/5/Zero · STM32F1 ↔ 树莓派 3/4/5/Zero ·  | 主题: ADC/比较器迁移
# 焦点: PA9/PA10（USART1 TX/RX） | 工具版本: libgpiod 2.x / Linux 6.6+
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
ls /sys/class/pwm/
```

## 使用与核验建议

处理 STM32F1 ↔ 树莓派 3/4/5/Zero（STM32F1 ↔ 树莓派 3/4/5/Zero）的「ADC/比较器迁移」时，把 PA9/PA10（USART1 TX/RX） 作为入口、PB0/PB1（TIM3_CH3/CH4，ADC） 作为交叉查验项，按对照表与代码片段做最小测试。推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- GPIO 接 5V 信号导致 SoC 损坏/引脚钳位（3.3V 不耐压）。
- 设备树 overlay 与内核版本不匹配导致加载失败。
- HardFault_Handler（未对齐访问/非法内存访问/栈溢出）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 PA9/PA10（USART1 TX/RX） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F1 与树莓派 3/4/5/Zero 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PA9/PA10（USART1 TX/RX） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_ODR / HAL_GPIO_WritePin 改为目标侧 sysfs /sys/class/gpio（已弃用） / libgpiod v1: gpiod_line_event_wait，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI9_5 到 I2C/SPI/UART 中断（Linux 驱动）、TIM1_CCER 到 clock_gettime(CLOCK_MONOTONIC)，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 /sys/class/gpio（已弃用，改用 libgpiod） 设置低功耗与唤醒，按 gpiomon -c gpiochip0 17 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F1 ↔ 树莓派 3/4/5/Zero）：围绕「ADC/比较器迁移」在 PA9/PA10（USART1 TX/RX） 上搭建最小测试，记录 `cat /sys/kernel/debug/gpio` 的输出，并复核 `ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX` 的读回值。
- 任务 B：以 PB0/PB1（TIM3_CH3/CH4，ADC） 作交叉查验，对照 `config.txt dtoverlay=pwm-2chan（旧 Pi：GPIO12/13 或 GPIO18/19）` 与 `EXTI3` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「AFIO_MAPR SWJ_CFG 误设定导致 SWD 失联」边界场景，按本篇定位步骤排查并用 `dtoverlay -l` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ 树莓派 3/4/5/Zero｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ 树莓派 3/4/5/Zero | STM32F1 ↔ 树莓派 3/4/5/Zero
# 主题: ADC/比较器迁移 | 焦点: PA9/PA10（USART1 TX/RX）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明：核验口径：STM32F1 ↔ 树莓派 3/4/5/Zero 的 PA9/PA10（USART1 TX/RX） 与 PB0/PB1（TIM3_CH3/CH4，ADC） 相关数据来自 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32CubeF1 v1.8.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-wiring-porting-006.md)

---

**上一篇**：[跨平台模块接线｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1](./r02-cross-wiring-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台模块接线｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表](./r02-cross-wiring-porting-006.md)
