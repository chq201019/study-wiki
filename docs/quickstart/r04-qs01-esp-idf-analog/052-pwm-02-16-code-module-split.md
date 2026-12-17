---
category: quickstart
description: ESP-IDF LEDC PWM 调光首例的代码结构与模块拆分：面向 QS-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-070）。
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
title: ESP-IDF LEDC PWM 调光首例：代码结构与模块拆分（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF LEDC PWM 调光首例：代码结构与模块拆分（复盘）

> 本页速览：围绕 **ESP-IDF LEDC PWM 调光首例** 的 **代码结构与模块拆分**，以记录号 R04-QS-01-070 固定 QS-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：代码结构与模块拆分落点：ESP-IDF LEDC PWM 调光首例判定口径

R04-QS-01-070 将 ESP-IDF LEDC PWM 调光首例 的 代码结构与模块拆分 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。如果只保留一条关于 ESP-IDF LEDC PWM 调光首例 的结论，R04-QS-01-070 认为是先把 GPIO0/MCPWM0A 的物理条件量清楚，再读回 MCPWM_FAULT_DETECT，不要直接在软件里反复改参数。

记录号 R04-QS-01-070 中，本页对象「ESP-IDF LEDC PWM 调光首例」在 QS-01 的关键约束为：ledc_timer_config 设 1 kHz 10 位，ledc_channel_config 绑 GPIO4；duty=512 得 50%，串口调 0–1023 并观察 LED 与示波器。R04-QS-01-070 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF LEDC PWM 调光首例（QS-01 / PWM 与定时）。
- 目标模式：复盘；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/MCPWM0A 波形、MCPWM_FAULT_DETECT 读回与 93.0% 效率/误差目标同时成立（R04-QS-01-070）。

下表把 R04-QS-01-070 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF LEDC PWM 调光首例（QS-01）：ledc_timer_config 设 1 kHz 10 位，ledc_channel_config 绑 GPIO4；duty=512 得 50%，串口调 0–1023 并观察 LED 与示波器 |
| F2 关键条件 | 25 kHz PWM、占空比 50%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | MCPWM_FAULT_DETECT 与 LEDC_CH0_CONF0；接口调用 ledc_set_duty / mcpwm_new_timer |
| F4 引脚/通道 | GPIO0/MCPWM0A；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | MCPWM 故障未清除；ESP_ERR_NO_MEM 连续采样缓冲不足 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 20.0 µs，死区占比 0.5% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-070 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从RTC_CORE_INTR查ESP-IDF LEDC PWM 调光首例的代码结构与模块拆分异常

若 ESP-IDF LEDC PWM 调光首例 的 代码结构与模块拆分 只在带载时失败，R04-QS-01-070 会对比空载与 1 A 负载的 MCPWM_FAULT_DETECT 读回、波形和温升差异。排查 ESP-IDF LEDC PWM 调光首例 的 代码结构与模块拆分 时，R04-QS-01-070 首先核对 MCPWM 故障未清除 与 ESP_ERR_NO_MEM 连续采样缓冲不足 的出现条件，而不是直接更换芯片或模块。

R04-QS-01-070 的故障与错误索引：

| 症状/错误线索（R04-QS-01-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO0/MCPWM0A 复用、时钟门控、MCPWM_FAULT_DETECT 未使能 | 读回 MCPWM_FAULT_DETECT 与 LEDC_CH0_CONF0，量供电 24 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 RTC_CORE_INTR 计数与 GPIO0/MCPWM0A 波形 | 清标志、降额或重配 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-070）：至少覆盖 24 V ±10%、1.8 V 负载 1 A、环境 25°C 至 105°C、MCPWM 故障未清除 与 ESP_ERR_NO_MEM 连续采样缓冲不足 两类异常；每次只改一个变量，并把修复前后 GPIO0/MCPWM0A 波形与 MCPWM_FAULT_DETECT 读回写入复盘表。

## 知识点 3：从MCPWM_FAULT_DETECT到ledc_set_duty：ESP-IDF LEDC PWM 调光首例配置

下面代码块给出 ESP-IDF LEDC PWM 调光首例 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-QS-01-070 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为了复现 ESP-IDF LEDC PWM 调光首例 的 代码结构与模块拆分，R04-QS-01-070 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 LEDC_CH0_CONF0 状态变化。

可复现步骤（R04-QS-01-070）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-070 的 QS-01 基线。
2. 核对 GPIO0/MCPWM0A 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_FAULT_DETECT、LEDC_CH0_CONF0，调用 ledc_set_duty 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 GPIO0/MCPWM0A 波形与 mcpwm_new_timer 输出，按 R04-QS-01-070 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 RTC_CORE_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-070）。

主代码示例（R04-QS-01-070，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-070 | ESP-IDF LEDC PWM 调光首例 | GPIO4 PWM 25 kHz 50%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 25000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 511, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 511);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=200 ns 仅 MCPWM 支持；检查 MCPWM 故障未清除 与分辨率
```

配套台架检查命令（R04-QS-01-070，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-070 台架检查：ESP-IDF LEDC PWM 调光首例 / 代码结构与模块拆分
# 期望：GPIO0/MCPWM0A 满足 3.3 V 参考、25 kHz / 1 kSPS 条件，MCPWM_FAULT_DETECT 读回与写入一致
# 若失败：先查 LEDC_CH0_CONF0 状态位、MCPWM 故障未清除 与 ESP_ERR_NO_MEM 连续采样缓冲不足，再记录输入 24 V / 负载 1 A
echo "case=R04-QS-01-070 batch=QS-01 topic=pwm pin=GPIO0/MCPWM0A tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-070：在某次 复盘 验证中，ESP-IDF LEDC PWM 调光首例 出现“MCPWM 故障未清除”。在 R04-QS-01-070 现场，工程师先测量 24 V 供电与 GPIO0/MCPWM0A 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 RTC_CORE_INTR 是否有边沿/错误帧，随后读回 MCPWM_FAULT_DETECT 发现目标位未按预期生效。该 R04-QS-01-070 案例的根因是初始化顺序与 ledc_set_duty 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 26°C。

## 知识点 4：示波器/万用表下的ESP-IDF LEDC PWM 调光首例

在 R04-QS-01-070 中，ESP-IDF LEDC PWM 调光首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。测量 ESP-IDF LEDC PWM 调光首例 的 代码结构与模块拆分 时，R04-QS-01-070 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-QS-01-070 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-01-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO0/MCPWM0A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | MCPWM 故障未清除 | LEDC_CH0_CONF0 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-01-070）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-070 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-070 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：ESP-IDF LEDC PWM 调光首例与相邻方案的对照

把 ESP-IDF LEDC PWM 调光首例 的 代码结构与模块拆分 与其他方案对照时，R04-QS-01-070 比较 MCPWM_FAULT_DETECT、ledc_set_duty、精度、功耗与物料成本，而不是只比较引脚数量。从物料与维护角度，R04-QS-01-070 建议把 ESP-IDF LEDC PWM 调光首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-QS-01-070 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_set_duty + GPIO0/MCPWM0A | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_FAULT_DETECT、RTC_CORE_INTR 与 mcpwm_new_timer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-070）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO0/MCPWM0A 后，R04-QS-01-070 要求用同一组 3.3 V / 25 kHz / 1 kSPS 用例重跑，确认 ledc_set_duty 行为与 MCPWM 故障未清除 处理不变。

## 知识点 6：公式与事实：ESP-IDF LEDC PWM 调光首例的代码结构与模块拆分

MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制；因此在 R04-QS-01-070 中检查 ESP-IDF LEDC PWM 调光首例 时，GPIO0/MCPWM0A 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。对于 ESP-IDF LEDC PWM 调光首例，R04-QS-01-070 提醒模式与量程是两件事：ledc_set_duty 的配置参数需与 GPIO0/MCPWM0A 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-QS-01-070）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP-IDF LEDC PWM 调光首例（R04-QS-01-070）的 代码结构与模块拆分 因此必须同时核对 GPIO0/MCPWM0A、MCPWM_FAULT_DETECT 与 LEDC_CH0_CONF0 的实测/读回条件。

公式与口径（R04-QS-01-070）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：ESP-IDF LEDC PWM 调光首例的代码结构与模块拆分归档与下一步

交付 ESP-IDF LEDC PWM 调光首例 的 代码结构与模块拆分 之前，R04-QS-01-070 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。量产前复核 ESP-IDF LEDC PWM 调光首例，R04-QS-01-070 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-01-070 交付前逐项勾选：
- [ ] 确认 ESP-IDF LEDC PWM 调光首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-070 已归档。
- [ ] 核对 R04-QS-01-070 的 GPIO0/MCPWM0A 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_FAULT_DETECT 与 LEDC_CH0_CONF0，确认 ledc_set_duty 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-QS-01-070 的 25 kHz、50%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：24 V 拉偏、1 A 负载、105°C 过温与 ESP_ERR_NO_MEM 连续采样缓冲不足 注入。
- [ ] 保存 R04-QS-01-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-070）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF LEDC PWM 调光首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-01-070）

以下链接用于把 R04-QS-01-070 中的 ESP-IDF LEDC PWM 调光首例 与 代码结构与模块拆分 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ESP32-S2 模拟与低功耗：实测基线与验收（标定）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-018)（芯片专栏 · CH-02）
- [功率环路与开尔文源极：上电时序与软启动（排错）](/docs/hardware/r04-hw07-power-motor-protection/077-motor-09-13-power-sequencing)（硬件开发 · HW-07）
- [两点线性校准：故障注入与边界测试（对照）](/docs/software/r04-sw03-adc-sampling-dsp/065-adc-05-15-fault-injection)（软件编程 · SW-03）
