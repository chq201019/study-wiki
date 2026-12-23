---
title: "nRF5340 外设/寄存器速查表：RADIO / BLE / 802.15.4（nRF5340-DK (PCA10095)）"
description: "nRF5340 外设/寄存器速查表：RADIO / BLE / 802.15.4；适用 nRF5340-DK (PCA10095) 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340-DK (PCA10095) / nRF Connect SDK v3.0.x / Zephyr 4.x"
sources:
  - "Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO"
  - "Nordic nRF5340 Errata v1.x; nRF5340-DK Hardware Guide"
  - "Nordic nRF Connect SDK v3.0.x Dual-core & IPC Documentation"
  - "nRF5340 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# nRF5340 外设/寄存器速查表：RADIO / BLE / 802.15.4（nRF5340-DK (PCA10095)）

> **适用型号/版本**：nRF5340（代表型号：nRF5340-DK (PCA10095)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340-DK (PCA10095)（nRF5340）
- 芯片/内核：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz
- 存储/SDK 版本：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- 表型/平台组：外设/寄存器（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RADIO / BLE / 802.15.4**：关键寄存器/接口 RADIO_TASKS_TXEN/RXEN、PACKETPTR、FREQUENCY、PCNF0/1、CRCCNF、SHORTS；配置与用法：2.4GHz 多协议收发；nRF52 单核运行协议栈，nRF53 网络核，nRF54 新 radio/协议；易错/边界：Radio 寄存器通常由协议栈独占，应用不要直接写；天线匹配与供电去耦影响距离。
2. **POWER / 低功耗** 寄存器组：POWER_DCDCEN / POWER_SYSTEMOFF / POWER_GPREGRET / POWER_RESETREAS / RAM 保持；使用要点：nRF52 System ON idle 自动低功耗；System OFF 可唤醒仅特定引脚/复位；DCDC 需外部电感；限制条件：未配置 LFCLK 会退默认 RC 精度差；调试器连接时低功耗电流不可信；APPROTECT 影响调试；初始化前先确认外设时钟/引脚复用与复位值。
3. **UARTE（EasyDMA）** — 配置入口 ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY；带 EasyDMA 的高效 UART；支持硬件流控；低功耗下可配 PPP/停止；边界条件：缓冲区需在 RAM；TXD/RXD 引脚由 PSEL 选择；nRF5340/54 引脚映射按型号；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **PPI / DPPIC**：关键寄存器/接口 PPI_CH[n].EEP / TEP / FORK.TEP；DPPIC_CH[n].EEP/TEP；配置与用法：事件到任务硬件联动，无需 CPU；定时器捕获/PWM 常用；易错/边界：nRF53/54 使用 DPPIC；通道数与配置方式不同；Zephyr 下用 nrfx_dppi/dts。
5. **TIMER** 寄存器组：TASKS_START / TASKS_CAPTURE[n] / TASKS_CLEAR / MODE / BITMODE / PRESCALER / CC[n] / SHORTS / EVENTS_COMPARE；使用要点：多实例 8/16/24/32-bit；捕获/比较/PWM（配 PPI/GPIO）；限制条件：TIMER 时钟来自 PCLK（16MHz/64MHz 按型号）；低功耗睡眠时停止，周期计时用 RTC；初始化前先确认外设时钟/引脚复用与复位值。
6. **SAADC** — 配置入口 ENABLE / CH[n].PSELP/PSELN / CH[n].CONFIG / RESOLUTION / SAMPLERATE / TASKS_SAMPLE / EVENTS_END / RESULT；8/10/12/14-bit；单端/差分；增益与参考；过采样/扫描；EasyDMA；边界条件：输入范围与增益配置；PSEL 引脚映射；nRF54 寄存器/通道可能不同；输入不可超 VDD；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **POWER / 低功耗**：关键寄存器/接口 POWER_DCDCEN / POWER_SYSTEMOFF / POWER_GPREGRET / POWER_RESETREAS / RAM[0].POWER；配置与用法：System ON idle 自动休眠；System OFF 最低功耗；DCDC 需外部电感（按型号）；RAM 域保持；易错/边界：未用外设/引脚漏电；调试器供电/电流测量；APPROTECT 影响调试。
8. **NFCT** 寄存器组：NFCT_TXD / NFCT_RXD / NFCT_FRAMEDELAY / NFCT_MODE；使用要点：NFC-A 标签/reader 模式；P0.09/P0.10 天线引脚；限制条件：使用 NFCT 时相关引脚不可作 GPIO；需要外部调谐电容匹配线圈；初始化前先确认外设时钟/引脚复用与复位值。
9. **AES / AAR / CCM / ECB / RNG** — 配置入口 ECB / CCM / AAR / CRYPTOCELL（nRF52840）/ RNG 寄存器；硬件 AES-128/256、CCM、地址解析、随机数；安全连接/加密；边界条件：使用 SoftDevice/协议栈时部分外设被保留；密钥管理与生命周期；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **TWIM / TWIS**：关键寄存器/接口 PSEL.SCL/SDA / ADDRESS / FREQUENCY / TXD.PTR/MAXCNT / RXD.PTR/MAXCNT / SHORTS / TASKS_STARTTX；配置与用法：I2C 主/从；EasyDMA；支持 clock stretching；shortcut 自动收发；易错/边界：需外部上拉；总线挂死/NACK 错误处理；nRF5340/54 可映射引脚不同。
11. **GPIO** 寄存器组：OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH；使用要点：每脚独立配置方向/输入缓冲/上下拉/驱动/感测；端口 P0/P1（及 P2 按型号）；限制条件：复位默认输入断开；驱动高电流负载需外部 MOSFET；引脚复用见 PS pin assignments；初始化前先确认外设时钟/引脚复用与复位值。
12. **RTC** — 配置入口 TASKS_START / TASKS_CLEAR / TASKS_TRIGOVRFLW / COUNTER / PRESCALER / CC[n] / EVENTS_COMPARE；32.768kHz 低功耗实时计数器；多实例；比较事件可唤醒；边界条件：需 LFCLK 运行；写入 COUNTER 需先停止/同步；不同实例 CC 数量不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| RADIO / BLE / 802.15.4 | RADIO_TASKS_TXEN/RXEN、PACKETPTR、FREQUENCY、PCNF0/1、CRCCNF、SHORTS | 2.4GHz 多协议收发；nRF52 单核运行协议栈，nRF53 网络核，nRF54 新 radio/协议 | Radio 寄存器通常由协议栈独占，应用不要直接写；天线匹配与供电去耦影响距离 |
| POWER / 低功耗 | POWER_DCDCEN / POWER_SYSTEMOFF / POWER_GPREGRET / POWER_RESETREAS / RAM 保持 | nRF52 System ON idle 自动低功耗；System OFF 可唤醒仅特定引脚/复位；DCDC 需外部电感 | 未配置 LFCLK 会退默认 RC 精度差；调试器连接时低功耗电流不可信；APPROTECT 影响调试 |
| UARTE（EasyDMA） | ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY | 带 EasyDMA 的高效 UART；支持硬件流控；低功耗下可配 PPP/停止 | 缓冲区需在 RAM；TXD/RXD 引脚由 PSEL 选择；nRF5340/54 引脚映射按型号 |
| PPI / DPPIC | PPI_CH[n].EEP / TEP / FORK.TEP；DPPIC_CH[n].EEP/TEP | 事件到任务硬件联动，无需 CPU；定时器捕获/PWM 常用 | nRF53/54 使用 DPPIC；通道数与配置方式不同；Zephyr 下用 nrfx_dppi/dts |
| TIMER | TASKS_START / TASKS_CAPTURE[n] / TASKS_CLEAR / MODE / BITMODE / PRESCALER / CC[n] / SHORTS / EVENTS_COMPARE | 多实例 8/16/24/32-bit；捕获/比较/PWM（配 PPI/GPIO） | TIMER 时钟来自 PCLK（16MHz/64MHz 按型号）；低功耗睡眠时停止，周期计时用 RTC |
| SAADC | ENABLE / CH[n].PSELP/PSELN / CH[n].CONFIG / RESOLUTION / SAMPLERATE / TASKS_SAMPLE / EVENTS_END / RESULT | 8/10/12/14-bit；单端/差分；增益与参考；过采样/扫描；EasyDMA | 输入范围与增益配置；PSEL 引脚映射；nRF54 寄存器/通道可能不同；输入不可超 VDD |

## 命令 / 代码片段

```c
/* nRF5340 Zephyr/nRF Connect SDK GPIO 与 I2C 片段 */
#include <zephyr/kernel.h>
#include <zephyr/drivers/gpio.h>
static const struct gpio_dt_spec led = GPIO_DT_SPEC_GET(DT_ALIAS(led0), gpios);
void board_init(void) {
    gpio_pin_configure_dt(&led, GPIO_OUTPUT_ACTIVE);
    gpio_pin_set_dt(&led, 1);
    k_msleep(100);
    gpio_pin_toggle_dt(&led);
    // 备注：RADIO / BLE / 802.15.4；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

用于 nRF5340 项目评审时，可按「RADIO / BLE / 802.15.4」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 nRF5340-DK (PCA10095) 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：Radio 寄存器通常由协议栈独占，应用不要直接写；天线匹配与供电去耦影响距离。
- 边界条件：未配置 LFCLK 会退默认 RC 精度差；调试器连接时低功耗电流不可信；APPROTECT 影响调试。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF5340 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「RADIO / BLE / 802.15.4」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「RADIO / BLE / 802.15.4」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- Nordic nRF5340 Errata v1.x; nRF5340-DK Hardware Guide
- Nordic nRF Connect SDK v3.0.x Dual-core & IPC Documentation
- nRF5340 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-nrf53-periph-003](./r01-nrf53-periph-003.md)

---

**上一篇**：[nRF5340 外设/寄存器速查表：TIMER / RTC（nRF5340 SoC (QKAA)](./r01-nrf53-periph-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 引脚映射速查表：电气与驱动能力（nRF5340）（nRF5340-DK (PCA](./r01-nrf53-pinout-001.md)
