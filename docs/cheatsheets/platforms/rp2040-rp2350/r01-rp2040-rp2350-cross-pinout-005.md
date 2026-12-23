---
title: "RP2040/RP2350 跨代引脚映射速查表：BOOTSEL / RUN / SWD（RP2040 vs RP2350A/B）"
description: "RP2040/RP2350 跨代引脚映射速查表：BOOTSEL / RUN / SWD；适用 RP2040 vs RP2350A/B 与 pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040/RP2350 跨代 / RP2040 vs RP2350A/B / pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）"
  - "Raspberry Pi Pico / Pico 2 Datasheet 与 Pinout 对照"
  - "Raspberry Pi pico-sdk v2.1.x Migration Guide RP2040→RP2350"
  - "RP2040/RP2350 跨代 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# RP2040/RP2350 跨代引脚映射速查表：BOOTSEL / RUN / SWD（RP2040 vs RP2350A/B）

> **适用型号/版本**：RP2040/RP2350 跨代（代表型号：RP2040 vs RP2350A/B）｜ **SDK/工具链**：pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 vs RP2350A/B（RP2040/RP2350 跨代）
- 芯片/内核：Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz
- 存储/SDK 版本：264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- 表型/平台组：引脚映射（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **BOOTSEL / RUN / SWD**：复用/功能为 UF2 下载 / 复位 / 调试接口；电气与使用约束：两代调试排针兼容；RP2350 支持 Arm/RISC-V 双架构与 TrustZone 安全启动。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **SDK/固件兼容**（pico-sdk v2.x 双目标；MicroPython v1.25+ / Arduino-Pico 4.x）：第三方底层库可能仅支持 RP2040；迁移后回归测试 PIO/DMA/无线/USB；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **USB D+/D-** 支持 RP2040 与 RP2350 均内置 USB 控制器；边界条件：Pico 2 的 USB 仍通过同一 micro-USB 口；UF2 引导方式相同但 family ID 不同；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **串口/总线默认引脚（RP2040/RP2350 跨代）**：复用/功能为 UART TX=GP0、RX=GP1；I2C SDA=GP0、SCL=GP1；SPI MOSI=GP3、SCK=GP2；电气与使用约束：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **BOOTSEL / RUN / SWD**（BOOTSEL 拉低 QSPI CS；RUN 复位；SWD 3 针调试）：两代调试排针兼容；BOOTSEL 需上电保持拉低；UF2 family ID 不同不可互刷；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **ADC 通道** 支持 Pico 引出 GP26–28（ADC0–2）；RP2350 更多 ADC 通道按封装；边界条件：输入 0–3.3V；参考电压 ADC_VREF；两代寄存器/通道映射需用 SDK API 或查 datasheet；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PWM/定时器资源（RP2040/RP2350 跨代）**：复用/功能为 Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz 的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **ADC/模拟输入（RP2040/RP2350 跨代）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **Flash/PSRAM/存储占用（RP2040/RP2350 跨代）** 支持 264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **SDK 兼容**：复用/功能为 pico-sdk v2.x 同时支持 RP2040/RP2350；电气与使用约束：使用 `pico_set_platform`/board 选择目标；检查第三方库是否支持 RP2350。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **USB 控制器**（两代均 USB 1.1 Full-Speed；D+/D- 专用引脚）：设备栈/TinyUSB 兼容；Pico 2 的 USB 仍经同一接口；UF2 引导相同流程；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **TrustZone/安全启动（RP2350）** 支持 Arm TrustZone-M、OTP、安全启动/签名镜像；边界条件：仅 RP2350 Arm 模式；RISC-V 模式安全特性不同；开发阶段不要误烧 OTP；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| BOOTSEL / RUN / SWD | UF2 下载 / 复位 / 调试接口 | 两代调试排针兼容；RP2350 支持 Arm/RISC-V 双架构与 TrustZone 安全启动 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| SDK/固件兼容 | pico-sdk v2.x 双目标；MicroPython v1.25+ / Arduino-Pico 4.x | 第三方底层库可能仅支持 RP2040；迁移后回归测试 PIO/DMA/无线/USB | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| USB D+/D- | RP2040 与 RP2350 均内置 USB 控制器 | Pico 2 的 USB 仍通过同一 micro-USB 口；UF2 引导方式相同但 family ID 不同 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（RP2040/RP2350 跨代） | UART TX=GP0、RX=GP1；I2C SDA=GP0、SCL=GP1；SPI MOSI=GP3、SCK=GP2 | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| BOOTSEL / RUN / SWD | BOOTSEL 拉低 QSPI CS；RUN 复位；SWD 3 针调试 | 两代调试排针兼容；BOOTSEL 需上电保持拉低；UF2 family ID 不同不可互刷 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| ADC 通道 | Pico 引出 GP26–28（ADC0–2）；RP2350 更多 ADC 通道按封装 | 输入 0–3.3V；参考电压 ADC_VREF；两代寄存器/通道映射需用 SDK API 或查 datasheet | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |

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
    // 备注：BOOTSEL / RUN / SWD
}

```

## 使用与核验建议

用于 RP2040/RP2350 跨代项目评审时，可按「BOOTSEL / RUN / SWD」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 RP2040 vs RP2350A/B 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：两代调试排针兼容；RP2350 支持 Arm/RISC-V 双架构与 TrustZone 安全启动。
- 边界条件：第三方底层库可能仅支持 RP2040；迁移后回归测试 PIO/DMA/无线/USB。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040/RP2350 跨代对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「BOOTSEL / RUN / SWD」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「BOOTSEL / RUN / SWD」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- Raspberry Pi Pico / Pico 2 Datasheet 与 Pinout 对照
- Raspberry Pi pico-sdk v2.1.x Migration Guide RP2040→RP2350
- RP2040/RP2350 跨代 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-rp2040-rp2350-cross-pinout-008](./r01-rp2040-rp2350-cross-pinout-008.md)

---

**上一篇**：[RP2040/RP2350 跨代引脚映射速查表：GP23 / GP24 / GP25（Rasp](./r01-rp2040-rp2350-cross-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代引脚映射速查表：GP26–GP28（Pico W vs Pic](./r01-rp2040-rp2350-cross-pinout-006.md)
