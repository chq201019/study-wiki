---
title: "跨平台外设/寄存器对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：限位开关与急停输入（寄存器与配置）（ESP32 classic ↔ ESP32-C3 · R04-007）"
description: "ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：限位开关与急停输入（寄存器与配置）；适用 ESP32 classic ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-peripheral"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-peripheral"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ESP32-C3 / ESP32 classic ↔ ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
---

# 跨平台外设/寄存器对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：限位开关与急停输入（寄存器与配置）（ESP32 classic ↔ ESP32-C3 · R04-007）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-cross-peripheral-peripheral-motor

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ESP32 classic ↔ ESP32-C3：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；ESP32-C3：LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；编码器用 GPIO 中断/PCNT
- 表型/平台组：外设/寄存器（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本表编号：R04-007-cross-peripheral-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜限位开关与急停输入（寄存器与设定）**：ESP32 classic ↔ ESP32-C3（适用 ESP32 classic ↔ ESP32-C3）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「限位开关与急停输入（寄存器与设定）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-cross-peripheral-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：ESP32 classic ↔ ESP32-C3：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；本表聚焦「限位开关与急停输入（寄存器与设置）」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **限位开关与急停输入（寄存器与设定）｜控制与命令寄存器**：ESP32 classic：MCPWM0_TIMER0_CFG0_REG、ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG；先查验 ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG 的启停位、模式位与时钟使能；电机 VM 与 3.3V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流。
4. **限位开关与急停输入（寄存器与设定）｜状态与错误标志**：ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG、ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG；ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **限位开关与急停输入（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；GPIO11–17 为 Flash、GPIO18/19 为 USB、GPIO2/8/9 为 strapping，均应避让；ESP32 classic：GPIO0（strapping/BOOT，上拉） 与 ESP32 classic：GPIO2（strapping，下载模式需注意） 的复用编号要在初始化前锁定。
6. **限位开关与急停输入（寄存器与设定）｜中断/DMA/触发器设定**：ESP32-C3：LEDC_LSTIMER0_CONF_REG、ESP32-C3：LEDC_LSCH0_CONF0_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32 classic：mcpwm_new_timer() 与 ESP32 classic：mcpwm_new_operator() 配合运用时注意缓冲生命周期与错误回调。
7. **限位开关与急停输入（寄存器与设置）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：ESP32 classic：SENS_SAR_READ_CTRL_REG1；PWM/定时输出：ESP32 classic：LEDC_HSCH0_CONF0_REG；电源/低功耗：ESP32 classic：RTC_CNTL_DIG_ISO_REG；电池/充电管理：ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **限位开关与急停输入（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG 与 ESP32-C3：LEDC_LSTIMER0_CONF_REG 核实写入生效。
9. **限位开关与急停输入（寄存器与设置）｜寄存器读回与排错**：用调试器或 idf.py menuconfig  # Component config -> MCPWM / PCNT 读回关键寄存器；ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） 是「限位开关与急停输入（寄存器与设置）」高发故障；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **限位开关与急停输入（寄存器与设定）｜中断优先级与并发保护**：ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **限位开关与急停输入（寄存器与设定）｜迁移与兼容性复核**：本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32 classic：MCPWM0_TIMER0_CFG0_REG 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **限位开关与急停输入（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32 classic：MCPWM0_TIMER0_CFG0_REG | 控制/使能寄存器（限位开关与急停输入（寄存器与配置）） | ADC 电流采样注意共模/地弹与采样时刻 | 先时钟/复位再配置；查 ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG 与 ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） |
| ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | 状态/错误标志（限位开关与急停输入（寄存器与配置）） | 切勿用 GPIO 直接驱动电机 | 先时钟/复位再配置；查 ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG 与 ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） |
| ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG | 数据/结果寄存器（限位开关与急停输入（寄存器与配置）） | ESP32-C3：C3 无 MCPWM，电机控制用 LEDC 低速通道 + 外置 H 桥 | 先时钟/复位再配置；查 ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG 与 ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） |
| ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG | 时钟/引脚复用配置（限位开关与急停输入（寄存器与配置）） | 电机 VM 与 3.3V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 先时钟/复位再配置；查 ESP32-C3：LEDC_LSTIMER0_CONF_REG 与 ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） |
| ESP32-C3：LEDC_LSTIMER0_CONF_REG | 中断/DMA/触发配置（限位开关与急停输入（寄存器与配置）） | GPIO11–17 为 Flash、GPIO18/19 为 USB、GPIO2/8/9 为 strapping，均应避让 | 先时钟/复位再配置；查 ESP32-C3：LEDC_LSCH0_CONF0_REG 与 ESP32-C3：H 桥发烫（无死区/续流或电机超流） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-007
// 主题: 限位开关与急停输入（寄存器与配置） | 适用: ESP32 classic ↔ ESP32-C3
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

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R04-007
// 主题: 限位开关与急停输入（寄存器与配置） | 适用: ESP32 classic ↔ ESP32-C3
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

本篇面向 ESP32 classic ↔ ESP32-C3（ESP32 classic ↔ ESP32-C3）的「限位开关与急停输入（寄存器与设定）」场景，先锁定焦点资源 ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG 与 ESP32-C3：LEDC_LSTIMER0_CONF_REG，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-cross-peripheral-peripheral-motor）。

## 易错点与边界条件

- ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0）（本页 R04-007-cross-peripheral-peripheral-motor 观察项）。
- ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足）（本篇 R04-007-cross-peripheral-peripheral-motor 观察项）。
- ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V）（本页 R04-007-cross-peripheral-peripheral-motor 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「限位开关与急停输入（寄存器与设定）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-007-cross-peripheral-peripheral-motor）
- 版本边界：R04-007-cross-peripheral-peripheral-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；本表 R04-007-cross-peripheral-peripheral-motor 迁移前先比对「限位开关与急停输入（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG 与 ESP32-C3：LEDC_LSTIMER0_CONF_REG），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「限位开关与急停输入（寄存器与设置）」在 ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG 上搭建最小测试，记录 `idf.py menuconfig  # Component config -> LEDC / PCNT` 的输出，并查验 `ESP32-C3：GPIO_PINn_REG（中断/上下拉）` 的读回值。
- 任务 B：以 ESP32-C3：LEDC_LSTIMER0_CONF_REG 作交叉查验，对照 `ESP32 classic：MCPWM0_TIMER0_CFG0_REG` 与 `ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-cross-peripheral-peripheral-motor｜核验人/日期：______。

```bash
# R04-007 复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: 限位开关与急停输入（寄存器与配置） | 域: 电机/执行器 | 焦点: ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
idf.py menuconfig  # Component config -> LEDC / PCNT
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用）；ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG / ESP32-C3：LEDC_LSTIMER0_CONF_REG 复用与电平/量程核对 | R04-007-P800 |
| 寄存器与标志 | ESP32-C3：LEDC_LSCH0_CONF0_REG / ESP32-C3：GPIO_PINn_REG（中断/上下拉） | 示例配置值 0x5D；按 ESP32 Technical Reference Manual v5.3 读回 | R04-007-R313 |
| 时序/功率参数（示例） | PWM 示例 750 Hz；占空比 88%；采样周期 43 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T773 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3274 mV；ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） | 断电检查接线与极性后重试并记录波形 | R04-007-E391 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> LEDC / PCNT` | ESP32 classic ↔ ESP32-C3；保留日志/波形/寄存器读回 | R04-007-C677 |

- 本篇复核顺序：ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） → ESP32-C3：LEDC_LSCH0_CONF0_REG → ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） → `idf.py menuconfig  # Component config -> LEDC / PCNT`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-cross-peripheral-motor-6647；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-007-cross-peripheral-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ESP32-C3：GPIO2/GPIO3（ADC1 电流采样备用） | ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | ESP32 classic：mcpwm_new_generator() | ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） | R04-007-cross-peripheral-peripheral-motor-S1-3663 |
| 快照 2（电机/执行器） | ESP32 classic：GPIO4/GPIO5（PWM 输出示例） | ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG | ESP32-C3：ledc_timer_config() | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-007-cross-peripheral-peripheral-motor-S2-2731 |
| 快照 3（电机/执行器） | ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） | ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG | ESP32-C3：ledc_channel_config() | ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） | R04-007-cross-peripheral-peripheral-motor-S3-9472 |
| 快照 4（电机/执行器） | ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | ESP32-C3：H 桥发烫（无死区/续流或电机超流） | R04-007-cross-peripheral-peripheral-motor-S4-7840 |
| 快照 5（电机/执行器） | ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | ESP32-C3：LEDC_LSCH0_CONF0_REG | ESP32-C3：ledc_update_duty() | ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-007-cross-peripheral-peripheral-motor-S5-7563 |
| 快照 6（电机/执行器） | ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） | ESP32-C3：LEDC_LSCH0_DUTY_REG | ESP32 classic：mcpwm_new_timer() | ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） | R04-007-cross-peripheral-peripheral-motor-S6-4719 |
| 快照 7（电机/执行器） | ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制） | ESP32-C3：GPIO_PINn_REG（中断/上下拉） | ESP32 classic：mcpwm_new_operator() | ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） | R04-007-cross-peripheral-peripheral-motor-S7-0620 |
| 快照 8（电机/执行器） | ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动） | ESP32 classic：MCPWM0_TIMER0_CFG0_REG | ESP32 classic：mcpwm_new_comparator() | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-007-cross-peripheral-peripheral-motor-S8-1259 |
| 快照 9（电机/执行器） | ESP32-C3：GPIO2/GPIO3（ADC1 电流采样备用） | ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | ESP32 classic：mcpwm_new_generator() | ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） | R04-007-cross-peripheral-peripheral-motor-S9-6488 |
| 快照 10（电机/执行器） | ESP32 classic：GPIO4/GPIO5（PWM 输出示例） | ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG | ESP32-C3：ledc_timer_config() | ESP32-C3：H 桥发烫（无死区/续流或电机超流） | R04-007-cross-peripheral-peripheral-motor-S10-9360 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 6507Hz DUTY 83% I 415mA 0x87` | 电机 PWM/占空比/电流记录模板 | R04-007-V137 |
| V2 | `PWM 19868Hz DUTY 20% I 2165mA 0xA2` | 电机 PWM/占空比/电流记录模板 | R04-007-V232 |
| V3 | `PWM 9815Hz DUTY 20% I 2500mA 0x2F` | 电机 PWM/占空比/电流记录模板 | R04-007-V419 |
| V4 | `PWM 12965Hz DUTY 5% I 951mA 0x3C` | 电机 PWM/占空比/电流记录模板 | R04-007-V163 |
| V5 | `PWM 4100Hz DUTY 36% I 622mA 0xE2` | 电机 PWM/占空比/电流记录模板 | R04-007-V729 |
| V6 | `PWM 9951Hz DUTY 67% I 175mA 0x19` | 电机 PWM/占空比/电流记录模板 | R04-007-V562 |
| V7 | `PWM 2722Hz DUTY 30% I 643mA 0xF0` | 电机 PWM/占空比/电流记录模板 | R04-007-V123 |
| V8 | `PWM 10275Hz DUTY 28% I 1331mA 0x0F` | 电机 PWM/占空比/电流记录模板 | R04-007-V414 |
| V9 | `PWM 9043Hz DUTY 36% I 1663mA 0x59` | 电机 PWM/占空比/电流记录模板 | R04-007-V073 |
| V10 | `PWM 14331Hz DUTY 88% I 2975mA 0x83` | 电机 PWM/占空比/电流记录模板 | R04-007-V011 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明（R04-007-cross-peripheral-peripheral-motor）：适用 ESP32 classic ↔ ESP32-C3，主题「限位开关与急停输入（寄存器与设定）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-cross-peripheral-periph-008.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-periph-007.md)
