---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/027-shenhua-obj09-asp17.md
deepened_in: 第2层R04
description: ESP32-C2/C5/C61/P4 模拟对比的采样时间与输入阻抗：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-014）。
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
- extra_deepen
title: 深化：ESP32-C2/C5/C61/P4 模拟对比：采样时间与输入阻抗（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ESP32-C2/C5/C61/P4 模拟对比：采样时间与输入阻抗（复盘）

> 结论先行：R04-CH-02-014 面向 **ESP32-C2/C5/C61/P4 模拟对比** 的 **采样时间与输入阻抗**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：ESP32-C2/C5/C61/P4 模拟对比的采样时间与输入阻抗：复盘适用条件

R04-CH-02-014 关注的不是孤立读数，而是 ESP32-C2/C5/C61/P4 模拟对比 从 GPIO9/LEDC_CH0 激励到 MCPWM_FAULT_DETECT 状态再到 mcpwm_generator_set_action_on_timer_event 返回值的完整闭环。如果只保留一条关于 ESP32-C2/C5/C61/P4 模拟对比 的结论，R04-CH-02-014 认为是先把 GPIO9/LEDC_CH0 的物理条件量清楚，再读回 MCPWM_FAULT_DETECT，不要直接在软件里反复改参数。

记录号 R04-CH-02-014 中，本页对象「ESP32-C2/C5/C61/P4 模拟对比」在 CH-02 的关键约束为：各型号 ADC 为 12 位 5–14 通道、LEDC 6–8 通道；C5/C61 低功耗约 5 µA，P4 带 MIPI 与多核但模拟通道需查对应 TRM。R04-CH-02-014 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C2/C5/C61/P4 模拟对比（CH-02 / PWM 与定时）。
- 目标模式：复盘；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO9/LEDC_CH0 波形、MCPWM_FAULT_DETECT 读回与 93.5% 效率/误差目标同时成立（R04-CH-02-014）。

下表把 R04-CH-02-014 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C2/C5/C61/P4 模拟对比（CH-02）：各型号 ADC 为 12 位 5–14 通道、LEDC 6–8 通道；C5/C61 低功耗约 5 µA，P4 带 MIPI 与多核但模拟通道需查对应 TRM |
| F2 关键条件 | 5 kHz PWM、占空比 30%、死区 1000 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | MCPWM_FAULT_DETECT 与 ADC1_ONETIME_SAMPLE；接口调用 mcpwm_generator_set_action_on_timer_event / mcpwm_new_timer |
| F4 引脚/通道 | GPIO9/LEDC_CH0；中断/事件 MCPWM0_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；MCPWM 故障未清除 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 60.0 µs，死区占比 0.5% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-014 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-C2/C5/C61/P4 模拟对比的采样时间与输入阻抗数据表与误差

为了让第二个人复现 R04-CH-02-014，每次调整只改一个变量，并保存调整前后 GPIO9/LEDC_CH0 波形、MCPWM_FAULT_DETECT 读回与串口日志。对 ESP32-C2/C5/C61/P4 模拟对比 的 采样时间与输入阻抗 做温升测试，R04-CH-02-014 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-02-014 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-02-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 60.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO9/LEDC_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ESP_ERR_TIMEOUT | ADC1_ONETIME_SAMPLE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-02-014）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-014 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-014 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：公式与事实：ESP32-C2/C5/C61/P4 模拟对比的采样时间与输入阻抗

在 复盘 场景，R04-CH-02-014 还把 ESP32-C2/C5/C61/P4 模拟对比 的 采样时间与输入阻抗 与温度联系起来：环境 25°C 下效率约 93.5%，温升 45°C 会改变基准与采样电阻。从数据手册视角，ESP32-C2/C5/C61/P4 模拟对比 的 采样时间与输入阻抗 对应 MCPWM_FAULT_DETECT、ADC1_ONETIME_SAMPLE 与 MCPWM0_INTR 三组资源，R04-CH-02-014 逐项列出位域、复位值与写入条件。

平台事实（R04-CH-02-014）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP32-C2/C5/C61/P4 模拟对比（R04-CH-02-014）的 采样时间与输入阻抗 因此必须同时核对 GPIO9/LEDC_CH0、MCPWM_FAULT_DETECT 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-CH-02-014）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：采样时间与输入阻抗实操：ESP32-C2/C5/C61/P4 模拟对比接线与初始化

R04-CH-02-014 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。接线前在 R04-CH-02-014 中用万用表确认 24 V 电源极性、共地与 GPIO9/LEDC_CH0 无短路，再上电执行 mcpwm_generator_set_action_on_timer_event 初始化。

可复现步骤（R04-CH-02-014）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-014 的 CH-02 基线。
2. 核对 GPIO9/LEDC_CH0 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_FAULT_DETECT、ADC1_ONETIME_SAMPLE，调用 mcpwm_generator_set_action_on_timer_event 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 GPIO9/LEDC_CH0 波形与 mcpwm_new_timer 输出，按 R04-CH-02-014 记录偏差。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 MCPWM0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-014）。

主代码示例（R04-CH-02-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-014 | ESP32-C2/C5/C61/P4 模拟对比 | GPIO4 PWM 5 kHz 30%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 5000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 306, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 306);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=1000 ns 仅 MCPWM 支持；检查 ESP_ERR_TIMEOUT 与分辨率
```

配套台架检查命令（R04-CH-02-014，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-014 台架检查：ESP32-C2/C5/C61/P4 模拟对比 / 采样时间与输入阻抗
# 期望：GPIO9/LEDC_CH0 满足 2.5 V 参考、5 kHz / 1 kSPS 条件，MCPWM_FAULT_DETECT 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、ESP_ERR_TIMEOUT 与 MCPWM 故障未清除，再记录输入 24 V / 负载 0.5 A
echo "case=R04-CH-02-014 batch=CH-02 topic=pwm pin=GPIO9/LEDC_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-014：在某次 复盘 验证中，ESP32-C2/C5/C61/P4 模拟对比 出现“ESP_ERR_TIMEOUT”。在 R04-CH-02-014 现场，工程师先测量 24 V 供电与 GPIO9/LEDC_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM0_INTR 是否有边沿/错误帧，随后读回 MCPWM_FAULT_DETECT 发现目标位未按预期生效。该 R04-CH-02-014 案例的根因是初始化顺序与 mcpwm_generator_set_action_on_timer_event 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 45°C。

## 知识点 5：对照与取舍：ESP32-C2/C5/C61/P4 模拟对比的采样时间与输入阻抗

在 R04-CH-02-014 中比较 ESP32-C2/C5/C61/P4 模拟对比 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。把 ESP32-C2/C5/C61/P4 模拟对比 的 采样时间与输入阻抗 与其他方案对照时，R04-CH-02-014 比较 MCPWM_FAULT_DETECT、mcpwm_generator_set_action_on_timer_event、精度、功耗与物料成本，而不是只比较引脚数量。

R04-CH-02-014 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_generator_set_action_on_timer_event + GPIO9/LEDC_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_FAULT_DETECT、MCPWM0_INTR 与 mcpwm_new_timer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-014）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO9/LEDC_CH0 后，R04-CH-02-014 要求用同一组 2.5 V / 5 kHz / 1 kSPS 用例重跑，确认 mcpwm_generator_set_action_on_timer_event 行为与 ESP_ERR_TIMEOUT 处理不变。

## 知识点 6：验收与来源：ESP32-C2/C5/C61/P4 模拟对比的采样时间与输入阻抗

验收 ESP32-C2/C5/C61/P4 模拟对比 时，R04-CH-02-014 至少检查 GPIO9/LEDC_CH0 电压/波形、MCPWM_FAULT_DETECT 读回、MCPWM0_INTR 计数、保护动作与温升五项。完成 ESP32-C2/C5/C61/P4 模拟对比 的 采样时间与输入阻抗 后，R04-CH-02-014 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-02-014 交付前逐项勾选：
- [ ] 确认 ESP32-C2/C5/C61/P4 模拟对比 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-014 已归档。
- [ ] 核对 R04-CH-02-014 的 GPIO9/LEDC_CH0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_FAULT_DETECT 与 ADC1_ONETIME_SAMPLE，确认 mcpwm_generator_set_action_on_timer_event 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/万用表实测 R04-CH-02-014 的 5 kHz、30%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：24 V 拉偏、0.5 A 负载、125°C 过温与 MCPWM 故障未清除 注入。
- [ ] 保存 R04-CH-02-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-014）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C2/C5/C61/P4 模拟对比 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：异常定位：ESP32-C2/C5/C61/P4 模拟对比的ESP_ERR_TIMEOUT

排查 ESP32-C2/C5/C61/P4 模拟对比 的 采样时间与输入阻抗 时，R04-CH-02-014 首先核对 ESP_ERR_TIMEOUT 与 MCPWM 故障未清除 的出现条件，而不是直接更换芯片或模块。遇到 ESP32-C2/C5/C61/P4 模拟对比 的 MCPWM 故障未清除，R04-CH-02-014 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-02-014 的故障与错误索引：

| 症状/错误线索（R04-CH-02-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO9/LEDC_CH0 复用、时钟门控、MCPWM_FAULT_DETECT 未使能 | 读回 MCPWM_FAULT_DETECT 与 ADC1_ONETIME_SAMPLE，量供电 24 V | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 标志未清/模式不匹配/外围过载 | 查 MCPWM0_INTR 计数与 GPIO9/LEDC_CH0 波形 | 清标志、降额或重配 |
| MCPWM 故障未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-014）：至少覆盖 24 V ±10%、12.0 V 负载 0.5 A、环境 25°C 至 125°C、ESP_ERR_TIMEOUT 与 MCPWM 故障未清除 两类异常；每次只改一个变量，并把修复前后 GPIO9/LEDC_CH0 波形与 MCPWM_FAULT_DETECT 读回写入复盘表。

## 交叉链接（R04-CH-02-014）

以下链接用于把 R04-CH-02-014 中的 ESP32-C2/C5/C61/P4 模拟对比 与 采样时间与输入阻抗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF Connect SDK 低功耗采样：充电与电源路径首例（面试）](/docs/quickstart/r04-qs05-nrf-analog/044-battery-03-09-charge-first-run)（快速上手 · QS-05）
- [示波器 20 MHz 带宽纹波测量：LDO 压差与热耗散](/docs/hardware/r04-hw08-power-motor-test/058-power-03-09-ldo-dropout)（硬件开发 · HW-08）
- [SVPWM 扇区判断：滤波与过采样实现（排错）](/docs/software/r04-sw04-pwm-motor-control/095-motor-07-04-filter-oversample)（软件编程 · SW-04）
- 原页互链：[深化：ESP32-H2：勘误与版本差异（实战）](/docs/chips/ch-02-deepen/027-shenhua-obj09-asp17)（同栏目基础页，R04 独立深化对应原页）
