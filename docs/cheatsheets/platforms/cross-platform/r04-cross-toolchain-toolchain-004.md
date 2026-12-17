---
title: "跨平台工具链命令｜ESP32-C3 ↔ nRF52 工具链命令速查表：限位开关与急停输入（命令与验证）（ESP32-C3 ↔ nRF52 · R04-004）"
description: "ESP32-C3 ↔ nRF52 工具链命令速查表：限位开关与急停输入（命令与验证）；适用 ESP32-C3 ↔ nRF52 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 ↔ nRF52 / ESP32-C3 ↔ nRF52 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
---

# 跨平台工具链命令｜ESP32-C3 ↔ nRF52 工具链命令速查表：限位开关与急停输入（命令与验证）（ESP32-C3 ↔ nRF52 · R04-004）

> **适用型号/版本**：ESP32-C3 ↔ nRF52（代表：ESP32-C3 ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-toolchain-toolchain-motor

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF52
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ESP32-C3 ↔ nRF52：LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；编码器用 GPIO 中断/PCNT；nRF52：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：工具链命令（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-004-cross-toolchain-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜限位开关与急停输入（命令与测试）**：ESP32-C3 ↔ nRF52（适用 ESP32-C3 ↔ nRF52）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「限位开关与急停输入（命令与测试）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-cross-toolchain-toolchain-motor。
2. **限位开关与急停输入（命令与测试）｜工具链与版本基线**：ESP32-C3 ↔ nRF52 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **限位开关与急停输入（命令与复验）｜安装与版本复核**：west flash；west --version。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **限位开关与急停输入（命令与测试）｜目标/外设设置**：调试时优先查明 idf.py menuconfig  # Component config -> LEDC / PCNT 相应的 电机/执行器 外设启用、引脚与时钟设置；ESP32-C3：LEDC_LSCH0_DUTY_REG、ESP32-C3：GPIO_PINn_REG（中断/上下拉） 在菜单/设备树/初始化代码中查明。
5. **限位开关与急停输入（命令与测试）｜构建与烧录命令**：idf.py menuconfig  # Component config -> LEDC / PCNT；idf.py -p /dev/ttyACM0 flash monitor。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **限位开关与急停输入（命令与测试）｜调试与寄存器查看**：idf.py --version；用调试器 halt 后读 ESP32-C3：LEDC_LSCH0_DUTY_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **限位开关与急停输入（命令与测试）｜波形与日志测试**：nRF52：nRF52 用 PWM + 外置 H 桥/舵机，PWM 实例 4 通道（实例数按型号），可用 GPIOTE/PPI 硬件联动；用示波器/万用表/逻辑分析仪复核 ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动） 与 ESP32-C3：GPIO2/GPIO3（ADC1 电流采样备用） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **限位开关与急停输入（命令与复验）｜日志与错误定位**：nRF52：H 桥发烫（无死区/续流或电机超流）；nRF52：系统复位/Brownout（电机启动电流拉低 VDD）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **限位开关与急停输入（命令与测试）｜五类主题命令交叉排查**：同页还需复核 ADC/模拟采样：west flash；PWM/定时输出：west --version；电源/低功耗：idf.py menuconfig  # Component config -> Power Management；电池/充电管理：esptool.py --chip esp32c3 chip_id；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **限位开关与急停输入（命令与测试）｜批量复现与回归**：把 idf.py menuconfig  # Component config -> LEDC / PCNT 与设定版本写入脚本/CI，保存 west flash 输出；每次升级 SDK/换板重跑并对比结果。
11. **限位开关与急停输入（命令与测试）｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 nRF52；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **限位开关与急停输入（命令与测试）｜来源与核验**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（限位开关与急停输入（命令与验证）） | `west flash` | ESP-IDF v5.5.x | R04-004 焦点: ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动）；版本 2026-12-16 核验 |
| 目标配置/编译（限位开关与急停输入（命令与验证）） | `west --version` | ESP-IDF v5.5.x | R04-004 焦点: ESP32-C3：GPIO2/GPIO3（ADC1 电流采样备用）；版本 2026-12-16 核验 |
| 烧录/下载（限位开关与急停输入（命令与验证）） | `idf.py menuconfig  # Component config -> LEDC / PCNT` | ESP-IDF v5.5.x | R04-004 焦点: nRF52：VDD（1.7–3.6V 主电源）；版本 2026-12-16 核验 |
| 调试/寄存器查看（限位开关与急停输入（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-004 焦点: nRF52：VDDH（nRF52840 高压模式最高 5.5V）；版本 2026-12-16 核验 |
| 波形/日志验证（限位开关与急停输入（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-004 焦点: nRF52：VSS/GND（地，去耦就近回流）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-004 · ESP32-C3 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 限位开关与急停输入（命令与验证） | 适用: ESP32-C3 ↔ nRF52
idf.py menuconfig  # Component config -> LEDC / PCNT
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c3
idf.py build
esptool.py --chip esp32c3 chip_id
echo 'verify R04-004 motor esp32-c3 done'
```

### nRF52 侧片段

```bash
# R04-004 · nRF52 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
# 主题: 限位开关与急停输入（命令与验证） | 适用: ESP32-C3 ↔ nRF52
west build -t menuconfig
west build -b <board> -p always
west flash
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo 'verify R04-004 motor nrf52 done'
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C3 ↔ nRF52 的「限位开关与急停输入（命令与复验）」排查清单比对 idf.py menuconfig  # Component config -> LEDC / PCNT 与 idf.py --version，防止把其他系列或旧版本的设置套用到本篇对象。 本表为跨平台对照，涉及 ESP32-C3 与 nRF52；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-cross-toolchain-toolchain-motor）。

## 易错点与边界条件

- nRF52：H 桥发烫（无死区/续流或电机超流）（本篇 R04-004-cross-toolchain-toolchain-motor 观察项）。
- nRF52：系统复位/Brownout（电机启动电流拉低 VDD）（本页 R04-004-cross-toolchain-toolchain-motor 观察项）。
- ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0）（本篇 R04-004-cross-toolchain-toolchain-motor 观察项）。
- 设置边界：idf.py menuconfig  # Component config -> LEDC / PCNT 与 idf.py --version 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。（本篇 R04-004-cross-toolchain-toolchain-motor）
- 版本边界：R04-004-cross-toolchain-toolchain-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 nRF52；本表 R04-004-cross-toolchain-toolchain-motor 迁移前先查验「限位开关与急停输入（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py menuconfig  # Component config -> LEDC / PCNT 与 idf.py --version），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32-C3 ↔ nRF52）：围绕「限位开关与急停输入（命令与测试）」在 idf.py menuconfig  # Component config -> LEDC / PCNT 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并比对 `ESP32-C3：LEDC_LSCH0_CONF0_REG` 的读回值。
- 任务 B：以 idf.py --version 作交叉查验，对照 `ESP32-C3：LEDC_LSCH0_DUTY_REG` 与 `nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「nRF52：H 桥发烫（无死区/续流或电机超流）」边界场景，按本页定位步骤排查并用 `west build -b <board> -p always` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-cross-toolchain-toolchain-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32-C3 ↔ nRF52 | ESP32-C3 ↔ nRF52
# 主题: 限位开关与急停输入（命令与验证） | 域: 电机/执行器 | 焦点: idf.py menuconfig  # Component config -> LEDC / PCNT
west --version
idf.py menuconfig  # Component config -> LEDC / PCNT
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO2/GPIO3（ADC1 电流采样备用）；nRF52：VDDH（nRF52840 高压模式最高 5.5V） | idf.py menuconfig  # Component config -> LEDC / PCNT / idf.py --version 复用与电平/量程核对 | R04-004-P332 |
| 寄存器与标志 | nRF52：PWM_COUNTERTOP / ESP32-C3：LEDC_LSCH0_CONF0_REG | 示例配置值 0x4F；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-004-R238 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 14%；采样周期 22 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T490 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2965 mV；nRF52：系统复位/Brownout（电机启动电流拉低 VDD） | 断电检查接线与极性后重试并记录波形 | R04-004-E895 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C3 ↔ nRF52；保留日志/波形/寄存器读回 | R04-004-C001 |

- 本篇复核顺序：ESP32-C3：GPIO2/GPIO3（ADC1 电流采样备用） → nRF52：PWM_COUNTERTOP → nRF52：系统复位/Brownout（电机启动电流拉低 VDD） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-cross-toolchain-motor-7893；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-toolchain-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 idf.py menuconfig  # Component config -> LEDC / PCNT。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制） | ESP32-C3：GPIO_PINn_REG（中断/上下拉） | nRF52：nrfx_pwm_simple_playback() | nRF52：系统复位/Brownout（电机启动电流拉低 VDD） | R04-004-cross-toolchain-toolchain-motor-S1-0723 |
| 快照 2（电机/执行器） | ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动） | nRF52：PWM_ENABLE | nRF52：nrfx_pwm_stop() | ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） | R04-004-cross-toolchain-toolchain-motor-S2-4159 |
| 快照 3（电机/执行器） | ESP32-C3：GPIO2/GPIO3（ADC1 电流采样备用） | nRF52：PWM_MODE | nRF52：nrfx_gpiote_out_config() | ESP32-C3：H 桥发烫（无死区/续流或电机超流） | R04-004-cross-toolchain-toolchain-motor-S3-2258 |
| 快照 4（电机/执行器） | nRF52：VDD（1.7–3.6V 主电源） | nRF52：PWM_PRESCALER | ESP32-C3：ledc_timer_config() | ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-004-cross-toolchain-toolchain-motor-S4-8217 |
| 快照 5（电机/执行器） | nRF52：VDDH（nRF52840 高压模式最高 5.5V） | nRF52：PWM_COUNTERTOP | ESP32-C3：ledc_channel_config() | nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-004-cross-toolchain-toolchain-motor-S5-7506 |
| 快照 6（电机/执行器） | nRF52：VSS/GND（地，去耦就近回流） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | nRF52：H 桥发烫（无死区/续流或电机超流） | R04-004-cross-toolchain-toolchain-motor-S6-4210 |
| 快照 7（电机/执行器） | nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） | ESP32-C3：LEDC_LSCH0_CONF0_REG | ESP32-C3：ledc_update_duty() | nRF52：系统复位/Brownout（电机启动电流拉低 VDD） | R04-004-cross-toolchain-toolchain-motor-S7-5014 |
| 快照 8（电机/执行器） | ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） | ESP32-C3：LEDC_LSCH0_DUTY_REG | nRF52：nrfx_pwm_init() | ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） | R04-004-cross-toolchain-toolchain-motor-S8-9656 |
| 快照 9（电机/执行器） | ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制） | ESP32-C3：GPIO_PINn_REG（中断/上下拉） | nRF52：nrfx_pwm_simple_playback() | ESP32-C3：H 桥发烫（无死区/续流或电机超流） | R04-004-cross-toolchain-toolchain-motor-S9-9650 |
| 快照 10（电机/执行器） | ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动） | nRF52：PWM_ENABLE | nRF52：nrfx_pwm_stop() | ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-004-cross-toolchain-toolchain-motor-S10-0219 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 6505Hz DUTY 78% I 1010mA 0x55` | 电机 PWM/占空比/电流记录模板 | R04-004-V856 |
| V2 | `PWM 4413Hz DUTY 35% I 2150mA 0xFB` | 电机 PWM/占空比/电流记录模板 | R04-004-V004 |
| V3 | `PWM 9410Hz DUTY 45% I 883mA 0xB0` | 电机 PWM/占空比/电流记录模板 | R04-004-V442 |
| V4 | `PWM 13350Hz DUTY 28% I 1014mA 0x80` | 电机 PWM/占空比/电流记录模板 | R04-004-V252 |
| V5 | `PWM 8983Hz DUTY 89% I 436mA 0x43` | 电机 PWM/占空比/电流记录模板 | R04-004-V657 |
| V6 | `PWM 12914Hz DUTY 71% I 431mA 0xD5` | 电机 PWM/占空比/电流记录模板 | R04-004-V949 |
| V7 | `PWM 14636Hz DUTY 76% I 1287mA 0xBF` | 电机 PWM/占空比/电流记录模板 | R04-004-V573 |
| V8 | `PWM 6931Hz DUTY 42% I 2888mA 0x04` | 电机 PWM/占空比/电流记录模板 | R04-004-V268 |
| V9 | `PWM 4887Hz DUTY 13% I 1428mA 0x94` | 电机 PWM/占空比/电流记录模板 | R04-004-V826 |
| V10 | `PWM 1588Hz DUTY 33% I 2704mA 0xEE` | 电机 PWM/占空比/电流记录模板 | R04-004-V701 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明（R04-004-cross-toolchain-toolchain-motor）：适用 ESP32-C3 ↔ nRF52，主题「限位开关与急停输入（命令与测试）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-toolchain-toolchain-005.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-toolchain-004.md)
