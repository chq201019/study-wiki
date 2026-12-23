---
title: "RP2040/RP2350 跨代外设/寄存器速查表：DMA（RP2040 vs RP2350A/B）"
description: "RP2040/RP2350 跨代外设/寄存器速查表：DMA；适用 RP2040 vs RP2350A/B 与 pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040/RP2350 跨代 / RP2040 vs RP2350A/B / pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）"
  - "Raspberry Pi Pico / Pico 2 Datasheet 与 Pinout 对照"
  - "Raspberry Pi pico-sdk v2.1.x Migration Guide RP2040→RP2350"
  - "RP2040/RP2350 跨代 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# RP2040/RP2350 跨代外设/寄存器速查表：DMA（RP2040 vs RP2350A/B）

> **适用型号/版本**：RP2040/RP2350 跨代（代表型号：RP2040 vs RP2350A/B）｜ **SDK/工具链**：pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 vs RP2350A/B（RP2040/RP2350 跨代）
- 芯片/内核：Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz
- 存储/SDK 版本：264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- 表型/平台组：外设/寄存器（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **DMA**：关键寄存器/接口 DMA_CHx_READ_ADDR / WRITE_ADDR / TRANS_COUNT / CTRL_TRIG / INTR；配置与用法：12 通道，支持 DREQ 触发（ADC/SPI/PIO 等）；链式传输/循环模式；易错/边界：DMA 通道有限，冲突时需重排；高速传输注意总线仲裁。
2. **SIO / 双核** 寄存器组：SIO_GPIO_OUT/OE/IN / SIO_CPUID / SIO_FIFO_ST / SIO_FIFO_WR/RD / 自旋锁；使用要点：SIO 直接快速访问 GPIO；双核用 FIFO/自旋锁同步；MicroPython `_thread` 或 pico-sdk multicore；限制条件：双核共享外设寄存器需加锁；FIFO 满/空会阻塞，避免死锁；初始化前先确认外设时钟/引脚复用与复位值。
3. **HSTX（RP2350）** — 配置入口 HSTX_* 寄存器 / DVI 输出（按 SDK）；RP2350 新增高速串行发送器，可用于 DVI/高速数据输出；使用专用引脚；边界条件：仅 RP2350 有；引脚映射与时钟配置严格；Pico 2 板卡是否引出查文档；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **看门狗 / 低功耗**：关键寄存器/接口 WATCHDOG_CTRL / LOAD / REASON；休眠 dormant（按 SDK）；配置与用法：看门狗超时复位；dormant 模式低功耗等待 GPIO/定时唤醒；易错/边界：看门狗启用后需定期喂狗；休眠唤醒源与时钟恢复需按 SDK 例程。
5. **Bootrom / 启动** 寄存器组：BOOTROM 函数表 / BOOTSEL / QSPI SSI / OTP（RP2350）；使用要点：Bootrom 支持 UF2 拖拽下载、串口/USB 启动；RP2350 有安全启动/OTP/签名验证；限制条件：BOOTSEL 按键/Flash CS 拉低时序；Flash 损坏/空片会进入 Bootrom；RP2350 OTP 不可逆；初始化前先确认外设时钟/引脚复用与复位值。
6. **ADC** — 配置入口 ADC_CS / ADC_RESULT / ADC_FIFO / ADC_DIV / ADC_INTR / ADC_FCS；12-bit SAR；GP26–28 外部通道 + 内部温度/VSYS（ADC3/4）；FIFO/DMA；边界条件：输入 0–3.3V（经 VREF）；参考电压/输入阻抗；RP2350 ADC 通道与配置细节查 datasheet；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **XIP / QSPI Flash**：关键寄存器/接口 XIP_CTRL / XIP_SSI / XIP_BASE（0x10000000）；配置与用法：代码默认从外部 QSPI Flash XIP 执行；Bootrom 启动链；UF2 写入 Flash；易错/边界：擦除/写 Flash 时 XIP 访问会停顿，需在 RAM 运行或关中断；UF2 family ID 正确。
8. **PWM** 寄存器组：PWM_CHn_CSR / PWM_CHn_DIV / PWM_CHn_CC / PWM_CHn_TOP / PWM_EN / PWM_INTR；使用要点：8 个切片、16 通道；16-bit 计数器；可配 wrap/level，DMA 更新占空比；限制条件：同一 slice 的 A/B 共用 wrap；PWM 时钟来自 clk_sys 分频；RP2350 通道映射兼容；初始化前先确认外设时钟/引脚复用与复位值。
9. **I2C** — 配置入口 I2C0_IC_CON / IC_TAR / IC_DATA_CMD / IC_FS_SCL_HCNT/LCNT / IC_STATUS / IC_ENABLE；DesignWare I2C 兼容；主机/从机；支持 100k/400k/1M（按 RP 型号）；时钟拉伸；边界条件：需外部上拉；总线挂死需恢复；SCL 低/高计数按输入时钟计算；同一 I2C 可映射多组引脚；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **USB 设备/主机**：关键寄存器/接口 USB_CTRL / USB_SIE_CTRL / USB_SIE_STATUS / USB_DPRAM / USB_EPx；配置与用法：RP2040 内置 USB 1.1 Full-Speed；TinyUSB 栈；D+/D- 为专用引脚（非 GPIO）；易错/边界：使用 USB 时 TinyUSB 配置与中断优先级；Pico W/2 W 的 USB 与无线共用供电注意。
11. **USB** 寄存器组：USB_CTRL / USB_SIE_CTRL / USB_SIE_STATUS / USB_DPRAM / USB_EPx；使用要点：USB 1.1 Full-Speed 设备/主机（TinyUSB）；D+/D- 专用引脚；限制条件：USB 与无线（Pico W）共享/占用 GPIO 需核对板卡；TinyUSB 配置、端点缓冲与中断；初始化前先确认外设时钟/引脚复用与复位值。
12. **时钟/复位** — 配置入口 CLOCKS_CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL / CLK_USB_CTRL / RESETS_RESET / XOSC / PLL_SYS / PLL_USB；12MHz XOSC → PLL → clk_sys 133MHz（RP2040）/150MHz（RP2350）；复位释放需按序；边界条件：时钟配置顺序错误会导致挂起；XOSC 起振等待；改主频需重算 UART/PIO 分频；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| DMA | DMA_CHx_READ_ADDR / WRITE_ADDR / TRANS_COUNT / CTRL_TRIG / INTR | 12 通道，支持 DREQ 触发（ADC/SPI/PIO 等）；链式传输/循环模式 | DMA 通道有限，冲突时需重排；高速传输注意总线仲裁 |
| SIO / 双核 | SIO_GPIO_OUT/OE/IN / SIO_CPUID / SIO_FIFO_ST / SIO_FIFO_WR/RD / 自旋锁 | SIO 直接快速访问 GPIO；双核用 FIFO/自旋锁同步；MicroPython '_thread' 或 pico-sdk multicore | 双核共享外设寄存器需加锁；FIFO 满/空会阻塞，避免死锁 |
| HSTX（RP2350） | HSTX_* 寄存器 / DVI 输出（按 SDK） | RP2350 新增高速串行发送器，可用于 DVI/高速数据输出；使用专用引脚 | 仅 RP2350 有；引脚映射与时钟配置严格；Pico 2 板卡是否引出查文档 |
| 看门狗 / 低功耗 | WATCHDOG_CTRL / LOAD / REASON；休眠 dormant（按 SDK） | 看门狗超时复位；dormant 模式低功耗等待 GPIO/定时唤醒 | 看门狗启用后需定期喂狗；休眠唤醒源与时钟恢复需按 SDK 例程 |
| Bootrom / 启动 | BOOTROM 函数表 / BOOTSEL / QSPI SSI / OTP（RP2350） | Bootrom 支持 UF2 拖拽下载、串口/USB 启动；RP2350 有安全启动/OTP/签名验证 | BOOTSEL 按键/Flash CS 拉低时序；Flash 损坏/空片会进入 Bootrom；RP2350 OTP 不可逆 |
| ADC | ADC_CS / ADC_RESULT / ADC_FIFO / ADC_DIV / ADC_INTR / ADC_FCS | 12-bit SAR；GP26–28 外部通道 + 内部温度/VSYS（ADC3/4）；FIFO/DMA | 输入 0–3.3V（经 VREF）；参考电压/输入阻抗；RP2350 ADC 通道与配置细节查 datasheet |

## 命令 / 代码片段

```c
// RP2040/RP2350 跨代 GPIO/PWM 片段（pico-sdk v2.1.x，）
#include "pico/stdlib.h"
#include "hardware/pwm.h"
int main(void) {
    stdio_init_all();
    gpio_init(0);
    gpio_set_dir(0, GPIO_OUT);
    gpio_put(0, 1);
    gpio_set_function(15, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(15);
    pwm_set_wrap(slice, 24999);
    pwm_set_gpio_level(15, 1500);
    pwm_set_enabled(slice, true);
    // 备注：DMA
}

```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 RP2040/RP2350 跨代「DMA」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 RP2040 vs RP2350A/B 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：DMA 通道有限，冲突时需重排；高速传输注意总线仲裁。
- 边界条件：双核共享外设寄存器需加锁；FIFO 满/空会阻塞，避免死锁。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040/RP2350 跨代对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2350 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「DMA」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「DMA」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- Raspberry Pi Pico / Pico 2 Datasheet 与 Pinout 对照
- Raspberry Pi pico-sdk v2.1.x Migration Guide RP2040→RP2350
- RP2040/RP2350 跨代 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-rp2040-rp2350-cross-periph-003](./r01-rp2040-rp2350-cross-periph-003.md)

---

**上一篇**：[RP2040/RP2350 跨代外设/寄存器速查表：中断 / NVIC（Raspberry P](./r01-rp2040-rp2350-cross-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代外设/寄存器速查表：GPIO 功能复用（Pico W vs P](./r01-rp2040-rp2350-cross-periph-003.md)
