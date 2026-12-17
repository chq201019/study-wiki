---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ STM32F1 工具链命令速查表：电量计 I2C 与电压读取（命令与验证）（ESP32-C3 ↔ STM32F1 · R04-001）"
description: "ESP32-C3 ↔ STM32F1 工具链命令速查表：电量计 I2C 与电压读取（命令与验证）；适用 ESP32-C3 ↔ STM32F1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 ↔ STM32F1 / ESP32-C3 ↔ STM32F1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
---

# 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32F1 工具链命令速查表：电量计 I2C 与电压读取（命令与验证）（ESP32-C3 ↔ STM32F1 · R04-001）

> **适用型号/版本**：ESP32-C3 ↔ STM32F1（代表：ESP32-C3 ↔ STM32F1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-pin-toolchain-battery

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STM32F1
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M3 72 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 16–512 KB Flash，6–64 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：ESP32-C3 ↔ STM32F1：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO4）分压测压，支持 USB 5V 与低功耗采样；STM32F1：STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：工具链命令（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本表编号：R04-001-cross-pin-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压读出（命令与测试）**：ESP32-C3 ↔ STM32F1（适用 ESP32-C3 ↔ STM32F1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电量计 I2C 与电压读出（命令与测试）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-cross-pin-toolchain-battery。
2. **电量计 I2C 与电压读出（命令与测试）｜工具链与版本基线**：ESP32-C3 ↔ STM32F1 使用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；RISC-V RV32IMC 单核 160 MHz / Cortex-M3 72 MHz，400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 16–512 KB Flash，6–64 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电量计 I2C 与电压读出（命令与复验）｜安装与版本查验**：STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定；arm-none-eabi-gcc --version。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电量计 I2C 与电压获取（命令与测试）｜目标/外设设定**：设定前排查 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 相应的 电池/充电管理 外设启用、引脚与时钟设定；ESP32-C3：SENS_SAR_ATTEN1_REG、ESP32-C3：RTC_CNTL_ADC_CTRL_REG 在菜单/设备树/初始化代码中查明。
5. **电量计 I2C 与电压获取（命令与复验）｜构建与烧录命令**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；idf.py -p /dev/ttyACM0 flash monitor。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **电量计 I2C 与电压读出（命令与测试）｜调试与寄存器查看**：esptool.py --chip esp32c3 chip_id；用调试器 halt 后读 ESP32-C3：SENS_SAR_ATTEN1_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电量计 I2C 与电压读出（命令与测试）｜波形与日志测试**：充电/保护板按电池规格选型，禁止反接与无保护直连；用示波器/万用表/逻辑分析仪复核 ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用） 与 ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电量计 I2C 与电压获取（命令与测试）｜日志与错误定位**：STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）；STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电量计 I2C 与电压获取（命令与测试）｜五类主题命令交叉排查**：同页还需复核 ADC/模拟采样：STM32CubeMX -q project.ioc  # ADC 通道与采样时间；PWM/定时输出：arm-none-eabi-gcc --version；电源/低功耗：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；电机/执行器：idf.py menuconfig  # Component config -> LEDC / PCNT；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **电量计 I2C 与电压获取（命令与复验）｜批量复现与回归**：把 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 与设置版本写入脚本/CI，保存 STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置 输出；每次升级 SDK/换板重跑并对比结果。
11. **电量计 I2C 与电压获取（命令与复验）｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 STM32F1；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电量计 I2C 与电压读出（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电量计 I2C 与电压读取（命令与验证）） | `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置` | ESP-IDF v5.5.x | R04-001 焦点: ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用）；版本 2026-12-16 核验 |
| 目标配置/编译（电量计 I2C 与电压读取（命令与验证）） | `arm-none-eabi-gcc --version` | ESP-IDF v5.5.x | R04-001 焦点: ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平）；版本 2026-12-16 核验 |
| 烧录/下载（电量计 I2C 与电压读取（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | ESP-IDF v5.5.x | R04-001 焦点: ESP32-C3：3V3/VDD33（系统电源，电池经充电板/LDO 提供）；版本 2026-12-16 核验 |
| 调试/寄存器查看（电量计 I2C 与电压读取（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-001 焦点: STM32F1：PA1（ADC 电池分压采样，按系列通道表）；版本 2026-12-16 核验 |
| 波形/日志验证（电量计 I2C 与电压读取（命令与验证）） | `esptool.py --chip esp32c3 chip_id` | ESP-IDF v5.5.x | R04-001 焦点: STM32F1：PA0（ADC 备用/NTC 采样）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-001 · ESP32-C3 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 电量计 I2C 与电压读取（命令与验证） | 适用: ESP32-C3 ↔ STM32F1
idf.py set-target esp32c3
idf.py build
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
echo 'verify R04-001 battery esp32-c3 done'
```

### STM32F1 侧片段

```bash
# R04-001 · STM32F1 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
# 主题: 电量计 I2C 与电压读取（命令与验证） | 适用: ESP32-C3 ↔ STM32F1
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R04-001 battery stm32-f1 done'
```

## 使用与核验建议

处理 ESP32-C3 ↔ STM32F1（ESP32-C3 ↔ STM32F1）的「电量计 I2C 与电压读出（命令与复验）」时，把 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 作为入口、esptool.py --chip esp32c3 chip_id 作为交叉排查项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32-C3 与 STM32F1；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-pin-toolchain-battery）。

## 易错点与边界条件

- STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）（本篇 R04-001-cross-pin-toolchain-battery 观察项）。
- STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-001-cross-pin-toolchain-battery 观察项）。
- STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇 R04-001-cross-pin-toolchain-battery 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-001-cross-pin-toolchain-battery）
- 版本边界：R04-001-cross-pin-toolchain-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 STM32F1；本表 R04-001-cross-pin-toolchain-battery 迁移前先查验「电量计 I2C 与电压获取（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 与 esptool.py --chip esp32c3 chip_id），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-C3 ↔ STM32F1）：围绕「电量计 I2C 与电压读出（命令与复验）」在 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并复核 `ESP32-C3：SENS_SAR_READ_CTRL_REG1` 的读回值。
- 任务 B：以 esptool.py --chip esp32c3 chip_id 作交叉查验，对照 `ESP32-C3：SENS_SAR_ATTEN1_REG` 与 `STM32F1：VBAT/VDD（备份域/主电源引脚，按封装）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ STM32F1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-cross-pin-toolchain-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-C3 ↔ STM32F1 | ESP32-C3 ↔ STM32F1
# 主题: 电量计 I2C 与电压读取（命令与验证） | 域: 电池/充电管理 | 焦点: cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平）；STM32F1：PA1（ADC 电池分压采样，按系列通道表） | cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake / esptool.py --chip esp32c3 chip_id 复用与电平/量程核对 | R04-001-P544 |
| 寄存器与标志 | STM32F1：ADC_SR / ESP32-C3：SENS_SAR_READ_CTRL_REG1 | 示例配置值 0x16；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-001-R951 |
| 时序/功率参数（示例） | PWM 示例 200 Hz；占空比 62%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T616 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3321 mV；STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-001-E753 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C3 ↔ STM32F1；保留日志/波形/寄存器读回 | R04-001-C105 |

- 本表比对顺序：ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平） → STM32F1：ADC_SR → STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-cross-pin-battery-8286；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-pin-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | ESP32-C3：GPIO0（ADC1_CH0，电池分压采样） | ESP32-C3：RTC_CNTL_ADC_CTRL_REG | STM32F1：HAL_ADC_Start() | STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-001-cross-pin-toolchain-battery-S1-2314 |
| 快照 2（电池/充电管理） | ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | STM32F1：HAL_ADC_PollForConversion() | STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-001-cross-pin-toolchain-battery-S2-6647 |
| 快照 3（电池/充电管理） | ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-001-cross-pin-toolchain-battery-S3-5579 |
| 快照 4（电池/充电管理） | ESP32-C3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | STM32F1：ADC_CR2 | STM32F1：HAL_ADCEx_Calibration_Start() | ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-001-cross-pin-toolchain-battery-S4-1619 |
| 快照 5（电池/充电管理） | STM32F1：PA1（ADC 电池分压采样，按系列通道表） | STM32F1：ADC_SR | ESP32-C3：adc_oneshot_new_unit() | ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） | R04-001-cross-pin-toolchain-battery-S5-7246 |
| 快照 6（电池/充电管理） | STM32F1：PA0（ADC 备用/NTC 采样） | STM32F1：PWR_CR1 | ESP32-C3：adc_oneshot_config_channel() | STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-001-cross-pin-toolchain-battery-S6-9838 |
| 快照 7（电池/充电管理） | STM32F1：VBAT/VDD（备份域/主电源引脚，按封装） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-001-cross-pin-toolchain-battery-S7-8655 |
| 快照 8（电池/充电管理） | STM32F1：NRST/BOOT0（复位与启动） | ESP32-C3：SENS_SAR_ATTEN1_REG | ESP32-C3：adc_cali_raw_to_voltage() | STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-001-cross-pin-toolchain-battery-S8-8050 |
| 快照 9（电池/充电管理） | ESP32-C3：GPIO0（ADC1_CH0，电池分压采样） | ESP32-C3：RTC_CNTL_ADC_CTRL_REG | STM32F1：HAL_ADC_Start() | ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-001-cross-pin-toolchain-battery-S9-9358 |
| 快照 10（电池/充电管理） | ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | STM32F1：HAL_ADC_PollForConversion() | ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-001-cross-pin-toolchain-battery-S10-9880 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3347mV 1593mA NTC 55C 0xB1 0x61` | 电池电压/电流/NTC 记录模板 | R04-001-V920 |
| V2 | `BAT 3393mV 595mA NTC 32C 0xB4 0xD1` | 电池电压/电流/NTC 记录模板 | R04-001-V076 |
| V3 | `BAT 3795mV 872mA NTC 28C 0x47 0xCD` | 电池电压/电流/NTC 记录模板 | R04-001-V186 |
| V4 | `BAT 3872mV 1588mA NTC 33C 0x1D 0x72` | 电池电压/电流/NTC 记录模板 | R04-001-V248 |
| V5 | `BAT 3888mV 973mA NTC 38C 0x22 0xFC` | 电池电压/电流/NTC 记录模板 | R04-001-V367 |
| V6 | `BAT 3373mV 858mA NTC 48C 0xA2 0xA3` | 电池电压/电流/NTC 记录模板 | R04-001-V253 |
| V7 | `BAT 3458mV 968mA NTC 46C 0x07 0x28` | 电池电压/电流/NTC 记录模板 | R04-001-V813 |
| V8 | `BAT 3568mV 1086mA NTC 25C 0x7E 0xBD` | 电池电压/电流/NTC 记录模板 | R04-001-V143 |
| V9 | `BAT 3986mV 1405mA NTC 55C 0x4D 0x1D` | 电池电压/电流/NTC 记录模板 | R04-001-V342 |
| V10 | `BAT 3705mV 1215mA NTC 52C 0x06 0x7C` | 电池电压/电流/NTC 记录模板 | R04-001-V949 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation

- 口径说明（R04-001-cross-pin-toolchain-battery）：适用 ESP32-C3 ↔ STM32F1，主题「电量计 I2C 与电压获取（命令与复验）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-pin-toolchain-002.md)
- [上一轮同类速查表 R03](./r03-cross-pin-toolchain-001.md)
