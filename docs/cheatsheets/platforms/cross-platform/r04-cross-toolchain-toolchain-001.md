---
title: "跨平台工具链命令｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：步进电机脉冲与方向（命令与验证）（ESP32-C3 ↔ STM32L4/L4+ · R04-001）"
description: "ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：步进电机脉冲与方向（命令与验证）；适用 ESP32-C3 ↔ STM32L4/L4+ 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-toolchain"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-toolchain"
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

# 跨平台工具链命令｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：步进电机脉冲与方向（命令与验证）（ESP32-C3 ↔ STM32L4/L4+ · R04-001）

> **适用型号/版本**：ESP32-C3 ↔ STM32L4/L4+（代表：ESP32-C3 ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-toolchain-toolchain-motor

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STM32L4/L4+
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：ESP32-C3 ↔ STM32L4/L4+：LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；编码器用 GPIO 中断/PCNT；STM32L4/L4+：STM32L4/L4+ 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：工具链命令（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-001-cross-toolchain-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜步进电机脉冲与方向（命令与复验）**：ESP32-C3 ↔ STM32L4/L4+（适用 ESP32-C3 ↔ STM32L4/L4+）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「步进电机脉冲与方向（命令与复验）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-cross-toolchain-toolchain-motor。
2. **步进电机脉冲与方向（命令与复验）｜工具链与版本基线**：ESP32-C3 ↔ STM32L4/L4+ 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB–2 MB Flash，64 KB–640 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **步进电机脉冲与方向（命令与复验）｜安装与版本查验**：STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器；arm-none-eabi-gcc --version。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **步进电机脉冲与方向（命令与测试）｜目标/外设设置**：设置前查验 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 相应的 电机/执行器 外设启用、引脚与时钟设置；ESP32-C3：LEDC_LSCH0_CONF0_REG、ESP32-C3：LEDC_LSCH0_DUTY_REG 在菜单/设备树/初始化代码中查明。
5. **步进电机脉冲与方向（命令与复验）｜构建与烧录命令**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；idf.py menuconfig  # Component config -> LEDC / PCNT。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **步进电机脉冲与方向（命令与测试）｜调试与寄存器查看**：idf.py -p /dev/ttyACM0 flash monitor；用调试器 halt 后读 ESP32-C3：LEDC_LSCH0_CONF0_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **步进电机脉冲与方向（命令与测试）｜波形与日志测试**：电机 VM 与 3.3V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；用示波器/万用表/逻辑分析仪查验 ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制） 与 ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **步进电机脉冲与方向（命令与复验）｜日志与错误定位**：STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **步进电机脉冲与方向（命令与复验）｜五类主题命令交叉比对**：同页还需比对 ADC/模拟采样：STM32CubeMX -q project.ioc  # ADC 通道与采样时间；PWM/定时输出：arm-none-eabi-gcc --version；电源/低功耗：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；电池/充电管理：idf.py -p /dev/ttyACM0 flash monitor；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **步进电机脉冲与方向（命令与测试）｜批量复现与回归**：把 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 与设置版本写入脚本/CI，保存 STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 输出；每次升级 SDK/换板重跑并对比结果。
11. **步进电机脉冲与方向（命令与测试）｜迁移与版本切换**：本表为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **步进电机脉冲与方向（命令与测试）｜来源与核验**：核验日期 2026-12-16；基于 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（步进电机脉冲与方向（命令与验证）） | `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` | ESP-IDF v5.5.x | R04-001 焦点: ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制）；版本 2026-12-16 核验 |
| 目标配置/编译（步进电机脉冲与方向（命令与验证）） | `arm-none-eabi-gcc --version` | ESP-IDF v5.5.x | R04-001 焦点: ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动）；版本 2026-12-16 核验 |
| 烧录/下载（步进电机脉冲与方向（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | ESP-IDF v5.5.x | R04-001 焦点: ESP32-C3：GPIO2/GPIO3（ADC1 电流采样备用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（步进电机脉冲与方向（命令与验证）） | `idf.py menuconfig  # Component config -> LEDC / PCNT` | ESP-IDF v5.5.x | R04-001 焦点: STM32L4/L4+：PA8–PA11（TIM1_CH1–4）；版本 2026-12-16 核验 |
| 波形/日志验证（步进电机脉冲与方向（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-001 焦点: STM32L4/L4+：PB13–PB15（TIM1_CH1N–3N）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-001 · ESP32-C3 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 步进电机脉冲与方向（命令与验证） | 适用: ESP32-C3 ↔ STM32L4/L4+
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c3
idf.py build
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
echo 'verify R04-001 motor esp32-c3 done'
```

### STM32L4/L4+ 侧片段

```bash
# R04-001 · STM32L4/L4+ · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
# 主题: 步进电机脉冲与方向（命令与验证） | 适用: ESP32-C3 ↔ STM32L4/L4+
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-001 motor stm32-l4 done'
```

## 使用与核验建议

处理 ESP32-C3 ↔ STM32L4/L4+（ESP32-C3 ↔ STM32L4/L4+）的「步进电机脉冲与方向（命令与测试）」时，把 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 作为入口、idf.py -p /dev/ttyACM0 flash monitor 作为交叉比对项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-toolchain-toolchain-motor）。

## 易错点与边界条件

- STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-001-cross-toolchain-toolchain-motor 观察项）。
- STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-001-cross-toolchain-toolchain-motor 观察项）。
- STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-001-cross-toolchain-toolchain-motor 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。（本页 R04-001-cross-toolchain-toolchain-motor）
- 版本边界：R04-001-cross-toolchain-toolchain-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；本篇 R04-001-cross-toolchain-toolchain-motor 迁移前先查验「步进电机脉冲与方向（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 与 idf.py -p /dev/ttyACM0 flash monitor），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-C3 ↔ STM32L4/L4+）：围绕「步进电机脉冲与方向（命令与复验）」在 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 上搭建最小复验，记录 `idf.py menuconfig  # Component config -> LEDC / PCNT` 的输出，并查验 `ESP32-C3：LEDC_LSTIMER0_CONF_REG` 的读回值。
- 任务 B：以 idf.py -p /dev/ttyACM0 flash monitor 作交叉查验，对照 `ESP32-C3：LEDC_LSCH0_CONF0_REG` 与 `STM32L4/L4+：PA0–PA3（TIM2/TIM5_CH1–4）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-cross-toolchain-toolchain-motor｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-C3 ↔ STM32L4/L4+ | ESP32-C3 ↔ STM32L4/L4+
# 主题: 步进电机脉冲与方向（命令与验证） | 域: 电机/执行器 | 焦点: cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
idf.py menuconfig  # Component config -> LEDC / PCNT
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动）；STM32L4/L4+：PA8–PA11（TIM1_CH1–4） | cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake / idf.py -p /dev/ttyACM0 flash monitor 复用与电平/量程核对 | R04-001-P455 |
| 寄存器与标志 | STM32L4/L4+：TIM1_CCER / ESP32-C3：LEDC_LSTIMER0_CONF_REG | 示例配置值 0x48；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-001-R969 |
| 时序/功率参数（示例） | PWM 示例 150 Hz；占空比 14%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T368 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3370 mV；STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-001-E872 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> LEDC / PCNT` | ESP32-C3 ↔ STM32L4/L4+；保留日志/波形/寄存器读回 | R04-001-C311 |

- 本篇复核顺序：ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动） → STM32L4/L4+：TIM1_CCER → STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） → `idf.py menuconfig  # Component config -> LEDC / PCNT`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-cross-toolchain-motor-8722；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-toolchain-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） | ESP32-C3：LEDC_LSCH0_DUTY_REG | STM32L4/L4+：HAL_TIM_PWM_Start() | STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-cross-toolchain-toolchain-motor-S1-6050 |
| 快照 2（电机/执行器） | ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制） | ESP32-C3：GPIO_PINn_REG（中断/上下拉） | STM32L4/L4+：HAL_TIMEx_PWMN_Start() | STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-cross-toolchain-toolchain-motor-S2-0467 |
| 快照 3（电机/执行器） | ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动） | STM32L4/L4+：TIM1_CR1 | STM32L4/L4+：HAL_TIMEx_ConfigBreakDeadTime() | ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） | R04-001-cross-toolchain-toolchain-motor-S3-2054 |
| 快照 4（电机/执行器） | ESP32-C3：GPIO2/GPIO3（ADC1 电流采样备用） | STM32L4/L4+：TIM1_CCMR1 | STM32L4/L4+：HAL_TIM_Encoder_Start() | ESP32-C3：H 桥发烫（无死区/续流或电机超流） | R04-001-cross-toolchain-toolchain-motor-S4-4590 |
| 快照 5（电机/执行器） | STM32L4/L4+：PA8–PA11（TIM1_CH1–4） | STM32L4/L4+：TIM1_CCER | ESP32-C3：ledc_timer_config() | ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-001-cross-toolchain-toolchain-motor-S5-5898 |
| 快照 6（电机/执行器） | STM32L4/L4+：PB13–PB15（TIM1_CH1N–3N） | STM32L4/L4+：TIM1_CCR1 | ESP32-C3：ledc_channel_config() | STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-cross-toolchain-toolchain-motor-S6-7818 |
| 快照 7（电机/执行器） | STM32L4/L4+：PA0–PA3（TIM2/TIM5_CH1–4） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-cross-toolchain-toolchain-motor-S7-0129 |
| 快照 8（电机/执行器） | STM32L4/L4+：PA6/PA7（TIM3_CH1/2） | ESP32-C3：LEDC_LSCH0_CONF0_REG | ESP32-C3：ledc_update_duty() | STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-cross-toolchain-toolchain-motor-S8-3295 |
| 快照 9（电机/执行器） | ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） | ESP32-C3：LEDC_LSCH0_DUTY_REG | STM32L4/L4+：HAL_TIM_PWM_Start() | ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） | R04-001-cross-toolchain-toolchain-motor-S9-1568 |
| 快照 10（电机/执行器） | ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制） | ESP32-C3：GPIO_PINn_REG（中断/上下拉） | STM32L4/L4+：HAL_TIMEx_PWMN_Start() | ESP32-C3：H 桥发烫（无死区/续流或电机超流） | R04-001-cross-toolchain-toolchain-motor-S10-0659 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 11126Hz DUTY 44% I 1591mA 0xA7` | 电机 PWM/占空比/电流记录模板 | R04-001-V278 |
| V2 | `PWM 4469Hz DUTY 66% I 2985mA 0x44` | 电机 PWM/占空比/电流记录模板 | R04-001-V705 |
| V3 | `PWM 17991Hz DUTY 60% I 1509mA 0xDD` | 电机 PWM/占空比/电流记录模板 | R04-001-V127 |
| V4 | `PWM 11385Hz DUTY 74% I 518mA 0xFA` | 电机 PWM/占空比/电流记录模板 | R04-001-V928 |
| V5 | `PWM 14909Hz DUTY 43% I 849mA 0x14` | 电机 PWM/占空比/电流记录模板 | R04-001-V951 |
| V6 | `PWM 15718Hz DUTY 84% I 159mA 0xC2` | 电机 PWM/占空比/电流记录模板 | R04-001-V890 |
| V7 | `PWM 12849Hz DUTY 54% I 2571mA 0xA8` | 电机 PWM/占空比/电流记录模板 | R04-001-V155 |
| V8 | `PWM 15159Hz DUTY 46% I 1801mA 0xFD` | 电机 PWM/占空比/电流记录模板 | R04-001-V440 |
| V9 | `PWM 6271Hz DUTY 26% I 2917mA 0x0B` | 电机 PWM/占空比/电流记录模板 | R04-001-V860 |
| V10 | `PWM 3401Hz DUTY 22% I 812mA 0x32` | 电机 PWM/占空比/电流记录模板 | R04-001-V596 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R04-001-cross-toolchain-toolchain-motor）：适用 ESP32-C3 ↔ STM32L4/L4+，主题「步进电机脉冲与方向（命令与测试）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-toolchain-toolchain-002.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-toolchain-001.md)
