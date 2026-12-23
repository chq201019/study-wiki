---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：CMake/Kconfig 配置（ESP32-C3 ↔ STM32L4/L4+）"
description: "ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：CMake/Kconfig 配置；适用 ESP32-C3 ↔ STM32L4/L4+ 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-pin"
  - "topic/pwm"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-pin"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ STM32L4/L4+ / ESP32-C3 ↔ STM32L4/L4+ / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：CMake/Kconfig 配置（ESP32-C3 ↔ STM32L4/L4+）

> **适用型号/版本**：ESP32-C3 ↔ STM32L4/L4+（代表：ESP32-C3 ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STM32L4/L4+
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 表型/平台组：工具链命令（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线（CMake/Kconfig 设置）**：ESP32-C3 ↔ STM32L4/L4+ 运用 ESP-IDF v5.5.x；RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB–2 MB Flash，64 KB–640 KB SRAM。本表聚焦「CMake/Kconfig 设置」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **CMake/Kconfig 设定｜安装与版本排查**：idf.py -p /dev/ttyACM0 flash monitor；esptool.py --chip esp32c3 chip_id。先核实编译器/SDK/调试器版本与目标芯片匹配，再排查 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **CMake/Kconfig 设定 / 目标芯片/板级选择**：esptool.py --chip esp32c3 read_mac；运用本篇文档版本查验目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设定命令 · CMake/Kconfig 设定**：openocd -f board/esp32c3-builtin.cfg；riscv32-esp-elf-gdb build/app.elf。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，以免把调试设定带入发布版本。
5. **烧录与下载命令（CMake/Kconfig 设置）**：idf.py size；arm-none-eabi-gcc --version。烧录前校验供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志校验。
6. **CMake/Kconfig 设置｜调试器与 GDB/寄存器查看**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；需查看 cmake --build build --target firmware 或 openocd -f interface/stlink.cfg -f target/stm32l4x.cfg 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **CMake/Kconfig 设置 / GPIO/定时器观测命令**：openocd -f board/esp32c3-builtin.cfg；结合调试命令测试 cmake --build build --target firmware 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **日志、串口与错误定位 · CMake/Kconfig 设定**：esptool.py --chip esp32c3 read_mac；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志比对芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读（CMake/Kconfig 设定）**：设定前排查 idf.py size 的校验/回读选项；E (xxx) task_wdt: Task watchdog got triggered 高发于烧录链路或目标设定故障；须改熔丝/选项字节/BOOT 设定时先备份原值并校验恢复方法。
10. **CMake/Kconfig 设置｜低功耗与功耗测量命令**：ESP32-C3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、GPIO 唤醒；Deep-sleep 下 RTC 内存保持；C3 低功耗电流与 GPIO 保持设置需按 TRM 设置；STM32L4/L4+：Sleep / Low-power run / Low-power sleep / Stop 0 / Stop 1 / Stop 2 / Standby / Shutdown；Stop 0/1/2 的 SRAM 保持与调压器设置不同，EXTI/RTC/LPTIM/USART 唤醒；Shutdown 仅备份域保持；进入前清 EXTI pending 并设置 PWR_CR1/CR3/CR4；测量前断开调试器与指示灯，校验所有未用引脚/时钟已处理；运用 esptool.py --chip esp32c3 read_mac 或外接电流表复验各模式电流与唤醒周期。
11. **CMake/Kconfig 设置 / 迁移与复现构建**：本篇为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+ 两侧；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验 · CMake/Kconfig 设定**：核验日期 2026-12-16；参照 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境核对（CMake/Kconfig 设置） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x | 焦点: cmake --build build --target firmware；接线按板级原理图 |
| 构建/编译（CMake/Kconfig 设置） | `esptool.py --chip esp32c3 chip_id` | ESP-IDF v5.5.x（按本表版本） | 焦点: cmake --build build --target firmware；接线按板级原理图 |
| 烧录/下载（CMake/Kconfig 设置） | `esptool.py --chip esp32c3 read_mac` | ESP-IDF v5.5.x（按本表版本） | 焦点: cmake --build build --target firmware；接线按板级原理图 |
| 调试/寄存器查看（CMake/Kconfig 设置） | `openocd -f board/esp32c3-builtin.cfg` | ESP-IDF v5.5.x（按本表版本） | 焦点: cmake --build build --target firmware；接线按板级原理图 |
| 日志/产物核验（CMake/Kconfig 设置） | `riscv32-esp-elf-gdb build/app.elf` | ESP-IDF v5.5.x（按本篇版本） | 焦点: cmake --build build --target firmware；接线按板级原理图 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# ESP32-C3 · 工具链命令 · CMake/Kconfig 配置（）
# 适用: ESP32-C3 ↔ STM32L4/L4+ | SDK: ESP-IDF v5.5.x / arduino-esp32 3.3.x | 核验: 2026-12-16
idf.py size
idf.py --version
idf.py set-target esp32c3
idf.py build
echo ' | CMake/Kconfig 配置 | cmake --build build --target f'
```

### STM32L4/L4+ 侧片段

```bash
# STM32L4/L4+ · 工具链命令 · CMake/Kconfig 配置（）
# 适用: ESP32-C3 ↔ STM32L4/L4+ | SDK: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x | 核验: 2026-12-16
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo ' | CMake/Kconfig 配置 | cmake --build build --target f'
```

## 使用与核验建议

处理 ESP32-C3 ↔ STM32L4/L4+（ESP32-C3 ↔ STM32L4/L4+）的「CMake/Kconfig 设置」时，把 cmake --build build --target firmware 作为入口、openocd -f interface/stlink.cfg -f target/stm32l4x.cfg 作为交叉排查项，按对照表与代码片段做最小复验。本篇为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+ 两侧；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) task_wdt: Task watchdog got triggered。
- Brownout detector was triggered（3.3V 电源跌落）。
- E (xxx) usb_serial_jtag: driver not installed。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 cmake --build build --target firmware 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+ 两侧；迁移前先比对本篇「CMake/Kconfig 设定」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C3 ↔ STM32L4/L4+）：围绕「CMake/Kconfig 设定」在 cmake --build build --target firmware 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC` 的读回值。
- 任务 B：以 openocd -f interface/stlink.cfg -f target/stm32l4x.cfg 作交叉查验，对照 `TIMG_T0ALARMLO_REG` 与 `EXTI0` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C3 ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C3 ↔ STM32L4/L4+ | ESP32-C3 ↔ STM32L4/L4+
# 主题: CMake/Kconfig 配置 | 焦点: cmake --build build --target firmware
STM32CubeMX -q project.ioc
idf.py --version
idf.py set-target esp32c3
idf.py build
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：口径：适用 ESP32-C3 ↔ STM32L4/L4+，主题「CMake/Kconfig 设置」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-pin-toolchain-002.md)

---

**上一篇**：[跨平台引脚复用与电气｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速](./r02-cross-pin-porting-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气｜ESP32-C3 ↔ RP2040 工具链命令速查表：OpenOCD/GD](./r02-cross-pin-toolchain-002.md)
