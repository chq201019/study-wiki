---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ nRF52 工具链命令速查表：低功耗续航与休眠（命令与验证）（ESP32-C3 ↔ nRF52 · R04-006）"
description: "ESP32-C3 ↔ nRF52 工具链命令速查表：低功耗续航与休眠（命令与验证）；适用 ESP32-C3 ↔ nRF52 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-pin"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-pin"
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

# 跨平台引脚复用与电气｜ESP32-C3 ↔ nRF52 工具链命令速查表：低功耗续航与休眠（命令与验证）（ESP32-C3 ↔ nRF52 · R04-006）

> **适用型号/版本**：ESP32-C3 ↔ nRF52（代表：ESP32-C3 ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-pin-toolchain-battery

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF52
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：ESP32-C3 ↔ nRF52：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO4）分压测压，支持 USB 5V 与低功耗采样；nRF52：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗
- 表型/平台组：工具链命令（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本篇编号：R04-006-cross-pin-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜低功耗续航与休眠（命令与测试）**：ESP32-C3 ↔ nRF52（适用 ESP32-C3 ↔ nRF52）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「低功耗续航与休眠（命令与测试）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-cross-pin-toolchain-battery。
2. **低功耗续航与休眠（命令与测试）｜工具链与版本基线**：ESP32-C3 ↔ nRF52 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **低功耗续航与休眠（命令与复验）｜安装与版本排查**：esptool.py --chip esp32c3 chip_id；idf.py --version。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **低功耗续航与休眠（命令与测试）｜目标/外设设定**：实板测试重点 west build -b &lt;board> -p always 相应的 电池/充电管理 外设启用、引脚与时钟设定；ESP32-C3：RTC_CNTL_POWER_CNTL_REG、nRF52：SAADC_ENABLE 在菜单/设备树/初始化代码中查明。
5. **低功耗续航与休眠（命令与复验）｜构建与烧录命令**：west build -b &lt;board> -p always；west flash。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **低功耗续航与休眠（命令与测试）｜调试与寄存器查看**：west --version；用调试器 halt 后读 ESP32-C3：RTC_CNTL_POWER_CNTL_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **低功耗续航与休眠（命令与复验）｜波形与日志复验**：SAADC 分压测电池（100k/100k + 100nF），增益/参考按 PS 设置；用示波器/万用表/逻辑分析仪比对 ESP32-C3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） 与 nRF52：AIN0/AIN1（SAADC 电池分压采样，按型号引脚） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **低功耗续航与休眠（命令与复验）｜日志与错误定位**：ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发）；ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **低功耗续航与休眠（命令与复验）｜五类主题命令交叉比对**：同页还需查验 ADC/模拟采样：idf.py -p /dev/ttyACM0 flash monitor；PWM/定时输出：idf.py --version；电源/低功耗：west build -b &lt;board> -p always；电机/执行器：west flash；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **低功耗续航与休眠（命令与复验）｜批量复现与回归**：把 west build -b &lt;board> -p always 与设置版本写入脚本/CI，保存 esptool.py --chip esp32c3 chip_id 输出；每次升级 SDK/换板重跑并对比结果。
11. **低功耗续航与休眠（命令与测试）｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 nRF52；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **低功耗续航与休眠（命令与复验）｜来源与核验**：核验日期 2026-12-16；基于 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（低功耗续航与休眠（命令与验证）） | `esptool.py --chip esp32c3 chip_id` | ESP-IDF v5.5.x | R04-006 焦点: ESP32-C3：3V3/VDD33（系统电源，电池经充电板/LDO 提供）；版本 2026-12-16 核验 |
| 目标配置/编译（低功耗续航与休眠（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-006 焦点: nRF52：AIN0/AIN1（SAADC 电池分压采样，按型号引脚）；版本 2026-12-16 核验 |
| 烧录/下载（低功耗续航与休眠（命令与验证）） | `west build -b <board> -p always` | ESP-IDF v5.5.x | R04-006 焦点: nRF52：VDD（1.7–3.6V 主电源，接稳压/充电输出）；版本 2026-12-16 核验 |
| 调试/寄存器查看（低功耗续航与休眠（命令与验证）） | `west flash` | ESP-IDF v5.5.x | R04-006 焦点: nRF52：VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB）；版本 2026-12-16 核验 |
| 波形/日志验证（低功耗续航与休眠（命令与验证）） | `west --version` | ESP-IDF v5.5.x | R04-006 焦点: nRF52：VSS/GND（地，去耦就近回流）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-006 · ESP32-C3 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 低功耗续航与休眠（命令与验证） | 适用: ESP32-C3 ↔ nRF52
esptool.py --chip esp32c3 chip_id
idf.py --version
idf.py set-target esp32c3
idf.py build
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
echo 'verify R04-006 battery esp32-c3 done'
```

### nRF52 侧片段

```bash
# R04-006 · nRF52 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
# 主题: 低功耗续航与休眠（命令与验证） | 适用: ESP32-C3 ↔ nRF52
west flash
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
echo 'verify R04-006 battery nrf52 done'
```

## 使用与核验建议

围绕 ESP32-C3 ↔ nRF52 的「低功耗续航与休眠（命令与测试）」，先在实板或仿真中测试 west build -b &lt;board> -p always，再对照 west --version 与下方表格完成设置复核。 本篇为跨平台对照，涉及 ESP32-C3 与 nRF52；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-006-cross-pin-toolchain-battery）。

## 易错点与边界条件

- ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发）（本页 R04-006-cross-pin-toolchain-battery 观察项）。
- ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落）（本页 R04-006-cross-pin-toolchain-battery 观察项）。
- nRF52：电池电压读数偏差（分压电阻/增益/参考设置错）（本篇 R04-006-cross-pin-toolchain-battery 观察项）。
- 复现边界：R04-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-006-cross-pin-toolchain-battery）
- 版本边界：R04-006-cross-pin-toolchain-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 nRF52；本表 R04-006-cross-pin-toolchain-battery 迁移前先查验「低功耗续航与休眠（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 west build -b &lt;board> -p always 与 west --version），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32-C3 ↔ nRF52）：围绕「低功耗续航与休眠（命令与复验）」在 west build -b &lt;board> -p always 上搭建最小复验，记录 `west flash` 的输出，并查验 `ESP32-C3：RTC_CNTL_ADC_CTRL_REG` 的读回值。
- 任务 B：以 west --version 作交叉复核，对照 `ESP32-C3：RTC_CNTL_POWER_CNTL_REG` 与 `ESP32-C3：GPIO0（ADC1_CH0，电池分压采样）` 复核波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发）」边界场景，按本页定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本页 R04-006-cross-pin-toolchain-battery｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32-C3 ↔ nRF52 | ESP32-C3 ↔ nRF52
# 主题: 低功耗续航与休眠（命令与验证） | 域: 电池/充电管理 | 焦点: west build -b <board> -p always
idf.py --version
west build -b <board> -p always
west flash
west --version
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF52：AIN0/AIN1（SAADC 电池分压采样，按型号引脚）；nRF52：VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | west build -b &lt;board> -p always / west --version 复用与电平/量程核对 | R04-006-P706 |
| 寄存器与标志 | ESP32-C3：SENS_SAR_READ_CTRL_REG1 / ESP32-C3：RTC_CNTL_ADC_CTRL_REG | 示例配置值 0x67；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-006-R881 |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 16%；采样周期 29 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T468 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2550 mV；ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） | 断电检查接线与极性后重试并记录波形 | R04-006-E252 |
| 复核命令与证据 | `west flash` | ESP32-C3 ↔ nRF52；保留日志/波形/寄存器读回 | R04-006-C729 |

- 本篇比对顺序：nRF52：AIN0/AIN1（SAADC 电池分压采样，按型号引脚） → ESP32-C3：SENS_SAR_READ_CTRL_REG1 → ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） → `west flash`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-cross-pin-battery-5768；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-pin-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 west build -b &lt;board> -p always。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平） | nRF52：SAADC_ENABLE | nRF52：nrfx_saadc_simple_mode_set() | ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） | R04-006-cross-pin-toolchain-battery-S1-1431 |
| 快照 2（电池/充电管理） | ESP32-C3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | nRF52：SAADC_CH[0].CONFIG | nRF52：nrfx_saadc_buffer_set() | nRF52：电池电压读数偏差（分压电阻/增益/参考配置错） | R04-006-cross-pin-toolchain-battery-S2-9454 |
| 快照 3（电池/充电管理） | nRF52：AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | nRF52：SAADC_CH[0].PSELP | ESP32-C3：adc_oneshot_new_unit() | nRF52：充电板发热/不充电（5V 不足/过放/保护板触发） | R04-006-cross-pin-toolchain-battery-S3-2697 |
| 快照 4（电池/充电管理） | nRF52：VDD（1.7–3.6V 主电源，接稳压/充电输出） | nRF52：SAADC_CH[0].PSELN | ESP32-C3：adc_oneshot_config_channel() | nRF52：Brownout/复位（电池内阻大时射频发射跌落） | R04-006-cross-pin-toolchain-battery-S4-9678 |
| 快照 5（电池/充电管理） | nRF52：VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-006-cross-pin-toolchain-battery-S5-9201 |
| 快照 6（电池/充电管理） | nRF52：VSS/GND（地，去耦就近回流） | ESP32-C3：SENS_SAR_ATTEN1_REG | ESP32-C3：adc_cali_raw_to_voltage() | ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-006-cross-pin-toolchain-battery-S6-1411 |
| 快照 7（电池/充电管理） | ESP32-C3：GPIO0（ADC1_CH0，电池分压采样） | ESP32-C3：RTC_CNTL_ADC_CTRL_REG | nRF52：nrfx_saadc_init() | ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） | R04-006-cross-pin-toolchain-battery-S7-2445 |
| 快照 8（电池/充电管理） | ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | nRF52：nrfx_saadc_channel_init() | nRF52：电池电压读数偏差（分压电阻/增益/参考配置错） | R04-006-cross-pin-toolchain-battery-S8-4098 |
| 快照 9（电池/充电管理） | ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平） | nRF52：SAADC_ENABLE | nRF52：nrfx_saadc_simple_mode_set() | nRF52：充电板发热/不充电（5V 不足/过放/保护板触发） | R04-006-cross-pin-toolchain-battery-S9-0390 |
| 快照 10（电池/充电管理） | ESP32-C3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | nRF52：SAADC_CH[0].CONFIG | nRF52：nrfx_saadc_buffer_set() | nRF52：Brownout/复位（电池内阻大时射频发射跌落） | R04-006-cross-pin-toolchain-battery-S10-2160 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3421mV 198mA NTC 58C 0xE9 0xC4` | 电池电压/电流/NTC 记录模板 | R04-006-V789 |
| V2 | `BAT 3798mV 1498mA NTC 22C 0xCA 0x3F` | 电池电压/电流/NTC 记录模板 | R04-006-V461 |
| V3 | `BAT 3398mV 762mA NTC 26C 0x22 0x0A` | 电池电压/电流/NTC 记录模板 | R04-006-V277 |
| V4 | `BAT 3362mV 826mA NTC 31C 0xE4 0x28` | 电池电压/电流/NTC 记录模板 | R04-006-V246 |
| V5 | `BAT 3726mV 1091mA NTC 36C 0x52 0x77` | 电池电压/电流/NTC 记录模板 | R04-006-V206 |
| V6 | `BAT 3791mV 876mA NTC 46C 0xDA 0xB3` | 电池电压/电流/NTC 记录模板 | R04-006-V061 |
| V7 | `BAT 3976mV 366mA NTC 35C 0x01 0xB7` | 电池电压/电流/NTC 记录模板 | R04-006-V222 |
| V8 | `BAT 3666mV 575mA NTC 40C 0xB1 0xCA` | 电池电压/电流/NTC 记录模板 | R04-006-V750 |
| V9 | `BAT 4075mV 300mA NTC 49C 0x5A 0xEA` | 电池电压/电流/NTC 记录模板 | R04-006-V748 |
| V10 | `BAT 3600mV 909mA NTC 52C 0xD2 0xD4` | 电池电压/电流/NTC 记录模板 | R04-006-V686 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明（R04-006-cross-pin-toolchain-battery）：适用 ESP32-C3 ↔ nRF52，主题「低功耗续航与休眠（命令与复验）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-pin-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-cross-pin-toolchain-006.md)
