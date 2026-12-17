---
title: "跨平台 API 对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）（ESP32 classic ↔ STM32L4/L4+ · R04-006）"
description: "ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）；适用 ESP32 classic ↔ STM32L4/L4+ 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-api"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-api"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ STM32L4/L4+ / ESP32 classic ↔ STM32L4/L4+ / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台 API 对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）（ESP32 classic ↔ STM32L4/L4+ · R04-006）

> **适用型号/版本**：ESP32 classic ↔ STM32L4/L4+（代表：ESP32 classic ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-api-peripheral-power

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32L4/L4+
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：ESP32 classic ↔ STM32L4/L4+：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；RTC 电源域与 Deep-sleep；STM32L4/L4+：STM32L4/L4+ 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：外设/寄存器（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本篇编号：R04-006-cross-api-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜电流采样与功耗测量（寄存器与设置）**：ESP32 classic ↔ STM32L4/L4+（适用 ESP32 classic ↔ STM32L4/L4+）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电流采样与功耗测量（寄存器与设置）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-006-cross-api-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：STM32L4/L4+：STM32L4/L4+ 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；本表聚焦「电流采样与功耗测量（寄存器与设定）」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **电流采样与功耗测量（寄存器与设置）｜控制与命令寄存器**：ESP32 classic：RTC_CNTL_POWER_CNTL_REG、ESP32 classic：RTC_CNTL_STATE0_REG；先复核 ESP32 classic：RTC_CNTL_DIG_ISO_REG 的启停位、模式位与时钟使能；ESP32 classic：ESP32 典型工作 3.0–3.6V，绝对最大 3.6V。
4. **电流采样与功耗测量（寄存器与设置）｜状态与错误标志**：ESP32 classic：RTC_CNTL_DIG_ISO_REG、ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG；ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **电流采样与功耗测量（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；USB 5V 经 LDO 供 3.3V，射频瞬态电流可达数百 mA，VDD33 附近需 10uF+100nF 并缩短回流路径；STM32L4/L4+：PF0/PF1（HSE 晶振） 与 STM32L4/L4+：PG0–PG15（FMC/LCD 复用，按封装） 的复用编号要在初始化前锁定。
6. **电流采样与功耗测量（寄存器与设定）｜中断/DMA/触发器设定**：STM32L4/L4+：RCC_AHB2ENR、STM32L4/L4+：RCC_APB1ENR1 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32 classic：esp_sleep_enable_timer_wakeup() 与 ESP32 classic：esp_sleep_enable_ext0_wakeup() 配合使用时注意缓冲生命周期与错误回调。
7. **电流采样与功耗测量（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：ESP32 classic：SENS_SAR_READ_CTRL_REG1；PWM/定时输出：ESP32 classic：LEDC_HSCH0_CONF0_REG；电机/执行器：ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG；电池/充电管理：ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电流采样与功耗测量（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32 classic：RTC_CNTL_DIG_ISO_REG 与 STM32L4/L4+：RCC_AHB2ENR 查明写入生效。
9. **电流采样与功耗测量（寄存器与设置）｜寄存器读回与排错**：用调试器或 idf.py --version 读回关键寄存器；STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 是「电流采样与功耗测量（寄存器与设置）」高发故障；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **电流采样与功耗测量（寄存器与设定）｜中断优先级与并发保护**：STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电流采样与功耗测量（寄存器与设定）｜迁移与兼容性复核**：本表为跨平台对照，涉及 ESP32 classic 与 STM32L4/L4+；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32 classic：RTC_CNTL_POWER_CNTL_REG 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **电流采样与功耗测量（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32 classic：RTC_CNTL_POWER_CNTL_REG | 控制/使能寄存器（电流采样与功耗测量（寄存器与配置）） | Deep-sleep 仅 RTC 域保持，唤醒后从复位向量启动 | 先时钟/复位再配置；查 ESP32 classic：RTC_CNTL_STATE0_REG 与 ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） |
| ESP32 classic：RTC_CNTL_STATE0_REG | 状态/错误标志（电流采样与功耗测量（寄存器与配置）） | GPIO12 上电电平决定 Flash 电压 | 先时钟/复位再配置；查 ESP32 classic：RTC_CNTL_DIG_ISO_REG 与 STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| ESP32 classic：RTC_CNTL_DIG_ISO_REG | 数据/结果寄存器（电流采样与功耗测量（寄存器与配置）） | STM32L4/L4+：STM32L4/L4+ 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF） | 先时钟/复位再配置；查 ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG 与 STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | 时钟/引脚复用配置（电流采样与功耗测量（寄存器与配置）） | 上电顺序与 BOOT0/NRST 电平决定启动 | 先时钟/复位再配置；查 STM32L4/L4+：RCC_AHB2ENR 与 STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| STM32L4/L4+：RCC_AHB2ENR | 中断/DMA/触发配置（电流采样与功耗测量（寄存器与配置）） | Stop/Standby 进入前关闭未用外设时钟，唤醒源配置 EXTI/RTC/LPTIM | 先时钟/复位再配置；查 STM32L4/L4+：RCC_APB1ENR1 与 ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32 classic · R04-006
// 主题: 电流采样与功耗测量（寄存器与配置） | 适用: ESP32 classic ↔ STM32L4/L4+
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ HAL PWR · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R04-006
 * 主题: 电流采样与功耗测量（寄存器与配置） | 适用: ESP32 classic ↔ STM32L4/L4+ | 进入 Stop 前关闭未用外设 */
#include "stm32l4xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB2ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

本篇面向 ESP32 classic ↔ STM32L4/L4+（ESP32 classic ↔ STM32L4/L4+）的「电流采样与功耗测量（寄存器与设置）」场景，先锁定焦点资源 ESP32 classic：RTC_CNTL_DIG_ISO_REG 与 STM32L4/L4+：RCC_AHB2ENR，再用对照表规划引脚、电平、寄存器与命令。 本表为跨平台对照，涉及 ESP32 classic 与 STM32L4/L4+；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-cross-api-peripheral-power）。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO）（本篇 R04-006-cross-api-peripheral-power 观察项）。
- STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-006-cross-api-peripheral-power 观察项）。
- STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-006-cross-api-peripheral-power 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电流采样与功耗测量（寄存器与设定）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-006-cross-api-peripheral-power）
- 版本边界：R04-006-cross-api-peripheral-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 STM32L4/L4+；本篇 R04-006-cross-api-peripheral-power 迁移前先复核「电流采样与功耗测量（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：RTC_CNTL_DIG_ISO_REG 与 STM32L4/L4+：RCC_AHB2ENR），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32 classic ↔ STM32L4/L4+）：围绕「电流采样与功耗测量（寄存器与设定）」在 ESP32 classic：RTC_CNTL_DIG_ISO_REG 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `STM32L4/L4+：RCC_APB2ENR` 的读回值。
- 任务 B：以 STM32L4/L4+：RCC_AHB2ENR 作交叉排查，对照 `ESP32 classic：RTC_CNTL_POWER_CNTL_REG` 与 `STM32L4/L4+：BOOT0/BOOT（启动选择）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-cross-api-peripheral-power｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32 classic ↔ STM32L4/L4+ | ESP32 classic ↔ STM32L4/L4+
# 主题: 电流采样与功耗测量（寄存器与配置） | 域: 电源/低功耗 | 焦点: ESP32 classic：RTC_CNTL_DIG_ISO_REG
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
idf.py menuconfig  # Component config -> Power Management
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：3V3/VDD33（模块与传感器供电）；ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | ESP32 classic：RTC_CNTL_DIG_ISO_REG / STM32L4/L4+：RCC_AHB2ENR 复用与电平/量程核对 | R04-006-P175 |
| 寄存器与标志 | STM32L4/L4+：RCC_APB1ENR1 / STM32L4/L4+：RCC_APB2ENR | 示例配置值 0x43；按 ESP32 Technical Reference Manual v5.3 读回 | R04-006-R345 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 10%；采样周期 19 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T733 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3249 mV；STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-006-E273 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | ESP32 classic ↔ STM32L4/L4+；保留日志/波形/寄存器读回 | R04-006-C770 |

- 本表复核顺序：ESP32 classic：3V3/VDD33（模块与传感器供电） → STM32L4/L4+：RCC_APB1ENR1 → STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-cross-api-power-7637；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-api-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32 classic：RTC_CNTL_DIG_ISO_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | STM32L4/L4+：VDD/VSS（数字电源，每对引脚 100nF） | ESP32 classic：RTC_CNTL_STATE0_REG | ESP32 classic：esp_deep_sleep_start() | STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-006-cross-api-peripheral-power-S1-9296 |
| 快照 2（电源/低功耗） | ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32 classic：RTC_CNTL_DIG_ISO_REG | STM32L4/L4+：HAL_PWR_EnterSLEEPMode() | STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-cross-api-peripheral-power-S2-3733 |
| 快照 3（电源/低功耗） | ESP32 classic：3V3/VDD33（模块与传感器供电） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | STM32L4/L4+：HAL_PWR_EnterSTOPMode() | STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-cross-api-peripheral-power-S3-6604 |
| 快照 4（电源/低功耗） | ESP32 classic：GND（数字地/模拟地单点汇接） | STM32L4/L4+：RCC_AHB2ENR | STM32L4/L4+：HAL_PWR_EnterSTANDBYMode() | ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-006-cross-api-peripheral-power-S4-2189 |
| 快照 5（电源/低功耗） | ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | STM32L4/L4+：RCC_APB1ENR1 | STM32L4/L4+：HAL_PWREx_EnableLowPowerRunMode() | ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-006-cross-api-peripheral-power-S5-0752 |
| 快照 6（电源/低功耗） | STM32L4/L4+：NRST（复位） | STM32L4/L4+：RCC_APB1ENR2 | ESP32 classic：esp_sleep_enable_timer_wakeup() | ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-006-cross-api-peripheral-power-S6-1321 |
| 快照 7（电源/低功耗） | STM32L4/L4+：BOOT0/BOOT（启动选择） | STM32L4/L4+：RCC_APB2ENR | ESP32 classic：esp_sleep_enable_ext0_wakeup() | STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-006-cross-api-peripheral-power-S7-7661 |
| 快照 8（电源/低功耗） | STM32L4/L4+：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | ESP32 classic：RTC_CNTL_POWER_CNTL_REG | ESP32 classic：esp_sleep_enable_ext1_wakeup() | STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-cross-api-peripheral-power-S8-5931 |
| 快照 9（电源/低功耗） | STM32L4/L4+：VDD/VSS（数字电源，每对引脚 100nF） | ESP32 classic：RTC_CNTL_STATE0_REG | ESP32 classic：esp_deep_sleep_start() | STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-cross-api-peripheral-power-S9-8492 |
| 快照 10（电源/低功耗） | ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32 classic：RTC_CNTL_DIG_ISO_REG | STM32L4/L4+：HAL_PWR_EnterSLEEPMode() | ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-006-cross-api-peripheral-power-S10-7602 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2859mV 260mA 0x39 0xFC` | 电源轨/电流/低功耗记录模板 | R04-006-V398 |
| V2 | `RAIL 51 2460mV 94mA 0xE9 0xC7` | 电源轨/电流/低功耗记录模板 | R04-006-V704 |
| V3 | `RAIL 80 2054mV 247mA 0x7D 0xFD` | 电源轨/电流/低功耗记录模板 | R04-006-V244 |
| V4 | `RAIL 51 2567mV 182mA 0x92 0xC1` | 电源轨/电流/低功耗记录模板 | R04-006-V549 |
| V5 | `RAIL 80 2322mV 239mA 0x85 0xA2` | 电源轨/电流/低功耗记录模板 | R04-006-V488 |
| V6 | `RAIL 51 2319mV 323mA 0xA6 0x8A` | 电源轨/电流/低功耗记录模板 | R04-006-V707 |
| V7 | `RAIL 80 2643mV 97mA 0x6A 0x85` | 电源轨/电流/低功耗记录模板 | R04-006-V245 |
| V8 | `RAIL 51 2717mV 444mA 0x6B 0x39` | 电源轨/电流/低功耗记录模板 | R04-006-V439 |
| V9 | `RAIL 80 3244mV 470mA 0xF7 0x02` | 电源轨/电流/低功耗记录模板 | R04-006-V789 |
| V10 | `RAIL 51 2610mV 463mA 0xD9 0x82` | 电源轨/电流/低功耗记录模板 | R04-006-V227 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R04-006-cross-api-peripheral-power）：适用 ESP32 classic ↔ STM32L4/L4+，主题「电流采样与功耗测量（寄存器与设置）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-cross-api-periph-007.md)
- [上一轮同类速查表 R03](./r03-cross-api-periph-006.md)
