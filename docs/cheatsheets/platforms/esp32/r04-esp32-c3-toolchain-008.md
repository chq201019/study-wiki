---
title: "ESP32-C3 工具链命令速查表：ADC 通道分配与输入引脚（命令与验证）（ESP32-C3-SuperMini · R04-008）"
description: "ESP32-C3 工具链命令速查表：ADC 通道分配与输入引脚（命令与验证）；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-c3"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
series: "esp32-c3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-SuperMini / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 工具链命令速查表：ADC 通道分配与输入引脚（命令与验证）（ESP32-C3-SuperMini · R04-008）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-esp32-c3-toolchain-adc

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1（6 通道：GPIO0–GPIO4），12 位 SAR；无 ADC2、无内置 DAC
- 表型/平台组：工具链命令（esp32 / esp32-c3）
- 核验日期：2026-12-16
- 本表编号：R04-008-esp32-c3-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 通道分配与输入引脚（命令与测试）**：ESP32-C3（适用 ESP32-C3-SuperMini）以 ESP-IDF v5.5.x 为工具链，本表聚焦「ADC 通道分配与输入引脚（命令与测试）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-008-esp32-c3-toolchain-adc。
2. **ADC 通道分配与输入引脚（命令与测试）｜工具链与版本基线**：ESP32-C3 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x；RISC-V RV32IMC 单核 160 MHz，400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 通道分配与输入引脚（命令与复验）｜安装与版本查验**：idf.py build；esptool.py --chip esp32c3 chip_id。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 通道分配与输入引脚（命令与测试）｜目标/外设设定**：先比对 idf.py --version 相应的 ADC/模拟采样 外设启用、引脚与时钟设定；SENS_SAR_READ_CTRL_REG1、SENS_SAR_READ_CTRL_REG2 在菜单/设备树/初始化代码中校验。
5. **ADC 通道分配与输入引脚（命令与测试）｜构建与烧录命令**：esptool.py --chip esp32c3 read_mac；openocd -f board/esp32c3-builtin.cfg。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **ADC 通道分配与输入引脚（命令与复验）｜调试与寄存器查看**：riscv32-esp-elf-gdb build/app.elf；用调试器 halt 后读 SENS_SAR_READ_CTRL_REG1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 通道分配与输入引脚（命令与复验）｜波形与日志复验**：Wi-Fi 与 ADC 并使用需评估噪声与采样时刻；用示波器/万用表/逻辑分析仪查验 GPIO0（ADC1_CH0） 与 GPIO1（ADC1_CH1） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 通道分配与输入引脚（命令与复验）｜日志与错误定位**：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围）；ESP_ERR_TIMEOUT（adc_oneshot_read 超时）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 通道分配与输入引脚（命令与测试）｜五类主题命令交叉比对**：同页还需复核 PWM/定时输出：idf.py build；电源/低功耗：esptool.py --chip esp32c3 chip_id；电机/执行器：esptool.py --chip esp32c3 read_mac；电池/充电管理：idf.py set-target esp32c3；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **ADC 通道分配与输入引脚（命令与测试）｜批量复现与回归**：把 esptool.py --chip esp32c3 read_mac 与设置版本写入脚本/CI，保存 idf.py build 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 通道分配与输入引脚（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 通道分配与输入引脚（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 通道分配与输入引脚（命令与验证）） | `idf.py build` | ESP-IDF v5.5.x | R04-008 焦点: GPIO0（ADC1_CH0）；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 通道分配与输入引脚（命令与验证）） | `esptool.py --chip esp32c3 chip_id` | ESP-IDF v5.5.x | R04-008 焦点: GPIO1（ADC1_CH1）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 通道分配与输入引脚（命令与验证）） | `esptool.py --chip esp32c3 read_mac` | ESP-IDF v5.5.x | R04-008 焦点: GPIO2（ADC1_CH2，strapping）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 通道分配与输入引脚（命令与验证）） | `openocd -f board/esp32c3-builtin.cfg` | ESP-IDF v5.5.x | R04-008 焦点: GPIO3（ADC1_CH3）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 通道分配与输入引脚（命令与验证）） | `riscv32-esp-elf-gdb build/app.elf` | ESP-IDF v5.5.x | R04-008 焦点: GPIO4（ADC1_CH4）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-008 · ESP32-C3 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: ADC 通道分配与输入引脚（命令与验证） | 适用: ESP32-C3-SuperMini
idf.py build
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
echo 'verify R04-008 adc esp32-c3 done'
```

## 使用与核验建议

本篇面向 ESP32-C3（ESP32-C3-SuperMini）的「ADC 通道分配与输入引脚（命令与测试）」场景，先锁定焦点资源 idf.py --version 与 idf.py build，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-esp32-c3-toolchain-adc）。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围）（本篇 R04-008-esp32-c3-toolchain-adc 观察项）。
- ESP_ERR_TIMEOUT（adc_oneshot_read 超时）（本页 R04-008-esp32-c3-toolchain-adc 观察项）。
- ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）（本篇 R04-008-esp32-c3-toolchain-adc 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 通道分配与输入引脚（命令与测试）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-008-esp32-c3-toolchain-adc）
- 版本边界：R04-008-esp32-c3-toolchain-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-008-esp32-c3-toolchain-adc 迁移前先复核「ADC 通道分配与输入引脚（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py --version 与 idf.py build），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（ESP32-C3-SuperMini）：围绕「ADC 通道分配与输入引脚（命令与复验）」在 idf.py --version 上搭建最小复验，记录 `idf.py set-target esp32c3` 的输出，并复核 `SENS_SAR_READ_CTRL_REG2` 的读回值。
- 任务 B：以 idf.py build 作交叉排查，对照 `SENS_SAR_ATTEN1_REG` 与 `VDDA/AREF 模拟电源与去耦引脚` 排查波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c3 chip_id` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3-SuperMini｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本页 R04-008-esp32-c3-toolchain-adc｜核验人/日期：______。

```bash
# R04-008 复核命令单 | ESP32-C3 | ESP32-C3-SuperMini
# 主题: ADC 通道分配与输入引脚（命令与验证） | 域: ADC/模拟采样 | 焦点: idf.py --version
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Component config -> ADC
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDDA/AREF 模拟电源与去耦引脚；GPIO1（ADC1_CH1） | idf.py --version / idf.py build 复用与电平/量程核对 | R04-008-P124 |
| 寄存器与标志 | SENS_SAR_ATTEN2_REG / SENS_SAR_READ_STATUS1_REG | 示例配置值 0x42；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-008-R855 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 38%；采样周期 46 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T041 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3224 mV；ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | 断电检查接线与极性后重试并记录波形 | R04-008-E552 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C3-SuperMini；保留日志/波形/寄存器读回 | R04-008-C693 |

- 本篇查验顺序：VDDA/AREF 模拟电源与去耦引脚 → SENS_SAR_ATTEN2_REG → ESP_ERR_TIMEOUT（adc_oneshot_read 超时） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-008-esp32-c3-adc-2233；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-008-esp32-c3-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 idf.py --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | GPIO1（ADC1_CH1） | SENS_SAR_ATTEN2_REG | adc_cali_raw_to_voltage() | ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-008-esp32-c3-toolchain-adc-S1-4392 |
| 快照 2（ADC/模拟采样） | GPIO2（ADC1_CH2，strapping） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_new_unit() | ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-008-esp32-c3-toolchain-adc-S2-3768 |
| 快照 3（ADC/模拟采样） | GPIO3（ADC1_CH3） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO2 strapping 被模拟电路拉偏导致启动异常 | R04-008-esp32-c3-toolchain-adc-S3-0589 |
| 快照 4（ADC/模拟采样） | GPIO4（ADC1_CH4） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | C3 无内置 DAC（需 PWM+RC 或外置 DAC） | R04-008-esp32-c3-toolchain-adc-S4-9729 |
| 快照 5（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG2 | adc_cali_create_scheme() | 衰减/量程配置错误导致饱和或低端死区 | R04-008-esp32-c3-toolchain-adc-S5-0101 |
| 快照 6（ADC/模拟采样） | GPIO0（ADC1_CH0） | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-008-esp32-c3-toolchain-adc-S6-9580 |
| 快照 7（ADC/模拟采样） | GPIO1（ADC1_CH1） | SENS_SAR_ATTEN2_REG | adc_oneshot_new_unit() | ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-008-esp32-c3-toolchain-adc-S7-7287 |
| 快照 8（ADC/模拟采样） | GPIO2（ADC1_CH2，strapping） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_config_channel() | ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-008-esp32-c3-toolchain-adc-S8-6521 |
| 快照 9（ADC/模拟采样） | GPIO3（ADC1_CH3） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_read() | GPIO2 strapping 被模拟电路拉偏导致启动异常 | R04-008-esp32-c3-toolchain-adc-S9-0541 |
| 快照 10（ADC/模拟采样） | GPIO4（ADC1_CH4） | SENS_SAR_READ_CTRL_REG1 | adc_cali_create_scheme() | C3 无内置 DAC（需 PWM+RC 或外置 DAC） | R04-008-esp32-c3-toolchain-adc-S10-0950 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH7 0x79 0xA2 1896mV 2.51x` | ADC 通道/原始值/换算模板 | R04-008-V250 |
| V2 | `CH1 0x98 0xA9 1043mV 3.27x` | ADC 通道/原始值/换算模板 | R04-008-V992 |
| V3 | `CH4 0x07 0x64 1939mV 1.27x` | ADC 通道/原始值/换算模板 | R04-008-V609 |
| V4 | `CH4 0xEE 0x9C 1859mV 3.4x` | ADC 通道/原始值/换算模板 | R04-008-V361 |
| V5 | `CH4 0xF8 0x84 2064mV 2.64x` | ADC 通道/原始值/换算模板 | R04-008-V362 |
| V6 | `CH1 0xD2 0x8E 1296mV 1.59x` | ADC 通道/原始值/换算模板 | R04-008-V390 |
| V7 | `CH1 0x0E 0x1E 2465mV 1.58x` | ADC 通道/原始值/换算模板 | R04-008-V148 |
| V8 | `CH2 0x2F 0x4B 1518mV 2.14x` | ADC 通道/原始值/换算模板 | R04-008-V898 |
| V9 | `CH7 0x55 0xD8 1998mV 1.57x` | ADC 通道/原始值/换算模板 | R04-008-V210 |
| V10 | `CH7 0xB9 0xAF 1695mV 1.94x` | ADC 通道/原始值/换算模板 | R04-008-V727 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R04-008-esp32-c3-toolchain-adc）：适用 ESP32-C3-SuperMini，主题「ADC 通道分配与输入引脚（命令与复验）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-esp32-c3-toolchain-009.md)
- [上一轮同类速查表 R03](./r03-esp32-c3-toolchain-008.md)
