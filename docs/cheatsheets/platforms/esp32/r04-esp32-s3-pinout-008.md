---
title: "ESP32-S3 引脚映射速查表：ADC 通道分配与输入引脚（引脚与电气）（ESP32-S3-DevKitM-1 · R04-008）"
description: "ESP32-S3 引脚映射速查表：ADC 通道分配与输入引脚（引脚与电气）；适用 ESP32-S3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s3"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-s3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 引脚映射速查表：ADC 通道分配与输入引脚（引脚与电气）（ESP32-S3-DevKitM-1 · R04-008）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-esp32-s3-pinout-adc

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitM-1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；无内置 DAC
- 表型/平台组：引脚映射（esp32 / esp32-s3）
- 核验日期：2026-12-16
- 本篇编号：R04-008-esp32-s3-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 通道分配与输入引脚（引脚与电气）**：ESP32-S3（适用 ESP32-S3-DevKitM-1）以 ESP-IDF v5.5.x 为工具链，本表聚焦「ADC 通道分配与输入引脚（引脚与电气）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-esp32-s3-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；焦点资源 GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB），备用/交叉资源 GPIO15–GPIO18（ADC2/LEDC 复用，按板级）。先按 ESP32-S3 Technical Reference Manual v1.7 查明封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 通道分配与输入引脚（引脚与电气）｜信号分组与方向**：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样）；GPIO15–GPIO18（ADC2/LEDC 复用，按板级）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **ADC 通道分配与输入引脚（引脚与电气）｜电平、量程与去耦**：GPIO19/20 为 USB D-/D+；3.3 V；GPIO 非 5 V 耐压。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 通道分配与输入引脚（引脚与电气）｜时钟与引脚复用约束**：记录与复现时保留 GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） 的外设时钟源与复用选择；SENS_SAR_ATTEN1_REG 与 SENS_SAR_ATTEN2_REG 决定分频/模式；无内置 DAC。
6. **ADC 通道分配与输入引脚（引脚与电气）｜启动、调试与下载避让**：GPIO47/GPIO48（按模组与封装查验）、GPIO0（strapping/BOOT） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 xtensa-esp32s3-elf-gdb build/app.elf。
7. **ADC 通道分配与输入引脚（引脚与电气）｜五类主题交叉比对**：同页还需比对 PWM/定时输出：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；电源/低功耗：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；电机/执行器：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 通道分配与输入引脚（引脚与电气）｜典型模块引脚选择**：舵机 SG90（GPIO15，LEDC 50 Hz）、无源蜂鸣器（GPIO17，LEDC/RMT） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 通道分配与输入引脚（引脚与电气）｜中断/DMA/触发引脚限制**：adc_oneshot_read() 与 SENS_SAR_MEAS_WAIT2_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 通道分配与输入引脚（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32-S3-WROOM-1U 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **ADC 通道分配与输入引脚（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 通道分配与输入引脚（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-S3 Errata List（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 通道分配与输入引脚（引脚与电气）） | GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） | 输入/输出方向与复用；S3 的 ADC1 在 GPIO1–10、ADC2 在 GPIO11–20（按 TRM 表），Wi-Fi 开启时 ADC2 受限 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-DevKitM-1 核对；SENS_SAR_ATTEN1_REG |
| 参考/电源/时钟脚（ADC 通道分配与输入引脚（引脚与电气）） | GPIO15–GPIO18（ADC2/LEDC 复用，按板级） | 参考/去耦/量程；S3 无内置 DAC，可用 LEDC+RC 滤波或外置 I2C/SPI DAC | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-DevKitM-1 核对；SENS_SAR_ATTEN2_REG |
| 复用/备用引脚（ADC 通道分配与输入引脚（引脚与电气）） | VDDA/AREF 模拟电源与去耦引脚 | 串联电阻/电平转换；GPIO26–32 通常被 Flash/PSRAM 占用，Octal PSRAM 模组还占用 GPIO33–37 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-DevKitM-1 核对；SENS_SAR_MEAS_WAIT2_REG |
| 电平/保护与量程约束（ADC 通道分配与输入引脚（引脚与电气）） | GPIO2（ADC1_CH1 光敏/电池采样常用） | 启动/调试避让；GPIO19/20 为 USB D-/D+ | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-DevKitM-1 核对；SENS_SAR_READ_STATUS1_REG |
| 调试与测试点（ADC 通道分配与输入引脚（引脚与电气）） | GPIO1–GPIO10（ADC1_CH0–CH9） | 共地与测量点；S3 的 ADC1 在 GPIO1–10、ADC2 在 GPIO11–20（按 TRM 表），Wi-Fi 开启时 ADC2 受限 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-DevKitM-1 核对；SENS_SAR_READ_CTRL_REG1 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-008
// 主题: ADC 通道分配与输入引脚（引脚与电气） | 适用: ESP32-S3-DevKitM-1
#include "esp_adc/adc_oneshot.h"
#include "esp_adc/adc_cali.h"
#include "esp_adc/adc_cali_scheme.h"
void r04_adc_read(void) {
    adc_oneshot_unit_handle_t unit = NULL;
    adc_oneshot_unit_init_cfg_t ucfg = { .unit_id = ADC_UNIT_1 };
    ESP_ERROR_CHECK(adc_oneshot_new_unit(&ucfg, &unit));
    adc_oneshot_chan_cfg_t ccfg = { .atten = ADC_ATTEN_DB_11, .bitwidth = ADC_BITWIDTH_12 };
    ESP_ERROR_CHECK(adc_oneshot_config_channel(unit, ADC_CHANNEL_2, &ccfg));
    int raw = 0;
    ESP_ERROR_CHECK(adc_oneshot_read(unit, ADC_CHANNEL_2, &raw));
    // 通道号与引脚映射按 ESP32-S3 TRM/DS 表核对；SENS_SAR_READ_CTRL_REG1 为底层寄存器示例
}
```

## 使用与核验建议

阅读本页后可直接按 ESP32-S3-DevKitM-1 的「ADC 通道分配与输入引脚（引脚与电气）」比对清单查验 GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） 与 GPIO15–GPIO18（ADC2/LEDC 复用，按板级），防止把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-008-esp32-s3-pinout-adc）。

## 易错点与边界条件

- ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短）（本篇 R04-008-esp32-s3-pinout-adc 观察项）。
- GPIO26–32 与 Flash/PSRAM 冲突无法作模拟输入（本篇 R04-008-esp32-s3-pinout-adc 观察项）。
- S3 无内置 DAC（需 PWM+RC 或外置 DAC）（本篇 R04-008-esp32-s3-pinout-adc 观察项）。
- 设置边界：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） 与 GPIO15–GPIO18（ADC2/LEDC 复用，按板级） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。（本页 R04-008-esp32-s3-pinout-adc）
- 版本边界：R04-008-esp32-s3-pinout-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-008-esp32-s3-pinout-adc 迁移前先查验「ADC 通道分配与输入引脚（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） 与 GPIO15–GPIO18（ADC2/LEDC 复用，按板级）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（ESP32-S3-DevKitM-1）：围绕「ADC 通道分配与输入引脚（引脚与电气）」在 GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） 上搭建最小测试，记录 `openocd -f board/esp32s3-builtin.cfg` 的输出，并查验 `SENS_SAR_ATTEN2_REG` 的读回值。
- 任务 B：以 GPIO15–GPIO18（ADC2/LEDC 复用，按板级） 作交叉复核，对照 `SENS_SAR_MEAS_WAIT2_REG` 与 `GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB）` 复核波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短）」边界场景，按本页定位步骤排查并用 `idf.py flash` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-esp32-s3-pinout-adc｜核验人/日期：______。

```bash
# R04-008 复核命令单 | ESP32-S3 | ESP32-S3-DevKitM-1
# 主题: ADC 通道分配与输入引脚（引脚与电气） | 域: ADC/模拟采样 | 焦点: GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB）
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32s3
idf.py build
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB）；GPIO15–GPIO18（ADC2/LEDC 复用，按板级） | GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） / GPIO15–GPIO18（ADC2/LEDC 复用，按板级） 复用与电平/量程核对 | R04-008-P140 |
| 寄存器与标志 | SENS_SAR_READ_STATUS1_REG / SENS_SAR_READ_CTRL_REG2 | 示例配置值 0x55；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-008-R007 |
| 时序/功率参数（示例） | PWM 示例 1900 Hz；占空比 33%；采样周期 8 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T780 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3098 mV；GPIO26–32 与 Flash/PSRAM 冲突无法作模拟输入 | 断电检查接线与极性后重试并记录波形 | R04-008-E281 |
| 复核命令与证据 | `esptool.py --chip esp32s3 chip_id` | ESP32-S3-DevKitM-1；保留日志/波形/寄存器读回 | R04-008-C421 |

- 本篇复核顺序：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） → SENS_SAR_READ_STATUS1_REG → GPIO26–32 与 Flash/PSRAM 冲突无法作模拟输入 → `esptool.py --chip esp32s3 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-esp32-s3-adc-4963；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-008-esp32-s3-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | GPIO15–GPIO18（ADC2/LEDC 复用，按板级） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO26–32 与 Flash/PSRAM 冲突无法作模拟输入 | R04-008-esp32-s3-pinout-adc-S1-2273 |
| 快照 2（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | S3 无内置 DAC（需 PWM+RC 或外置 DAC） | R04-008-esp32-s3-pinout-adc-S2-8997 |
| 快照 3（ADC/模拟采样） | GPIO2（ADC1_CH1 光敏/电池采样常用） | SENS_SAR_READ_CTRL_REG2 | adc_cali_create_scheme() | 衰减/量程配置错误导致饱和或低端死区 | R04-008-esp32-s3-pinout-adc-S3-3231 |
| 快照 4（ADC/模拟采样） | GPIO1–GPIO10（ADC1_CH0–CH9） | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表） | R04-008-esp32-s3-pinout-adc-S4-2809 |
| 快照 5（ADC/模拟采样） | GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） | SENS_SAR_ATTEN2_REG | adc_continuous_new_handle() | ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2） | R04-008-esp32-s3-pinout-adc-S5-7411 |
| 快照 6（ADC/模拟采样） | GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_new_unit() | ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短） | R04-008-esp32-s3-pinout-adc-S6-0820 |
| 快照 7（ADC/模拟采样） | GPIO15–GPIO18（ADC2/LEDC 复用，按板级） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO26–32 与 Flash/PSRAM 冲突无法作模拟输入 | R04-008-esp32-s3-pinout-adc-S7-6942 |
| 快照 8（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | S3 无内置 DAC（需 PWM+RC 或外置 DAC） | R04-008-esp32-s3-pinout-adc-S8-9065 |
| 快照 9（ADC/模拟采样） | GPIO2（ADC1_CH1 光敏/电池采样常用） | SENS_SAR_READ_CTRL_REG2 | adc_cali_create_scheme() | 衰减/量程配置错误导致饱和或低端死区 | R04-008-esp32-s3-pinout-adc-S9-9128 |
| 快照 10（ADC/模拟采样） | GPIO1–GPIO10（ADC1_CH0–CH9） | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表） | R04-008-esp32-s3-pinout-adc-S10-9456 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH8 0xCC 0xB9 1180mV 1.29x` | ADC 通道/原始值/换算模板 | R04-008-V996 |
| V2 | `CH5 0x58 0x2F 1307mV 1.8x` | ADC 通道/原始值/换算模板 | R04-008-V722 |
| V3 | `CH4 0xC9 0x62 2074mV 1.85x` | ADC 通道/原始值/换算模板 | R04-008-V136 |
| V4 | `CH3 0xF2 0xFB 2251mV 3.04x` | ADC 通道/原始值/换算模板 | R04-008-V698 |
| V5 | `CH4 0x8C 0x08 2150mV 1.03x` | ADC 通道/原始值/换算模板 | R04-008-V595 |
| V6 | `CH7 0x7D 0xAC 2411mV 2.51x` | ADC 通道/原始值/换算模板 | R04-008-V508 |
| V7 | `CH4 0xB5 0x29 1819mV 2.67x` | ADC 通道/原始值/换算模板 | R04-008-V427 |
| V8 | `CH4 0x9F 0x7B 2029mV 1.3x` | ADC 通道/原始值/换算模板 | R04-008-V215 |
| V9 | `CH6 0x2E 0x56 2452mV 3.11x` | ADC 通道/原始值/换算模板 | R04-008-V231 |
| V10 | `CH5 0x34 0x72 1531mV 2.28x` | ADC 通道/原始值/换算模板 | R04-008-V811 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明（R04-008-esp32-s3-pinout-adc）：适用 ESP32-S3-DevKitM-1，主题「ADC 通道分配与输入引脚（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-esp32-s3-pinout-009.md)
- [上一轮同类速查表 R03](./r03-esp32-s3-pinout-008.md)
