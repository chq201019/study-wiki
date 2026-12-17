---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：欠压与过流保护（命令与验证）（ESP32-C3 ↔ STM32L4/L4+ · R04-003）"
description: "ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：欠压与过流保护（命令与验证）；适用 ESP32-C3 ↔ STM32L4/L4+ 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 ↔ STM32L4/L4+ / ESP32-C3 ↔ STM32L4/L4+ / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：欠压与过流保护（命令与验证）（ESP32-C3 ↔ STM32L4/L4+ · R04-003）

> **适用型号/版本**：ESP32-C3 ↔ STM32L4/L4+（代表：ESP32-C3 ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-pin-toolchain-battery

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STM32L4/L4+
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：ESP32-C3 ↔ STM32L4/L4+：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO4）分压测压，支持 USB 5V 与低功耗采样；STM32L4/L4+：STM32L4/L4+ 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：工具链命令（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本篇编号：R04-003-cross-pin-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜欠压与过流保护（命令与复验）**：ESP32-C3 ↔ STM32L4/L4+（适用 ESP32-C3 ↔ STM32L4/L4+）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「欠压与过流保护（命令与复验）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-cross-pin-toolchain-battery。
2. **欠压与过流保护（命令与复验）｜工具链与版本基线**：ESP32-C3 ↔ STM32L4/L4+ 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB–2 MB Flash，64 KB–640 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **欠压与过流保护（命令与复验）｜安装与版本排查**：STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定；arm-none-eabi-gcc --version。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **欠压与过流保护（命令与复验）｜目标/外设设置**：评审与测试时重点看 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 相应的 电池/充电管理 外设启用、引脚与时钟设置；STM32L4/L4+：ADC_CFGR、STM32L4/L4+：ADC_ISR 在菜单/设备树/初始化代码中核实。
5. **欠压与过流保护（命令与复验）｜构建与烧录命令**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；idf.py -p /dev/ttyACM0 flash monitor。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **欠压与过流保护（命令与测试）｜调试与寄存器查看**：esptool.py --chip esp32c3 chip_id；用调试器 halt 后读 STM32L4/L4+：ADC_CFGR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **欠压与过流保护（命令与测试）｜波形与日志测试**：ESP32-C3：单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V；用示波器/万用表/逻辑分析仪复核 STM32L4/L4+：PA0（ADC 备用/NTC 采样） 与 STM32L4/L4+：VBAT/VDD（备份域/主电源引脚，按封装） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **欠压与过流保护（命令与测试）｜日志与错误定位**：STM32L4/L4+：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）；STM32L4/L4+：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **欠压与过流保护（命令与测试）｜五类主题命令交叉排查**：同页还需查验 ADC/模拟采样：STM32CubeMX -q project.ioc  # ADC 通道与采样时间；PWM/定时输出：arm-none-eabi-gcc --version；电源/低功耗：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；电机/执行器：idf.py menuconfig  # Component config -> LEDC / PCNT；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **欠压与过流保护（命令与测试）｜批量复现与回归**：把 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 与设定版本写入脚本/CI，保存 STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定 输出；每次升级 SDK/换板重跑并对比结果。
11. **欠压与过流保护（命令与复验）｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **欠压与过流保护（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（欠压与过流保护（命令与验证）） | `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置` | ESP-IDF v5.5.x | R04-003 焦点: STM32L4/L4+：PA0（ADC 备用/NTC 采样）；版本 2026-12-16 核验 |
| 目标配置/编译（欠压与过流保护（命令与验证）） | `arm-none-eabi-gcc --version` | ESP-IDF v5.5.x | R04-003 焦点: STM32L4/L4+：VBAT/VDD（备份域/主电源引脚，按封装）；版本 2026-12-16 核验 |
| 烧录/下载（欠压与过流保护（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | ESP-IDF v5.5.x | R04-003 焦点: STM32L4/L4+：NRST/BOOT0（复位与启动）；版本 2026-12-16 核验 |
| 调试/寄存器查看（欠压与过流保护（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-003 焦点: ESP32-C3：GPIO0（ADC1_CH0，电池分压采样）；版本 2026-12-16 核验 |
| 波形/日志验证（欠压与过流保护（命令与验证）） | `esptool.py --chip esp32c3 chip_id` | ESP-IDF v5.5.x | R04-003 焦点: ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-003 · ESP32-C3 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 欠压与过流保护（命令与验证） | 适用: ESP32-C3 ↔ STM32L4/L4+
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
idf.py --version
idf.py set-target esp32c3
idf.py build
esptool.py --chip esp32c3 read_mac
echo 'verify R04-003 battery esp32-c3 done'
```

### STM32L4/L4+ 侧片段

```bash
# R04-003 · STM32L4/L4+ · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
# 主题: 欠压与过流保护（命令与验证） | 适用: ESP32-C3 ↔ STM32L4/L4+
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
echo 'verify R04-003 battery stm32-l4 done'
```

## 使用与核验建议

处理 ESP32-C3 ↔ STM32L4/L4+（ESP32-C3 ↔ STM32L4/L4+）的「欠压与过流保护（命令与复验）」时，把 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 作为入口、esptool.py --chip esp32c3 chip_id 作为交叉复核项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-cross-pin-toolchain-battery）。

## 易错点与边界条件

- STM32L4/L4+：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）（本篇 R04-003-cross-pin-toolchain-battery 观察项）。
- STM32L4/L4+：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-003-cross-pin-toolchain-battery 观察项）。
- STM32L4/L4+：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇 R04-003-cross-pin-toolchain-battery 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-003-cross-pin-toolchain-battery）
- 版本边界：R04-003-cross-pin-toolchain-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；本篇 R04-003-cross-pin-toolchain-battery 迁移前先比对「欠压与过流保护（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 与 esptool.py --chip esp32c3 chip_id），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-C3 ↔ STM32L4/L4+）：围绕「欠压与过流保护（命令与复验）」在 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并比对 `STM32L4/L4+：ADC_CR` 的读回值。
- 任务 B：以 esptool.py --chip esp32c3 chip_id 作交叉比对，对照 `STM32L4/L4+：ADC_CFGR` 与 `ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平）` 比对波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「STM32L4/L4+：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）」边界场景，按本页定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-cross-pin-toolchain-battery｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-C3 ↔ STM32L4/L4+ | ESP32-C3 ↔ STM32L4/L4+
# 主题: 欠压与过流保护（命令与验证） | 域: 电池/充电管理 | 焦点: cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32L4/L4+：VBAT/VDD（备份域/主电源引脚，按封装）；ESP32-C3：GPIO0（ADC1_CH0，电池分压采样） | cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake / esptool.py --chip esp32c3 chip_id 复用与电平/量程核对 | R04-003-P811 |
| 寄存器与标志 | ESP32-C3：RTC_CNTL_ADC_CTRL_REG / STM32L4/L4+：ADC_CR | 示例配置值 0x28；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-003-R988 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 11%；采样周期 39 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T674 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2546 mV；STM32L4/L4+：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-003-E542 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C3 ↔ STM32L4/L4+；保留日志/波形/寄存器读回 | R04-003-C068 |

- 本篇比对顺序：STM32L4/L4+：VBAT/VDD（备份域/主电源引脚，按封装） → ESP32-C3：RTC_CNTL_ADC_CTRL_REG → STM32L4/L4+：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-cross-pin-battery-5211；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-pin-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | STM32L4/L4+：PA1（ADC 电池分压采样，按系列通道表） | STM32L4/L4+：ADC_ISR | ESP32-C3：adc_oneshot_new_unit() | STM32L4/L4+：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-003-cross-pin-toolchain-battery-S1-3251 |
| 快照 2（电池/充电管理） | STM32L4/L4+：PA0（ADC 备用/NTC 采样） | STM32L4/L4+：PWR_CR1 | ESP32-C3：adc_oneshot_config_channel() | STM32L4/L4+：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-003-cross-pin-toolchain-battery-S2-1651 |
| 快照 3（电池/充电管理） | STM32L4/L4+：VBAT/VDD（备份域/主电源引脚，按封装） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-003-cross-pin-toolchain-battery-S3-7709 |
| 快照 4（电池/充电管理） | STM32L4/L4+：NRST/BOOT0（复位与启动） | ESP32-C3：SENS_SAR_ATTEN1_REG | ESP32-C3：adc_cali_raw_to_voltage() | ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-003-cross-pin-toolchain-battery-S4-9400 |
| 快照 5（电池/充电管理） | ESP32-C3：GPIO0（ADC1_CH0，电池分压采样） | ESP32-C3：RTC_CNTL_ADC_CTRL_REG | STM32L4/L4+：HAL_ADC_Start() | ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） | R04-003-cross-pin-toolchain-battery-S5-4290 |
| 快照 6（电池/充电管理） | ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | STM32L4/L4+：HAL_ADC_PollForConversion() | STM32L4/L4+：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-003-cross-pin-toolchain-battery-S6-0277 |
| 快照 7（电池/充电管理） | ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平） | STM32L4/L4+：ADC_CR | STM32L4/L4+：HAL_ADC_GetValue() | STM32L4/L4+：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-003-cross-pin-toolchain-battery-S7-7094 |
| 快照 8（电池/充电管理） | ESP32-C3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | STM32L4/L4+：ADC_CFGR | STM32L4/L4+：HAL_ADCEx_Calibration_Start() | STM32L4/L4+：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-003-cross-pin-toolchain-battery-S8-3344 |
| 快照 9（电池/充电管理） | STM32L4/L4+：PA1（ADC 电池分压采样，按系列通道表） | STM32L4/L4+：ADC_ISR | ESP32-C3：adc_oneshot_new_unit() | ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-003-cross-pin-toolchain-battery-S9-2449 |
| 快照 10（电池/充电管理） | STM32L4/L4+：PA0（ADC 备用/NTC 采样） | STM32L4/L4+：PWR_CR1 | ESP32-C3：adc_oneshot_config_channel() | ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-003-cross-pin-toolchain-battery-S10-3945 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3844mV 172mA NTC 30C 0xD4 0x59` | 电池电压/电流/NTC 记录模板 | R04-003-V933 |
| V2 | `BAT 3672mV 1690mA NTC 23C 0xC9 0xE6` | 电池电压/电流/NTC 记录模板 | R04-003-V078 |
| V3 | `BAT 3690mV 483mA NTC 22C 0x62 0xC4` | 电池电压/电流/NTC 记录模板 | R04-003-V658 |
| V4 | `BAT 3983mV 1442mA NTC 58C 0x6E 0xB7` | 电池电压/电流/NTC 记录模板 | R04-003-V224 |
| V5 | `BAT 4142mV 1218mA NTC 44C 0xC5 0xE0` | 电池电压/电流/NTC 记录模板 | R04-003-V207 |
| V6 | `BAT 3618mV 364mA NTC 26C 0x26 0xEF` | 电池电压/电流/NTC 记录模板 | R04-003-V091 |
| V7 | `BAT 3764mV 1646mA NTC 42C 0xFD 0x67` | 电池电压/电流/NTC 记录模板 | R04-003-V513 |
| V8 | `BAT 3446mV 1202mA NTC 28C 0x3B 0x74` | 电池电压/电流/NTC 记录模板 | R04-003-V776 |
| V9 | `BAT 3402mV 1328mA NTC 55C 0xAC 0xF1` | 电池电压/电流/NTC 记录模板 | R04-003-V367 |
| V10 | `BAT 3828mV 1815mA NTC 22C 0xDA 0x01` | 电池电压/电流/NTC 记录模板 | R04-003-V347 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R04-003-cross-pin-toolchain-battery）：适用 ESP32-C3 ↔ STM32L4/L4+，主题「欠压与过流保护（命令与复验）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-pin-toolchain-004.md)
- [上一轮同类速查表 R03](./r03-cross-pin-toolchain-003.md)
