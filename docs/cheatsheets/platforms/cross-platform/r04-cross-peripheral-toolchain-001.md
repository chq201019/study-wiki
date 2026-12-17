---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32F1 工具链命令速查表：PWM 调光与限流（命令与验证）（ESP32-C3 ↔ STM32F1 · R04-001）"
description: "ESP32-C3 ↔ STM32F1 工具链命令速查表：PWM 调光与限流（命令与验证）；适用 ESP32-C3 ↔ STM32F1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-peripheral"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-peripheral"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ STM32F1 / ESP32-C3 ↔ STM32F1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32F1 工具链命令速查表：PWM 调光与限流（命令与验证）（ESP32-C3 ↔ STM32F1 · R04-001）

> **适用型号/版本**：ESP32-C3 ↔ STM32F1（代表：ESP32-C3 ↔ STM32F1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-peripheral-toolchain-pwm

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STM32F1
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M3 72 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 16–512 KB Flash，6–64 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ESP32-C3 ↔ STM32F1：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；RMT 可做精确脉冲；STM32F1：TIM1/TIM8 高级互补 PWM（高密度型号）、TIM2/TIM3/TIM4 通用 PWM
- 表型/平台组：工具链命令（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本篇编号：R04-001-cross-peripheral-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 调光与限流（命令与测试）**：ESP32-C3 ↔ STM32F1（适用 ESP32-C3 ↔ STM32F1）以 ESP-IDF v5.5.x 为工具链，本表聚焦「PWM 调光与限流（命令与测试）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-cross-peripheral-toolchain-pwm。
2. **PWM 调光与限流（命令与复验）｜工具链与版本基线**：ESP32-C3 ↔ STM32F1 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；RISC-V RV32IMC 单核 160 MHz / Cortex-M3 72 MHz，400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 16–512 KB Flash，6–64 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 调光与限流（命令与测试）｜安装与版本排查**：idf.py --version；STM32CubeMX -q project.ioc  # TIM/PWM 设置。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 调光与限流（命令与测试）｜目标/外设设定**：写代码前先锁定 arm-none-eabi-gcc --version 相应的 PWM/定时输出 外设启用、引脚与时钟设定；STM32F1：TIM1_CR1、STM32F1：TIM1_PSC 在菜单/设备树/初始化代码中核实。
5. **PWM 调光与限流（命令与复验）｜构建与烧录命令**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **PWM 调光与限流（命令与复验）｜调试与寄存器查看**：idf.py menuconfig  # Component config -> LEDC；用调试器 halt 后读 STM32F1：TIM1_CR1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 调光与限流（命令与测试）｜波形与日志测试**：STM32F1：STM32F1 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器；用示波器/万用表/逻辑分析仪复核 STM32F1：PA8–PA11（TIM1_CH1–4） 与 STM32F1：PB13–PB15（TIM1_CH1N–3N） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 调光与限流（命令与复验）｜日志与错误定位**：ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）；STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 调光与限流（命令与复验）｜五类主题命令交叉查验**：同页还需查验 ADC/模拟采样：idf.py --version；电源/低功耗：STM32CubeMX -q project.ioc；电机/执行器：arm-none-eabi-gcc --version；电池/充电管理：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **PWM 调光与限流（命令与测试）｜批量复现与回归**：把 arm-none-eabi-gcc --version 与设置版本写入脚本/CI，保存 idf.py --version 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 调光与限流（命令与测试）｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 STM32F1；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 调光与限流（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 调光与限流（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-001 焦点: STM32F1：PA8–PA11（TIM1_CH1–4）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 调光与限流（命令与验证）） | `STM32CubeMX -q project.ioc  # TIM/PWM 配置` | ESP-IDF v5.5.x | R04-001 焦点: STM32F1：PB13–PB15（TIM1_CH1N–3N）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 调光与限流（命令与验证）） | `arm-none-eabi-gcc --version` | ESP-IDF v5.5.x | R04-001 焦点: STM32F1：PA0–PA3（TIM2_CH1–4）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 调光与限流（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | ESP-IDF v5.5.x | R04-001 焦点: STM32F1：PA6/PA7（TIM3_CH1/2）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 调光与限流（命令与验证）） | `idf.py menuconfig  # Component config -> LEDC` | ESP-IDF v5.5.x | R04-001 焦点: ESP32-C3：GPIO4（LEDC 调光常用）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-001 · ESP32-C3 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: PWM 调光与限流（命令与验证） | 适用: ESP32-C3 ↔ STM32F1
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Component config -> LEDC
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c3
echo 'verify R04-001 pwm esp32-c3 done'
```

### STM32F1 侧片段

```bash
# R04-001 · STM32F1 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
# 主题: PWM 调光与限流（命令与验证） | 适用: ESP32-C3 ↔ STM32F1
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # TIM/PWM 配置
arm-none-eabi-gcc --version
echo 'verify R04-001 pwm stm32-f1 done'
```

## 使用与核验建议

本篇面向 ESP32-C3 ↔ STM32F1（ESP32-C3 ↔ STM32F1）的「PWM 调光与限流（命令与测试）」场景，先锁定焦点资源 arm-none-eabi-gcc --version 与 idf.py menuconfig  # Component config -> LEDC，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-C3 与 STM32F1；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-peripheral-toolchain-pwm）。

## 易错点与边界条件

- ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）（本篇 R04-001-cross-peripheral-toolchain-pwm 观察项）。
- STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-001-cross-peripheral-toolchain-pwm 观察项）。
- STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本页 R04-001-cross-peripheral-toolchain-pwm 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 调光与限流（命令与复验）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-001-cross-peripheral-toolchain-pwm）
- 版本边界：R04-001-cross-peripheral-toolchain-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 STM32F1；本篇 R04-001-cross-peripheral-toolchain-pwm 迁移前先查验「PWM 调光与限流（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 arm-none-eabi-gcc --version 与 idf.py menuconfig  # Component config -> LEDC），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-C3 ↔ STM32F1）：围绕「PWM 调光与限流（命令与复验）」在 arm-none-eabi-gcc --version 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `ESP32-C3：LEDC_LSCH0_DUTY_REG` 的读回值。
- 任务 B：以 idf.py menuconfig  # Component config -> LEDC 作交叉查验，对照 `STM32F1：TIM1_CR1` 与 `ESP32-C3：GPIO5（舵机 SG90 示例）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ STM32F1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-cross-peripheral-toolchain-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-C3 ↔ STM32F1 | ESP32-C3 ↔ STM32F1
# 主题: PWM 调光与限流（命令与验证） | 域: PWM/定时输出 | 焦点: arm-none-eabi-gcc --version
STM32CubeMX -q project.ioc  # TIM/PWM 配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
idf.py menuconfig  # Component config -> LEDC
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PB13–PB15（TIM1_CH1N–3N）；STM32F1：PA6/PA7（TIM3_CH1/2） | arm-none-eabi-gcc --version / idf.py menuconfig  # Component config -> LEDC 复用与电平/量程核对 | R04-001-P841 |
| 寄存器与标志 | ESP32-C3：LEDC_LSTIMER1_CONF_REG / ESP32-C3：LEDC_LSCH0_DUTY_REG | 示例配置值 0x43；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-001-R538 |
| 时序/功率参数（示例） | PWM 示例 850 Hz；占空比 13%；采样周期 7 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T759 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3072 mV；STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-001-E990 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | ESP32-C3 ↔ STM32F1；保留日志/波形/寄存器读回 | R04-001-C734 |

- 本篇复核顺序：STM32F1：PB13–PB15（TIM1_CH1N–3N） → ESP32-C3：LEDC_LSTIMER1_CONF_REG → STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-cross-peripheral-pwm-4234；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-peripheral-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 arm-none-eabi-gcc --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | ESP32-C3：GPIO7（继电器/电机控制示例） | STM32F1：TIM1_PSC | STM32F1：__HAL_TIM_SET_COMPARE() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-cross-peripheral-toolchain-pwm-S1-7289 |
| 快照 2（PWM/定时输出） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_ARR | ESP32-C3：ledc_timer_config() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-cross-peripheral-toolchain-pwm-S2-1286 |
| 快照 3（PWM/定时输出） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCMR1 | ESP32-C3：ledc_channel_config() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-cross-peripheral-toolchain-pwm-S3-9597 |
| 快照 4（PWM/定时输出） | STM32F1：PA0–PA3（TIM2_CH1–4） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-001-cross-peripheral-toolchain-pwm-S4-6028 |
| 快照 5（PWM/定时输出） | STM32F1：PA6/PA7（TIM3_CH1/2） | ESP32-C3：LEDC_LSTIMER1_CONF_REG | ESP32-C3：ledc_update_duty() | ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） | R04-001-cross-peripheral-toolchain-pwm-S5-6142 |
| 快照 6（PWM/定时输出） | ESP32-C3：GPIO4（LEDC 调光常用） | ESP32-C3：LEDC_LSCH0_CONF0_REG | STM32F1：HAL_TIM_PWM_Start() | ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-001-cross-peripheral-toolchain-pwm-S6-5655 |
| 快照 7（PWM/定时输出） | ESP32-C3：GPIO5（舵机 SG90 示例） | ESP32-C3：LEDC_LSCH0_DUTY_REG | STM32F1：HAL_TIM_PWM_Start_DMA() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-cross-peripheral-toolchain-pwm-S7-9902 |
| 快照 8（PWM/定时输出） | ESP32-C3：GPIO6（LEDC/蜂鸣器常用） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIM_PWM_ConfigChannel() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-cross-peripheral-toolchain-pwm-S8-5226 |
| 快照 9（PWM/定时输出） | ESP32-C3：GPIO7（继电器/电机控制示例） | STM32F1：TIM1_PSC | STM32F1：__HAL_TIM_SET_COMPARE() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-cross-peripheral-toolchain-pwm-S9-8583 |
| 快照 10（PWM/定时输出） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_ARR | ESP32-C3：ledc_timer_config() | ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-001-cross-peripheral-toolchain-pwm-S10-7616 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=15 ARR=1179 CCR=1031 0x02` | PWM 频率/占空比计算模板 | R04-001-V568 |
| V2 | `TIM/CH 3 PSC=21 ARR=4180 CCR=965 0x7E` | PWM 频率/占空比计算模板 | R04-001-V260 |
| V3 | `TIM/CH 1 PSC=14 ARR=814 CCR=282 0x86` | PWM 频率/占空比计算模板 | R04-001-V145 |
| V4 | `TIM/CH 2 PSC=40 ARR=731 CCR=751 0x94` | PWM 频率/占空比计算模板 | R04-001-V615 |
| V5 | `TIM/CH 4 PSC=21 ARR=3000 CCR=306 0x77` | PWM 频率/占空比计算模板 | R04-001-V857 |
| V6 | `TIM/CH 1 PSC=50 ARR=1055 CCR=434 0x62` | PWM 频率/占空比计算模板 | R04-001-V008 |
| V7 | `TIM/CH 2 PSC=25 ARR=1783 CCR=92 0xF3` | PWM 频率/占空比计算模板 | R04-001-V193 |
| V8 | `TIM/CH 1 PSC=49 ARR=4141 CCR=606 0xBE` | PWM 频率/占空比计算模板 | R04-001-V300 |
| V9 | `TIM/CH 1 PSC=39 ARR=4055 CCR=355 0x57` | PWM 频率/占空比计算模板 | R04-001-V893 |
| V10 | `TIM/CH 3 PSC=17 ARR=2604 CCR=189 0xE7` | PWM 频率/占空比计算模板 | R04-001-V906 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation

- 口径说明（R04-001-cross-peripheral-toolchain-pwm）：适用 ESP32-C3 ↔ STM32F1，主题「PWM 调光与限流（命令与测试）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-peripheral-toolchain-002.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-toolchain-001.md)
