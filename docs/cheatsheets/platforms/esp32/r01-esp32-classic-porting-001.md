---
title: "ESP32 classic 移植/验证速查表：从 ESP32 classic 迁到 RP2040：GPIO 与引脚映射（ESP32-WROOM-32E）"
description: "ESP32 classic 移植/验证速查表：从 ESP32 classic 迁到 RP2040：GPIO 与引脚映射；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROOM-32E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32 Series Datasheet v4.2 (2024), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / SPI Flash"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# ESP32 classic 移植/验证速查表：从 ESP32 classic 迁到 RP2040：GPIO 与引脚映射（ESP32-WROOM-32E）

> **适用型号/版本**：ESP32 classic（代表型号：ESP32-WROOM-32E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E（ESP32 classic）
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash（WROOM-32E）/ 8 MB PSRAM 可选（WROVER-E）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：移植/验证（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗与唤醒**：源（ESP32 classic）ESP32 classic：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V，按 SDK 低功耗模式配置；目标（RP2040）RP2040：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V，按 SDK 低功耗模式配置；迁移动作/验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
2. **GPIO 与外设 API** — ESP32 classic 侧：Arduino-ESP32：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；RP2040 侧：Pico SDK：Pico SDK: gpio_init(pin); gpio_set_dir(pin, GPIO_OUT); gpio_put(pin, 1)；从 ESP32 classic 迁到 RP2040 时执行并验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Pico SDK 实现；保留统一超时/错误码。
3. **错误码与诊断**：源（ESP32 classic）ESP32 classic 示例：A fatal error occurred: Failed to connect to ESP32: No serial data received；目标（RP2040）RP2040 示例：UF2 file not recognized / 拖入后无反应；迁移动作/验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
4. **安全/量产配置与回归归档** — ESP32 classic 侧：ESP32 classic：ESP-IDF v5.5.x / arduino-esp32 3.3.x；RP2040 侧：RP2040：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x；从 ESP32 classic 迁到 RP2040 时执行并验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
5. **GPIO 上电默认态与输出驱动**：源（ESP32 classic）ESP32 classic 上电默认：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；输出能力见数据手册；目标（RP2040）RP2040 上电默认：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；输出能力见数据手册；迁移动作/验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
6. **电气与逻辑电平** — ESP32 classic 侧：ESP32 classic：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；RP2040 侧：RP2040：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；从 ESP32 classic 迁到 RP2040 时执行并验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
7. **时钟与主频**：源（ESP32 classic）ESP32 classic：Xtensa LX6 双核 240 MHz；目标（RP2040）RP2040：双核 Cortex-M0+ 133 MHz；迁移动作/验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
8. **存储与配置迁移** — ESP32 classic 侧：ESP32 classic：4 MB SPI Flash（WROOM-32E）/ 8 MB PSRAM 可选（WROVER-E）；RP2040 侧：RP2040：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；从 ESP32 classic 迁到 RP2040 时执行并验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
9. **启动配置与下载**：源（ESP32 classic）ESP32 classic 启动/调试：GPIO0、GPIO12–15（JTAG）；目标（RP2040）RP2040 启动/调试：BOOTSEL、SWDIO/SWCLK（调试排针）；迁移动作/验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
10. **串口与总线引脚** — ESP32 classic 侧：ESP32 classic：I2C GPIO21/GPIO22，SPI GPIO23/GPIO18，UART GPIO17/GPIO16；RP2040 侧：RP2040：I2C GP0（I2C0_SDA）/GP1（I2C0_SCL），SPI GP3（SPI0_TX）/GP2（SPI0_SCK），UART GP0（UART0_TX）/GP1（UART0_RX）；从 ESP32 classic 迁到 RP2040 时执行并验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
11. **工具链构建**：源（ESP32 classic）ESP32 classic：`idf.py --version && python3 --version`；目标（RP2040）RP2040：`arm-none-eabi-gcc --version && cmake --version && ninja --version`；迁移动作/验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。
12. **DMA、缓存与内存** — ESP32 classic 侧：ESP32 classic 内存/存储：4 MB SPI Flash（WROOM-32E）/ 8 MB PSRAM 可选（WROVER-E）；RP2040 侧：RP2040 内存/存储：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；从 ESP32 classic 迁到 RP2040 时执行并验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。

## 对照表

| 迁移项 | 源平台：ESP32 classic | 目标平台：RP2040 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 低功耗与唤醒 | ESP32 classic：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V，按 SDK 低功耗模式配置 | RP2040：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V，按 SDK 低功耗模式配置 | 列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间 |
| GPIO 与外设 API | Arduino-ESP32：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH) | Pico SDK：Pico SDK: gpio_init(pin); gpio_set_dir(pin, GPIO_OUT); gpio_put(pin, 1) | 先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Pico SDK 实现；保留统一超时/错误码 |
| 错误码与诊断 | ESP32 classic 示例：A fatal error occurred: Failed to connect to ESP32: No serial data received | RP2040 示例：UF2 file not recognized / 拖入后无反应 | 建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用 |
| 安全/量产配置与回归归档 | ESP32 classic：ESP-IDF v5.5.x / arduino-esp32 3.3.x | RP2040：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x | 对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明 |
| GPIO 上电默认态与输出驱动 | ESP32 classic 上电默认：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；输出能力见数据手册 | RP2040 上电默认：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；输出能力见数据手册 | 列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换 |
| 电气与逻辑电平 | ESP32 classic：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V | RP2040：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V | 列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：RP2040
# 主题：从 ESP32 classic 迁到 RP2040：GPIO 与引脚映射
# 工具链检查（pico-sdk v2.1.x / GCC 13.x）
arm-none-eabi-gcc --version && cmake --version && ninja --version
# 获取 SDK/子模块（pico-sdk v2.1.x）
git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init
# CMake 配置（pico-sdk v2.1.x / CMake 3.25+）
cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2040
# 构建（pico-sdk v2.1.x）
cmake --build build -j
```

## 使用与核验建议

本表用于 ESP32 classic 的「从 ESP32 classic 迁到 RP2040：GPIO 与引脚映射」核对：先确认供电/共地与 ESP32-WROOM-32E 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：**低功耗与唤醒**：源（ESP32 classic）ESP32 classic：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V，按 SDK 低功耗模式配置；目标（RP2040）RP2040：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V，按 SDK 低功耗模式配置；迁移。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 classic 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 ESP32 classic 迁到 RP2040）

- 从 ESP32 classic 迁到 RP2040 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 ESP32 classic 迁到 RP2040 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 ESP32 classic 迁到 RP2040 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 ESP32 classic 迁到 RP2040 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 ESP32 classic 迁到 RP2040 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- ESP32 Series Datasheet v4.2 (2024), Section 2 Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / SPI Flash
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-esp32-classic-porting-006](./r01-esp32-classic-porting-006.md)

---

**上一篇**：[ESP32 classic 引脚映射速查表：GPIO21（ESP32-PICO-D4](./r01-esp32-classic-pinout-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 移植/验证速查表：从 ESP32 classic 迁到 RP2040](./r01-esp32-classic-porting-002.md)
