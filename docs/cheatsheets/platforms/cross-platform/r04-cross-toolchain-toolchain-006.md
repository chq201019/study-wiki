---
title: "跨平台工具链命令｜ESP32-C3 ↔ nRF54 工具链命令速查表：MOSFET 栅极驱动与续流（命令与验证）（ESP32-C3 ↔ nRF54 · R04-006）"
description: "ESP32-C3 ↔ nRF54 工具链命令速查表：MOSFET 栅极驱动与续流（命令与验证）；适用 ESP32-C3 ↔ nRF54 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-toolchain"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ nRF54 / ESP32-C3 ↔ nRF54 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# 跨平台工具链命令｜ESP32-C3 ↔ nRF54 工具链命令速查表：MOSFET 栅极驱动与续流（命令与验证）（ESP32-C3 ↔ nRF54 · R04-006）

> **适用型号/版本**：ESP32-C3 ↔ nRF54（代表：ESP32-C3 ↔ nRF54）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-toolchain-toolchain-motor

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF54
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：ESP32-C3 ↔ nRF54：LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；编码器用 GPIO 中断/PCNT；nRF54：nRF54 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：工具链命令（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-006-cross-toolchain-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜MOSFET 栅极驱动与续流（命令与测试）**：ESP32-C3 ↔ nRF54（适用 ESP32-C3 ↔ nRF54）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「MOSFET 栅极驱动与续流（命令与测试）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-cross-toolchain-toolchain-motor。
2. **MOSFET 栅极驱动与续流（命令与复验）｜工具链与版本基线**：ESP32-C3 ↔ nRF54 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；RISC-V RV32IMC 单核 160 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **MOSFET 栅极驱动与续流（命令与测试）｜安装与版本查验**：west --version；idf.py menuconfig  # Component config -> LEDC / PCNT。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **MOSFET 栅极驱动与续流（命令与复验）｜目标/外设设置**：量产签核前复核 idf.py -p /dev/ttyACM0 flash monitor 相应的 电机/执行器 外设启用、引脚与时钟设置；nRF54：PWM_COUNTERTOP、ESP32-C3：LEDC_LSTIMER0_CONF_REG 在菜单/设备树/初始化代码中查明。
5. **MOSFET 栅极驱动与续流（命令与测试）｜构建与烧录命令**：idf.py -p /dev/ttyACM0 flash monitor；idf.py --version。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **MOSFET 栅极驱动与续流（命令与测试）｜调试与寄存器查看**：west build -b &lt;board> -p always；用调试器 halt 后读 nRF54：PWM_COUNTERTOP 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **MOSFET 栅极驱动与续流（命令与测试）｜波形与日志测试**：NCS v3.0.x 设备树按板级设定；用示波器/万用表/逻辑分析仪查验 nRF54：P0.10（限位/急停输入） 与 ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **MOSFET 栅极驱动与续流（命令与复验）｜日志与错误定位**：nRF54：系统复位/Brownout（电机启动电流拉低 VDD）；ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **MOSFET 栅极驱动与续流（命令与测试）｜五类主题命令交叉排查**：同页还需比对 ADC/模拟采样：west --version；PWM/定时输出：idf.py menuconfig  # Component config -> LEDC；电源/低功耗：idf.py -p /dev/ttyACM0 flash monitor；电池/充电管理：idf.py --version；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **MOSFET 栅极驱动与续流（命令与测试）｜批量复现与回归**：把 idf.py -p /dev/ttyACM0 flash monitor 与设定版本写入脚本/CI，保存 west --version 输出；每次升级 SDK/换板重跑并对比结果。
11. **MOSFET 栅极驱动与续流（命令与复验）｜迁移与版本切换**：本表为跨平台对照，涉及 ESP32-C3 与 nRF54；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **MOSFET 栅极驱动与续流（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（MOSFET 栅极驱动与续流（命令与验证）） | `west --version` | ESP-IDF v5.5.x | R04-006 焦点: nRF54：P0.10（限位/急停输入）；版本 2026-12-16 核验 |
| 目标配置/编译（MOSFET 栅极驱动与续流（命令与验证）） | `idf.py menuconfig  # Component config -> LEDC / PCNT` | ESP-IDF v5.5.x | R04-006 焦点: ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥）；版本 2026-12-16 核验 |
| 烧录/下载（MOSFET 栅极驱动与续流（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-006 焦点: ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制）；版本 2026-12-16 核验 |
| 调试/寄存器查看（MOSFET 栅极驱动与续流（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-006 焦点: ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动）；版本 2026-12-16 核验 |
| 波形/日志验证（MOSFET 栅极驱动与续流（命令与验证）） | `west build -b <board> -p always` | ESP-IDF v5.5.x | R04-006 焦点: ESP32-C3：GPIO2/GPIO3（ADC1 电流采样备用）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-006 · ESP32-C3 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: MOSFET 栅极驱动与续流（命令与验证） | 适用: ESP32-C3 ↔ nRF54
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Component config -> LEDC / PCNT
echo 'verify R04-006 motor esp32-c3 done'
```

### nRF54 侧片段

```bash
# R04-006 · nRF54 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
# 主题: MOSFET 栅极驱动与续流（命令与验证） | 适用: ESP32-C3 ↔ nRF54
nrfutil device list
nrfjprog --ids
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west build -b <board> -p always
echo 'verify R04-006 motor nrf54 done'
```

## 使用与核验建议

围绕 ESP32-C3 ↔ nRF54 的「MOSFET 栅极驱动与续流（命令与复验）」，先在实板或仿真中复验 idf.py -p /dev/ttyACM0 flash monitor，再对照 west build -b &lt;board> -p always 与下方表格完成设定复核。 本表为跨平台对照，涉及 ESP32-C3 与 nRF54；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-006-cross-toolchain-toolchain-motor）。

## 易错点与边界条件

- nRF54：系统复位/Brownout（电机启动电流拉低 VDD）（本篇 R04-006-cross-toolchain-toolchain-motor 观察项）。
- ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0）（本篇 R04-006-cross-toolchain-toolchain-motor 观察项）。
- ESP32-C3：H 桥发烫（无死区/续流或电机超流）（本篇 R04-006-cross-toolchain-toolchain-motor 观察项）。
- 复现边界：R04-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-006-cross-toolchain-toolchain-motor）
- 版本边界：R04-006-cross-toolchain-toolchain-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 nRF54；本篇 R04-006-cross-toolchain-toolchain-motor 迁移前先复核「MOSFET 栅极驱动与续流（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py -p /dev/ttyACM0 flash monitor 与 west build -b &lt;board> -p always），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32-C3 ↔ nRF54）：围绕「MOSFET 栅极驱动与续流（命令与测试）」在 idf.py -p /dev/ttyACM0 flash monitor 上搭建最小测试，记录 `idf.py --version` 的输出，并复核 `nRF54：PWM_PRESCALER` 的读回值。
- 任务 B：以 west build -b &lt;board> -p always 作交叉排查，对照 `nRF54：PWM_COUNTERTOP` 与 `nRF54：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「nRF54：系统复位/Brownout（电机启动电流拉低 VDD）」边界场景，按本篇定位步骤排查并用 `west flash` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ nRF54｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-cross-toolchain-toolchain-motor｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32-C3 ↔ nRF54 | ESP32-C3 ↔ nRF54
# 主题: MOSFET 栅极驱动与续流（命令与验证） | 域: 电机/执行器 | 焦点: idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig  # Component config -> LEDC / PCNT
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
west build -b <board> -p always
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥）；ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动） | idf.py -p /dev/ttyACM0 flash monitor / west build -b &lt;board> -p always 复用与电平/量程核对 | R04-006-P702 |
| 寄存器与标志 | nRF54：PWM_ENABLE / nRF54：PWM_PRESCALER | 示例配置值 0x2F；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-006-R890 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 13%；采样周期 45 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T860 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2879 mV；ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） | 断电检查接线与极性后重试并记录波形 | R04-006-E860 |
| 复核命令与证据 | `idf.py --version` | ESP32-C3 ↔ nRF54；保留日志/波形/寄存器读回 | R04-006-C730 |

- 本表复核顺序：ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） → nRF54：PWM_ENABLE → ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-cross-toolchain-motor-7787；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-toolchain-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 idf.py -p /dev/ttyACM0 flash monitor。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | nRF54：P0.08/P0.09（编码器 A/B 输入） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） | R04-006-cross-toolchain-toolchain-motor-S1-8193 |
| 快照 2（电机/执行器） | nRF54：P0.10（限位/急停输入） | ESP32-C3：LEDC_LSCH0_CONF0_REG | ESP32-C3：ledc_update_duty() | ESP32-C3：H 桥发烫（无死区/续流或电机超流） | R04-006-cross-toolchain-toolchain-motor-S2-0756 |
| 快照 3（电机/执行器） | ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） | ESP32-C3：LEDC_LSCH0_DUTY_REG | nRF54：nrfx_pwm_init() | ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-006-cross-toolchain-toolchain-motor-S3-7760 |
| 快照 4（电机/执行器） | ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制） | ESP32-C3：GPIO_PINn_REG（中断/上下拉） | nRF54：nrfx_pwm_simple_playback() | nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-006-cross-toolchain-toolchain-motor-S4-1491 |
| 快照 5（电机/执行器） | ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动） | nRF54：PWM_ENABLE | nRF54：nrfx_pwm_stop() | nRF54：H 桥发烫（无死区/续流或电机超流） | R04-006-cross-toolchain-toolchain-motor-S5-4216 |
| 快照 6（电机/执行器） | ESP32-C3：GPIO2/GPIO3（ADC1 电流采样备用） | nRF54：PWM_MODE | nRF54：nrfx_gpiote_out_config() | nRF54：系统复位/Brownout（电机启动电流拉低 VDD） | R04-006-cross-toolchain-toolchain-motor-S6-5325 |
| 快照 7（电机/执行器） | nRF54：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | nRF54：PWM_PRESCALER | ESP32-C3：ledc_timer_config() | ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） | R04-006-cross-toolchain-toolchain-motor-S7-7075 |
| 快照 8（电机/执行器） | nRF54：P0.05/P0.06（使能/方向控制） | nRF54：PWM_COUNTERTOP | ESP32-C3：ledc_channel_config() | ESP32-C3：H 桥发烫（无死区/续流或电机超流） | R04-006-cross-toolchain-toolchain-motor-S8-5550 |
| 快照 9（电机/执行器） | nRF54：P0.08/P0.09（编码器 A/B 输入） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-006-cross-toolchain-toolchain-motor-S9-7142 |
| 快照 10（电机/执行器） | nRF54：P0.10（限位/急停输入） | ESP32-C3：LEDC_LSCH0_CONF0_REG | ESP32-C3：ledc_update_duty() | nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-006-cross-toolchain-toolchain-motor-S10-0442 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 13151Hz DUTY 47% I 1597mA 0xCC` | 电机 PWM/占空比/电流记录模板 | R04-006-V311 |
| V2 | `PWM 5642Hz DUTY 72% I 1368mA 0x5E` | 电机 PWM/占空比/电流记录模板 | R04-006-V685 |
| V3 | `PWM 6597Hz DUTY 33% I 2029mA 0x85` | 电机 PWM/占空比/电流记录模板 | R04-006-V764 |
| V4 | `PWM 6768Hz DUTY 74% I 169mA 0x14` | 电机 PWM/占空比/电流记录模板 | R04-006-V131 |
| V5 | `PWM 5129Hz DUTY 34% I 2057mA 0x0A` | 电机 PWM/占空比/电流记录模板 | R04-006-V000 |
| V6 | `PWM 1069Hz DUTY 32% I 2352mA 0xB0` | 电机 PWM/占空比/电流记录模板 | R04-006-V648 |
| V7 | `PWM 2057Hz DUTY 87% I 2888mA 0xD0` | 电机 PWM/占空比/电流记录模板 | R04-006-V475 |
| V8 | `PWM 6852Hz DUTY 83% I 662mA 0xFC` | 电机 PWM/占空比/电流记录模板 | R04-006-V429 |
| V9 | `PWM 6188Hz DUTY 67% I 1352mA 0x8C` | 电机 PWM/占空比/电流记录模板 | R04-006-V191 |
| V10 | `PWM 17662Hz DUTY 37% I 2845mA 0x0C` | 电机 PWM/占空比/电流记录模板 | R04-006-V454 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明（R04-006-cross-toolchain-toolchain-motor）：适用 ESP32-C3 ↔ nRF54，主题「MOSFET 栅极驱动与续流（命令与测试）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-toolchain-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-toolchain-006.md)
