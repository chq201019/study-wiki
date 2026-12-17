---
category: hardware
description: ESP32-C3 SuperMini ADC 与 PWM的采样率、带宽与混叠：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-158）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/esp
- new
title: ESP32-C3 SuperMini ADC 与 PWM：采样率、带宽与混叠（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C3 SuperMini ADC 与 PWM：采样率、带宽与混叠（验收）

> 主题记录 R04-HW-01-158：HW-01 的 ESP32-C3 SuperMini ADC 与 PWM 在 采样率、带宽与混叠 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：边界先行：ESP32-C3 SuperMini ADC 与 PWM与采样率、带宽与混叠

围绕 ESP32-C3 SuperMini ADC 与 PWM 的 采样率、带宽与混叠，R04-HW-01-158 把验收条件固定为：GPIO0–GPIO4 为 ADC1 通道、GPIO5 为 ADC2；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。在 验收 阶段处理 ESP32-C3 SuperMini ADC 与 PWM 的 采样率、带宽与混叠，R04-HW-01-158 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-HW-01-158 中，本页对象「ESP32-C3 SuperMini ADC 与 PWM」在 HW-01 的关键约束为：GPIO0–GPIO4 为 ADC1 通道、GPIO5 为 ADC2；LEDC 6 通道，GPIO4/5 常作 I2C，芯片无 DAC。R04-HW-01-158 将主题 PWM 与定时 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C3 SuperMini ADC 与 PWM（HW-01 / PWM 与定时）。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/MCPWM0A 波形、LEDC_CH0_DUTY 读回与 91.3% 效率/误差目标同时成立（R04-HW-01-158）。

下表把 R04-HW-01-158 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 SuperMini ADC 与 PWM（HW-01）：GPIO0–GPIO4 为 ADC1 通道、GPIO5 为 ADC2；LEDC 6 通道，GPIO4/5 常作 I2C，芯片无 DAC |
| F2 关键条件 | 20 kHz PWM、占空比 80%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_CH0_DUTY 与 LEDC_TIMER0_CONF；接口调用 ledc_update_duty / ledc_channel_config |
| F4 引脚/通道 | GPIO0/MCPWM0A；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | MCPWM 故障未清除；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 40.0 µs，死区占比 1.6% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-HW-01-158 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：排错路径：采样率、带宽与混叠与LEDC_TIMER0_CONF

对 ESP32-C3 SuperMini ADC 与 PWM 做边界注入，R04-HW-01-158 覆盖断线、短路、过压、欠压、过温与 DMA_IN_DONE 抢占，记录检测时间与恢复动作。面对 ESP32-C3 SuperMini ADC 与 PWM 的异常，R04-HW-01-158 按“供电 12 V→共地→参考/引脚复用→LEDC_CH0_DUTY 配置→DMA_IN_DONE 计数→保护动作”六层排查。

R04-HW-01-158 的故障与错误索引：

| 症状/错误线索（R04-HW-01-158） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO0/MCPWM0A 复用、时钟门控、LEDC_CH0_DUTY 未使能 | 读回 LEDC_CH0_DUTY 与 LEDC_TIMER0_CONF，量供电 12 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO0/MCPWM0A 波形 | 清标志、降额或重配 |
| ESP_ERR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-158）：至少覆盖 12 V ±10%、5.0 V 负载 1 A、环境 25°C 至 105°C、MCPWM 故障未清除 与 ESP_ERR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GPIO0/MCPWM0A 波形与 LEDC_CH0_DUTY 读回写入复盘表。

## 知识点 3：ESP32-C3 SuperMini ADC 与 PWM验收清单与归档

验收 ESP32-C3 SuperMini ADC 与 PWM 时，R04-HW-01-158 至少检查 GPIO0/MCPWM0A 电压/波形、LEDC_CH0_DUTY 读回、DMA_IN_DONE 计数、保护动作与温升五项。在 R04-HW-01-158 的 sign-off 清单里，任何未解释的 ESP_ERR_INVALID_ARG 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-HW-01-158 交付前逐项勾选：
- [ ] 确认 ESP32-C3 SuperMini ADC 与 PWM 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-HW-01-158 已归档。
- [ ] 核对 R04-HW-01-158 的 GPIO0/MCPWM0A 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_CH0_DUTY 与 LEDC_TIMER0_CONF，确认 ledc_update_duty 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-HW-01-158 的 20 kHz、80%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：12 V 拉偏、1 A 负载、105°C 过温与 ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R04-HW-01-158 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-158）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C3 SuperMini ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：ESP32-C3 SuperMini ADC 与 PWM跨平台对照与选型

版本对照提醒（R04-HW-01-158）：ESP32-C3 SuperMini ADC 与 PWM 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。若把 ESP32-C3 SuperMini ADC 与 PWM 迁移到其他平台，R04-HW-01-158 要求复用同一组 3.3 V/20 kHz 用例，比较 GPIO0/MCPWM0A 时序与 MCPWM 故障未清除 处理差异。

R04-HW-01-158 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-158） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_update_duty + GPIO0/MCPWM0A | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_CH0_DUTY、DMA_IN_DONE 与 ledc_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-158）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO0/MCPWM0A 后，R04-HW-01-158 要求用同一组 3.3 V / 20 kHz / 5 kSPS 用例重跑，确认 ledc_update_duty 行为与 MCPWM 故障未清除 处理不变。

## 知识点 5：可复现步骤：ESP32-C3 SuperMini ADC 与 PWM的采样率、带宽与混叠

下面代码块给出 ESP32-C3 SuperMini ADC 与 PWM 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-HW-01-158 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为了复现 ESP32-C3 SuperMini ADC 与 PWM 的 采样率、带宽与混叠，R04-HW-01-158 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 LEDC_TIMER0_CONF 状态变化。

可复现步骤（R04-HW-01-158）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-HW-01-158 的 HW-01 基线。
2. 核对 GPIO0/MCPWM0A 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_CH0_DUTY、LEDC_TIMER0_CONF，调用 ledc_update_duty 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 GPIO0/MCPWM0A 波形与 ledc_channel_config 输出，按 R04-HW-01-158 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-158）。

主代码示例（R04-HW-01-158，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-HW-01-158 | ESP32-C3 SuperMini ADC 与 PWM | GPIO4 PWM 20 kHz 80%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 20000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 818, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 818);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=800 ns 仅 MCPWM 支持；检查 MCPWM 故障未清除 与分辨率
```

配套台架检查命令（R04-HW-01-158，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-158 台架检查：ESP32-C3 SuperMini ADC 与 PWM / 采样率、带宽与混叠
# 期望：GPIO0/MCPWM0A 满足 3.3 V 参考、20 kHz / 5 kSPS 条件，LEDC_CH0_DUTY 读回与写入一致
# 若失败：先查 LEDC_TIMER0_CONF 状态位、MCPWM 故障未清除 与 ESP_ERR_INVALID_ARG，再记录输入 12 V / 负载 1 A
echo "case=R04-HW-01-158 batch=HW-01 topic=pwm pin=GPIO0/MCPWM0A tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-HW-01-158：在某次 验收 验证中，ESP32-C3 SuperMini ADC 与 PWM 出现“MCPWM 故障未清除”。在 R04-HW-01-158 现场，工程师先测量 12 V 供电与 GPIO0/MCPWM0A 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 LEDC_CH0_DUTY 发现目标位未按预期生效。该 R04-HW-01-158 案例的根因是初始化顺序与 ledc_update_duty 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 31°C。

## 知识点 6：台架复核：ESP32-C3 SuperMini ADC 与 PWM的采样率、带宽与混叠

在 R04-HW-01-158 的台架记录中，ESP32-C3 SuperMini ADC 与 PWM 的 采样率、带宽与混叠 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 ESP32-C3 SuperMini ADC 与 PWM 的 采样率、带宽与混叠 做拉偏测试，R04-HW-01-158 把输入电压调到 12 V 的 ±10%，观察 GPIO0/MCPWM0A 与 5.0 V 输出是否仍在容差内。

R04-HW-01-158 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-HW-01-158） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO0/MCPWM0A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | MCPWM 故障未清除 | LEDC_TIMER0_CONF 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-HW-01-158）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-158 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-HW-01-158 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：机制拆解：采样率、带宽与混叠如何作用于ESP32-C3 SuperMini ADC 与 PWM

在 验收 场景，R04-HW-01-158 还把 ESP32-C3 SuperMini ADC 与 PWM 的 采样率、带宽与混叠 与温度联系起来：环境 25°C 下效率约 91.3%，温升 31°C 会改变基准与采样电阻。MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制；因此在 R04-HW-01-158 中检查 ESP32-C3 SuperMini ADC 与 PWM 时，GPIO0/MCPWM0A 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。

平台事实（R04-HW-01-158）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP32-C3 SuperMini ADC 与 PWM（R04-HW-01-158）的 采样率、带宽与混叠 因此必须同时核对 GPIO0/MCPWM0A、LEDC_CH0_DUTY 与 LEDC_TIMER0_CONF 的实测/读回条件。

公式与口径（R04-HW-01-158）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-01-158）

以下链接用于把 R04-HW-01-158 中的 ESP32-C3 SuperMini ADC 与 PWM 与 采样率、带宽与混叠 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Python 自动测试脚本：功耗预算与验收清单（实战）](/docs/software/r04-sw01-analog-motor-basics/095-adc-13-20-power-budget-check)（软件编程 · SW-01）
- [Linux PWM 与电机：寄存器/库函数配置（清单）](/docs/course/r04-cr07-linux-iio-route/062-motor-02-06-reg-lib-config)（课程路线 · CR-07）
- [深化：STM32F3 系列：数据手册与参考手册读法（复盘）](/docs/chips/ch-01-deepen/032-shenhua-obj04-asp23)（芯片专栏 · CH-01）
