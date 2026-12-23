---
title: "RP2040/RP2350 跨代错误码速查表：DMA 卡死/数据错误（RP2040 vs RP2350A/B）"
description: "RP2040/RP2350 跨代错误码速查表：DMA 卡死/数据错误；适用 RP2040 vs RP2350A/B 与 pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040/RP2350 跨代 / RP2040 vs RP2350A/B / pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）"
  - "Raspberry Pi Pico / Pico 2 Datasheet 与 Pinout 对照"
  - "Raspberry Pi pico-sdk v2.1.x Migration Guide RP2040→RP2350"
  - "RP2040/RP2350 跨代 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# RP2040/RP2350 跨代错误码速查表：DMA 卡死/数据错误（RP2040 vs RP2350A/B）

> **适用型号/版本**：RP2040/RP2350 跨代（代表型号：RP2040 vs RP2350A/B）｜ **SDK/工具链**：pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 vs RP2350A/B（RP2040/RP2350 跨代）
- 芯片/内核：Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz
- 存储/SDK 版本：264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- 表型/平台组：错误码（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **DMA 卡死/数据错误**：可能原因：DMA 通道冲突/缓冲区对齐/错误触发/未清中断；排查与修复：检查通道分配与 DREQ；确认缓冲区生命周期（不能是局部变量）；检查传输计数/对齐；清中断标志；用轮询对比验证；边界/易误判：DMA 与 CPU 同时访问 XIP Flash 可能限速；注意内存屏障。
2. **程序一上电不运行/只跑 Bootrom** — 触发条件：Flash 未正确烧录/链接脚本地址/BOOTSEL/Flash 引脚/供电；处理步骤：确认 UF2 已写入并校验；检查 QSPI 引脚与 Flash 型号；测 3V3/VSYS；连接 SWD 看 PC；用原厂 Pico 对比；注意：自定板 Flash CS/SCLK 等引脚与 Pico 参考设计一致；Flash 容量/模式配置；先保留原始日志/错误码再修改。
3. **Hard fault / panic / assert failed in Pico SDK**：原因空指针/数组越界/栈溢出/时钟/链接脚本/中断；修复看 panic 输出/backtrace；检查任务栈与堆；用 `arm-none-eabi-gdb` 定位 PC/LR；检查链接脚本与内存使用；启用断言/调试符号；边界条件/易错：Pico SDK 默认 panic 输出到 UART/USB；按板卡 stdio 配置查看；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **openocd: unable to find a matching CMSIS-DAP device**：可能原因：调试器驱动/权限/接线/SWD 线序/目标未供电；排查与修复：检查 SWDIO/SWCLK/GND 与 3V3；安装 udev 规则/权限；降低 adapter speed；确认调试器固件；用 `lsusb` 检查；边界/易误判：Pico 调试排针 3 针；不要接错到 RUN/BOOTSEL。
5. **Deep sleep/dormant 唤醒失败** — 触发条件：唤醒源配置/时钟关闭/GPIO 状态/看门狗；处理步骤：使用 pico-sdk sleep 示例；确认唤醒 GPIO/定时器配置与休眠前外设状态；休眠后时钟恢复；检查 WATCHDOG 行为；注意：RP2040 休眠模式较受限；RP2350 低功耗特性不同；调试器连接影响休眠；先保留原始日志/错误码再修改。
6. **SPI 数据全 0/全 FF 或错位**：原因 CPOL/CPHA/位宽/片选/引脚功能选择/时钟速度；修复核对从设备时序模式；检查 CS 控制与上拉；降低 SPI 时钟；确认 MOSI/MISO 方向与 GPIO 功能；用逻辑分析仪/回环测试；边界条件/易错：SPIO 与 SPI1 引脚组不同；SPI 引脚功能选择写错会无波形；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **ADC 读值不准/跳动**：可能原因：输入超 3.3V/参考电压/高阻抗/未配置 GPIO 模拟/噪声；排查与修复：输入 0–3.3V 加限幅保护；加 RC 滤波/运放缓冲；使用 ADC_VREF 良好去耦；软件平均/校准；确认引脚 GP26–28 与 ADC 通道；边界/易误判：RP2040 ADC 部分输入与温度/VSYS 共用通道；GP29 一般未引出。
8. **MicroPython: failed to access /dev/ttyACM0 / device busy** — 触发条件：权限不足/设备节点不对/MicroPython 未运行/串口被占用/挂载问题；处理步骤：加入 dialout 组并重新登录；检查 `/dev/ttyACM*`；确认已刷 MicroPython；`mpremote connect list`；卸载自动挂载的 RPI-RP2/CIRCUITPY 盘；注意：按住 BOOTSEL 出现的是 Bootrom UF2 盘不是 REPL；运行后才能看到串口 REPL；先保留原始日志/错误码再修改。
9. **XOSC failed to start / 时钟初始化卡死**：原因外部 12MHz 晶振未起振/负载电容/焊接/时钟配置错误；修复检查 XIN/XOUT 12MHz 晶振与负载电容；用内部 ROSC 先启动确认板子；检查 PLL 配置与等待 lock 循环；查看 `pico-sdk` clock 配置；边界条件/易错：Pico 板载 12MHz 晶振；自制板负载电容与布局影响起振；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **ModuleNotFoundError: No module named 'machine' / rp2**：可能原因：在桌面 Python 而非 MicroPython 运行，或刷了 CircuitPython（用 board/busio 而非 machine）；排查与修复：用 `mpremote run` 或 REPL 在板端执行；确认固件类型（MicroPython vs CircuitPython）；桌面脚本不要 import machine；边界/易误判：MicroPython 与 CircuitPython API 不同；UF2 文件名/来源要对应。
11. **从 RP2040 迁到 RP2350 后 PIO/DMA 异常** — 触发条件：PIO 指令/状态机资源/时钟/外设基址/库仅支持 RP2040；处理步骤：用 pico-sdk v2.x 重新配置 board/platform；检查第三方库对 RP2350 支持；重新计算 clkdiv/波特率；跑双目标构建；注意：RP2350 有 PIO2/150MHz/HSTX/TrustZone；不能假设与 RP2040 完全一致；先保留原始日志/错误码再修改。
12. **I2C bus locked / SDA held low / timeout**：原因从机拉低 SDA/地址错/上拉缺失/总线电容大/未释放引脚；修复断电检查接线与上拉（4.7kΩ 到 3.3V）；扫描地址；发 9 个 SCL 脉冲释放；降低速率；确认 GPIO 功能选择为 I2C；检查从机供电；边界条件/易错：I2C 引脚未配置为 I2C 功能是最常见原因；MicroPython `SoftI2C` 可绕过硬件 I2C 测试；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| DMA 卡死/数据错误 | DMA 通道冲突/缓冲区对齐/错误触发/未清中断 | 检查通道分配与 DREQ；确认缓冲区生命周期（不能是局部变量）；检查传输计数/对齐；清中断标志；用轮询对比验证 | DMA 与 CPU 同时访问 XIP Flash 可能限速；注意内存屏障 |
| 程序一上电不运行/只跑 Bootrom | Flash 未正确烧录/链接脚本地址/BOOTSEL/Flash 引脚/供电 | 确认 UF2 已写入并校验；检查 QSPI 引脚与 Flash 型号；测 3V3/VSYS；连接 SWD 看 PC；用原厂 Pico 对比 | 自定板 Flash CS/SCLK 等引脚与 Pico 参考设计一致；Flash 容量/模式配置 |
| Hard fault / panic / assert failed in Pico SDK | 空指针/数组越界/栈溢出/时钟/链接脚本/中断 | 看 panic 输出/backtrace；检查任务栈与堆；用 'arm-none-eabi-gdb' 定位 PC/LR；检查链接脚本与内存使用；启用断言/调试符号 | Pico SDK 默认 panic 输出到 UART/USB；按板卡 stdio 配置查看 |
| openocd: unable to find a matching CMSIS-DAP device | 调试器驱动/权限/接线/SWD 线序/目标未供电 | 检查 SWDIO/SWCLK/GND 与 3V3；安装 udev 规则/权限；降低 adapter speed；确认调试器固件；用 'lsusb' 检查 | Pico 调试排针 3 针；不要接错到 RUN/BOOTSEL |
| Deep sleep/dormant 唤醒失败 | 唤醒源配置/时钟关闭/GPIO 状态/看门狗 | 使用 pico-sdk sleep 示例；确认唤醒 GPIO/定时器配置与休眠前外设状态；休眠后时钟恢复；检查 WATCHDOG 行为 | RP2040 休眠模式较受限；RP2350 低功耗特性不同；调试器连接影响休眠 |
| SPI 数据全 0/全 FF 或错位 | CPOL/CPHA/位宽/片选/引脚功能选择/时钟速度 | 核对从设备时序模式；检查 CS 控制与上拉；降低 SPI 时钟；确认 MOSI/MISO 方向与 GPIO 功能；用逻辑分析仪/回环测试 | SPIO 与 SPI1 引脚组不同；SPI 引脚功能选择写错会无波形 |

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
    // 备注：DMA 卡死/数据错误
}

```

## 使用与核验建议

用于 RP2040/RP2350 跨代项目评审时，可按「DMA 卡死/数据错误」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 RP2040 vs RP2350A/B 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易误判：DMA 与 CPU 同时访问 XIP Flash 可能限速；注意内存屏障。
- 边界条件：确认 UF2 已写入并校验；检查 QSPI 引脚与 Flash 型号；测 3V3/VSYS；连接 SWD 看 PC；用原厂 Pico 对比。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040/RP2350 跨代对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「DMA 卡死/数据错误」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「DMA 卡死/数据错误」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- Raspberry Pi Pico / Pico 2 Datasheet 与 Pinout 对照
- Raspberry Pi pico-sdk v2.1.x Migration Guide RP2040→RP2350
- RP2040/RP2350 跨代官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-rp2040-rp2350-cross-error-001](./r01-rp2040-rp2350-cross-error-001.md)

---

**上一篇**：[RP2040/RP2350 跨代错误码速查表：BOOTSEL 无 RPI-RP2 盘 / 无法](./r01-rp2040-rp2350-cross-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代错误码速查表：ModuleNotFoundError: No](./r01-rp2040-rp2350-cross-error-003.md)
