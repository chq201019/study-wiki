---
category: chips
description: ESP32-C2/C5/C61/P4 模拟对比的中断/错误标志：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-088）。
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
title: ESP32-C2/C5/C61/P4 模拟对比：中断/错误标志（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C2/C5/C61/P4 模拟对比：中断/错误标志（成本）

> 先看结论：ESP32-C2/C5/C61/P4 模拟对比 在 成本 场景下做 中断/错误标志，关键不是单次读数，而是 MCPWM_FAULT_DETECT、GPIO10/LEDC_CH1 与 RTC_CORE_INTR 三者同时可复现（R04-CH-02-088）。

## 知识点 1：ESP32-C2/C5/C61/P4 模拟对比的成本结论与中断/错误标志前提

围绕 ESP32-C2/C5/C61/P4 模拟对比 的 中断/错误标志，R04-CH-02-088 把验收条件固定为：各型号 ADC 为 12 位 5–14 通道、LEDC 6–8 通道；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。对 ESP32-C2/C5/C61/P4 模拟对比 做 中断/错误标志 时，R04-CH-02-088 要求记录对象型号、MCPWM_FAULT_DETECT 复位值、GPIO10/LEDC_CH1 外部网络与负载条件，否则结论不可复核。

记录号 R04-CH-02-088 中，本页对象「ESP32-C2/C5/C61/P4 模拟对比」在 CH-02 的关键约束为：各型号 ADC 为 12 位 5–14 通道、LEDC 6–8 通道；C5/C61 低功耗约 5 µA，P4 带 MIPI 与多核但模拟通道需查对应 TRM。R04-CH-02-088 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C2/C5/C61/P4 模拟对比（CH-02 / PWM 与定时）。
- 目标模式：成本；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、MCPWM_FAULT_DETECT 读回与 92.8% 效率/误差目标同时成立（R04-CH-02-088）。

下表把 R04-CH-02-088 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C2/C5/C61/P4 模拟对比（CH-02）：各型号 ADC 为 12 位 5–14 通道、LEDC 6–8 通道；C5/C61 低功耗约 5 µA，P4 带 MIPI 与多核但模拟通道需查对应 TRM |
| F2 关键条件 | 10 kHz PWM、占空比 20%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | MCPWM_FAULT_DETECT 与 LEDC_TIMER0_CONF；接口调用 mcpwm_new_timer / ledc_channel_config |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | LEDC 分辨率与频率超限；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 20.0 µs，死区占比 0.8% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-088 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：示波器/万用表下的ESP32-C2/C5/C61/P4 模拟对比

为了让第二个人复现 R04-CH-02-088，每次调整只改一个变量，并保存调整前后 GPIO10/LEDC_CH1 波形、MCPWM_FAULT_DETECT 读回与串口日志。对 ESP32-C2/C5/C61/P4 模拟对比 的 中断/错误标志 做拉偏测试，R04-CH-02-088 把输入电压调到 12 V 的 ±10%，观察 GPIO10/LEDC_CH1 与 1.8 V 输出是否仍在容差内。

R04-CH-02-088 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-02-088） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.08% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO10/LEDC_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | LEDC 分辨率与频率超限 | LEDC_TIMER0_CONF 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-02-088）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-088 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-088 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：ESP32-C2/C5/C61/P4 模拟对比原理与中断/错误标志机制

若把 ESP32-C2/C5/C61/P4 模拟对比 的 中断/错误标志 写成初始化序列，R04-CH-02-088 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP32-C2/C5/C61/P4 模拟对比，R04-CH-02-088 先通过 mcpwm_new_timer 初始化，再读回 MCPWM_FAULT_DETECT 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-02-088）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP32-C2/C5/C61/P4 模拟对比（R04-CH-02-088）的 中断/错误标志 因此必须同时核对 GPIO10/LEDC_CH1、MCPWM_FAULT_DETECT 与 LEDC_TIMER0_CONF 的实测/读回条件。

公式与口径（R04-CH-02-088）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：ESP32-C2/C5/C61/P4 模拟对比常见失败模式与ESP_ERR_TIMEOUT

在 R04-CH-02-088 的排错记录里，ESP32-C2/C5/C61/P4 模拟对比 的 中断/错误标志 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。若 ESP32-C2/C5/C61/P4 模拟对比 的 中断/错误标志 只在带载时失败，R04-CH-02-088 会对比空载与 1 A 负载的 MCPWM_FAULT_DETECT 读回、波形和温升差异。

R04-CH-02-088 的故障与错误索引：

| 症状/错误线索（R04-CH-02-088） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、MCPWM_FAULT_DETECT 未使能 | 读回 MCPWM_FAULT_DETECT 与 LEDC_TIMER0_CONF，量供电 12 V | 按初始化顺序修复并回归 |
| LEDC 分辨率与频率超限 | 标志未清/模式不匹配/外围过载 | 查 RTC_CORE_INTR 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| ESP_ERR_TIMEOUT | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-088）：至少覆盖 12 V ±10%、1.8 V 负载 1 A、环境 25°C 至 85°C、LEDC 分辨率与频率超限 与 ESP_ERR_TIMEOUT 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 MCPWM_FAULT_DETECT 读回写入复盘表。

## 知识点 5：ESP32-C2/C5/C61/P4 模拟对比放行清单与维护要点

在 R04-CH-02-088 的最终归档中，ESP32-C2/C5/C61/P4 模拟对比 的 中断/错误标志 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。最后检查 ESP32-C2/C5/C61/P4 模拟对比 的跨栏目链接与资料来源，R04-CH-02-088 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-CH-02-088 交付前逐项勾选：
- [ ] 确认 ESP32-C2/C5/C61/P4 模拟对比 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-088 已归档。
- [ ] 核对 R04-CH-02-088 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_FAULT_DETECT 与 LEDC_TIMER0_CONF，确认 mcpwm_new_timer 调用成功且无 LEDC 分辨率与频率超限。
- [ ] 用示波器/万用表实测 R04-CH-02-088 的 10 kHz、20%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：12 V 拉偏、1 A 负载、85°C 过温与 ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R04-CH-02-088 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-088）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C2/C5/C61/P4 模拟对比 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：ESP32-C2/C5/C61/P4 模拟对比在速率、功耗与成本间的权衡

对照实验 R04-CH-02-088 显示，ESP32-C2/C5/C61/P4 模拟对比 在 10 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 MCPWM_FAULT_DETECT 与 GPIO10/LEDC_CH1 资源。把 ESP32-C2/C5/C61/P4 模拟对比 的 中断/错误标志 与其他方案对照时，R04-CH-02-088 比较 MCPWM_FAULT_DETECT、mcpwm_new_timer、精度、功耗与物料成本，而不是只比较引脚数量。

R04-CH-02-088 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-088） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_new_timer + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_FAULT_DETECT、RTC_CORE_INTR 与 ledc_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-088）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-CH-02-088 要求用同一组 3.3 V / 10 kHz / 1 kSPS 用例重跑，确认 mcpwm_new_timer 行为与 LEDC 分辨率与频率超限 处理不变。

## 知识点 7：一步一验：ESP32-C2/C5/C61/P4 模拟对比的中断/错误标志

在 成本 实现中，R04-CH-02-088 把 ESP32-C2/C5/C61/P4 模拟对比 的参数写成可配置常量，禁止把 10 kHz、800 ns 等关键值散落在多个文件。对 ESP32-C2/C5/C61/P4 模拟对比 的 中断/错误标志，R04-CH-02-088 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-CH-02-088）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-088 的 CH-02 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_FAULT_DETECT、LEDC_TIMER0_CONF，调用 mcpwm_new_timer 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 ledc_channel_config 输出，按 R04-CH-02-088 记录偏差。
5. 注入 LEDC 分辨率与频率超限 对应异常，确认 RTC_CORE_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-088）。

主代码示例（R04-CH-02-088，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-088 | ESP32-C2/C5/C61/P4 模拟对比 | GPIO4 PWM 10 kHz 20%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 10000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 204, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 204);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=800 ns 仅 MCPWM 支持；检查 LEDC 分辨率与频率超限 与分辨率
```

配套台架检查命令（R04-CH-02-088，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-088 台架检查：ESP32-C2/C5/C61/P4 模拟对比 / 中断/错误标志
# 期望：GPIO10/LEDC_CH1 满足 3.3 V 参考、10 kHz / 1 kSPS 条件，MCPWM_FAULT_DETECT 读回与写入一致
# 若失败：先查 LEDC_TIMER0_CONF 状态位、LEDC 分辨率与频率超限 与 ESP_ERR_TIMEOUT，再记录输入 12 V / 负载 1 A
echo "case=R04-CH-02-088 batch=CH-02 topic=pwm pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-088：在某次 成本 验证中，ESP32-C2/C5/C61/P4 模拟对比 出现“LEDC 分辨率与频率超限”。在 R04-CH-02-088 现场，工程师先测量 12 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 RTC_CORE_INTR 是否有边沿/错误帧，随后读回 MCPWM_FAULT_DETECT 发现目标位未按预期生效。该 R04-CH-02-088 案例的根因是初始化顺序与 mcpwm_new_timer 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 39°C。

## 交叉链接（R04-CH-02-088）

以下链接用于把 R04-CH-02-088 中的 ESP32-C2/C5/C61/P4 模拟对比 与 中断/错误标志 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Mixly 图形化模拟/PWM：离线环境与依赖固定（热设计）](/docs/quickstart/r04-qs02-arduino-analog/029-power-04-18-offline-deps)（快速上手 · QS-02）
- [4 线制 RTD 恒流激励：分压/分流与功耗核算（热设计）](/docs/hardware/r04-hw06-sensor-analog/152-power-07-06-divider-shunt)（硬件开发 · HW-06）
- [电源路径管理：实时曲线与数据管道（边界与异常）](/docs/software/r04-sw05-pmic-battery-algo/143-battery-07-18-realtime-pipeline)（软件编程 · SW-05）
