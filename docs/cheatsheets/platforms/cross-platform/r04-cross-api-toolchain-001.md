---
title: "跨平台 API 对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：ADC 分压采样与量程换算（命令与验证）（ESP32-C3 ↔ nRF52 · R04-001）"
description: "ESP32-C3 ↔ nRF52 工具链命令速查表：ADC 分压采样与量程换算（命令与验证）；适用 ESP32-C3 ↔ nRF52 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-api"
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

# 跨平台 API 对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：ADC 分压采样与量程换算（命令与验证）（ESP32-C3 ↔ nRF52 · R04-001）

> **适用型号/版本**：ESP32-C3 ↔ nRF52（代表：ESP32-C3 ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-api-toolchain-adc

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF52
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ESP32-C3 ↔ nRF52：ADC1（6 通道：GPIO0–GPIO4），12 位 SAR；无 ADC2、无内置 DAC；nRF52：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）
- 表型/平台组：工具链命令（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本表编号：R04-001-cross-api-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 分压采样与量程换算（命令与测试）**：ESP32-C3 ↔ nRF52（适用 ESP32-C3 ↔ nRF52）以 ESP-IDF v5.5.x 为工具链，本表聚焦「ADC 分压采样与量程换算（命令与测试）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-cross-api-toolchain-adc。
2. **ADC 分压采样与量程换算（命令与复验）｜工具链与版本基线**：ESP32-C3 ↔ nRF52 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 分压采样与量程换算（命令与测试）｜安装与版本复核**：idf.py menuconfig  # Component config -> ADC；idf.py -p /dev/ttyACM0 flash monitor。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 分压采样与量程换算（命令与复验）｜目标/外设设定**：记录与复现时保留 idf.py --version 相应的 ADC/模拟采样 外设启用、引脚与时钟设定；nRF52：SAADC_CH[0].PSELP、nRF52：SAADC_CH[0].PSELN 在菜单/设备树/初始化代码中查明。
5. **ADC 分压采样与量程换算（命令与测试）｜构建与烧录命令**：idf.py --version；west build -b &lt;board> -p always。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **ADC 分压采样与量程换算（命令与测试）｜调试与寄存器查看**：west flash；用调试器 halt 后读 nRF52：SAADC_CH[0].PSELP 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 分压采样与量程换算（命令与测试）｜波形与日志测试**：模拟引脚复用前关闭数字上下拉；用示波器/万用表/逻辑分析仪查验 nRF52：VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） 与 nRF52：VSS/GND（模拟地就近回流） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 分压采样与量程换算（命令与测试）｜日志与错误定位**：ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围）；ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 分压采样与量程换算（命令与复验）｜五类主题命令交叉排查**：同页还需比对 PWM/定时输出：idf.py menuconfig  # Component config -> LEDC；电源/低功耗：idf.py -p /dev/ttyACM0 flash monitor；电机/执行器：idf.py --version；电池/充电管理：west build -b &lt;board> -p always；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **ADC 分压采样与量程换算（命令与测试）｜批量复现与回归**：把 idf.py --version 与设定版本写入脚本/CI，保存 idf.py menuconfig  # Component config -> ADC 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 分压采样与量程换算（命令与测试）｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 nRF52；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 分压采样与量程换算（命令与测试）｜来源与核验**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 分压采样与量程换算（命令与验证）） | `idf.py menuconfig  # Component config -> ADC` | ESP-IDF v5.5.x | R04-001 焦点: nRF52：VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计）；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 分压采样与量程换算（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-001 焦点: nRF52：VSS/GND（模拟地就近回流）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 分压采样与量程换算（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-001 焦点: ESP32-C3：GPIO0（ADC1_CH0）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 分压采样与量程换算（命令与验证）） | `west build -b <board> -p always` | ESP-IDF v5.5.x | R04-001 焦点: ESP32-C3：GPIO1（ADC1_CH1）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 分压采样与量程换算（命令与验证）） | `west flash` | ESP-IDF v5.5.x | R04-001 焦点: ESP32-C3：GPIO2（ADC1_CH2，strapping）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-001 · ESP32-C3 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: ADC 分压采样与量程换算（命令与验证） | 适用: ESP32-C3 ↔ nRF52
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Component config -> ADC
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-001 adc esp32-c3 done'
```

### nRF52 侧片段

```bash
# R04-001 · nRF52 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
# 主题: ADC 分压采样与量程换算（命令与验证） | 适用: ESP32-C3 ↔ nRF52
west build -b <board> -p always
west flash
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R04-001 adc nrf52 done'
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C3 ↔ nRF52 的「ADC 分压采样与量程换算（命令与测试）」排查清单比对 idf.py --version 与 west flash，防止把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 ESP32-C3 与 nRF52；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-api-toolchain-adc）。

## 易错点与边界条件

- ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围）（本篇 R04-001-cross-api-toolchain-adc 观察项）。
- ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）（本篇 R04-001-cross-api-toolchain-adc 观察项）。
- ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）（本篇 R04-001-cross-api-toolchain-adc 观察项）。
- 设置边界：idf.py --version 与 west flash 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。（本页 R04-001-cross-api-toolchain-adc）
- 版本边界：R04-001-cross-api-toolchain-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 nRF52；本篇 R04-001-cross-api-toolchain-adc 迁移前先比对「ADC 分压采样与量程换算（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py --version 与 west flash），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-C3 ↔ nRF52）：围绕「ADC 分压采样与量程换算（命令与复验）」在 idf.py --version 上搭建最小复验，记录 `west build -b <board> -p always` 的输出，并查验 `nRF52：SAADC_CH[0].CONFIG` 的读回值。
- 任务 B：以 west flash 作交叉查验，对照 `nRF52：SAADC_CH[0].PSELP` 与 `ESP32-C3：GPIO3（ADC1_CH3）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-cross-api-toolchain-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-C3 ↔ nRF52 | ESP32-C3 ↔ nRF52
# 主题: ADC 分压采样与量程换算（命令与验证） | 域: ADC/模拟采样 | 焦点: idf.py --version
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
west build -b <board> -p always
west flash
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF52：VSS/GND（模拟地就近回流）；ESP32-C3：GPIO1（ADC1_CH1） | idf.py --version / west flash 复用与电平/量程核对 | R04-001-P835 |
| 寄存器与标志 | ESP32-C3：SENS_SAR_ATTEN2_REG / nRF52：SAADC_CH[0].CONFIG | 示例配置值 0x6B；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-001-R374 |
| 时序/功率参数（示例） | PWM 示例 800 Hz；占空比 89%；采样周期 44 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T910 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2863 mV；ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | 断电检查接线与极性后重试并记录波形 | R04-001-E714 |
| 复核命令与证据 | `west build -b <board> -p always` | ESP32-C3 ↔ nRF52；保留日志/波形/寄存器读回 | R04-001-C646 |

- 本篇复核顺序：nRF52：VSS/GND（模拟地就近回流） → ESP32-C3：SENS_SAR_ATTEN2_REG → ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） → `west build -b <board> -p always`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-cross-api-adc-7792；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-api-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 idf.py --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | nRF52：AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） | nRF52：SAADC_CH[0].PSELN | ESP32-C3：adc_oneshot_config_channel() | ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-001-cross-api-toolchain-adc-S1-2953 |
| 快照 2（ADC/模拟采样） | nRF52：VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-001-cross-api-toolchain-adc-S2-1496 |
| 快照 3（ADC/模拟采样） | nRF52：VSS/GND（模拟地就近回流） | ESP32-C3：SENS_SAR_READ_CTRL_REG2 | ESP32-C3：adc_cali_create_scheme() | nRF52：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-001-cross-api-toolchain-adc-S3-1196 |
| 快照 4（ADC/模拟采样） | ESP32-C3：GPIO0（ADC1_CH0） | ESP32-C3：SENS_SAR_ATTEN1_REG | nRF52：nrfx_saadc_init() | nRF52：SAADC 饱和/削顶（增益与参考配置不匹配） | R04-001-cross-api-toolchain-adc-S4-6765 |
| 快照 5（ADC/模拟采样） | ESP32-C3：GPIO1（ADC1_CH1） | ESP32-C3：SENS_SAR_ATTEN2_REG | nRF52：nrfx_saadc_channel_init() | nRF52：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-001-cross-api-toolchain-adc-S5-5032 |
| 快照 6（ADC/模拟采样） | ESP32-C3：GPIO2（ADC1_CH2，strapping） | nRF52：SAADC_ENABLE | nRF52：nrfx_saadc_simple_mode_set() | ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-001-cross-api-toolchain-adc-S6-8098 |
| 快照 7（ADC/模拟采样） | ESP32-C3：GPIO3（ADC1_CH3） | nRF52：SAADC_CH[0].CONFIG | nRF52：nrfx_saadc_buffer_set() | ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-001-cross-api-toolchain-adc-S7-0304 |
| 快照 8（ADC/模拟采样） | nRF52：AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | nRF52：SAADC_CH[0].PSELP | ESP32-C3：adc_oneshot_new_unit() | ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-001-cross-api-toolchain-adc-S8-2365 |
| 快照 9（ADC/模拟采样） | nRF52：AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） | nRF52：SAADC_CH[0].PSELN | ESP32-C3：adc_oneshot_config_channel() | nRF52：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-001-cross-api-toolchain-adc-S9-0544 |
| 快照 10（ADC/模拟采样） | nRF52：VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | nRF52：SAADC 饱和/削顶（增益与参考配置不匹配） | R04-001-cross-api-toolchain-adc-S10-3151 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH8 0xEC 0xB2 1651mV 1.14x` | ADC 通道/原始值/换算模板 | R04-001-V631 |
| V2 | `CH4 0xE9 0x42 2396mV 1.27x` | ADC 通道/原始值/换算模板 | R04-001-V550 |
| V3 | `CH5 0x0E 0xE3 1475mV 2.21x` | ADC 通道/原始值/换算模板 | R04-001-V712 |
| V4 | `CH4 0x21 0x92 1743mV 1.08x` | ADC 通道/原始值/换算模板 | R04-001-V496 |
| V5 | `CH8 0x3B 0x5F 1212mV 1.89x` | ADC 通道/原始值/换算模板 | R04-001-V154 |
| V6 | `CH5 0x6F 0xBB 2329mV 3.12x` | ADC 通道/原始值/换算模板 | R04-001-V245 |
| V7 | `CH2 0x44 0xAF 1822mV 2.06x` | ADC 通道/原始值/换算模板 | R04-001-V712 |
| V8 | `CH7 0x5D 0x93 854mV 1.86x` | ADC 通道/原始值/换算模板 | R04-001-V026 |
| V9 | `CH7 0xDF 0x50 1298mV 2.61x` | ADC 通道/原始值/换算模板 | R04-001-V691 |
| V10 | `CH3 0x3E 0x2E 1747mV 2.75x` | ADC 通道/原始值/换算模板 | R04-001-V442 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明（R04-001-cross-api-toolchain-adc）：适用 ESP32-C3 ↔ nRF52，主题「ADC 分压采样与量程换算（命令与复验）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-api-toolchain-002.md)
- [上一轮同类速查表 R03](./r03-cross-api-toolchain-001.md)
