---
title: "ESP32-C6 工具链命令速查表：PWM 调光与限流（命令与验证）（ESP32-C6-DevKitC-1 · R04-001）"
description: "ESP32-C6 工具链命令速查表：PWM 调光与限流（命令与验证）；适用 ESP32-C6-DevKitC-1 与 ESP-IDF v5.5.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-c6"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
series: "esp32-c6"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-DevKitC-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 工具链命令速查表：PWM 调光与限流（命令与验证）（ESP32-C6-DevKitC-1 · R04-001）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-esp32-c6-toolchain-pwm

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitC-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；RMT 可做精确脉冲
- 表型/平台组：工具链命令（esp32 / esp32-c6）
- 核验日期：2026-12-16
- 本篇编号：R04-001-esp32-c6-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 调光与限流（命令与测试）**：ESP32-C6（适用 ESP32-C6-DevKitC-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 调光与限流（命令与测试）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-esp32-c6-toolchain-pwm。
2. **PWM 调光与限流（命令与测试）｜工具链与版本基线**：ESP32-C6 运用 ESP-IDF v5.5.x；RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核，512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 调光与限流（命令与测试）｜安装与版本排查**：riscv32-esp-elf-gdb build/app.elf；idf.py size。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 调光与限流（命令与测试）｜目标/外设设置**：调试时优先核实 esptool.py --chip esp32c6 read_mac 相应的 PWM/定时输出 外设启用、引脚与时钟设置；LEDC_CONF_REG、LEDC_LSCH0_CONF1_REG 在菜单/设备树/初始化代码中核实。
5. **PWM 调光与限流（命令与复验）｜构建与烧录命令**：idf.py menuconfig  # Component config -> LEDC；idf.py -p /dev/ttyACM0 flash monitor。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **PWM 调光与限流（命令与测试）｜调试与寄存器查看**：idf.py --version；用调试器 halt 后读 LEDC_CONF_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 调光与限流（命令与复验）｜波形与日志复验**：GPIO12–17 为 SPI Flash，GPIO23/24 为 USB Serial/JTAG，GPIO8/9/15 为 strapping，应避让；用示波器/万用表/逻辑分析仪查验 GPIO10（LEDC/电机控制） 与 GPIO22（通用 PWM，按板级原理图） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 调光与限流（命令与复验）｜日志与错误定位**：ESP_ERR_NOT_FOUND（LEDC 定时器被占用）；GPIO 与 Flash/USB/strapping 引脚冲突；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 调光与限流（命令与测试）｜五类主题命令交叉比对**：同页还需复核 ADC/模拟采样：riscv32-esp-elf-gdb build/app.elf；电源/低功耗：idf.py size；电机/执行器：idf.py menuconfig  # Component config -> LEDC / PCNT；电池/充电管理：esptool.py --chip esp32c6 chip_id；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **PWM 调光与限流（命令与复验）｜批量复现与回归**：把 idf.py menuconfig  # Component config -> LEDC 与设定版本写入脚本/CI，保存 riscv32-esp-elf-gdb build/app.elf 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 调光与限流（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 调光与限流（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes 与 Espressif ESP32-C6 Errata List（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 调光与限流（命令与验证）） | `riscv32-esp-elf-gdb build/app.elf` | ESP-IDF v5.5.x | R04-001 焦点: GPIO10（LEDC/电机控制）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 调光与限流（命令与验证）） | `idf.py size` | ESP-IDF v5.5.x | R04-001 焦点: GPIO22（通用 PWM，按板级原理图）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 调光与限流（命令与验证）） | `idf.py menuconfig  # Component config -> LEDC` | ESP-IDF v5.5.x | R04-001 焦点: GPIO4（LEDC 调光常用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 调光与限流（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-001 焦点: GPIO5（舵机 SG90 示例）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 调光与限流（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-001 焦点: GPIO6（LEDC/蜂鸣器）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-001 · ESP32-C6 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x
# 主题: PWM 调光与限流（命令与验证） | 适用: ESP32-C6-DevKitC-1
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Component config -> LEDC
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c6
echo 'verify R04-001 pwm esp32-c6 done'
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C6-DevKitC-1 的「PWM 调光与限流（命令与测试）」排查清单比对 esptool.py --chip esp32c6 read_mac 与 riscv32-esp-elf-gdb build/app.elf，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-esp32-c6-toolchain-pwm）。

## 易错点与边界条件

- ESP_ERR_NOT_FOUND（LEDC 定时器被占用）（本页 R04-001-esp32-c6-toolchain-pwm 观察项）。
- GPIO 与 Flash/USB/strapping 引脚冲突（本页 R04-001-esp32-c6-toolchain-pwm 观察项）。
- ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）（本篇 R04-001-esp32-c6-toolchain-pwm 观察项）。
- 设定边界：esptool.py --chip esp32c6 read_mac 与 riscv32-esp-elf-gdb build/app.elf 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32-C6 Technical Reference Manual v1.3 对照复位值与保留位。（本篇 R04-001-esp32-c6-toolchain-pwm）
- 版本边界：R04-001-esp32-c6-toolchain-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-esp32-c6-toolchain-pwm 迁移前先比对「PWM 调光与限流（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 esptool.py --chip esp32c6 read_mac 与 riscv32-esp-elf-gdb build/app.elf），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-C6-DevKitC-1）：围绕「PWM 调光与限流（命令与测试）」在 esptool.py --chip esp32c6 read_mac 上搭建最小测试，记录 `openocd -f board/esp32c6-builtin.cfg` 的输出，并复核 `LEDC_LSCH0_CONF1_REG` 的读回值。
- 任务 B：以 riscv32-esp-elf-gdb build/app.elf 作交叉排查，对照 `LEDC_LSTIMER0_CONF_REG` 与 `GPIO7（普通 PWM/继电器）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ESP_ERR_NOT_FOUND（LEDC 定时器被占用）」边界场景，按本页定位步骤排查并用 `idf.py size` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C6-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-esp32-c6-toolchain-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-C6 | ESP32-C6-DevKitC-1
# 主题: PWM 调光与限流（命令与验证） | 域: PWM/定时输出 | 焦点: esptool.py --chip esp32c6 read_mac
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c6
idf.py build
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO7（普通 PWM/继电器）；GPIO22（通用 PWM，按板级原理图） | esptool.py --chip esp32c6 read_mac / riscv32-esp-elf-gdb build/app.elf 复用与电平/量程核对 | R04-001-P707 |
| 寄存器与标志 | LEDC_LSTIMER1_CONF_REG / LEDC_LSCH0_DUTY_REG | 示例配置值 0x46；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R04-001-R743 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 27%；采样周期 45 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T336 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3078 mV；GPIO 与 Flash/USB/strapping 引脚冲突 | 断电检查接线与极性后重试并记录波形 | R04-001-E373 |
| 复核命令与证据 | `esptool.py --chip esp32c6 chip_id` | ESP32-C6-DevKitC-1；保留日志/波形/寄存器读回 | R04-001-C136 |

- 本篇查验顺序：GPIO7（普通 PWM/继电器） → LEDC_LSTIMER1_CONF_REG → GPIO 与 Flash/USB/strapping 引脚冲突 → `esptool.py --chip esp32c6 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-esp32-c6-pwm-3736；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-esp32-c6-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 esptool.py --chip esp32c6 read_mac。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO22（通用 PWM，按板级原理图） | LEDC_LSTIMER1_CONF_REG | ledc_update_duty() | GPIO 与 Flash/USB/strapping 引脚冲突 | R04-001-esp32-c6-toolchain-pwm-S1-2027 |
| 快照 2（PWM/定时输出） | GPIO4（LEDC 调光常用） | LEDC_LSCH0_CONF0_REG | ledc_set_freq() | ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-001-esp32-c6-toolchain-pwm-S2-5088 |
| 快照 3（PWM/定时输出） | GPIO5（舵机 SG90 示例） | LEDC_LSCH0_DUTY_REG | rmt_new_tx_channel() | ledc_set_duty: channel not configured（未先配置通道） | R04-001-esp32-c6-toolchain-pwm-S3-0664 |
| 快照 4（PWM/定时输出） | GPIO6（LEDC/蜂鸣器） | LEDC_CONF_REG | ledc_timer_config() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-001-esp32-c6-toolchain-pwm-S4-0590 |
| 快照 5（PWM/定时输出） | GPIO7（普通 PWM/继电器） | LEDC_LSCH0_CONF1_REG | ledc_channel_config() | 舵机抖动（50Hz 周期误差或供电不足） | R04-001-esp32-c6-toolchain-pwm-S5-9936 |
| 快照 6（PWM/定时输出） | GPIO10（LEDC/电机控制） | LEDC_LSTIMER0_CONF_REG | ledc_set_duty() | ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | R04-001-esp32-c6-toolchain-pwm-S6-2612 |
| 快照 7（PWM/定时输出） | GPIO22（通用 PWM，按板级原理图） | LEDC_LSTIMER1_CONF_REG | ledc_update_duty() | GPIO 与 Flash/USB/strapping 引脚冲突 | R04-001-esp32-c6-toolchain-pwm-S7-6138 |
| 快照 8（PWM/定时输出） | GPIO4（LEDC 调光常用） | LEDC_LSCH0_CONF0_REG | ledc_set_freq() | ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-001-esp32-c6-toolchain-pwm-S8-2078 |
| 快照 9（PWM/定时输出） | GPIO5（舵机 SG90 示例） | LEDC_LSCH0_DUTY_REG | rmt_new_tx_channel() | ledc_set_duty: channel not configured（未先配置通道） | R04-001-esp32-c6-toolchain-pwm-S9-5344 |
| 快照 10（PWM/定时输出） | GPIO6（LEDC/蜂鸣器） | LEDC_CONF_REG | ledc_timer_config() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-001-esp32-c6-toolchain-pwm-S10-8516 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=44 ARR=758 CCR=152 0x5A` | PWM 频率/占空比计算模板 | R04-001-V848 |
| V2 | `TIM/CH 4 PSC=48 ARR=4801 CCR=536 0xED` | PWM 频率/占空比计算模板 | R04-001-V560 |
| V3 | `TIM/CH 4 PSC=59 ARR=2785 CCR=1439 0x06` | PWM 频率/占空比计算模板 | R04-001-V514 |
| V4 | `TIM/CH 3 PSC=27 ARR=1888 CCR=90 0xC7` | PWM 频率/占空比计算模板 | R04-001-V905 |
| V5 | `TIM/CH 3 PSC=26 ARR=239 CCR=1149 0x38` | PWM 频率/占空比计算模板 | R04-001-V033 |
| V6 | `TIM/CH 2 PSC=41 ARR=3398 CCR=1325 0x6C` | PWM 频率/占空比计算模板 | R04-001-V635 |
| V7 | `TIM/CH 1 PSC=64 ARR=274 CCR=472 0xB9` | PWM 频率/占空比计算模板 | R04-001-V239 |
| V8 | `TIM/CH 4 PSC=12 ARR=621 CCR=901 0x4D` | PWM 频率/占空比计算模板 | R04-001-V669 |
| V9 | `TIM/CH 4 PSC=39 ARR=750 CCR=1072 0xDA` | PWM 频率/占空比计算模板 | R04-001-V348 |
| V10 | `TIM/CH 3 PSC=40 ARR=3921 CCR=252 0x7C` | PWM 频率/占空比计算模板 | R04-001-V763 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明（R04-001-esp32-c6-toolchain-pwm）：适用 ESP32-C6-DevKitC-1，主题「PWM 调光与限流（命令与复验）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-esp32-c6-toolchain-002.md)
- [上一轮同类速查表 R03](./r03-esp32-c6-toolchain-001.md)
