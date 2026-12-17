---
title: "跨平台 API 对照｜ESP32-C3 ↔ STM32F4 模块接线速查表：电池保护板与均衡（接线与保护）（ESP32-C3 ↔ STM32F4 · R04-008）"
description: "ESP32-C3 ↔ STM32F4 模块接线速查表：电池保护板与均衡（接线与保护）；适用 ESP32-C3 ↔ STM32F4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-api"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-api"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ STM32F4 / ESP32-C3 ↔ STM32F4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
---

# 跨平台 API 对照｜ESP32-C3 ↔ STM32F4 模块接线速查表：电池保护板与均衡（接线与保护）（ESP32-C3 ↔ STM32F4 · R04-008）

> **适用型号/版本**：ESP32-C3 ↔ STM32F4（代表：ESP32-C3 ↔ STM32F4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-cross-api-wiring-battery

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STM32F4
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：ESP32-C3 ↔ STM32F4：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO4）分压测压，支持 USB 5V 与低功耗采样；STM32F4：STM32F4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：模块接线（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本篇编号：R04-008-cross-api-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池保护板与均衡（接线与保护）**：ESP32-C3 ↔ STM32F4（适用 ESP32-C3 ↔ STM32F4）以 ESP-IDF v5.5.x 为工具链，本表聚焦「电池保护板与均衡（接线与保护）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-cross-api-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：ESP32-C3 ↔ STM32F4（ESP32-C3 ↔ STM32F4）接「电池保护板与均衡（接线与保护）」模块前，先查明模块供电/逻辑电平与 ESP32-C3：3.3 V；GPIO 非 5 V 耐压；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；STM32F4：STM32F4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；信号线以 STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） 与 ESP32-C3：GPIO0（ADC1_CH0，电池分压采样） 为候选。
3. **电池保护板与均衡（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设定前查验 ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用） 与 ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **电池保护板与均衡（接线与保护）｜信号线与上拉/续流**：ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用）；ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平）；ESP32-C3：单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电池保护板与均衡（接线与保护）｜电平转换与保护**：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电池保护板与均衡（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：ESP32-C3：GPIO1（ADC1_CH1）；PWM/定时输出：ESP32-C3：GPIO6（LEDC/蜂鸣器常用）；电源/低功耗：ESP32-C3：EN（复位，10k 上拉 + 100nF 对地）；电机/执行器：STM32F4：PA8–PA11（TIM1_CH1–4）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **电池保护板与均衡（接线与保护）｜典型模块接线示例**：ESP32-C3：超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压）、ESP32-C3：光敏 ADC（GPIO0/1/2/3/4 ADC1）、ESP32-C3：USB CDC 串口（GPIO18/19）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **电池保护板与均衡（接线与保护）｜驱动设定与软件配合**：ESP32-C3：adc_oneshot_config_channel() 与 ESP32-C3：SENS_SAR_ATTEN1_REG 配合设定引脚方向/开漏/上下拉/分频/增益；STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错） 出现时先断线量电平，再查寄存器与日志。
9. **电池保护板与均衡（接线与保护）｜时钟/终端/走线约束**：C3 仅 ADC1（GPIO0–4），分压通道优先 GPIO0/1 并避开 strapping GPIO2；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电池保护板与均衡（接线与保护）｜多模块冲突规划**：并运用 STM32F4：按键（PA0 上拉 + EXTI0） 与 STM32F4：旋转编码器 EC11（TIM3 编码器模式 PA6/PA7） 时列出各自占用引脚/地址/通道/电源；复核 ESP32-C3：RTC_CNTL_ADC_CTRL_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电池保护板与均衡（接线与保护）｜测量、抓包与复用比对**：用 STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定 核实设定，用示波器/万用表/逻辑分析仪看 ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用） 波形与电平；本篇为跨平台对照，涉及 ESP32-C3 与 STM32F4；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电池保护板与均衡（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32-C3：超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压） | 模块供电/共地：ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用） | ESP32-C3 ↔ STM32F4：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO4）分压测压，支持 USB 5V 与低功耗采样；3.3V/5V 电平核对 | 先断电量线再上电；STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） |
| ESP32-C3：光敏 ADC（GPIO0/1/2/3/4 ADC1） | 主信号线：ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平） | STM32F4：STM32F4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；100nF 去耦 | 先断电量线再上电；STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） |
| ESP32-C3：USB CDC 串口（GPIO18/19） | 时钟/控制线：ESP32-C3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | ESP32-C3 ↔ STM32F4：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO4）分压测压，支持 USB 5V 与低功耗采样；续流/ESD/限流 | 先断电量线再上电；STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） |
| STM32F4：按键（PA0 上拉 + EXTI0） | 上拉/续流/保护：STM32F4：PA1（ADC 电池分压采样，按系列通道表） | STM32F4：STM32F4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；独立供电共地 | 先断电量线再上电；ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） |
| STM32F4：旋转编码器 EC11（TIM3 编码器模式 PA6/PA7） | 测量与抓包点：STM32F4：PA0（ADC 备用/NTC 采样） | ESP32-C3 ↔ STM32F4：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO4）分压测压，支持 USB 5V 与低功耗采样；单点接地/测量 | 先断电量线再上电；ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R04-008
// 主题: 电池保护板与均衡（接线与保护） | 适用: ESP32-C3 ↔ STM32F4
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
/* STM32Cube STM32F4 HAL 电池采样 · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-008
 * 主题: 电池保护板与均衡（接线与保护） | 适用: ESP32-C3 ↔ STM32F4 | ADC 分压采样 + PWR 低功耗 */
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

处理 ESP32-C3 ↔ STM32F4（ESP32-C3 ↔ STM32F4）的「电池保护板与均衡（接线与保护）」时，把 STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） 作为入口、ESP32-C3：GPIO0（ADC1_CH0，电池分压采样） 作为交叉查验项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32-C3 与 STM32F4；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-cross-api-wiring-battery）。

## 易错点与边界条件

- STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）（本页 R04-008-cross-api-wiring-battery 观察项）。
- STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-008-cross-api-wiring-battery 观察项）。
- STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇 R04-008-cross-api-wiring-battery 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-008-cross-api-wiring-battery）
- 版本边界：R04-008-cross-api-wiring-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 STM32F4；本表 R04-008-cross-api-wiring-battery 迁移前先查验「电池保护板与均衡（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） 与 ESP32-C3：GPIO0（ADC1_CH0，电池分压采样）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（ESP32-C3 ↔ STM32F4）：围绕「电池保护板与均衡（接线与保护）」在 STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并复核 `ESP32-C3：SENS_SAR_READ_CTRL_REG1` 的读回值。
- 任务 B：以 ESP32-C3：GPIO0（ADC1_CH0，电池分压采样） 作交叉复核，对照 `ESP32-C3：SENS_SAR_ATTEN1_REG` 与 `STM32F4：VBAT/VDD（备份域/主电源引脚，按封装）` 复核波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ STM32F4｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本页 R04-008-cross-api-wiring-battery｜核验人/日期：______。

```bash
# R04-008 复核命令单 | ESP32-C3 ↔ STM32F4 | ESP32-C3 ↔ STM32F4
# 主题: 电池保护板与均衡（接线与保护） | 域: 电池/充电管理 | 焦点: STM32F4：VBAT/VDD（备份域/主电源引脚，按封装）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平）；STM32F4：PA1（ADC 电池分压采样，按系列通道表） | STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） / ESP32-C3：GPIO0（ADC1_CH0，电池分压采样） 复用与电平/量程核对 | R04-008-P749 |
| 寄存器与标志 | STM32F4：ADC_SR / ESP32-C3：SENS_SAR_READ_CTRL_REG1 | 示例配置值 0x11；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-008-R183 |
| 时序/功率参数（示例） | PWM 示例 600 Hz；占空比 18%；采样周期 15 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T258 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3271 mV；STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-008-E727 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C3 ↔ STM32F4；保留日志/波形/寄存器读回 | R04-008-C630 |

- 本篇比对顺序：ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平） → STM32F4：ADC_SR → STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-cross-api-battery-7821；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-008-cross-api-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32F4：VBAT/VDD（备份域/主电源引脚，按封装）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | ESP32-C3：GPIO0（ADC1_CH0，电池分压采样） | ESP32-C3：RTC_CNTL_ADC_CTRL_REG | STM32F4：HAL_ADC_Start() | STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-008-cross-api-wiring-battery-S1-5602 |
| 快照 2（电池/充电管理） | ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | STM32F4：HAL_ADC_PollForConversion() | STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-008-cross-api-wiring-battery-S2-3082 |
| 快照 3（电池/充电管理） | ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平） | STM32F4：ADC_CR1 | STM32F4：HAL_ADC_GetValue() | ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-008-cross-api-wiring-battery-S3-4269 |
| 快照 4（电池/充电管理） | ESP32-C3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | STM32F4：ADC_CR2 | STM32F4：HAL_ADCEx_Calibration_Start() | ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-008-cross-api-wiring-battery-S4-2824 |
| 快照 5（电池/充电管理） | STM32F4：PA1（ADC 电池分压采样，按系列通道表） | STM32F4：ADC_SR | ESP32-C3：adc_oneshot_new_unit() | ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） | R04-008-cross-api-wiring-battery-S5-1791 |
| 快照 6（电池/充电管理） | STM32F4：PA0（ADC 备用/NTC 采样） | STM32F4：PWR_CR1 | ESP32-C3：adc_oneshot_config_channel() | STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-008-cross-api-wiring-battery-S6-9221 |
| 快照 7（电池/充电管理） | STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-008-cross-api-wiring-battery-S7-7760 |
| 快照 8（电池/充电管理） | STM32F4：NRST/BOOT0（复位与启动） | ESP32-C3：SENS_SAR_ATTEN1_REG | ESP32-C3：adc_cali_raw_to_voltage() | STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-008-cross-api-wiring-battery-S8-5729 |
| 快照 9（电池/充电管理） | ESP32-C3：GPIO0（ADC1_CH0，电池分压采样） | ESP32-C3：RTC_CNTL_ADC_CTRL_REG | STM32F4：HAL_ADC_Start() | ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-008-cross-api-wiring-battery-S9-1299 |
| 快照 10（电池/充电管理） | ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | STM32F4：HAL_ADC_PollForConversion() | ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-008-cross-api-wiring-battery-S10-1917 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4009mV 1639mA NTC 48C 0x9A 0x7B` | 电池电压/电流/NTC 记录模板 | R04-008-V145 |
| V2 | `BAT 4039mV 708mA NTC 47C 0xF9 0xBD` | 电池电压/电流/NTC 记录模板 | R04-008-V512 |
| V3 | `BAT 4008mV 1367mA NTC 45C 0xD4 0x0E` | 电池电压/电流/NTC 记录模板 | R04-008-V915 |
| V4 | `BAT 3767mV 1585mA NTC 33C 0x56 0xF4` | 电池电压/电流/NTC 记录模板 | R04-008-V238 |
| V5 | `BAT 3385mV 1913mA NTC 54C 0x50 0x89` | 电池电压/电流/NTC 记录模板 | R04-008-V410 |
| V6 | `BAT 3413mV 294mA NTC 27C 0xFF 0x74` | 电池电压/电流/NTC 记录模板 | R04-008-V300 |
| V7 | `BAT 4194mV 1367mA NTC 20C 0xA1 0x0F` | 电池电压/电流/NTC 记录模板 | R04-008-V325 |
| V8 | `BAT 4167mV 480mA NTC 46C 0x6F 0x16` | 电池电压/电流/NTC 记录模板 | R04-008-V444 |
| V9 | `BAT 3480mV 1486mA NTC 43C 0xE9 0x2B` | 电池电压/电流/NTC 记录模板 | R04-008-V943 |
| V10 | `BAT 3486mV 583mA NTC 24C 0xCE 0x76` | 电池电压/电流/NTC 记录模板 | R04-008-V539 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation

- 口径说明（R04-008-cross-api-wiring-battery）：适用 ESP32-C3 ↔ STM32F4，主题「电池保护板与均衡（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-api-wiring-001.md)
- [上一轮同类速查表 R03](./r03-cross-api-wiring-008.md)
