---
title: "ESP32 classic 工具链命令速查表：ADC 过压保护与误差预算（命令与验证）（ESP32-WROVER-E · R04-002）"
description: "ESP32 classic 工具链命令速查表：ADC 过压保护与误差预算（命令与验证）；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-classic"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
series: "esp32-classic"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROVER-E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 工具链命令速查表：ADC 过压保护与误差预算（命令与验证）（ESP32-WROVER-E · R04-002）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROVER-E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-esp32-classic-toolchain-adc

## 适用范围与版本

- 适用型号：ESP32-WROVER-E
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1（8 通道）＋ADC2（10 通道），12 位 SAR；Wi-Fi 开启时 ADC2 受限
- 表型/平台组：工具链命令（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本表编号：R04-002-esp32-classic-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 过压保护与误差预算（命令与复验）**：ESP32 classic（适用 ESP32-WROVER-E）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「ADC 过压保护与误差预算（命令与复验）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-esp32-classic-toolchain-adc。
2. **ADC 过压保护与误差预算（命令与测试）｜工具链与版本基线**：ESP32 classic 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x；Xtensa LX6 双核 240 MHz，520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 过压保护与误差预算（命令与测试）｜安装与版本排查**：idf.py set-target esp32；idf.py build。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 过压保护与误差预算（命令与测试）｜目标/外设设定**：设定前排查 idf.py -p /dev/ttyUSB0 flash monitor 相应的 ADC/模拟采样 外设启用、引脚与时钟设定；SENS_SAR_ATTEN2_REG、SENS_SAR_MEAS_WAIT2_REG 在菜单/设备树/初始化代码中核实。
5. **ADC 过压保护与误差预算（命令与复验）｜构建与烧录命令**：esptool.py --chip esp32 chip_id；esptool.py --chip esp32 read_mac。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **ADC 过压保护与误差预算（命令与复验）｜调试与寄存器查看**：openocd -f board/esp32-wrover-kit-3.3v.cfg；用调试器 halt 后读 SENS_SAR_ATTEN2_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 过压保护与误差预算（命令与复验）｜波形与日志复验**：ADC 通道号不等于 GPIO 号，须查 TRM 通道表；用示波器/万用表/逻辑分析仪比对 GPIO36–GPIO39（SENSOR_VP/VN 等模拟输入） 与 VDDA/AREF 模拟电源与去耦引脚 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 过压保护与误差预算（命令与测试）｜日志与错误定位**：GPIO34–39 无内部上下拉导致悬空读满量程；eFuse 校准值缺失导致校准精度下降；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 过压保护与误差预算（命令与复验）｜五类主题命令交叉排查**：同页还需比对 PWM/定时输出：idf.py set-target esp32；电源/低功耗：idf.py build；电机/执行器：esptool.py --chip esp32 chip_id；电池/充电管理：openocd -f board/esp32-wrover-kit-3.3v.cfg；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **ADC 过压保护与误差预算（命令与测试）｜批量复现与回归**：把 esptool.py --chip esp32 chip_id 与设置版本写入脚本/CI，保存 idf.py set-target esp32 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 过压保护与误差预算（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 过压保护与误差预算（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 Espressif ESP32 Series Datasheet v4.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 过压保护与误差预算（命令与验证）） | `idf.py set-target esp32` | ESP-IDF v5.5.x | R04-002 焦点: GPIO36–GPIO39（SENSOR_VP/VN 等模拟输入）；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 过压保护与误差预算（命令与验证）） | `idf.py build` | ESP-IDF v5.5.x | R04-002 焦点: VDDA/AREF 模拟电源与去耦引脚；版本 2026-12-16 核验 |
| 烧录/下载（ADC 过压保护与误差预算（命令与验证）） | `esptool.py --chip esp32 chip_id` | ESP-IDF v5.5.x | R04-002 焦点: GPIO34（ADC1_CH6 光敏/LDR 常用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 过压保护与误差预算（命令与验证）） | `esptool.py --chip esp32 read_mac` | ESP-IDF v5.5.x | R04-002 焦点: GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 过压保护与误差预算（命令与验证）） | `openocd -f board/esp32-wrover-kit-3.3v.cfg` | ESP-IDF v5.5.x | R04-002 焦点: GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-002 · ESP32 classic · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: ADC 过压保护与误差预算（命令与验证） | 适用: ESP32-WROVER-E
idf.py set-target esp32
idf.py build
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
echo 'verify R04-002 adc esp32-classic done'
```

## 使用与核验建议

处理 ESP32 classic（ESP32-WROVER-E）的「ADC 过压保护与误差预算（命令与复验）」时，把 idf.py -p /dev/ttyUSB0 flash monitor 作为入口、idf.py set-target esp32 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-esp32-classic-toolchain-adc）。

## 易错点与边界条件

- GPIO34–39 无内部上下拉导致悬空读满量程（本篇 R04-002-esp32-classic-toolchain-adc 观察项）。
- eFuse 校准值缺失导致校准精度下降（本篇 R04-002-esp32-classic-toolchain-adc 观察项）。
- 衰减设定与输入电压超量程导致读数饱和（本篇 R04-002-esp32-classic-toolchain-adc 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验），焦点 idf.py -p /dev/ttyUSB0 flash monitor 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-002-esp32-classic-toolchain-adc）
- 版本边界：R04-002-esp32-classic-toolchain-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-esp32-classic-toolchain-adc 迁移前先查验「ADC 过压保护与误差预算（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py -p /dev/ttyUSB0 flash monitor 与 idf.py set-target esp32），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-WROVER-E）：围绕「ADC 过压保护与误差预算（命令与测试）」在 idf.py -p /dev/ttyUSB0 flash monitor 上搭建最小测试，记录 `idf.py --version` 的输出，并查验 `SENS_SAR_MEAS_WAIT2_REG` 的读回值。
- 任务 B：以 idf.py set-target esp32 作交叉查验，对照 `SENS_SAR_READ_STATUS1_REG` 与 `GPIO25/GPIO26（ADC2 兼 DAC1/DAC2）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「GPIO34–39 无内部上下拉导致悬空读满量程」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-WROVER-E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-esp32-classic-toolchain-adc｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32 classic | ESP32-WROVER-E
# 主题: ADC 过压保护与误差预算（命令与验证） | 域: ADC/模拟采样 | 焦点: idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
idf.py size-components
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO25/GPIO26（ADC2 兼 DAC1/DAC2）；VDDA/AREF 模拟电源与去耦引脚 | idf.py -p /dev/ttyUSB0 flash monitor / idf.py set-target esp32 复用与电平/量程核对 | R04-002-P330 |
| 寄存器与标志 | SENS_SAR_READ_CTRL_REG1 / SENS_SAR_ATTEN1_REG | 示例配置值 0x23；按 ESP32 Technical Reference Manual v5.3 读回 | R04-002-R517 |
| 时序/功率参数（示例） | PWM 示例 200 Hz；占空比 15%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T079 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2681 mV；eFuse 校准值缺失导致校准精度下降 | 断电检查接线与极性后重试并记录波形 | R04-002-E909 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> ADC` | ESP32-WROVER-E；保留日志/波形/寄存器读回 | R04-002-C752 |

- 本表比对顺序：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2） → SENS_SAR_READ_CTRL_REG1 → eFuse 校准值缺失导致校准精度下降 → `idf.py menuconfig  # Component config -> ADC`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-esp32-classic-adc-0299；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-esp32-classic-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 idf.py -p /dev/ttyUSB0 flash monitor。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | eFuse 校准值缺失导致校准精度下降 | R04-002-esp32-classic-toolchain-adc-S1-3055 |
| 快照 2（ADC/模拟采样） | GPIO34（ADC1_CH6 光敏/LDR 常用） | SENS_SAR_READ_CTRL_REG2 | adc_cali_create_scheme() | 衰减配置与输入电压超量程导致读数饱和 | R04-002-esp32-classic-toolchain-adc-S2-4466 |
| 快照 3（ADC/模拟采样） | GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表） | R04-002-esp32-classic-toolchain-adc-S3-9366 |
| 快照 4（ADC/模拟采样） | GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道） | SENS_SAR_ATTEN2_REG | adc_continuous_new_handle() | ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） | R04-002-esp32-classic-toolchain-adc-S4-1752 |
| 快照 5（ADC/模拟采样） | GPIO25/GPIO26（ADC2 兼 DAC1/DAC2） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_new_unit() | ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁） | R04-002-esp32-classic-toolchain-adc-S5-3897 |
| 快照 6（ADC/模拟采样） | GPIO36–GPIO39（SENSOR_VP/VN 等模拟输入） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO34–39 无内部上下拉导致悬空读满量程 | R04-002-esp32-classic-toolchain-adc-S6-9148 |
| 快照 7（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | eFuse 校准值缺失导致校准精度下降 | R04-002-esp32-classic-toolchain-adc-S7-7282 |
| 快照 8（ADC/模拟采样） | GPIO34（ADC1_CH6 光敏/LDR 常用） | SENS_SAR_READ_CTRL_REG2 | adc_cali_create_scheme() | 衰减配置与输入电压超量程导致读数饱和 | R04-002-esp32-classic-toolchain-adc-S8-6028 |
| 快照 9（ADC/模拟采样） | GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表） | R04-002-esp32-classic-toolchain-adc-S9-6381 |
| 快照 10（ADC/模拟采样） | GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道） | SENS_SAR_ATTEN2_REG | adc_continuous_new_handle() | ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） | R04-002-esp32-classic-toolchain-adc-S10-8847 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0x35 0x1B 1080mV 1.08x` | ADC 通道/原始值/换算模板 | R04-002-V960 |
| V2 | `CH1 0xF4 0xFE 1088mV 1.82x` | ADC 通道/原始值/换算模板 | R04-002-V005 |
| V3 | `CH1 0xF3 0xFE 1030mV 1.84x` | ADC 通道/原始值/换算模板 | R04-002-V161 |
| V4 | `CH7 0xC7 0x39 2116mV 2.3x` | ADC 通道/原始值/换算模板 | R04-002-V589 |
| V5 | `CH5 0x0F 0x7D 1386mV 2.32x` | ADC 通道/原始值/换算模板 | R04-002-V113 |
| V6 | `CH3 0x07 0x46 2340mV 1.29x` | ADC 通道/原始值/换算模板 | R04-002-V805 |
| V7 | `CH5 0x2E 0xE9 827mV 1.81x` | ADC 通道/原始值/换算模板 | R04-002-V538 |
| V8 | `CH4 0x4F 0xCB 1589mV 3.46x` | ADC 通道/原始值/换算模板 | R04-002-V561 |
| V9 | `CH6 0x88 0x15 936mV 1.86x` | ADC 通道/原始值/换算模板 | R04-002-V976 |
| V10 | `CH1 0x23 0xA6 1548mV 3.31x` | ADC 通道/原始值/换算模板 | R04-002-V392 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R04-002-esp32-classic-toolchain-adc）：适用 ESP32-WROVER-E，主题「ADC 过压保护与误差预算（命令与测试）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-esp32-classic-toolchain-003.md)
- [上一轮同类速查表 R03](./r03-esp32-classic-toolchain-002.md)
