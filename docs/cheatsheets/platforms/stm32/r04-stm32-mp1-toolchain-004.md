---
title: "STM32MP1 工具链命令速查表：NTC 温度采样（命令与验证）（STM32MP135F-DK · R04-004）"
description: "STM32MP1 工具链命令速查表：NTC 温度采样（命令与验证）；适用 STM32MP135F-DK 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-mp1"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-mp1"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP135F-DK / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 工具链命令速查表：NTC 温度采样（命令与验证）（STM32MP135F-DK · R04-004）

> **适用型号/版本**：STM32MP1（代表：STM32MP135F-DK）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-mp1-toolchain-battery

## 适用范围与版本

- 适用型号：STM32MP135F-DK
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32MP1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：工具链命令（stm32 / stm32-mp1）
- 核验日期：2026-12-16
- 本篇编号：R04-004-stm32-mp1-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜NTC 温度采样（命令与复验）**：STM32MP1（适用 STM32MP135F-DK）以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为工具链，本篇聚焦「NTC 温度采样（命令与复验）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-stm32-mp1-toolchain-battery。
2. **NTC 温度采样（命令与复验）｜工具链与版本基线**：STM32MP1 运用 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机），MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **NTC 温度采样（命令与复验）｜安装与版本排查**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **NTC 温度采样（命令与测试）｜目标/外设设置**：设置前查验 arm-none-eabi-gcc --version 相应的 电池/充电管理 外设启用、引脚与时钟设置；ADC_DR、ADC_CR 在菜单/设备树/初始化代码中核实。
5. **NTC 温度采样（命令与复验）｜构建与烧录命令**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f board/stm32mp15x_dk2.cfg。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **NTC 温度采样（命令与测试）｜调试与寄存器查看**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；用调试器 halt 后读 ADC_DR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **NTC 温度采样（命令与复验）｜波形与日志复验**：电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF；用示波器/万用表/逻辑分析仪比对 电池 B+/B-、保护板 P+/P- 接线点 与 PA1（ADC 电池分压采样，按系列通道表） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **NTC 温度采样（命令与复验）｜日志与错误定位**：分压电阻过大导致 ADC 输入阻抗误差；电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **NTC 温度采样（命令与测试）｜五类主题命令交叉比对**：同页还需复核 ADC/模拟采样：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；PWM/定时输出：cmake --build build --target firmware；电源/低功耗：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；电机/执行器：openocd -f board/stm32mp15x_dk2.cfg；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **NTC 温度采样（命令与测试）｜批量复现与回归**：把 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 与设置版本写入脚本/CI，保存 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 输出；每次升级 SDK/换板重跑并对比结果。
11. **NTC 温度采样（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **NTC 温度采样（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function） 与 ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（NTC 温度采样（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R04-004 焦点: 电池 B+/B-、保护板 P+/P- 接线点；版本 2026-12-16 核验 |
| 目标配置/编译（NTC 温度采样（命令与验证）） | `cmake --build build --target firmware` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R04-004 焦点: PA1（ADC 电池分压采样，按系列通道表）；版本 2026-12-16 核验 |
| 烧录/下载（NTC 温度采样（命令与验证）） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R04-004 焦点: PA0（ADC 备用/NTC 采样）；版本 2026-12-16 核验 |
| 调试/寄存器查看（NTC 温度采样（命令与验证）） | `openocd -f board/stm32mp15x_dk2.cfg` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R04-004 焦点: VBAT/VDD（备份域/主电源引脚，按封装）；版本 2026-12-16 核验 |
| 波形/日志验证（NTC 温度采样（命令与验证）） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R04-004 焦点: NRST/BOOT0（复位与启动）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-004 · STM32MP1 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
# 主题: NTC 温度采样（命令与验证） | 适用: STM32MP135F-DK
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f board/stm32mp15x_dk2.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio
echo 'verify R04-004 battery stm32-mp1 done'
```

## 使用与核验建议

处理 STM32MP1（STM32MP135F-DK）的「NTC 温度采样（命令与测试）」时，把 arm-none-eabi-gcc --version 作为入口、cmake --build build --target firmware 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-stm32-mp1-toolchain-battery）。

## 易错点与边界条件

- 分压电阻过大导致 ADC 输入阻抗误差（本篇 R04-004-stm32-mp1-toolchain-battery 观察项）。
- 电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）（本页 R04-004-stm32-mp1-toolchain-battery 观察项）。
- 充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本页 R04-004-stm32-mp1-toolchain-battery 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 arm-none-eabi-gcc --version 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-004-stm32-mp1-toolchain-battery）
- 版本边界：R04-004-stm32-mp1-toolchain-battery 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-stm32-mp1-toolchain-battery 迁移前先查验「NTC 温度采样（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 arm-none-eabi-gcc --version 与 cmake --build build --target firmware），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STM32MP135F-DK）：围绕「NTC 温度采样（命令与复验）」在 arm-none-eabi-gcc --version 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `ADC_CR` 的读回值。
- 任务 B：以 cmake --build build --target firmware 作交叉排查，对照 `ADC_CFGR` 与 `3V3/5V/GND（供电与共地）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「分压电阻过大导致 ADC 输入阻抗误差」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32MP135F-DK｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stm32-mp1-toolchain-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32MP1 | STM32MP135F-DK
# 主题: NTC 温度采样（命令与验证） | 域: 电池/充电管理 | 焦点: arm-none-eabi-gcc --version
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio
gpioinfo
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3/5V/GND（供电与共地）；PA1（ADC 电池分压采样，按系列通道表） | arm-none-eabi-gcc --version / cmake --build build --target firmware 复用与电平/量程核对 | R04-004-P625 |
| 寄存器与标志 | ADC_ISR / RCC_CSR | 示例配置值 0x62；按 ST STM32MP157 Reference Manual RM0436 读回 | R04-004-R006 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 54%；采样周期 29 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T309 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2727 mV；电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 断电检查接线与极性后重试并记录波形 | R04-004-E214 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32MP135F-DK；保留日志/波形/寄存器读回 | R04-004-C665 |

- 本篇查验顺序：3V3/5V/GND（供电与共地） → ADC_ISR → 电池电压读数偏差大（分压电阻、采样时间或参考电压设定错） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-stm32-mp1-battery-0966；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-mp1-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 arm-none-eabi-gcc --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_ADC_Start() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-004-stm32-mp1-toolchain-battery-S1-9315 |
| 快照 2（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADC_PollForConversion() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-004-stm32-mp1-toolchain-battery-S2-2774 |
| 快照 3（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_GetValue() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-004-stm32-mp1-toolchain-battery-S3-9780 |
| 快照 4（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADCEx_Calibration_Start() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-004-stm32-mp1-toolchain-battery-S4-5137 |
| 快照 5（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_PWR_EnterSTOPMode() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-004-stm32-mp1-toolchain-battery-S5-8809 |
| 快照 6（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR | HAL_PWR_EnterSTANDBYMode() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-004-stm32-mp1-toolchain-battery-S6-2724 |
| 快照 7（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_PWR_PVD_IRQHandler() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-004-stm32-mp1-toolchain-battery-S7-4579 |
| 快照 8（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADC_Start() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-004-stm32-mp1-toolchain-battery-S8-5773 |
| 快照 9（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_PollForConversion() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-004-stm32-mp1-toolchain-battery-S9-2591 |
| 快照 10（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_GetValue() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-004-stm32-mp1-toolchain-battery-S10-3885 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3590mV 1328mA NTC 53C 0xC8 0xF3` | 电池电压/电流/NTC 记录模板 | R04-004-V883 |
| V2 | `BAT 3328mV 413mA NTC 28C 0x79 0x44` | 电池电压/电流/NTC 记录模板 | R04-004-V771 |
| V3 | `BAT 4013mV 868mA NTC 49C 0x00 0x1A` | 电池电压/电流/NTC 记录模板 | R04-004-V808 |
| V4 | `BAT 4068mV 1649mA NTC 58C 0x21 0x78` | 电池电压/电流/NTC 记录模板 | R04-004-V814 |
| V5 | `BAT 3849mV 978mA NTC 57C 0x7F 0x95` | 电池电压/电流/NTC 记录模板 | R04-004-V408 |
| V6 | `BAT 4078mV 777mA NTC 23C 0x6C 0xB7` | 电池电压/电流/NTC 记录模板 | R04-004-V273 |
| V7 | `BAT 3677mV 583mA NTC 42C 0xBC 0xAF` | 电池电压/电流/NTC 记录模板 | R04-004-V163 |
| V8 | `BAT 4183mV 1942mA NTC 26C 0x49 0xCD` | 电池电压/电流/NTC 记录模板 | R04-004-V933 |
| V9 | `BAT 3842mV 1326mA NTC 37C 0x92 0x2B` | 电池电压/电流/NTC 记录模板 | R04-004-V933 |
| V10 | `BAT 3926mV 557mA NTC 57C 0xFF 0x4C` | 电池电压/电流/NTC 记录模板 | R04-004-V875 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-mp1-toolchain-battery）：适用 STM32MP135F-DK，主题「NTC 温度采样（命令与复验）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-mp1-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-stm32-mp1-toolchain-004.md)
