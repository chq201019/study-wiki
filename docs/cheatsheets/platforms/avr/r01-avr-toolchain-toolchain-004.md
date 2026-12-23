---
title: "AVR 工具链/熔丝/ISP 工具链命令速查表：工具链版本（Arduino UNO / Nano / Mega / Pro Micro）"
description: "AVR 工具链/熔丝/ISP 工具链命令速查表：工具链版本；适用 Arduino UNO / Nano / Mega / Pro Micro 与 avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / Arduino UNO / Nano / Mega / Pro Micro / avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x"
sources:
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "avrdude 8.0 Manual（配置、fuse 读写、ISP 参数）"
  - "Arduino AVR Core 1.8.6 & Arduino CLI 1.x Documentation"
  - "AVR 工具链/熔丝/ISP 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 工具链命令速查表：工具链版本（Arduino UNO / Nano / Mega / Pro Micro）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表型号：Arduino UNO / Nano / Mega / Pro Micro）｜ **SDK/工具链**：avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino UNO / Nano / Mega / Pro Micro（AVR 工具链/熔丝/ISP）
- 芯片/内核：AVR 8-bit RISC（统一 avr-gcc/avrdude 工具链）
- 存储/SDK 版本：按目标 MCU 型号（Flash/SRAM/EEPROM 与 fuse 位不同）；avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x
- 文档版本：Microchip AVR Instruction Set Manual DS40002198
- 表型/平台组：工具链命令（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链版本**：命令 `avr-gcc --version && avrdude -v | head -2`；适用/版本：avr-gcc 7.3.0 / avrdude 8.0；说明：Arduino 自带工具链与系统包可能版本不同；统一 PATH/CI。
2. **读取熔丝位** — 执行 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`（avrdude 8.0）；操作要点：先备份原值；CKDIV8/BOOTSZ/BODLEVEL 等含义查 datasheet/fuse 计算器；执行前确认端口/目标/权限与环境变量。
3. **生成 HEX**：`avr-objcopy -O ihex -R .eeprom blink.elf blink.hex`；版本边界：avr-gcc 7.3.0；备注：烧录用 .hex；需要 EEPROM 单独处理；检查 Flash 地址；失败时先看首个 error/日志，不要反复盲目重试。
4. **错误排查**：命令 `avrdude -c usbasp -p m328p -vvvv -U flash:r:test.hex:i`；适用/版本：avrdude 8.0；说明：-vvvv 查看通信细节；目标供电/线序/时钟/芯片签名；不要盲目改 fuse。
5. **Arduino CLI 板卡列表** — 执行 `arduino-cli board list`（Arduino CLI 1.x）；操作要点：识别端口/板型；Leonardo 原生 USB 与 UNO 串口区别；驱动；执行前确认端口/目标/权限与环境变量。
6. **熔丝恢复/高压编程**：`avrdude -c usbasp -p m328p -U hfuse:r:-:h`；版本边界：AVR 高压编程器（HVPP/HVSP）；备注：RSTDISBL/DWEN/SPIEN 误烧后 ISP 失效，需高压并行/串行编程器恢复；建议先备份 fuse；失败时先看首个 error/日志，不要反复盲目重试。
7. **USBasp 固件/跳线**：命令 `lsusb | grep -i "16c0:05dc" || lsusb | grep -i usbasp`；适用/版本：Linux；说明：USBasp VID/PID；3.3V/5V 跳线；目标供电；udev/权限。
8. **Arduino CLI 编译** — 执行 `arduino-cli compile --fqbn arduino:avr:uno blink`（Arduino CLI 1.x / AVR Core 1.8.6）；操作要点：FQBN 按板卡（uno/mega/nano/leonardo）；库管理/额外开发板 URL；执行前确认端口/目标/权限与环境变量。
9. **设置 Lock 位**：`avrdude -c usbasp -p m328p -U lock:w:0xFF:m`；版本边界：avrdude 8.0；备注：0xFF 解锁/无效保护；产品保护位与解锁流程需规划；失败时先看首个 error/日志，不要反复盲目重试。
10. **Arduino CLI 上传**：命令 `arduino-cli upload -p /dev/ttyACM0 --fqbn arduino:avr:uno blink`；适用/版本：Arduino CLI 1.x；说明：UNO 是 USB 转串口；Leonardo/Micro 是原生 USB CDC；端口不同。
11. **串口监控** — 执行 `minicom -D /dev/ttyUSB0 -b 115200`（minicom 2.9）；操作要点：UNO 默认 9600/115200 按代码；Leonardo 端口重置后需等待；退出 Ctrl+A Ctrl+Q；执行前确认端口/目标/权限与环境变量。
12. **Arduino as ISP**：`avrdude -c stk500v1 -P /dev/ttyUSB0 -b 19200 -p m328p -U flash:w:blink.hex:i`；版本边界：avrdude 8.0；备注：Arduino 烧 ArduinoISP 固件；RESET 接目标 RESET；10uF 电容防自动复位；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 工具链版本 | avr-gcc --version && avrdude -v \| head -2 | avr-gcc 7.3.0 / avrdude 8.0 | Arduino 自带工具链与系统包可能版本不同；统一 PATH/CI |
| 读取熔丝位 | avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | avrdude 8.0 | 先备份原值；CKDIV8/BOOTSZ/BODLEVEL 等含义查 datasheet/fuse 计算器 |
| 生成 HEX | avr-objcopy -O ihex -R .eeprom blink.elf blink.hex | avr-gcc 7.3.0 | 烧录用 .hex；需要 EEPROM 单独处理；检查 Flash 地址 |
| 错误排查 | avrdude -c usbasp -p m328p -vvvv -U flash:r:test.hex:i | avrdude 8.0 | -vvvv 查看通信细节；目标供电/线序/时钟/芯片签名；不要盲目改 fuse |
| Arduino CLI 板卡列表 | arduino-cli board list | Arduino CLI 1.x | 识别端口/板型；Leonardo 原生 USB 与 UNO 串口区别；驱动 |
| 熔丝恢复/高压编程 | avrdude -c usbasp -p m328p -U hfuse:r:-:h | AVR 高压编程器（HVPP/HVSP） | RSTDISBL/DWEN/SPIEN 误烧后 ISP 失效，需高压并行/串行编程器恢复；建议先备份 fuse |

## 命令 / 代码片段

```bash
# AVR 工具链/熔丝/ISP 常用命令片段（按本表顺序执行）
# 工具链版本 | avr-gcc 7.3.0 / avrdude 8.0
avr-gcc --version && avrdude -v | head -2
# 读取熔丝位 | avrdude 8.0
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
# 生成 HEX | avr-gcc 7.3.0
avr-objcopy -O ihex -R .eeprom blink.elf blink.hex
# 错误排查 | avrdude 8.0
avrdude -c usbasp -p m328p -vvvv -U flash:r:test.hex:i
# Arduino CLI 板卡列表 | Arduino CLI 1.x
arduino-cli board list
```

## 使用与核验建议

用于 AVR 工具链/熔丝/ISP 项目评审时，可按「工具链版本」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 Arduino UNO / Nano / Mega / Pro Micro 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：Arduino 自带工具链与系统包可能版本不同；统一 PATH/CI。
- 边界条件：先备份原值；CKDIV8/BOOTSZ/BODLEVEL 等含义查 datasheet/fuse 计算器。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 AVR 工具链/熔丝/ISP 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「工具链版本」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「工具链版本」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip AVR Instruction Set Manual DS40002198
- avrdude 8.0 Manual（配置、fuse 读写、ISP 参数）
- Arduino AVR Core 1.8.6 & Arduino CLI 1.x Documentation
- AVR 工具链/熔丝/ISP 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-avr-toolchain-toolchain-002](./r01-avr-toolchain-toolchain-002.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 工具链命令速查表：USBasp 固件/跳线（ATmega328P](./r01-avr-toolchain-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 工具链命令速查表：UPDI 烧录（megaAVR 0）（ATmeg](./r01-avr-toolchain-toolchain-005.md)
