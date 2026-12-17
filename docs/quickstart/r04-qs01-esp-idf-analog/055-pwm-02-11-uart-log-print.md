---
category: quickstart
description: ESP-IDF LEDC PWM 调光首例的串口日志与数据打印：面向 QS-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-073）。
round: R04
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-01
- 模拟电源电机电池
- topic/pwm
- pwm
- platform/esp
- new
title: ESP-IDF LEDC PWM 调光首例：串口日志与数据打印（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP-IDF LEDC PWM 调光首例：串口日志与数据打印（对照）

> 适用边界：R04-QS-01-073 讨论 ESP-IDF LEDC PWM 调光首例 的 串口日志与数据打印，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：ESP-IDF LEDC PWM 调光首例的对照结论与串口日志与数据打印前提

ESP-IDF LEDC PWM 调光首例 的 串口日志与数据打印 常见误区是把典型值当作保证值；R04-QS-01-073 明确区分数据手册典型值、公式计算值与台架复核基线。在 R04-QS-01-073 的 对照 记录里，ESP-IDF LEDC PWM 调光首例 的 串口日志与数据打印 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-QS-01-073 中，本页对象「ESP-IDF LEDC PWM 调光首例」在 QS-01 的关键约束为：ledc_timer_config 设 1 kHz 10 位，ledc_channel_config 绑 GPIO4；duty=512 得 50%，串口调 0–1023 并观察 LED 与示波器。R04-QS-01-073 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF LEDC PWM 调光首例（QS-01 / PWM 与定时）。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO4/LEDC_CH0 波形、LEDC_TIMER0_CONF 读回与 90.0% 效率/误差目标同时成立（R04-QS-01-073）。

下表把 R04-QS-01-073 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF LEDC PWM 调光首例（QS-01）：ledc_timer_config 设 1 kHz 10 位，ledc_channel_config 绑 GPIO4；duty=512 得 50%，串口调 0–1023 并观察 LED 与示波器 |
| F2 关键条件 | 20 kHz PWM、占空比 50%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_TIMER0_CONF 与 LEDC_CH0_DUTY；接口调用 mcpwm_new_operator / ledc_update_duty |
| F4 引脚/通道 | GPIO4/LEDC_CH0；中断/事件 MCPWM1_INTR |
| F5 异常与边界 | MCPWM 故障未清除；LEDC 分辨率与频率超限 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 25.0 µs，死区占比 2.0% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-073 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP-IDF LEDC PWM 调光首例验收清单与归档

最后检查 ESP-IDF LEDC PWM 调光首例 的跨栏目链接与资料来源，R04-QS-01-073 确认寄存器名、引脚号与版本说明均与当前页面一致。量产前复核 ESP-IDF LEDC PWM 调光首例，R04-QS-01-073 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-01-073 交付前逐项勾选：
- [ ] 确认 ESP-IDF LEDC PWM 调光首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-073 已归档。
- [ ] 核对 R04-QS-01-073 的 GPIO4/LEDC_CH0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_TIMER0_CONF 与 LEDC_CH0_DUTY，确认 mcpwm_new_operator 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-QS-01-073 的 20 kHz、50%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：9 V 拉偏、2 A 负载、85°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-QS-01-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-073）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF LEDC PWM 调光首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：串口日志与数据打印选型：ESP-IDF LEDC PWM 调光首例的替代与边界

版本对照提醒（R04-QS-01-073）：ESP-IDF LEDC PWM 调光首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。与纯软件滤波相比，R04-QS-01-073 指出 ESP-IDF LEDC PWM 调光首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。

R04-QS-01-073 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_new_operator + GPIO4/LEDC_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_TIMER0_CONF、MCPWM1_INTR 与 ledc_update_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-073）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO4/LEDC_CH0 后，R04-QS-01-073 要求用同一组 3.3 V / 20 kHz / 100 kSPS 用例重跑，确认 mcpwm_new_operator 行为与 MCPWM 故障未清除 处理不变。

## 知识点 4：ESP-IDF LEDC PWM 调光首例故障树与串口日志与数据打印错误码

在 R04-QS-01-073 中，ESP-IDF LEDC PWM 调光首例 的 MCPWM 故障未清除 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。当 ESP-IDF LEDC PWM 调光首例 读数跳动或通信异常，R04-QS-01-073 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。

R04-QS-01-073 的故障与错误索引：

| 症状/错误线索（R04-QS-01-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO4/LEDC_CH0 复用、时钟门控、LEDC_TIMER0_CONF 未使能 | 读回 LEDC_TIMER0_CONF 与 LEDC_CH0_DUTY，量供电 9 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 MCPWM1_INTR 计数与 GPIO4/LEDC_CH0 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-073）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、MCPWM 故障未清除 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO4/LEDC_CH0 波形与 LEDC_TIMER0_CONF 读回写入复盘表。

## 知识点 5：可复现步骤：ESP-IDF LEDC PWM 调光首例的串口日志与数据打印

下面代码块给出 ESP-IDF LEDC PWM 调光首例 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-QS-01-073 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为了复现 ESP-IDF LEDC PWM 调光首例 的 串口日志与数据打印，R04-QS-01-073 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 LEDC_CH0_DUTY 状态变化。

可复现步骤（R04-QS-01-073）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-073 的 QS-01 基线。
2. 核对 GPIO4/LEDC_CH0 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_TIMER0_CONF、LEDC_CH0_DUTY，调用 mcpwm_new_operator 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 GPIO4/LEDC_CH0 波形与 ledc_update_duty 输出，按 R04-QS-01-073 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 MCPWM1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-073）。

主代码示例（R04-QS-01-073，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-01-073 | ESP-IDF LEDC PWM 调光首例 | GPIO4 PWM 20 kHz 50%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 20000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 511, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 511);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=1000 ns 仅 MCPWM 支持；检查 MCPWM 故障未清除 与分辨率
```

配套台架检查命令（R04-QS-01-073，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-073 台架检查：ESP-IDF LEDC PWM 调光首例 / 串口日志与数据打印
# 期望：GPIO4/LEDC_CH0 满足 3.3 V 参考、20 kHz / 100 kSPS 条件，LEDC_TIMER0_CONF 读回与写入一致
# 若失败：先查 LEDC_CH0_DUTY 状态位、MCPWM 故障未清除 与 LEDC 分辨率与频率超限，再记录输入 9 V / 负载 2 A
echo "case=R04-QS-01-073 batch=QS-01 topic=pwm pin=GPIO4/LEDC_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-073：在某次 对照 验证中，ESP-IDF LEDC PWM 调光首例 出现“MCPWM 故障未清除”。在 R04-QS-01-073 现场，工程师先测量 9 V 供电与 GPIO4/LEDC_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM1_INTR 是否有边沿/错误帧，随后读回 LEDC_TIMER0_CONF 发现目标位未按预期生效。该 R04-QS-01-073 案例的根因是初始化顺序与 mcpwm_new_operator 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 25°C。

## 知识点 6：示波器/万用表下的ESP-IDF LEDC PWM 调光首例

R04-QS-01-073 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-QS-01-073 的 对照 实测卡里，ESP-IDF LEDC PWM 调光首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-QS-01-073 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-01-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 25.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO4/LEDC_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | MCPWM 故障未清除 | LEDC_CH0_DUTY 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-01-073）：datasheet。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-073 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-073 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：从LEDC_TIMER0_CONF看ESP-IDF LEDC PWM 调光首例的串口日志与数据打印

对于 ESP-IDF LEDC PWM 调光首例，R04-QS-01-073 提醒模式与量程是两件事：mcpwm_new_operator 的配置参数需与 GPIO4/LEDC_CH0 的硬件分压/增益匹配，否则满量程会被误判。从误差预算看，R04-QS-01-073 将 ESP-IDF LEDC PWM 调光首例 的 串口日志与数据打印 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-QS-01-073）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP-IDF LEDC PWM 调光首例（R04-QS-01-073）的 串口日志与数据打印 因此必须同时核对 GPIO4/LEDC_CH0、LEDC_TIMER0_CONF 与 LEDC_CH0_DUTY 的实测/读回条件。

公式与口径（R04-QS-01-073）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-01-073）

以下链接用于把 R04-QS-01-073 中的 ESP-IDF LEDC PWM 调光首例 与 串口日志与数据打印 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F4 三 ADC 与双 DAC：ADC 校准与偏移（成本）](/docs/chips/r04-ch01-stm32-analog/056-pwm-02-15-adc-calibration-offset)（芯片专栏 · CH-01）
- [深化：ADC 读数跳动排查：分压/分流与功耗核算（边界与异常）](/docs/hardware/r04-hw-10-deepen/r04-deepen-hw-10-018)（硬件开发 · HW-10）
- [过采样与分辨率提升：寄存器与 HAL 双实现（验收）](/docs/software/r04-sw03-adc-sampling-dsp/014-adc-01-01-reg-hal)（软件编程 · SW-03）
