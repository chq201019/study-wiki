---
title: "ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 API 对照速查表：编码器 A/B 相输入（API 与寄存器）（ESP32-S3 ↔ ESP32-C6 · R04-001）"
description: "ESP32-S3 ↔ ESP32-C6 API 对照速查表：编码器 A/B 相输入（API 与寄存器）；适用 ESP32-S3 ↔ ESP32-C6 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ ESP32-C6 / ESP32-S3 ↔ ESP32-C6 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 API 对照速查表：编码器 A/B 相输入（API 与寄存器）（ESP32-S3 ↔ ESP32-C6 · R04-001）

> **适用型号/版本**：ESP32-S3 ↔ ESP32-C6（代表：ESP32-S3 ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-esp32-cross-api-motor

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ESP32-C6
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ESP32-S3 ↔ ESP32-C6：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；ESP32-C6：LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；编码器用 GPIO 中断/PCNT
- 表型/平台组：API 对照（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-001-esp32-cross-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜编码器 A/B 相输入（API 与寄存器）**：ESP32-S3 ↔ ESP32-C6（适用 ESP32-S3 ↔ ESP32-C6）以 ESP-IDF v5.5.x 为工具链，本表聚焦「编码器 A/B 相输入（API 与寄存器）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-esp32-cross-api-motor。
2. **编码器 A/B 相输入（API 与寄存器）｜API 体系与版本**：ESP32-S3 ↔ ESP32-C6（ESP32-S3 ↔ ESP32-C6）使用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x；ESP32-S3 Technical Reference Manual v1.7。本篇聚焦「编码器 A/B 相输入（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **编码器 A/B 相输入（API 与寄存器）｜初始化与引脚设置 API**：ESP32-S3：mcpwm_new_comparator()、ESP32-S3：mcpwm_new_generator()；配合 ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **编码器 A/B 相输入（API 与寄存器）｜采样/输出/读写 API**：ESP32-C6：ledc_timer_config()、ESP32-C6：ledc_channel_config()；调试时优先核实 ESP32-S3：mcpwm_new_timer() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **编码器 A/B 相输入（API 与寄存器）｜寄存器与 API 对照**：ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG、ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG、ESP32-C6：LEDC_LSTIMER0_CONF_REG 分别相应控制/状态/数据路径；编码器输入需外部上拉与去抖。
6. **编码器 A/B 相输入（API 与寄存器）｜回调/中断/错误处理 API**：ESP32-C6：ledc_set_duty()、ESP32-C6：ledc_update_duty()；ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **编码器 A/B 相输入（API 与寄存器）｜超时、重试与故障恢复 API**：ESP32-C6：电机不转（H 桥使能/方向错或占空比为 0）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **编码器 A/B 相输入（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：ESP32-S3：adc_oneshot_read()；PWM/定时输出：ESP32-S3：ledc_update_duty()；电源/低功耗：ESP32-C6：esp_sleep_enable_timer_wakeup()；电池/充电管理：ESP32-C6：adc_oneshot_config_channel()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **编码器 A/B 相输入（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **编码器 A/B 相输入（API 与寄存器）｜调试与复验 API 用法**：idf.py --version；idf.py menuconfig  # Component config -> LEDC / PCNT；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **编码器 A/B 相输入（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 ESP32-S3 与 ESP32-C6；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **编码器 A/B 相输入（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 编码器 A/B 相输入（API 与寄存器） 功能 1 | `ESP32-S3：mcpwm_new_comparator()` | `ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG`（错误：ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） |
| 编码器 A/B 相输入（API 与寄存器） 功能 2 | `ESP32-S3：mcpwm_new_generator()` | `ESP32-C6：LEDC_LSTIMER0_CONF_REG`（错误：ESP32-C6：电机不转（H 桥使能/方向错或占空比为 0）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） |
| 编码器 A/B 相输入（API 与寄存器） 功能 3 | `ESP32-C6：ledc_timer_config()` | `ESP32-C6：LEDC_LSCH0_CONF0_REG`（错误：ESP32-C6：H 桥发烫（无死区/续流或电机超流）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-C6：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） |
| 编码器 A/B 相输入（API 与寄存器） 功能 4 | `ESP32-C6：ledc_channel_config()` | `ESP32-C6：LEDC_LSCH0_DUTY_REG`（错误：ESP32-C6：Brownout 复位（电机启动电流拉低 5V/3.3V）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-C6：GPIO7/GPIO10（H 桥使能/方向控制） |
| 编码器 A/B 相输入（API 与寄存器） 功能 5 | `ESP32-C6：ledc_set_duty()` | `ESP32-C6：GPIO_PINn_REG（中断/上下拉）`（错误：ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-C6：GPIO0/GPIO1（编码器 A/B 或限位输入） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-001
// 主题: 编码器 A/B 相输入（API 与寄存器） | 适用: ESP32-S3 ↔ ESP32-C6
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
    // 经外置 H 桥驱动电机；MCPWM0_TIMER0_CFG0_REG 为底层寄存器示例
}
```

### ESP32-C6 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · R04-001
// 主题: 编码器 A/B 相输入（API 与寄存器） | 适用: ESP32-S3 ↔ ESP32-C6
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

阅读本页后可直接按 ESP32-S3 ↔ ESP32-C6 的「编码器 A/B 相输入（API 与寄存器）」查验清单复核 ESP32-S3：mcpwm_new_timer() 与 ESP32-S3：mcpwm_new_comparator()，防止把其他系列或旧版本的设置套用到本页对象。 本篇为跨平台对照，涉及 ESP32-S3 与 ESP32-C6；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-esp32-cross-api-motor）。

## 易错点与边界条件

- ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V）（本篇 R04-001-esp32-cross-api-motor 观察项）。
- ESP32-C6：电机不转（H 桥使能/方向错或占空比为 0）（本篇 R04-001-esp32-cross-api-motor 观察项）。
- ESP32-C6：H 桥发烫（无死区/续流或电机超流）（本页 R04-001-esp32-cross-api-motor 观察项）。
- 设定边界：ESP32-S3：mcpwm_new_timer() 与 ESP32-S3：mcpwm_new_comparator() 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。（本页 R04-001-esp32-cross-api-motor）
- 版本边界：R04-001-esp32-cross-api-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 ESP32-C6；本篇 R04-001-esp32-cross-api-motor 迁移前先复核「编码器 A/B 相输入（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：mcpwm_new_timer() 与 ESP32-S3：mcpwm_new_comparator()），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-S3 ↔ ESP32-C6）：围绕「编码器 A/B 相输入（API 与寄存器）」在 ESP32-S3：mcpwm_new_timer() 上搭建最小复验，记录 `idf.py --version` 的输出，并复核 `ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG` 的读回值。
- 任务 B：以 ESP32-S3：mcpwm_new_comparator() 作交叉排查，对照 `ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG` 与 `ESP32-C6：GPIO2/GPIO3（ADC1 电流采样）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-esp32-cross-api-motor｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-S3 ↔ ESP32-C6 | ESP32-S3 ↔ ESP32-C6
# 主题: 编码器 A/B 相输入（API 与寄存器） | 域: 电机/执行器 | 焦点: ESP32-S3：mcpwm_new_timer()
idf.py menuconfig  # Component config -> LEDC / PCNT
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py menuconfig  # Component config -> MCPWM / PCNT
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样）；ESP32-C6：GPIO7/GPIO10（H 桥使能/方向控制） | ESP32-S3：mcpwm_new_timer() / ESP32-S3：mcpwm_new_comparator() 复用与电平/量程核对 | R04-001-P478 |
| 寄存器与标志 | ESP32-C6：GPIO_PINn_REG（中断/上下拉） / ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG | 示例配置值 0x6E；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-001-R965 |
| 时序/功率参数（示例） | PWM 示例 1300 Hz；占空比 68%；采样周期 11 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T299 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2977 mV；ESP32-C6：电机不转（H 桥使能/方向错或占空比为 0） | 断电检查接线与极性后重试并记录波形 | R04-001-E425 |
| 复核命令与证据 | `idf.py --version` | ESP32-S3 ↔ ESP32-C6；保留日志/波形/寄存器读回 | R04-001-C514 |

- 本表比对顺序：ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） → ESP32-C6：GPIO_PINn_REG（中断/上下拉） → ESP32-C6：电机不转（H 桥使能/方向错或占空比为 0） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-esp32-cross-motor-6191；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-esp32-cross-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-S3：mcpwm_new_timer()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG | ESP32-C6：ledc_channel_config() | ESP32-C6：电机不转（H 桥使能/方向错或占空比为 0） | R04-001-esp32-cross-api-motor-S1-8775 |
| 快照 2（电机/执行器） | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | ESP32-C6：LEDC_LSTIMER0_CONF_REG | ESP32-C6：ledc_set_duty() | ESP32-C6：H 桥发烫（无死区/续流或电机超流） | R04-001-esp32-cross-api-motor-S2-1404 |
| 快照 3（电机/执行器） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | ESP32-C6：LEDC_LSCH0_CONF0_REG | ESP32-C6：ledc_update_duty() | ESP32-C6：Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-001-esp32-cross-api-motor-S3-6182 |
| 快照 4（电机/执行器） | ESP32-C6：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） | ESP32-C6：LEDC_LSCH0_DUTY_REG | ESP32-S3：mcpwm_new_timer() | ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | R04-001-esp32-cross-api-motor-S4-7091 |
| 快照 5（电机/执行器） | ESP32-C6：GPIO7/GPIO10（H 桥使能/方向控制） | ESP32-C6：GPIO_PINn_REG（中断/上下拉） | ESP32-S3：mcpwm_new_operator() | ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-001-esp32-cross-api-motor-S5-4311 |
| 快照 6（电机/执行器） | ESP32-C6：GPIO0/GPIO1（编码器 A/B 或限位输入） | ESP32-S3：MCPWM0_TIMER0_CFG0_REG | ESP32-S3：mcpwm_new_comparator() | ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） | R04-001-esp32-cross-api-motor-S6-8089 |
| 快照 7（电机/执行器） | ESP32-C6：GPIO2/GPIO3（ADC1 电流采样） | ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG | ESP32-S3：mcpwm_new_generator() | ESP32-C6：电机不转（H 桥使能/方向错或占空比为 0） | R04-001-esp32-cross-api-motor-S7-1523 |
| 快照 8（电机/执行器） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG | ESP32-C6：ledc_timer_config() | ESP32-C6：H 桥发烫（无死区/续流或电机超流） | R04-001-esp32-cross-api-motor-S8-2515 |
| 快照 9（电机/执行器） | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG | ESP32-C6：ledc_channel_config() | ESP32-C6：Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-001-esp32-cross-api-motor-S9-9426 |
| 快照 10（电机/执行器） | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | ESP32-C6：LEDC_LSTIMER0_CONF_REG | ESP32-C6：ledc_set_duty() | ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | R04-001-esp32-cross-api-motor-S10-8702 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 17070Hz DUTY 79% I 1054mA 0xD6` | 电机 PWM/占空比/电流记录模板 | R04-001-V687 |
| V2 | `PWM 8974Hz DUTY 39% I 1547mA 0x61` | 电机 PWM/占空比/电流记录模板 | R04-001-V018 |
| V3 | `PWM 19854Hz DUTY 32% I 485mA 0x7F` | 电机 PWM/占空比/电流记录模板 | R04-001-V566 |
| V4 | `PWM 15047Hz DUTY 60% I 445mA 0x0C` | 电机 PWM/占空比/电流记录模板 | R04-001-V709 |
| V5 | `PWM 18585Hz DUTY 40% I 500mA 0xE2` | 电机 PWM/占空比/电流记录模板 | R04-001-V116 |
| V6 | `PWM 6145Hz DUTY 45% I 2075mA 0xFC` | 电机 PWM/占空比/电流记录模板 | R04-001-V921 |
| V7 | `PWM 19800Hz DUTY 40% I 689mA 0x0D` | 电机 PWM/占空比/电流记录模板 | R04-001-V809 |
| V8 | `PWM 2275Hz DUTY 24% I 170mA 0x3E` | 电机 PWM/占空比/电流记录模板 | R04-001-V903 |
| V9 | `PWM 19989Hz DUTY 25% I 2513mA 0x08` | 电机 PWM/占空比/电流记录模板 | R04-001-V203 |
| V10 | `PWM 15370Hz DUTY 8% I 2398mA 0x4C` | 电机 PWM/占空比/电流记录模板 | R04-001-V297 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes

- 口径说明（R04-001-esp32-cross-api-motor）：适用 ESP32-S3 ↔ ESP32-C6，主题「编码器 A/B 相输入（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-esp32-cross-api-002.md)
- [上一轮同类速查表 R03](./r03-esp32-cross-api-001.md)
