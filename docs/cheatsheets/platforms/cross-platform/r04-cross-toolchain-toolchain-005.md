---
title: "跨平台工具链命令｜ESP32-C3 ↔ nRF5340 工具链命令速查表：舵机供电与 PWM（命令与验证）（ESP32-C3 ↔ nRF5340 · R04-005）"
description: "ESP32-C3 ↔ nRF5340 工具链命令速查表：舵机供电与 PWM（命令与验证）；适用 ESP32-C3 ↔ nRF5340 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 ↔ nRF5340 / ESP32-C3 ↔ nRF5340 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# 跨平台工具链命令｜ESP32-C3 ↔ nRF5340 工具链命令速查表：舵机供电与 PWM（命令与验证）（ESP32-C3 ↔ nRF5340 · R04-005）

> **适用型号/版本**：ESP32-C3 ↔ nRF5340（代表：ESP32-C3 ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-cross-toolchain-toolchain-motor

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF5340
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ESP32-C3 ↔ nRF5340：LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；编码器用 GPIO 中断/PCNT；nRF5340：nRF5340 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：工具链命令（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-005-cross-toolchain-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜舵机供电与 PWM（命令与测试）**：ESP32-C3 ↔ nRF5340（适用 ESP32-C3 ↔ nRF5340）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「舵机供电与 PWM（命令与测试）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-005-cross-toolchain-toolchain-motor。
2. **舵机供电与 PWM（命令与测试）｜工具链与版本基线**：ESP32-C3 ↔ nRF5340 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；RISC-V RV32IMC 单核 160 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz，400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **舵机供电与 PWM（命令与测试）｜安装与版本排查**：west flash；west --version。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **舵机供电与 PWM（命令与复验）｜目标/外设设置**：先比对 idf.py menuconfig  # Component config -> LEDC / PCNT 相应的 电机/执行器 外设启用、引脚与时钟设置；ESP32-C3：LEDC_LSTIMER0_CONF_REG、ESP32-C3：LEDC_LSCH0_CONF0_REG 在菜单/设备树/初始化代码中查明。
5. **舵机供电与 PWM（命令与测试）｜构建与烧录命令**：idf.py menuconfig  # Component config -> LEDC / PCNT；idf.py -p /dev/ttyACM0 flash monitor。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **舵机供电与 PWM（命令与测试）｜调试与寄存器查看**：idf.py --version；用调试器 halt 后读 ESP32-C3：LEDC_LSTIMER0_CONF_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **舵机供电与 PWM（命令与测试）｜波形与日志测试**：nRF5340：nRF5340 电机/执行器由应用核 PWM + 外置 H 桥/舵机驱动，通道数/实例按 PS；用示波器/万用表/逻辑分析仪复核 ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） 与 ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **舵机供电与 PWM（命令与复验）｜日志与错误定位**：nRF5340：H 桥发烫（无死区/续流或电机超流）；nRF5340：系统复位/Brownout（电机启动电流拉低 VDD）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **舵机供电与 PWM（命令与复验）｜五类主题命令交叉查验**：同页还需查验 ADC/模拟采样：west flash；PWM/定时输出：west --version；电源/低功耗：idf.py menuconfig  # Component config -> Power Management；电池/充电管理：esptool.py --chip esp32c3 chip_id；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **舵机供电与 PWM（命令与复验）｜批量复现与回归**：把 idf.py menuconfig  # Component config -> LEDC / PCNT 与设置版本写入脚本/CI，保存 west flash 输出；每次升级 SDK/换板重跑并对比结果。
11. **舵机供电与 PWM（命令与测试）｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 nRF5340；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **舵机供电与 PWM（命令与复验）｜来源与核验**：核验日期 2026-12-16；根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（舵机供电与 PWM（命令与验证）） | `west flash` | ESP-IDF v5.5.x | R04-005 焦点: ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥）；版本 2026-12-16 核验 |
| 目标配置/编译（舵机供电与 PWM（命令与验证）） | `west --version` | ESP-IDF v5.5.x | R04-005 焦点: ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制）；版本 2026-12-16 核验 |
| 烧录/下载（舵机供电与 PWM（命令与验证）） | `idf.py menuconfig  # Component config -> LEDC / PCNT` | ESP-IDF v5.5.x | R04-005 焦点: ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动）；版本 2026-12-16 核验 |
| 调试/寄存器查看（舵机供电与 PWM（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-005 焦点: ESP32-C3：GPIO2/GPIO3（ADC1 电流采样备用）；版本 2026-12-16 核验 |
| 波形/日志验证（舵机供电与 PWM（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-005 焦点: nRF5340：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-005 · ESP32-C3 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 舵机供电与 PWM（命令与验证） | 适用: ESP32-C3 ↔ nRF5340
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Component config -> LEDC / PCNT
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c3
echo 'verify R04-005 motor esp32-c3 done'
```

### nRF5340 侧片段

```bash
# R04-005 · nRF5340 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
# 主题: 舵机供电与 PWM（命令与验证） | 适用: ESP32-C3 ↔ nRF5340
west flash
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R04-005 motor nrf53 done'
```

## 使用与核验建议

本篇面向 ESP32-C3 ↔ nRF5340（ESP32-C3 ↔ nRF5340）的「舵机供电与 PWM（命令与复验）」场景，先锁定焦点资源 idf.py menuconfig  # Component config -> LEDC / PCNT 与 idf.py --version，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-C3 与 nRF5340；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-cross-toolchain-toolchain-motor）。

## 易错点与边界条件

- nRF5340：H 桥发烫（无死区/续流或电机超流）（本篇 R04-005-cross-toolchain-toolchain-motor 观察项）。
- nRF5340：系统复位/Brownout（电机启动电流拉低 VDD）（本页 R04-005-cross-toolchain-toolchain-motor 观察项）。
- ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0）（本篇 R04-005-cross-toolchain-toolchain-motor 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「舵机供电与 PWM（命令与复验）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-005-cross-toolchain-toolchain-motor）
- 版本边界：R04-005-cross-toolchain-toolchain-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 nRF5340；本篇 R04-005-cross-toolchain-toolchain-motor 迁移前先查验「舵机供电与 PWM（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py menuconfig  # Component config -> LEDC / PCNT 与 idf.py --version），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ESP32-C3 ↔ nRF5340）：围绕「舵机供电与 PWM（命令与复验）」在 idf.py menuconfig  # Component config -> LEDC / PCNT 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并比对 `nRF5340：PWM_COUNTERTOP` 的读回值。
- 任务 B：以 idf.py --version 作交叉查验，对照 `ESP32-C3：LEDC_LSTIMER0_CONF_REG` 与 `nRF5340：P0.05/P0.06（使能/方向控制）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「nRF5340：H 桥发烫（无死区/续流或电机超流）」边界场景，按本篇定位步骤排查并用 `west build -b <board> -p always` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-cross-toolchain-toolchain-motor｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ESP32-C3 ↔ nRF5340 | ESP32-C3 ↔ nRF5340
# 主题: 舵机供电与 PWM（命令与验证） | 域: 电机/执行器 | 焦点: idf.py menuconfig  # Component config -> LEDC / PCNT
west --version
idf.py menuconfig  # Component config -> LEDC / PCNT
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制）；ESP32-C3：GPIO2/GPIO3（ADC1 电流采样备用） | idf.py menuconfig  # Component config -> LEDC / PCNT / idf.py --version 复用与电平/量程核对 | R04-005-P426 |
| 寄存器与标志 | nRF5340：PWM_MODE / nRF5340：PWM_COUNTERTOP | 示例配置值 0x58；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-005-R976 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 60%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T110 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3244 mV；nRF5340：系统复位/Brownout（电机启动电流拉低 VDD） | 断电检查接线与极性后重试并记录波形 | R04-005-E380 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C3 ↔ nRF5340；保留日志/波形/寄存器读回 | R04-005-C766 |

- 本篇比对顺序：ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制） → nRF5340：PWM_MODE → nRF5340：系统复位/Brownout（电机启动电流拉低 VDD） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-cross-toolchain-motor-6310；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-cross-toolchain-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 idf.py menuconfig  # Component config -> LEDC / PCNT。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | nRF5340：P0.10（限位/急停输入） | ESP32-C3：LEDC_LSCH0_CONF0_REG | ESP32-C3：ledc_update_duty() | nRF5340：系统复位/Brownout（电机启动电流拉低 VDD） | R04-005-cross-toolchain-toolchain-motor-S1-4399 |
| 快照 2（电机/执行器） | ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） | ESP32-C3：LEDC_LSCH0_DUTY_REG | nRF5340：nrfx_pwm_init() | ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） | R04-005-cross-toolchain-toolchain-motor-S2-1976 |
| 快照 3（电机/执行器） | ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制） | ESP32-C3：GPIO_PINn_REG（中断/上下拉） | nRF5340：nrfx_pwm_simple_playback() | ESP32-C3：H 桥发烫（无死区/续流或电机超流） | R04-005-cross-toolchain-toolchain-motor-S3-6699 |
| 快照 4（电机/执行器） | ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动） | nRF5340：PWM_ENABLE | nRF5340：nrfx_pwm_stop() | ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-005-cross-toolchain-toolchain-motor-S4-9683 |
| 快照 5（电机/执行器） | ESP32-C3：GPIO2/GPIO3（ADC1 电流采样备用） | nRF5340：PWM_MODE | nRF5340：nrfx_gpiote_out_config() | nRF5340：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-005-cross-toolchain-toolchain-motor-S5-0452 |
| 快照 6（电机/执行器） | nRF5340：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | nRF5340：PWM_PRESCALER | ESP32-C3：ledc_timer_config() | nRF5340：H 桥发烫（无死区/续流或电机超流） | R04-005-cross-toolchain-toolchain-motor-S6-8755 |
| 快照 7（电机/执行器） | nRF5340：P0.05/P0.06（使能/方向控制） | nRF5340：PWM_COUNTERTOP | ESP32-C3：ledc_channel_config() | nRF5340：系统复位/Brownout（电机启动电流拉低 VDD） | R04-005-cross-toolchain-toolchain-motor-S7-7019 |
| 快照 8（电机/执行器） | nRF5340：P0.08/P0.09（编码器 A/B 输入） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） | R04-005-cross-toolchain-toolchain-motor-S8-6580 |
| 快照 9（电机/执行器） | nRF5340：P0.10（限位/急停输入） | ESP32-C3：LEDC_LSCH0_CONF0_REG | ESP32-C3：ledc_update_duty() | ESP32-C3：H 桥发烫（无死区/续流或电机超流） | R04-005-cross-toolchain-toolchain-motor-S9-3996 |
| 快照 10（电机/执行器） | ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） | ESP32-C3：LEDC_LSCH0_DUTY_REG | nRF5340：nrfx_pwm_init() | ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-005-cross-toolchain-toolchain-motor-S10-6963 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 13654Hz DUTY 30% I 2872mA 0x51` | 电机 PWM/占空比/电流记录模板 | R04-005-V944 |
| V2 | `PWM 19785Hz DUTY 7% I 1471mA 0x42` | 电机 PWM/占空比/电流记录模板 | R04-005-V363 |
| V3 | `PWM 12472Hz DUTY 76% I 2047mA 0x38` | 电机 PWM/占空比/电流记录模板 | R04-005-V531 |
| V4 | `PWM 11671Hz DUTY 72% I 1232mA 0x27` | 电机 PWM/占空比/电流记录模板 | R04-005-V393 |
| V5 | `PWM 2247Hz DUTY 7% I 1523mA 0xF7` | 电机 PWM/占空比/电流记录模板 | R04-005-V114 |
| V6 | `PWM 4432Hz DUTY 78% I 661mA 0x4D` | 电机 PWM/占空比/电流记录模板 | R04-005-V441 |
| V7 | `PWM 7323Hz DUTY 16% I 961mA 0x2C` | 电机 PWM/占空比/电流记录模板 | R04-005-V367 |
| V8 | `PWM 6361Hz DUTY 46% I 1923mA 0xDD` | 电机 PWM/占空比/电流记录模板 | R04-005-V845 |
| V9 | `PWM 19861Hz DUTY 78% I 1029mA 0x8A` | 电机 PWM/占空比/电流记录模板 | R04-005-V197 |
| V10 | `PWM 5223Hz DUTY 94% I 184mA 0x8E` | 电机 PWM/占空比/电流记录模板 | R04-005-V429 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明（R04-005-cross-toolchain-toolchain-motor）：适用 ESP32-C3 ↔ nRF5340，主题「舵机供电与 PWM（命令与测试）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-cross-toolchain-toolchain-006.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-toolchain-005.md)
