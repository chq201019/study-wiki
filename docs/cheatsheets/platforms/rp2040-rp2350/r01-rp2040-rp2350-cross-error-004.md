---
title: "RP2040/RP2350 跨代错误码速查表：Deep sleep/dormant 唤醒失败（Raspberry Pi Pico vs Pico 2）"
description: "RP2040/RP2350 跨代错误码速查表：Deep sleep/dormant 唤醒失败；适用 Raspberry Pi Pico vs Pico 2 与 pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RP2040/RP2350 跨代错误码速查表：Deep sleep/dormant 唤醒失败（Raspberry Pi Pico vs Pico 2）

> **适用型号/版本**：RP2040/RP2350 跨代（代表型号：Raspberry Pi Pico vs Pico 2）｜ **SDK/工具链**：pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Pico vs Pico 2（RP2040/RP2350 跨代）
- 芯片/内核：Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz
- 存储/SDK 版本：264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- 表型/平台组：错误码（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Deep sleep/dormant 唤醒失败**：可能原因：唤醒源配置/时钟关闭/GPIO 状态/看门狗；排查与修复：使用 pico-sdk sleep 示例；确认唤醒 GPIO/定时器配置与休眠前外设状态；休眠后时钟恢复；检查 WATCHDOG 行为；边界/易误判：RP2040 休眠模式较受限；RP2350 低功耗特性不同；调试器连接影响休眠。
2. **MicroPython: failed to access /dev/ttyACM0 / device busy** — 触发条件：权限不足/设备节点不对/MicroPython 未运行/串口被占用/挂载问题；处理步骤：加入 dialout 组并重新登录；检查 `/dev/ttyACM*`；确认已刷 MicroPython；`mpremote connect list`；卸载自动挂载的 RPI-RP2/CIRCUITPY 盘；注意：按住 BOOTSEL 出现的是 Bootrom UF2 盘不是 REPL；运行后才能看到串口 REPL；先保留原始日志/错误码再修改。
3. **ModuleNotFoundError: No module named 'machine' / rp2**：原因在桌面 Python 而非 MicroPython 运行，或刷了 CircuitPython（用 board/busio 而非 machine）；修复用 `mpremote run` 或 REPL 在板端执行；确认固件类型（MicroPython vs CircuitPython）；桌面脚本不要 import machine；边界条件/易错：MicroPython 与 CircuitPython API 不同；UF2 文件名/来源要对应；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **从 RP2040 迁到 RP2350 后 PIO/DMA 异常**：可能原因：PIO 指令/状态机资源/时钟/外设基址/库仅支持 RP2040；排查与修复：用 pico-sdk v2.x 重新配置 board/platform；检查第三方库对 RP2350 支持；重新计算 clkdiv/波特率；跑双目标构建；边界/易误判：RP2350 有 PIO2/150MHz/HSTX/TrustZone；不能假设与 RP2040 完全一致。
5. **ADC 读值不准/跳动** — 触发条件：输入超 3.3V/参考电压/高阻抗/未配置 GPIO 模拟/噪声；处理步骤：输入 0–3.3V 加限幅保护；加 RC 滤波/运放缓冲；使用 ADC_VREF 良好去耦；软件平均/校准；确认引脚 GP26–28 与 ADC 通道；注意：RP2040 ADC 部分输入与温度/VSYS 共用通道；GP29 一般未引出；先保留原始日志/错误码再修改。
6. **Hard fault / panic / assert failed in Pico SDK**：原因空指针/数组越界/栈溢出/时钟/链接脚本/中断；修复看 panic 输出/backtrace；检查任务栈与堆；用 `arm-none-eabi-gdb` 定位 PC/LR；检查链接脚本与内存使用；启用断言/调试符号；边界条件/易错：Pico SDK 默认 panic 输出到 UART/USB；按板卡 stdio 配置查看；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **PIO program too long / PIO 状态机异常**：可能原因：PIO 指令超过 32 条/状态机数量或引脚配置冲突/时钟分频错；排查与修复：拆分程序或改用硬件外设；检查 `pio_add_program` 返回地址/偏移；确认 SM 引脚映射与 `pio_sm_set_consecutive_pins`；计算 clkdiv 与 FIFO 行为；边界/易误判：每 PIO 仅 32 条共享指令；4 个状态机共享指令内存；RP2350 多 PIO2。
8. **BOOTSEL 无 RPI-RP2 盘 / 无法进入下载模式** — 触发条件：BOOTSEL 按键/Flash CS 未拉低/USB 线缆/供电/板卡损坏；处理步骤：按住 BOOTSEL 再插 USB（上电时保持拉低）；换数据线/USB 口；若 Flash 损坏仍应进 Bootrom；测 3V3/USB 供电；尝试 SWD 擦除；注意：自行设计板需保证 BOOTSEL 可拉低 QSPI CS；无线版 Pico W 的 BOOTSEL 位置/布局；先保留原始日志/错误码再修改。
9. **USB 设备无法枚举 / 复位后断开**：原因 USB 供电/D+/D- 走线/TinyUSB 配置/stdio 配置/驱动；修复确认 USB 数据线；检查 D+/D- 与 3.3V；确认 `stdio_usb_init()`/TinyUSB 配置；查看设备管理器/`lsusb`/`dmesg`；尝试原厂 Pico 排障；边界条件/易错：Pico W 的 USB 与无线供电/引脚注意；自定义板需 27Ω 串联/ESD 防护；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **无线（Pico W/2 W）无法连接 Wi-Fi / 找不到 cyw43**：可能原因：固件/SDK 配置缺失/天线/供电/凭据；排查与修复：确认 `PICO_BOARD=pico_w` 或 `pico2_w`、cyw43 固件子模块；MicroPython 对应固件；检查天线与供电；扫描 Wi-Fi 验证；示例代码最小化；边界/易误判：Pico W 的 LED/无线芯片连接方式与普通 Pico 不同；需初始化 cyw43。
11. **I2C bus locked / SDA held low / timeout** — 触发条件：从机拉低 SDA/地址错/上拉缺失/总线电容大/未释放引脚；处理步骤：断电检查接线与上拉（4.7kΩ 到 3.3V）；扫描地址；发 9 个 SCL 脉冲释放；降低速率；确认 GPIO 功能选择为 I2C；检查从机供电；注意：I2C 引脚未配置为 I2C 功能是最常见原因；MicroPython `SoftI2C` 可绕过硬件 I2C 测试；先保留原始日志/错误码再修改。
12. **UF2 file not recognized / 拖入后无反应**：原因 UF2 文件损坏或 family ID 不匹配（RP2040 vs RP2350）；修复确认 UF2 是为当前芯片（RP2040/RP2350）构建；用 `picotool info -a` 查看 family ID；重新生成/转换 UF2；尝试 `picotool load -f`；边界条件/易错：RP2040 与 RP2350 的 UF2 family ID 不同，不能互刷；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| Deep sleep/dormant 唤醒失败 | 唤醒源配置/时钟关闭/GPIO 状态/看门狗 | 使用 pico-sdk sleep 示例；确认唤醒 GPIO/定时器配置与休眠前外设状态；休眠后时钟恢复；检查 WATCHDOG 行为 | RP2040 休眠模式较受限；RP2350 低功耗特性不同；调试器连接影响休眠 |
| MicroPython: failed to access /dev/ttyACM0 / device busy | 权限不足/设备节点不对/MicroPython 未运行/串口被占用/挂载问题 | 加入 dialout 组并重新登录；检查 '/dev/ttyACM*'；确认已刷 MicroPython；'mpremote connect list'；卸载自动挂载的 RPI-RP2/CIRCUITPY 盘 | 按住 BOOTSEL 出现的是 Bootrom UF2 盘不是 REPL；运行后才能看到串口 REPL |
| ModuleNotFoundError: No module named 'machine' / rp2 | 在桌面 Python 而非 MicroPython 运行，或刷了 CircuitPython（用 board/busio 而非 machine） | 用 'mpremote run' 或 REPL 在板端执行；确认固件类型（MicroPython vs CircuitPython）；桌面脚本不要 import machine | MicroPython 与 CircuitPython API 不同；UF2 文件名/来源要对应 |
| 从 RP2040 迁到 RP2350 后 PIO/DMA 异常 | PIO 指令/状态机资源/时钟/外设基址/库仅支持 RP2040 | 用 pico-sdk v2.x 重新配置 board/platform；检查第三方库对 RP2350 支持；重新计算 clkdiv/波特率；跑双目标构建 | RP2350 有 PIO2/150MHz/HSTX/TrustZone；不能假设与 RP2040 完全一致 |
| ADC 读值不准/跳动 | 输入超 3.3V/参考电压/高阻抗/未配置 GPIO 模拟/噪声 | 输入 0–3.3V 加限幅保护；加 RC 滤波/运放缓冲；使用 ADC_VREF 良好去耦；软件平均/校准；确认引脚 GP26–28 与 ADC 通道 | RP2040 ADC 部分输入与温度/VSYS 共用通道；GP29 一般未引出 |
| Hard fault / panic / assert failed in Pico SDK | 空指针/数组越界/栈溢出/时钟/链接脚本/中断 | 看 panic 输出/backtrace；检查任务栈与堆；用 'arm-none-eabi-gdb' 定位 PC/LR；检查链接脚本与内存使用；启用断言/调试符号 | Pico SDK 默认 panic 输出到 UART/USB；按板卡 stdio 配置查看 |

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
    // 备注：Deep sleep/dormant 唤醒失败
}

```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 RP2040/RP2350 跨代「Deep sleep/dormant 唤醒失败」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Raspberry Pi Pico vs Pico 2 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易误判：RP2040 休眠模式较受限；RP2350 低功耗特性不同；调试器连接影响休眠。
- 边界条件：加入 dialout 组并重新登录；检查 `/dev/ttyACM*`；确认已刷 MicroPython；`mpremote connect list`；卸载自动挂载的 RPI-RP2/CIRCUITPY 盘。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040/RP2350 跨代对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 RP2350 时：先核对目标平台 Pin Definitions/设备树中与「Deep sleep/dormant 唤醒失败」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Deep sleep/dormant 唤醒失败」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[RP2040/RP2350 跨代错误码速查表：ModuleNotFoundError: No](./r01-rp2040-rp2350-cross-error-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代错误码速查表：DMA 卡死/数据错误（RP2040 vs RP](./r01-rp2040-rp2350-cross-error-005.md)
