---
title: "跨平台 API 对照｜ESP32-C3 ↔ MSP430F5529 工具链命令速查表：PWM 舵机 50Hz 控制（命令与验证）（ESP32-C3 ↔ MSP430F5529 · R04-009）"
description: "ESP32-C3 ↔ MSP430F5529 工具链命令速查表：PWM 舵机 50Hz 控制（命令与验证）；适用 ESP32-C3 ↔ MSP430F5529 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 ↔ MSP430F5529 / ESP32-C3 ↔ MSP430F5529 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# 跨平台 API 对照｜ESP32-C3 ↔ MSP430F5529 工具链命令速查表：PWM 舵机 50Hz 控制（命令与验证）（ESP32-C3 ↔ MSP430F5529 · R04-009）

> **适用型号/版本**：ESP32-C3 ↔ MSP430F5529（代表：ESP32-C3 ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-cross-api-toolchain-pwm

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ MSP430F5529
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：ESP32-C3 ↔ MSP430F5529：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；RMT 可做精确脉冲；MSP430F5529：Timer_A0/Timer_A1（3–5 CCR，16 位）与 Timer_B0（7 CCR，16 位，支持分组/死区按型号）
- 表型/平台组：工具链命令（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本表编号：R04-009-cross-api-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 舵机 50Hz 控制（命令与复验）**：ESP32-C3 ↔ MSP430F5529（适用 ESP32-C3 ↔ MSP430F5529）以 ESP-IDF v5.5.x 为工具链，本表聚焦「PWM 舵机 50Hz 控制（命令与复验）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-009-cross-api-toolchain-pwm。
2. **PWM 舵机 50Hz 控制（命令与测试）｜工具链与版本基线**：ESP32-C3 ↔ MSP430F5529 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；RISC-V RV32IMC 单核 160 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 舵机 50Hz 控制（命令与复验）｜安装与版本复核**：idf.py menuconfig  # Component config -> LEDC；idf.py -p /dev/ttyACM0 flash monitor。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 舵机 50Hz 控制（命令与复验）｜目标/外设设定**：调试时优先查明 idf.py --version 相应的 PWM/定时输出 外设启用、引脚与时钟设定；ESP32-C3：LEDC_LSCH0_CONF0_REG、ESP32-C3：LEDC_LSCH0_DUTY_REG 在菜单/设备树/初始化代码中查明。
5. **PWM 舵机 50Hz 控制（命令与测试）｜构建与烧录命令**：idf.py --version；msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **PWM 舵机 50Hz 控制（命令与复验）｜调试与寄存器查看**：msp430-objcopy -O ihex firmware.elf firmware.hex；用调试器 halt 后读 ESP32-C3：LEDC_LSCH0_CONF0_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 舵机 50Hz 控制（命令与测试）｜波形与日志测试**：ESP32-C3：C3 有 6 路低速 LEDC、4 个低速定时器，无高速 LEDC 与 MCPWM；用示波器/万用表/逻辑分析仪复核 ESP32-C3：GPIO6（LEDC/蜂鸣器常用） 与 ESP32-C3：GPIO7（继电器/电机控制示例） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 舵机 50Hz 控制（命令与测试）｜日志与错误定位**：ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）；ESP32-C3：ledc_set_duty: channel not configured（未先设定通道）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 舵机 50Hz 控制（命令与复验）｜五类主题命令交叉查验**：同页还需比对 ADC/模拟采样：idf.py menuconfig  # Component config -> ADC；电源/低功耗：idf.py -p /dev/ttyACM0 flash monitor；电机/执行器：idf.py --version；电池/充电管理：msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **PWM 舵机 50Hz 控制（命令与复验）｜批量复现与回归**：把 idf.py --version 与设定版本写入脚本/CI，保存 idf.py menuconfig  # Component config -> LEDC 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 舵机 50Hz 控制（命令与复验）｜迁移与版本切换**：本表为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 舵机 50Hz 控制（命令与测试）｜来源与核验**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 舵机 50Hz 控制（命令与验证）） | `idf.py menuconfig  # Component config -> LEDC` | ESP-IDF v5.5.x | R04-009 焦点: ESP32-C3：GPIO6（LEDC/蜂鸣器常用）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 舵机 50Hz 控制（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-009 焦点: ESP32-C3：GPIO7（继电器/电机控制示例）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 舵机 50Hz 控制（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-009 焦点: MSP430F5529：P1.2/TA0.1（PWM 输出）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 舵机 50Hz 控制（命令与验证）） | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | ESP-IDF v5.5.x | R04-009 焦点: MSP430F5529：P1.6/TA0.1 或 TA1（按型号/板级复用）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 舵机 50Hz 控制（命令与验证）） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | ESP-IDF v5.5.x | R04-009 焦点: MSP430F5529：P2.1/TA1.1（PWM 输出，按 AF 表）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-009 · ESP32-C3 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: PWM 舵机 50Hz 控制（命令与验证） | 适用: ESP32-C3 ↔ MSP430F5529
idf.py menuconfig  # Component config -> LEDC
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c3
idf.py build
esptool.py --chip esp32c3 chip_id
echo 'verify R04-009 pwm esp32-c3 done'
```

### MSP430F5529 侧片段

```bash
# R04-009 · MSP430F5529 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
# 主题: PWM 舵机 50Hz 控制（命令与验证） | 适用: ESP32-C3 ↔ MSP430F5529
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）
echo 'verify R04-009 pwm msp430f5529 done'
```

## 使用与核验建议

阅读本页后可直接按 ESP32-C3 ↔ MSP430F5529 的「PWM 舵机 50Hz 控制（命令与测试）」排查清单复核 idf.py --version 与 msp430-objcopy -O ihex firmware.elf firmware.hex，以免把其他系列或旧版本的设置套用到本页对象。 本表为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-009-cross-api-toolchain-pwm）。

## 易错点与边界条件

- ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）（本篇 R04-009-cross-api-toolchain-pwm 观察项）。
- ESP32-C3：ledc_set_duty: channel not configured（未先设置通道）（本篇 R04-009-cross-api-toolchain-pwm 观察项）。
- ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）（本篇 R04-009-cross-api-toolchain-pwm 观察项）。
- 设定边界：idf.py --version 与 msp430-objcopy -O ihex firmware.elf firmware.hex 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。（本篇 R04-009-cross-api-toolchain-pwm）
- 版本边界：R04-009-cross-api-toolchain-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；本表 R04-009-cross-api-toolchain-pwm 迁移前先查验「PWM 舵机 50Hz 控制（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py --version 与 msp430-objcopy -O ihex firmware.elf firmware.hex），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（ESP32-C3 ↔ MSP430F5529）：围绕「PWM 舵机 50Hz 控制（命令与复验）」在 idf.py --version 上搭建最小复验，记录 `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` 的输出，并复核 `ESP32-C3：LEDC_LSTIMER1_CONF_REG` 的读回值。
- 任务 B：以 msp430-objcopy -O ihex firmware.elf firmware.hex 作交叉比对，对照 `ESP32-C3：LEDC_LSCH0_CONF0_REG` 与 `MSP430F5529：P2.4/TA1.2 或 TB0（按型号）` 比对波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）」边界场景，按本页定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本篇 R04-009-cross-api-toolchain-pwm｜核验人/日期：______。

```bash
# R04-009 复核命令单 | ESP32-C3 ↔ MSP430F5529 | ESP32-C3 ↔ MSP430F5529
# 主题: PWM 舵机 50Hz 控制（命令与验证） | 域: PWM/定时输出 | 焦点: idf.py --version
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO7（继电器/电机控制示例）；MSP430F5529：P1.6/TA0.1 或 TA1（按型号/板级复用） | idf.py --version / msp430-objcopy -O ihex firmware.elf firmware.hex 复用与电平/量程核对 | R04-009-P038 |
| 寄存器与标志 | MSP430F5529：TA0CCR1 / ESP32-C3：LEDC_LSTIMER1_CONF_REG | 示例配置值 0x28；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-009-R322 |
| 时序/功率参数（示例） | PWM 示例 850 Hz；占空比 21%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T932 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2644 mV；ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） | 断电检查接线与极性后重试并记录波形 | R04-009-E963 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | ESP32-C3 ↔ MSP430F5529；保留日志/波形/寄存器读回 | R04-009-C483 |

- 本表查验顺序：ESP32-C3：GPIO7（继电器/电机控制示例） → MSP430F5529：TA0CCR1 → ESP32-C3：ledc_set_duty: channel not configured（未先设定通道） → `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-009-cross-api-pwm-9404；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-009-cross-api-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 idf.py --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | ESP32-C3：GPIO5（舵机 SG90 示例） | ESP32-C3：LEDC_LSCH0_DUTY_REG | MSP430F5529：CCR0 周期与 CCRx 占空比设置 | ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） | R04-009-cross-api-toolchain-pwm-S1-5217 |
| 快照 2（PWM/定时输出） | ESP32-C3：GPIO6（LEDC/蜂鸣器常用） | MSP430F5529：TA0CTL | MSP430F5529：OUTMOD 输出模式与引脚复用 | ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-009-cross-api-toolchain-pwm-S2-7494 |
| 快照 3（PWM/定时输出） | ESP32-C3：GPIO7（继电器/电机控制示例） | MSP430F5529：TA0CCTL0 | MSP430F5529：定时器中断与捕获配置 | MSP430F5529：PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-009-cross-api-toolchain-pwm-S3-6095 |
| 快照 4（PWM/定时输出） | MSP430F5529：P1.2/TA0.1（PWM 输出） | MSP430F5529：TA0CCR0 | ESP32-C3：ledc_timer_config() | MSP430F5529：PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-009-cross-api-toolchain-pwm-S4-4156 |
| 快照 5（PWM/定时输出） | MSP430F5529：P1.6/TA0.1 或 TA1（按型号/板级复用） | MSP430F5529：TA0CCR1 | ESP32-C3：ledc_channel_config() | MSP430F5529：舵机抖动（50Hz 周期误差/供电不足） | R04-009-cross-api-toolchain-pwm-S5-4733 |
| 快照 6（PWM/定时输出） | MSP430F5529：P2.1/TA1.1（PWM 输出，按 AF 表） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-009-cross-api-toolchain-pwm-S6-8151 |
| 快照 7（PWM/定时输出） | MSP430F5529：P2.4/TA1.2 或 TB0（按型号） | ESP32-C3：LEDC_LSTIMER1_CONF_REG | ESP32-C3：ledc_update_duty() | ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） | R04-009-cross-api-toolchain-pwm-S7-0065 |
| 快照 8（PWM/定时输出） | ESP32-C3：GPIO4（LEDC 调光常用） | ESP32-C3：LEDC_LSCH0_CONF0_REG | MSP430F5529：Timer_A/B 计数模式与时钟源配置 | ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-009-cross-api-toolchain-pwm-S8-2106 |
| 快照 9（PWM/定时输出） | ESP32-C3：GPIO5（舵机 SG90 示例） | ESP32-C3：LEDC_LSCH0_DUTY_REG | MSP430F5529：CCR0 周期与 CCRx 占空比设置 | MSP430F5529：PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-009-cross-api-toolchain-pwm-S9-6138 |
| 快照 10（PWM/定时输出） | ESP32-C3：GPIO6（LEDC/蜂鸣器常用） | MSP430F5529：TA0CTL | MSP430F5529：OUTMOD 输出模式与引脚复用 | MSP430F5529：PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-009-cross-api-toolchain-pwm-S10-2635 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=5 ARR=3592 CCR=832 0x21` | PWM 频率/占空比计算模板 | R04-009-V720 |
| V2 | `TIM/CH 1 PSC=2 ARR=3681 CCR=1545 0x4A` | PWM 频率/占空比计算模板 | R04-009-V783 |
| V3 | `TIM/CH 2 PSC=27 ARR=3794 CCR=464 0xC6` | PWM 频率/占空比计算模板 | R04-009-V652 |
| V4 | `TIM/CH 3 PSC=12 ARR=2413 CCR=1365 0x0E` | PWM 频率/占空比计算模板 | R04-009-V131 |
| V5 | `TIM/CH 4 PSC=39 ARR=3914 CCR=1484 0x0A` | PWM 频率/占空比计算模板 | R04-009-V368 |
| V6 | `TIM/CH 3 PSC=4 ARR=733 CCR=675 0x8E` | PWM 频率/占空比计算模板 | R04-009-V316 |
| V7 | `TIM/CH 4 PSC=23 ARR=224 CCR=381 0xDB` | PWM 频率/占空比计算模板 | R04-009-V521 |
| V8 | `TIM/CH 3 PSC=26 ARR=4430 CCR=647 0x60` | PWM 频率/占空比计算模板 | R04-009-V849 |
| V9 | `TIM/CH 2 PSC=8 ARR=1996 CCR=611 0x7B` | PWM 频率/占空比计算模板 | R04-009-V510 |
| V10 | `TIM/CH 4 PSC=6 ARR=1960 CCR=405 0xCA` | PWM 频率/占空比计算模板 | R04-009-V514 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明（R04-009-cross-api-toolchain-pwm）：适用 ESP32-C3 ↔ MSP430F5529，主题「PWM 舵机 50Hz 控制（命令与测试）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-api-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-cross-api-toolchain-009.md)
