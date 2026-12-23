---
title: "RP2040/RP2350 跨代错误码速查表：BOOTSEL 无 RPI-RP2 盘 / 无法进入下载模式（Raspberry Pi Pico vs Pico 2）"
description: "RP2040/RP2350 跨代错误码速查表：BOOTSEL 无 RPI-RP2 盘 / 无法进入下载模式；适用 Raspberry Pi Pico vs Pico 2 与 pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040/RP2350 跨代 / Raspberry Pi Pico vs Pico 2 / pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）"
  - "Raspberry Pi Pico / Pico 2 Datasheet 与 Pinout 对照"
  - "Raspberry Pi pico-sdk v2.1.x Migration Guide RP2040→RP2350"
  - "RP2040/RP2350 跨代 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# RP2040/RP2350 跨代错误码速查表：BOOTSEL 无 RPI-RP2 盘 / 无法进入下载模式（Raspberry Pi Pico vs Pico 2）

> **适用型号/版本**：RP2040/RP2350 跨代（代表型号：Raspberry Pi Pico vs Pico 2）｜ **SDK/工具链**：pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Pico vs Pico 2（RP2040/RP2350 跨代）
- 芯片/内核：Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz
- 存储/SDK 版本：264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- 表型/平台组：错误码（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **BOOTSEL 无 RPI-RP2 盘 / 无法进入下载模式**：可能原因：BOOTSEL 按键/Flash CS 未拉低/USB 线缆/供电/板卡损坏；排查与修复：按住 BOOTSEL 再插 USB（上电时保持拉低）；换数据线/USB 口；若 Flash 损坏仍应进 Bootrom；测 3V3/USB 供电；尝试 SWD 擦除；边界/易误判：自行设计板需保证 BOOTSEL 可拉低 QSPI CS；无线版 Pico W 的 BOOTSEL 位置/布局。
2. **openocd: unable to find a matching CMSIS-DAP device** — 触发条件：调试器驱动/权限/接线/SWD 线序/目标未供电；处理步骤：检查 SWDIO/SWCLK/GND 与 3V3；安装 udev 规则/权限；降低 adapter speed；确认调试器固件；用 `lsusb` 检查；注意：Pico 调试排针 3 针；不要接错到 RUN/BOOTSEL；先保留原始日志/错误码再修改。
3. **XOSC failed to start / 时钟初始化卡死**：原因外部 12MHz 晶振未起振/负载电容/焊接/时钟配置错误；修复检查 XIN/XOUT 12MHz 晶振与负载电容；用内部 ROSC 先启动确认板子；检查 PLL 配置与等待 lock 循环；查看 `pico-sdk` clock 配置；边界条件/易错：Pico 板载 12MHz 晶振；自制板负载电容与布局影响起振；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **USB 设备无法枚举 / 复位后断开**：可能原因：USB 供电/D+/D- 走线/TinyUSB 配置/stdio 配置/驱动；排查与修复：确认 USB 数据线；检查 D+/D- 与 3.3V；确认 `stdio_usb_init()`/TinyUSB 配置；查看设备管理器/`lsusb`/`dmesg`；尝试原厂 Pico 排障；边界/易误判：Pico W 的 USB 与无线供电/引脚注意；自定义板需 27Ω 串联/ESD 防护。
5. **picotool: no accessible RP2040/RP2350 devices in BOOTSEL mode** — 触发条件：未进入 BOOTSEL/USB 权限/驱动/线缆/其他系统占用；处理步骤：按住 BOOTSEL 插 USB；检查 `lsusb` 是否有 Raspberry Pi 设备；udev 规则/权限；换数据线/USB 口；尝试 `picotool info`；注意：Windows 需驱动/设置；macOS 权限；某些集线器供电不足；先保留原始日志/错误码再修改。
6. **MicroPython: failed to access /dev/ttyACM0 / device busy**：原因权限不足/设备节点不对/MicroPython 未运行/串口被占用/挂载问题；修复加入 dialout 组并重新登录；检查 `/dev/ttyACM*`；确认已刷 MicroPython；`mpremote connect list`；卸载自动挂载的 RPI-RP2/CIRCUITPY 盘；边界条件/易错：按住 BOOTSEL 出现的是 Bootrom UF2 盘不是 REPL；运行后才能看到串口 REPL；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **ModuleNotFoundError: No module named 'machine' / rp2**：可能原因：在桌面 Python 而非 MicroPython 运行，或刷了 CircuitPython（用 board/busio 而非 machine）；排查与修复：用 `mpremote run` 或 REPL 在板端执行；确认固件类型（MicroPython vs CircuitPython）；桌面脚本不要 import machine；边界/易误判：MicroPython 与 CircuitPython API 不同；UF2 文件名/来源要对应。
8. **Flash overflowed by N bytes / region RAM overflowed** — 触发条件：代码/数据超过 Flash 2MB/4MB 或 RAM 264KB/520KB；处理步骤：查看 .map/.size；删除未用库/大数组/调试日志；大缓冲放 PSRAM（RP2350 需要外部 PSRAM）或裁剪；调整链接脚本需与 Flash 容量匹配；注意：Pico 2 为 4MB Flash/520KB RAM；自定板 Flash 容量不同需配置 board header；先保留原始日志/错误码再修改。
9. **PIO program too long / PIO 状态机异常**：原因 PIO 指令超过 32 条/状态机数量或引脚配置冲突/时钟分频错；修复拆分程序或改用硬件外设；检查 `pio_add_program` 返回地址/偏移；确认 SM 引脚映射与 `pio_sm_set_consecutive_pins`；计算 clkdiv 与 FIFO 行为；边界条件/易错：每 PIO 仅 32 条共享指令；4 个状态机共享指令内存；RP2350 多 PIO2；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **DMA 卡死/数据错误**：可能原因：DMA 通道冲突/缓冲区对齐/错误触发/未清中断；排查与修复：检查通道分配与 DREQ；确认缓冲区生命周期（不能是局部变量）；检查传输计数/对齐；清中断标志；用轮询对比验证；边界/易误判：DMA 与 CPU 同时访问 XIP Flash 可能限速；注意内存屏障。
11. **无线（Pico W/2 W）无法连接 Wi-Fi / 找不到 cyw43** — 触发条件：固件/SDK 配置缺失/天线/供电/凭据；处理步骤：确认 `PICO_BOARD=pico_w` 或 `pico2_w`、cyw43 固件子模块；MicroPython 对应固件；检查天线与供电；扫描 Wi-Fi 验证；示例代码最小化；注意：Pico W 的 LED/无线芯片连接方式与普通 Pico 不同；需初始化 cyw43；先保留原始日志/错误码再修改。
12. **I2C bus locked / SDA held low / timeout**：原因从机拉低 SDA/地址错/上拉缺失/总线电容大/未释放引脚；修复断电检查接线与上拉（4.7kΩ 到 3.3V）；扫描地址；发 9 个 SCL 脉冲释放；降低速率；确认 GPIO 功能选择为 I2C；检查从机供电；边界条件/易错：I2C 引脚未配置为 I2C 功能是最常见原因；MicroPython `SoftI2C` 可绕过硬件 I2C 测试；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| BOOTSEL 无 RPI-RP2 盘 / 无法进入下载模式 | BOOTSEL 按键/Flash CS 未拉低/USB 线缆/供电/板卡损坏 | 按住 BOOTSEL 再插 USB（上电时保持拉低）；换数据线/USB 口；若 Flash 损坏仍应进 Bootrom；测 3V3/USB 供电；尝试 SWD 擦除 | 自行设计板需保证 BOOTSEL 可拉低 QSPI CS；无线版 Pico W 的 BOOTSEL 位置/布局 |
| openocd: unable to find a matching CMSIS-DAP device | 调试器驱动/权限/接线/SWD 线序/目标未供电 | 检查 SWDIO/SWCLK/GND 与 3V3；安装 udev 规则/权限；降低 adapter speed；确认调试器固件；用 'lsusb' 检查 | Pico 调试排针 3 针；不要接错到 RUN/BOOTSEL |
| XOSC failed to start / 时钟初始化卡死 | 外部 12MHz 晶振未起振/负载电容/焊接/时钟配置错误 | 检查 XIN/XOUT 12MHz 晶振与负载电容；用内部 ROSC 先启动确认板子；检查 PLL 配置与等待 lock 循环；查看 'pico-sdk' clock 配置 | Pico 板载 12MHz 晶振；自制板负载电容与布局影响起振 |
| USB 设备无法枚举 / 复位后断开 | USB 供电/D+/D- 走线/TinyUSB 配置/stdio 配置/驱动 | 确认 USB 数据线；检查 D+/D- 与 3.3V；确认 'stdio_usb_init'/TinyUSB 配置；查看设备管理器/'lsusb'/'dmesg'；尝试原厂 Pico 排障 | Pico W 的 USB 与无线供电/引脚注意；自定义板需 27Ω 串联/ESD 防护 |
| picotool: no accessible RP2040/RP2350 devices in BOOTSEL mode | 未进入 BOOTSEL/USB 权限/驱动/线缆/其他系统占用 | 按住 BOOTSEL 插 USB；检查 'lsusb' 是否有 Raspberry Pi 设备；udev 规则/权限；换数据线/USB 口；尝试 'picotool info' | Windows 需驱动/设置；macOS 权限；某些集线器供电不足 |
| MicroPython: failed to access /dev/ttyACM0 / device busy | 权限不足/设备节点不对/MicroPython 未运行/串口被占用/挂载问题 | 加入 dialout 组并重新登录；检查 '/dev/ttyACM*'；确认已刷 MicroPython；'mpremote connect list'；卸载自动挂载的 RPI-RP2/CIRCUITPY 盘 | 按住 BOOTSEL 出现的是 Bootrom UF2 盘不是 REPL；运行后才能看到串口 REPL |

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
    // 备注：BOOTSEL 无 RPI-RP2 盘 / 无法进入下载模式
}

```

## 使用与核验建议

本页聚焦 RP2040/RP2350 跨代的「BOOTSEL 无 RPI-RP2 盘 / 无法进入下载模式」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Raspberry Pi Pico vs Pico 2 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易误判：自行设计板需保证 BOOTSEL 可拉低 QSPI CS；无线版 Pico W 的 BOOTSEL 位置/布局。
- 边界条件：检查 SWDIO/SWCLK/GND 与 3V3；安装 udev 规则/权限；降低 adapter speed；确认调试器固件；用 `lsusb` 检查。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040/RP2350 跨代对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「BOOTSEL 无 RPI-RP2 盘 / 无法进入下载模式」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「BOOTSEL 无 RPI-RP2 盘 / 无法进入下载模式」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：错误码 / r01-rp2040-rp2350-cross-error-004](./r01-rp2040-rp2350-cross-error-004.md)

---

**上一篇**：[RP2040/RP2350 跨代 API 对照速查表：I2C 初始化/读写（RP2040 vs](./r01-rp2040-rp2350-cross-api-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代错误码速查表：DMA 卡死/数据错误（RP2040 vs RP](./r01-rp2040-rp2350-cross-error-002.md)
