---
title: "RP2040/RP2350 跨代模块接线速查表：microSD（SPI）（RP2040 vs RP2350A/B）"
description: "RP2040/RP2350 跨代模块接线速查表：microSD（SPI）；适用 RP2040 vs RP2350A/B 与 pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040/RP2350 跨代 / RP2040 vs RP2350A/B / pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）"
  - "Raspberry Pi Pico / Pico 2 Datasheet 与 Pinout 对照"
  - "Raspberry Pi pico-sdk v2.1.x Migration Guide RP2040→RP2350"
  - "RP2040/RP2350 跨代 硬件设计指南与模块数据手册（2026-12 核验）"
---

# RP2040/RP2350 跨代模块接线速查表：microSD（SPI）（RP2040 vs RP2350A/B）

> **适用型号/版本**：RP2040/RP2350 跨代（代表型号：RP2040 vs RP2350A/B）｜ **SDK/工具链**：pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 vs RP2350A/B（RP2040/RP2350 跨代）
- 芯片/内核：Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz
- 存储/SDK 版本：264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- 表型/平台组：模块接线（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **microSD（SPI）**：推荐接线 VCC→3V3，GND→GND，CS→GP5，MOSI→GP3，MISO→GP4，SCK→GP2；电气要求：3.3V；SD 卡峰值电流大，加 10uF 去耦；施工提示：SPI 模式；Pico SDK 用 FatFs/littlefs；MicroPython `machine.SDCard`。
2. **WS2812B 灯带** 接线：VDD→5V，GND→GND，DIN→GPIO（经 330Ω）；电平/上拉/供电约束：5V 供电；3.3V 数据可能需电平转换；大电流独立供电；注意：RP2040 PIO 状态机最省资源；MicroPython `neopixel` 或 PIO 自定义程序；上电前用万用表核对 VCC-GND 不短路。
3. **SN65HVD230 CAN** — VCC→3.3V，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/L；边界条件：3.3V 收发器；120Ω 终端；易错点：Pico 无内置 CAN 控制器，需用 PIO/外部 MCP2515；Pico SDK 示例/库；首次接线先只接电源与地，确认无发热再接入信号线。
4. **DHT22/DHT11**：推荐接线 VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7k–10k 上拉；电气要求：3.3V 更安全；5V 输出需分压；施工提示：MicroPython `dht`；读取间隔；时序中断。
5. **INA219 / ADS1115** 接线：VCC→3V3，GND→GND，SDA→GP0，SCL→GP1；电平/上拉/供电约束：3.3V；地址可配；注意：MicroPython/Arduino 库；输入量程；上拉；上电前用万用表核对 VCC-GND 不短路。
6. **继电器模块** — VCC→5V，GND→GND，IN→GPIO（确认触发极性）；边界条件：继电器模块 5V 控制；3.3V GPIO 驱动能力有限，最好 MOSFET/光耦；易错点：强电隔离；感性负载吸收；不要用 3V3 给继电器线圈供电；首次接线先只接电源与地，确认无发热再接入信号线。
7. **ESP8266/ESP-01（AT）**：推荐接线 VCC→3.3V（≥300mA），GND→GND，TX/RX→UART，EN→3.3V；电气要求：3.3V 供电电流大；AT 固件；施工提示：Pico W/2 W 已内置 Wi-Fi 模块（CYW43439）可直接用，不必外接 ESP-01。
8. **MAX485 RS485** 接线：VCC→5V/3.3V，GND→GND，DI→TX，RO→RX，DE/RE→GPIO；电平/上拉/供电约束：MAX3485 为 3.3V；MAX485 5V 需电平转换；注意：Pico UART0/UART1；DE 时序；120Ω 终端；上电前用万用表核对 VCC-GND 不短路。
9. **旋转编码器/按键** — A/B/按键→GPIO + 上拉，公共端→GND；边界条件：3.3V 上拉；RC 消抖；易错点：Pico SDK gpio 中断；MicroPython IRQ 回调要短；首次接线先只接电源与地，确认无发热再接入信号线。
10. **SX1278 LoRa**：推荐接线 VCC→3V3，GND→GND，NSS→GP5，SCK→GP2，MOSI→GP3，MISO→GP4，DIO0/RESET→GPIO；电气要求：3.3V；发射峰值电流大加电容；施工提示：SPI 配置；天线；法规频段。
11. **HC-SR04** 接线：VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO；电平/上拉/供电约束：ECHO 5V 需分压/电平转换；3.3V 版本可直接接；注意：MicroPython `time_pulse_us`；Pico SDK 定时器/中断；上电前用万用表核对 VCC-GND 不短路。
12. **GPS NEO-6M** — VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；边界条件：3.3V UART；有源天线；易错点：UART0 与 USB 串口独立；MicroPython UART 中断/缓冲；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| microSD（SPI） | VCC→3V3，GND→GND，CS→GP5，MOSI→GP3，MISO→GP4，SCK→GP2 | 3.3V；SD 卡峰值电流大，加 10uF 去耦 | SPI 模式；Pico SDK 用 FatFs/littlefs；MicroPython 'machine.SDCard' |
| WS2812B 灯带 | VDD→5V，GND→GND，DIN→GPIO（经 330Ω） | 5V 供电；3.3V 数据可能需电平转换；大电流独立供电 | RP2040 PIO 状态机最省资源；MicroPython 'neopixel' 或 PIO 自定义程序 |
| SN65HVD230 CAN | VCC→3.3V，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/L | 3.3V 收发器；120Ω 终端 | Pico 无内置 CAN 控制器，需用 PIO/外部 MCP2515；Pico SDK 示例/库 |
| DHT22/DHT11 | VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7k–10k 上拉 | 3.3V 更安全；5V 输出需分压 | MicroPython 'dht'；读取间隔；时序中断 |
| INA219 / ADS1115 | VCC→3V3，GND→GND，SDA→GP0，SCL→GP1 | 3.3V；地址可配 | MicroPython/Arduino 库；输入量程；上拉 |
| 继电器模块 | VCC→5V，GND→GND，IN→GPIO（确认触发极性） | 继电器模块 5V 控制；3.3V GPIO 驱动能力有限，最好 MOSFET/光耦 | 强电隔离；感性负载吸收；不要用 3V3 给继电器线圈供电 |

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
    // 备注：microSD（SPI）
}

```

## 使用与核验建议

排查 RP2040/RP2350 跨代的「microSD（SPI）」问题时，先对照本表确认 RP2040 vs RP2350A/B 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：SPI 模式；Pico SDK 用 FatFs/littlefs；MicroPython `machine.SDCard`。
- 边界条件：5V 供电；3.3V 数据可能需电平转换；大电流独立供电。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040/RP2350 跨代对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2350 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「microSD（SPI）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「microSD（SPI）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- Raspberry Pi Pico / Pico 2 Datasheet 与 Pinout 对照
- Raspberry Pi pico-sdk v2.1.x Migration Guide RP2040→RP2350
- RP2040/RP2350 跨代硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-rp2040-rp2350-cross-wiring-001](./r01-rp2040-rp2350-cross-wiring-001.md)

---

**上一篇**：[RP2040/RP2350 跨代模块接线速查表：ST7789 SPI TFT（Raspberr](./r01-rp2040-rp2350-cross-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 工具链命令速查表：UF2 转换（RP2040 (Raspberry Pi Pico](./r01-rp2040-toolchain-001.md)
