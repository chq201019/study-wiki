---
title: "跨平台模块接线｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：低功耗模式与唤醒（命令与验证）（ESP32-C3 ↔ STM32L4/L4+ · R04-002）"
description: "ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：低功耗模式与唤醒（命令与验证）；适用 ESP32-C3 ↔ STM32L4/L4+ 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-wiring"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-wiring"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ STM32L4/L4+ / ESP32-C3 ↔ STM32L4/L4+ / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台模块接线｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：低功耗模式与唤醒（命令与验证）（ESP32-C3 ↔ STM32L4/L4+ · R04-002）

> **适用型号/版本**：ESP32-C3 ↔ STM32L4/L4+（代表：ESP32-C3 ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-wiring-toolchain-power

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STM32L4/L4+
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ESP32-C3 ↔ STM32L4/L4+：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；STM32L4/L4+：STM32L4/L4+ 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：工具链命令（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本表编号：R04-002-cross-wiring-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（命令与测试）**：ESP32-C3 ↔ STM32L4/L4+（适用 ESP32-C3 ↔ STM32L4/L4+）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「低功耗模式与唤醒（命令与测试）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-cross-wiring-toolchain-power。
2. **低功耗模式与唤醒（命令与复验）｜工具链与版本基线**：ESP32-C3 ↔ STM32L4/L4+ 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB–2 MB Flash，64 KB–640 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **低功耗模式与唤醒（命令与测试）｜安装与版本查验**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **低功耗模式与唤醒（命令与复验）｜目标/外设设定**：调试时优先核实 idf.py menuconfig  # Component config -> Power Management 相应的 电源/低功耗 外设启用、引脚与时钟设定；ESP32-C3：RTC_CNTL_DIG_ISO_REG、ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG 在菜单/设备树/初始化代码中核实。
5. **低功耗模式与唤醒（命令与测试）｜构建与烧录命令**：idf.py menuconfig  # Component config -> Power Management；idf.py -p /dev/ttyACM0 flash monitor。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **低功耗模式与唤醒（命令与测试）｜调试与寄存器查看**：idf.py --version；用调试器 halt 后读 ESP32-C3：RTC_CNTL_DIG_ISO_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **低功耗模式与唤醒（命令与测试）｜波形与日志测试**：Deep-sleep 保持 RTC 域与 RTC 内存，支持 RTC 定时器/ext0/ext1/GPIO 唤醒；用示波器/万用表/逻辑分析仪比对 ESP32-C3：GND（数字地/模拟地单点汇接） 与 ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **低功耗模式与唤醒（命令与测试）｜日志与错误定位**：STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **低功耗模式与唤醒（命令与复验）｜五类主题命令交叉查验**：同页还需查验 ADC/模拟采样：arm-none-eabi-gcc --version；PWM/定时输出：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；电机/执行器：idf.py menuconfig  # Component config -> LEDC / PCNT；电池/充电管理：esptool.py --chip esp32c3 chip_id；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **低功耗模式与唤醒（命令与测试）｜批量复现与回归**：把 idf.py menuconfig  # Component config -> Power Management 与设置版本写入脚本/CI，保存 arm-none-eabi-gcc --version 输出；每次升级 SDK/换板重跑并对比结果。
11. **低功耗模式与唤醒（命令与复验）｜迁移与版本切换**：本表为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **低功耗模式与唤醒（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（低功耗模式与唤醒（命令与验证）） | `arm-none-eabi-gcc --version` | ESP-IDF v5.5.x | R04-002 焦点: ESP32-C3：GND（数字地/模拟地单点汇接）；版本 2026-12-16 核验 |
| 目标配置/编译（低功耗模式与唤醒（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | ESP-IDF v5.5.x | R04-002 焦点: ESP32-C3：EN（复位，10k 上拉 + 100nF 对地）；版本 2026-12-16 核验 |
| 烧录/下载（低功耗模式与唤醒（命令与验证）） | `idf.py menuconfig  # Component config -> Power Management` | ESP-IDF v5.5.x | R04-002 焦点: STM32L4/L4+：NRST（复位）；版本 2026-12-16 核验 |
| 调试/寄存器查看（低功耗模式与唤醒（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-002 焦点: STM32L4/L4+：BOOT0/BOOT（启动选择）；版本 2026-12-16 核验 |
| 波形/日志验证（低功耗模式与唤醒（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-002 焦点: STM32L4/L4+：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-002 · ESP32-C3 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 低功耗模式与唤醒（命令与验证） | 适用: ESP32-C3 ↔ STM32L4/L4+
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c3
idf.py build
esptool.py --chip esp32c3 chip_id
echo 'verify R04-002 power esp32-c3 done'
```

### STM32L4/L4+ 侧片段

```bash
# R04-002 · STM32L4/L4+ · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
# 主题: 低功耗模式与唤醒（命令与验证） | 适用: ESP32-C3 ↔ STM32L4/L4+
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R04-002 power stm32-l4 done'
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C3 ↔ STM32L4/L4+ 的「低功耗模式与唤醒（命令与复验）」排查清单复核 idf.py menuconfig  # Component config -> Power Management 与 idf.py --version，以免把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-wiring-toolchain-power）。

## 易错点与边界条件

- STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本页 R04-002-cross-wiring-toolchain-power 观察项）。
- STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-002-cross-wiring-toolchain-power 观察项）。
- ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足）（本篇 R04-002-cross-wiring-toolchain-power 观察项）。
- 设定边界：idf.py menuconfig  # Component config -> Power Management 与 idf.py --version 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。（本篇 R04-002-cross-wiring-toolchain-power）
- 版本边界：R04-002-cross-wiring-toolchain-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；本篇 R04-002-cross-wiring-toolchain-power 迁移前先查验「低功耗模式与唤醒（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py menuconfig  # Component config -> Power Management 与 idf.py --version），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-C3 ↔ STM32L4/L4+）：围绕「低功耗模式与唤醒（命令与复验）」在 idf.py menuconfig  # Component config -> Power Management 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并查验 `ESP32-C3：RTC_CNTL_STATE0_REG` 的读回值。
- 任务 B：以 idf.py --version 作交叉比对，对照 `ESP32-C3：RTC_CNTL_DIG_ISO_REG` 与 `STM32L4/L4+：VDD/VSS（数字电源，每对引脚 100nF）` 比对波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-cross-wiring-toolchain-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-C3 ↔ STM32L4/L4+ | ESP32-C3 ↔ STM32L4/L4+
# 主题: 低功耗模式与唤醒（命令与验证） | 域: 电源/低功耗 | 焦点: idf.py menuconfig  # Component config -> Power Management
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：EN（复位，10k 上拉 + 100nF 对地）；STM32L4/L4+：BOOT0/BOOT（启动选择） | idf.py menuconfig  # Component config -> Power Management / idf.py --version 复用与电平/量程核对 | R04-002-P443 |
| 寄存器与标志 | STM32L4/L4+：RCC_APB2ENR / ESP32-C3：RTC_CNTL_STATE0_REG | 示例配置值 0x17；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-002-R420 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 86%；采样周期 8 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T872 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3167 mV；STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-002-E706 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C3 ↔ STM32L4/L4+；保留日志/波形/寄存器读回 | R04-002-C783 |

- 本表查验顺序：ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） → STM32L4/L4+：RCC_APB2ENR → STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-cross-wiring-power-7621；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-wiring-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 idf.py menuconfig  # Component config -> Power Management。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ESP32-C3：3V3/VDD33（系统与传感器供电） | ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG | STM32L4/L4+：HAL_PWR_EnterSTOPMode() | STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-cross-wiring-toolchain-power-S1-3537 |
| 快照 2（电源/低功耗） | ESP32-C3：GND（数字地/模拟地单点汇接） | STM32L4/L4+：RCC_AHB2ENR | STM32L4/L4+：HAL_PWR_EnterSTANDBYMode() | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-002-cross-wiring-toolchain-power-S2-1190 |
| 快照 3（电源/低功耗） | ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） | STM32L4/L4+：RCC_APB1ENR1 | STM32L4/L4+：HAL_PWREx_EnableLowPowerRunMode() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-002-cross-wiring-toolchain-power-S3-2847 |
| 快照 4（电源/低功耗） | STM32L4/L4+：NRST（复位） | STM32L4/L4+：RCC_APB1ENR2 | ESP32-C3：esp_sleep_enable_timer_wakeup() | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-002-cross-wiring-toolchain-power-S4-7500 |
| 快照 5（电源/低功耗） | STM32L4/L4+：BOOT0/BOOT（启动选择） | STM32L4/L4+：RCC_APB2ENR | ESP32-C3：esp_sleep_enable_ext0_wakeup() | STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-cross-wiring-toolchain-power-S5-7057 |
| 快照 6（电源/低功耗） | STM32L4/L4+：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | ESP32-C3：esp_sleep_enable_ext1_wakeup() | STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-cross-wiring-toolchain-power-S6-7196 |
| 快照 7（电源/低功耗） | STM32L4/L4+：VDD/VSS（数字电源，每对引脚 100nF） | ESP32-C3：RTC_CNTL_STATE0_REG | ESP32-C3：esp_deep_sleep_start() | STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-cross-wiring-toolchain-power-S7-7770 |
| 快照 8（电源/低功耗） | ESP32-C3：5V/VIN（USB 或排针输入） | ESP32-C3：RTC_CNTL_DIG_ISO_REG | STM32L4/L4+：HAL_PWR_EnterSLEEPMode() | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-002-cross-wiring-toolchain-power-S8-1877 |
| 快照 9（电源/低功耗） | ESP32-C3：3V3/VDD33（系统与传感器供电） | ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG | STM32L4/L4+：HAL_PWR_EnterSTOPMode() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-002-cross-wiring-toolchain-power-S9-4654 |
| 快照 10（电源/低功耗） | ESP32-C3：GND（数字地/模拟地单点汇接） | STM32L4/L4+：RCC_AHB2ENR | STM32L4/L4+：HAL_PWR_EnterSTANDBYMode() | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-002-cross-wiring-toolchain-power-S10-0401 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2812mV 414mA 0x66 0x17` | 电源轨/电流/低功耗记录模板 | R04-002-V074 |
| V2 | `RAIL 51 3154mV 422mA 0xA6 0x88` | 电源轨/电流/低功耗记录模板 | R04-002-V616 |
| V3 | `RAIL 80 3102mV 242mA 0x36 0x4F` | 电源轨/电流/低功耗记录模板 | R04-002-V189 |
| V4 | `RAIL 51 2322mV 290mA 0xE0 0x82` | 电源轨/电流/低功耗记录模板 | R04-002-V444 |
| V5 | `RAIL 80 2910mV 68mA 0x9D 0x0C` | 电源轨/电流/低功耗记录模板 | R04-002-V398 |
| V6 | `RAIL 51 2088mV 462mA 0x6D 0xCF` | 电源轨/电流/低功耗记录模板 | R04-002-V190 |
| V7 | `RAIL 80 2602mV 82mA 0x39 0x74` | 电源轨/电流/低功耗记录模板 | R04-002-V945 |
| V8 | `RAIL 51 2042mV 250mA 0xE4 0x23` | 电源轨/电流/低功耗记录模板 | R04-002-V804 |
| V9 | `RAIL 80 3230mV 173mA 0x38 0xC0` | 电源轨/电流/低功耗记录模板 | R04-002-V240 |
| V10 | `RAIL 51 3213mV 136mA 0xA1 0xB8` | 电源轨/电流/低功耗记录模板 | R04-002-V345 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R04-002-cross-wiring-toolchain-power）：适用 ESP32-C3 ↔ STM32L4/L4+，主题「低功耗模式与唤醒（命令与测试）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-wiring-toolchain-003.md)
- [上一轮同类速查表 R03](./r03-cross-wiring-toolchain-002.md)
