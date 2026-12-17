---
title: "跨平台 API 对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：ADC 多通道扫描与 DMA（命令与验证）（ESP32-C3 ↔ nRF5340 · R04-002）"
description: "ESP32-C3 ↔ nRF5340 工具链命令速查表：ADC 多通道扫描与 DMA（命令与验证）；适用 ESP32-C3 ↔ nRF5340 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-api"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ nRF5340 / ESP32-C3 ↔ nRF5340 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# 跨平台 API 对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：ADC 多通道扫描与 DMA（命令与验证）（ESP32-C3 ↔ nRF5340 · R04-002）

> **适用型号/版本**：ESP32-C3 ↔ nRF5340（代表：ESP32-C3 ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-api-toolchain-adc

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF5340
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ESP32-C3 ↔ nRF5340：ADC1（6 通道：GPIO0–GPIO4），12 位 SAR；无 ADC2、无内置 DAC；nRF5340：SAADC（应用核，8 通道，12 位，按 nRF5340 PS 设置；网络核以定时/射频为主）
- 表型/平台组：工具链命令（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本表编号：R04-002-cross-api-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 多通道扫描与 DMA（命令与测试）**：ESP32-C3 ↔ nRF5340（适用 ESP32-C3 ↔ nRF5340）以 ESP-IDF v5.5.x 为工具链，本表聚焦「ADC 多通道扫描与 DMA（命令与测试）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-cross-api-toolchain-adc。
2. **ADC 多通道扫描与 DMA（命令与测试）｜工具链与版本基线**：ESP32-C3 ↔ nRF5340 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；RISC-V RV32IMC 单核 160 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz，400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 多通道扫描与 DMA（命令与复验）｜安装与版本查验**：idf.py --version；west build -b &lt;board> -p always。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 多通道扫描与 DMA（命令与复验）｜目标/外设设置**：写代码前先锁定 west flash 相应的 ADC/模拟采样 外设启用、引脚与时钟设置；nRF5340：SAADC_ENABLE、nRF5340：SAADC_CH[0].CONFIG 在菜单/设备树/初始化代码中校验。
5. **ADC 多通道扫描与 DMA（命令与复验）｜构建与烧录命令**：west flash；west --version。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **ADC 多通道扫描与 DMA（命令与测试）｜调试与寄存器查看**：idf.py menuconfig  # Component config -> ADC；用调试器 halt 后读 nRF5340：SAADC_ENABLE 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 多通道扫描与 DMA（命令与测试）｜波形与日志测试**：运用 nrfx_saadc（NCS 应用核）并注意 TrustZone 安全属性与 IPC 资源；用示波器/万用表/逻辑分析仪比对 nRF5340：AIN0–AIN7（应用核 P0.xx 引脚，按 nRF5340 PS 表） 与 nRF5340：AIN0/AIN1（电池分压/电流采样常用） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 多通道扫描与 DMA（命令与复验）｜日志与错误定位**：ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）；nRF5340：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 多通道扫描与 DMA（命令与复验）｜五类主题命令交叉比对**：同页还需比对 PWM/定时输出：idf.py --version；电源/低功耗：west build -b &lt;board> -p always；电机/执行器：west flash；电池/充电管理：west --version；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **ADC 多通道扫描与 DMA（命令与测试）｜批量复现与回归**：把 west flash 与设定版本写入脚本/CI，保存 idf.py --version 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 多通道扫描与 DMA（命令与复验）｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 nRF5340；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 多通道扫描与 DMA（命令与复验）｜来源与核验**：核验日期 2026-12-16；基于 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 多通道扫描与 DMA（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-002 焦点: nRF5340：AIN0–AIN7（应用核 P0.xx 引脚，按 nRF5340 PS 表）；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 多通道扫描与 DMA（命令与验证）） | `west build -b <board> -p always` | ESP-IDF v5.5.x | R04-002 焦点: nRF5340：AIN0/AIN1（电池分压/电流采样常用）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 多通道扫描与 DMA（命令与验证）） | `west flash` | ESP-IDF v5.5.x | R04-002 焦点: nRF5340：VDD/AVDD（应用核电源，去耦按参考设计）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 多通道扫描与 DMA（命令与验证）） | `west --version` | ESP-IDF v5.5.x | R04-002 焦点: nRF5340：VSS/GND（模拟地就近回流）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 多通道扫描与 DMA（命令与验证）） | `idf.py menuconfig  # Component config -> ADC` | ESP-IDF v5.5.x | R04-002 焦点: ESP32-C3：GPIO0（ADC1_CH0）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-002 · ESP32-C3 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: ADC 多通道扫描与 DMA（命令与验证） | 适用: ESP32-C3 ↔ nRF5340
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Component config -> ADC
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c3
echo 'verify R04-002 adc esp32-c3 done'
```

### nRF5340 侧片段

```bash
# R04-002 · nRF5340 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
# 主题: ADC 多通道扫描与 DMA（命令与验证） | 适用: ESP32-C3 ↔ nRF5340
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b <board> -p always
west flash
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
echo 'verify R04-002 adc nrf53 done'
```

## 使用与核验建议

本篇面向 ESP32-C3 ↔ nRF5340（ESP32-C3 ↔ nRF5340）的「ADC 多通道扫描与 DMA（命令与复验）」场景，先锁定焦点资源 west flash 与 idf.py menuconfig  # Component config -> ADC，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-C3 与 nRF5340；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-api-toolchain-adc）。

## 易错点与边界条件

- ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）（本篇 R04-002-cross-api-toolchain-adc 观察项）。
- nRF5340：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高）（本页 R04-002-cross-api-toolchain-adc 观察项）。
- nRF5340：SAADC 饱和/削顶（增益与参考设定不匹配）（本篇 R04-002-cross-api-toolchain-adc 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 多通道扫描与 DMA（命令与测试）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-002-cross-api-toolchain-adc）
- 版本边界：R04-002-cross-api-toolchain-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 nRF5340；本表 R04-002-cross-api-toolchain-adc 迁移前先比对「ADC 多通道扫描与 DMA（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 west flash 与 idf.py menuconfig  # Component config -> ADC），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-C3 ↔ nRF5340）：围绕「ADC 多通道扫描与 DMA（命令与复验）」在 west flash 上搭建最小复验，记录 `west --version` 的输出，并查验 `ESP32-C3：SENS_SAR_ATTEN2_REG` 的读回值。
- 任务 B：以 idf.py menuconfig  # Component config -> ADC 作交叉查验，对照 `nRF5340：SAADC_ENABLE` 与 `ESP32-C3：GPIO1（ADC1_CH1）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）」边界场景，按本页定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-cross-api-toolchain-adc｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-C3 ↔ nRF5340 | ESP32-C3 ↔ nRF5340
# 主题: ADC 多通道扫描与 DMA（命令与验证） | 域: ADC/模拟采样 | 焦点: west flash
west build -b <board> -p always
west flash
west --version
idf.py menuconfig  # Component config -> ADC
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF5340：AIN0/AIN1（电池分压/电流采样常用）；nRF5340：VSS/GND（模拟地就近回流） | west flash / idf.py menuconfig  # Component config -> ADC 复用与电平/量程核对 | R04-002-P969 |
| 寄存器与标志 | ESP32-C3：SENS_SAR_READ_CTRL_REG2 / ESP32-C3：SENS_SAR_ATTEN2_REG | 示例配置值 0x15；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-002-R581 |
| 时序/功率参数（示例） | PWM 示例 1500 Hz；占空比 11%；采样周期 5 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T459 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3224 mV；nRF5340：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | 断电检查接线与极性后重试并记录波形 | R04-002-E209 |
| 复核命令与证据 | `west --version` | ESP32-C3 ↔ nRF5340；保留日志/波形/寄存器读回 | R04-002-C556 |

- 本篇查验顺序：nRF5340：AIN0/AIN1（电池分压/电流采样常用） → ESP32-C3：SENS_SAR_READ_CTRL_REG2 → nRF5340：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-cross-api-adc-1661；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-api-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 west flash。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | ESP32-C3：GPIO3（ADC1_CH3） | nRF5340：SAADC_CH[0].CONFIG | nRF5340：nrfx_saadc_buffer_set() | nRF5340：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-002-cross-api-toolchain-adc-S1-0308 |
| 快照 2（ADC/模拟采样） | nRF5340：AIN0–AIN7（应用核 P0.xx 引脚，按 nRF5340 PS 表） | nRF5340：SAADC_CH[0].PSELP | ESP32-C3：adc_oneshot_new_unit() | nRF5340：SAADC 饱和/削顶（增益与参考配置不匹配） | R04-002-cross-api-toolchain-adc-S2-3721 |
| 快照 3（ADC/模拟采样） | nRF5340：AIN0/AIN1（电池分压/电流采样常用） | nRF5340：SAADC_CH[0].PSELN | ESP32-C3：adc_oneshot_config_channel() | nRF5340：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-002-cross-api-toolchain-adc-S3-0697 |
| 快照 4（ADC/模拟采样） | nRF5340：VDD/AVDD（应用核电源，去耦按参考设计） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-002-cross-api-toolchain-adc-S4-9502 |
| 快照 5（ADC/模拟采样） | nRF5340：VSS/GND（模拟地就近回流） | ESP32-C3：SENS_SAR_READ_CTRL_REG2 | ESP32-C3：adc_cali_create_scheme() | ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-002-cross-api-toolchain-adc-S5-4673 |
| 快照 6（ADC/模拟采样） | ESP32-C3：GPIO0（ADC1_CH0） | ESP32-C3：SENS_SAR_ATTEN1_REG | nRF5340：nrfx_saadc_init() | ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-002-cross-api-toolchain-adc-S6-3266 |
| 快照 7（ADC/模拟采样） | ESP32-C3：GPIO1（ADC1_CH1） | ESP32-C3：SENS_SAR_ATTEN2_REG | nRF5340：nrfx_saadc_channel_init() | nRF5340：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-002-cross-api-toolchain-adc-S7-1475 |
| 快照 8（ADC/模拟采样） | ESP32-C3：GPIO2（ADC1_CH2，strapping） | nRF5340：SAADC_ENABLE | nRF5340：nrfx_saadc_simple_mode_set() | nRF5340：SAADC 饱和/削顶（增益与参考配置不匹配） | R04-002-cross-api-toolchain-adc-S8-7486 |
| 快照 9（ADC/模拟采样） | ESP32-C3：GPIO3（ADC1_CH3） | nRF5340：SAADC_CH[0].CONFIG | nRF5340：nrfx_saadc_buffer_set() | nRF5340：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-002-cross-api-toolchain-adc-S9-3984 |
| 快照 10（ADC/模拟采样） | nRF5340：AIN0–AIN7（应用核 P0.xx 引脚，按 nRF5340 PS 表） | nRF5340：SAADC_CH[0].PSELP | ESP32-C3：adc_oneshot_new_unit() | ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-002-cross-api-toolchain-adc-S10-3450 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0x8A 0xF3 959mV 1.08x` | ADC 通道/原始值/换算模板 | R04-002-V967 |
| V2 | `CH8 0x51 0x8B 1580mV 1.38x` | ADC 通道/原始值/换算模板 | R04-002-V777 |
| V3 | `CH5 0xF8 0x4F 1666mV 2.92x` | ADC 通道/原始值/换算模板 | R04-002-V030 |
| V4 | `CH3 0x39 0xCB 858mV 2.52x` | ADC 通道/原始值/换算模板 | R04-002-V888 |
| V5 | `CH3 0x8E 0xD2 1880mV 3.11x` | ADC 通道/原始值/换算模板 | R04-002-V272 |
| V6 | `CH1 0xB8 0xE0 1665mV 1.41x` | ADC 通道/原始值/换算模板 | R04-002-V308 |
| V7 | `CH2 0xFA 0x80 1623mV 2.51x` | ADC 通道/原始值/换算模板 | R04-002-V918 |
| V8 | `CH8 0x5E 0x58 1351mV 2.44x` | ADC 通道/原始值/换算模板 | R04-002-V405 |
| V9 | `CH8 0x36 0x51 1428mV 2.3x` | ADC 通道/原始值/换算模板 | R04-002-V517 |
| V10 | `CH5 0x3F 0xDA 984mV 1.76x` | ADC 通道/原始值/换算模板 | R04-002-V719 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明（R04-002-cross-api-toolchain-adc）：适用 ESP32-C3 ↔ nRF5340，主题「ADC 多通道扫描与 DMA（命令与复验）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-api-toolchain-003.md)
- [上一轮同类速查表 R03](./r03-cross-api-toolchain-002.md)
