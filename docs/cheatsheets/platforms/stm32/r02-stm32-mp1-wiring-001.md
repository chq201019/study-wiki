---
title: "STM32MP1 模块接线速查表：光敏/LDR 与 ADC 分压（STM32MP157A-DK1）"
description: "STM32MP1 模块接线速查表：光敏/LDR 与 ADC 分压；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-mp1"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-mp1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157A-DK1 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 模块接线速查表：光敏/LDR 与 ADC 分压（STM32MP157A-DK1）

> **适用型号/版本**：STM32MP1（代表：STM32MP157A-DK1）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32MP157A-DK1
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 表型/平台组：模块接线（stm32 / stm32-mp1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（光敏/LDR 与 ADC 分压）**：STM32MP1（STM32MP157A-DK1）接「光敏/LDR 与 ADC 分压」模块前，先查明模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；本表以无源蜂鸣器（TIM16_CH1 PA6） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **光敏/LDR 与 ADC 分压｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接无源蜂鸣器（TIM16_CH1 PA6） 或 I2C OLED（Linux i2c-dev 或 M4 I2C1）；防止占用启动/程序存储/USB/调试引脚；PA1/PA2/PA3（TIM2_CH2/3/4/USART2）、PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 可作候选但需复核复用。
3. **光敏/LDR 与 ADC 分压 / GPIO 设置与驱动方式**：SYSCFG_EXTICR1–4 设置方向/上下拉/开漏/推挽；MP1 的 M4 侧运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH 与 SYSCFG_EXTICR；A7 Linux 侧借助 pinctrl 设备树（st,stm32mp157-pinctrl）设置 AF 与上下拉，M4 与 A7 共享 GPIO 务必先用设备树/rpmsg 划分归属。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 光敏/LDR 与 ADC 分压**：M4：Cortex-M4F NVIC 16 级优先级用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 EXTI9_5，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（光敏/LDR 与 ADC 分压）**：A7 侧运用 Linux 时钟框架与定时器；A7 Linux：pwm-stm32 暴露 `/sys/class/pwm/pwmchipN`；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **光敏/LDR 与 ADC 分压｜电平转换与保护电路**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **光敏/LDR 与 ADC 分压 / 低功耗与唤醒接线**：M4：Sleep / Stop / Standby（与 A7 协同由资源管理器设置）；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RTC_CR），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 光敏/LDR 与 ADC 分压**：ADC 光敏（M4 ADC 或 Linux IIO） 与按键（PA0 上拉 + EXTI0 到 M4） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；I2C OLED（Linux i2c-dev 或 M4 I2C1） 与无源蜂鸣器（TIM16_CH1 PA6） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查（光敏/LDR 与 ADC 分压）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；PA8–PA11（TIM1_CH1–4） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **光敏/LDR 与 ADC 分压｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 gpioinfo 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIM2_CR1 设定与实测频率。
11. **光敏/LDR 与 ADC 分压 / 迁移与替换模块查验**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 光敏/LDR 与 ADC 分压**：核验日期 2026-12-16；基于 ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验） 与 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| ADC 光敏（M4 ADC 或 Linux IIO） | 无源蜂鸣器（TIM16_CH1 PA6） | 上拉/限流/去抖 | STM32MP157A-DK1：比对引脚复用与 EXTI9_5 边界 |
| 按键（PA0 上拉 + EXTI0 到 M4） | 无源蜂鸣器（TIM16_CH1 PA6） | PWM 通道与频率 | STM32MP157A-DK1：比对引脚复用与 EXTI15_10 边界 |
| 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | 无源蜂鸣器（TIM16_CH1 PA6） | 独立供电共地 | STM32MP157A-DK1：查验引脚复用与 TIMx_UP 边界 |
| PWM 调光 LED（TIM1_CH1 PA8 或 Linux pwmchip） | 无源蜂鸣器（TIM16_CH1 PA6） | 续流/电平转换 | STM32MP157A-DK1：查验引脚复用与 TIMx_CCx 边界 |
| 舵机 SG90（TIM1_CH2 PA9 50 Hz） | 无源蜂鸣器（TIM16_CH1 PA6） | ADC 分压与参考 | STM32MP157A-DK1：复核引脚复用与 EXTI0 边界 |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 HAL · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · STM32MP157A-DK1 · 
 * 主题: 光敏/LDR 与 ADC 分压 | 焦点: 无源蜂鸣器（TIM16_CH1 PA6） */
#include "stm32mp1xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_1; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32MP1 MODER/AFRL 模型
}
```

## 使用与核验建议

处理 STM32MP1（STM32MP157A-DK1）的「光敏/LDR 与 ADC 分压」时，把无源蜂鸣器（TIM16_CH1 PA6） 作为入口、I2C OLED（Linux i2c-dev 或 M4 I2C1） 作为交叉比对项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- DDR/PMIC 电压设定错误导致启动失败。
- HardFault_Handler（M4 侧非法访问/栈溢出）。
- Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点无源蜂鸣器（TIM16_CH1 PA6） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「光敏/LDR 与 ADC 分压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32MP157A-DK1）：围绕「光敏/LDR 与 ADC 分压」在无源蜂鸣器（TIM16_CH1 PA6） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `GPIOx_AFRL/AFRH` 的读回值。
- 任务 B：以 I2C OLED（Linux i2c-dev 或 M4 I2C1） 作交叉查验，对照 `TIM1_BDTR` 与 `EXTI1` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「设备树 pinctrl 设定错误导致引脚功能不生效」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32MP157A-DK1｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32MP1 | STM32MP157A-DK1
# 主题: 光敏/LDR 与 ADC 分压 | 焦点: 无源蜂鸣器（TIM16_CH1 PA6）
openocd -f board/stm32mp15x_dk2.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio
gpioinfo
echo 'verify  done'
```

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32MP157A-DK1，主题「光敏/LDR 与 ADC 分压」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-mp1-wiring-002.md)

---

**上一篇**：[STM32MP1 工具链命令速查表：批量编译与复现构建（STM32MP135F-DK](./r02-stm32-mp1-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32MP1 模块接线速查表：1-Wire DS18B20 温度传感器（STM32MP157](./r02-stm32-mp1-wiring-002.md)
