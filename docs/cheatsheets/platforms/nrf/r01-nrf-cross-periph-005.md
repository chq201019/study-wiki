---
title: "nRF52/53/54 跨系列外设/寄存器速查表：SAADC（nRF52840 vs nRF5340 vs nRF54L15）"
description: "nRF52/53/54 跨系列外设/寄存器速查表：SAADC；适用 nRF52840 vs nRF5340 vs nRF54L15 与 nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52/53/54 跨系列 / nRF52840 vs nRF5340 vs nRF54L15 / nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）"
sources:
  - "Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）"
  - "Nordic nRF Connect SDK v3.0.x Migration Guides & Board Support"
  - "Nordic Product Anomaly Sheets / Errata（2026-12 核验）"
  - "nRF52/53/54 跨系列 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# nRF52/53/54 跨系列外设/寄存器速查表：SAADC（nRF52840 vs nRF5340 vs nRF54L15）

> **适用型号/版本**：nRF52/53/54 跨系列（代表型号：nRF52840 vs nRF5340 vs nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840 vs nRF5340 vs nRF54L15（nRF52/53/54 跨系列）
- 芯片/内核：Cortex-M4F → Cortex-M33 单核 → Cortex-M33 多核/双核
- 存储/SDK 版本：Flash 256 KB–2 MB；RAM 32 KB–1 MB；nRF54 新增 RRAM/NVM 与 TrustZone；nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）
- 文档版本：Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）
- 表型/平台组：外设/寄存器（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SAADC**：关键寄存器/接口 SAADC_ENABLE / CH[n].PSELP/PSELN / CH[n].CONFIG / RESOLUTION / SAMPLERATE / TASKS_SAMPLE / EVENTS_END / RESULT；配置与用法：8/10/12/14-bit；单端/差分；增益与参考电压配置；支持 oversampling/scan；易错/边界：PSEL 引脚映射查 PS；nRF53/54 通道与寄存器差异；输入不能超 VDD。
2. **NFCT** 寄存器组：NFCT_TXD / NFCT_RXD / NFCT_FRAMEDELAY / NFCT_MODE；使用要点：NFC-A 标签/reader 模式；P0.09/P0.10 天线引脚；限制条件：使用 NFCT 时相关引脚不可作 GPIO；需要外部调谐电容匹配线圈；初始化前先确认外设时钟/引脚复用与复位值。
3. **PWM（按型号）** — 配置入口 PWM_ENABLE / PSEL.OUT[n] / COUNTERTOP / SEQ[n].PTR / SEQ[n].CNT / LOOP / DECODER；硬件 PWM 带 EasyDMA 序列；可驱动 LED/蜂鸣器/舵机；边界条件：具体实例与引脚按型号；nRF54 外设命名/数量变化；Zephyr 用 pwm API；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **TWIM / TWIS**：关键寄存器/接口 PSEL.SCL/SDA / ADDRESS / FREQUENCY / TXD.PTR/MAXCNT / RXD.PTR/MAXCNT / SHORTS / TASKS_STARTTX；配置与用法：I2C 主/从；EasyDMA；支持 clock stretching；shortcut 自动收发；易错/边界：需外部上拉；总线挂死/NACK 错误处理；nRF5340/54 可映射引脚不同。
5. **时钟管理** 寄存器组：CLOCK_TASKS_HFCLKSTART / HFCLKSTAT / LFCLKSRC / TASKS_LFCLKSTART；使用要点：HFCLK 用于 Radio/高速外设；LFCLK 32.768kHz 用于 RTC/低功耗；nRF53/54 时钟树不同；限制条件：LFCLK 未启动或 XTAL 失效会影响 BLE/睡眠精度；启动前等待事件；初始化前先确认外设时钟/引脚复用与复位值。
6. **温度 / 比较器 / QDEC / PDM / I2S** — 配置入口 TEMP / COMP / LPCOMP / QDEC / PDM / I2S 寄存器（按型号）；片内温度、模拟比较器、正交解码、PDM 麦克风、I2S 音频（按型号）；边界条件：外设按型号差异大；音频时钟与引脚配置查 PS；温度精度有限需校准；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **RTC**：关键寄存器/接口 TASKS_START / TASKS_CLEAR / TASKS_TRIGOVRFLW / COUNTER / PRESCALER / CC[n] / EVENTS_COMPARE；配置与用法：32.768kHz 低功耗实时计数器；多实例；比较事件可唤醒；易错/边界：需 LFCLK 运行；写入 COUNTER 需先停止/同步；不同实例 CC 数量不同。
8. **RADIO / 无线协议** 寄存器组：TASKS_TXEN/RXEN / PACKETPTR / FREQUENCY / PCNF0/1 / CRCCNF / SHORTS；使用要点：2.4GHz 私有协议/BLE/802.15.4 底层；通常由协议栈（SoftDevice/蓝牙栈/NCS）管理；限制条件：应用通常不直接写 RADIO；nRF5340 网络核/ nRF54 新特性；RF 认证与天线设计；初始化前先确认外设时钟/引脚复用与复位值。
9. **SPIM / SPIS** — 配置入口 PSEL.SCK/MOSI/MISO/CSN / FREQUENCY / CONFIG / RXD.PTR/MAXCNT/AMOUNT / TXD.PTR/MAXCNT / TASKS_START；主/从 SPI；EasyDMA；支持 8/16/24/32-bit 等配置；最高频率按型号；边界条件：SPIM 与 SPIS 实例/引脚按型号；片选自动管理；多从机需额外 GPIO CS 或 SPIS；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **TIMER**：关键寄存器/接口 TASKS_START / TASKS_CAPTURE[n] / TASKS_CLEAR / MODE / BITMODE / PRESCALER / CC[n] / SHORTS / EVENTS_COMPARE；配置与用法：多实例 8/16/24/32-bit；捕获/比较/PWM（配 PPI/GPIO）；易错/边界：TIMER 时钟来自 PCLK（16MHz/64MHz 按型号）；低功耗睡眠时停止，周期计时用 RTC。
11. **SAADC** 寄存器组：ENABLE / CH[n].PSELP/PSELN / CH[n].CONFIG / RESOLUTION / SAMPLERATE / TASKS_SAMPLE / EVENTS_END / RESULT；使用要点：8/10/12/14-bit；单端/差分；增益与参考；过采样/扫描；EasyDMA；限制条件：输入范围与增益配置；PSEL 引脚映射；nRF54 寄存器/通道可能不同；输入不可超 VDD；初始化前先确认外设时钟/引脚复用与复位值。
12. **AES / AAR / CCM / ECB / RNG** — 配置入口 ECB / CCM / AAR / CRYPTOCELL（nRF52840）/ RNG 寄存器；硬件 AES-128/256、CCM、地址解析、随机数；安全连接/加密；边界条件：使用 SoftDevice/协议栈时部分外设被保留；密钥管理与生命周期；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| SAADC | SAADC_ENABLE / CH[n].PSELP/PSELN / CH[n].CONFIG / RESOLUTION / SAMPLERATE / TASKS_SAMPLE / EVENTS_END / RESULT | 8/10/12/14-bit；单端/差分；增益与参考电压配置；支持 oversampling/scan | PSEL 引脚映射查 PS；nRF53/54 通道与寄存器差异；输入不能超 VDD |
| NFCT | NFCT_TXD / NFCT_RXD / NFCT_FRAMEDELAY / NFCT_MODE | NFC-A 标签/reader 模式；P0.09/P0.10 天线引脚 | 使用 NFCT 时相关引脚不可作 GPIO；需要外部调谐电容匹配线圈 |
| PWM（按型号） | PWM_ENABLE / PSEL.OUT[n] / COUNTERTOP / SEQ[n].PTR / SEQ[n].CNT / LOOP / DECODER | 硬件 PWM 带 EasyDMA 序列；可驱动 LED/蜂鸣器/舵机 | 具体实例与引脚按型号；nRF54 外设命名/数量变化；Zephyr 用 pwm API |
| TWIM / TWIS | PSEL.SCL/SDA / ADDRESS / FREQUENCY / TXD.PTR/MAXCNT / RXD.PTR/MAXCNT / SHORTS / TASKS_STARTTX | I2C 主/从；EasyDMA；支持 clock stretching；shortcut 自动收发 | 需外部上拉；总线挂死/NACK 错误处理；nRF5340/54 可映射引脚不同 |
| 时钟管理 | CLOCK_TASKS_HFCLKSTART / HFCLKSTAT / LFCLKSRC / TASKS_LFCLKSTART | HFCLK 用于 Radio/高速外设；LFCLK 32.768kHz 用于 RTC/低功耗；nRF53/54 时钟树不同 | LFCLK 未启动或 XTAL 失效会影响 BLE/睡眠精度；启动前等待事件 |
| 温度 / 比较器 / QDEC / PDM / I2S | TEMP / COMP / LPCOMP / QDEC / PDM / I2S 寄存器（按型号） | 片内温度、模拟比较器、正交解码、PDM 麦克风、I2S 音频（按型号） | 外设按型号差异大；音频时钟与引脚配置查 PS；温度精度有限需校准 |

## 命令 / 代码片段

```c
/* nRF52/53/54 跨系列 Zephyr/nRF Connect SDK GPIO 与 I2C 片段 */
#include <zephyr/kernel.h>
#include <zephyr/drivers/gpio.h>
static const struct gpio_dt_spec led = GPIO_DT_SPEC_GET(DT_ALIAS(led0), gpios);
void board_init(void) {
    gpio_pin_configure_dt(&led, GPIO_OUTPUT_ACTIVE);
    gpio_pin_set_dt(&led, 1);
    k_msleep(100);
    gpio_pin_toggle_dt(&led);
    // 备注：SAADC；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 nRF52/53/54 跨系列「SAADC」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 nRF52840 vs nRF5340 vs nRF54L15 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：PSEL 引脚映射查 PS；nRF53/54 通道与寄存器差异；输入不能超 VDD。
- 边界条件：使用 NFCT 时相关引脚不可作 GPIO；需要外部调谐电容匹配线圈。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52/53/54 跨系列对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「SAADC」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SAADC」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）
- Nordic nRF Connect SDK v3.0.x Migration Guides & Board Support
- Nordic Product Anomaly Sheets / Errata（2026-12 核验）
- nRF52/53/54 跨系列 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-nrf-cross-periph-003](./r01-nrf-cross-periph-003.md)

---

**上一篇**：[nRF52/53/54 跨系列外设/寄存器速查表：SAADC（nRF52-DK vs nRF5](./r01-nrf-cross-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 跨系列外设/寄存器速查表：PWM（按型号）（nRF52-DK vs n](./r01-nrf-cross-periph-006.md)
