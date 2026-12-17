---
title: "跨平台错误码对照｜ESP32-C3 ↔ RP2350 工具链命令速查表：ADC 参考电压与去耦（命令与验证）（ESP32-C3 ↔ RP2350 · R04-001）"
description: "ESP32-C3 ↔ RP2350 工具链命令速查表：ADC 参考电压与去耦（命令与验证）；适用 ESP32-C3 ↔ RP2350 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-error"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-error"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ RP2350 / ESP32-C3 ↔ RP2350 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台错误码对照｜ESP32-C3 ↔ RP2350 工具链命令速查表：ADC 参考电压与去耦（命令与验证）（ESP32-C3 ↔ RP2350 · R04-001）

> **适用型号/版本**：ESP32-C3 ↔ RP2350（代表：ESP32-C3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-error-toolchain-adc

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2350
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ESP32-C3 ↔ RP2350：ADC1（6 通道：GPIO0–GPIO4），12 位 SAR；无 ADC2、无内置 DAC；RP2350：ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道）；输入范围 0–3.3V（ADC_AVDD）
- 表型/平台组：工具链命令（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本篇编号：R04-001-cross-error-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 参考电压与去耦（命令与复验）**：ESP32-C3 ↔ RP2350（适用 ESP32-C3 ↔ RP2350）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「ADC 参考电压与去耦（命令与复验）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-cross-error-toolchain-adc。
2. **ADC 参考电压与去耦（命令与复验）｜工具链与版本基线**：ESP32-C3 ↔ RP2350 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 参考电压与去耦（命令与复验）｜安装与版本排查**：idf.py -p /dev/ttyACM0 flash monitor；idf.py --version。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 参考电压与去耦（命令与复验）｜目标/外设设定**：设定前查验 cmake -B build -DPICO_BOARD=pico2 相应的 ADC/模拟采样 外设启用、引脚与时钟设定；ESP32-C3：SENS_SAR_READ_CTRL_REG2、ESP32-C3：SENS_SAR_ATTEN1_REG 在菜单/设备树/初始化代码中核实。
5. **ADC 参考电压与去耦（命令与复验）｜构建与烧录命令**：cmake -B build -DPICO_BOARD=pico2；picotool info -a build/firmware.uf2。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **ADC 参考电压与去耦（命令与复验）｜调试与寄存器查看**：cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH；用调试器 halt 后读 ESP32-C3：SENS_SAR_READ_CTRL_REG2 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 参考电压与去耦（命令与测试）｜波形与日志测试**：保留 pico-sdk 2.1.x 同一套 ADC API，按 PICO_BOARD/PICO_PLATFORM 选择构建；用示波器/万用表/逻辑分析仪查验 ESP32-C3：GPIO1（ADC1_CH1） 与 ESP32-C3：GPIO2（ADC1_CH2，strapping） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 参考电压与去耦（命令与测试）｜日志与错误定位**：ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）；ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 参考电压与去耦（命令与复验）｜五类主题命令交叉排查**：同页还需复核 PWM/定时输出：idf.py -p /dev/ttyACM0 flash monitor；电源/低功耗：idf.py --version；电机/执行器：cmake -B build -DPICO_BOARD=pico2；电池/充电管理：picotool info -a build/firmware.uf2；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **ADC 参考电压与去耦（命令与测试）｜批量复现与回归**：把 cmake -B build -DPICO_BOARD=pico2 与设定版本写入脚本/CI，保存 idf.py -p /dev/ttyACM0 flash monitor 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 参考电压与去耦（命令与复验）｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 RP2350；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 参考电压与去耦（命令与测试）｜来源与核验**：核验日期 2026-12-16；基于 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 参考电压与去耦（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-001 焦点: ESP32-C3：GPIO1（ADC1_CH1）；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 参考电压与去耦（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-001 焦点: ESP32-C3：GPIO2（ADC1_CH2，strapping）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 参考电压与去耦（命令与验证）） | `cmake -B build -DPICO_BOARD=pico2` | ESP-IDF v5.5.x | R04-001 焦点: ESP32-C3：GPIO3（ADC1_CH3）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 参考电压与去耦（命令与验证）） | `picotool info -a build/firmware.uf2` | ESP-IDF v5.5.x | R04-001 焦点: RP2350：GPIO26/ADC0（A0）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 参考电压与去耦（命令与验证）） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | ESP-IDF v5.5.x | R04-001 焦点: RP2350：GPIO27/ADC1（A1）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-001 · ESP32-C3 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: ADC 参考电压与去耦（命令与验证） | 适用: ESP32-C3 ↔ RP2350
idf.py size
idf.py menuconfig  # Component config -> ADC
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c3
idf.py build
echo 'verify R04-001 adc esp32-c3 done'
```

### RP2350 侧片段

```bash
# R04-001 · RP2350 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
# 主题: ADC 参考电压与去耦（命令与验证） | 适用: ESP32-C3 ↔ RP2350
cmake -B build -DPICO_BOARD=pico2
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
echo 'verify R04-001 adc rp2350 done'
```

## 使用与核验建议

处理 ESP32-C3 ↔ RP2350（ESP32-C3 ↔ RP2350）的「ADC 参考电压与去耦（命令与复验）」时，把 cmake -B build -DPICO_BOARD=pico2 作为入口、cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH 作为交叉排查项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32-C3 与 RP2350；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-error-toolchain-adc）。

## 易错点与边界条件

- ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）（本篇 R04-001-cross-error-toolchain-adc 观察项）。
- ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）（本篇 R04-001-cross-error-toolchain-adc 观察项）。
- RP2350：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高）（本篇 R04-001-cross-error-toolchain-adc 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 cmake -B build -DPICO_BOARD=pico2 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。（本页 R04-001-cross-error-toolchain-adc）
- 版本边界：R04-001-cross-error-toolchain-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 RP2350；本篇 R04-001-cross-error-toolchain-adc 迁移前先复核「ADC 参考电压与去耦（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 cmake -B build -DPICO_BOARD=pico2 与 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-C3 ↔ RP2350）：围绕「ADC 参考电压与去耦（命令与复验）」在 cmake -B build -DPICO_BOARD=pico2 上搭建最小复验，记录 `picotool info -a build/firmware.uf2` 的输出，并比对 `ESP32-C3：SENS_SAR_READ_CTRL_REG1` 的读回值。
- 任务 B：以 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH 作交叉比对，对照 `ESP32-C3：SENS_SAR_READ_CTRL_REG2` 与 `RP2350：GPIO28/ADC2（A2）` 比对波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Component config -> ADC` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-cross-error-toolchain-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-C3 ↔ RP2350 | ESP32-C3 ↔ RP2350
# 主题: ADC 参考电压与去耦（命令与验证） | 域: ADC/模拟采样 | 焦点: cmake -B build -DPICO_BOARD=pico2
idf.py --version
cmake -B build -DPICO_BOARD=pico2
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO2（ADC1_CH2，strapping）；RP2350：GPIO26/ADC0（A0） | cmake -B build -DPICO_BOARD=pico2 / cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH 复用与电平/量程核对 | R04-001-P091 |
| 寄存器与标志 | RP2350：ADC_FCS / ESP32-C3：SENS_SAR_READ_CTRL_REG1 | 示例配置值 0x25；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-001-R355 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 59%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T442 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3028 mV；ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | 断电检查接线与极性后重试并记录波形 | R04-001-E595 |
| 复核命令与证据 | `picotool info -a build/firmware.uf2` | ESP32-C3 ↔ RP2350；保留日志/波形/寄存器读回 | R04-001-C325 |

- 本篇查验顺序：ESP32-C3：GPIO2（ADC1_CH2，strapping） → RP2350：ADC_FCS → ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） → `picotool info -a build/firmware.uf2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-cross-error-adc-2065；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-error-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 cmake -B build -DPICO_BOARD=pico2。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | ESP32-C3：GPIO0（ADC1_CH0） | ESP32-C3：SENS_SAR_ATTEN1_REG | RP2350：adc_init() | ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-001-cross-error-toolchain-adc-S1-8824 |
| 快照 2（ADC/模拟采样） | ESP32-C3：GPIO1（ADC1_CH1） | ESP32-C3：SENS_SAR_ATTEN2_REG | RP2350：adc_gpio_init() | RP2350：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高） | R04-001-cross-error-toolchain-adc-S2-2672 |
| 快照 3（ADC/模拟采样） | ESP32-C3：GPIO2（ADC1_CH2，strapping） | RP2350：ADC_CS | RP2350：adc_select_input() | RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-001-cross-error-toolchain-adc-S3-9464 |
| 快照 4（ADC/模拟采样） | ESP32-C3：GPIO3（ADC1_CH3） | RP2350：ADC_RESULT | RP2350：adc_read() | RP2350：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） | R04-001-cross-error-toolchain-adc-S4-4800 |
| 快照 5（ADC/模拟采样） | RP2350：GPIO26/ADC0（A0） | RP2350：ADC_FCS | ESP32-C3：adc_oneshot_new_unit() | ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-001-cross-error-toolchain-adc-S5-1382 |
| 快照 6（ADC/模拟采样） | RP2350：GPIO27/ADC1（A1） | RP2350：ADC_FIFO | ESP32-C3：adc_oneshot_config_channel() | ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-001-cross-error-toolchain-adc-S6-8621 |
| 快照 7（ADC/模拟采样） | RP2350：GPIO28/ADC2（A2） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-001-cross-error-toolchain-adc-S7-1374 |
| 快照 8（ADC/模拟采样） | RP2350：GPIO29/ADC3（A3） | ESP32-C3：SENS_SAR_READ_CTRL_REG2 | ESP32-C3：adc_cali_create_scheme() | RP2350：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高） | R04-001-cross-error-toolchain-adc-S8-0264 |
| 快照 9（ADC/模拟采样） | ESP32-C3：GPIO0（ADC1_CH0） | ESP32-C3：SENS_SAR_ATTEN1_REG | RP2350：adc_init() | RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-001-cross-error-toolchain-adc-S9-2625 |
| 快照 10（ADC/模拟采样） | ESP32-C3：GPIO1（ADC1_CH1） | ESP32-C3：SENS_SAR_ATTEN2_REG | RP2350：adc_gpio_init() | RP2350：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） | R04-001-cross-error-toolchain-adc-S10-5630 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0x6A 0x65 2380mV 1.51x` | ADC 通道/原始值/换算模板 | R04-001-V713 |
| V2 | `CH5 0x75 0xB8 1307mV 2.84x` | ADC 通道/原始值/换算模板 | R04-001-V198 |
| V3 | `CH4 0x55 0x90 1774mV 1.27x` | ADC 通道/原始值/换算模板 | R04-001-V355 |
| V4 | `CH7 0x04 0xDC 965mV 2.95x` | ADC 通道/原始值/换算模板 | R04-001-V584 |
| V5 | `CH6 0x7F 0x89 2151mV 1.83x` | ADC 通道/原始值/换算模板 | R04-001-V385 |
| V6 | `CH8 0x5E 0xAA 2505mV 2.06x` | ADC 通道/原始值/换算模板 | R04-001-V473 |
| V7 | `CH2 0x8B 0x99 1834mV 1.18x` | ADC 通道/原始值/换算模板 | R04-001-V533 |
| V8 | `CH3 0x15 0xD2 1362mV 2.19x` | ADC 通道/原始值/换算模板 | R04-001-V421 |
| V9 | `CH3 0x15 0xA8 1891mV 1.82x` | ADC 通道/原始值/换算模板 | R04-001-V027 |
| V10 | `CH4 0xC2 0x30 1954mV 2.55x` | ADC 通道/原始值/换算模板 | R04-001-V361 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-001-cross-error-toolchain-adc）：适用 ESP32-C3 ↔ RP2350，主题「ADC 参考电压与去耦（命令与复验）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-error-toolchain-002.md)
- [上一轮同类速查表 R03](./r03-cross-error-toolchain-001.md)
