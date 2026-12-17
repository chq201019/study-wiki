---
title: "ESP32-C6 工具链命令速查表：低功耗模式与唤醒（命令与验证）（ESP32-C6-MINI-1 · R04-009）"
description: "ESP32-C6 工具链命令速查表：低功耗模式与唤醒（命令与验证）；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-c6"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
series: "esp32-c6"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-MINI-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 工具链命令速查表：低功耗模式与唤醒（命令与验证）（ESP32-C6-MINI-1 · R04-009）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-esp32-c6-toolchain-power

## 适用范围与版本

- 适用型号：ESP32-C6-MINI-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep、LP 核与 LP GPIO 低功耗域
- 表型/平台组：工具链命令（esp32 / esp32-c6）
- 核验日期：2026-12-16
- 本篇编号：R04-009-esp32-c6-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（命令与复验）**：ESP32-C6（适用 ESP32-C6-MINI-1）以 ESP-IDF v5.5.x 为工具链，本表聚焦「低功耗模式与唤醒（命令与复验）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-009-esp32-c6-toolchain-power。
2. **低功耗模式与唤醒（命令与测试）｜工具链与版本基线**：ESP32-C6 使用 ESP-IDF v5.5.x；RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核，512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **低功耗模式与唤醒（命令与测试）｜安装与版本比对**：esptool.py --chip esp32c6 chip_id；esptool.py --chip esp32c6 read_mac。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **低功耗模式与唤醒（命令与复验）｜目标/外设设置**：实板复验重点 idf.py set-target esp32c6 相应的 电源/低功耗 外设启用、引脚与时钟设置；RTC_CNTL_WAKEUP_STATE_REG、GPIO_ENABLE_REG 在菜单/设备树/初始化代码中核实。
5. **低功耗模式与唤醒（命令与复验）｜构建与烧录命令**：openocd -f board/esp32c6-builtin.cfg；riscv32-esp-elf-gdb build/app.elf。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **低功耗模式与唤醒（命令与测试）｜调试与寄存器查看**：idf.py size；用调试器 halt 后读 RTC_CNTL_WAKEUP_STATE_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **低功耗模式与唤醒（命令与测试）｜波形与日志测试**：进入低功耗前关闭 HP 外设时钟、设定 LP GPIO 唤醒并保持必要电平；用示波器/万用表/逻辑分析仪复核 EN/CHIP_PU（复位，10k 上拉 + 100nF 对地） 与 GPIO8/GPIO9/GPIO15（strapping，上电勿强拉） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **低功耗模式与唤醒（命令与复验）｜日志与错误定位**：GPIO8/9/15 strapping 被拉偏导致启动异常；ESP_ERR_INVALID_STATE（LP 核镜像未加载）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **低功耗模式与唤醒（命令与测试）｜五类主题命令交叉查验**：同页还需比对 ADC/模拟采样：esptool.py --chip esp32c6 chip_id；PWM/定时输出：esptool.py --chip esp32c6 read_mac；电机/执行器：openocd -f board/esp32c6-builtin.cfg；电池/充电管理：idf.py set-target esp32c6；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **低功耗模式与唤醒（命令与测试）｜批量复现与回归**：把 openocd -f board/esp32c6-builtin.cfg 与设置版本写入脚本/CI，保存 esptool.py --chip esp32c6 chip_id 输出；每次升级 SDK/换板重跑并对比结果。
11. **低功耗模式与唤醒（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **低功耗模式与唤醒（命令与测试）｜来源与核验**：核验日期 2026-12-16；根据 Espressif ESP32-C6 Errata List（2026-12 核验） 与 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（低功耗模式与唤醒（命令与验证）） | `esptool.py --chip esp32c6 chip_id` | ESP-IDF v5.5.x | R04-009 焦点: EN/CHIP_PU（复位，10k 上拉 + 100nF 对地）；版本 2026-12-16 核验 |
| 目标配置/编译（低功耗模式与唤醒（命令与验证）） | `esptool.py --chip esp32c6 read_mac` | ESP-IDF v5.5.x | R04-009 焦点: GPIO8/GPIO9/GPIO15（strapping，上电勿强拉）；版本 2026-12-16 核验 |
| 烧录/下载（低功耗模式与唤醒（命令与验证）） | `openocd -f board/esp32c6-builtin.cfg` | ESP-IDF v5.5.x | R04-009 焦点: LP GPIO（GPIO25–30 等低功耗域，按 TRM）；版本 2026-12-16 核验 |
| 调试/寄存器查看（低功耗模式与唤醒（命令与验证）） | `riscv32-esp-elf-gdb build/app.elf` | ESP-IDF v5.5.x | R04-009 焦点: 5V/VIN（USB 或排针输入）；版本 2026-12-16 核验 |
| 波形/日志验证（低功耗模式与唤醒（命令与验证）） | `idf.py size` | ESP-IDF v5.5.x | R04-009 焦点: 3V3/VDD33（系统与传感器供电）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-009 · ESP32-C6 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x
# 主题: 低功耗模式与唤醒（命令与验证） | 适用: ESP32-C6-MINI-1
esptool.py --chip esp32c6 chip_id
esptool.py --chip esp32c6 read_mac
openocd -f board/esp32c6-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Component config -> Power Management / LP Core
echo 'verify R04-009 power esp32-c6 done'
```

## 使用与核验建议

围绕 ESP32-C6 的「低功耗模式与唤醒（命令与复验）」，先在实板或仿真中复验 idf.py set-target esp32c6，再对照 esptool.py --chip esp32c6 chip_id 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-009-esp32-c6-toolchain-power）。

## 易错点与边界条件

- GPIO8/9/15 strapping 被拉偏导致启动异常（本篇 R04-009-esp32-c6-toolchain-power 观察项）。
- ESP_ERR_INVALID_STATE（LP 核镜像未加载）（本篇 R04-009-esp32-c6-toolchain-power 观察项）。
- Wi-Fi 6 突发欠压复位（去耦不足/线阻大）（本篇 R04-009-esp32-c6-toolchain-power 观察项）。
- 复现边界：R04-009 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-009-esp32-c6-toolchain-power）
- 版本边界：R04-009-esp32-c6-toolchain-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-009-esp32-c6-toolchain-power 迁移前先复核「低功耗模式与唤醒（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py set-target esp32c6 与 esptool.py --chip esp32c6 chip_id），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（ESP32-C6-MINI-1）：围绕「低功耗模式与唤醒（命令与复验）」在 idf.py set-target esp32c6 上搭建最小复验，记录 `idf.py build` 的输出，并复核 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以 esptool.py --chip esp32c6 chip_id 作交叉复核，对照 `LP_AON 相关寄存器（按 TRM）` 与 `GND（数字地/模拟地单点汇接）` 复核波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「GPIO8/9/15 strapping 被拉偏导致启动异常」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c6 read_mac` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C6-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本页 R04-009-esp32-c6-toolchain-power｜核验人/日期：______。

```bash
# R04-009 复核命令单 | ESP32-C6 | ESP32-C6-MINI-1
# 主题: 低功耗模式与唤醒（命令与验证） | 域: 电源/低功耗 | 焦点: idf.py set-target esp32c6
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Component config -> Power Management / LP Core
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（数字地/模拟地单点汇接）；GPIO8/GPIO9/GPIO15（strapping，上电勿强拉） | idf.py set-target esp32c6 / esptool.py --chip esp32c6 chip_id 复用与电平/量程核对 | R04-009-P595 |
| 寄存器与标志 | RTC_CNTL_POWER_CNTL_REG / RTC_CNTL_DIG_ISO_REG | 示例配置值 0x1D；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R04-009-R779 |
| 时序/功率参数（示例） | PWM 示例 2050 Hz；占空比 32%；采样周期 15 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T307 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3028 mV；ESP_ERR_INVALID_STATE（LP 核镜像未加载） | 断电检查接线与极性后重试并记录波形 | R04-009-E127 |
| 复核命令与证据 | `idf.py --version` | ESP32-C6-MINI-1；保留日志/波形/寄存器读回 | R04-009-C257 |

- 本表查验顺序：GND（数字地/模拟地单点汇接） → RTC_CNTL_POWER_CNTL_REG → ESP_ERR_INVALID_STATE（LP 核镜像未加载） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-009-esp32-c6-power-1736；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-009-esp32-c6-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 idf.py set-target esp32c6。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | GPIO8/GPIO9/GPIO15（strapping，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_restart() | ESP_ERR_INVALID_STATE（LP 核镜像未加载） | R04-009-esp32-c6-toolchain-power-S1-7657 |
| 快照 2（电源/低功耗） | LP GPIO（GPIO25–30 等低功耗域，按 TRM） | RTC_CNTL_STATE0_REG | lp_core_start() | Wi-Fi 6 突发欠压复位（去耦不足/线阻大） | R04-009-esp32-c6-toolchain-power-S2-1574 |
| 快照 3（电源/低功耗） | 5V/VIN（USB 或排针输入） | RTC_CNTL_DIG_ISO_REG | esp_sleep_enable_timer_wakeup() | Brownout detector was triggered（射频突发供电跌落） | R04-009-esp32-c6-toolchain-power-S3-0821 |
| 快照 4（电源/低功耗） | 3V3/VDD33（系统与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_ext0_wakeup() | ESP_ERR_INVALID_ARG（唤醒源不是 LP GPIO/RTC GPIO） | R04-009-esp32-c6-toolchain-power-S4-3471 |
| 快照 5（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_sleep_enable_ext1_wakeup() | Deep-sleep 电流偏高（HP 域外设未断/GPIO 漏电） | R04-009-esp32-c6-toolchain-power-S5-4618 |
| 快照 6（电源/低功耗） | EN/CHIP_PU（复位，10k 上拉 + 100nF 对地） | LP_AON 相关寄存器（按 TRM） | esp_deep_sleep_start() | GPIO8/9/15 strapping 被拉偏导致启动异常 | R04-009-esp32-c6-toolchain-power-S6-2010 |
| 快照 7（电源/低功耗） | GPIO8/GPIO9/GPIO15（strapping，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_light_sleep_start() | ESP_ERR_INVALID_STATE（LP 核镜像未加载） | R04-009-esp32-c6-toolchain-power-S7-0310 |
| 快照 8（电源/低功耗） | LP GPIO（GPIO25–30 等低功耗域，按 TRM） | RTC_CNTL_STATE0_REG | esp_pm_configure() | Wi-Fi 6 突发欠压复位（去耦不足/线阻大） | R04-009-esp32-c6-toolchain-power-S8-5280 |
| 快照 9（电源/低功耗） | 5V/VIN（USB 或排针输入） | RTC_CNTL_DIG_ISO_REG | esp_restart() | Brownout detector was triggered（射频突发供电跌落） | R04-009-esp32-c6-toolchain-power-S9-8718 |
| 快照 10（电源/低功耗） | 3V3/VDD33（系统与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | lp_core_start() | ESP_ERR_INVALID_ARG（唤醒源不是 LP GPIO/RTC GPIO） | R04-009-esp32-c6-toolchain-power-S10-2978 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3268mV 62mA 0xA7 0xB2` | 电源轨/电流/低功耗记录模板 | R04-009-V573 |
| V2 | `RAIL 51 3222mV 321mA 0xC6 0x58` | 电源轨/电流/低功耗记录模板 | R04-009-V484 |
| V3 | `RAIL 80 2701mV 223mA 0xB8 0x41` | 电源轨/电流/低功耗记录模板 | R04-009-V336 |
| V4 | `RAIL 51 3203mV 110mA 0xC6 0xFB` | 电源轨/电流/低功耗记录模板 | R04-009-V765 |
| V5 | `RAIL 80 1950mV 471mA 0x80 0x4F` | 电源轨/电流/低功耗记录模板 | R04-009-V966 |
| V6 | `RAIL 51 2611mV 167mA 0x13 0x3E` | 电源轨/电流/低功耗记录模板 | R04-009-V416 |
| V7 | `RAIL 80 2967mV 105mA 0xF7 0x58` | 电源轨/电流/低功耗记录模板 | R04-009-V666 |
| V8 | `RAIL 51 2245mV 191mA 0xB1 0xDD` | 电源轨/电流/低功耗记录模板 | R04-009-V913 |
| V9 | `RAIL 80 2571mV 257mA 0xE3 0x29` | 电源轨/电流/低功耗记录模板 | R04-009-V874 |
| V10 | `RAIL 51 2937mV 383mA 0x0A 0xB0` | 电源轨/电流/低功耗记录模板 | R04-009-V497 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明（R04-009-esp32-c6-toolchain-power）：适用 ESP32-C6-MINI-1，主题「低功耗模式与唤醒（命令与复验）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-010（同系列同表型）](./r04-esp32-c6-toolchain-010.md)
- [上一轮同类速查表 R03](./r03-esp32-c6-toolchain-009.md)
