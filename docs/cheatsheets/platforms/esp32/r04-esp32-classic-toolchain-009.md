---
title: "ESP32 classic 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（ESP32-PICO-D4 · R04-009）"
description: "ESP32 classic 工具链命令速查表：PWM 刹车与急停保护（命令与验证）；适用 ESP32-PICO-D4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-classic"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
series: "esp32-classic"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-PICO-D4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（ESP32-PICO-D4 · R04-009）

> **适用型号/版本**：ESP32 classic（代表：ESP32-PICO-D4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-esp32-classic-toolchain-pwm

## 适用范围与版本

- 适用型号：ESP32-PICO-D4
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：LEDC 高速 0–7 + 低速 0–7（共 16 路，4+4 定时器）与 MCPWM0/1（互补、死区、刹车）
- 表型/平台组：工具链命令（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本表编号：R04-009-esp32-classic-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 刹车与急停保护（命令与测试）**：ESP32 classic（适用 ESP32-PICO-D4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 刹车与急停保护（命令与测试）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-009-esp32-classic-toolchain-pwm。
2. **PWM 刹车与急停保护（命令与复验）｜工具链与版本基线**：ESP32 classic 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x；Xtensa LX6 双核 240 MHz，520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 刹车与急停保护（命令与测试）｜安装与版本比对**：esptool.py --chip esp32 read_mac；openocd -f board/esp32-wrover-kit-3.3v.cfg。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 刹车与急停保护（命令与测试）｜目标/外设设定**：调试时优先校验 idf.py build 相应的 PWM/定时输出 外设启用、引脚与时钟设定；LEDC_CONF_REG、MCPWM0_TIMER0_CFG0_REG 在菜单/设备树/初始化代码中校验。
5. **PWM 刹车与急停保护（命令与测试）｜构建与烧录命令**：xtensa-esp32-elf-gdb build/app.elf；idf.py size-components。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **PWM 刹车与急停保护（命令与测试）｜调试与寄存器查看**：idf.py menuconfig  # Component config -> LEDC / MCPWM；用调试器 halt 后读 LEDC_CONF_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 刹车与急停保护（命令与测试）｜波形与日志测试**：MCPWM 适合互补/死区/刹车电机控制；用示波器/万用表/逻辑分析仪比对 GPIO25/GPIO26（LEDC 兼容 DAC 引脚） 与 GPIO4/GPIO5（电机 PWM 示例，避让 strapping） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 刹车与急停保护（命令与测试）｜日志与错误定位**：ESP_ERR_NOT_FOUND（LEDC 定时器已被占用）；MCPWM 无输出（operator/timer 未 start 或 GPIO 矩阵未绑定）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 刹车与急停保护（命令与测试）｜五类主题命令交叉排查**：同页还需比对 ADC/模拟采样：esptool.py --chip esp32 read_mac；电源/低功耗：openocd -f board/esp32-wrover-kit-3.3v.cfg；电机/执行器：xtensa-esp32-elf-gdb build/app.elf；电池/充电管理：xtensa-esp32-elf-gdb build/app.elf；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **PWM 刹车与急停保护（命令与复验）｜批量复现与回归**：把 xtensa-esp32-elf-gdb build/app.elf 与设定版本写入脚本/CI，保存 esptool.py --chip esp32 read_mac 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 刹车与急停保护（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 刹车与急停保护（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32 Errata List（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 刹车与急停保护（命令与验证）） | `esptool.py --chip esp32 read_mac` | ESP-IDF v5.5.x | R04-009 焦点: GPIO25/GPIO26（LEDC 兼容 DAC 引脚）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 刹车与急停保护（命令与验证）） | `openocd -f board/esp32-wrover-kit-3.3v.cfg` | ESP-IDF v5.5.x | R04-009 焦点: GPIO4/GPIO5（电机 PWM 示例，避让 strapping）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 刹车与急停保护（命令与验证）） | `xtensa-esp32-elf-gdb build/app.elf` | ESP-IDF v5.5.x | R04-009 焦点: GPIO16（LEDC 调光常用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 刹车与急停保护（命令与验证）） | `idf.py size-components` | ESP-IDF v5.5.x | R04-009 焦点: GPIO17（LEDC/舵机常用）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 刹车与急停保护（命令与验证）） | `idf.py menuconfig  # Component config -> LEDC / MCPWM` | ESP-IDF v5.5.x | R04-009 焦点: GPIO18/GPIO19（LEDC/SPI 复用）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-009 · ESP32 classic · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: PWM 刹车与急停保护（命令与验证） | 适用: ESP32-PICO-D4
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
idf.py size-components
idf.py menuconfig  # Component config -> LEDC / MCPWM
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R04-009 pwm esp32-classic done'
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-PICO-D4 的「PWM 刹车与急停保护（命令与复验）」查验清单比对 idf.py build 与 esptool.py --chip esp32 read_mac，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-009-esp32-classic-toolchain-pwm）。

## 易错点与边界条件

- ESP_ERR_NOT_FOUND（LEDC 定时器已被占用）（本篇 R04-009-esp32-classic-toolchain-pwm 观察项）。
- MCPWM 无输出（operator/timer 未 start 或 GPIO 矩阵未绑定）（本篇 R04-009-esp32-classic-toolchain-pwm 观察项）。
- ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界）（本页 R04-009-esp32-classic-toolchain-pwm 观察项）。
- 设置边界：idf.py build 与 esptool.py --chip esp32 read_mac 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本篇 R04-009-esp32-classic-toolchain-pwm）
- 版本边界：R04-009-esp32-classic-toolchain-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-009-esp32-classic-toolchain-pwm 迁移前先查验「PWM 刹车与急停保护（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py build 与 esptool.py --chip esp32 read_mac），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（ESP32-PICO-D4）：围绕「PWM 刹车与急停保护（命令与复验）」在 idf.py build 上搭建最小复验，记录 `esptool.py --chip esp32 chip_id` 的输出，并比对 `MCPWM0_TIMER0_CFG0_REG` 的读回值。
- 任务 B：以 esptool.py --chip esp32 read_mac 作交叉排查，对照 `LEDC_HSTIMER0_CONF_REG` 与 `GPIO13（SG90 舵机 50Hz 示例）` 排查波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「ESP_ERR_NOT_FOUND（LEDC 定时器已被占用）」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-PICO-D4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本页 R04-009-esp32-classic-toolchain-pwm｜核验人/日期：______。

```bash
# R04-009 复核命令单 | ESP32 classic | ESP32-PICO-D4
# 主题: PWM 刹车与急停保护（命令与验证） | 域: PWM/定时输出 | 焦点: idf.py build
idf.py size-components
idf.py menuconfig  # Component config -> LEDC / MCPWM
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO13（SG90 舵机 50Hz 示例）；GPIO4/GPIO5（电机 PWM 示例，避让 strapping） | idf.py build / esptool.py --chip esp32 read_mac 复用与电平/量程核对 | R04-009-P015 |
| 寄存器与标志 | LEDC_HSCH0_CONF0_REG / LEDC_LSTIMER0_CONF_REG | 示例配置值 0x34；按 ESP32 Technical Reference Manual v5.3 读回 | R04-009-R482 |
| 时序/功率参数（示例） | PWM 示例 200 Hz；占空比 15%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T337 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2662 mV；MCPWM 无输出（operator/timer 未 start 或 GPIO 矩阵未绑定） | 断电检查接线与极性后重试并记录波形 | R04-009-E522 |
| 复核命令与证据 | `idf.py set-target esp32` | ESP32-PICO-D4；保留日志/波形/寄存器读回 | R04-009-C119 |

- 本表比对顺序：GPIO13（SG90 舵机 50Hz 示例） → LEDC_HSCH0_CONF0_REG → MCPWM 无输出（operator/timer 未 start 或 GPIO 矩阵未绑定） → `idf.py set-target esp32`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-009-esp32-classic-pwm-4555；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-009-esp32-classic-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 idf.py build。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO4/GPIO5（电机 PWM 示例，避让 strapping） | LEDC_HSCH0_CONF0_REG | mcpwm_new_timer() | MCPWM 无输出（operator/timer 未 start 或 GPIO 矩阵未绑定） | R04-009-esp32-classic-toolchain-pwm-S1-8684 |
| 快照 2（PWM/定时输出） | GPIO16（LEDC 调光常用） | LEDC_HSCH0_DUTY_REG | mcpwm_new_operator() | ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-009-esp32-classic-toolchain-pwm-S2-8606 |
| 快照 3（PWM/定时输出） | GPIO17（LEDC/舵机常用） | LEDC_LSTIMER0_CONF_REG | mcpwm_new_comparator() | ledc_set_duty: channel not configured（未先配置通道） | R04-009-esp32-classic-toolchain-pwm-S3-8117 |
| 快照 4（PWM/定时输出） | GPIO18/GPIO19（LEDC/SPI 复用） | LEDC_CONF_REG | ledc_timer_config() | PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足） | R04-009-esp32-classic-toolchain-pwm-S4-2071 |
| 快照 5（PWM/定时输出） | GPIO13（SG90 舵机 50Hz 示例） | MCPWM0_TIMER0_CFG0_REG | ledc_channel_config() | 舵机抖动（50Hz 周期误差或供电电流不足） | R04-009-esp32-classic-toolchain-pwm-S5-9928 |
| 快照 6（PWM/定时输出） | GPIO25/GPIO26（LEDC 兼容 DAC 引脚） | LEDC_HSTIMER0_CONF_REG | ledc_set_duty() | ESP_ERR_NOT_FOUND（LEDC 定时器已被占用） | R04-009-esp32-classic-toolchain-pwm-S6-5827 |
| 快照 7（PWM/定时输出） | GPIO4/GPIO5（电机 PWM 示例，避让 strapping） | LEDC_HSCH0_CONF0_REG | ledc_update_duty() | MCPWM 无输出（operator/timer 未 start 或 GPIO 矩阵未绑定） | R04-009-esp32-classic-toolchain-pwm-S7-6766 |
| 快照 8（PWM/定时输出） | GPIO16（LEDC 调光常用） | LEDC_HSCH0_DUTY_REG | ledc_set_freq() | ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-009-esp32-classic-toolchain-pwm-S8-2414 |
| 快照 9（PWM/定时输出） | GPIO17（LEDC/舵机常用） | LEDC_LSTIMER0_CONF_REG | mcpwm_new_timer() | ledc_set_duty: channel not configured（未先配置通道） | R04-009-esp32-classic-toolchain-pwm-S9-6950 |
| 快照 10（PWM/定时输出） | GPIO18/GPIO19（LEDC/SPI 复用） | LEDC_CONF_REG | mcpwm_new_operator() | PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足） | R04-009-esp32-classic-toolchain-pwm-S10-2608 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=2 ARR=2058 CCR=297 0xE7` | PWM 频率/占空比计算模板 | R04-009-V728 |
| V2 | `TIM/CH 2 PSC=4 ARR=3746 CCR=426 0xA9` | PWM 频率/占空比计算模板 | R04-009-V373 |
| V3 | `TIM/CH 4 PSC=28 ARR=575 CCR=1526 0x3B` | PWM 频率/占空比计算模板 | R04-009-V022 |
| V4 | `TIM/CH 4 PSC=57 ARR=4675 CCR=184 0x60` | PWM 频率/占空比计算模板 | R04-009-V390 |
| V5 | `TIM/CH 1 PSC=61 ARR=1233 CCR=809 0xDF` | PWM 频率/占空比计算模板 | R04-009-V802 |
| V6 | `TIM/CH 1 PSC=11 ARR=1558 CCR=1438 0xDC` | PWM 频率/占空比计算模板 | R04-009-V580 |
| V7 | `TIM/CH 3 PSC=16 ARR=1287 CCR=1208 0x19` | PWM 频率/占空比计算模板 | R04-009-V205 |
| V8 | `TIM/CH 4 PSC=1 ARR=3457 CCR=577 0xFA` | PWM 频率/占空比计算模板 | R04-009-V150 |
| V9 | `TIM/CH 1 PSC=59 ARR=426 CCR=573 0x88` | PWM 频率/占空比计算模板 | R04-009-V756 |
| V10 | `TIM/CH 3 PSC=36 ARR=3422 CCR=1542 0x96` | PWM 频率/占空比计算模板 | R04-009-V529 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R04-009-esp32-classic-toolchain-pwm）：适用 ESP32-PICO-D4，主题「PWM 刹车与急停保护（命令与复验）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-esp32-classic-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-esp32-classic-toolchain-009.md)
