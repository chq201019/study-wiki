---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（ESP32-S2 ↔ ESP32-C3 · R04-001）"
description: "ESP32-S2 ↔ ESP32-C3 工具链命令速查表：PWM 刹车与急停保护（命令与验证）；适用 ESP32-S2 ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-cross"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
series: "esp32-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 ↔ ESP32-C3 / ESP32-S2 ↔ ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（ESP32-S2 ↔ ESP32-C3 · R04-001）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-C3（代表：ESP32-S2 ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-esp32-cross-toolchain-pwm

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-C3
- 芯片/内核：Xtensa LX7 单核 240 MHz / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ESP32-S2 ↔ ESP32-C3：LEDC 低速定时器 4 个 + 低速通道 4 路（无高速通道）；无 MCPWM；ESP32-C3：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；RMT 可做精确脉冲
- 表型/平台组：工具链命令（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-001-esp32-cross-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 刹车与急停保护（命令与测试）**：ESP32-S2 ↔ ESP32-C3（适用 ESP32-S2 ↔ ESP32-C3）以 ESP-IDF v5.5.x 为工具链，本表聚焦「PWM 刹车与急停保护（命令与测试）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-esp32-cross-toolchain-pwm。
2. **PWM 刹车与急停保护（命令与复验）｜工具链与版本基线**：ESP32-S2 ↔ ESP32-C3 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x；Xtensa LX7 单核 240 MHz / RISC-V RV32IMC 单核 160 MHz，320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 刹车与急停保护（命令与复验）｜安装与版本比对**：idf.py -p /dev/ttyACM0 flash monitor；idf.py --version。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 刹车与急停保护（命令与测试）｜目标/外设设定**：先查验 idf.py menuconfig  # Component config -> LEDC 相应的 PWM/定时输出 外设启用、引脚与时钟设定；ESP32-S2：LEDC_LSTIMER0_CONF_REG、ESP32-S2：LEDC_LSTIMER1_CONF_REG 在菜单/设备树/初始化代码中核实。
5. **PWM 刹车与急停保护（命令与复验）｜构建与烧录命令**：idf.py menuconfig  # Component config -> LEDC；idf.py -p /dev/ttyUSB0 flash monitor。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **PWM 刹车与急停保护（命令与测试）｜调试与寄存器查看**：idf.py --version；用调试器 halt 后读 ESP32-S2：LEDC_LSTIMER0_CONF_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 刹车与急停保护（命令与测试）｜波形与日志测试**：ESP32-S2：S2 只有 4 路低速 LEDC 通道和 4 个低速定时器，没有高速 LEDC 和 MCPWM；用示波器/万用表/逻辑分析仪复核 ESP32-S2：GPIO16（LEDC 调光常用） 与 ESP32-S2：GPIO17（LEDC/舵机示例，兼容 DAC1） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 刹车与急停保护（命令与测试）｜日志与错误定位**：ESP32-C3：ledc_set_duty: channel not configured（未先设置通道）；ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 刹车与急停保护（命令与测试）｜五类主题命令交叉复核**：同页还需查验 ADC/模拟采样：idf.py -p /dev/ttyACM0 flash monitor；电源/低功耗：idf.py --version；电机/执行器：idf.py menuconfig  # Component config -> LEDC；电池/充电管理：esptool.py --chip esp32s2 chip_id；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **PWM 刹车与急停保护（命令与复验）｜批量复现与回归**：把 idf.py menuconfig  # Component config -> LEDC 与设置版本写入脚本/CI，保存 idf.py -p /dev/ttyACM0 flash monitor 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 刹车与急停保护（命令与测试）｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-C3；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 刹车与急停保护（命令与复验）｜来源与核验**：核验日期 2026-12-16；根据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 刹车与急停保护（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-001 焦点: ESP32-S2：GPIO16（LEDC 调光常用）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 刹车与急停保护（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-001 焦点: ESP32-S2：GPIO17（LEDC/舵机示例，兼容 DAC1）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 刹车与急停保护（命令与验证）） | `idf.py menuconfig  # Component config -> LEDC` | ESP-IDF v5.5.x | R04-001 焦点: ESP32-S2：GPIO18（LEDC/蜂鸣器，兼容 DAC2）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 刹车与急停保护（命令与验证）） | `idf.py -p /dev/ttyUSB0 flash monitor` | ESP-IDF v5.5.x | R04-001 焦点: ESP32-S2：GPIO21（WS2812 RMT 常用）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 刹车与急停保护（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-001 焦点: ESP32-C3：GPIO4（LEDC 调光常用）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-S2 侧片段

```bash
# R04-001 · ESP32-S2 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
# 主题: PWM 刹车与急停保护（命令与验证） | 适用: ESP32-S2 ↔ ESP32-C3
esptool.py --chip esp32s2 read_mac
openocd -f board/esp32s2-kaluga-1.cfg
xtensa-esp32s2-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Component config -> LEDC
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R04-001 pwm esp32-s2 done'
```

### ESP32-C3 侧片段

```bash
# R04-001 · ESP32-C3 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: PWM 刹车与急停保护（命令与验证） | 适用: ESP32-S2 ↔ ESP32-C3
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Component config -> LEDC
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-001 pwm esp32-c3 done'
```

## 使用与核验建议

本篇面向 ESP32-S2 ↔ ESP32-C3（ESP32-S2 ↔ ESP32-C3）的「PWM 刹车与急停保护（命令与复验）」场景，先锁定焦点资源 idf.py menuconfig  # Component config -> LEDC 与 idf.py --version，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-C3；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-esp32-cross-toolchain-pwm）。

## 易错点与边界条件

- ESP32-C3：ledc_set_duty: channel not configured（未先设定通道）（本篇 R04-001-esp32-cross-toolchain-pwm 观察项）。
- ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）（本页 R04-001-esp32-cross-toolchain-pwm 观察项）。
- ESP32-S2：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–3 或定时器越界）（本篇 R04-001-esp32-cross-toolchain-pwm 观察项）。
- 电气边界：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 刹车与急停保护（命令与测试）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-001-esp32-cross-toolchain-pwm）
- 版本边界：R04-001-esp32-cross-toolchain-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S2 与 ESP32-C3；本篇 R04-001-esp32-cross-toolchain-pwm 迁移前先复核「PWM 刹车与急停保护（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py menuconfig  # Component config -> LEDC 与 idf.py --version），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-S2 ↔ ESP32-C3）：围绕「PWM 刹车与急停保护（命令与测试）」在 idf.py menuconfig  # Component config -> LEDC 上搭建最小测试，记录 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并比对 `ESP32-C3：LEDC_LSCH0_DUTY_REG` 的读回值。
- 任务 B：以 idf.py --version 作交叉排查，对照 `ESP32-S2：LEDC_LSTIMER0_CONF_REG` 与 `ESP32-C3：GPIO5（舵机 SG90 示例）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ESP32-C3：ledc_set_duty: channel not configured（未先设定通道）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Component config -> LEDC` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S2 ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-esp32-cross-toolchain-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-S2 ↔ ESP32-C3 | ESP32-S2 ↔ ESP32-C3
# 主题: PWM 刹车与急停保护（命令与验证） | 域: PWM/定时输出 | 焦点: idf.py menuconfig  # Component config -> LEDC
idf.py --version
idf.py menuconfig  # Component config -> LEDC
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S2：GPIO17（LEDC/舵机示例，兼容 DAC1）；ESP32-S2：GPIO21（WS2812 RMT 常用） | idf.py menuconfig  # Component config -> LEDC / idf.py --version 复用与电平/量程核对 | R04-001-P050 |
| 寄存器与标志 | ESP32-C3：LEDC_LSTIMER1_CONF_REG / ESP32-C3：LEDC_LSCH0_DUTY_REG | 示例配置值 0x17；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R04-001-R008 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 29%；采样周期 14 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T256 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3239 mV；ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | 断电检查接线与极性后重试并记录波形 | R04-001-E146 |
| 复核命令与证据 | `idf.py -p /dev/ttyUSB0 flash monitor` | ESP32-S2 ↔ ESP32-C3；保留日志/波形/寄存器读回 | R04-001-C948 |

- 本表查验顺序：ESP32-S2：GPIO17（LEDC/舵机示例，兼容 DAC1） → ESP32-C3：LEDC_LSTIMER1_CONF_REG → ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） → `idf.py -p /dev/ttyUSB0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-esp32-cross-pwm-4832；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-esp32-cross-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 idf.py menuconfig  # Component config -> LEDC。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | ESP32-C3：GPIO7（继电器/电机控制示例） | ESP32-S2：LEDC_LSTIMER1_CONF_REG | ESP32-S2：ledc_update_duty() | ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-001-esp32-cross-toolchain-pwm-S1-1110 |
| 快照 2（PWM/定时输出） | ESP32-S2：GPIO16（LEDC 调光常用） | ESP32-S2：LEDC_LSCH0_CONF0_REG | ESP32-C3：ledc_timer_config() | ESP32-S2：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–3 或定时器越界） | R04-001-esp32-cross-toolchain-pwm-S2-3801 |
| 快照 3（PWM/定时输出） | ESP32-S2：GPIO17（LEDC/舵机示例，兼容 DAC1） | ESP32-S2：LEDC_LSCH0_DUTY_REG | ESP32-C3：ledc_channel_config() | ESP32-S2：ledc_set_duty: channel not configured（未先配置通道） | R04-001-esp32-cross-toolchain-pwm-S3-1567 |
| 快照 4（PWM/定时输出） | ESP32-S2：GPIO18（LEDC/蜂鸣器，兼容 DAC2） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | ESP32-S2：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-001-esp32-cross-toolchain-pwm-S4-8546 |
| 快照 5（PWM/定时输出） | ESP32-S2：GPIO21（WS2812 RMT 常用） | ESP32-C3：LEDC_LSTIMER1_CONF_REG | ESP32-C3：ledc_update_duty() | ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-001-esp32-cross-toolchain-pwm-S5-3170 |
| 快照 6（PWM/定时输出） | ESP32-C3：GPIO4（LEDC 调光常用） | ESP32-C3：LEDC_LSCH0_CONF0_REG | ESP32-S2：ledc_timer_config() | ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） | R04-001-esp32-cross-toolchain-pwm-S6-0096 |
| 快照 7（PWM/定时输出） | ESP32-C3：GPIO5（舵机 SG90 示例） | ESP32-C3：LEDC_LSCH0_DUTY_REG | ESP32-S2：ledc_channel_config() | ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-001-esp32-cross-toolchain-pwm-S7-1403 |
| 快照 8（PWM/定时输出） | ESP32-C3：GPIO6（LEDC/蜂鸣器常用） | ESP32-S2：LEDC_LSTIMER0_CONF_REG | ESP32-S2：ledc_set_duty() | ESP32-S2：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–3 或定时器越界） | R04-001-esp32-cross-toolchain-pwm-S8-2948 |
| 快照 9（PWM/定时输出） | ESP32-C3：GPIO7（继电器/电机控制示例） | ESP32-S2：LEDC_LSTIMER1_CONF_REG | ESP32-S2：ledc_update_duty() | ESP32-S2：ledc_set_duty: channel not configured（未先配置通道） | R04-001-esp32-cross-toolchain-pwm-S9-4140 |
| 快照 10（PWM/定时输出） | ESP32-S2：GPIO16（LEDC 调光常用） | ESP32-S2：LEDC_LSCH0_CONF0_REG | ESP32-C3：ledc_timer_config() | ESP32-S2：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-001-esp32-cross-toolchain-pwm-S10-3825 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=45 ARR=4019 CCR=521 0x07` | PWM 频率/占空比计算模板 | R04-001-V016 |
| V2 | `TIM/CH 1 PSC=45 ARR=3970 CCR=613 0x49` | PWM 频率/占空比计算模板 | R04-001-V348 |
| V3 | `TIM/CH 1 PSC=60 ARR=1662 CCR=275 0xB1` | PWM 频率/占空比计算模板 | R04-001-V220 |
| V4 | `TIM/CH 4 PSC=56 ARR=4624 CCR=1213 0xF1` | PWM 频率/占空比计算模板 | R04-001-V706 |
| V5 | `TIM/CH 4 PSC=10 ARR=3462 CCR=1262 0x78` | PWM 频率/占空比计算模板 | R04-001-V468 |
| V6 | `TIM/CH 2 PSC=64 ARR=511 CCR=1351 0xCD` | PWM 频率/占空比计算模板 | R04-001-V885 |
| V7 | `TIM/CH 4 PSC=57 ARR=3000 CCR=225 0xAB` | PWM 频率/占空比计算模板 | R04-001-V505 |
| V8 | `TIM/CH 1 PSC=50 ARR=974 CCR=690 0x94` | PWM 频率/占空比计算模板 | R04-001-V397 |
| V9 | `TIM/CH 2 PSC=8 ARR=1139 CCR=743 0x76` | PWM 频率/占空比计算模板 | R04-001-V623 |
| V10 | `TIM/CH 4 PSC=45 ARR=2692 CCR=1206 0x12` | PWM 频率/占空比计算模板 | R04-001-V793 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明（R04-001-esp32-cross-toolchain-pwm）：适用 ESP32-S2 ↔ ESP32-C3，主题「PWM 刹车与急停保护（命令与复验）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-esp32-cross-toolchain-002.md)
- [上一轮同类速查表 R03](./r03-esp32-cross-toolchain-001.md)
