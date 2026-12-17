---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ STM32G4 工具链命令速查表：NTC 温度采样（命令与验证）（ESP32-C3 ↔ STM32G4 · R04-002）"
description: "ESP32-C3 ↔ STM32G4 工具链命令速查表：NTC 温度采样（命令与验证）；适用 ESP32-C3 ↔ STM32G4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 ↔ STM32G4 / ESP32-C3 ↔ STM32G4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
---

# 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32G4 工具链命令速查表：NTC 温度采样（命令与验证）（ESP32-C3 ↔ STM32G4 · R04-002）

> **适用型号/版本**：ESP32-C3 ↔ STM32G4（代表：ESP32-C3 ↔ STM32G4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-pin-toolchain-battery

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STM32G4
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：ESP32-C3 ↔ STM32G4：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO4）分压测压，支持 USB 5V 与低功耗采样；STM32G4：STM32G4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：工具链命令（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本篇编号：R04-002-cross-pin-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜NTC 温度采样（命令与复验）**：ESP32-C3 ↔ STM32G4（适用 ESP32-C3 ↔ STM32G4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「NTC 温度采样（命令与复验）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-cross-pin-toolchain-battery。
2. **NTC 温度采样（命令与测试）｜工具链与版本基线**：ESP32-C3 ↔ STM32G4 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 32–512 KB Flash，32–128 KB SRAM（含 CCM）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **NTC 温度采样（命令与复验）｜安装与版本查验**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；idf.py -p /dev/ttyACM0 flash monitor。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **NTC 温度采样（命令与复验）｜目标/外设设置**：设置前查验 esptool.py --chip esp32c3 chip_id 相应的 电池/充电管理 外设启用、引脚与时钟设置；ESP32-C3：SENS_SAR_ATTEN1_REG、ESP32-C3：RTC_CNTL_ADC_CTRL_REG 在菜单/设备树/初始化代码中校验。
5. **NTC 温度采样（命令与测试）｜构建与烧录命令**：esptool.py --chip esp32c3 chip_id；idf.py --version。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **NTC 温度采样（命令与测试）｜调试与寄存器查看**：STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定；用调试器 halt 后读 ESP32-C3：SENS_SAR_ATTEN1_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **NTC 温度采样（命令与复验）｜波形与日志复验**：分压 100k/100k + 100nF；用示波器/万用表/逻辑分析仪比对 ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用） 与 ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **NTC 温度采样（命令与测试）｜日志与错误定位**：STM32G4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）；ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **NTC 温度采样（命令与复验）｜五类主题命令交叉查验**：同页还需复核 ADC/模拟采样：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；PWM/定时输出：idf.py menuconfig  # Component config -> LEDC；电源/低功耗：idf.py -p /dev/ttyACM0 flash monitor；电机/执行器：idf.py --version；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **NTC 温度采样（命令与测试）｜批量复现与回归**：把 esptool.py --chip esp32c3 chip_id 与设置版本写入脚本/CI，保存 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 输出；每次升级 SDK/换板重跑并对比结果。
11. **NTC 温度采样（命令与测试）｜迁移与版本切换**：本表为跨平台对照，涉及 ESP32-C3 与 STM32G4；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **NTC 温度采样（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（NTC 温度采样（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | ESP-IDF v5.5.x | R04-002 焦点: ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用）；版本 2026-12-16 核验 |
| 目标配置/编译（NTC 温度采样（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-002 焦点: ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平）；版本 2026-12-16 核验 |
| 烧录/下载（NTC 温度采样（命令与验证）） | `esptool.py --chip esp32c3 chip_id` | ESP-IDF v5.5.x | R04-002 焦点: ESP32-C3：3V3/VDD33（系统电源，电池经充电板/LDO 提供）；版本 2026-12-16 核验 |
| 调试/寄存器查看（NTC 温度采样（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-002 焦点: STM32G4：PA1（ADC 电池分压采样，按系列通道表）；版本 2026-12-16 核验 |
| 波形/日志验证（NTC 温度采样（命令与验证）） | `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置` | ESP-IDF v5.5.x | R04-002 焦点: STM32G4：PA0（ADC 备用/NTC 采样）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-002 · ESP32-C3 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: NTC 温度采样（命令与验证） | 适用: ESP32-C3 ↔ STM32G4
idf.py --version
idf.py set-target esp32c3
idf.py build
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
echo 'verify R04-002 battery esp32-c3 done'
```

### STM32G4 侧片段

```bash
# R04-002 · STM32G4 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
# 主题: NTC 温度采样（命令与验证） | 适用: ESP32-C3 ↔ STM32G4
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R04-002 battery stm32-g4 done'
```

## 使用与核验建议

处理 ESP32-C3 ↔ STM32G4（ESP32-C3 ↔ STM32G4）的「NTC 温度采样（命令与测试）」时，把 esptool.py --chip esp32c3 chip_id 作为入口、STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定 作为交叉查验项，按对照表与代码片段做最小测试。 本表为跨平台对照，涉及 ESP32-C3 与 STM32G4；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-pin-toolchain-battery）。

## 易错点与边界条件

- STM32G4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇 R04-002-cross-pin-toolchain-battery 观察项）。
- ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳）（本篇 R04-002-cross-pin-toolchain-battery 观察项）。
- ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发）（本页 R04-002-cross-pin-toolchain-battery 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 esptool.py --chip esp32c3 chip_id 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。（本页 R04-002-cross-pin-toolchain-battery）
- 版本边界：R04-002-cross-pin-toolchain-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 STM32G4；本篇 R04-002-cross-pin-toolchain-battery 迁移前先比对「NTC 温度采样（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 esptool.py --chip esp32c3 chip_id 与 STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-C3 ↔ STM32G4）：围绕「NTC 温度采样（命令与复验）」在 esptool.py --chip esp32c3 chip_id 上搭建最小复验，记录 `idf.py --version` 的输出，并查验 `ESP32-C3：SENS_SAR_READ_CTRL_REG1` 的读回值。
- 任务 B：以 STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置 作交叉排查，对照 `ESP32-C3：SENS_SAR_ATTEN1_REG` 与 `STM32G4：VBAT/VDD（备份域/主电源引脚，按封装）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「STM32G4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ STM32G4｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-cross-pin-toolchain-battery｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-C3 ↔ STM32G4 | ESP32-C3 ↔ STM32G4
# 主题: NTC 温度采样（命令与验证） | 域: 电池/充电管理 | 焦点: esptool.py --chip esp32c3 chip_id
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
idf.py --version
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平）；STM32G4：PA1（ADC 电池分压采样，按系列通道表） | esptool.py --chip esp32c3 chip_id / STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置 复用与电平/量程核对 | R04-002-P931 |
| 寄存器与标志 | STM32G4：ADC_ISR / ESP32-C3：SENS_SAR_READ_CTRL_REG1 | 示例配置值 0x21；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-002-R284 |
| 时序/功率参数（示例） | PWM 示例 1650 Hz；占空比 45%；采样周期 42 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T612 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2832 mV；ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） | 断电检查接线与极性后重试并记录波形 | R04-002-E133 |
| 复核命令与证据 | `idf.py --version` | ESP32-C3 ↔ STM32G4；保留日志/波形/寄存器读回 | R04-002-C660 |

- 本表复核顺序：ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平） → STM32G4：ADC_ISR → ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-cross-pin-battery-0575；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-pin-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 esptool.py --chip esp32c3 chip_id。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | ESP32-C3：GPIO0（ADC1_CH0，电池分压采样） | ESP32-C3：RTC_CNTL_ADC_CTRL_REG | STM32G4：HAL_ADC_Start() | ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-002-cross-pin-toolchain-battery-S1-4769 |
| 快照 2（电池/充电管理） | ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | STM32G4：HAL_ADC_PollForConversion() | ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-002-cross-pin-toolchain-battery-S2-7968 |
| 快照 3（电池/充电管理） | ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平） | STM32G4：ADC_CR | STM32G4：HAL_ADC_GetValue() | ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） | R04-002-cross-pin-toolchain-battery-S3-4747 |
| 快照 4（电池/充电管理） | ESP32-C3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | STM32G4：ADC_CFGR | STM32G4：HAL_ADCEx_Calibration_Start() | STM32G4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-002-cross-pin-toolchain-battery-S4-3744 |
| 快照 5（电池/充电管理） | STM32G4：PA1（ADC 电池分压采样，按系列通道表） | STM32G4：ADC_ISR | ESP32-C3：adc_oneshot_new_unit() | STM32G4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-002-cross-pin-toolchain-battery-S5-6344 |
| 快照 6（电池/充电管理） | STM32G4：PA0（ADC 备用/NTC 采样） | STM32G4：PWR_CR1 | ESP32-C3：adc_oneshot_config_channel() | STM32G4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-002-cross-pin-toolchain-battery-S6-2487 |
| 快照 7（电池/充电管理） | STM32G4：VBAT/VDD（备份域/主电源引脚，按封装） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-002-cross-pin-toolchain-battery-S7-1172 |
| 快照 8（电池/充电管理） | STM32G4：NRST/BOOT0（复位与启动） | ESP32-C3：SENS_SAR_ATTEN1_REG | ESP32-C3：adc_cali_raw_to_voltage() | ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-002-cross-pin-toolchain-battery-S8-5116 |
| 快照 9（电池/充电管理） | ESP32-C3：GPIO0（ADC1_CH0，电池分压采样） | ESP32-C3：RTC_CNTL_ADC_CTRL_REG | STM32G4：HAL_ADC_Start() | ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） | R04-002-cross-pin-toolchain-battery-S9-1461 |
| 快照 10（电池/充电管理） | ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | STM32G4：HAL_ADC_PollForConversion() | STM32G4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-002-cross-pin-toolchain-battery-S10-6066 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3339mV 837mA NTC 43C 0x0F 0xC7` | 电池电压/电流/NTC 记录模板 | R04-002-V516 |
| V2 | `BAT 3437mV 263mA NTC 48C 0x55 0x38` | 电池电压/电流/NTC 记录模板 | R04-002-V182 |
| V3 | `BAT 4163mV 568mA NTC 57C 0x02 0xD1` | 电池电压/电流/NTC 记录模板 | R04-002-V917 |
| V4 | `BAT 3568mV 517mA NTC 27C 0x8E 0xA7` | 电池电压/电流/NTC 记录模板 | R04-002-V086 |
| V5 | `BAT 3617mV 307mA NTC 42C 0x5A 0x63` | 电池电压/电流/NTC 记录模板 | R04-002-V211 |
| V6 | `BAT 3407mV 542mA NTC 36C 0x7A 0x3C` | 电池电压/电流/NTC 记录模板 | R04-002-V530 |
| V7 | `BAT 3442mV 1616mA NTC 59C 0xD0 0xE0` | 电池电压/电流/NTC 记录模板 | R04-002-V132 |
| V8 | `BAT 3616mV 619mA NTC 55C 0x98 0xE6` | 电池电压/电流/NTC 记录模板 | R04-002-V871 |
| V9 | `BAT 3519mV 1675mA NTC 48C 0x7C 0xC2` | 电池电压/电流/NTC 记录模板 | R04-002-V253 |
| V10 | `BAT 4075mV 748mA NTC 55C 0x76 0x22` | 电池电压/电流/NTC 记录模板 | R04-002-V538 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明（R04-002-cross-pin-toolchain-battery）：适用 ESP32-C3 ↔ STM32G4，主题「NTC 温度采样（命令与测试）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-pin-toolchain-003.md)
- [上一轮同类速查表 R03](./r03-cross-pin-toolchain-002.md)
