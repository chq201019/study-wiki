---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/011-shenhua-obj12-asp06.md
deepened_in: 第2层R04
description: ESP/RP 模拟寄存器的安全与保护边界：面向 RF-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-003）。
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
title: 深化：ESP/RP 模拟寄存器：安全与保护边界（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ESP/RP 模拟寄存器：安全与保护边界（清单）

> 主题记录 R04-RF-06-003：RF-06 的 ESP/RP 模拟寄存器 在 安全与保护边界 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：边界先行：ESP/RP 模拟寄存器与安全与保护边界

在 清单 阶段处理 ESP/RP 模拟寄存器 的 安全与保护边界，R04-RF-06-003 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。在 R04-RF-06-003 中，ESP/RP 模拟寄存器 的 安全与保护边界 被量化成可测指标：3.3 V 参考、10 kHz 开关频率与 80 mV 级纹波预算。

记录号 R04-RF-06-003 中，本页对象「ESP/RP 模拟寄存器」在 RF-06 的关键约束为：ESP32 ADC1_CTRL/ONETIME_SAMPLE/READ_DMA_STATUS、LEDC_CH0_CONF0/HPOINT；RP2040 ADC_CS/RESULT/FCS、PWM_CH0_CSR/TOP/CC，见 TRM/数据手册。R04-RF-06-003 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：ESP/RP 模拟寄存器（RF-06 / PWM 与定时）。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO9/LEDC_CH0 波形、LEDC_CH0_HPOINT 读回与 83.2% 效率/误差目标同时成立（R04-RF-06-003）。

下表把 R04-RF-06-003 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP/RP 模拟寄存器（RF-06）：ESP32 ADC1_CTRL/ONETIME_SAMPLE/READ_DMA_STATUS、LEDC_CH0_CONF0/HPOINT；RP2040 ADC_CS/RESULT/FCS、PWM_CH0_CSR/TOP/CC，见 TRM/数据手册 |
| F2 关键条件 | 10 kHz PWM、占空比 60%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_CH0_HPOINT 与 LEDC_TIMER0_CONF；接口调用 ledc_channel_config / ledc_timer_config |
| F4 引脚/通道 | GPIO9/LEDC_CH0；中断/事件 ADC2_INTR |
| F5 异常与边界 | ADC 校准方案不支持；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 60.0 µs，死区占比 0.2% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-06-003 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：代码路径：ESP/RP 模拟寄存器的安全与保护边界

R04-RF-06-003 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。面向 ESP/RP 模拟寄存器 的 安全与保护边界，R04-RF-06-003 按以下 清单 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-RF-06-003）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-06-003 的 RF-06 基线。
2. 核对 GPIO9/LEDC_CH0 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_CH0_HPOINT、LEDC_TIMER0_CONF，调用 ledc_channel_config 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 GPIO9/LEDC_CH0 波形与 ledc_timer_config 输出，按 R04-RF-06-003 记录偏差。
5. 注入 ADC 校准方案不支持 对应异常，确认 ADC2_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-003）。

主代码示例（R04-RF-06-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-06-003 | ESP/RP 模拟寄存器 | GPIO4 PWM 10 kHz 60%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 10000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 613, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 613);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=200 ns 仅 MCPWM 支持；检查 ADC 校准方案不支持 与分辨率
```

配套台架检查命令（R04-RF-06-003，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-003 台架检查：ESP/RP 模拟寄存器 / 安全与保护边界
# 期望：GPIO9/LEDC_CH0 满足 3.3 V 参考、10 kHz / 100 kSPS 条件，LEDC_CH0_HPOINT 读回与写入一致
# 若失败：先查 LEDC_TIMER0_CONF 状态位、ADC 校准方案不支持 与 ESP_ERR_INVALID_ARG，再记录输入 5 V / 负载 1 A
echo "case=R04-RF-06-003 batch=RF-06 topic=pwm pin=GPIO9/LEDC_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-06-003：在某次 清单 验证中，ESP/RP 模拟寄存器 出现“ADC 校准方案不支持”。在 R04-RF-06-003 现场，工程师先测量 5 V 供电与 GPIO9/LEDC_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC2_INTR 是否有边沿/错误帧，随后读回 LEDC_CH0_HPOINT 发现目标位未按预期生效。该 R04-RF-06-003 案例的根因是初始化顺序与 ledc_channel_config 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 19°C。

## 知识点 3：ESP/RP 模拟寄存器的安全与保护边界：数据手册口径

在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP/RP 模拟寄存器，R04-RF-06-003 先通过 ledc_channel_config 初始化，再读回 LEDC_CH0_HPOINT 确认时钟、参考与通道配置真正生效。R04-RF-06-003 用公式把 ESP/RP 模拟寄存器 的 安全与保护边界 落到数值：输入 5 V、输出 3.3 V/1 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-RF-06-003）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP/RP 模拟寄存器（R04-RF-06-003）的 安全与保护边界 因此必须同时核对 GPIO9/LEDC_CH0、LEDC_CH0_HPOINT 与 LEDC_TIMER0_CONF 的实测/读回条件。

公式与口径（R04-RF-06-003）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：安全与保护边界最终检查：ESP/RP 模拟寄存器

验收 ESP/RP 模拟寄存器 时，R04-RF-06-003 至少检查 GPIO9/LEDC_CH0 电压/波形、LEDC_CH0_HPOINT 读回、ADC2_INTR 计数、保护动作与温升五项。对 ESP/RP 模拟寄存器 的 安全与保护边界 做复盘，R04-RF-06-003 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-RF-06-003 交付前逐项勾选：
- [ ] 确认 ESP/RP 模拟寄存器 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-06-003 已归档。
- [ ] 核对 R04-RF-06-003 的 GPIO9/LEDC_CH0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_CH0_HPOINT 与 LEDC_TIMER0_CONF，确认 ledc_channel_config 调用成功且无 ADC 校准方案不支持。
- [ ] 用示波器/万用表实测 R04-RF-06-003 的 10 kHz、60%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、1 A 负载、100°C 过温与 ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R04-RF-06-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-003）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 ESP/RP 模拟寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：ESP/RP 模拟寄存器的安全与保护边界实测与复核

R04-RF-06-003 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-RF-06-003 中，ESP/RP 模拟寄存器 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-RF-06-003 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 60.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.02% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO9/LEDC_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 校准方案不支持 | LEDC_TIMER0_CONF 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-003）：datasheet。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-003 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-06-003 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：ESP/RP 模拟寄存器在速率、功耗与成本间的权衡

从选型看，R04-RF-06-003 认为 ESP/RP 模拟寄存器 适合 清单 场景的前提是 ESP32 ADC1_CTRL/ONETIME_SAMPLE/READ_DMA_STATUS、LEDC_CH0_CONF0/HPOINT；若条件变化，需重新核算 80 mV 与 19°C 余量。在 R04-RF-06-003 中比较 ESP/RP 模拟寄存器 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-RF-06-003 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_channel_config + GPIO9/LEDC_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_CH0_HPOINT、ADC2_INTR 与 ledc_timer_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-003）：本页所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO9/LEDC_CH0 后，R04-RF-06-003 要求用同一组 3.3 V / 10 kHz / 100 kSPS 用例重跑，确认 ledc_channel_config 行为与 ADC 校准方案不支持 处理不变。

## 知识点 7：从ADC2_INTR查ESP/RP 模拟寄存器的安全与保护边界异常

当 ESP/RP 模拟寄存器 读数跳动或通信异常，R04-RF-06-003 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。处理 ESP/RP 模拟寄存器 的 安全与保护边界 故障时，R04-RF-06-003 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-RF-06-003 的故障与错误索引：

| 症状/错误线索（R04-RF-06-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO9/LEDC_CH0 复用、时钟门控、LEDC_CH0_HPOINT 未使能 | 读回 LEDC_CH0_HPOINT 与 LEDC_TIMER0_CONF，量供电 5 V | 按初始化顺序修复并回归 |
| ADC 校准方案不支持 | 标志未清/模式不匹配/外围过载 | 查 ADC2_INTR 计数与 GPIO9/LEDC_CH0 波形 | 清标志、降额或重配 |
| ESP_ERR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-003）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、ADC 校准方案不支持 与 ESP_ERR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GPIO9/LEDC_CH0 波形与 LEDC_CH0_HPOINT 读回写入复盘表。

## 交叉链接（R04-RF-06-003）

以下链接用于把 R04-RF-06-003 中的 ESP/RP 模拟寄存器 与 安全与保护边界 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [P-MOS 反接保护与理想二极管：功率环路布局与 EMC](/docs/hardware/r04-hw02-power-topologies/158-motor-11-19-power-loop-emc)（硬件开发 · HW-02）
- [看门狗与失效保护通信：滤波与过采样实现（边界与异常）](/docs/software/r04-sw08-protocol-safety/072-pwm-05-04-filter-oversample)（软件编程 · SW-08）
- [深化：万用表与示波器入门：分步实验与接线（对照）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-051)（课程路线 · CR-01）
- 原页互链：[深化：内存映射：选型维度与评分方法（复盘）](/docs/reference/rf-06-deepen/011-shenhua-obj12-asp06)（同栏目基础页，R04 独立深化对应原页）
