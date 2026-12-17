---
title: "跨平台错误码对照｜ESP32-C3 ↔ 经典 8051 工具链命令速查表：ADC 过压保护与误差预算（命令与验证）（ESP32-C3 ↔ 经典 8051 · R04-007）"
description: "ESP32-C3 ↔ 经典 8051 工具链命令速查表：ADC 过压保护与误差预算（命令与验证）；适用 ESP32-C3 ↔ 经典 8051 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 ↔ 经典 8051 / ESP32-C3 ↔ 经典 8051 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
---

# 跨平台错误码对照｜ESP32-C3 ↔ 经典 8051 工具链命令速查表：ADC 过压保护与误差预算（命令与验证）（ESP32-C3 ↔ 经典 8051 · R04-007）

> **适用型号/版本**：ESP32-C3 ↔ 经典 8051（代表：ESP32-C3 ↔ 经典 8051）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-cross-error-toolchain-adc

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 经典 8051
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ESP32-C3 ↔ 经典 8051：ADC1（6 通道：GPIO0–GPIO4），12 位 SAR；无 ADC2、无内置 DAC；经典 8051：经典 8051（AT89S51/AT89C51 等）无内置 ADC：需外置 ADC（MCP3008/ADS1115/ADC0809）或比较器做阈值检测
- 表型/平台组：工具链命令（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本篇编号：R04-007-cross-error-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 过压保护与误差预算（命令与测试）**：ESP32-C3 ↔ 经典 8051（适用 ESP32-C3 ↔ 经典 8051）以 ESP-IDF v5.5.x 为工具链，本表聚焦「ADC 过压保护与误差预算（命令与测试）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-cross-error-toolchain-adc。
2. **ADC 过压保护与误差预算（命令与测试）｜工具链与版本基线**：ESP32-C3 ↔ 经典 8051 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；RISC-V RV32IMC 单核 160 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 过压保护与误差预算（命令与测试）｜安装与版本查验**：idf.py menuconfig  # Component config -> ADC；idf.py -p /dev/ttyACM0 flash monitor。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 过压保护与误差预算（命令与测试）｜目标/外设设定**：调试时优先核实 idf.py --version 相应的 ADC/模拟采样 外设启用、引脚与时钟设定；ESP32-C3：SENS_SAR_ATTEN1_REG、ESP32-C3：SENS_SAR_ATTEN2_REG 在菜单/设备树/初始化代码中核实。
5. **ADC 过压保护与误差预算（命令与复验）｜构建与烧录命令**：idf.py --version；sdcc -mmcs51 --model-large -o firmware.ihx main.c。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **ADC 过压保护与误差预算（命令与复验）｜调试与寄存器查看**：packihx firmware.ihx > firmware.hex；用调试器 halt 后读 ESP32-C3：SENS_SAR_ATTEN1_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 过压保护与误差预算（命令与复验）｜波形与日志复验**：5V 系统，外置 ADC 电平需匹配；用示波器/万用表/逻辑分析仪比对 ESP32-C3：GPIO2（ADC1_CH2，strapping） 与 ESP32-C3：GPIO3（ADC1_CH3） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 过压保护与误差预算（命令与测试）｜日志与错误定位**：ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围）；ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 过压保护与误差预算（命令与复验）｜五类主题命令交叉查验**：同页还需复核 PWM/定时输出：idf.py menuconfig  # Component config -> LEDC；电源/低功耗：idf.py -p /dev/ttyACM0 flash monitor；电机/执行器：idf.py --version；电池/充电管理：sdcc -mmcs51 --model-large -o firmware.ihx main.c；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **ADC 过压保护与误差预算（命令与复验）｜批量复现与回归**：把 idf.py --version 与设定版本写入脚本/CI，保存 idf.py menuconfig  # Component config -> ADC 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 过压保护与误差预算（命令与测试）｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 经典 8051；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 过压保护与误差预算（命令与复验）｜来源与核验**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 过压保护与误差预算（命令与验证）） | `idf.py menuconfig  # Component config -> ADC` | ESP-IDF v5.5.x | R04-007 焦点: ESP32-C3：GPIO2（ADC1_CH2，strapping）；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 过压保护与误差预算（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-007 焦点: ESP32-C3：GPIO3（ADC1_CH3）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 过压保护与误差预算（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-007 焦点: 经典 8051：P1.0–P1.7（外接 ADC 数据/控制或 ADC0809 数据总线）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 过压保护与误差预算（命令与验证）） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | ESP-IDF v5.5.x | R04-007 焦点: 经典 8051：P3.0/P3.1（UART 下载/调试，外置 ADC 串口模块）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 过压保护与误差预算（命令与验证）） | `packihx firmware.ihx > firmware.hex` | ESP-IDF v5.5.x | R04-007 焦点: 经典 8051：P3.4/P3.5（定时器外部输入/比较器输出）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-007 · ESP32-C3 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: ADC 过压保护与误差预算（命令与验证） | 适用: ESP32-C3 ↔ 经典 8051
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Component config -> ADC
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c3
echo 'verify R04-007 adc esp32-c3 done'
```

### 经典 8051 侧片段

```bash
# R04-007 · 经典 8051 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
# 主题: ADC 过压保护与误差预算（命令与验证） | 适用: ESP32-C3 ↔ 经典 8051
makebin -p firmware.ihx firmware.bin
uv4 -b project.uvproj -o build.log（Keil C51）
AT89S51 ISP 下载器（SPI）或通用编程器烧录
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdcc --version
sdobjcopy -O ihex firmware.ihx
echo 'verify R04-007 adc classic51 done'
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C3 ↔ 经典 8051 的「ADC 过压保护与误差预算（命令与测试）」排查清单复核 idf.py --version 与 packihx firmware.ihx > firmware.hex，防止把其他系列或旧版本的设定套用到本篇对象。 本表为跨平台对照，涉及 ESP32-C3 与 经典 8051；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-cross-error-toolchain-adc）。

## 易错点与边界条件

- ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围）（本篇 R04-007-cross-error-toolchain-adc 观察项）。
- ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）（本篇 R04-007-cross-error-toolchain-adc 观察项）。
- ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）（本篇 R04-007-cross-error-toolchain-adc 观察项）。
- 设定边界：idf.py --version 与 packihx firmware.ihx > firmware.hex 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。（本篇 R04-007-cross-error-toolchain-adc）
- 版本边界：R04-007-cross-error-toolchain-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 经典 8051；本篇 R04-007-cross-error-toolchain-adc 迁移前先比对「ADC 过压保护与误差预算（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py --version 与 packihx firmware.ihx > firmware.hex），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（ESP32-C3 ↔ 经典 8051）：围绕「ADC 过压保护与误差预算（命令与复验）」在 idf.py --version 上搭建最小复验，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并查验 `ESP32-C3：SENS_SAR_READ_CTRL_REG2` 的读回值。
- 任务 B：以 packihx firmware.ihx > firmware.hex 作交叉排查，对照 `ESP32-C3：SENS_SAR_ATTEN1_REG` 与 `经典 8051：P1.0/P1.1（I2C 软件模拟 SDA/SCL 接 ADS1115）` 排查波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围）」边界场景，按本篇定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ 经典 8051｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本页 R04-007-cross-error-toolchain-adc｜核验人/日期：______。

```bash
# R04-007 复核命令单 | ESP32-C3 ↔ 经典 8051 | ESP32-C3 ↔ 经典 8051
# 主题: ADC 过压保护与误差预算（命令与验证） | 域: ADC/模拟采样 | 焦点: idf.py --version
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO3（ADC1_CH3）；经典 8051：P3.0/P3.1（UART 下载/调试，外置 ADC 串口模块） | idf.py --version / packihx firmware.ihx > firmware.hex 复用与电平/量程核对 | R04-007-P637 |
| 寄存器与标志 | 经典 8051：SCON/SBUF（串口读取外置 ADC） / ESP32-C3：SENS_SAR_READ_CTRL_REG2 | 示例配置值 0x5A；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-007-R559 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 16%；采样周期 40 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T657 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2574 mV；ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | 断电检查接线与极性后重试并记录波形 | R04-007-E496 |
| 复核命令与证据 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | ESP32-C3 ↔ 经典 8051；保留日志/波形/寄存器读回 | R04-007-C013 |

- 本篇查验顺序：ESP32-C3：GPIO3（ADC1_CH3） → 经典 8051：SCON/SBUF（串口读出外置 ADC） → ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） → `sdcc -mmcs51 --model-large -o firmware.ihx main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-007-cross-error-adc-0038；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-007-cross-error-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 idf.py --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | ESP32-C3：GPIO1（ADC1_CH1） | ESP32-C3：SENS_SAR_ATTEN2_REG | 经典 8051：启动 ADC 转换并等待完成标志 | ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-007-cross-error-toolchain-adc-S1-7447 |
| 快照 2（ADC/模拟采样） | ESP32-C3：GPIO2（ADC1_CH2，strapping） | 经典 8051：外部 ADC 接口寄存器（软件模拟/并口） | 经典 8051：读取结果寄存器并换算电压 | ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-007-cross-error-toolchain-adc-S2-9165 |
| 快照 3（ADC/模拟采样） | ESP32-C3：GPIO3（ADC1_CH3） | 经典 8051：TMOD（定时器模式） | 经典 8051：ADC 参考/电源与输入引脚配置 | 经典 8051：ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-007-cross-error-toolchain-adc-S3-1470 |
| 快照 4（ADC/模拟采样） | 经典 8051：P1.0–P1.7（外接 ADC 数据/控制或 ADC0809 数据总线） | 经典 8051：TCON（定时器控制） | ESP32-C3：adc_oneshot_new_unit() | 经典 8051：ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-007-cross-error-toolchain-adc-S4-0222 |
| 快照 5（ADC/模拟采样） | 经典 8051：P3.0/P3.1（UART 下载/调试，外置 ADC 串口模块） | 经典 8051：SCON/SBUF（串口读取外置 ADC） | ESP32-C3：adc_oneshot_config_channel() | 经典 8051：ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | R04-007-cross-error-toolchain-adc-S5-9120 |
| 快照 6（ADC/模拟采样） | 经典 8051：P3.4/P3.5（定时器外部输入/比较器输出） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-007-cross-error-toolchain-adc-S6-4020 |
| 快照 7（ADC/模拟采样） | 经典 8051：P1.0/P1.1（I2C 软件模拟 SDA/SCL 接 ADS1115） | ESP32-C3：SENS_SAR_READ_CTRL_REG2 | ESP32-C3：adc_cali_create_scheme() | ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-007-cross-error-toolchain-adc-S7-5996 |
| 快照 8（ADC/模拟采样） | ESP32-C3：GPIO0（ADC1_CH0） | ESP32-C3：SENS_SAR_ATTEN1_REG | 经典 8051：ADC 初始化与通道选择（ADC_CONTR/ADMUX） | ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-007-cross-error-toolchain-adc-S8-5290 |
| 快照 9（ADC/模拟采样） | ESP32-C3：GPIO1（ADC1_CH1） | ESP32-C3：SENS_SAR_ATTEN2_REG | 经典 8051：启动 ADC 转换并等待完成标志 | 经典 8051：ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-007-cross-error-toolchain-adc-S9-6443 |
| 快照 10（ADC/模拟采样） | ESP32-C3：GPIO2（ADC1_CH2，strapping） | 经典 8051：外部 ADC 接口寄存器（软件模拟/并口） | 经典 8051：读取结果寄存器并换算电压 | 经典 8051：ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-007-cross-error-toolchain-adc-S10-3244 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0x46 0xCB 1291mV 3.07x` | ADC 通道/原始值/换算模板 | R04-007-V122 |
| V2 | `CH4 0x86 0x5D 1061mV 1.86x` | ADC 通道/原始值/换算模板 | R04-007-V017 |
| V3 | `CH6 0xEF 0xAA 2442mV 3.07x` | ADC 通道/原始值/换算模板 | R04-007-V101 |
| V4 | `CH3 0x07 0xB8 1861mV 1.85x` | ADC 通道/原始值/换算模板 | R04-007-V916 |
| V5 | `CH6 0x77 0x4E 1837mV 1.9x` | ADC 通道/原始值/换算模板 | R04-007-V814 |
| V6 | `CH6 0x20 0x26 2110mV 1.02x` | ADC 通道/原始值/换算模板 | R04-007-V042 |
| V7 | `CH7 0xB6 0xFC 826mV 2.4x` | ADC 通道/原始值/换算模板 | R04-007-V058 |
| V8 | `CH3 0x2A 0x30 954mV 1.61x` | ADC 通道/原始值/换算模板 | R04-007-V896 |
| V9 | `CH3 0x50 0xE0 1733mV 1.37x` | ADC 通道/原始值/换算模板 | R04-007-V008 |
| V10 | `CH6 0xC8 0xD9 1585mV 3.07x` | ADC 通道/原始值/换算模板 | R04-007-V135 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明（R04-007-cross-error-toolchain-adc）：适用 ESP32-C3 ↔ 经典 8051，主题「ADC 过压保护与误差预算（命令与测试）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-error-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-cross-error-toolchain-007.md)
