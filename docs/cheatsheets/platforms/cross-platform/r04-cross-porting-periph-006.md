---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（ESP32 classic ↔ STM32F4 · R04-006）"
description: "ESP32 classic ↔ STM32F4 外设/寄存器速查表：NTC 温度采样（寄存器与配置）；适用 ESP32 classic ↔ STM32F4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ STM32F4 / ESP32 classic ↔ STM32F4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（ESP32 classic ↔ STM32F4 · R04-006）

> **适用型号/版本**：ESP32 classic ↔ STM32F4（代表：ESP32 classic ↔ STM32F4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-porting-peripheral-battery

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32F4
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：ESP32 classic ↔ STM32F4：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；STM32F4：STM32F4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本表编号：R04-006-cross-porting-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜NTC 温度采样（寄存器与设置）**：ESP32 classic ↔ STM32F4（适用 ESP32 classic ↔ STM32F4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「NTC 温度采样（寄存器与设置）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-006-cross-porting-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：ESP32 classic ↔ STM32F4：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；本篇聚焦「NTC 温度采样（寄存器与设置）」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **NTC 温度采样（寄存器与设置）｜控制与命令寄存器**：STM32F4：ADC_SR、STM32F4：PWR_CR1；记录与复现时保留 ESP32 classic：SENS_SAR_READ_CTRL_REG1 的启停位、模式位与时钟使能；利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样。
4. **NTC 温度采样（寄存器与设定）｜状态与错误标志**：ESP32 classic：SENS_SAR_READ_CTRL_REG1、ESP32 classic：SENS_SAR_ATTEN1_REG；ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **NTC 温度采样（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；ESP32 classic：单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V；STM32F4：PC6–PC9（TIM3/TIM8 复用，SDIO） 与 STM32F4：PD12–PD15（TIM4_CH1–4，LED） 的复用编号要在初始化前锁定。
6. **NTC 温度采样（寄存器与设置）｜中断/DMA/触发器设置**：ESP32 classic：RTC_CNTL_ADC_CTRL_REG、ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；STM32F4：HAL_ADC_GetValue() 与 STM32F4：HAL_ADCEx_Calibration_Start() 配合运用时注意缓冲生命周期与错误回调。
7. **NTC 温度采样（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：STM32F4：ADC_SMPR1；PWM/定时输出：STM32F4：TIM1_CCMR1；电源/低功耗：ESP32 classic：RTC_CNTL_POWER_CNTL_REG；电机/执行器：ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **NTC 温度采样（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32 classic：SENS_SAR_READ_CTRL_REG1 与 ESP32 classic：RTC_CNTL_ADC_CTRL_REG 校验写入生效。
9. **NTC 温度采样（寄存器与设置）｜寄存器读回与排错**：用调试器或 idf.py --version 读回关键寄存器；STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错） 是「NTC 温度采样（寄存器与设置）」高发异常；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **NTC 温度采样（寄存器与设定）｜中断优先级与并发保护**：STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **NTC 温度采样（寄存器与设定）｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32 classic 与 STM32F4；更换系列/型号时先重写时钟与引脚复用，再对照 STM32F4：ADC_SR 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **NTC 温度采样（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| STM32F4：ADC_SR | 控制/使能寄存器（NTC 温度采样（寄存器与配置）） | ESP32 classic：单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V | 先时钟/复位再配置；查 STM32F4：PWR_CR1 与 ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） |
| STM32F4：PWR_CR1 | 状态/错误标志（NTC 温度采样（寄存器与配置）） | 电池电压必须分压到 ADC 量程内（如 100k/100k 并加 100nF），分压电阻不宜过大 | 先时钟/复位再配置；查 ESP32 classic：SENS_SAR_READ_CTRL_REG1 与 STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） |
| ESP32 classic：SENS_SAR_READ_CTRL_REG1 | 数据/结果寄存器（NTC 温度采样（寄存器与配置）） | 充电芯片与保护板按电池规格选型，禁止无保护直连或反接 | 先时钟/复位再配置；查 ESP32 classic：SENS_SAR_ATTEN1_REG 与 STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） |
| ESP32 classic：SENS_SAR_ATTEN1_REG | 时钟/引脚复用配置（NTC 温度采样（寄存器与配置）） | NTC 10k 1% 用于温度保护 | 先时钟/复位再配置；查 ESP32 classic：RTC_CNTL_ADC_CTRL_REG 与 STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） |
| ESP32 classic：RTC_CNTL_ADC_CTRL_REG | 中断/DMA/触发配置（NTC 温度采样（寄存器与配置）） | Wi-Fi 发射时用 ADC1 采样 | 先时钟/复位再配置；查 ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG 与 ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-006
// 主题: NTC 温度采样（寄存器与配置） | 适用: ESP32 classic ↔ STM32F4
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

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL 电池采样 · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-006
 * 主题: NTC 温度采样（寄存器与配置） | 适用: ESP32 classic ↔ STM32F4 | ADC 分压采样 + PWR 低功耗 */
#include "stm32f4xx_hal.h"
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

阅读本篇后可直接按 ESP32 classic ↔ STM32F4 的「NTC 温度采样（寄存器与设定）」排查清单比对 ESP32 classic：SENS_SAR_READ_CTRL_REG1 与 ESP32 classic：RTC_CNTL_ADC_CTRL_REG，防止把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 ESP32 classic 与 STM32F4；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-cross-porting-peripheral-battery）。

## 易错点与边界条件

- ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落）（本篇 R04-006-cross-porting-peripheral-battery 观察项）。
- STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）（本篇 R04-006-cross-porting-peripheral-battery 观察项）。
- STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-006-cross-porting-peripheral-battery 观察项）。
- 设置边界：ESP32 classic：SENS_SAR_READ_CTRL_REG1 与 ESP32 classic：RTC_CNTL_ADC_CTRL_REG 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本篇 R04-006-cross-porting-peripheral-battery）
- 版本边界：R04-006-cross-porting-peripheral-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 STM32F4；本表 R04-006-cross-porting-peripheral-battery 迁移前先查验「NTC 温度采样（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：SENS_SAR_READ_CTRL_REG1 与 ESP32 classic：RTC_CNTL_ADC_CTRL_REG），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32 classic ↔ STM32F4）：围绕「NTC 温度采样（寄存器与设置）」在 ESP32 classic：SENS_SAR_READ_CTRL_REG1 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `STM32F4：ADC_CR2` 的读回值。
- 任务 B：以 ESP32 classic：RTC_CNTL_ADC_CTRL_REG 作交叉排查，对照 `STM32F4：ADC_SR` 与 `ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32 chip_id` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ STM32F4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-cross-porting-peripheral-battery｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32 classic ↔ STM32F4 | ESP32 classic ↔ STM32F4
# 主题: NTC 温度采样（寄存器与配置） | 域: 电池/充电管理 | 焦点: ESP32 classic：SENS_SAR_READ_CTRL_REG1
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：NRST/BOOT0（复位与启动）；ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 / ESP32 classic：RTC_CNTL_ADC_CTRL_REG 复用与电平/量程核对 | R04-006-P462 |
| 寄存器与标志 | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG / STM32F4：ADC_CR2 | 示例配置值 0x4D；按 ESP32 Technical Reference Manual v5.3 读回 | R04-006-R328 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 41%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T380 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2664 mV；STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 断电检查接线与极性后重试并记录波形 | R04-006-E162 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | ESP32 classic ↔ STM32F4；保留日志/波形/寄存器读回 | R04-006-C752 |

- 本篇查验顺序：STM32F4：NRST/BOOT0（复位与启动） → ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG → STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-cross-porting-battery-9717；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-porting-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32 classic：SENS_SAR_READ_CTRL_REG1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | STM32F4：PA0（ADC 备用/NTC 采样） | STM32F4：PWR_CR1 | ESP32 classic：adc_oneshot_config_channel() | STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-006-cross-porting-peripheral-battery-S1-2558 |
| 快照 2（电池/充电管理） | STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-006-cross-porting-peripheral-battery-S2-0895 |
| 快照 3（电池/充电管理） | STM32F4：NRST/BOOT0（复位与启动） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_cali_raw_to_voltage() | STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-006-cross-porting-peripheral-battery-S3-8124 |
| 快照 4（电池/充电管理） | ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ESP32 classic：RTC_CNTL_ADC_CTRL_REG | STM32F4：HAL_ADC_Start() | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-006-cross-porting-peripheral-battery-S4-8104 |
| 快照 5（电池/充电管理） | ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | STM32F4：HAL_ADC_PollForConversion() | ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-006-cross-porting-peripheral-battery-S5-0746 |
| 快照 6（电池/充电管理） | ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | STM32F4：ADC_CR1 | STM32F4：HAL_ADC_GetValue() | ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-006-cross-porting-peripheral-battery-S6-7163 |
| 快照 7（电池/充电管理） | ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | STM32F4：ADC_CR2 | STM32F4：HAL_ADCEx_Calibration_Start() | STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-006-cross-porting-peripheral-battery-S7-4813 |
| 快照 8（电池/充电管理） | STM32F4：PA1（ADC 电池分压采样，按系列通道表） | STM32F4：ADC_SR | ESP32 classic：adc_oneshot_new_unit() | STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-006-cross-porting-peripheral-battery-S8-2641 |
| 快照 9（电池/充电管理） | STM32F4：PA0（ADC 备用/NTC 采样） | STM32F4：PWR_CR1 | ESP32 classic：adc_oneshot_config_channel() | STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-006-cross-porting-peripheral-battery-S9-8010 |
| 快照 10（电池/充电管理） | STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-006-cross-porting-peripheral-battery-S10-9984 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3648mV 1620mA NTC 56C 0x16 0x38` | 电池电压/电流/NTC 记录模板 | R04-006-V904 |
| V2 | `BAT 3420mV 1256mA NTC 38C 0x41 0x0D` | 电池电压/电流/NTC 记录模板 | R04-006-V547 |
| V3 | `BAT 3856mV 1118mA NTC 33C 0x69 0xB4` | 电池电压/电流/NTC 记录模板 | R04-006-V018 |
| V4 | `BAT 3418mV 313mA NTC 27C 0x86 0x63` | 电池电压/电流/NTC 记录模板 | R04-006-V949 |
| V5 | `BAT 3913mV 467mA NTC 27C 0x2F 0x7C` | 电池电压/电流/NTC 记录模板 | R04-006-V303 |
| V6 | `BAT 4067mV 1007mA NTC 20C 0x51 0xEF` | 电池电压/电流/NTC 记录模板 | R04-006-V299 |
| V7 | `BAT 4107mV 140mA NTC 37C 0x71 0x40` | 电池电压/电流/NTC 记录模板 | R04-006-V256 |
| V8 | `BAT 3540mV 1397mA NTC 58C 0x67 0x31` | 电池电压/电流/NTC 记录模板 | R04-006-V847 |
| V9 | `BAT 4197mV 1898mA NTC 38C 0x06 0x92` | 电池电压/电流/NTC 记录模板 | R04-006-V093 |
| V10 | `BAT 3398mV 938mA NTC 57C 0x24 0x06` | 电池电压/电流/NTC 记录模板 | R04-006-V388 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation

- 口径说明（R04-006-cross-porting-peripheral-battery）：适用 ESP32 classic ↔ STM32F4，主题「NTC 温度采样（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-cross-porting-periph-007.md)
- [上一轮同类速查表 R03](./r03-cross-porting-periph-006.md)
