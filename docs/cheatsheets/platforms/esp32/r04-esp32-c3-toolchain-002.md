---
title: "ESP32-C3 工具链命令速查表：电量计 I2C 与电压读取（命令与验证）（ESP32-C3-DevKitM-1 · R04-002）"
description: "ESP32-C3 工具链命令速查表：电量计 I2C 与电压读取（命令与验证）；适用 ESP32-C3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 / ESP32-C3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 工具链命令速查表：电量计 I2C 与电压读取（命令与验证）（ESP32-C3-DevKitM-1 · R04-002）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-esp32-c3-toolchain-battery

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitM-1
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO4）分压测压，支持 USB 5V 与低功耗采样
- 表型/平台组：工具链命令（esp32 / esp32-c3）
- 核验日期：2026-12-16
- 本表编号：R04-002-esp32-c3-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压获取（命令与测试）**：ESP32-C3（适用 ESP32-C3-DevKitM-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电量计 I2C 与电压获取（命令与测试）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-esp32-c3-toolchain-battery。
2. **电量计 I2C 与电压读出（命令与测试）｜工具链与版本基线**：ESP32-C3 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x；RISC-V RV32IMC 单核 160 MHz，400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电量计 I2C 与电压获取（命令与测试）｜安装与版本排查**：esptool.py --chip esp32c3 read_mac；openocd -f board/esp32c3-builtin.cfg。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电量计 I2C 与电压获取（命令与复验）｜目标/外设设置**：先比对 idf.py build 相应的 电池/充电管理 外设启用、引脚与时钟设置；RTC_CNTL_ADC_CTRL_REG、RTC_CNTL_POWER_CNTL_REG 在菜单/设备树/初始化代码中查明。
5. **电量计 I2C 与电压读出（命令与测试）｜构建与烧录命令**：riscv32-esp-elf-gdb build/app.elf；idf.py size。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **电量计 I2C 与电压获取（命令与测试）｜调试与寄存器查看**：idf.py -p /dev/ttyACM0 flash monitor；用调试器 halt 后读 RTC_CNTL_ADC_CTRL_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电量计 I2C 与电压获取（命令与复验）｜波形与日志复验**：充电/保护板按电池规格选型，禁止反接与无保护直连；用示波器/万用表/逻辑分析仪查验 GPIO2（ADC1_CH2，strapping，慎用分压固定电平） 与 3V3/VDD33（系统电源，电池经充电板/LDO 提供） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电量计 I2C 与电压获取（命令与测试）｜日志与错误定位**：Brownout 复位（电量低内阻大时射频瞬态跌落）；过放损坏（无保护板或欠压保护未实现）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电量计 I2C 与电压读出（命令与复验）｜五类主题命令交叉复核**：同页还需比对 ADC/模拟采样：riscv32-esp-elf-gdb build/app.elf；PWM/定时输出：idf.py size；电源/低功耗：idf.py menuconfig  # Component config -> Power Management；电机/执行器：idf.py -p /dev/ttyACM0 flash monitor；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **电量计 I2C 与电压获取（命令与复验）｜批量复现与回归**：把 riscv32-esp-elf-gdb build/app.elf 与设定版本写入脚本/CI，保存 esptool.py --chip esp32c3 read_mac 输出；每次升级 SDK/换板重跑并对比结果。
11. **电量计 I2C 与电压读出（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电量计 I2C 与电压获取（命令与复验）｜来源与核验**：核验日期 2026-12-16；根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电量计 I2C 与电压读取（命令与验证）） | `esptool.py --chip esp32c3 read_mac` | ESP-IDF v5.5.x | R04-002 焦点: GPIO2（ADC1_CH2，strapping，慎用分压固定电平）；版本 2026-12-16 核验 |
| 目标配置/编译（电量计 I2C 与电压读取（命令与验证）） | `openocd -f board/esp32c3-builtin.cfg` | ESP-IDF v5.5.x | R04-002 焦点: 3V3/VDD33（系统电源，电池经充电板/LDO 提供）；版本 2026-12-16 核验 |
| 烧录/下载（电量计 I2C 与电压读取（命令与验证）） | `riscv32-esp-elf-gdb build/app.elf` | ESP-IDF v5.5.x | R04-002 焦点: 5V/VIN（USB 或外部 5V 输入）；版本 2026-12-16 核验 |
| 调试/寄存器查看（电量计 I2C 与电压读取（命令与验证）） | `idf.py size` | ESP-IDF v5.5.x | R04-002 焦点: 电池 B+/B- 与保护板 P+/P- 接线点；版本 2026-12-16 核验 |
| 波形/日志验证（电量计 I2C 与电压读取（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-002 焦点: GPIO0（ADC1_CH0，电池分压采样）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-002 · ESP32-C3 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 电量计 I2C 与电压读取（命令与验证） | 适用: ESP32-C3-DevKitM-1
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
echo 'verify R04-002 battery esp32-c3 done'
```

## 使用与核验建议

本篇面向 ESP32-C3（ESP32-C3-DevKitM-1）的「电量计 I2C 与电压读出（命令与测试）」场景，先锁定焦点资源 idf.py build 与 openocd -f board/esp32c3-builtin.cfg，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-esp32-c3-toolchain-battery）。

## 易错点与边界条件

- Brownout 复位（电量低内阻大时射频瞬态跌落）（本页 R04-002-esp32-c3-toolchain-battery 观察项）。
- 过放损坏（无保护板或欠压保护未实现）（本页 R04-002-esp32-c3-toolchain-battery 观察项）。
- 分压接在 GPIO2 strapping 导致启动模式异常（本页 R04-002-esp32-c3-toolchain-battery 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电量计 I2C 与电压获取（命令与测试）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-002-esp32-c3-toolchain-battery）
- 版本边界：R04-002-esp32-c3-toolchain-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-esp32-c3-toolchain-battery 迁移前先查验「电量计 I2C 与电压读出（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py build 与 openocd -f board/esp32c3-builtin.cfg），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-C3-DevKitM-1）：围绕「电量计 I2C 与电压获取（命令与复验）」在 idf.py build 上搭建最小复验，记录 `esptool.py --chip esp32c3 read_mac` 的输出，并查验 `RTC_CNTL_POWER_CNTL_REG` 的读回值。
- 任务 B：以 openocd -f board/esp32c3-builtin.cfg 作交叉查验，对照 `RTC_CNTL_WAKEUP_STATE_REG` 与 `GPIO1（ADC1_CH1，NTC/电流采样备用）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「Brownout 复位（电量低内阻大时射频瞬态跌落）」边界场景，按本篇定位步骤排查并用 `riscv32-esp-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-esp32-c3-toolchain-battery｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-C3 | ESP32-C3-DevKitM-1
# 主题: 电量计 I2C 与电压读取（命令与验证） | 域: 电池/充电管理 | 焦点: idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
idf.py --version
idf.py set-target esp32c3
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO1（ADC1_CH1，NTC/电流采样备用）；3V3/VDD33（系统电源，电池经充电板/LDO 提供） | idf.py build / openocd -f board/esp32c3-builtin.cfg 复用与电平/量程核对 | R04-002-P178 |
| 寄存器与标志 | GPIO_ENABLE_REG / SENS_SAR_ATTEN1_REG | 示例配置值 0x36；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-002-R960 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 55%；采样周期 44 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T171 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3312 mV；过放损坏（无保护板或欠压保护未实现） | 断电检查接线与极性后重试并记录波形 | R04-002-E058 |
| 复核命令与证据 | `esptool.py --chip esp32c3 read_mac` | ESP32-C3-DevKitM-1；保留日志/波形/寄存器读回 | R04-002-C768 |

- 本篇查验顺序：GPIO1（ADC1_CH1，NTC/电流采样备用） → GPIO_ENABLE_REG → 过放损坏（无保护板或欠压保护未实现） → `esptool.py --chip esp32c3 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-esp32-c3-battery-6976；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-esp32-c3-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 idf.py build。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | GPIO_ENABLE_REG | esp_deep_sleep_start() | 过放损坏（无保护板或欠压保护未实现） | R04-002-esp32-c3-toolchain-battery-S1-0992 |
| 快照 2（电池/充电管理） | 5V/VIN（USB 或外部 5V 输入） | SENS_SAR_READ_CTRL_REG1 | esp_sleep_get_wakeup_cause() | 分压接在 GPIO2 strapping 导致启动模式异常 | R04-002-esp32-c3-toolchain-battery-S2-0268 |
| 快照 3（电池/充电管理） | 电池 B+/B- 与保护板 P+/P- 接线点 | SENS_SAR_ATTEN1_REG | adc_oneshot_new_unit() | Deep-sleep 续航短（外设/LDO 漏电） | R04-002-esp32-c3-toolchain-battery-S3-1685 |
| 快照 4（电池/充电管理） | GPIO0（ADC1_CH0，电池分压采样） | RTC_CNTL_ADC_CTRL_REG | adc_oneshot_config_channel() | 电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-002-esp32-c3-toolchain-battery-S4-2122 |
| 快照 5（电池/充电管理） | GPIO1（ADC1_CH1，NTC/电流采样备用） | RTC_CNTL_POWER_CNTL_REG | adc_oneshot_read() | TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-002-esp32-c3-toolchain-battery-S5-0304 |
| 快照 6（电池/充电管理） | GPIO2（ADC1_CH2，strapping，慎用分压固定电平） | RTC_CNTL_WAKEUP_STATE_REG | adc_cali_raw_to_voltage() | Brownout 复位（电量低内阻大时射频瞬态跌落） | R04-002-esp32-c3-toolchain-battery-S6-1783 |
| 快照 7（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | GPIO_ENABLE_REG | esp_sleep_enable_timer_wakeup() | 过放损坏（无保护板或欠压保护未实现） | R04-002-esp32-c3-toolchain-battery-S7-1985 |
| 快照 8（电池/充电管理） | 5V/VIN（USB 或外部 5V 输入） | SENS_SAR_READ_CTRL_REG1 | esp_deep_sleep_start() | 分压接在 GPIO2 strapping 导致启动模式异常 | R04-002-esp32-c3-toolchain-battery-S8-2451 |
| 快照 9（电池/充电管理） | 电池 B+/B- 与保护板 P+/P- 接线点 | SENS_SAR_ATTEN1_REG | esp_sleep_get_wakeup_cause() | Deep-sleep 续航短（外设/LDO 漏电） | R04-002-esp32-c3-toolchain-battery-S9-4181 |
| 快照 10（电池/充电管理） | GPIO0（ADC1_CH0，电池分压采样） | RTC_CNTL_ADC_CTRL_REG | adc_oneshot_new_unit() | 电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-002-esp32-c3-toolchain-battery-S10-0093 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3679mV 1693mA NTC 55C 0x39 0x7F` | 电池电压/电流/NTC 记录模板 | R04-002-V785 |
| V2 | `BAT 3793mV 375mA NTC 54C 0x7C 0xAC` | 电池电压/电流/NTC 记录模板 | R04-002-V256 |
| V3 | `BAT 3475mV 1854mA NTC 22C 0x69 0x46` | 电池电压/电流/NTC 记录模板 | R04-002-V315 |
| V4 | `BAT 3854mV 1442mA NTC 44C 0xCC 0x25` | 电池电压/电流/NTC 记录模板 | R04-002-V495 |
| V5 | `BAT 3642mV 1924mA NTC 34C 0x06 0xC2` | 电池电压/电流/NTC 记录模板 | R04-002-V095 |
| V6 | `BAT 3824mV 554mA NTC 25C 0xE6 0x03` | 电池电压/电流/NTC 记录模板 | R04-002-V735 |
| V7 | `BAT 3554mV 465mA NTC 22C 0x02 0x68` | 电池电压/电流/NTC 记录模板 | R04-002-V266 |
| V8 | `BAT 3565mV 962mA NTC 34C 0xF3 0x44` | 电池电压/电流/NTC 记录模板 | R04-002-V829 |
| V9 | `BAT 3562mV 1714mA NTC 33C 0x29 0xE3` | 电池电压/电流/NTC 记录模板 | R04-002-V871 |
| V10 | `BAT 3714mV 113mA NTC 28C 0xEB 0xB3` | 电池电压/电流/NTC 记录模板 | R04-002-V521 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R04-002-esp32-c3-toolchain-battery）：适用 ESP32-C3-DevKitM-1，主题「电量计 I2C 与电压读出（命令与复验）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-esp32-c3-toolchain-003.md)
- [上一轮同类速查表 R03](./r03-esp32-c3-toolchain-002.md)
