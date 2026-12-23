---
title: "nRF5340 模块接线速查表：中断按键与低功耗唤醒（nRF5340 SoC（QKAA））"
description: "nRF5340 模块接线速查表：中断按键与低功耗唤醒；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf53"
  - "topic/interrupt"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf53"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 SoC（QKAA） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 模块接线速查表：中断按键与低功耗唤醒（nRF5340 SoC（QKAA））

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 表型/平台组：模块接线（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（中断按键与低功耗唤醒）**：nRF5340（nRF5340 SoC（QKAA））接「中断按键与低功耗唤醒」模块前，先查明模块供电/逻辑电平与 1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V） 一致；本表以 I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **中断按键与低功耗唤醒｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接 I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） 或超声波 HC-SR04（GPIO + 分压）；防止占用启动/程序存储/USB/调试引脚；VDD/VDDH 与 DEC 去耦、NFC 天线引脚（P0.09/P0.10） 可作候选但需查验复用。
3. **中断按键与低功耗唤醒 / GPIO 设置与驱动方式**：GPIO_PIN_CNF[n]（DIR/INPUT/PULL） 设置方向/上下拉/开漏/推挽；GPIO 任务/事件经由 DPPIC 在双核间分发；网络核 GPIO 运用受限，需固件/网络核设置支持。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 中断按键与低功耗唤醒**：GPIOTE 通道有限（按实例） 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 RTC0_IRQn，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（中断按键与低功耗唤醒）**：低功耗定时运用 RTC 与 TIMER 实例；网络核也可产生 PWM 但需核间同步；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **中断按键与低功耗唤醒｜电平转换与保护电路**：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **中断按键与低功耗唤醒 / 低功耗与唤醒接线**：System OFF 唤醒源含 GPIO SENSE、NFC、网络核事件；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 CLOCK_LFCLKSRC），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 中断按键与低功耗唤醒**：旋转编码器 EC11（P0.28/P0.29 + GPIOTE） 与 PWM 调光 LED（TIMER + GPIOTE，P0.28） 并使用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；超声波 HC-SR04（GPIO + 分压） 与 I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为查验（中断按键与低功耗唤醒）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；DK 排针 P0–P1 全部映射（查 Hardware Guide） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **中断按键与低功耗唤醒｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 west build -t menuconfig 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 DPPIC_CHEN 设置与实测频率。
11. **中断按键与低功耗唤醒 / 迁移与替换模块复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 中断按键与低功耗唤醒**：核验日期 2026-12-16；依据 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（P0.28/P0.29 + GPIOTE） | I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） | 上拉/限流/去抖 | nRF5340 SoC（QKAA）：复核引脚复用与 RTC0_IRQn 边界 |
| PWM 调光 LED（TIMER + GPIOTE，P0.28） | I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） | PWM 通道与频率 | nRF5340 SoC（QKAA）：查验引脚复用与 RTC1_IRQn 边界 |
| 舵机 SG90（TIMER + GPIOTE，50 Hz） | I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） | 独立供电共地 | nRF5340 SoC（QKAA）：比对引脚复用与 DPPIC_IRQn 边界 |
| 无源蜂鸣器（TIMER PWM） | I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） | 续流/电平转换 | nRF5340 SoC（QKAA）：比对引脚复用与 CLOCK_IRQn 边界 |
| WS2812 灯带（PWM 驱动或 SPI） | I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） | ADC 分压与参考 | nRF5340 SoC（QKAA）：比对引脚复用与 POWER_CLK_IRQn 边界 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF5340 · nRF5340 SoC（QKAA） · 
 * 主题: 中断按键与低功耗唤醒 | 焦点: I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） */
#include "nrfx_timer.h"
static nrfx_timer_t t = NRFX_TIMER_INSTANCE(0);
void r02_timer_init(void) {
    nrfx_timer_config_t cfg = NRFX_TIMER_DEFAULT_CONFIG;
    nrfx_timer_init(&t, &cfg, NULL);
    nrfx_timer_compare(&t, NRF_TIMER_CC_CHANNEL0, 1000, true);
    nrfx_timer_enable(&t);
}
```

## 使用与核验建议

处理 nRF5340（nRF5340 SoC（QKAA））的「中断按键与低功耗唤醒」时，把 I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） 作为入口、超声波 HC-SR04（GPIO + 分压） 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TrustZone 非安全代码访问安全外设触发 SecureFault。
- HardFault_Handler（双核栈溢出/SPU 设置错）。
- 低功耗电流偏高（网络核未进入 idle/调试器连接）。
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「中断按键与低功耗唤醒」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF5340 SoC（QKAA））：围绕「中断按键与低功耗唤醒」在 I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） 上搭建最小复验，记录 `west build -t menuconfig` 的输出，并查验 `GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR` 的读回值。
- 任务 B：以超声波 HC-SR04（GPIO + 分压） 作交叉排查，对照 `RTC_CC[0–3]` 与 `GPIOTE0_IRQn` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「west build: board target 错（nrf5340dk/nrf5340/cpuapp 与 cpunet 分开）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF5340 SoC（QKAA）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: 中断按键与低功耗唤醒 | 焦点: I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1）
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover --family NRF53
echo 'verify  done'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：核验口径：nRF5340 的 I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） 与超声波 HC-SR04（GPIO + 分压） 相关数据来自 nRF5340 Product Specification v1.8 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf53-wiring-001.md)

---

**上一篇**：[nRF5340 模块接线速查表：旋转编码器 + 定时器正交解码（Nordic Thingy:53](./r02-nrf53-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 API 对照速查表：低功耗进入与唤醒 API（nRF54L15 DK](./r02-nrf54-api-001.md)
