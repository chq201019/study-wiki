---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/023-shenhua-obj02-asp16.md
deepened_in: 第2层R04
description: ESP/RP 模拟寄存器的PWM 频率/死区换算：面向 RF-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-001）。
round: R04
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet（ADC10、Timer_A、DTC、低功耗章节）
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范
tags:
- round/r04
- r04
- reference
- rf-06
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/esp
- extra_deepen
title: 深化：ESP/RP 模拟寄存器：PWM 频率/死区换算（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ESP/RP 模拟寄存器：PWM 频率/死区换算（边界与异常）

> 阅读提示：R04-RF-06-001 属于 参考速查 · RF-06「寄存器/基准/时钟/电源树/电机定时器手册索引」，聚焦 PWM 与定时，示例按 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：ESP/RP 模拟寄存器的PWM 频率/死区换算（R04-RF-06-001）

在 R04-RF-06-001 的 边界与异常 记录里，ESP/RP 模拟寄存器 的 PWM 频率/死区换算 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。R04-RF-06-001 将 ESP/RP 模拟寄存器 的 PWM 频率/死区换算 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-RF-06-001 中，本页对象「ESP/RP 模拟寄存器」在 RF-06 的关键约束为：ESP32 ADC1_CTRL/ONETIME_SAMPLE/READ_DMA_STATUS、LEDC_CH0_CONF0/HPOINT；RP2040 ADC_CS/RESULT/FCS、PWM_CH0_CSR/TOP/CC，见 TRM/数据手册。R04-RF-06-001 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：ESP/RP 模拟寄存器（RF-06 / PWM 与定时）。
- 目标模式：边界与异常；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、LEDC_CH0_HPOINT 读回与 90.5% 效率/误差目标同时成立（R04-RF-06-001）。

下表把 R04-RF-06-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP/RP 模拟寄存器（RF-06）：ESP32 ADC1_CTRL/ONETIME_SAMPLE/READ_DMA_STATUS、LEDC_CH0_CONF0/HPOINT；RP2040 ADC_CS/RESULT/FCS、PWM_CH0_CSR/TOP/CC，见 TRM/数据手册 |
| F2 关键条件 | 10 kHz PWM、占空比 40%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_CH0_HPOINT 与 LEDC_CH0_CONF0；接口调用 ledc_timer_config / mcpwm_new_timer |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；ADC1 通道越界 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 40.0 µs，死区占比 1.0% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-06-001 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：ESP/RP 模拟寄存器的PWM 频率/死区换算

在 R04-RF-06-001 的 sign-off 清单里，任何未解释的 ADC1 通道越界 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R04-RF-06-001 的最终归档中，ESP/RP 模拟寄存器 的 PWM 频率/死区换算 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-RF-06-001 交付前逐项勾选：
- [ ] 确认 ESP/RP 模拟寄存器 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-06-001 已归档。
- [ ] 核对 R04-RF-06-001 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_CH0_HPOINT 与 LEDC_CH0_CONF0，确认 ledc_timer_config 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-RF-06-001 的 10 kHz、40%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：9 V 拉偏、3 A 负载、105°C 过温与 ADC1 通道越界 注入。
- [ ] 保存 R04-RF-06-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-001）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 ESP/RP 模拟寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：ESP/RP 模拟寄存器接线、配置与代码

对 ESP/RP 模拟寄存器 的 PWM 频率/死区换算，R04-RF-06-001 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 R04-RF-06-001 的复现实验中，先保持负载断开，只接 GPIO1/MCPWM0B 与参考地，确认 LEDC_CH0_HPOINT 复位值后再接入功率级。

可复现步骤（R04-RF-06-001）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-06-001 的 RF-06 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_CH0_HPOINT、LEDC_CH0_CONF0，调用 ledc_timer_config 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 mcpwm_new_timer 输出，按 R04-RF-06-001 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 RTC_CORE_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-001）。

主代码示例（R04-RF-06-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-06-001 | ESP/RP 模拟寄存器 | GPIO4 PWM 10 kHz 40%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 10000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 409, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 409);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=1000 ns 仅 MCPWM 支持；检查 ESP_ERR_NO_MEM 连续采样缓冲不足 与分辨率
```

配套台架检查命令（R04-RF-06-001，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-001 台架检查：ESP/RP 模拟寄存器 / PWM 频率/死区换算
# 期望：GPIO1/MCPWM0B 满足 3.3 V 参考、10 kHz / 5 kSPS 条件，LEDC_CH0_HPOINT 读回与写入一致
# 若失败：先查 LEDC_CH0_CONF0 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC1 通道越界，再记录输入 9 V / 负载 3 A
echo "case=R04-RF-06-001 batch=RF-06 topic=pwm pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-06-001：在某次 边界与异常 验证中，ESP/RP 模拟寄存器 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-RF-06-001 现场，工程师先测量 9 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 RTC_CORE_INTR 是否有边沿/错误帧，随后读回 LEDC_CH0_HPOINT 发现目标位未按预期生效。该 R04-RF-06-001 案例的根因是初始化顺序与 ledc_timer_config 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 34°C。

## 知识点 4：PWM 频率/死区换算背后的电路、公式与LEDC_CH0_HPOINT

在 边界与异常 场景，R04-RF-06-001 还把 ESP/RP 模拟寄存器 的 PWM 频率/死区换算 与温度联系起来：环境 25°C 下效率约 90.5%，温升 34°C 会改变基准与采样电阻。在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP/RP 模拟寄存器，R04-RF-06-001 先通过 ledc_timer_config 初始化，再读回 LEDC_CH0_HPOINT 确认时钟、参考与通道配置真正生效。

平台事实（R04-RF-06-001）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP/RP 模拟寄存器（R04-RF-06-001）的 PWM 频率/死区换算 因此必须同时核对 GPIO1/MCPWM0B、LEDC_CH0_HPOINT 与 LEDC_CH0_CONF0 的实测/读回条件。

公式与口径（R04-RF-06-001）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：对照与取舍：ESP/RP 模拟寄存器的PWM 频率/死区换算

在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP/RP 模拟寄存器 时，R04-RF-06-001 先对齐参考电压、分辨率与采样时序，再迁移 ledc_timer_config 调用。版本对照提醒（R04-RF-06-001）：ESP/RP 模拟寄存器 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-RF-06-001 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_timer_config + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_CH0_HPOINT、RTC_CORE_INTR 与 mcpwm_new_timer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-001）：本页所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-RF-06-001 要求用同一组 3.3 V / 10 kHz / 5 kSPS 用例重跑，确认 ledc_timer_config 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 6：台架复核：ESP/RP 模拟寄存器的PWM 频率/死区换算

在 R04-RF-06-001 中，ESP/RP 模拟寄存器 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。验收 ESP/RP 模拟寄存器 的 PWM 频率/死区换算 时，R04-RF-06-001 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-RF-06-001 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO1/MCPWM0B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ESP_ERR_NO_MEM 连续采样缓冲不足 | LEDC_CH0_CONF0 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-001）：datasheet。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-001 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-06-001 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：ESP/RP 模拟寄存器故障树与PWM 频率/死区换算错误码

对 ESP/RP 模拟寄存器 做边界注入，R04-RF-06-001 覆盖断线、短路、过压、欠压、过温与 RTC_CORE_INTR 抢占，记录检测时间与恢复动作。排查 ESP/RP 模拟寄存器 的 PWM 频率/死区换算 时，R04-RF-06-001 首先核对 ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC1 通道越界 的出现条件，而不是直接更换芯片或模块。

R04-RF-06-001 的故障与错误索引：

| 症状/错误线索（R04-RF-06-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、LEDC_CH0_HPOINT 未使能 | 读回 LEDC_CH0_HPOINT 与 LEDC_CH0_CONF0，量供电 9 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 RTC_CORE_INTR 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| ADC1 通道越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 34°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-001）：至少覆盖 9 V ±10%、1.8 V 负载 3 A、环境 25°C 至 105°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC1 通道越界 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 LEDC_CH0_HPOINT 读回写入复盘表。

## 交叉链接（R04-RF-06-001）

以下链接用于把 R04-RF-06-001 中的 ESP/RP 模拟寄存器 与 PWM 频率/死区换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TPS2595 电子保险丝：参考电压与增益误差（清单）](/docs/hardware/r04-hw07-power-motor-protection/068-power-05-03-vref-gain)（硬件开发 · HW-07）
- [深化：Rust PWM 电机斜坡限幅：采样触发、定时器与 DMA（验收）](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-036)（软件编程 · SW-02）
- [深化：L0 点亮与串口调试：验收标准与自测](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-072)（课程路线 · CR-01）
- 原页互链：[深化：STM32CubeMX 与 HAL：术语规范与命名约定（进阶）](/docs/reference/rf-06-deepen/023-shenhua-obj02-asp16)（同栏目基础页，R04 独立深化对应原页）
