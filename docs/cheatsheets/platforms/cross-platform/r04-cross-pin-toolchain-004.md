---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ RP2040 工具链命令速查表：电池保护板与均衡（命令与验证）（ESP32-C3 ↔ RP2040 · R04-004）"
description: "ESP32-C3 ↔ RP2040 工具链命令速查表：电池保护板与均衡（命令与验证）；适用 ESP32-C3 ↔ RP2040 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 ↔ RP2040 / ESP32-C3 ↔ RP2040 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
---

# 跨平台引脚复用与电气｜ESP32-C3 ↔ RP2040 工具链命令速查表：电池保护板与均衡（命令与验证）（ESP32-C3 ↔ RP2040 · R04-004）

> **适用型号/版本**：ESP32-C3 ↔ RP2040（代表：ESP32-C3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-pin-toolchain-battery

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2040
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：ESP32-C3 ↔ RP2040：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO4）分压测压，支持 USB 5V 与低功耗采样；RP2040：单节 3.7V 锂电池经充放电/保护模块接 VSYS（1.8–5.5V 输入），ADC0–ADC3 分压测压；USB 5V 与电池路径需管理
- 表型/平台组：工具链命令（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本表编号：R04-004-cross-pin-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池保护板与均衡（命令与复验）**：ESP32-C3 ↔ RP2040（适用 ESP32-C3 ↔ RP2040）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电池保护板与均衡（命令与复验）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-cross-pin-toolchain-battery。
2. **电池保护板与均衡（命令与复验）｜工具链与版本基线**：ESP32-C3 ↔ RP2040 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电池保护板与均衡（命令与复验）｜安装与版本查验**：cmake -B build -DPICO_BOARD=pico；picotool info -a build/firmware.uf2。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电池保护板与均衡（命令与复验）｜目标/外设设定**：设定前比对 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 相应的 电池/充电管理 外设启用、引脚与时钟设定；ESP32-C3：SENS_SAR_ATTEN1_REG、ESP32-C3：RTC_CNTL_ADC_CTRL_REG 在菜单/设备树/初始化代码中查明。
5. **电池保护板与均衡（命令与测试）｜构建与烧录命令**：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH；idf.py -p /dev/ttyACM0 flash monitor。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **电池保护板与均衡（命令与复验）｜调试与寄存器查看**：esptool.py --chip esp32c3 chip_id；用调试器 halt 后读 ESP32-C3：SENS_SAR_ATTEN1_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电池保护板与均衡（命令与测试）｜波形与日志测试**：C3 仅 ADC1（GPIO0–4），分压通道优先 GPIO0/1 并避开 strapping GPIO2；用示波器/万用表/逻辑分析仪查验 ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用） 与 ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电池保护板与均衡（命令与测试）｜日志与错误定位**：RP2040：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗）；RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电池保护板与均衡（命令与测试）｜五类主题命令交叉排查**：同页还需查验 ADC/模拟采样：cmake -B build -DPICO_BOARD=pico；PWM/定时输出：picotool info -a build/firmware.uf2；电源/低功耗：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH；电机/执行器：idf.py menuconfig  # Component config -> LEDC / PCNT；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **电池保护板与均衡（命令与测试）｜批量复现与回归**：把 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 与设置版本写入脚本/CI，保存 cmake -B build -DPICO_BOARD=pico 输出；每次升级 SDK/换板重跑并对比结果。
11. **电池保护板与均衡（命令与复验）｜迁移与版本切换**：本表为跨平台对照，涉及 ESP32-C3 与 RP2040；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电池保护板与均衡（命令与测试）｜来源与核验**：核验日期 2026-12-16；基于 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电池保护板与均衡（命令与验证）） | `cmake -B build -DPICO_BOARD=pico` | ESP-IDF v5.5.x | R04-004 焦点: ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用）；版本 2026-12-16 核验 |
| 目标配置/编译（电池保护板与均衡（命令与验证）） | `picotool info -a build/firmware.uf2` | ESP-IDF v5.5.x | R04-004 焦点: ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平）；版本 2026-12-16 核验 |
| 烧录/下载（电池保护板与均衡（命令与验证）） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | ESP-IDF v5.5.x | R04-004 焦点: ESP32-C3：3V3/VDD33（系统电源，电池经充电板/LDO 提供）；版本 2026-12-16 核验 |
| 调试/寄存器查看（电池保护板与均衡（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-004 焦点: RP2040：GPIO26/ADC0（电池分压采样 A0）；版本 2026-12-16 核验 |
| 波形/日志验证（电池保护板与均衡（命令与验证）） | `esptool.py --chip esp32c3 chip_id` | ESP-IDF v5.5.x | R04-004 焦点: RP2040：GPIO27/ADC1（NTC/电流采样 A1）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-004 · ESP32-C3 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 电池保护板与均衡（命令与验证） | 适用: ESP32-C3 ↔ RP2040
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
idf.py --version
echo 'verify R04-004 battery esp32-c3 done'
```

### RP2040 侧片段

```bash
# R04-004 · RP2040 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
# 主题: 电池保护板与均衡（命令与验证） | 适用: ESP32-C3 ↔ RP2040
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
cmake -B build -DPICO_BOARD=pico
picotool info -a build/firmware.uf2
echo 'verify R04-004 battery rp2040 done'
```

## 使用与核验建议

处理 ESP32-C3 ↔ RP2040（ESP32-C3 ↔ RP2040）的「电池保护板与均衡（命令与测试）」时，把 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 作为入口、esptool.py --chip esp32c3 chip_id 作为交叉查验项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32-C3 与 RP2040；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-cross-pin-toolchain-battery）。

## 易错点与边界条件

- RP2040：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗）（本篇 R04-004-cross-pin-toolchain-battery 观察项）。
- RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发）（本页 R04-004-cross-pin-toolchain-battery 观察项）。
- RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS）（本篇 R04-004-cross-pin-toolchain-battery 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-004-cross-pin-toolchain-battery）
- 版本边界：R04-004-cross-pin-toolchain-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 RP2040；本表 R04-004-cross-pin-toolchain-battery 迁移前先查验「电池保护板与均衡（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 与 esptool.py --chip esp32c3 chip_id），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32-C3 ↔ RP2040）：围绕「电池保护板与均衡（命令与测试）」在 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并查验 `ESP32-C3：SENS_SAR_READ_CTRL_REG1` 的读回值。
- 任务 B：以 esptool.py --chip esp32c3 chip_id 作交叉查验，对照 `ESP32-C3：SENS_SAR_ATTEN1_REG` 与 `RP2040：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「RP2040：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-cross-pin-toolchain-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32-C3 ↔ RP2040 | ESP32-C3 ↔ RP2040
# 主题: 电池保护板与均衡（命令与验证） | 域: 电池/充电管理 | 焦点: cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平）；RP2040：GPIO26/ADC0（电池分压采样 A0） | cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH / esptool.py --chip esp32c3 chip_id 复用与电平/量程核对 | R04-004-P324 |
| 寄存器与标志 | RP2040：ADC_FCS / ESP32-C3：SENS_SAR_READ_CTRL_REG1 | 示例配置值 0x19；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-004-R057 |
| 时序/功率参数（示例） | PWM 示例 100 Hz；占空比 23%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T424 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3198 mV；RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-004-E181 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C3 ↔ RP2040；保留日志/波形/寄存器读回 | R04-004-C390 |

- 本篇比对顺序：ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平） → RP2040：ADC_FCS → RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-cross-pin-battery-1593；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-pin-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | ESP32-C3：GPIO0（ADC1_CH0，电池分压采样） | ESP32-C3：RTC_CNTL_ADC_CTRL_REG | RP2040：adc_init() | RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发） | R04-004-cross-pin-toolchain-battery-S1-8761 |
| 快照 2（电池/充电管理） | ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | RP2040：adc_gpio_init() | RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | R04-004-cross-pin-toolchain-battery-S2-8264 |
| 快照 3（电池/充电管理） | ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平） | RP2040：ADC_CS | RP2040：adc_select_input() | ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-004-cross-pin-toolchain-battery-S3-8711 |
| 快照 4（电池/充电管理） | ESP32-C3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | RP2040：ADC_RESULT | RP2040：adc_read() | ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-004-cross-pin-toolchain-battery-S4-5036 |
| 快照 5（电池/充电管理） | RP2040：GPIO26/ADC0（电池分压采样 A0） | RP2040：ADC_FCS | ESP32-C3：adc_oneshot_new_unit() | ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） | R04-004-cross-pin-toolchain-battery-S5-4560 |
| 快照 6（电池/充电管理） | RP2040：GPIO27/ADC1（NTC/电流采样 A1） | RP2040：CLOCKS_SLEEP_EN0 | ESP32-C3：adc_oneshot_config_channel() | RP2040：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗） | R04-004-cross-pin-toolchain-battery-S6-2765 |
| 快照 7（电池/充电管理） | RP2040：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发） | R04-004-cross-pin-toolchain-battery-S7-6010 |
| 快照 8（电池/充电管理） | RP2040：VBUS（USB 5V 输入，经二极管到 VSYS） | ESP32-C3：SENS_SAR_ATTEN1_REG | ESP32-C3：adc_cali_raw_to_voltage() | RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | R04-004-cross-pin-toolchain-battery-S8-8674 |
| 快照 9（电池/充电管理） | ESP32-C3：GPIO0（ADC1_CH0，电池分压采样） | ESP32-C3：RTC_CNTL_ADC_CTRL_REG | RP2040：adc_init() | ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-004-cross-pin-toolchain-battery-S9-7941 |
| 快照 10（电池/充电管理） | ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | RP2040：adc_gpio_init() | ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-004-cross-pin-toolchain-battery-S10-5380 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3508mV 448mA NTC 55C 0x21 0x0F` | 电池电压/电流/NTC 记录模板 | R04-004-V017 |
| V2 | `BAT 3948mV 1475mA NTC 50C 0x16 0x2A` | 电池电压/电流/NTC 记录模板 | R04-004-V516 |
| V3 | `BAT 4175mV 1270mA NTC 27C 0xEF 0x2D` | 电池电压/电流/NTC 记录模板 | R04-004-V486 |
| V4 | `BAT 3770mV 1647mA NTC 27C 0xB5 0x40` | 电池电压/电流/NTC 记录模板 | R04-004-V457 |
| V5 | `BAT 3447mV 1807mA NTC 40C 0x6E 0x71` | 电池电压/电流/NTC 记录模板 | R04-004-V081 |
| V6 | `BAT 3907mV 1720mA NTC 36C 0xDE 0x77` | 电池电压/电流/NTC 记录模板 | R04-004-V757 |
| V7 | `BAT 3520mV 776mA NTC 44C 0x41 0xA3` | 电池电压/电流/NTC 记录模板 | R04-004-V976 |
| V8 | `BAT 4176mV 924mA NTC 44C 0x88 0x8C` | 电池电压/电流/NTC 记录模板 | R04-004-V830 |
| V9 | `BAT 3524mV 464mA NTC 35C 0x47 0xD0` | 电池电压/电流/NTC 记录模板 | R04-004-V547 |
| V10 | `BAT 4064mV 515mA NTC 32C 0x65 0xA8` | 电池电压/电流/NTC 记录模板 | R04-004-V629 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明（R04-004-cross-pin-toolchain-battery）：适用 ESP32-C3 ↔ RP2040，主题「电池保护板与均衡（命令与复验）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-pin-toolchain-005.md)
- [上一轮同类速查表 R03](./r03-cross-pin-toolchain-004.md)
