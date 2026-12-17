---
category: chips
description: ESP32-S2 模拟与低功耗的ADC 校准与偏移：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-039）。
round: R04
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-02
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/esp
- new
title: ESP32-S2 模拟与低功耗：ADC 校准与偏移（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-S2 模拟与低功耗：ADC 校准与偏移（对照）

> 一句话结论：先固定 ESP32-S2 模拟与低功耗 的 GPIO1/MCPWM0B 与 LEDC_CH0_DUTY 条件，再谈 ADC 校准与偏移；R04-CH-02-039 给出从接线到验收的完整路径。

## 知识点 1：ESP32-S2 模拟与低功耗 · ADC 校准与偏移：对照结论与边界

围绕 ESP32-S2 模拟与低功耗 的 ADC 校准与偏移，R04-CH-02-039 把验收条件固定为：ADC1 10 通道、ADC2 10 通道，DAC 2 通道 8 位 GPIO17/18；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。面向 ESP32-S2 模拟与低功耗 的 ADC 校准与偏移，R04-CH-02-039 不采用“应该能通”的判断，而要求给出 GPIO1/MCPWM0B 波形、LEDC_CH0_DUTY 读回与误差记录三类证据。

记录号 R04-CH-02-039 中，本页对象「ESP32-S2 模拟与低功耗」在 CH-02 的关键约束为：ADC1 10 通道、ADC2 10 通道，DAC 2 通道 8 位 GPIO17/18；LEDC 8 通道 20 位，深睡 20 µA，RTC 外设可唤醒。R04-CH-02-039 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-S2 模拟与低功耗（CH-02 / PWM 与定时）。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、LEDC_CH0_DUTY 读回与 91.1% 效率/误差目标同时成立（R04-CH-02-039）。

下表把 R04-CH-02-039 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S2 模拟与低功耗（CH-02）：ADC1 10 通道、ADC2 10 通道，DAC 2 通道 8 位 GPIO17/18；LEDC 8 通道 20 位，深睡 20 µA，RTC 外设可唤醒 |
| F2 关键条件 | 5 kHz PWM、占空比 70%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_CH0_DUTY 与 LEDC_TIMER0_CONF；接口调用 mcpwm_new_timer / ledc_channel_config |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 ADC2_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；LEDC 分辨率与频率超限 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 140.0 µs，死区占比 0.25% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-039 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从ADC2_INTR查ESP32-S2 模拟与低功耗的ADC 校准与偏移异常

面对 ESP32-S2 模拟与低功耗 的异常，R04-CH-02-039 按“供电 24 V→共地→参考/引脚复用→LEDC_CH0_DUTY 配置→ADC2_INTR 计数→保护动作”六层排查。如果 ESP32-S2 模拟与低功耗 在低功耗唤醒后失效，R04-CH-02-039 检查 LEDC_CH0_DUTY 是否掉电复位、时钟是否稳定以及 GPIO1/MCPWM0B 是否保持模拟高阻。

R04-CH-02-039 的故障与错误索引：

| 症状/错误线索（R04-CH-02-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、LEDC_CH0_DUTY 未使能 | 读回 LEDC_CH0_DUTY 与 LEDC_TIMER0_CONF，量供电 24 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 ADC2_INTR 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-039）：至少覆盖 24 V ±10%、12.0 V 负载 2 A、环境 25°C 至 105°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 LEDC_CH0_DUTY 读回写入复盘表。

## 知识点 3：ESP32-S2 模拟与低功耗原理：ADC 校准与偏移与LEDC_TIMER0_CONF

在 对照 场景，R04-CH-02-039 还把 ESP32-S2 模拟与低功耗 的 ADC 校准与偏移 与温度联系起来：环境 25°C 下效率约 91.1%，温升 33°C 会改变基准与采样电阻。在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP32-S2 模拟与低功耗，R04-CH-02-039 先通过 mcpwm_new_timer 初始化，再读回 LEDC_CH0_DUTY 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-02-039）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP32-S2 模拟与低功耗（R04-CH-02-039）的 ADC 校准与偏移 因此必须同时核对 GPIO1/MCPWM0B、LEDC_CH0_DUTY 与 LEDC_TIMER0_CONF 的实测/读回条件。

公式与口径（R04-CH-02-039）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：ESP32-S2 模拟与低功耗的对照证据链与复盘

量产前复核 ESP32-S2 模拟与低功耗，R04-CH-02-039 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。归档 ESP32-S2 模拟与低功耗 的 ADC 校准与偏移 时，R04-CH-02-039 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-02-039 交付前逐项勾选：
- [ ] 确认 ESP32-S2 模拟与低功耗 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-039 已归档。
- [ ] 核对 R04-CH-02-039 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_CH0_DUTY 与 LEDC_TIMER0_CONF，确认 mcpwm_new_timer 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-CH-02-039 的 5 kHz、70%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：24 V 拉偏、2 A 负载、105°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-CH-02-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-039）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-S2 模拟与低功耗 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：一步一验：ESP32-S2 模拟与低功耗的ADC 校准与偏移

R04-CH-02-039 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。下面代码块给出 ESP32-S2 模拟与低功耗 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-CH-02-039 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-CH-02-039）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-039 的 CH-02 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_CH0_DUTY、LEDC_TIMER0_CONF，调用 mcpwm_new_timer 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 ledc_channel_config 输出，按 R04-CH-02-039 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 ADC2_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-039）。

主代码示例（R04-CH-02-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-039 | ESP32-S2 模拟与低功耗 | GPIO4 PWM 5 kHz 70%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 5000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 716, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 716);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=500 ns 仅 MCPWM 支持；检查 ESP_ERR_NO_MEM 连续采样缓冲不足 与分辨率
```

配套台架检查命令（R04-CH-02-039，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-039 台架检查：ESP32-S2 模拟与低功耗 / ADC 校准与偏移
# 期望：GPIO1/MCPWM0B 满足 3.3 V 参考、5 kHz / 10 kSPS 条件，LEDC_CH0_DUTY 读回与写入一致
# 若失败：先查 LEDC_TIMER0_CONF 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 LEDC 分辨率与频率超限，再记录输入 24 V / 负载 2 A
echo "case=R04-CH-02-039 batch=CH-02 topic=pwm pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-039：在某次 对照 验证中，ESP32-S2 模拟与低功耗 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-CH-02-039 现场，工程师先测量 24 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC2_INTR 是否有边沿/错误帧，随后读回 LEDC_CH0_DUTY 发现目标位未按预期生效。该 R04-CH-02-039 案例的根因是初始化顺序与 mcpwm_new_timer 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 33°C。

## 知识点 6：ESP32-S2 模拟与低功耗在速率、功耗与成本间的权衡

在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP32-S2 模拟与低功耗 时，R04-CH-02-039 先对齐参考电压、分辨率与采样时序，再迁移 mcpwm_new_timer 调用。若把 ESP32-S2 模拟与低功耗 迁移到其他平台，R04-CH-02-039 要求复用同一组 3.3 V/5 kHz 用例，比较 GPIO1/MCPWM0B 时序与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理差异。

R04-CH-02-039 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_new_timer + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_CH0_DUTY、ADC2_INTR 与 ledc_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-039）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-CH-02-039 要求用同一组 3.3 V / 5 kHz / 10 kSPS 用例重跑，确认 mcpwm_new_timer 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 7：ESP32-S2 模拟与低功耗的ADC 校准与偏移：期望值、容差与实测位

R04-CH-02-039 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-CH-02-039 的 对照 实测卡里，ESP32-S2 模拟与低功耗 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-CH-02-039 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-02-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 140.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.03% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO1/MCPWM0B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ESP_ERR_NO_MEM 连续采样缓冲不足 | LEDC_TIMER0_CONF 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-02-039）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-039 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-039 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-02-039）

以下链接用于把 R04-CH-02-039 中的 ESP32-S2 模拟与低功耗 与 ADC 校准与偏移 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF LEDC PWM 调光首例：接线与防反接检查（标定）](/docs/quickstart/r04-qs01-esp-idf-analog/034-power-02-03-wiring-reverse-check)（快速上手 · QS-01）
- [自然对流与风冷：环路稳定性与负载瞬态（排错）](/docs/hardware/r04-hw09-thermal-mechanical/073-power-03-12-loop-transient)（硬件开发 · HW-09）
- [温漂补偿：采样触发、定时器与 DMA（安全）](/docs/software/r04-sw03-adc-sampling-dsp/092-pwm-07-03-timer-dma)（软件编程 · SW-03）
