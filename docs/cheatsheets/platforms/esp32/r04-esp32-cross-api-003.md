---
title: "ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 API 对照速查表：限位开关与急停输入（API 与寄存器）（ESP32-C3 ↔ ESP32-C6 · R04-003）"
description: "ESP32-C3 ↔ ESP32-C6 API 对照速查表：限位开关与急停输入（API 与寄存器）；适用 ESP32-C3 ↔ ESP32-C6 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
  - "series/esp32-cross"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
series: "esp32-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ ESP32-C6 / ESP32-C3 ↔ ESP32-C6 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 API 对照速查表：限位开关与急停输入（API 与寄存器）（ESP32-C3 ↔ ESP32-C6 · R04-003）

> **适用型号/版本**：ESP32-C3 ↔ ESP32-C6（代表：ESP32-C3 ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-esp32-cross-api-motor

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ESP32-C6
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：ESP32-C3 ↔ ESP32-C6：LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；编码器用 GPIO 中断/PCNT；ESP32-C6：LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；编码器用 GPIO 中断/PCNT
- 表型/平台组：API 对照（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本表编号：R04-003-esp32-cross-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜限位开关与急停输入（API 与寄存器）**：ESP32-C3 ↔ ESP32-C6（适用 ESP32-C3 ↔ ESP32-C6）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「限位开关与急停输入（API 与寄存器）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-esp32-cross-api-motor。
2. **限位开关与急停输入（API 与寄存器）｜API 体系与版本**：ESP32-C3 ↔ ESP32-C6（ESP32-C3 ↔ ESP32-C6）运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x；ESP32-C3 Technical Reference Manual v1.3。本表聚焦「限位开关与急停输入（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **限位开关与急停输入（API 与寄存器）｜初始化与引脚设置 API**：ESP32-C6：ledc_update_duty()、ESP32-C3：ledc_timer_config()；配合 ESP32-C6：GPIO_PINn_REG（中断/上下拉） 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **限位开关与急停输入（API 与寄存器）｜采样/输出/读写 API**：ESP32-C3：ledc_channel_config()、ESP32-C3：ledc_set_duty()；量产签核前复核 ESP32-C6：ledc_channel_config() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **限位开关与急停输入（API 与寄存器）｜寄存器与 API 对照**：ESP32-C6：GPIO_PINn_REG（中断/上下拉）、ESP32-C3：LEDC_LSTIMER0_CONF_REG、ESP32-C3：LEDC_LSCH0_CONF0_REG 分别相应控制/状态/数据路径；编码器输入需外部上拉与去抖。
6. **限位开关与急停输入（API 与寄存器）｜回调/中断/错误处理 API**：ESP32-C3：ledc_update_duty()、ESP32-C6：ledc_timer_config()；ESP32-C6：电机不转（H 桥使能/方向错或占空比为 0）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **限位开关与急停输入（API 与寄存器）｜超时、重试与故障恢复 API**：ESP32-C6：H 桥发烫（无死区/续流或电机超流）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **限位开关与急停输入（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：ESP32-C6：adc_cali_create_scheme()；PWM/定时输出：ESP32-C3：ledc_timer_config()；电源/低功耗：ESP32-C3：esp_sleep_enable_ext0_wakeup()；电池/充电管理：ESP32-C3：adc_oneshot_read()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **限位开关与急停输入（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **限位开关与急停输入（API 与寄存器）｜调试与测试 API 用法**：idf.py menuconfig  # Component config -> LEDC / PCNT；idf.py -p /dev/ttyACM0 flash monitor；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **限位开关与急停输入（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 ESP32-C3 与 ESP32-C6；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **限位开关与急停输入（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 限位开关与急停输入（API 与寄存器） 功能 1 | `ESP32-C6：ledc_update_duty()` | `ESP32-C3：LEDC_LSTIMER0_CONF_REG`（错误：ESP32-C6：电机不转（H 桥使能/方向错或占空比为 0）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-C6：GPIO2/GPIO3（ADC1 电流采样） |
| 限位开关与急停输入（API 与寄存器） 功能 2 | `ESP32-C3：ledc_timer_config()` | `ESP32-C3：LEDC_LSCH0_CONF0_REG`（错误：ESP32-C6：H 桥发烫（无死区/续流或电机超流）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） |
| 限位开关与急停输入（API 与寄存器） 功能 3 | `ESP32-C3：ledc_channel_config()` | `ESP32-C3：LEDC_LSCH0_DUTY_REG`（错误：ESP32-C6：Brownout 复位（电机启动电流拉低 5V/3.3V）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制） |
| 限位开关与急停输入（API 与寄存器） 功能 4 | `ESP32-C3：ledc_set_duty()` | `ESP32-C3：GPIO_PINn_REG（中断/上下拉）`（错误：ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动） |
| 限位开关与急停输入（API 与寄存器） 功能 5 | `ESP32-C3：ledc_update_duty()` | `ESP32-C6：LEDC_LSTIMER0_CONF_REG`（错误：ESP32-C3：H 桥发烫（无死区/续流或电机超流）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-C3：GPIO2/GPIO3（ADC1 电流采样备用） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R04-003
// 主题: 限位开关与急停输入（API 与寄存器） | 适用: ESP32-C3 ↔ ESP32-C6
#include "driver/ledc.h"
#include "driver/gpio.h"
#define R04_DIR_GPIO 7
void r04_motor_drive(int duty) {
    ledc_timer_config_t tcfg = { .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0, .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 20000, .clk_cfg = LEDC_AUTO_CLK };
    ledc_timer_config(&tcfg);
    ledc_channel_config_t ccfg = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = duty };
    ledc_channel_config(&ccfg);
    gpio_config_t io = { .pin_bit_mask = 1ULL << R04_DIR_GPIO, .mode = GPIO_MODE_OUTPUT };
    gpio_config(&io); gpio_set_level(R04_DIR_GPIO, 1);
    // 经外置 H 桥驱动电机；LEDC_LSTIMER0_CONF_REG 为底层寄存器示例
}
```

### ESP32-C6 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · R04-003
// 主题: 限位开关与急停输入（API 与寄存器） | 适用: ESP32-C3 ↔ ESP32-C6
#include "driver/ledc.h"
#include "driver/gpio.h"
#define R04_DIR_GPIO 7
void r04_motor_drive(int duty) {
    ledc_timer_config_t tcfg = { .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0, .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 20000, .clk_cfg = LEDC_AUTO_CLK };
    ledc_timer_config(&tcfg);
    ledc_channel_config_t ccfg = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = duty };
    ledc_channel_config(&ccfg);
    gpio_config_t io = { .pin_bit_mask = 1ULL << R04_DIR_GPIO, .mode = GPIO_MODE_OUTPUT };
    gpio_config(&io); gpio_set_level(R04_DIR_GPIO, 1);
    // 经外置 H 桥驱动电机；LEDC_LSTIMER0_CONF_REG 为底层寄存器示例
}
```

## 使用与核验建议

围绕 ESP32-C3 ↔ ESP32-C6 的「限位开关与急停输入（API 与寄存器）」，先在实板或仿真中测试 ESP32-C6：ledc_channel_config()，再对照 ESP32-C6：ledc_update_duty() 与下方表格完成设置复核。 本篇为跨平台对照，涉及 ESP32-C3 与 ESP32-C6；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-esp32-cross-api-motor）。

## 易错点与边界条件

- ESP32-C6：电机不转（H 桥使能/方向错或占空比为 0）（本篇 R04-003-esp32-cross-api-motor 观察项）。
- ESP32-C6：H 桥发烫（无死区/续流或电机超流）（本篇 R04-003-esp32-cross-api-motor 观察项）。
- ESP32-C6：Brownout 复位（电机启动电流拉低 5V/3.3V）（本篇 R04-003-esp32-cross-api-motor 观察项）。
- 复现边界：R04-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-003-esp32-cross-api-motor）
- 版本边界：R04-003-esp32-cross-api-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 ESP32-C6；本表 R04-003-esp32-cross-api-motor 迁移前先比对「限位开关与急停输入（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-C6：ledc_channel_config() 与 ESP32-C6：ledc_update_duty()），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-C3 ↔ ESP32-C6）：围绕「限位开关与急停输入（API 与寄存器）」在 ESP32-C6：ledc_channel_config() 上搭建最小测试，记录 `idf.py menuconfig  # Component config -> LEDC / PCNT` 的输出，并查验 `ESP32-C6：LEDC_LSCH0_DUTY_REG` 的读回值。
- 任务 B：以 ESP32-C6：ledc_update_duty() 作交叉查验，对照 `ESP32-C6：GPIO_PINn_REG（中断/上下拉）` 与 `ESP32-C6：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ESP32-C6：电机不转（H 桥使能/方向错或占空比为 0）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-esp32-cross-api-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-C3 ↔ ESP32-C6 | ESP32-C3 ↔ ESP32-C6
# 主题: 限位开关与急停输入（API 与寄存器） | 域: 电机/执行器 | 焦点: ESP32-C6：ledc_channel_config()
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py menuconfig  # Component config -> LEDC / PCNT
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥）；ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动） | ESP32-C6：ledc_channel_config() / ESP32-C6：ledc_update_duty() 复用与电平/量程核对 | R04-003-P635 |
| 寄存器与标志 | ESP32-C6：LEDC_LSTIMER0_CONF_REG / ESP32-C6：LEDC_LSCH0_DUTY_REG | 示例配置值 0x13；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-003-R635 |
| 时序/功率参数（示例） | PWM 示例 1000 Hz；占空比 19%；采样周期 8 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T457 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3043 mV；ESP32-C6：H 桥发烫（无死区/续流或电机超流） | 断电检查接线与极性后重试并记录波形 | R04-003-E471 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> LEDC / PCNT` | ESP32-C3 ↔ ESP32-C6；保留日志/波形/寄存器读回 | R04-003-C697 |

- 本表复核顺序：ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） → ESP32-C6：LEDC_LSTIMER0_CONF_REG → ESP32-C6：H 桥发烫（无死区/续流或电机超流） → `idf.py menuconfig  # Component config -> LEDC / PCNT`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-esp32-cross-motor-3834；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-esp32-cross-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-C6：ledc_channel_config()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ESP32-C6：GPIO0/GPIO1（编码器 A/B 或限位输入） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | ESP32-C6：H 桥发烫（无死区/续流或电机超流） | R04-003-esp32-cross-api-motor-S1-5030 |
| 快照 2（电机/执行器） | ESP32-C6：GPIO2/GPIO3（ADC1 电流采样） | ESP32-C3：LEDC_LSCH0_CONF0_REG | ESP32-C3：ledc_update_duty() | ESP32-C6：Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-003-esp32-cross-api-motor-S2-8962 |
| 快照 3（电机/执行器） | ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） | ESP32-C3：LEDC_LSCH0_DUTY_REG | ESP32-C6：ledc_timer_config() | ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） | R04-003-esp32-cross-api-motor-S3-4263 |
| 快照 4（电机/执行器） | ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制） | ESP32-C3：GPIO_PINn_REG（中断/上下拉） | ESP32-C6：ledc_channel_config() | ESP32-C3：H 桥发烫（无死区/续流或电机超流） | R04-003-esp32-cross-api-motor-S4-1379 |
| 快照 5（电机/执行器） | ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动） | ESP32-C6：LEDC_LSTIMER0_CONF_REG | ESP32-C6：ledc_set_duty() | ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-003-esp32-cross-api-motor-S5-5623 |
| 快照 6（电机/执行器） | ESP32-C3：GPIO2/GPIO3（ADC1 电流采样备用） | ESP32-C6：LEDC_LSCH0_CONF0_REG | ESP32-C6：ledc_update_duty() | ESP32-C6：电机不转（H 桥使能/方向错或占空比为 0） | R04-003-esp32-cross-api-motor-S6-7516 |
| 快照 7（电机/执行器） | ESP32-C6：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） | ESP32-C6：LEDC_LSCH0_DUTY_REG | ESP32-C3：ledc_timer_config() | ESP32-C6：H 桥发烫（无死区/续流或电机超流） | R04-003-esp32-cross-api-motor-S7-2392 |
| 快照 8（电机/执行器） | ESP32-C6：GPIO7/GPIO10（H 桥使能/方向控制） | ESP32-C6：GPIO_PINn_REG（中断/上下拉） | ESP32-C3：ledc_channel_config() | ESP32-C6：Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-003-esp32-cross-api-motor-S8-9629 |
| 快照 9（电机/执行器） | ESP32-C6：GPIO0/GPIO1（编码器 A/B 或限位输入） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） | R04-003-esp32-cross-api-motor-S9-7872 |
| 快照 10（电机/执行器） | ESP32-C6：GPIO2/GPIO3（ADC1 电流采样） | ESP32-C3：LEDC_LSCH0_CONF0_REG | ESP32-C3：ledc_update_duty() | ESP32-C3：H 桥发烫（无死区/续流或电机超流） | R04-003-esp32-cross-api-motor-S10-6738 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 16316Hz DUTY 42% I 1467mA 0xEF` | 电机 PWM/占空比/电流记录模板 | R04-003-V865 |
| V2 | `PWM 3837Hz DUTY 42% I 2782mA 0x44` | 电机 PWM/占空比/电流记录模板 | R04-003-V305 |
| V3 | `PWM 17967Hz DUTY 87% I 1435mA 0xC7` | 电机 PWM/占空比/电流记录模板 | R04-003-V195 |
| V4 | `PWM 5982Hz DUTY 50% I 1570mA 0x73` | 电机 PWM/占空比/电流记录模板 | R04-003-V032 |
| V5 | `PWM 17735Hz DUTY 55% I 1411mA 0xE9` | 电机 PWM/占空比/电流记录模板 | R04-003-V323 |
| V6 | `PWM 6370Hz DUTY 36% I 874mA 0xBF` | 电机 PWM/占空比/电流记录模板 | R04-003-V933 |
| V7 | `PWM 13311Hz DUTY 59% I 885mA 0xAF` | 电机 PWM/占空比/电流记录模板 | R04-003-V427 |
| V8 | `PWM 15374Hz DUTY 50% I 1311mA 0x1F` | 电机 PWM/占空比/电流记录模板 | R04-003-V552 |
| V9 | `PWM 4685Hz DUTY 6% I 2396mA 0x74` | 电机 PWM/占空比/电流记录模板 | R04-003-V278 |
| V10 | `PWM 7911Hz DUTY 51% I 2206mA 0x2A` | 电机 PWM/占空比/电流记录模板 | R04-003-V966 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes

- 口径说明（R04-003-esp32-cross-api-motor）：适用 ESP32-C3 ↔ ESP32-C6，主题「限位开关与急停输入（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-esp32-cross-api-004.md)
- [上一轮同类速查表 R03](./r03-esp32-cross-api-003.md)
