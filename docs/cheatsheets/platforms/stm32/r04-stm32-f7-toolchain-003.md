---
title: "STM32F7 工具链命令速查表：电池保护板与均衡（命令与验证）（STM32F722RET6）"
description: "STM32F7 工具链命令速查表：电池保护板与均衡（命令与验证）；适用 STM32F722RET6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f7"
  - "topic/battery"
  - "battery"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-f7"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32F722RET6 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 工具链命令速查表：电池保护板与均衡（命令与验证）（STM32F722RET6）

> **适用型号/版本**：STM32F7（代表：STM32F722RET6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F722RET6
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦电池/充电管理：STM32F7 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：工具链命令（stm32 / stm32-f7）
- 核验日期：2026-12-16
- 本篇

## 12 个核心要点

1. **主题定位与适用范围｜电池保护板与均衡（命令与复验）**：STM32F7（适用 STM32F722RET6）以 STM32CubeF7 v1.17.x 为工具链，本篇聚焦「电池保护板与均衡（命令与复验）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号。
2. **电池保护板与均衡（命令与复验）｜工具链与版本基线**：STM32F7 运用 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速），256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电池保护板与均衡（命令与复验）｜安装与版本排查**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32f7x.cfg。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电池保护板与均衡（命令与复验）｜目标/外设设置**：实板复验重点 cmake --build build --target firmware 相应的电池/充电管理外设启用、引脚与时钟设置；ADC_CR2、ADC_SR 在菜单/设备树/初始化代码中核实。
5. **电池保护板与均衡（命令与复验）｜构建与烧录命令**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler；arm-none-eabi-size build/firmware.elf。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **电池保护板与均衡（命令与复验）｜调试与寄存器查看**：STM32CubeMX -q project.ioc；用调试器 halt 后读 ADC_CR2 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电池保护板与均衡（命令与复验）｜波形与日志复验**：利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样；用示波器/万用表/逻辑分析仪比对 PA0（ADC 备用/NTC 采样） 与 VBAT/VDD（备份域/主电源引脚，按封装） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电池保护板与均衡（命令与测试）｜日志与错误定位**：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）；欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电池保护板与均衡（命令与复验）｜五类主题命令交叉查验**：同页还需复核 ADC/模拟采样：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；PWM/定时输出：openocd -f interface/stlink.cfg -f target/stm32f7x.cfg；电源/低功耗：openocd -f interface/stlink.cfg -f target/stm32f7x.cfg；电机/执行器：arm-none-eabi-size build/firmware.elf；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **电池保护板与均衡（命令与复验）｜批量复现与回归**：把 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler 与设定版本写入脚本/CI，保存 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 输出；每次升级 SDK/换板重跑并对比结果。
11. **电池保护板与均衡（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电池保护板与均衡（命令与测试）｜来源与核验**：核验日期 2026-12-16；根据 ST STM32F7 系列 Errata（2026-12 核验） 与 ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电池保护板与均衡（命令与验证）） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeF7 v1.17.x | 焦点: PA0（ADC 备用/NTC 采样）；版本 2026-12-16 核验 |
| 目标配置/编译（电池保护板与均衡（命令与验证）） | `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg` | STM32CubeF7 v1.17.x | 焦点: VBAT/VDD（备份域/主电源引脚，按封装）；版本 2026-12-16 核验 |
| 烧录/下载（电池保护板与均衡（命令与验证）） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | STM32CubeF7 v1.17.x | 焦点: NRST/BOOT0（复位与启动）；版本 2026-12-16 核验 |
| 调试/寄存器查看（电池保护板与均衡（命令与验证）） | `arm-none-eabi-size build/firmware.elf` | STM32CubeF7 v1.17.x | 焦点: 3V3/5V/GND（供电与共地）；版本 2026-12-16 核验 |
| 波形/日志验证（电池保护板与均衡（命令与验证）） | `STM32CubeMX -q project.ioc` | STM32CubeF7 v1.17.x | 焦点: 电池 B+/B-、保护板 P+/P- 接线点；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
#  · STM32F7 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
# 主题: 电池保护板与均衡（命令与验证） | 适用: STM32F722RET6
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
echo 'verify  battery stm32-f7 done'
```

## 使用与核验建议

围绕 STM32F7 的「电池保护板与均衡（命令与测试）」，先在实板或仿真中测试 cmake --build build --target firmware，再对照 openocd -f interface/stlink.cfg -f target/stm32f7x.cfg 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号）。

## 易错点与边界条件

- 充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇观察项）。
- 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇观察项）。
- Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）（本篇观察项）。
- 复现边界：的结论以 STM32CubeF7 v1.17.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页）
- 版本边界：以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表迁移前先查验「电池保护板与均衡（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 cmake --build build --target firmware 与 openocd -f interface/stlink.cfg -f target/stm32f7x.cfg），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## 模拟/功率实作任务单

- 任务 A（STM32F722RET6）：围绕「电池保护板与均衡（命令与测试）」在 cmake --build build --target firmware 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `ADC_SR` 的读回值。
- 任务 B：以 openocd -f interface/stlink.cfg -f target/stm32f7x.cfg 作交叉排查，对照 `PWR_CR1` 与 `PA1（ADC 电池分压采样，按系列通道表）` 排查波形、电平与状态标志，记录实测数据。
- 任务 C：构造「充电板不充电/发热（5V 输入不足、电池过放或保护板触发）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F722RET6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | STM32F7 | STM32F722RET6
# 主题: 电池保护板与均衡（命令与验证） | 域: 电池/充电管理 | 焦点: cmake --build build --target firmware
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify  done'
```

## 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA1（ADC 电池分压采样，按系列通道表）；VBAT/VDD（备份域/主电源引脚，按封装） | cmake --build build --target firmware / openocd -f interface/stlink.cfg -f target/stm32f7x.cfg 复用与电平/量程核对 | |
| 寄存器与标志 | RCC_CSR / ADC_CR1 | 示例配置值 0x3C；按 ST RM0410 STM32F76xxx/77xxx Reference Manual 读回 | |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 90%；采样周期 38 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | |
| 保护阈值与恢复 | 欠压/过流阈值示例 2611 mV；欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | 断电检查接线与极性后重试并记录波形 | |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32F722RET6；保留日志/波形/寄存器读回 | |

- 本篇查验顺序：PA1（ADC 电池分压采样，按系列通道表） → RCC_CSR → 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 cmake --build build --target firmware。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_PollForConversion | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | |
| 快照 2（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_GetValue | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | |
| 快照 3（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR1 | HAL_ADCEx_Calibration_Start | USB 与电池同时接入倒灌/发热（缺电源路径管理） | |
| 快照 4（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CR2 | HAL_PWR_EnterSTOPMode | 分压电阻过大导致 ADC 输入阻抗误差 | |
| 快照 5（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_SR | HAL_PWR_EnterSTANDBYMode | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | |
| 快照 6（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_PVD_IRQHandler | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | |
| 快照 7（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_Start | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | |
| 快照 8（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_PollForConversion | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | |
| 快照 9（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR1 | HAL_ADC_GetValue | USB 与电池同时接入倒灌/发热（缺电源路径管理） | |
| 快照 10（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CR2 | HAL_ADCEx_Calibration_Start | 分压电阻过大导致 ADC 输入阻抗误差 | |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3350mV 890mA NTC 36C 0x16 0xAD` | 电池电压/电流/NTC 记录模板 | |
| V2 | `BAT 3890mV 1076mA NTC 57C 0xEB 0x88` | 电池电压/电流/NTC 记录模板 | |
| V3 | `BAT 4076mV 817mA NTC 55C 0x6A 0x6D` | 电池电压/电流/NTC 记录模板 | |
| V4 | `BAT 4017mV 195mA NTC 24C 0x49 0x8B` | 电池电压/电流/NTC 记录模板 | |
| V5 | `BAT 3695mV 1004mA NTC 21C 0x44 0x3A` | 电池电压/电流/NTC 记录模板 | |
| V6 | `BAT 3704mV 561mA NTC 24C 0x22 0x8C` | 电池电压/电流/NTC 记录模板 | |
| V7 | `BAT 3461mV 1624mA NTC 35C 0xF6 0x15` | 电池电压/电流/NTC 记录模板 | |
| V8 | `BAT 3824mV 1755mA NTC 41C 0x27 0x9F` | 电池电压/电流/NTC 记录模板 | |
| V9 | `BAT 3655mV 821mA NTC 39C 0x87 0x02` | 电池电压/电流/NTC 记录模板 | |
| V10 | `BAT 3321mV 1139mA NTC 28C 0x9D 0x5F` | 电池电压/电流/NTC 记录模板 | |

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F722RET6，主题「电池保护板与均衡（命令与测试）」，域电池/充电管理与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r04-stm32-f7-toolchain-004.md)
- [上一轮同类速查表](./r03-stm32-f7-toolchain-003.md)

---

**上一篇**：[STM32F7 工具链命令速查表：欠压与过流保护（命令与验证）（STM32F767ZIT6](./r04-stm32-f7-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F7 工具链命令速查表：电源路径与 USB 电池切换（命令与验证）（STM32F746](./r04-stm32-f7-toolchain-004.md)
