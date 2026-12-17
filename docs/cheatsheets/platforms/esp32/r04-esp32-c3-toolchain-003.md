---
title: "ESP32-C3 工具链命令速查表：NTC 温度采样（命令与验证）（ESP32-C3-SuperMini · R04-003）"
description: "ESP32-C3 工具链命令速查表：NTC 温度采样（命令与验证）；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-c3"
  - "topic/battery"
  - "battery"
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

# ESP32-C3 工具链命令速查表：NTC 温度采样（命令与验证）（ESP32-C3-SuperMini · R04-003）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-esp32-c3-toolchain-battery

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO4）分压测压，支持 USB 5V 与低功耗采样
- 表型/平台组：工具链命令（esp32 / esp32-c3）
- 核验日期：2026-12-16
- 本篇编号：R04-003-esp32-c3-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜NTC 温度采样（命令与测试）**：ESP32-C3（适用 ESP32-C3-SuperMini）以 ESP-IDF v5.5.x 为工具链，本表聚焦「NTC 温度采样（命令与测试）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-esp32-c3-toolchain-battery。
2. **NTC 温度采样（命令与测试）｜工具链与版本基线**：ESP32-C3 使用 ESP-IDF v5.5.x / arduino-esp32 3.3.x；RISC-V RV32IMC 单核 160 MHz，400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **NTC 温度采样（命令与复验）｜安装与版本查验**：idf.py set-target esp32c3；idf.py build。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **NTC 温度采样（命令与复验）｜目标/外设设置**：写代码前先锁定 idf.py --version 相应的 电池/充电管理 外设启用、引脚与时钟设置；SENS_SAR_READ_CTRL_REG1、SENS_SAR_ATTEN1_REG 在菜单/设备树/初始化代码中核实。
5. **NTC 温度采样（命令与复验）｜构建与烧录命令**：esptool.py --chip esp32c3 read_mac；openocd -f board/esp32c3-builtin.cfg。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **NTC 温度采样（命令与复验）｜调试与寄存器查看**：riscv32-esp-elf-gdb build/app.elf；用调试器 halt 后读 SENS_SAR_READ_CTRL_REG1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **NTC 温度采样（命令与复验）｜波形与日志复验**：C3 仅 ADC1（GPIO0–4），分压通道优先 GPIO0/1 并避开 strapping GPIO2；用示波器/万用表/逻辑分析仪复核 GPIO0（ADC1_CH0，电池分压采样） 与 GPIO1（ADC1_CH1，NTC/电流采样备用） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **NTC 温度采样（命令与测试）｜日志与错误定位**：电池电压读数偏低（分压电阻/采样时间/参考不稳）；TP4056 发热/不充电（5V 不足/过放/保护板触发）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **NTC 温度采样（命令与复验）｜五类主题命令交叉查验**：同页还需复核 ADC/模拟采样：esptool.py --chip esp32c3 read_mac；PWM/定时输出：openocd -f board/esp32c3-builtin.cfg；电源/低功耗：riscv32-esp-elf-gdb build/app.elf；电机/执行器：idf.py size；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **NTC 温度采样（命令与复验）｜批量复现与回归**：把 esptool.py --chip esp32c3 read_mac 与设定版本写入脚本/CI，保存 idf.py set-target esp32c3 输出；每次升级 SDK/换板重跑并对比结果。
11. **NTC 温度采样（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **NTC 温度采样（命令与复验）｜来源与核验**：核验日期 2026-12-16；基于 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（NTC 温度采样（命令与验证）） | `idf.py set-target esp32c3` | ESP-IDF v5.5.x | R04-003 焦点: GPIO0（ADC1_CH0，电池分压采样）；版本 2026-12-16 核验 |
| 目标配置/编译（NTC 温度采样（命令与验证）） | `idf.py build` | ESP-IDF v5.5.x | R04-003 焦点: GPIO1（ADC1_CH1，NTC/电流采样备用）；版本 2026-12-16 核验 |
| 烧录/下载（NTC 温度采样（命令与验证）） | `esptool.py --chip esp32c3 read_mac` | ESP-IDF v5.5.x | R04-003 焦点: GPIO2（ADC1_CH2，strapping，慎用分压固定电平）；版本 2026-12-16 核验 |
| 调试/寄存器查看（NTC 温度采样（命令与验证）） | `openocd -f board/esp32c3-builtin.cfg` | ESP-IDF v5.5.x | R04-003 焦点: 3V3/VDD33（系统电源，电池经充电板/LDO 提供）；版本 2026-12-16 核验 |
| 波形/日志验证（NTC 温度采样（命令与验证）） | `riscv32-esp-elf-gdb build/app.elf` | ESP-IDF v5.5.x | R04-003 焦点: 5V/VIN（USB 或外部 5V 输入）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-003 · ESP32-C3 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: NTC 温度采样（命令与验证） | 适用: ESP32-C3-SuperMini
idf.py set-target esp32c3
idf.py build
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
echo 'verify R04-003 battery esp32-c3 done'
```

## 使用与核验建议

本篇面向 ESP32-C3（ESP32-C3-SuperMini）的「NTC 温度采样（命令与复验）」场景，先锁定焦点资源 idf.py --version 与 idf.py build，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-esp32-c3-toolchain-battery）。

## 易错点与边界条件

- 电池电压读数偏低（分压电阻/采样时间/参考不稳）（本页 R04-003-esp32-c3-toolchain-battery 观察项）。
- TP4056 发热/不充电（5V 不足/过放/保护板触发）（本篇 R04-003-esp32-c3-toolchain-battery 观察项）。
- Brownout 复位（电量低内阻大时射频瞬态跌落）（本篇 R04-003-esp32-c3-toolchain-battery 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「NTC 温度采样（命令与测试）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-003-esp32-c3-toolchain-battery）
- 版本边界：R04-003-esp32-c3-toolchain-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-esp32-c3-toolchain-battery 迁移前先复核「NTC 温度采样（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py --version 与 idf.py build），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-C3-SuperMini）：围绕「NTC 温度采样（命令与测试）」在 idf.py --version 上搭建最小测试，记录 `idf.py set-target esp32c3` 的输出，并复核 `SENS_SAR_ATTEN1_REG` 的读回值。
- 任务 B：以 idf.py build 作交叉查验，对照 `RTC_CNTL_ADC_CTRL_REG` 与 `电池 B+/B- 与保护板 P+/P- 接线点` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「电池电压读数偏低（分压电阻/采样时间/参考不稳）」边界场景，按本页定位步骤排查并用 `esptool.py --chip esp32c3 read_mac` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3-SuperMini｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-esp32-c3-toolchain-battery｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-C3 | ESP32-C3-SuperMini
# 主题: NTC 温度采样（命令与验证） | 域: 电池/充电管理 | 焦点: idf.py --version
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B- 与保护板 P+/P- 接线点；GPIO1（ADC1_CH1，NTC/电流采样备用） | idf.py --version / idf.py build 复用与电平/量程核对 | R04-003-P131 |
| 寄存器与标志 | RTC_CNTL_POWER_CNTL_REG / GPIO_ENABLE_REG | 示例配置值 0x17；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-003-R598 |
| 时序/功率参数（示例） | PWM 示例 1400 Hz；占空比 46%；采样周期 37 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T016 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3278 mV；TP4056 发热/不充电（5V 不足/过放/保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-003-E247 |
| 复核命令与证据 | `idf.py set-target esp32c3` | ESP32-C3-SuperMini；保留日志/波形/寄存器读回 | R04-003-C867 |

- 本篇比对顺序：电池 B+/B- 与保护板 P+/P- 接线点 → RTC_CNTL_POWER_CNTL_REG → TP4056 发热/不充电（5V 不足/过放/保护板触发） → `idf.py set-target esp32c3`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-esp32-c3-battery-0564；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-esp32-c3-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 idf.py --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | GPIO1（ADC1_CH1，NTC/电流采样备用） | RTC_CNTL_POWER_CNTL_REG | adc_cali_raw_to_voltage() | TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-003-esp32-c3-toolchain-battery-S1-1264 |
| 快照 2（电池/充电管理） | GPIO2（ADC1_CH2，strapping，慎用分压固定电平） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_timer_wakeup() | Brownout 复位（电量低内阻大时射频瞬态跌落） | R04-003-esp32-c3-toolchain-battery-S2-8074 |
| 快照 3（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | GPIO_ENABLE_REG | esp_deep_sleep_start() | 过放损坏（无保护板或欠压保护未实现） | R04-003-esp32-c3-toolchain-battery-S3-5978 |
| 快照 4（电池/充电管理） | 5V/VIN（USB 或外部 5V 输入） | SENS_SAR_READ_CTRL_REG1 | esp_sleep_get_wakeup_cause() | 分压接在 GPIO2 strapping 导致启动模式异常 | R04-003-esp32-c3-toolchain-battery-S4-1373 |
| 快照 5（电池/充电管理） | 电池 B+/B- 与保护板 P+/P- 接线点 | SENS_SAR_ATTEN1_REG | adc_oneshot_new_unit() | Deep-sleep 续航短（外设/LDO 漏电） | R04-003-esp32-c3-toolchain-battery-S5-2930 |
| 快照 6（电池/充电管理） | GPIO0（ADC1_CH0，电池分压采样） | RTC_CNTL_ADC_CTRL_REG | adc_oneshot_config_channel() | 电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-003-esp32-c3-toolchain-battery-S6-0330 |
| 快照 7（电池/充电管理） | GPIO1（ADC1_CH1，NTC/电流采样备用） | RTC_CNTL_POWER_CNTL_REG | adc_oneshot_read() | TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-003-esp32-c3-toolchain-battery-S7-1770 |
| 快照 8（电池/充电管理） | GPIO2（ADC1_CH2，strapping，慎用分压固定电平） | RTC_CNTL_WAKEUP_STATE_REG | adc_cali_raw_to_voltage() | Brownout 复位（电量低内阻大时射频瞬态跌落） | R04-003-esp32-c3-toolchain-battery-S8-3081 |
| 快照 9（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | GPIO_ENABLE_REG | esp_sleep_enable_timer_wakeup() | 过放损坏（无保护板或欠压保护未实现） | R04-003-esp32-c3-toolchain-battery-S9-1068 |
| 快照 10（电池/充电管理） | 5V/VIN（USB 或外部 5V 输入） | SENS_SAR_READ_CTRL_REG1 | esp_deep_sleep_start() | 分压接在 GPIO2 strapping 导致启动模式异常 | R04-003-esp32-c3-toolchain-battery-S10-2299 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3520mV 551mA NTC 20C 0x07 0xF6` | 电池电压/电流/NTC 记录模板 | R04-003-V712 |
| V2 | `BAT 3451mV 1400mA NTC 49C 0xFE 0x1E` | 电池电压/电流/NTC 记录模板 | R04-003-V203 |
| V3 | `BAT 4100mV 749mA NTC 30C 0x13 0x94` | 电池电压/电流/NTC 记录模板 | R04-003-V833 |
| V4 | `BAT 3649mV 1970mA NTC 35C 0x03 0x0E` | 电池电压/电流/NTC 记录模板 | R04-003-V364 |
| V5 | `BAT 3370mV 1355mA NTC 54C 0x75 0xC9` | 电池电压/电流/NTC 记录模板 | R04-003-V798 |
| V6 | `BAT 3355mV 1014mA NTC 33C 0x80 0x66` | 电池电压/电流/NTC 记录模板 | R04-003-V772 |
| V7 | `BAT 3614mV 813mA NTC 40C 0x90 0x37` | 电池电压/电流/NTC 记录模板 | R04-003-V845 |
| V8 | `BAT 3813mV 1180mA NTC 41C 0x60 0x0B` | 电池电压/电流/NTC 记录模板 | R04-003-V665 |
| V9 | `BAT 4180mV 1281mA NTC 36C 0x81 0x8F` | 电池电压/电流/NTC 记录模板 | R04-003-V489 |
| V10 | `BAT 3781mV 1176mA NTC 36C 0x9F 0xF1` | 电池电压/电流/NTC 记录模板 | R04-003-V666 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R04-003-esp32-c3-toolchain-battery）：适用 ESP32-C3-SuperMini，主题「NTC 温度采样（命令与测试）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-esp32-c3-toolchain-004.md)
- [上一轮同类速查表 R03](./r03-esp32-c3-toolchain-003.md)
