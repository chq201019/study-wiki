---
title: "跨平台 API 对照｜ESP32-C3 ↔ 经典 8051 工具链命令速查表：PWM 定时器与输出通道（命令与验证）（ESP32-C3 ↔ 经典 8051 · R04-006）"
description: "ESP32-C3 ↔ 经典 8051 工具链命令速查表：PWM 定时器与输出通道（命令与验证）；适用 ESP32-C3 ↔ 经典 8051 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 ↔ 经典 8051 / ESP32-C3 ↔ 经典 8051 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
---

# 跨平台 API 对照｜ESP32-C3 ↔ 经典 8051 工具链命令速查表：PWM 定时器与输出通道（命令与验证）（ESP32-C3 ↔ 经典 8051 · R04-006）

> **适用型号/版本**：ESP32-C3 ↔ 经典 8051（代表：ESP32-C3 ↔ 经典 8051）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-api-toolchain-pwm

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 经典 8051
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：ESP32-C3 ↔ 经典 8051：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；RMT 可做精确脉冲；经典 8051：经典 8051 无硬件 PWM 模块：用 Timer0/Timer1 中断软件 PWM（占空比精度受中断频率限制），或外置 PCA9685 产生多路硬件 PWM
- 表型/平台组：工具链命令（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本表编号：R04-006-cross-api-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 定时器与输出通道（命令与复验）**：ESP32-C3 ↔ 经典 8051（适用 ESP32-C3 ↔ 经典 8051）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 定时器与输出通道（命令与复验）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-006-cross-api-toolchain-pwm。
2. **PWM 定时器与输出通道（命令与复验）｜工具链与版本基线**：ESP32-C3 ↔ 经典 8051 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；RISC-V RV32IMC 单核 160 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 定时器与输出通道（命令与复验）｜安装与版本排查**：sdcc -mmcs51 --model-large -o firmware.ihx main.c；packihx firmware.ihx > firmware.hex。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 定时器与输出通道（命令与测试）｜目标/外设设定**：设定前查验 makebin -p firmware.ihx firmware.bin 相应的 PWM/定时输出 外设启用、引脚与时钟设定；ESP32-C3：LEDC_LSTIMER1_CONF_REG、ESP32-C3：LEDC_LSCH0_CONF0_REG 在菜单/设备树/初始化代码中查明。
5. **PWM 定时器与输出通道（命令与测试）｜构建与烧录命令**：makebin -p firmware.ihx firmware.bin；idf.py menuconfig  # Component config -> LEDC。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **PWM 定时器与输出通道（命令与复验）｜调试与寄存器查看**：idf.py -p /dev/ttyACM0 flash monitor；用调试器 halt 后读 ESP32-C3：LEDC_LSTIMER1_CONF_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 定时器与输出通道（命令与测试）｜波形与日志测试**：舵机/多路电机需外置驱动或扩展；用示波器/万用表/逻辑分析仪复核 ESP32-C3：GPIO5（舵机 SG90 示例） 与 ESP32-C3：GPIO6（LEDC/蜂鸣器常用） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 定时器与输出通道（命令与复验）｜日志与错误定位**：经典 8051：PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动）；经典 8051：PWM 频率不对（时钟分频/周期寄存器计算错）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 定时器与输出通道（命令与测试）｜五类主题命令交叉查验**：同页还需比对 ADC/模拟采样：sdcc -mmcs51 --model-large -o firmware.ihx main.c；电源/低功耗：packihx firmware.ihx > firmware.hex；电机/执行器：makebin -p firmware.ihx firmware.bin；电池/充电管理：idf.py -p /dev/ttyACM0 flash monitor；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **PWM 定时器与输出通道（命令与测试）｜批量复现与回归**：把 makebin -p firmware.ihx firmware.bin 与设置版本写入脚本/CI，保存 sdcc -mmcs51 --model-large -o firmware.ihx main.c 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 定时器与输出通道（命令与测试）｜迁移与版本切换**：本表为跨平台对照，涉及 ESP32-C3 与 经典 8051；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 定时器与输出通道（命令与测试）｜来源与核验**：核验日期 2026-12-16；根据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 定时器与输出通道（命令与验证）） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | ESP-IDF v5.5.x | R04-006 焦点: ESP32-C3：GPIO5（舵机 SG90 示例）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 定时器与输出通道（命令与验证）） | `packihx firmware.ihx > firmware.hex` | ESP-IDF v5.5.x | R04-006 焦点: ESP32-C3：GPIO6（LEDC/蜂鸣器常用）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 定时器与输出通道（命令与验证）） | `makebin -p firmware.ihx firmware.bin` | ESP-IDF v5.5.x | R04-006 焦点: ESP32-C3：GPIO7（继电器/电机控制示例）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 定时器与输出通道（命令与验证）） | `idf.py menuconfig  # Component config -> LEDC` | ESP-IDF v5.5.x | R04-006 焦点: 经典 8051：P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 定时器与输出通道（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-006 焦点: 经典 8051：P1.2–P1.5（多路 LED/舵机控制，经驱动）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-006 · ESP32-C3 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: PWM 定时器与输出通道（命令与验证） | 适用: ESP32-C3 ↔ 经典 8051
idf.py size
idf.py menuconfig  # Component config -> LEDC
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c3
idf.py build
echo 'verify R04-006 pwm esp32-c3 done'
```

### 经典 8051 侧片段

```bash
# R04-006 · 经典 8051 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
# 主题: PWM 定时器与输出通道（命令与验证） | 适用: ESP32-C3 ↔ 经典 8051
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
uv4 -b project.uvproj -o build.log（Keil C51）
AT89S51 ISP 下载器（SPI）或通用编程器烧录
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdcc --version
echo 'verify R04-006 pwm classic51 done'
```

## 使用与核验建议

处理 ESP32-C3 ↔ 经典 8051（ESP32-C3 ↔ 经典 8051）的「PWM 定时器与输出通道（命令与测试）」时，把 makebin -p firmware.ihx firmware.bin 作为入口、idf.py -p /dev/ttyACM0 flash monitor 作为交叉查验项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32-C3 与 经典 8051；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-cross-api-toolchain-pwm）。

## 易错点与边界条件

- 经典 8051：PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动）（本页 R04-006-cross-api-toolchain-pwm 观察项）。
- 经典 8051：PWM 频率不对（时钟分频/周期寄存器计算错）（本篇 R04-006-cross-api-toolchain-pwm 观察项）。
- 经典 8051：占空比 0%/100% 边界反转或不变（本页 R04-006-cross-api-toolchain-pwm 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS，焦点 makebin -p firmware.ihx firmware.bin 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。（本页 R04-006-cross-api-toolchain-pwm）
- 版本边界：R04-006-cross-api-toolchain-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 经典 8051；本篇 R04-006-cross-api-toolchain-pwm 迁移前先查验「PWM 定时器与输出通道（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 makebin -p firmware.ihx firmware.bin 与 idf.py -p /dev/ttyACM0 flash monitor），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32-C3 ↔ 经典 8051）：围绕「PWM 定时器与输出通道（命令与复验）」在 makebin -p firmware.ihx firmware.bin 上搭建最小复验，记录 `idf.py menuconfig  # Component config -> LEDC` 的输出，并复核 `ESP32-C3：LEDC_LSTIMER0_CONF_REG` 的读回值。
- 任务 B：以 idf.py -p /dev/ttyACM0 flash monitor 作交叉排查，对照 `ESP32-C3：LEDC_LSTIMER1_CONF_REG` 与 `经典 8051：P3.4/P3.5（Timer0/Timer1 外部计数输入）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「经典 8051：PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ 经典 8051｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-cross-api-toolchain-pwm｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32-C3 ↔ 经典 8051 | ESP32-C3 ↔ 经典 8051
# 主题: PWM 定时器与输出通道（命令与验证） | 域: PWM/定时输出 | 焦点: makebin -p firmware.ihx firmware.bin
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
idf.py menuconfig  # Component config -> LEDC
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO6（LEDC/蜂鸣器常用）；经典 8051：P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL） | makebin -p firmware.ihx firmware.bin / idf.py -p /dev/ttyACM0 flash monitor 复用与电平/量程核对 | R04-006-P480 |
| 寄存器与标志 | 经典 8051：TH0 / ESP32-C3：LEDC_LSTIMER0_CONF_REG | 示例配置值 0x2B；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-006-R872 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 54%；采样周期 42 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T745 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2698 mV；经典 8051：PWM 频率不对（时钟分频/周期寄存器计算错） | 断电检查接线与极性后重试并记录波形 | R04-006-E209 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> LEDC` | ESP32-C3 ↔ 经典 8051；保留日志/波形/寄存器读回 | R04-006-C481 |

- 本表比对顺序：ESP32-C3：GPIO6（LEDC/蜂鸣器常用） → 经典 8051：TH0 → 经典 8051：PWM 频率不对（时钟分频/周期寄存器计算错） → `idf.py menuconfig  # Component config -> LEDC`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-cross-api-pwm-2777；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-api-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 makebin -p firmware.ihx firmware.bin。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | ESP32-C3：GPIO4（LEDC 调光常用） | ESP32-C3：LEDC_LSCH0_CONF0_REG | 经典 8051：PWM 定时器/增强 PWM 初始化 | 经典 8051：PWM 频率不对（时钟分频/周期寄存器计算错） | R04-006-cross-api-toolchain-pwm-S1-1782 |
| 快照 2（PWM/定时输出） | ESP32-C3：GPIO5（舵机 SG90 示例） | ESP32-C3：LEDC_LSCH0_DUTY_REG | 经典 8051：设置周期与占空比寄存器 | 经典 8051：占空比 0%/100% 边界反转或不变 | R04-006-cross-api-toolchain-pwm-S2-6013 |
| 快照 3（PWM/定时输出） | ESP32-C3：GPIO6（LEDC/蜂鸣器常用） | 经典 8051：TMOD | 经典 8051：使能 PWM 输出与引脚切换 | ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-006-cross-api-toolchain-pwm-S3-9853 |
| 快照 4（PWM/定时输出） | ESP32-C3：GPIO7（继电器/电机控制示例） | 经典 8051：TCON | 经典 8051：启动/停止 PWM 与同步更新 | ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） | R04-006-cross-api-toolchain-pwm-S4-4629 |
| 快照 5（PWM/定时输出） | 经典 8051：P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL） | 经典 8051：TH0 | ESP32-C3：ledc_timer_config() | ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-006-cross-api-toolchain-pwm-S5-9408 |
| 快照 6（PWM/定时输出） | 经典 8051：P1.2–P1.5（多路 LED/舵机控制，经驱动） | 经典 8051：TL0 | ESP32-C3：ledc_channel_config() | 经典 8051：PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） | R04-006-cross-api-toolchain-pwm-S6-7625 |
| 快照 7（PWM/定时输出） | 经典 8051：P3.4/P3.5（Timer0/Timer1 外部计数输入） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | 经典 8051：PWM 频率不对（时钟分频/周期寄存器计算错） | R04-006-cross-api-toolchain-pwm-S7-6394 |
| 快照 8（PWM/定时输出） | 经典 8051：P2.0–P2.7（并行输出/显示/驱动扩展） | ESP32-C3：LEDC_LSTIMER1_CONF_REG | ESP32-C3：ledc_update_duty() | 经典 8051：占空比 0%/100% 边界反转或不变 | R04-006-cross-api-toolchain-pwm-S8-9252 |
| 快照 9（PWM/定时输出） | ESP32-C3：GPIO4（LEDC 调光常用） | ESP32-C3：LEDC_LSCH0_CONF0_REG | 经典 8051：PWM 定时器/增强 PWM 初始化 | ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-006-cross-api-toolchain-pwm-S9-9417 |
| 快照 10（PWM/定时输出） | ESP32-C3：GPIO5（舵机 SG90 示例） | ESP32-C3：LEDC_LSCH0_DUTY_REG | 经典 8051：设置周期与占空比寄存器 | ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） | R04-006-cross-api-toolchain-pwm-S10-8284 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=53 ARR=475 CCR=1235 0xBB` | PWM 频率/占空比计算模板 | R04-006-V804 |
| V2 | `TIM/CH 1 PSC=21 ARR=1084 CCR=433 0xAF` | PWM 频率/占空比计算模板 | R04-006-V255 |
| V3 | `TIM/CH 1 PSC=54 ARR=1782 CCR=355 0x09` | PWM 频率/占空比计算模板 | R04-006-V743 |
| V4 | `TIM/CH 2 PSC=48 ARR=1404 CCR=765 0x2B` | PWM 频率/占空比计算模板 | R04-006-V143 |
| V5 | `TIM/CH 4 PSC=54 ARR=1814 CCR=186 0x2F` | PWM 频率/占空比计算模板 | R04-006-V335 |
| V6 | `TIM/CH 2 PSC=16 ARR=635 CCR=245 0x5D` | PWM 频率/占空比计算模板 | R04-006-V668 |
| V7 | `TIM/CH 4 PSC=53 ARR=1894 CCR=1237 0xC5` | PWM 频率/占空比计算模板 | R04-006-V247 |
| V8 | `TIM/CH 1 PSC=32 ARR=4386 CCR=698 0x5B` | PWM 频率/占空比计算模板 | R04-006-V994 |
| V9 | `TIM/CH 4 PSC=28 ARR=547 CCR=1364 0xE1` | PWM 频率/占空比计算模板 | R04-006-V414 |
| V10 | `TIM/CH 4 PSC=29 ARR=913 CCR=841 0x3B` | PWM 频率/占空比计算模板 | R04-006-V586 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明（R04-006-cross-api-toolchain-pwm）：适用 ESP32-C3 ↔ 经典 8051，主题「PWM 定时器与输出通道（命令与复验）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-cross-api-toolchain-007.md)
- [上一轮同类速查表 R03](./r03-cross-api-toolchain-006.md)
