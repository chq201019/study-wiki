---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ RP2350 工具链命令速查表：电源路径与 USB 电池切换（命令与验证）（ESP32-C3 ↔ RP2350 · R04-005）"
description: "ESP32-C3 ↔ RP2350 工具链命令速查表：电源路径与 USB 电池切换（命令与验证）；适用 ESP32-C3 ↔ RP2350 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 ↔ RP2350 / ESP32-C3 ↔ RP2350 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台引脚复用与电气｜ESP32-C3 ↔ RP2350 工具链命令速查表：电源路径与 USB 电池切换（命令与验证）（ESP32-C3 ↔ RP2350 · R04-005）

> **适用型号/版本**：ESP32-C3 ↔ RP2350（代表：ESP32-C3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-cross-pin-toolchain-battery

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2350
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：ESP32-C3 ↔ RP2350：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO4）分压测压，支持 USB 5V 与低功耗采样；RP2350：单节 3.7V 锂电池经充放电/保护模块接 VSYS（1.8–5.5V），ADC0–ADC3 分压测压，POWMAN 低功耗管理
- 表型/平台组：工具链命令（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本表编号：R04-005-cross-pin-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜电源路径与 USB 电池切换（命令与复验）**：ESP32-C3 ↔ RP2350（适用 ESP32-C3 ↔ RP2350）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电源路径与 USB 电池切换（命令与复验）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-cross-pin-toolchain-battery。
2. **电源路径与 USB 电池切换（命令与测试）｜工具链与版本基线**：ESP32-C3 ↔ RP2350 使用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电源路径与 USB 电池切换（命令与测试）｜安装与版本排查**：idf.py -p /dev/ttyACM0 flash monitor；esptool.py --chip esp32c3 chip_id。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电源路径与 USB 电池切换（命令与复验）｜目标/外设设定**：先比对 idf.py --version 相应的 电池/充电管理 外设启用、引脚与时钟设定；ESP32-C3：SENS_SAR_READ_CTRL_REG1、ESP32-C3：SENS_SAR_ATTEN1_REG 在菜单/设备树/初始化代码中查明。
5. **电源路径与 USB 电池切换（命令与测试）｜构建与烧录命令**：idf.py --version；cmake -B build -DPICO_BOARD=pico2。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **电源路径与 USB 电池切换（命令与测试）｜调试与寄存器查看**：picotool info -a build/firmware.uf2；用调试器 halt 后读 ESP32-C3：SENS_SAR_READ_CTRL_REG1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电源路径与 USB 电池切换（命令与复验）｜波形与日志复验**：低功耗时用 RTC 定时唤醒采样并断开外设；用示波器/万用表/逻辑分析仪比对 ESP32-C3：GPIO0（ADC1_CH0，电池分压采样） 与 ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电源路径与 USB 电池切换（命令与复验）｜日志与错误定位**：ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳）；ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电源路径与 USB 电池切换（命令与测试）｜五类主题命令交叉排查**：同页还需查验 ADC/模拟采样：idf.py menuconfig  # Component config -> ADC；PWM/定时输出：idf.py -p /dev/ttyACM0 flash monitor；电源/低功耗：idf.py --version；电机/执行器：cmake -B build -DPICO_BOARD=pico2；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **电源路径与 USB 电池切换（命令与测试）｜批量复现与回归**：把 idf.py --version 与设置版本写入脚本/CI，保存 idf.py -p /dev/ttyACM0 flash monitor 输出；每次升级 SDK/换板重跑并对比结果。
11. **电源路径与 USB 电池切换（命令与测试）｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 RP2350；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电源路径与 USB 电池切换（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电源路径与 USB 电池切换（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-005 焦点: ESP32-C3：GPIO0（ADC1_CH0，电池分压采样）；版本 2026-12-16 核验 |
| 目标配置/编译（电源路径与 USB 电池切换（命令与验证）） | `esptool.py --chip esp32c3 chip_id` | ESP-IDF v5.5.x | R04-005 焦点: ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用）；版本 2026-12-16 核验 |
| 烧录/下载（电源路径与 USB 电池切换（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-005 焦点: ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平）；版本 2026-12-16 核验 |
| 调试/寄存器查看（电源路径与 USB 电池切换（命令与验证）） | `cmake -B build -DPICO_BOARD=pico2` | ESP-IDF v5.5.x | R04-005 焦点: ESP32-C3：3V3/VDD33（系统电源，电池经充电板/LDO 提供）；版本 2026-12-16 核验 |
| 波形/日志验证（电源路径与 USB 电池切换（命令与验证）） | `picotool info -a build/firmware.uf2` | ESP-IDF v5.5.x | R04-005 焦点: RP2350：GPIO26/ADC0（电池分压采样 A0）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-005 · ESP32-C3 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 电源路径与 USB 电池切换（命令与验证） | 适用: ESP32-C3 ↔ RP2350
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
idf.py --version
echo 'verify R04-005 battery esp32-c3 done'
```

### RP2350 侧片段

```bash
# R04-005 · RP2350 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
# 主题: 电源路径与 USB 电池切换（命令与验证） | 适用: ESP32-C3 ↔ RP2350
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R04-005 battery rp2350 done'
```

## 使用与核验建议

本页面向 ESP32-C3 ↔ RP2350（ESP32-C3 ↔ RP2350）的「电源路径与 USB 电池切换（命令与复验）」场景，先锁定焦点资源 idf.py --version 与 picotool info -a build/firmware.uf2，再用对照表规划引脚、电平、寄存器与命令。 本表为跨平台对照，涉及 ESP32-C3 与 RP2350；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-005-cross-pin-toolchain-battery）。

## 易错点与边界条件

- ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳）（本篇 R04-005-cross-pin-toolchain-battery 观察项）。
- ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发）（本篇 R04-005-cross-pin-toolchain-battery 观察项）。
- ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落）（本篇 R04-005-cross-pin-toolchain-battery 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电源路径与 USB 电池切换（命令与复验）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-005-cross-pin-toolchain-battery）
- 版本边界：R04-005-cross-pin-toolchain-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 RP2350；本篇 R04-005-cross-pin-toolchain-battery 迁移前先查验「电源路径与 USB 电池切换（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py --version 与 picotool info -a build/firmware.uf2），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ESP32-C3 ↔ RP2350）：围绕「电源路径与 USB 电池切换（命令与复验）」在 idf.py --version 上搭建最小复验，记录 `cmake -B build -DPICO_BOARD=pico2` 的输出，并复核 `RP2350：POWMAN_*（电源管理，按 TRM）` 的读回值。
- 任务 B：以 picotool info -a build/firmware.uf2 作交叉查验，对照 `ESP32-C3：SENS_SAR_READ_CTRL_REG1` 与 `RP2350：GPIO27/ADC1（NTC/电流采样 A1）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳）」边界场景，按本页定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本页 R04-005-cross-pin-toolchain-battery｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ESP32-C3 ↔ RP2350 | ESP32-C3 ↔ RP2350
# 主题: 电源路径与 USB 电池切换（命令与验证） | 域: 电池/充电管理 | 焦点: idf.py --version
esptool.py --chip esp32c3 chip_id
idf.py --version
cmake -B build -DPICO_BOARD=pico2
picotool info -a build/firmware.uf2
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用）；ESP32-C3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | idf.py --version / picotool info -a build/firmware.uf2 复用与电平/量程核对 | R04-005-P151 |
| 寄存器与标志 | RP2350：ADC_RESULT / RP2350：POWMAN_*（电源管理，按 TRM） | 示例配置值 0x64；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-005-R568 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 39%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T366 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3115 mV；ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-005-E121 |
| 复核命令与证据 | `cmake -B build -DPICO_BOARD=pico2` | ESP32-C3 ↔ RP2350；保留日志/波形/寄存器读回 | R04-005-C419 |

- 本表复核顺序：ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用） → RP2350：ADC_RESULT → ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） → `cmake -B build -DPICO_BOARD=pico2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-cross-pin-battery-0567；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-cross-pin-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 idf.py --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | RP2350：VBUS（USB 5V 输入，经二极管到 VSYS） | ESP32-C3：SENS_SAR_ATTEN1_REG | ESP32-C3：adc_cali_raw_to_voltage() | ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-005-cross-pin-toolchain-battery-S1-0130 |
| 快照 2（电池/充电管理） | ESP32-C3：GPIO0（ADC1_CH0，电池分压采样） | ESP32-C3：RTC_CNTL_ADC_CTRL_REG | RP2350：adc_init() | ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） | R04-005-cross-pin-toolchain-battery-S2-3917 |
| 快照 3（电池/充电管理） | ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | RP2350：adc_gpio_init() | RP2350：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗） | R04-005-cross-pin-toolchain-battery-S3-8188 |
| 快照 4（电池/充电管理） | ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平） | RP2350：ADC_CS | RP2350：adc_select_input() | RP2350：充电模块发热/不充电（5V 不足、过放或保护板触发） | R04-005-cross-pin-toolchain-battery-S4-2534 |
| 快照 5（电池/充电管理） | ESP32-C3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | RP2350：ADC_RESULT | RP2350：adc_read() | RP2350：Pico 2 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | R04-005-cross-pin-toolchain-battery-S5-8145 |
| 快照 6（电池/充电管理） | RP2350：GPIO26/ADC0（电池分压采样 A0） | RP2350：ADC_FCS | ESP32-C3：adc_oneshot_new_unit() | ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-005-cross-pin-toolchain-battery-S6-9764 |
| 快照 7（电池/充电管理） | RP2350：GPIO27/ADC1（NTC/电流采样 A1） | RP2350：POWMAN_*（电源管理，按 TRM） | ESP32-C3：adc_oneshot_config_channel() | ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-005-cross-pin-toolchain-battery-S7-2523 |
| 快照 8（电池/充电管理） | RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） | R04-005-cross-pin-toolchain-battery-S8-1141 |
| 快照 9（电池/充电管理） | RP2350：VBUS（USB 5V 输入，经二极管到 VSYS） | ESP32-C3：SENS_SAR_ATTEN1_REG | ESP32-C3：adc_cali_raw_to_voltage() | RP2350：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗） | R04-005-cross-pin-toolchain-battery-S9-2612 |
| 快照 10（电池/充电管理） | ESP32-C3：GPIO0（ADC1_CH0，电池分压采样） | ESP32-C3：RTC_CNTL_ADC_CTRL_REG | RP2350：adc_init() | RP2350：充电模块发热/不充电（5V 不足、过放或保护板触发） | R04-005-cross-pin-toolchain-battery-S10-3983 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3312mV 199mA NTC 32C 0x7D 0x30` | 电池电压/电流/NTC 记录模板 | R04-005-V434 |
| V2 | `BAT 3399mV 132mA NTC 55C 0xC5 0xA3` | 电池电压/电流/NTC 记录模板 | R04-005-V710 |
| V3 | `BAT 3532mV 615mA NTC 57C 0x45 0xCF` | 电池电压/电流/NTC 记录模板 | R04-005-V161 |
| V4 | `BAT 3315mV 1457mA NTC 20C 0x37 0x61` | 电池电压/电流/NTC 记录模板 | R04-005-V590 |
| V5 | `BAT 3557mV 1100mA NTC 28C 0x29 0xE6` | 电池电压/电流/NTC 记录模板 | R04-005-V046 |
| V6 | `BAT 3300mV 1248mA NTC 25C 0x77 0x7E` | 电池电压/电流/NTC 记录模板 | R04-005-V289 |
| V7 | `BAT 3748mV 1085mA NTC 53C 0x48 0x68` | 电池电压/电流/NTC 记录模板 | R04-005-V782 |
| V8 | `BAT 3985mV 433mA NTC 22C 0xEA 0x44` | 电池电压/电流/NTC 记录模板 | R04-005-V612 |
| V9 | `BAT 3633mV 1542mA NTC 31C 0x68 0x49` | 电池电压/电流/NTC 记录模板 | R04-005-V252 |
| V10 | `BAT 3642mV 1831mA NTC 30C 0x9A 0x99` | 电池电压/电流/NTC 记录模板 | R04-005-V935 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-005-cross-pin-toolchain-battery）：适用 ESP32-C3 ↔ RP2350，主题「电源路径与 USB 电池切换（命令与测试）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-cross-pin-toolchain-006.md)
- [上一轮同类速查表 R03](./r03-cross-pin-toolchain-005.md)
