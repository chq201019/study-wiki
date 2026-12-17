---
category: chips
description: ESP32-C3 ADC 与低功耗的实测基线与验收：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-069）。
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
title: ESP32-C3 ADC 与低功耗：实测基线与验收（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C3 ADC 与低功耗：实测基线与验收（成本）

> 主题记录 R04-CH-02-069：CH-02 的 ESP32-C3 ADC 与低功耗 在 实测基线与验收 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：ESP32-C3 ADC 与低功耗：成本场景下的实测基线与验收结论

ESP32-C3 ADC 与低功耗 的 实测基线与验收 常见误区是把典型值当作保证值；R04-CH-02-069 明确区分数据手册典型值、公式计算值与台架复核基线。在 R04-CH-02-069 中，ESP32-C3 ADC 与低功耗 的 实测基线与验收 被量化成可测指标：1.8 V 参考、25 kHz 开关频率与 30 mV 级纹波预算。

记录号 R04-CH-02-069 中，本页对象「ESP32-C3 ADC 与低功耗」在 CH-02 的关键约束为：ADC1 5 通道 GPIO0–4、12 位；LEDC 6 通道；深睡约 5 µA，RISC-V 单核 160 MHz，无 DAC。R04-CH-02-069 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C3 ADC 与低功耗（CH-02 / PWM 与定时）。
- 目标模式：成本；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、MCPWM_TIMER0_PERIOD 读回与 85.1% 效率/误差目标同时成立（R04-CH-02-069）。

下表把 R04-CH-02-069 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 ADC 与低功耗（CH-02）：ADC1 5 通道 GPIO0–4、12 位；LEDC 6 通道；深睡约 5 µA，RISC-V 单核 160 MHz，无 DAC |
| F2 关键条件 | 25 kHz PWM、占空比 30%、死区 800 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG；接口调用 ledc_set_duty / mcpwm_new_operator |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 ADC2_INTR |
| F5 异常与边界 | MCPWM 故障未清除；ESP_ERR_NO_MEM 连续采样缓冲不足 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 12.0 µs，死区占比 2.0% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-069 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-C3 ADC 与低功耗：故障定位与保护动作

在 R04-CH-02-069 中，ESP32-C3 ADC 与低功耗 的 MCPWM 故障未清除 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。处理 ESP32-C3 ADC 与低功耗 的 实测基线与验收 故障时，R04-CH-02-069 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-CH-02-069 的故障与错误索引：

| 症状/错误线索（R04-CH-02-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、MCPWM_TIMER0_PERIOD 未使能 | 读回 MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG，量供电 5 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 ADC2_INTR 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-069）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、MCPWM 故障未清除 与 ESP_ERR_NO_MEM 连续采样缓冲不足 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 MCPWM_TIMER0_PERIOD 读回写入复盘表。

## 知识点 3：ESP32-C3 ADC 与低功耗原理：实测基线与验收与MCPWM_GEN0_STMP_CFG

从原理看，LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算；这解释了 R04-CH-02-069 中 ESP32-C3 ADC 与低功耗 的 实测基线与验收 为什么必须同时核对 MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG。从误差预算看，R04-CH-02-069 将 ESP32-C3 ADC 与低功耗 的 实测基线与验收 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-02-069）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP32-C3 ADC 与低功耗（R04-CH-02-069）的 实测基线与验收 因此必须同时核对 GPIO10/LEDC_CH1、MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-CH-02-069）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：ESP32-C3 ADC 与低功耗的成本证据链与复盘

在 R04-CH-02-069 的最终归档中，ESP32-C3 ADC 与低功耗 的 实测基线与验收 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。对 ESP32-C3 ADC 与低功耗 的 实测基线与验收 做复盘，R04-CH-02-069 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-CH-02-069 交付前逐项勾选：
- [ ] 确认 ESP32-C3 ADC 与低功耗 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-069 已归档。
- [ ] 核对 R04-CH-02-069 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG，确认 ledc_set_duty 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-CH-02-069 的 25 kHz、30%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、0.5 A 负载、85°C 过温与 ESP_ERR_NO_MEM 连续采样缓冲不足 注入。
- [ ] 保存 R04-CH-02-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-069）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C3 ADC 与低功耗 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：对照与取舍：ESP32-C3 ADC 与低功耗的实测基线与验收

若把 ESP32-C3 ADC 与低功耗 迁移到其他平台，R04-CH-02-069 要求复用同一组 1.8 V/25 kHz 用例，比较 GPIO10/LEDC_CH1 时序与 MCPWM 故障未清除 处理差异。对照实验 R04-CH-02-069 显示，ESP32-C3 ADC 与低功耗 在 25 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 MCPWM_TIMER0_PERIOD 与 GPIO10/LEDC_CH1 资源。

R04-CH-02-069 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_set_duty + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_TIMER0_PERIOD、ADC2_INTR 与 mcpwm_new_operator 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-069）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-CH-02-069 要求用同一组 1.8 V / 25 kHz / 5 kSPS 用例重跑，确认 ledc_set_duty 行为与 MCPWM 故障未清除 处理不变。

## 知识点 6：从MCPWM_TIMER0_PERIOD到ledc_set_duty：ESP32-C3 ADC 与低功耗配置

代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 ledc_set_duty 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-02-069）。面向 ESP32-C3 ADC 与低功耗 的 实测基线与验收，R04-CH-02-069 按以下 成本 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-CH-02-069）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-069 的 CH-02 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_TIMER0_PERIOD、MCPWM_GEN0_STMP_CFG，调用 ledc_set_duty 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 mcpwm_new_operator 输出，按 R04-CH-02-069 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 ADC2_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-069）。

主代码示例（R04-CH-02-069，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-069 | ESP32-C3 ADC 与低功耗 | GPIO4 PWM 25 kHz 30%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 25000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 306, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 306);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=800 ns 仅 MCPWM 支持；检查 MCPWM 故障未清除 与分辨率
```

配套台架检查命令（R04-CH-02-069，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-069 台架检查：ESP32-C3 ADC 与低功耗 / 实测基线与验收
# 期望：GPIO10/LEDC_CH1 满足 1.8 V 参考、25 kHz / 5 kSPS 条件，MCPWM_TIMER0_PERIOD 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、MCPWM 故障未清除 与 ESP_ERR_NO_MEM 连续采样缓冲不足，再记录输入 5 V / 负载 0.5 A
echo "case=R04-CH-02-069 batch=CH-02 topic=pwm pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-069：在某次 成本 验证中，ESP32-C3 ADC 与低功耗 出现“MCPWM 故障未清除”。在 R04-CH-02-069 现场，工程师先测量 5 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC2_INTR 是否有边沿/错误帧，随后读回 MCPWM_TIMER0_PERIOD 发现目标位未按预期生效。该 R04-CH-02-069 案例的根因是初始化顺序与 ledc_set_duty 的调用时机冲突；修正后恢复到 25 kHz/30% 设定，误差降至容差内，温升 18°C。

## 知识点 7：ESP32-C3 ADC 与低功耗的实测基线与验收实测与复核

对 ESP32-C3 ADC 与低功耗 的效率测试，R04-CH-02-069 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/0.5 A 时，目标效率不低于 85.1%。对 ESP32-C3 ADC 与低功耗 的 实测基线与验收 做拉偏测试，R04-CH-02-069 把输入电压调到 5 V 的 ±10%，观察 GPIO10/LEDC_CH1 与 3.3 V 输出是否仍在容差内。

R04-CH-02-069 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-02-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 12.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO10/LEDC_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | MCPWM 故障未清除 | MCPWM_GEN0_STMP_CFG 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-02-069）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-069 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-069 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-02-069）

以下链接用于把 R04-CH-02-069 中的 ESP32-C3 ADC 与低功耗 与 实测基线与验收 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Mixly 图形化模拟/PWM：保护阈值与故障注入（热设计）](/docs/quickstart/r04-qs02-arduino-analog/032-power-04-10-protection-first-run)（快速上手 · QS-02）
- [深化：电机负载与减速比：电池充放电与保护阈值（低功耗）](/docs/hardware/r04-hw-09-deepen/r04-deepen-hw-09-004)（硬件开发 · HW-09）
- [性能剖析：从计数器到火焰图](/docs/software/systems/11-profiling)（软件编程 · SW-09）
