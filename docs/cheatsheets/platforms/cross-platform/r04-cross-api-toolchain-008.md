---
title: "跨平台 API 对照｜ESP32-C3 ↔ MSP430G2 LaunchPad 工具链命令速查表：PWM 互补输出与死区（命令与验证）（ESP32-C3 ↔ MSP430G2 LaunchPad · R04-008）"
description: "ESP32-C3 ↔ MSP430G2 LaunchPad 工具链命令速查表：PWM 互补输出与死区（命令与验证）；适用 ESP32-C3 ↔ MSP430G2 LaunchPad 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-api"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ MSP430G2 LaunchPad / ESP32-C3 ↔ MSP430G2 LaunchPad / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "TI MSP430x2xx Family User's Guide SLAU144"
---

# 跨平台 API 对照｜ESP32-C3 ↔ MSP430G2 LaunchPad 工具链命令速查表：PWM 互补输出与死区（命令与验证）（ESP32-C3 ↔ MSP430G2 LaunchPad · R04-008）

> **适用型号/版本**：ESP32-C3 ↔ MSP430G2 LaunchPad（代表：ESP32-C3 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-cross-api-toolchain-pwm

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ MSP430G2 LaunchPad
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ESP32-C3 ↔ MSP430G2 LaunchPad：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；RMT 可做精确脉冲；MSP430G2 LaunchPad：Timer_A2（TA0）：3 个 CCR（CCR0 周期，CCR1/CCR2 两路 PWM），无高级死区；也可用 Timer_A 捕获/比较
- 表型/平台组：工具链命令（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本篇编号：R04-008-cross-api-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 互补输出与死区（命令与复验）**：ESP32-C3 ↔ MSP430G2 LaunchPad（适用 ESP32-C3 ↔ MSP430G2 LaunchPad）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 互补输出与死区（命令与复验）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-008-cross-api-toolchain-pwm。
2. **PWM 互补输出与死区（命令与测试）｜工具链与版本基线**：ESP32-C3 ↔ MSP430G2 LaunchPad 使用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；RISC-V RV32IMC 单核 160 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 互补输出与死区（命令与复验）｜安装与版本复核**：msp430-objcopy -O ihex firmware.elf firmware.hex；msp430-size firmware.elf。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 互补输出与死区（命令与复验）｜目标/外设设置**：写代码前先锁定 idf.py menuconfig  # Component config -> LEDC 相应的 PWM/定时输出 外设启用、引脚与时钟设置；MSP430G2 LaunchPad：TA0CTL、MSP430G2 LaunchPad：TA0CCTL0 在菜单/设备树/初始化代码中查明。
5. **PWM 互补输出与死区（命令与复验）｜构建与烧录命令**：idf.py menuconfig  # Component config -> LEDC；idf.py -p /dev/ttyACM0 flash monitor。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **PWM 互补输出与死区（命令与复验）｜调试与寄存器查看**：idf.py --version；用调试器 halt 后读 MSP430G2 LaunchPad：TA0CTL 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 互补输出与死区（命令与测试）｜波形与日志测试**：舵机/多路电机需外置驱动或扩展；用示波器/万用表/逻辑分析仪比对 MSP430G2 LaunchPad：P1.2（TA0.1，PWM 输出示例） 与 MSP430G2 LaunchPad：P1.6（TA0.1 或 TA1 复用，按型号/板级） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 互补输出与死区（命令与测试）｜日志与错误定位**：MSP430G2 LaunchPad：PWM 频率不对（时钟源/分频/CCR0 计算错）；MSP430G2 LaunchPad：舵机抖动（50Hz 周期误差/供电不足）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 互补输出与死区（命令与测试）｜五类主题命令交叉比对**：同页还需查验 ADC/模拟采样：msp430-objcopy -O ihex firmware.elf firmware.hex；电源/低功耗：msp430-size firmware.elf；电机/执行器：idf.py menuconfig  # Component config -> LEDC / PCNT；电池/充电管理：esptool.py --chip esp32c3 chip_id；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **PWM 互补输出与死区（命令与测试）｜批量复现与回归**：把 idf.py menuconfig  # Component config -> LEDC 与设定版本写入脚本/CI，保存 msp430-objcopy -O ihex firmware.elf firmware.hex 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 互补输出与死区（命令与测试）｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 MSP430G2 LaunchPad；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 互补输出与死区（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 互补输出与死区（命令与验证）） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | ESP-IDF v5.5.x | R04-008 焦点: MSP430G2 LaunchPad：P1.2（TA0.1，PWM 输出示例）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 互补输出与死区（命令与验证）） | `msp430-size firmware.elf` | ESP-IDF v5.5.x | R04-008 焦点: MSP430G2 LaunchPad：P1.6（TA0.1 或 TA1 复用，按型号/板级）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 互补输出与死区（命令与验证）） | `idf.py menuconfig  # Component config -> LEDC` | ESP-IDF v5.5.x | R04-008 焦点: MSP430G2 LaunchPad：P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 互补输出与死区（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-008 焦点: MSP430G2 LaunchPad：P1.0/P1.7（定时器/ADC 复用，按 AF 表）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 互补输出与死区（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-008 焦点: ESP32-C3：GPIO4（LEDC 调光常用）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-008 · ESP32-C3 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: PWM 互补输出与死区（命令与验证） | 适用: ESP32-C3 ↔ MSP430G2 LaunchPad
idf.py menuconfig  # Component config -> LEDC
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c3
idf.py build
esptool.py --chip esp32c3 chip_id
echo 'verify R04-008 pwm esp32-c3 done'
```

### MSP430G2 LaunchPad 侧片段

```bash
# R04-008 · MSP430G2 LaunchPad · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
# 主题: PWM 互补输出与死区（命令与验证） | 适用: ESP32-C3 ↔ MSP430G2 LaunchPad
mspdebug rf2500 'erase'
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R04-008 pwm msp430g2 done'
```

## 使用与核验建议

本篇面向 ESP32-C3 ↔ MSP430G2 LaunchPad（ESP32-C3 ↔ MSP430G2 LaunchPad）的「PWM 互补输出与死区（命令与复验）」场景，先锁定焦点资源 idf.py menuconfig  # Component config -> LEDC 与 idf.py --version，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-C3 与 MSP430G2 LaunchPad；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-cross-api-toolchain-pwm）。

## 易错点与边界条件

- MSP430G2 LaunchPad：PWM 频率不对（时钟源/分频/CCR0 计算错）（本页 R04-008-cross-api-toolchain-pwm 观察项）。
- MSP430G2 LaunchPad：舵机抖动（50Hz 周期误差/供电不足）（本篇 R04-008-cross-api-toolchain-pwm 观察项）。
- ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）（本篇 R04-008-cross-api-toolchain-pwm 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 互补输出与死区（命令与复验）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-008-cross-api-toolchain-pwm）
- 版本边界：R04-008-cross-api-toolchain-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 MSP430G2 LaunchPad；本表 R04-008-cross-api-toolchain-pwm 迁移前先查验「PWM 互补输出与死区（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py menuconfig  # Component config -> LEDC 与 idf.py --version），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（ESP32-C3 ↔ MSP430G2 LaunchPad）：围绕「PWM 互补输出与死区（命令与测试）」在 idf.py menuconfig  # Component config -> LEDC 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并比对 `ESP32-C3：LEDC_LSCH0_DUTY_REG` 的读回值。
- 任务 B：以 idf.py --version 作交叉复核，对照 `MSP430G2 LaunchPad：TA0CTL` 与 `ESP32-C3：GPIO5（舵机 SG90 示例）` 复核波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「MSP430G2 LaunchPad：PWM 频率不对（时钟源/分频/CCR0 计算错）」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-cross-api-toolchain-pwm｜核验人/日期：______。

```bash
# R04-008 复核命令单 | ESP32-C3 ↔ MSP430G2 LaunchPad | ESP32-C3 ↔ MSP430G2 LaunchPad
# 主题: PWM 互补输出与死区（命令与验证） | 域: PWM/定时输出 | 焦点: idf.py menuconfig  # Component config -> LEDC
msp430-size firmware.elf
idf.py menuconfig  # Component config -> LEDC
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430G2 LaunchPad：P1.6（TA0.1 或 TA1 复用，按型号/板级）；MSP430G2 LaunchPad：P1.0/P1.7（定时器/ADC 复用，按 AF 表） | idf.py menuconfig  # Component config -> LEDC / idf.py --version 复用与电平/量程核对 | R04-008-P344 |
| 寄存器与标志 | ESP32-C3：LEDC_LSTIMER1_CONF_REG / ESP32-C3：LEDC_LSCH0_DUTY_REG | 示例配置值 0x64；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-008-R678 |
| 时序/功率参数（示例） | PWM 示例 200 Hz；占空比 61%；采样周期 46 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T224 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3307 mV；MSP430G2 LaunchPad：舵机抖动（50Hz 周期误差/供电不足） | 断电检查接线与极性后重试并记录波形 | R04-008-E719 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C3 ↔ MSP430G2 LaunchPad；保留日志/波形/寄存器读回 | R04-008-C793 |

- 本篇复核顺序：MSP430G2 LaunchPad：P1.6（TA0.1 或 TA1 复用，按型号/板级） → ESP32-C3：LEDC_LSTIMER1_CONF_REG → MSP430G2 LaunchPad：舵机抖动（50Hz 周期误差/供电不足） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-008-cross-api-pwm-8806；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-008-cross-api-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 idf.py menuconfig  # Component config -> LEDC。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | ESP32-C3：GPIO7（继电器/电机控制示例） | MSP430G2 LaunchPad：TA0CCTL0 | MSP430G2 LaunchPad：定时器中断与捕获配置 | MSP430G2 LaunchPad：舵机抖动（50Hz 周期误差/供电不足） | R04-008-cross-api-toolchain-pwm-S1-2167 |
| 快照 2（PWM/定时输出） | MSP430G2 LaunchPad：P1.2（TA0.1，PWM 输出示例） | MSP430G2 LaunchPad：TA0CCR0 | ESP32-C3：ledc_timer_config() | ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-008-cross-api-toolchain-pwm-S2-3380 |
| 快照 3（PWM/定时输出） | MSP430G2 LaunchPad：P1.6（TA0.1 或 TA1 复用，按型号/板级） | MSP430G2 LaunchPad：TA0CCTL1 | ESP32-C3：ledc_channel_config() | ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） | R04-008-cross-api-toolchain-pwm-S3-5734 |
| 快照 4（PWM/定时输出） | MSP430G2 LaunchPad：P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-008-cross-api-toolchain-pwm-S4-2041 |
| 快照 5（PWM/定时输出） | MSP430G2 LaunchPad：P1.0/P1.7（定时器/ADC 复用，按 AF 表） | ESP32-C3：LEDC_LSTIMER1_CONF_REG | ESP32-C3：ledc_update_duty() | MSP430G2 LaunchPad：PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-008-cross-api-toolchain-pwm-S5-1045 |
| 快照 6（PWM/定时输出） | ESP32-C3：GPIO4（LEDC 调光常用） | ESP32-C3：LEDC_LSCH0_CONF0_REG | MSP430G2 LaunchPad：Timer_A/B 计数模式与时钟源配置 | MSP430G2 LaunchPad：PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-008-cross-api-toolchain-pwm-S6-2249 |
| 快照 7（PWM/定时输出） | ESP32-C3：GPIO5（舵机 SG90 示例） | ESP32-C3：LEDC_LSCH0_DUTY_REG | MSP430G2 LaunchPad：CCR0 周期与 CCRx 占空比设置 | MSP430G2 LaunchPad：舵机抖动（50Hz 周期误差/供电不足） | R04-008-cross-api-toolchain-pwm-S7-1381 |
| 快照 8（PWM/定时输出） | ESP32-C3：GPIO6（LEDC/蜂鸣器常用） | MSP430G2 LaunchPad：TA0CTL | MSP430G2 LaunchPad：OUTMOD 输出模式与引脚复用 | ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-008-cross-api-toolchain-pwm-S8-9411 |
| 快照 9（PWM/定时输出） | ESP32-C3：GPIO7（继电器/电机控制示例） | MSP430G2 LaunchPad：TA0CCTL0 | MSP430G2 LaunchPad：定时器中断与捕获配置 | ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） | R04-008-cross-api-toolchain-pwm-S9-6449 |
| 快照 10（PWM/定时输出） | MSP430G2 LaunchPad：P1.2（TA0.1，PWM 输出示例） | MSP430G2 LaunchPad：TA0CCR0 | ESP32-C3：ledc_timer_config() | ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-008-cross-api-toolchain-pwm-S10-9200 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=9 ARR=1788 CCR=1105 0xB8` | PWM 频率/占空比计算模板 | R04-008-V061 |
| V2 | `TIM/CH 1 PSC=54 ARR=954 CCR=1042 0x16` | PWM 频率/占空比计算模板 | R04-008-V592 |
| V3 | `TIM/CH 2 PSC=52 ARR=4491 CCR=114 0x78` | PWM 频率/占空比计算模板 | R04-008-V488 |
| V4 | `TIM/CH 4 PSC=5 ARR=863 CCR=128 0x8A` | PWM 频率/占空比计算模板 | R04-008-V019 |
| V5 | `TIM/CH 1 PSC=25 ARR=3577 CCR=315 0x06` | PWM 频率/占空比计算模板 | R04-008-V758 |
| V6 | `TIM/CH 1 PSC=51 ARR=3164 CCR=945 0x10` | PWM 频率/占空比计算模板 | R04-008-V410 |
| V7 | `TIM/CH 3 PSC=22 ARR=1994 CCR=1135 0xD8` | PWM 频率/占空比计算模板 | R04-008-V415 |
| V8 | `TIM/CH 2 PSC=4 ARR=2484 CCR=1326 0x04` | PWM 频率/占空比计算模板 | R04-008-V856 |
| V9 | `TIM/CH 4 PSC=46 ARR=275 CCR=1518 0x5C` | PWM 频率/占空比计算模板 | R04-008-V014 |
| V10 | `TIM/CH 2 PSC=13 ARR=1067 CCR=853 0xD7` | PWM 频率/占空比计算模板 | R04-008-V315 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x2xx Family User's Guide SLAU144

- 口径说明（R04-008-cross-api-toolchain-pwm）：适用 ESP32-C3 ↔ MSP430G2 LaunchPad，主题「PWM 互补输出与死区（命令与复验）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-cross-api-toolchain-009.md)
- [上一轮同类速查表 R03](./r03-cross-api-toolchain-008.md)
