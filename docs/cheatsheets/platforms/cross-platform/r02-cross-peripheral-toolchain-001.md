---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32G4 工具链命令速查表：CMake/Kconfig 配置（ESP32-C3 ↔ STM32G4）"
description: "ESP32-C3 ↔ STM32G4 工具链命令速查表：CMake/Kconfig 配置；适用 ESP32-C3 ↔ STM32G4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-peripheral"
  - "topic/pwm"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-peripheral"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ STM32G4 / ESP32-C3 ↔ STM32G4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32G4 工具链命令速查表：CMake/Kconfig 配置（ESP32-C3 ↔ STM32G4）

> **适用型号/版本**：ESP32-C3 ↔ STM32G4（代表：ESP32-C3 ↔ STM32G4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STM32G4
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 表型/平台组：工具链命令（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线（CMake/Kconfig 设置）**：ESP32-C3 ↔ STM32G4 运用 ESP-IDF v5.5.x；RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 32–512 KB Flash，32–128 KB SRAM（含 CCM）。本表聚焦「CMake/Kconfig 设置」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **CMake/Kconfig 设定｜安装与版本查验**：STM32CubeMX -q project.ioc；idf.py --version。先核实编译器/SDK/调试器版本与目标芯片匹配，再查验 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **CMake/Kconfig 设置 / 目标芯片/板级选择**：idf.py set-target esp32c3；运用本篇文档版本比对目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设定命令 · CMake/Kconfig 设定**：idf.py build；idf.py -p /dev/ttyACM0 flash monitor。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，以免把调试设定带入发布版本。
5. **烧录与下载命令（CMake/Kconfig 设定）**：esptool.py --chip esp32c3 chip_id；esptool.py --chip esp32c3 read_mac。烧录前校验供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志校验。
6. **CMake/Kconfig 设定｜调试器与 GDB/寄存器查看**：openocd -f board/esp32c3-builtin.cfg；须查看 riscv32-esp-elf-gdb build/app.elf 或 arm-none-eabi-gcc --version 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **CMake/Kconfig 设定 / GPIO/定时器观测命令**：idf.py build；结合调试命令测试 riscv32-esp-elf-gdb build/app.elf 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **日志、串口与错误定位 · CMake/Kconfig 设置**：idf.py set-target esp32c3；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志比对芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读（CMake/Kconfig 设定）**：设定前查验 esptool.py --chip esp32c3 chip_id 的校验/回读选项；IWDG 复位（喂狗超时） 高发于烧录链路或目标设定故障；须改熔丝/选项字节/BOOT 设定时先备份原值并校验恢复方法。
10. **CMake/Kconfig 设置｜低功耗与功耗测量命令**：ESP32-C3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、GPIO 唤醒；Deep-sleep 下 RTC 内存保持；C3 低功耗电流与 GPIO 保持设置需按 TRM 设置；STM32G4：Sleep / Stop / Standby；Stop 模式保持 SRAM 与寄存器，EXTI/RTC/LPTIM1 唤醒；G4 含多个 Stop 设置位（PWR_CR1 的 LPMS/FPDS/DBP 等），进入前先关闭 ADC/OPAMP 以降低电流；测量前断开调试器与指示灯，校验所有未用引脚/时钟已处理；使用 idf.py set-target esp32c3 或外接电流表测试各模式电流与唤醒周期。
11. **CMake/Kconfig 设定 / 迁移与复现构建**：本篇为跨平台对照，涉及 ESP32-C3 与 STM32G4 两侧；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验 · CMake/Kconfig 设置**：核验日期 2026-12-16；基于 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境核对（CMake/Kconfig 设置） | `STM32CubeMX -q project.ioc` | ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x | 焦点: riscv32-esp-elf-gdb build/app.elf；接线按板级原理图 |
| 构建/编译（CMake/Kconfig 设置） | `idf.py --version` | ESP-IDF v5.5.x（按本表版本） | 焦点: riscv32-esp-elf-gdb build/app.elf；接线按板级原理图 |
| 烧录/下载（CMake/Kconfig 设置） | `idf.py set-target esp32c3` | ESP-IDF v5.5.x（按本篇版本） | 焦点: riscv32-esp-elf-gdb build/app.elf；接线按板级原理图 |
| 调试/寄存器查看（CMake/Kconfig 设定） | `idf.py build` | ESP-IDF v5.5.x（按本表版本） | 焦点: riscv32-esp-elf-gdb build/app.elf；接线按板级原理图 |
| 日志/产物核验（CMake/Kconfig 设置） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x（按本表版本） | 焦点: riscv32-esp-elf-gdb build/app.elf；接线按板级原理图 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# ESP32-C3 · 工具链命令 · CMake/Kconfig 配置（）
# 适用: ESP32-C3 ↔ STM32G4 | SDK: ESP-IDF v5.5.x / arduino-esp32 3.3.x | 核验: 2026-12-16
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
```

### STM32G4 侧片段

```bash
# STM32G4 · 工具链命令 · CMake/Kconfig 配置（）
# 适用: ESP32-C3 ↔ STM32G4 | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x | 核验: 2026-12-16
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
```

## 使用与核验建议

处理 ESP32-C3 ↔ STM32G4（ESP32-C3 ↔ STM32G4）的「CMake/Kconfig 设置」时，把 riscv32-esp-elf-gdb build/app.elf 作为入口、arm-none-eabi-gcc --version 作为交叉查验项，按对照表与代码片段做最小测试。本篇为跨平台对照，涉及 ESP32-C3 与 STM32G4 两侧；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（喂狗超时）。
- ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）。
- E (xxx) gpio: gpio_set_level: GPIO output not enabled。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 riscv32-esp-elf-gdb build/app.elf 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 STM32G4 两侧；迁移前先查验本表「CMake/Kconfig 设定」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C3 ↔ STM32G4）：围绕「CMake/Kconfig 设定」在 riscv32-esp-elf-gdb build/app.elf 上搭建最小复验，记录 `idf.py size` 的输出，并比对 `ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX` 的读回值。
- 任务 B：以 arm-none-eabi-gcc --version 作交叉查验，对照 `TIMG_T1CONFIG_REG` 与 `GPIO_INTR_HIGH_LEVEL` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Brownout detector was triggered（3.3V 电源跌落）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C3 ↔ STM32G4｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C3 ↔ STM32G4 | ESP32-C3 ↔ STM32G4
# 主题: CMake/Kconfig 配置 | 焦点: riscv32-esp-elf-gdb build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明：口径：适用 ESP32-C3 ↔ STM32G4，主题「CMake/Kconfig 设置」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-peripheral-toolchain-002.md)

---

**上一篇**：[跨平台外设/寄存器对照｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证](./r02-cross-peripheral-porting-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：Open](./r02-cross-peripheral-toolchain-002.md)
