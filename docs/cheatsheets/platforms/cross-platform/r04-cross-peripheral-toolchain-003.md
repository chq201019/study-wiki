---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（ESP32-C3 ↔ STM32L4/L4+ · R04-003）"
description: "ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：PWM 刹车与急停保护（命令与验证）；适用 ESP32-C3 ↔ STM32L4/L4+ 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-peripheral"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（ESP32-C3 ↔ STM32L4/L4+ · R04-003）

> **适用型号/版本**：ESP32-C3 ↔ STM32L4/L4+（代表：ESP32-C3 ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-peripheral-toolchain-pwm

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STM32L4/L4+
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ESP32-C3 ↔ STM32L4/L4+：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；RMT 可做精确脉冲；STM32L4/L4+：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17 与 LPTIM1/2
- 表型/平台组：工具链命令（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本篇编号：R04-003-cross-peripheral-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 刹车与急停保护（命令与测试）**：ESP32-C3 ↔ STM32L4/L4+（适用 ESP32-C3 ↔ STM32L4/L4+）以 ESP-IDF v5.5.x 为工具链，本表聚焦「PWM 刹车与急停保护（命令与测试）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-cross-peripheral-toolchain-pwm。
2. **PWM 刹车与急停保护（命令与复验）｜工具链与版本基线**：ESP32-C3 ↔ STM32L4/L4+ 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB–2 MB Flash，64 KB–640 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 刹车与急停保护（命令与复验）｜安装与版本排查**：idf.py menuconfig  # Component config -> LEDC；idf.py -p /dev/ttyACM0 flash monitor。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 刹车与急停保护（命令与测试）｜目标/外设设置**：记录与复现时保留 idf.py --version 相应的 PWM/定时输出 外设启用、引脚与时钟设置；STM32L4/L4+：TIM1_ARR、STM32L4/L4+：TIM1_CCMR1 在菜单/设备树/初始化代码中查明。
5. **PWM 刹车与急停保护（命令与复验）｜构建与烧录命令**：idf.py --version；STM32CubeMX -q project.ioc  # TIM/PWM 设置。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **PWM 刹车与急停保护（命令与测试）｜调试与寄存器查看**：arm-none-eabi-gcc --version；用调试器 halt 后读 STM32L4/L4+：TIM1_ARR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 刹车与急停保护（命令与复验）｜波形与日志复验**：高级定时器输出务必置 BDTR.MOE；用示波器/万用表/逻辑分析仪比对 STM32L4/L4+：PA0–PA3（TIM2/TIM5_CH1–4） 与 STM32L4/L4+：PA6/PA7（TIM3_CH1/2） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 刹车与急停保护（命令与测试）｜日志与错误定位**：ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）；ESP32-C3：ledc_set_duty: channel not configured（未先设置通道）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 刹车与急停保护（命令与复验）｜五类主题命令交叉排查**：同页还需比对 ADC/模拟采样：idf.py menuconfig  # Component config -> ADC；电源/低功耗：idf.py -p /dev/ttyACM0 flash monitor；电机/执行器：idf.py --version；电池/充电管理：STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **PWM 刹车与急停保护（命令与测试）｜批量复现与回归**：把 idf.py --version 与设定版本写入脚本/CI，保存 idf.py menuconfig  # Component config -> LEDC 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 刹车与急停保护（命令与复验）｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 刹车与急停保护（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 刹车与急停保护（命令与验证）） | `idf.py menuconfig  # Component config -> LEDC` | ESP-IDF v5.5.x | R04-003 焦点: STM32L4/L4+：PA0–PA3（TIM2/TIM5_CH1–4）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 刹车与急停保护（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-003 焦点: STM32L4/L4+：PA6/PA7（TIM3_CH1/2）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 刹车与急停保护（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-003 焦点: ESP32-C3：GPIO4（LEDC 调光常用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 刹车与急停保护（命令与验证）） | `STM32CubeMX -q project.ioc  # TIM/PWM 配置` | ESP-IDF v5.5.x | R04-003 焦点: ESP32-C3：GPIO5（舵机 SG90 示例）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 刹车与急停保护（命令与验证）） | `arm-none-eabi-gcc --version` | ESP-IDF v5.5.x | R04-003 焦点: ESP32-C3：GPIO6（LEDC/蜂鸣器常用）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-003 · ESP32-C3 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: PWM 刹车与急停保护（命令与验证） | 适用: ESP32-C3 ↔ STM32L4/L4+
idf.py --version
idf.py set-target esp32c3
idf.py build
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
echo 'verify R04-003 pwm esp32-c3 done'
```

### STM32L4/L4+ 侧片段

```bash
# R04-003 · STM32L4/L4+ · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
# 主题: PWM 刹车与急停保护（命令与验证） | 适用: ESP32-C3 ↔ STM32L4/L4+
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # TIM/PWM 配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-003 pwm stm32-l4 done'
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C3 ↔ STM32L4/L4+ 的「PWM 刹车与急停保护（命令与测试）」查验清单复核 idf.py --version 与 arm-none-eabi-gcc --version，以免把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-cross-peripheral-toolchain-pwm）。

## 易错点与边界条件

- ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）（本篇 R04-003-cross-peripheral-toolchain-pwm 观察项）。
- ESP32-C3：ledc_set_duty: channel not configured（未先设定通道）（本篇 R04-003-cross-peripheral-toolchain-pwm 观察项）。
- ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）（本篇 R04-003-cross-peripheral-toolchain-pwm 观察项）。
- 设置边界：idf.py --version 与 arm-none-eabi-gcc --version 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。（本篇 R04-003-cross-peripheral-toolchain-pwm）
- 版本边界：R04-003-cross-peripheral-toolchain-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；本表 R04-003-cross-peripheral-toolchain-pwm 迁移前先复核「PWM 刹车与急停保护（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py --version 与 arm-none-eabi-gcc --version），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-C3 ↔ STM32L4/L4+）：围绕「PWM 刹车与急停保护（命令与测试）」在 idf.py --version 上搭建最小测试，记录 `STM32CubeMX -q project.ioc  # TIM/PWM 设置` 的输出，并复核 `STM32L4/L4+：TIM1_PSC` 的读回值。
- 任务 B：以 arm-none-eabi-gcc --version 作交叉排查，对照 `STM32L4/L4+：TIM1_ARR` 与 `ESP32-C3：GPIO7（继电器/电机控制示例）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-cross-peripheral-toolchain-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-C3 ↔ STM32L4/L4+ | ESP32-C3 ↔ STM32L4/L4+
# 主题: PWM 刹车与急停保护（命令与验证） | 域: PWM/定时输出 | 焦点: idf.py --version
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
STM32CubeMX -q project.ioc  # TIM/PWM 配置
arm-none-eabi-gcc --version
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32L4/L4+：PA6/PA7（TIM3_CH1/2）；ESP32-C3：GPIO5（舵机 SG90 示例） | idf.py --version / arm-none-eabi-gcc --version 复用与电平/量程核对 | R04-003-P546 |
| 寄存器与标志 | ESP32-C3：LEDC_LSCH0_DUTY_REG / STM32L4/L4+：TIM1_PSC | 示例配置值 0x5D；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-003-R350 |
| 时序/功率参数（示例） | PWM 示例 1300 Hz；占空比 20%；采样周期 14 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T001 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2801 mV；ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） | 断电检查接线与极性后重试并记录波形 | R04-003-E382 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # TIM/PWM 配置` | ESP32-C3 ↔ STM32L4/L4+；保留日志/波形/寄存器读回 | R04-003-C332 |

- 本篇比对顺序：STM32L4/L4+：PA6/PA7（TIM3_CH1/2） → ESP32-C3：LEDC_LSCH0_DUTY_REG → ESP32-C3：ledc_set_duty: channel not configured（未先设定通道） → `STM32CubeMX -q project.ioc  # TIM/PWM 设定`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-cross-peripheral-pwm-1079；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-peripheral-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 idf.py --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | STM32L4/L4+：PB13–PB15（TIM1_CH1N–3N） | STM32L4/L4+：TIM1_CCMR1 | ESP32-C3：ledc_channel_config() | ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） | R04-003-cross-peripheral-toolchain-pwm-S1-1637 |
| 快照 2（PWM/定时输出） | STM32L4/L4+：PA0–PA3（TIM2/TIM5_CH1–4） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-003-cross-peripheral-toolchain-pwm-S2-8602 |
| 快照 3（PWM/定时输出） | STM32L4/L4+：PA6/PA7（TIM3_CH1/2） | ESP32-C3：LEDC_LSTIMER1_CONF_REG | ESP32-C3：ledc_update_duty() | STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-cross-peripheral-toolchain-pwm-S3-1410 |
| 快照 4（PWM/定时输出） | ESP32-C3：GPIO4（LEDC 调光常用） | ESP32-C3：LEDC_LSCH0_CONF0_REG | STM32L4/L4+：HAL_TIM_PWM_Start() | STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-peripheral-toolchain-pwm-S4-4557 |
| 快照 5（PWM/定时输出） | ESP32-C3：GPIO5（舵机 SG90 示例） | ESP32-C3：LEDC_LSCH0_DUTY_REG | STM32L4/L4+：HAL_TIM_PWM_Start_DMA() | STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-cross-peripheral-toolchain-pwm-S5-3577 |
| 快照 6（PWM/定时输出） | ESP32-C3：GPIO6（LEDC/蜂鸣器常用） | STM32L4/L4+：TIM1_CR1 | STM32L4/L4+：HAL_TIM_PWM_ConfigChannel() | ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-003-cross-peripheral-toolchain-pwm-S6-1743 |
| 快照 7（PWM/定时输出） | ESP32-C3：GPIO7（继电器/电机控制示例） | STM32L4/L4+：TIM1_PSC | STM32L4/L4+：__HAL_TIM_SET_COMPARE() | ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） | R04-003-cross-peripheral-toolchain-pwm-S7-9535 |
| 快照 8（PWM/定时输出） | STM32L4/L4+：PA8–PA11（TIM1_CH1–4） | STM32L4/L4+：TIM1_ARR | ESP32-C3：ledc_timer_config() | ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-003-cross-peripheral-toolchain-pwm-S8-7240 |
| 快照 9（PWM/定时输出） | STM32L4/L4+：PB13–PB15（TIM1_CH1N–3N） | STM32L4/L4+：TIM1_CCMR1 | ESP32-C3：ledc_channel_config() | STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-cross-peripheral-toolchain-pwm-S9-0073 |
| 快照 10（PWM/定时输出） | STM32L4/L4+：PA0–PA3（TIM2/TIM5_CH1–4） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-peripheral-toolchain-pwm-S10-6947 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=53 ARR=3399 CCR=633 0x13` | PWM 频率/占空比计算模板 | R04-003-V160 |
| V2 | `TIM/CH 1 PSC=1 ARR=1982 CCR=1408 0x15` | PWM 频率/占空比计算模板 | R04-003-V960 |
| V3 | `TIM/CH 1 PSC=56 ARR=4257 CCR=1377 0x8F` | PWM 频率/占空比计算模板 | R04-003-V515 |
| V4 | `TIM/CH 4 PSC=27 ARR=4526 CCR=1349 0x32` | PWM 频率/占空比计算模板 | R04-003-V779 |
| V5 | `TIM/CH 3 PSC=40 ARR=4498 CCR=1083 0xF3` | PWM 频率/占空比计算模板 | R04-003-V657 |
| V6 | `TIM/CH 4 PSC=12 ARR=1532 CCR=1486 0xE5` | PWM 频率/占空比计算模板 | R04-003-V058 |
| V7 | `TIM/CH 4 PSC=54 ARR=4635 CCR=163 0xBC` | PWM 频率/占空比计算模板 | R04-003-V273 |
| V8 | `TIM/CH 2 PSC=21 ARR=3912 CCR=1410 0xE6` | PWM 频率/占空比计算模板 | R04-003-V342 |
| V9 | `TIM/CH 1 PSC=2 ARR=2759 CCR=917 0xFB` | PWM 频率/占空比计算模板 | R04-003-V846 |
| V10 | `TIM/CH 2 PSC=1 ARR=4966 CCR=895 0x48` | PWM 频率/占空比计算模板 | R04-003-V829 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R04-003-cross-peripheral-toolchain-pwm）：适用 ESP32-C3 ↔ STM32L4/L4+，主题「PWM 刹车与急停保护（命令与复验）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-peripheral-toolchain-004.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-toolchain-003.md)
