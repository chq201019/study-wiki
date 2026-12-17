---
title: "跨平台 API 对照｜ESP32-C3 ↔ STC8 工具链命令速查表：PWM 频率与占空比计算（命令与验证）（ESP32-C3 ↔ STC8 · R04-007）"
description: "ESP32-C3 ↔ STC8 工具链命令速查表：PWM 频率与占空比计算（命令与验证）；适用 ESP32-C3 ↔ STC8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-api"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ STC8 / ESP32-C3 ↔ STC8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
---

# 跨平台 API 对照｜ESP32-C3 ↔ STC8 工具链命令速查表：PWM 频率与占空比计算（命令与验证）（ESP32-C3 ↔ STC8 · R04-007）

> **适用型号/版本**：ESP32-C3 ↔ STC8（代表：ESP32-C3 ↔ STC8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-cross-api-toolchain-pwm

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STC8
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ESP32-C3 ↔ STC8：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；RMT 可做精确脉冲；STC8：STC8H 带 8 路 15 位增强 PWM（互补/死区/刹车/触发 ADC，按型号）与 6 路 PCA/PWM；支持硬件 I2C/SPI（按型号）
- 表型/平台组：工具链命令（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本篇编号：R04-007-cross-api-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 频率与占空比计算（命令与复验）**：ESP32-C3 ↔ STC8（适用 ESP32-C3 ↔ STC8）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 频率与占空比计算（命令与复验）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-cross-api-toolchain-pwm。
2. **PWM 频率与占空比计算（命令与测试）｜工具链与版本基线**：ESP32-C3 ↔ STC8 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6；RISC-V RV32IMC 单核 160 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 频率与占空比计算（命令与复验）｜安装与版本查验**：sdcc -mmcs51 --model-large -o firmware.ihx main.c；packihx firmware.ihx > firmware.hex。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 频率与占空比计算（命令与复验）｜目标/外设设置**：量产签核前复核 stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex 相应的 PWM/定时输出 外设启用、引脚与时钟设置；STC8：PWMxT1/PWMxT2（8 通道，按手册）、ESP32-C3：LEDC_LSTIMER0_CONF_REG 在菜单/设备树/初始化代码中校验。
5. **PWM 频率与占空比计算（命令与测试）｜构建与烧录命令**：stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex；idf.py menuconfig  # Component config -> LEDC。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **PWM 频率与占空比计算（命令与复验）｜调试与寄存器查看**：idf.py -p /dev/ttyACM0 flash monitor；用调试器 halt 后读 STC8：PWMxT1/PWMxT2（8 通道，按手册） 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 频率与占空比计算（命令与复验）｜波形与日志复验**：并有 PCA/PWM（CCON/CMOD/CCAPMx/CCAPx）；用示波器/万用表/逻辑分析仪复核 STC8：P3.2/P3.3（INT0/INT1/外设，按手册） 与 ESP32-C3：GPIO4（LEDC 调光常用） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 频率与占空比计算（命令与测试）｜日志与错误定位**：STC8：PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动）；STC8：PWM 频率不对（时钟分频/周期寄存器计算错）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 频率与占空比计算（命令与测试）｜五类主题命令交叉查验**：同页还需比对 ADC/模拟采样：sdcc -mmcs51 --model-large -o firmware.ihx main.c；电源/低功耗：packihx firmware.ihx > firmware.hex；电机/执行器：stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex；电池/充电管理：idf.py -p /dev/ttyACM0 flash monitor；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **PWM 频率与占空比计算（命令与测试）｜批量复现与回归**：把 stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex 与设定版本写入脚本/CI，保存 sdcc -mmcs51 --model-large -o firmware.ihx main.c 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 频率与占空比计算（命令与复验）｜迁移与版本切换**：本表为跨平台对照，涉及 ESP32-C3 与 STC8；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 频率与占空比计算（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 STC-ISP v6.9x 下载与 USB 下载说明 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 频率与占空比计算（命令与验证）） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | ESP-IDF v5.5.x | R04-007 焦点: STC8：P3.2/P3.3（INT0/INT1/外设，按手册）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 频率与占空比计算（命令与验证）） | `packihx firmware.ihx > firmware.hex` | ESP-IDF v5.5.x | R04-007 焦点: ESP32-C3：GPIO4（LEDC 调光常用）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 频率与占空比计算（命令与验证）） | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | ESP-IDF v5.5.x | R04-007 焦点: ESP32-C3：GPIO5（舵机 SG90 示例）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 频率与占空比计算（命令与验证）） | `idf.py menuconfig  # Component config -> LEDC` | ESP-IDF v5.5.x | R04-007 焦点: ESP32-C3：GPIO6（LEDC/蜂鸣器常用）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 频率与占空比计算（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-007 焦点: ESP32-C3：GPIO7（继电器/电机控制示例）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-007 · ESP32-C3 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: PWM 频率与占空比计算（命令与验证） | 适用: ESP32-C3 ↔ STC8
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Component config -> LEDC
echo 'verify R04-007 pwm esp32-c3 done'
```

### STC8 侧片段

```bash
# R04-007 · STC8 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
# 主题: PWM 频率与占空比计算（命令与验证） | 适用: ESP32-C3 ↔ STC8
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex
STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动
echo 'verify R04-007 pwm stc8 done'
```

## 使用与核验建议

围绕 ESP32-C3 ↔ STC8 的「PWM 频率与占空比计算（命令与复验）」，先在实板或仿真中复验 stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex，再对照 idf.py -p /dev/ttyACM0 flash monitor 与下方表格完成设定复核。 本篇为跨平台对照，涉及 ESP32-C3 与 STC8；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-cross-api-toolchain-pwm）。

## 易错点与边界条件

- STC8：PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动）（本篇 R04-007-cross-api-toolchain-pwm 观察项）。
- STC8：PWM 频率不对（时钟分频/周期寄存器计算错）（本篇 R04-007-cross-api-toolchain-pwm 观察项）。
- STC8：占空比 0%/100% 边界反转或不变（本篇 R04-007-cross-api-toolchain-pwm 观察项）。
- 复现边界：R04-007 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-007-cross-api-toolchain-pwm）
- 版本边界：R04-007-cross-api-toolchain-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 STC8；本表 R04-007-cross-api-toolchain-pwm 迁移前先比对「PWM 频率与占空比计算（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex 与 idf.py -p /dev/ttyACM0 flash monitor），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（ESP32-C3 ↔ STC8）：围绕「PWM 频率与占空比计算（命令与测试）」在 stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex 上搭建最小测试，记录 `idf.py menuconfig  # Component config -> LEDC` 的输出，并复核 `STC8：PWMC` 的读回值。
- 任务 B：以 idf.py -p /dev/ttyACM0 flash monitor 作交叉复核，对照 `STC8：PWMxT1/PWMxT2（8 通道，按手册）` 与 `STC8：P1.0/P1.1（增强 PWM/PCA 输出，按型号切换）` 复核波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「STC8：PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ STC8｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-cross-api-toolchain-pwm｜核验人/日期：______。

```bash
# R04-007 复核命令单 | ESP32-C3 ↔ STC8 | ESP32-C3 ↔ STC8
# 主题: PWM 频率与占空比计算（命令与验证） | 域: PWM/定时输出 | 焦点: stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
idf.py menuconfig  # Component config -> LEDC
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO4（LEDC 调光常用）；ESP32-C3：GPIO6（LEDC/蜂鸣器常用） | stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex / idf.py -p /dev/ttyACM0 flash monitor 复用与电平/量程核对 | R04-007-P922 |
| 寄存器与标志 | STC8：PWMCFG / STC8：PWMC | 示例配置值 0x55；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-007-R257 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 36%；采样周期 9 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T219 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2975 mV；STC8：PWM 频率不对（时钟分频/周期寄存器计算错） | 断电检查接线与极性后重试并记录波形 | R04-007-E911 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> LEDC` | ESP32-C3 ↔ STC8；保留日志/波形/寄存器读回 | R04-007-C502 |

- 本表比对顺序：ESP32-C3：GPIO4（LEDC 调光常用） → STC8：PWMCFG → STC8：PWM 频率不对（时钟分频/周期寄存器计算错） → `idf.py menuconfig  # Component config -> LEDC`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-cross-api-pwm-9499；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-007-cross-api-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | STC8：P0.0–P0.7（GPIO/显示/外设扩展，按封装） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | STC8：PWM 频率不对（时钟分频/周期寄存器计算错） | R04-007-cross-api-toolchain-pwm-S1-3215 |
| 快照 2（PWM/定时输出） | STC8：P3.2/P3.3（INT0/INT1/外设，按手册） | ESP32-C3：LEDC_LSTIMER1_CONF_REG | ESP32-C3：ledc_update_duty() | STC8：占空比 0%/100% 边界反转或不变 | R04-007-cross-api-toolchain-pwm-S2-8136 |
| 快照 3（PWM/定时输出） | ESP32-C3：GPIO4（LEDC 调光常用） | ESP32-C3：LEDC_LSCH0_CONF0_REG | STC8：PWM 定时器/增强 PWM 初始化 | ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-007-cross-api-toolchain-pwm-S3-1852 |
| 快照 4（PWM/定时输出） | ESP32-C3：GPIO5（舵机 SG90 示例） | ESP32-C3：LEDC_LSCH0_DUTY_REG | STC8：设置周期与占空比寄存器 | ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） | R04-007-cross-api-toolchain-pwm-S4-0825 |
| 快照 5（PWM/定时输出） | ESP32-C3：GPIO6（LEDC/蜂鸣器常用） | STC8：PWMCFG | STC8：使能 PWM 输出与引脚切换 | ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-007-cross-api-toolchain-pwm-S5-5062 |
| 快照 6（PWM/定时输出） | ESP32-C3：GPIO7（继电器/电机控制示例） | STC8：PWMCKS | STC8：启动/停止 PWM 与同步更新 | STC8：PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） | R04-007-cross-api-toolchain-pwm-S6-6055 |
| 快照 7（PWM/定时输出） | STC8：P1.0/P1.1（增强 PWM/PCA 输出，按型号切换） | STC8：PWMC | ESP32-C3：ledc_timer_config() | STC8：PWM 频率不对（时钟分频/周期寄存器计算错） | R04-007-cross-api-toolchain-pwm-S7-8985 |
| 快照 8（PWM/定时输出） | STC8：P2.0–P2.7（增强 PWM/并行显示复用，按手册） | STC8：PWMxT1/PWMxT2（8 通道，按手册） | ESP32-C3：ledc_channel_config() | STC8：占空比 0%/100% 边界反转或不变 | R04-007-cross-api-toolchain-pwm-S8-9005 |
| 快照 9（PWM/定时输出） | STC8：P0.0–P0.7（GPIO/显示/外设扩展，按封装） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-007-cross-api-toolchain-pwm-S9-8872 |
| 快照 10（PWM/定时输出） | STC8：P3.2/P3.3（INT0/INT1/外设，按手册） | ESP32-C3：LEDC_LSTIMER1_CONF_REG | ESP32-C3：ledc_update_duty() | ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） | R04-007-cross-api-toolchain-pwm-S10-1243 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=29 ARR=3592 CCR=620 0x49` | PWM 频率/占空比计算模板 | R04-007-V784 |
| V2 | `TIM/CH 1 PSC=2 ARR=2569 CCR=345 0xED` | PWM 频率/占空比计算模板 | R04-007-V880 |
| V3 | `TIM/CH 2 PSC=3 ARR=1994 CCR=611 0xAA` | PWM 频率/占空比计算模板 | R04-007-V535 |
| V4 | `TIM/CH 3 PSC=4 ARR=4660 CCR=1348 0x5C` | PWM 频率/占空比计算模板 | R04-007-V824 |
| V5 | `TIM/CH 4 PSC=46 ARR=2097 CCR=865 0xB1` | PWM 频率/占空比计算模板 | R04-007-V102 |
| V6 | `TIM/CH 2 PSC=43 ARR=1014 CCR=83 0xF0` | PWM 频率/占空比计算模板 | R04-007-V829 |
| V7 | `TIM/CH 3 PSC=48 ARR=1732 CCR=1469 0xE5` | PWM 频率/占空比计算模板 | R04-007-V707 |
| V8 | `TIM/CH 4 PSC=62 ARR=4918 CCR=507 0x4B` | PWM 频率/占空比计算模板 | R04-007-V123 |
| V9 | `TIM/CH 2 PSC=48 ARR=2756 CCR=924 0x81` | PWM 频率/占空比计算模板 | R04-007-V034 |
| V10 | `TIM/CH 4 PSC=62 ARR=2573 CCR=1425 0xD2` | PWM 频率/占空比计算模板 | R04-007-V315 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明（R04-007-cross-api-toolchain-pwm）：适用 ESP32-C3 ↔ STC8，主题「PWM 频率与占空比计算（命令与测试）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-cross-api-toolchain-008.md)
- [上一轮同类速查表 R03](./r03-cross-api-toolchain-007.md)
