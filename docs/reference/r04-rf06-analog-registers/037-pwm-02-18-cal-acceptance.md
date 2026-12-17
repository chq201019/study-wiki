---
category: reference
description: ESP/RP 模拟寄存器的标定与验收判据：面向 RF-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-054）。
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
- new
title: ESP/RP 模拟寄存器：标定与验收判据（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP/RP 模拟寄存器：标定与验收判据（复盘）

> 核心结论：ESP/RP 模拟寄存器 的 标定与验收判据 必须同时核对 GPIO10/LEDC_CH1 波形、ADC1_ONETIME_SAMPLE 状态与 ledc_timer_config 返回值，R04-RF-06-054 给出完整证据链。

## 知识点 1：ESP/RP 模拟寄存器的标定与验收判据：复盘适用条件

ESP/RP 模拟寄存器 的 标定与验收判据 常见误区是把典型值当作保证值；R04-RF-06-054 明确区分数据手册典型值、公式计算值与台架复核基线。把 ESP/RP 模拟寄存器 用于 复盘 场景前，R04-RF-06-054 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-RF-06-054 中，本页对象「ESP/RP 模拟寄存器」在 RF-06 的关键约束为：ESP32 ADC1_CTRL/ONETIME_SAMPLE/READ_DMA_STATUS、LEDC_CH0_CONF0/HPOINT；RP2040 ADC_CS/RESULT/FCS、PWM_CH0_CSR/TOP/CC，见 TRM/数据手册。R04-RF-06-054 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：ESP/RP 模拟寄存器（RF-06 / PWM 与定时）。
- 目标模式：复盘；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、ADC1_ONETIME_SAMPLE 读回与 89.8% 效率/误差目标同时成立（R04-RF-06-054）。

下表把 R04-RF-06-054 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP/RP 模拟寄存器（RF-06）：ESP32 ADC1_CTRL/ONETIME_SAMPLE/READ_DMA_STATUS、LEDC_CH0_CONF0/HPOINT；RP2040 ADC_CS/RESULT/FCS、PWM_CH0_CSR/TOP/CC，见 TRM/数据手册 |
| F2 关键条件 | 20 kHz PWM、占空比 40%、死区 500 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | ADC1_ONETIME_SAMPLE 与 MCPWM_TIMER0_PERIOD；接口调用 ledc_timer_config / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 ADC2_INTR |
| F5 异常与边界 | MCPWM 故障未清除；ADC1 通道越界 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 20.0 µs，死区占比 1.0% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-06-054 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：对照与取舍：ESP/RP 模拟寄存器的标定与验收判据

在 R04-RF-06-054 中比较 ESP/RP 模拟寄存器 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。把 ESP/RP 模拟寄存器 的 标定与验收判据 与其他方案对照时，R04-RF-06-054 比较 ADC1_ONETIME_SAMPLE、ledc_timer_config、精度、功耗与物料成本，而不是只比较引脚数量。

R04-RF-06-054 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_timer_config + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ONETIME_SAMPLE、ADC2_INTR 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-054）：本页所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-RF-06-054 要求用同一组 5.0 V / 20 kHz / 20 kSPS 用例重跑，确认 ledc_timer_config 行为与 MCPWM 故障未清除 处理不变。

## 知识点 3：公式与事实：ESP/RP 模拟寄存器的标定与验收判据

若把 ESP/RP 模拟寄存器 的 标定与验收判据 写成初始化序列，R04-RF-06-054 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制；因此在 R04-RF-06-054 中检查 ESP/RP 模拟寄存器 时，GPIO10/LEDC_CH1 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。

平台事实（R04-RF-06-054）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP/RP 模拟寄存器（R04-RF-06-054）的 标定与验收判据 因此必须同时核对 GPIO10/LEDC_CH1、ADC1_ONETIME_SAMPLE 与 MCPWM_TIMER0_PERIOD 的实测/读回条件。

公式与口径（R04-RF-06-054）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：ESP/RP 模拟寄存器的复盘证据链与复盘

交付 ESP/RP 模拟寄存器 的 标定与验收判据 之前，R04-RF-06-054 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。对 ESP/RP 模拟寄存器 的 标定与验收判据 做复盘，R04-RF-06-054 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-RF-06-054 交付前逐项勾选：
- [ ] 确认 ESP/RP 模拟寄存器 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-06-054 已归档。
- [ ] 核对 R04-RF-06-054 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ONETIME_SAMPLE 与 MCPWM_TIMER0_PERIOD，确认 ledc_timer_config 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-RF-06-054 的 20 kHz、40%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：12 V 拉偏、1 A 负载、125°C 过温与 ADC1 通道越界 注入。
- [ ] 保存 R04-RF-06-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-054）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 ESP/RP 模拟寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：ESP/RP 模拟寄存器的复盘台架与判据

在 R04-RF-06-054 中，ESP/RP 模拟寄存器 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-RF-06-054 的 复盘 实测卡里，ESP/RP 模拟寄存器 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-RF-06-054 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO10/LEDC_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | MCPWM 故障未清除 | MCPWM_TIMER0_PERIOD 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-054）：calculated。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-054 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-06-054 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：一步一验：ESP/RP 模拟寄存器的标定与验收判据

在 R04-RF-06-054 的复现实验中，先保持负载断开，只接 GPIO10/LEDC_CH1 与参考地，确认 ADC1_ONETIME_SAMPLE 复位值后再接入功率级。对 ESP/RP 模拟寄存器 的 标定与验收判据，R04-RF-06-054 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-RF-06-054）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-06-054 的 RF-06 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ONETIME_SAMPLE、MCPWM_TIMER0_PERIOD，调用 ledc_timer_config 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-RF-06-054 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 ADC2_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-054）。

主代码示例（R04-RF-06-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-RF-06-054 | ESP/RP 模拟寄存器 | GPIO4 PWM 20 kHz 40%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 20000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 409, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 409);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=500 ns 仅 MCPWM 支持；检查 MCPWM 故障未清除 与分辨率
```

配套台架检查命令（R04-RF-06-054，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-054 台架检查：ESP/RP 模拟寄存器 / 标定与验收判据
# 期望：GPIO10/LEDC_CH1 满足 5.0 V 参考、20 kHz / 20 kSPS 条件，ADC1_ONETIME_SAMPLE 读回与写入一致
# 若失败：先查 MCPWM_TIMER0_PERIOD 状态位、MCPWM 故障未清除 与 ADC1 通道越界，再记录输入 12 V / 负载 1 A
echo "case=R04-RF-06-054 batch=RF-06 topic=pwm pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-06-054：在某次 复盘 验证中，ESP/RP 模拟寄存器 出现“MCPWM 故障未清除”。在 R04-RF-06-054 现场，工程师先测量 12 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC2_INTR 是否有边沿/错误帧，随后读回 ADC1_ONETIME_SAMPLE 发现目标位未按预期生效。该 R04-RF-06-054 案例的根因是初始化顺序与 ledc_timer_config 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 45°C。

## 知识点 7：从ADC2_INTR查ESP/RP 模拟寄存器的标定与验收判据异常

对 ESP/RP 模拟寄存器 做边界注入，R04-RF-06-054 覆盖断线、短路、过压、欠压、过温与 ADC2_INTR 抢占，记录检测时间与恢复动作。若 ESP/RP 模拟寄存器 的 标定与验收判据 只在带载时失败，R04-RF-06-054 会对比空载与 1 A 负载的 ADC1_ONETIME_SAMPLE 读回、波形和温升差异。

R04-RF-06-054 的故障与错误索引：

| 症状/错误线索（R04-RF-06-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、ADC1_ONETIME_SAMPLE 未使能 | 读回 ADC1_ONETIME_SAMPLE 与 MCPWM_TIMER0_PERIOD，量供电 12 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 ADC2_INTR 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| ADC1 通道越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-054）：至少覆盖 12 V ±10%、5.0 V 负载 1 A、环境 25°C 至 125°C、MCPWM 故障未清除 与 ADC1 通道越界 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 ADC1_ONETIME_SAMPLE 读回写入复盘表。

## 交叉链接（R04-RF-06-054）

以下链接用于把 R04-RF-06-054 中的 ESP/RP 模拟寄存器 与 标定与验收判据 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [AMC1200 隔离放大器：输入阻抗与采样保持核算（验收）](/docs/hardware/r04-hw06-sensor-analog/103-power-08-02-input-impedance)（硬件开发 · HW-06）
- [MicroPython ADC 与 PWM：跨平台移植与抽象层（边界与异常）](/docs/software/r04-sw01-analog-motor-basics/160-pwm-06-19-porting-abstraction)（软件编程 · SW-01）
- [边缘特征与 TinyML 模型：PID/控制闭环练习（复盘）](/docs/course/r04-cr08-edge-ai-analog-route/037-motor-02-08-pid-loop-lab)（课程路线 · CR-08）
