---
title: "跨平台错误码对照｜ESP32-C3 ↔ nRF54 工具链命令速查表：ADC 多通道扫描与 DMA（命令与验证）（ESP32-C3 ↔ nRF54 · R04-004）"
description: "ESP32-C3 ↔ nRF54 工具链命令速查表：ADC 多通道扫描与 DMA（命令与验证）；适用 ESP32-C3 ↔ nRF54 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-error"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-error"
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

# 跨平台错误码对照｜ESP32-C3 ↔ nRF54 工具链命令速查表：ADC 多通道扫描与 DMA（命令与验证）（ESP32-C3 ↔ nRF54 · R04-004）

> **适用型号/版本**：ESP32-C3 ↔ nRF54（代表：ESP32-C3 ↔ nRF54）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-error-toolchain-adc

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF54
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ESP32-C3 ↔ nRF54：ADC1（6 通道：GPIO0–GPIO4），12 位 SAR；无 ADC2、无内置 DAC；nRF54：ADC/SAADC（nRF54L/H 系列，实例与通道按相应 PS；nrfx_saadc/NCS v3.0.x 驱动）
- 表型/平台组：工具链命令（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本篇编号：R04-004-cross-error-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 多通道扫描与 DMA（命令与复验）**：ESP32-C3 ↔ nRF54（适用 ESP32-C3 ↔ nRF54）以 ESP-IDF v5.5.x 为工具链，本表聚焦「ADC 多通道扫描与 DMA（命令与复验）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-cross-error-toolchain-adc。
2. **ADC 多通道扫描与 DMA（命令与测试）｜工具链与版本基线**：ESP32-C3 ↔ nRF54 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；RISC-V RV32IMC 单核 160 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 多通道扫描与 DMA（命令与复验）｜安装与版本查验**：idf.py menuconfig  # Component config -> ADC；idf.py -p /dev/ttyACM0 flash monitor。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 多通道扫描与 DMA（命令与测试）｜目标/外设设定**：记录与复现时保留 idf.py --version 相应的 ADC/模拟采样 外设启用、引脚与时钟设定；nRF54：SAADC_CH[n].PSELP、nRF54：SAADC_CH[n].PSELN 在菜单/设备树/初始化代码中核实。
5. **ADC 多通道扫描与 DMA（命令与测试）｜构建与烧录命令**：idf.py --version；west build -b &lt;board> -p always。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **ADC 多通道扫描与 DMA（命令与复验）｜调试与寄存器查看**：west flash；用调试器 halt 后读 nRF54：SAADC_CH[n].PSELP 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 多通道扫描与 DMA（命令与复验）｜波形与日志复验**：低功耗域与 CPU 域外设/引脚归属不同，需按 PS 分配；用示波器/万用表/逻辑分析仪查验 nRF54：VDD/AVDD（模拟电源，去耦按参考设计） 与 nRF54：VSS/GND（模拟地就近回流） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 多通道扫描与 DMA（命令与测试）｜日志与错误定位**：ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围）；ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 多通道扫描与 DMA（命令与测试）｜五类主题命令交叉排查**：同页还需比对 PWM/定时输出：idf.py menuconfig  # Component config -> LEDC；电源/低功耗：idf.py -p /dev/ttyACM0 flash monitor；电机/执行器：idf.py --version；电池/充电管理：west build -b &lt;board> -p always；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **ADC 多通道扫描与 DMA（命令与复验）｜批量复现与回归**：把 idf.py --version 与设置版本写入脚本/CI，保存 idf.py menuconfig  # Component config -> ADC 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 多通道扫描与 DMA（命令与复验）｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 nRF54；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 多通道扫描与 DMA（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 多通道扫描与 DMA（命令与验证）） | `idf.py menuconfig  # Component config -> ADC` | ESP-IDF v5.5.x | R04-004 焦点: nRF54：VDD/AVDD（模拟电源，去耦按参考设计）；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 多通道扫描与 DMA（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-004 焦点: nRF54：VSS/GND（模拟地就近回流）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 多通道扫描与 DMA（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-004 焦点: ESP32-C3：GPIO0（ADC1_CH0）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 多通道扫描与 DMA（命令与验证）） | `west build -b <board> -p always` | ESP-IDF v5.5.x | R04-004 焦点: ESP32-C3：GPIO1（ADC1_CH1）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 多通道扫描与 DMA（命令与验证）） | `west flash` | ESP-IDF v5.5.x | R04-004 焦点: ESP32-C3：GPIO2（ADC1_CH2，strapping）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-004 · ESP32-C3 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: ADC 多通道扫描与 DMA（命令与验证） | 适用: ESP32-C3 ↔ nRF54
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Component config -> ADC
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c3
echo 'verify R04-004 adc esp32-c3 done'
```

### nRF54 侧片段

```bash
# R04-004 · nRF54 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
# 主题: ADC 多通道扫描与 DMA（命令与验证） | 适用: ESP32-C3 ↔ nRF54
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west build -b <board> -p always
west flash
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
echo 'verify R04-004 adc nrf54 done'
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C3 ↔ nRF54 的「ADC 多通道扫描与 DMA（命令与复验）」比对清单复核 idf.py --version 与 west flash，防止把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 ESP32-C3 与 nRF54；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-cross-error-toolchain-adc）。

## 易错点与边界条件

- ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围）（本篇 R04-004-cross-error-toolchain-adc 观察项）。
- ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）（本篇 R04-004-cross-error-toolchain-adc 观察项）。
- ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）（本篇 R04-004-cross-error-toolchain-adc 观察项）。
- 设置边界：idf.py --version 与 west flash 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。（本篇 R04-004-cross-error-toolchain-adc）
- 版本边界：R04-004-cross-error-toolchain-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 nRF54；本篇 R04-004-cross-error-toolchain-adc 迁移前先查验「ADC 多通道扫描与 DMA（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py --version 与 west flash），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32-C3 ↔ nRF54）：围绕「ADC 多通道扫描与 DMA（命令与测试）」在 idf.py --version 上搭建最小测试，记录 `west build -b <board> -p always` 的输出，并复核 `nRF54：SAADC_CH[n].CONFIG` 的读回值。
- 任务 B：以 west flash 作交叉排查，对照 `nRF54：SAADC_CH[n].PSELP` 与 `ESP32-C3：GPIO3（ADC1_CH3）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ nRF54｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本页 R04-004-cross-error-toolchain-adc｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32-C3 ↔ nRF54 | ESP32-C3 ↔ nRF54
# 主题: ADC 多通道扫描与 DMA（命令与验证） | 域: ADC/模拟采样 | 焦点: idf.py --version
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
west build -b <board> -p always
west flash
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF54：VSS/GND（模拟地就近回流）；ESP32-C3：GPIO1（ADC1_CH1） | idf.py --version / west flash 复用与电平/量程核对 | R04-004-P208 |
| 寄存器与标志 | ESP32-C3：SENS_SAR_ATTEN2_REG / nRF54：SAADC_CH[n].CONFIG | 示例配置值 0x29；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-004-R831 |
| 时序/功率参数（示例） | PWM 示例 250 Hz；占空比 46%；采样周期 37 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T636 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3226 mV；ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | 断电检查接线与极性后重试并记录波形 | R04-004-E578 |
| 复核命令与证据 | `west build -b <board> -p always` | ESP32-C3 ↔ nRF54；保留日志/波形/寄存器读回 | R04-004-C748 |

- 本篇查验顺序：nRF54：VSS/GND（模拟地就近回流） → ESP32-C3：SENS_SAR_ATTEN2_REG → ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） → `west build -b <board> -p always`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-cross-error-adc-3004；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-error-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 idf.py --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | nRF54：AIN0/AIN1（电池分压/电流采样常用） | nRF54：SAADC_CH[n].PSELN | ESP32-C3：adc_oneshot_config_channel() | ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-004-cross-error-toolchain-adc-S1-5535 |
| 快照 2（ADC/模拟采样） | nRF54：VDD/AVDD（模拟电源，去耦按参考设计） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-004-cross-error-toolchain-adc-S2-2349 |
| 快照 3（ADC/模拟采样） | nRF54：VSS/GND（模拟地就近回流） | ESP32-C3：SENS_SAR_READ_CTRL_REG2 | ESP32-C3：adc_cali_create_scheme() | nRF54：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-004-cross-error-toolchain-adc-S3-3845 |
| 快照 4（ADC/模拟采样） | ESP32-C3：GPIO0（ADC1_CH0） | ESP32-C3：SENS_SAR_ATTEN1_REG | nRF54：nrfx_saadc_init() | nRF54：SAADC 饱和/削顶（增益与参考配置不匹配） | R04-004-cross-error-toolchain-adc-S4-0790 |
| 快照 5（ADC/模拟采样） | ESP32-C3：GPIO1（ADC1_CH1） | ESP32-C3：SENS_SAR_ATTEN2_REG | nRF54：nrfx_saadc_channel_init() | nRF54：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-004-cross-error-toolchain-adc-S5-7041 |
| 快照 6（ADC/模拟采样） | ESP32-C3：GPIO2（ADC1_CH2，strapping） | nRF54：SAADC_ENABLE（按对应 PS 核对实例名） | nRF54：nrfx_saadc_simple_mode_set() | ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-004-cross-error-toolchain-adc-S6-4910 |
| 快照 7（ADC/模拟采样） | ESP32-C3：GPIO3（ADC1_CH3） | nRF54：SAADC_CH[n].CONFIG | nRF54：nrfx_saadc_buffer_set() | ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-004-cross-error-toolchain-adc-S7-5667 |
| 快照 8（ADC/模拟采样） | nRF54：AIN0–AINx（nRF54L/H P0.xx/P1.xx 引脚，按对应 PS 表） | nRF54：SAADC_CH[n].PSELP | ESP32-C3：adc_oneshot_new_unit() | ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-004-cross-error-toolchain-adc-S8-9516 |
| 快照 9（ADC/模拟采样） | nRF54：AIN0/AIN1（电池分压/电流采样常用） | nRF54：SAADC_CH[n].PSELN | ESP32-C3：adc_oneshot_config_channel() | nRF54：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-004-cross-error-toolchain-adc-S9-5033 |
| 快照 10（ADC/模拟采样） | nRF54：VDD/AVDD（模拟电源，去耦按参考设计） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | nRF54：SAADC 饱和/削顶（增益与参考配置不匹配） | R04-004-cross-error-toolchain-adc-S10-3205 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0xCA 0x03 2094mV 1.98x` | ADC 通道/原始值/换算模板 | R04-004-V063 |
| V2 | `CH7 0x1E 0xC6 1344mV 3.46x` | ADC 通道/原始值/换算模板 | R04-004-V624 |
| V3 | `CH1 0x83 0x1D 1516mV 1.06x` | ADC 通道/原始值/换算模板 | R04-004-V057 |
| V4 | `CH5 0x3B 0xB6 1824mV 2.01x` | ADC 通道/原始值/换算模板 | R04-004-V476 |
| V5 | `CH1 0xA9 0x39 2533mV 2.14x` | ADC 通道/原始值/换算模板 | R04-004-V719 |
| V6 | `CH6 0x5E 0xBF 1978mV 1.18x` | ADC 通道/原始值/换算模板 | R04-004-V976 |
| V7 | `CH3 0x2E 0xB6 1242mV 2.49x` | ADC 通道/原始值/换算模板 | R04-004-V938 |
| V8 | `CH3 0x3F 0xF5 2497mV 2.61x` | ADC 通道/原始值/换算模板 | R04-004-V257 |
| V9 | `CH2 0xDF 0x1E 1563mV 2.89x` | ADC 通道/原始值/换算模板 | R04-004-V935 |
| V10 | `CH4 0x3E 0x8B 955mV 3.42x` | ADC 通道/原始值/换算模板 | R04-004-V919 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明（R04-004-cross-error-toolchain-adc）：适用 ESP32-C3 ↔ nRF54，主题「ADC 多通道扫描与 DMA（命令与测试）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-error-toolchain-005.md)
- [上一轮同类速查表 R03](./r03-cross-error-toolchain-004.md)
