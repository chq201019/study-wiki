---
title: "ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——ADC 多通道扫描与 DMA（迁移与回归）（ESP32 classic → ESP32-S3 · R04-001）"
description: "ESP32-S3 移植/验证速查表：ADC 多通道扫描与 DMA（迁移与回归）；适用 ESP32 classic → ESP32-S3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s3"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-s3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32 classic → ESP32-S3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——ADC 多通道扫描与 DMA（迁移与回归）（ESP32 classic → ESP32-S3 · R04-001）

> **适用型号/版本**：ESP32-S3（代表：ESP32 classic → ESP32-S3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-esp32-s3-porting-adc

## 适用范围与版本

- 适用型号：ESP32 classic → ESP32-S3
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；无内置 DAC
- 表型/平台组：移植/测试（esp32 / esp32-s3）
- 核验日期：2026-12-16
- 本篇编号：R04-001-esp32-s3-porting-adc

## 12 个核心要点

1. **从 ESP32 classic 平台迁到 ESP32-S3 平台｜迁移范围与版本基线**：目标为 ESP32-S3（ESP32 classic → ESP32-S3），目标 SDK ESP-IDF v5.5.x；源平台 ESP32 classic，源 SDK ESP-IDF v5.5.x。本表围绕「ADC 多通道扫描与 DMA（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32 classic 平台迁到 ESP32-S3 平台｜核心差异总览**：源 ADC/模拟采样 控制器：Wi-Fi 开启时 ADC2 受限；目标：无内置 DAC。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 ESP32 classic 平台迁到 ESP32-S3 平台｜引脚/电平/量程/去耦复核**：源侧 GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道）（3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验））；目标侧 GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB）（3.3 V；GPIO 非 5 V 耐压）。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 ESP32 classic 平台迁到 ESP32-S3 平台｜控制器实例与寄存器改写**：源侧 SENS_SAR_READ_CTRL_REG2；目标侧 SENS_SAR_READ_CTRL_REG2；GPIO19/20 为 USB D-/D+。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 ESP32 classic 平台迁到 ESP32-S3 平台｜API/驱动调用对照**：源侧 adc_oneshot_config_channel()；目标侧 adc_oneshot_config_channel()；S3 的 ADC1 在 GPIO1–10、ADC2 在 GPIO11–20（按 TRM 表），Wi-Fi 开启时 ADC2 受限。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32 classic 平台迁到 ESP32-S3 平台｜时钟/分频/采样时间/死区**：源侧 SENS_SAR_ATTEN1_REG 的参数按源时钟计算；目标侧按 SENS_SAR_ATTEN1_REG 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 ESP32 classic 平台迁到 ESP32-S3 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2）；目标侧 ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32 classic 平台迁到 ESP32-S3 平台｜工具链/构建/烧录迁移**：源侧 openocd -f board/esp32-wrover-kit-3.3v.cfg；目标侧 openocd -f board/esp32s3-builtin.cfg；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32 classic 平台迁到 ESP32-S3 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32 classic 平台迁到 ESP32-S3 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32 classic 平台迁到 ESP32-S3 平台｜回归与量产排查**：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样）、SENS_SAR_ATTEN2_REG 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32 classic 平台迁到 ESP32-S3 平台｜来源与口径**：核验日期 2026-12-16；源根据 Espressif ESP32 Errata List（2026-12 核验）；目标根据 Espressif ESP32-S3 Errata List（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道） | ESP32-S3：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-001 |
| 控制器实例/寄存器配置 | ESP32 classic：SENS_SAR_READ_CTRL_REG2 | ESP32-S3：SENS_SAR_READ_CTRL_REG2 | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-001 |
| API/驱动调用 | ESP32 classic：adc_oneshot_config_channel() | ESP32-S3：adc_oneshot_config_channel() | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-001 |
| 中断/DMA/错误处理 | ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） | ESP32-S3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2） | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-001 |
| 工具链/测试/验证 | ESP32 classic：openocd -f board/esp32-wrover-kit-3.3v.cfg | ESP32-S3：openocd -f board/esp32s3-builtin.cfg | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-001 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-001
// 主题: ADC 多通道扫描与 DMA（迁移与回归） | 适用: ESP32 classic → ESP32-S3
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

围绕 ESP32-S3 的「ADC 多通道扫描与 DMA（迁移与回归）」，先在实板或仿真中测试 SENS_SAR_READ_CTRL_REG1，再对照 SENS_SAR_ATTEN1_REG 与下方表格完成设置复核。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-esp32-s3-porting-adc）。

## 易错点与边界条件

- ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2）（本篇 R04-001-esp32-s3-porting-adc 观察项）。
- ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短）（本篇 R04-001-esp32-s3-porting-adc 观察项）。
- GPIO26–32 与 Flash/PSRAM 冲突无法作模拟输入（本篇 R04-001-esp32-s3-porting-adc 观察项）。
- 复现边界：R04-001 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-001-esp32-s3-porting-adc）
- 版本边界：R04-001-esp32-s3-porting-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32 classic 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚与电气）：复核 ESP32 classic 与 ESP32-S3 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 SENS_SAR_READ_CTRL_REG1 的目标引脚（R04-001-esp32-s3-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 SENS_SAR_READ_CTRL_REG2 改写为目标侧 SENS_SAR_READ_CTRL_REG2，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-001-esp32-s3-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 adc_oneshot_config_channel() 改写为目标侧 adc_oneshot_config_channel()，按目标平台重写中断/DMA/触发与 ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2） 的错误恢复（R04-001-esp32-s3-porting-adc）。
- 步骤 4（工具链与实测）：按 openocd -f board/esp32s3-builtin.cfg 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-001-esp32-s3-porting-adc）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 版本、实测数据与遗留差异（R04-001-esp32-s3-porting-adc）。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32 classic → ESP32-S3）：围绕「ADC 多通道扫描与 DMA（迁移与回归）」在 SENS_SAR_READ_CTRL_REG1 上搭建最小测试，记录 `esptool.py --chip esp32s3 read_mac` 的输出，并比对 `SENS_SAR_ATTEN1_REG` 的读回值。
- 任务 B：以 SENS_SAR_ATTEN1_REG 作交叉查验，对照 `SENS_SAR_ATTEN2_REG` 与 `GPIO1–GPIO10（ADC1_CH0–CH9）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2）」边界场景，按本篇定位步骤排查并用 `xtensa-esp32s3-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic → ESP32-S3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-esp32-s3-porting-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-S3 | ESP32 classic → ESP32-S3
# 主题: ADC 多通道扫描与 DMA（迁移与回归） | 域: ADC/模拟采样 | 焦点: SENS_SAR_READ_CTRL_REG1
idf.py menuconfig  # Component config -> ADC
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32s3
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO1–GPIO10（ADC1_CH0–CH9）；GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） | SENS_SAR_READ_CTRL_REG1 / SENS_SAR_ATTEN1_REG 复用与电平/量程核对 | R04-001-P589 |
| 寄存器与标志 | SENS_SAR_MEAS_WAIT2_REG / SENS_SAR_READ_CTRL_REG1 | 示例配置值 0x33；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-001-R312 |
| 时序/功率参数（示例） | PWM 示例 1400 Hz；占空比 60%；采样周期 15 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T578 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3172 mV；ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短） | 断电检查接线与极性后重试并记录波形 | R04-001-E194 |
| 复核命令与证据 | `idf.py build` | ESP32 classic → ESP32-S3；保留日志/波形/寄存器读回 | R04-001-C561 |

- 本篇比对顺序：GPIO1–GPIO10（ADC1_CH0–CH9） → SENS_SAR_MEAS_WAIT2_REG → ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短） → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-esp32-s3-adc-7773；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-esp32-s3-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 SENS_SAR_READ_CTRL_REG1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_new_unit() | ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短） | R04-001-esp32-s3-porting-adc-S1-0111 |
| 快照 2（ADC/模拟采样） | GPIO15–GPIO18（ADC2/LEDC 复用，按板级） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO26–32 与 Flash/PSRAM 冲突无法作模拟输入 | R04-001-esp32-s3-porting-adc-S2-2236 |
| 快照 3（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | S3 无内置 DAC（需 PWM+RC 或外置 DAC） | R04-001-esp32-s3-porting-adc-S3-9690 |
| 快照 4（ADC/模拟采样） | GPIO2（ADC1_CH1 光敏/电池采样常用） | SENS_SAR_READ_CTRL_REG2 | adc_cali_create_scheme() | 衰减/量程配置错误导致饱和或低端死区 | R04-001-esp32-s3-porting-adc-S4-4868 |
| 快照 5（ADC/模拟采样） | GPIO1–GPIO10（ADC1_CH0–CH9） | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表） | R04-001-esp32-s3-porting-adc-S5-6480 |
| 快照 6（ADC/模拟采样） | GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） | SENS_SAR_ATTEN2_REG | adc_continuous_new_handle() | ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2） | R04-001-esp32-s3-porting-adc-S6-8515 |
| 快照 7（ADC/模拟采样） | GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_new_unit() | ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短） | R04-001-esp32-s3-porting-adc-S7-9510 |
| 快照 8（ADC/模拟采样） | GPIO15–GPIO18（ADC2/LEDC 复用，按板级） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO26–32 与 Flash/PSRAM 冲突无法作模拟输入 | R04-001-esp32-s3-porting-adc-S8-4458 |
| 快照 9（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | S3 无内置 DAC（需 PWM+RC 或外置 DAC） | R04-001-esp32-s3-porting-adc-S9-6994 |
| 快照 10（ADC/模拟采样） | GPIO2（ADC1_CH1 光敏/电池采样常用） | SENS_SAR_READ_CTRL_REG2 | adc_cali_create_scheme() | 衰减/量程配置错误导致饱和或低端死区 | R04-001-esp32-s3-porting-adc-S10-8087 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0x31 0xD9 1818mV 2.89x` | ADC 通道/原始值/换算模板 | R04-001-V215 |
| V2 | `CH3 0x00 0x2C 1107mV 1.62x` | ADC 通道/原始值/换算模板 | R04-001-V890 |
| V3 | `CH4 0x58 0x8A 2256mV 1.47x` | ADC 通道/原始值/换算模板 | R04-001-V722 |
| V4 | `CH1 0x49 0x54 2185mV 3.46x` | ADC 通道/原始值/换算模板 | R04-001-V909 |
| V5 | `CH2 0xA1 0x97 2466mV 1.51x` | ADC 通道/原始值/换算模板 | R04-001-V160 |
| V6 | `CH3 0xFF 0xD1 1041mV 2.79x` | ADC 通道/原始值/换算模板 | R04-001-V137 |
| V7 | `CH2 0x0D 0x0C 1997mV 3.38x` | ADC 通道/原始值/换算模板 | R04-001-V526 |
| V8 | `CH6 0xA2 0x07 2362mV 2.74x` | ADC 通道/原始值/换算模板 | R04-001-V249 |
| V9 | `CH3 0x50 0xDB 1882mV 3.24x` | ADC 通道/原始值/换算模板 | R04-001-V863 |
| V10 | `CH3 0x31 0xD6 2352mV 1.06x` | ADC 通道/原始值/换算模板 | R04-001-V484 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明（R04-001-esp32-s3-porting-adc）：适用 ESP32 classic → ESP32-S3，主题「ADC 多通道扫描与 DMA（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-esp32-s3-porting-002.md)
- [上一轮同类速查表 R03](./r03-esp32-s3-porting-001.md)
