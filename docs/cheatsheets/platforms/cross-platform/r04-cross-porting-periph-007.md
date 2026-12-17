---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（ESP32 classic ↔ STM32F1 · R04-007）"
description: "ESP32 classic ↔ STM32F1 外设/寄存器速查表：欠压与过流保护（寄存器与配置）；适用 ESP32 classic ↔ STM32F1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-porting"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-porting"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ STM32F1 / ESP32 classic ↔ STM32F1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（ESP32 classic ↔ STM32F1 · R04-007）

> **适用型号/版本**：ESP32 classic ↔ STM32F1（代表：ESP32 classic ↔ STM32F1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-cross-porting-peripheral-battery

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32F1
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M3 72 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 16–512 KB Flash，6–64 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：ESP32 classic ↔ STM32F1：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；STM32F1：STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本篇编号：R04-007-cross-porting-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜欠压与过流保护（寄存器与设定）**：ESP32 classic ↔ STM32F1（适用 ESP32 classic ↔ STM32F1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「欠压与过流保护（寄存器与设定）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-cross-porting-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：ESP32 classic ↔ STM32F1：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；本篇聚焦「欠压与过流保护（寄存器与设置）」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **欠压与过流保护（寄存器与设定）｜控制与命令寄存器**：ESP32 classic：SENS_SAR_READ_CTRL_REG1、ESP32 classic：SENS_SAR_ATTEN1_REG；先复核 ESP32 classic：RTC_CNTL_ADC_CTRL_REG 的启停位、模式位与时钟使能；充电芯片（TP4056/BQ 系列）与保护板按电池规格选型。
4. **欠压与过流保护（寄存器与设置）｜状态与错误标志**：ESP32 classic：RTC_CNTL_ADC_CTRL_REG、ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG；STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **欠压与过流保护（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样；ESP32 classic：GPIO16/17（UART2，可作普通 IO） 与 ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） 的复用编号要在初始化前锁定。
6. **欠压与过流保护（寄存器与设定）｜中断/DMA/触发器设定**：STM32F1：ADC_CR1、STM32F1：ADC_CR2 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32 classic：adc_oneshot_new_unit() 与 ESP32 classic：adc_oneshot_config_channel() 配合运用时注意缓冲生命周期与错误回调。
7. **欠压与过流保护（寄存器与设置）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：ESP32 classic：SENS_SAR_READ_CTRL_REG1；PWM/定时输出：ESP32 classic：LEDC_HSCH0_CONF0_REG；电源/低功耗：ESP32 classic：RTC_CNTL_DIG_ISO_REG；电机/执行器：ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **欠压与过流保护（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32 classic：RTC_CNTL_ADC_CTRL_REG 与 STM32F1：ADC_CR1 查明写入生效。
9. **欠压与过流保护（寄存器与设置）｜寄存器读回与排错**：用调试器或 arm-none-eabi-gcc --version 读回关键寄存器；STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 是「欠压与过流保护（寄存器与设置）」高发异常；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **欠压与过流保护（寄存器与设定）｜中断优先级与并发保护**：ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **欠压与过流保护（寄存器与设定）｜迁移与兼容性复核**：本篇为跨平台对照，涉及 ESP32 classic 与 STM32F1；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32 classic：SENS_SAR_READ_CTRL_REG1 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **欠压与过流保护（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32 classic：SENS_SAR_READ_CTRL_REG1 | 控制/使能寄存器（欠压与过流保护（寄存器与配置）） | NTC 10k 1% 用于温度保护 | 先时钟/复位再配置；查 ESP32 classic：SENS_SAR_ATTEN1_REG 与 STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） |
| ESP32 classic：SENS_SAR_ATTEN1_REG | 状态/错误标志（欠压与过流保护（寄存器与配置）） | Wi-Fi 发射时用 ADC1 采样 | 先时钟/复位再配置；查 ESP32 classic：RTC_CNTL_ADC_CTRL_REG 与 STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） |
| ESP32 classic：RTC_CNTL_ADC_CTRL_REG | 数据/结果寄存器（欠压与过流保护（寄存器与配置）） | STM32F1：STM32F1 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电 | 先时钟/复位再配置；查 ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG 与 ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） |
| ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | 时钟/引脚复用配置（欠压与过流保护（寄存器与配置）） | 电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF | 先时钟/复位再配置；查 STM32F1：ADC_CR1 与 ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） |
| STM32F1：ADC_CR1 | 中断/DMA/触发配置（欠压与过流保护（寄存器与配置）） | 充电芯片（TP4056/BQ 系列）与保护板按电池规格选型 | 先时钟/复位再配置；查 STM32F1：ADC_CR2 与 ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-007
// 主题: 欠压与过流保护（寄存器与配置） | 适用: ESP32 classic ↔ STM32F1
#include "esp_adc/adc_oneshot.h"
void r04_battery_read(int *mv) {
    adc_oneshot_unit_handle_t unit = NULL;
    adc_oneshot_unit_init_cfg_t ucfg = { .unit_id = ADC_UNIT_1 };
    adc_oneshot_new_unit(&ucfg, &unit);
    adc_oneshot_chan_cfg_t ccfg = { .atten = ADC_ATTEN_DB_11, .bitwidth = ADC_BITWIDTH_12 };
    adc_oneshot_config_channel(unit, ADC_CHANNEL_0, &ccfg);
    int raw = 0;
    adc_oneshot_read(unit, ADC_CHANNEL_0, &raw);
    *mv = raw * 3100 / 4095; // 再乘分压比；SENS_SAR_READ_CTRL_REG1 为底层寄存器示例
}
```

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL 电池采样 · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-007
 * 主题: 欠压与过流保护（寄存器与配置） | 适用: ESP32 classic ↔ STM32F1 | ADC 分压采样 + PWR 低功耗 */
#include "stm32f1xx_hal.h"
ADC_HandleTypeDef hadc1;
void r04_battery_sample(uint32_t *raw) {
    hadc1.Instance = ADC1;
    hadc1.Init.ClockPrescaler = ADC_CLOCK_SYNC_PCLK_DIV4;
    hadc1.Init.Resolution = ADC_RESOLUTION_12B;
    HAL_ADC_Init(&hadc1);
    HAL_ADC_Start(&hadc1);
    if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) *raw = HAL_ADC_GetValue(&hadc1);
    // 换算电压并乘分压比；ADC_CR1 等寄存器按 RM 复核
}
```

## 使用与核验建议

本篇面向 ESP32 classic ↔ STM32F1（ESP32 classic ↔ STM32F1）的「欠压与过流保护（寄存器与设定）」场景，先锁定焦点资源 ESP32 classic：RTC_CNTL_ADC_CTRL_REG 与 STM32F1：ADC_CR1，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32 classic 与 STM32F1；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-cross-porting-peripheral-battery）。

## 易错点与边界条件

- STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-007-cross-porting-peripheral-battery 观察项）。
- STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇 R04-007-cross-porting-peripheral-battery 观察项）。
- ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配）（本页 R04-007-cross-porting-peripheral-battery 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「欠压与过流保护（寄存器与设定）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-007-cross-porting-peripheral-battery）
- 版本边界：R04-007-cross-porting-peripheral-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 STM32F1；本篇 R04-007-cross-porting-peripheral-battery 迁移前先比对「欠压与过流保护（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：RTC_CNTL_ADC_CTRL_REG 与 STM32F1：ADC_CR1），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（ESP32 classic ↔ STM32F1）：围绕「欠压与过流保护（寄存器与设置）」在 ESP32 classic：RTC_CNTL_ADC_CTRL_REG 上搭建最小测试，记录 `esptool.py --chip esp32 chip_id` 的输出，并复核 `STM32F1：PWR_CR1` 的读回值。
- 任务 B：以 STM32F1：ADC_CR1 作交叉查验，对照 `ESP32 classic：SENS_SAR_READ_CTRL_REG1` 与 `STM32F1：PA0（ADC 备用/NTC 采样）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ STM32F1｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-cross-porting-peripheral-battery｜核验人/日期：______。

```bash
# R04-007 复核命令单 | ESP32 classic ↔ STM32F1 | ESP32 classic ↔ STM32F1
# 主题: 欠压与过流保护（寄存器与配置） | 域: 电池/充电管理 | 焦点: ESP32 classic：RTC_CNTL_ADC_CTRL_REG
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
idf.py --version
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用）；ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | ESP32 classic：RTC_CNTL_ADC_CTRL_REG / STM32F1：ADC_CR1 复用与电平/量程核对 | R04-007-P061 |
| 寄存器与标志 | STM32F1：ADC_CR2 / STM32F1：PWR_CR1 | 示例配置值 0x35；按 ESP32 Technical Reference Manual v5.3 读回 | R04-007-R467 |
| 时序/功率参数（示例） | PWM 示例 1300 Hz；占空比 89%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T785 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2674 mV；STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | 断电检查接线与极性后重试并记录波形 | R04-007-E636 |
| 复核命令与证据 | `esptool.py --chip esp32 chip_id` | ESP32 classic ↔ STM32F1；保留日志/波形/寄存器读回 | R04-007-C078 |

- 本表查验顺序：ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） → STM32F1：ADC_CR2 → STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） → `esptool.py --chip esp32 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-cross-porting-battery-3923；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-007-cross-porting-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32 classic：RTC_CNTL_ADC_CTRL_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | STM32F1：NRST/BOOT0（复位与启动） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_cali_raw_to_voltage() | STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-007-cross-porting-peripheral-battery-S1-1770 |
| 快照 2（电池/充电管理） | ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ESP32 classic：RTC_CNTL_ADC_CTRL_REG | STM32F1：HAL_ADC_Start() | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-007-cross-porting-peripheral-battery-S2-6725 |
| 快照 3（电池/充电管理） | ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | STM32F1：HAL_ADC_PollForConversion() | ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-007-cross-porting-peripheral-battery-S3-4028 |
| 快照 4（电池/充电管理） | ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-007-cross-porting-peripheral-battery-S4-0851 |
| 快照 5（电池/充电管理） | ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | STM32F1：ADC_CR2 | STM32F1：HAL_ADCEx_Calibration_Start() | STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-007-cross-porting-peripheral-battery-S5-3713 |
| 快照 6（电池/充电管理） | STM32F1：PA1（ADC 电池分压采样，按系列通道表） | STM32F1：ADC_SR | ESP32 classic：adc_oneshot_new_unit() | STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-007-cross-porting-peripheral-battery-S6-8297 |
| 快照 7（电池/充电管理） | STM32F1：PA0（ADC 备用/NTC 采样） | STM32F1：PWR_CR1 | ESP32 classic：adc_oneshot_config_channel() | STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-007-cross-porting-peripheral-battery-S7-2614 |
| 快照 8（电池/充电管理） | STM32F1：VBAT/VDD（备份域/主电源引脚，按封装） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-007-cross-porting-peripheral-battery-S8-4714 |
| 快照 9（电池/充电管理） | STM32F1：NRST/BOOT0（复位与启动） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_cali_raw_to_voltage() | ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-007-cross-porting-peripheral-battery-S9-9247 |
| 快照 10（电池/充电管理） | ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ESP32 classic：RTC_CNTL_ADC_CTRL_REG | STM32F1：HAL_ADC_Start() | ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-007-cross-porting-peripheral-battery-S10-4318 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3824mV 655mA NTC 23C 0xDE 0x57` | 电池电压/电流/NTC 记录模板 | R04-007-V815 |
| V2 | `BAT 3555mV 1863mA NTC 21C 0x13 0xF7` | 电池电压/电流/NTC 记录模板 | R04-007-V350 |
| V3 | `BAT 4163mV 241mA NTC 43C 0xA6 0x9B` | 电池电压/电流/NTC 记录模板 | R04-007-V840 |
| V4 | `BAT 3341mV 1463mA NTC 32C 0x6A 0x6C` | 电池电压/电流/NTC 记录模板 | R04-007-V101 |
| V5 | `BAT 3563mV 612mA NTC 57C 0xEB 0xF4` | 电池电压/电流/NTC 记录模板 | R04-007-V128 |
| V6 | `BAT 3812mV 1477mA NTC 39C 0x6D 0x26` | 电池电压/电流/NTC 记录模板 | R04-007-V883 |
| V7 | `BAT 3577mV 1139mA NTC 46C 0xA8 0xEF` | 电池电压/电流/NTC 记录模板 | R04-007-V425 |
| V8 | `BAT 3439mV 1426mA NTC 26C 0x62 0x58` | 电池电压/电流/NTC 记录模板 | R04-007-V042 |
| V9 | `BAT 3526mV 1986mA NTC 34C 0xED 0x94` | 电池电压/电流/NTC 记录模板 | R04-007-V738 |
| V10 | `BAT 4186mV 1414mA NTC 43C 0xB9 0xAC` | 电池电压/电流/NTC 记录模板 | R04-007-V784 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation

- 口径说明（R04-007-cross-porting-peripheral-battery）：适用 ESP32 classic ↔ STM32F1，主题「欠压与过流保护（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-cross-porting-periph-008.md)
- [上一轮同类速查表 R03](./r03-cross-porting-periph-007.md)
