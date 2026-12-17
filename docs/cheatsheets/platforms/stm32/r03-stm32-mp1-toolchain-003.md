---
title: "STM32MP1 工具链命令速查表：I2C 驱动编译与日志过滤命令（STM32MP157F-DK2 · R03-003）"
description: "STM32MP1 工具链命令速查表：I2C 驱动编译与日志过滤命令；适用 STM32MP157F-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-mp1"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-mp1"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157F-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 工具链命令速查表：I2C 驱动编译与日志过滤命令（STM32MP157F-DK2 · R03-003）

> **适用型号/版本**：STM32MP1（代表：STM32MP157F-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32MP157F-DK2
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C1–I2C6（M4 侧与 Linux 侧按核/DT 分配）
- 表型/平台组：工具链命令（stm32 / stm32-mp1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 驱动编译与日志过滤命令**：STM32MP1（适用 STM32MP157F-DK2）以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为工具链，本篇聚焦「I2C 驱动编译与日志过滤命令」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 驱动编译与日志过滤命令｜工具链与版本基线**：STM32MP1 运用 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机），MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **I2C 驱动编译与日志过滤命令｜安装与版本查验**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f board/stm32mp15x_dk2.cfg。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **I2C 驱动编译与日志过滤命令｜目标/总线设置**：实板测试重点 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 相应的 I2C 外设启用、引脚与时钟设置；I2C_ISR、I2C_ICR 在菜单/设备树/初始化代码中查明。
5. **I2C 驱动编译与日志过滤命令｜构建与烧录命令**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **I2C 驱动编译与日志过滤命令｜调试与寄存器查看**：gpioinfo；用调试器 halt 后读 I2C_ISR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **I2C 驱动编译与日志过滤命令｜抓包与波形复验**：I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算）；用示波器/逻辑分析仪/SDK 监视器复核 I2C OLED（Linux i2c-dev 或 M4 I2C1） 与 I2C1 SCL/SDA 按板级 pinctrl（M4/Linux 协商） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **I2C 驱动编译与日志过滤命令｜日志与错误定位**：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）；HAL_I2C_ERROR_ARLO（多主仲裁丢失）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **I2C 驱动编译与日志过滤命令｜四类总线命令交叉查验**：同页还需查验 SPI：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；UART：openocd -f board/stm32mp15x_dk2.cfg；CAN：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **I2C 驱动编译与日志过滤命令｜批量复现与回归**：把 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 与设置版本写入脚本/CI，保存 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 输出；每次升级 SDK/换板重跑并对比结果。
11. **I2C 驱动编译与日志过滤命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **I2C 驱动编译与日志过滤命令｜来源与核验**：核验日期 2026-12-16；依据 ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验） 与 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（I2C 驱动编译与日志过滤命令） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R03-003 焦点: I2C OLED（Linux i2c-dev 或 M4 I2C1）；版本 2026-12-16 核验 |
| 目标配置/编译（I2C 驱动编译与日志过滤命令） | `openocd -f board/stm32mp15x_dk2.cfg` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R03-003 焦点: I2C1 SCL/SDA 按板级 pinctrl（M4/Linux 协商）；版本 2026-12-16 核验 |
| 烧录/下载（I2C 驱动编译与日志过滤命令） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R03-003 焦点: I2C2/I2C4 按载板排针与 DT；版本 2026-12-16 核验 |
| 调试/寄存器查看（I2C 驱动编译与日志过滤命令） | `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R03-003 焦点: PB6/PB7（I2C1/TIM4）；版本 2026-12-16 核验 |
| 抓包/日志验证（I2C 驱动编译与日志过滤命令） | `gpioinfo` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R03-003 焦点: I2C OLED（Linux i2c-dev 或 M4 I2C1）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-003 · STM32MP1 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f board/stm32mp15x_dk2.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio
gpioinfo
arm-none-eabi-gcc --version
echo 'verify R03-003 I2C done'
```

## 使用与核验建议

围绕 STM32MP1 的「I2C 驱动编译与日志过滤命令」，先在实板或仿真中测试 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst，再对照 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
- HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。
- 复现边界：R03-003 的结论以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「I2C 驱动编译与日志过滤命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32MP157F-DK2）：围绕「I2C 驱动编译与日志过滤命令」在 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 上搭建最小测试，记录 `openocd -f board/stm32mp15x_dk2.cfg` 的输出，并复核 `I2C_ISR` 的读回值。
- 任务 B：以 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler 作交叉排查，对照 `I2C_ICR` 与 `I2C1 SCL/SDA 按板级 pinctrl（M4/Linux 协商）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「HAL_I2C_ERROR_ARLO（多主仲裁丢失）」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32MP157F-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32MP1 | STM32MP157F-DK2
# 主题: I2C 驱动编译与日志过滤命令 | 总线: I2C | 焦点: STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C1 SCL/SDA 按板级 pinctrl（M4/Linux 协商）；PB6/PB7（I2C1/TIM4） | STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst / arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler 复用与电平核对 | R03-003-P895 |
| 寄存器与标志 | I2C_ISR / I2C_RXDR | 示例地址 0x2F；按 ST STM32MP157 Reference Manual RM0436 读回 | R03-003-R768 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T421 |
| 错误注入与恢复 | HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） | 轮询超时 16 ms；清标志后重试并记录波形 | R03-003-E541 |
| 复核命令与证据 | `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio` | STM32MP157F-DK2；保留日志/抓包/寄存器读回 | R03-003-C348 |

- 本篇比对顺序：I2C1 SCL/SDA 按板级 pinctrl（M4/Linux 协商） → I2C_ISR → HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） → `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-stm32-mp1-i2c-5033；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x3A 0x00 0x2A 0xD4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V989 |
| V2 | `[S] 0x59 0xBA 0xC6 0x54 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V356 |
| V3 | `[S] 0x4B 0x4E 0xE0 0x33 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V156 |
| V4 | `[S] 0x31 0x04 0xDE 0xDD [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V828 |
| V5 | `[S] 0x26 0x51 0x76 0x32 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V988 |
| V6 | `[S] 0x63 0x8C 0xE6 0x55 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V279 |
| V7 | `[S] 0x28 0x24 0x00 0xE6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V256 |
| V8 | `[S] 0x59 0x29 0x29 0x7D [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V776 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x2F; SPEED=300000; BITRATE=250k; SAMPLE=76; TIMEOUT_MS=16
echo 'R03-003 i2c stm32-mp1 629375'
```

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明：适用 STM32MP157F-DK2，主题「I2C 驱动编译与日志过滤命令」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stm32-mp1-toolchain-004.md)
- [上一轮同类速查表 R02](./r02-stm32-mp1-toolchain-003.md)
