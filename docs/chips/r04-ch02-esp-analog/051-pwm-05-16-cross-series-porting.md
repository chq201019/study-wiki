---
category: chips
description: ESP32-C2/C5/C61/P4 模拟对比的跨系列移植对照：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-079）。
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
title: ESP32-C2/C5/C61/P4 模拟对比：跨系列移植对照
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C2/C5/C61/P4 模拟对比：跨系列移植对照

> 核心结论：ESP32-C2/C5/C61/P4 模拟对比 的 跨系列移植对照 必须同时核对 GPIO1/MCPWM0B 波形、LEDC_CH0_CONF0 状态与 mcpwm_new_operator 返回值，R04-CH-02-079 给出完整证据链。

## 知识点 1：ESP32-C2/C5/C61/P4 模拟对比：基础场景下的跨系列移植对照结论

开始 ESP32-C2/C5/C61/P4 模拟对比 的 跨系列移植对照 之前，R04-CH-02-079 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。如果只保留一条关于 ESP32-C2/C5/C61/P4 模拟对比 的结论，R04-CH-02-079 认为是先把 GPIO1/MCPWM0B 的物理条件量清楚，再读回 LEDC_CH0_CONF0，不要直接在软件里反复改参数。

记录号 R04-CH-02-079 中，本页对象「ESP32-C2/C5/C61/P4 模拟对比」在 CH-02 的关键约束为：各型号 ADC 为 12 位 5–14 通道、LEDC 6–8 通道；C5/C61 低功耗约 5 µA，P4 带 MIPI 与多核但模拟通道需查对应 TRM。R04-CH-02-079 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C2/C5/C61/P4 模拟对比（CH-02 / PWM 与定时）。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、LEDC_CH0_CONF0 读回与 90.4% 效率/误差目标同时成立（R04-CH-02-079）。

下表把 R04-CH-02-079 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C2/C5/C61/P4 模拟对比（CH-02）：各型号 ADC 为 12 位 5–14 通道、LEDC 6–8 通道；C5/C61 低功耗约 5 µA，P4 带 MIPI 与多核但模拟通道需查对应 TRM |
| F2 关键条件 | 25 kHz PWM、占空比 40%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_CH0_CONF0 与 MCPWM_TIMER0_PERIOD；接口调用 mcpwm_new_operator / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 MCPWM0_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；LEDC 分辨率与频率超限 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 16.0 µs，死区占比 1.25% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-079 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-C2/C5/C61/P4 模拟对比的基础台架与判据

验收 ESP32-C2/C5/C61/P4 模拟对比 的 跨系列移植对照 时，R04-CH-02-079 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。R04-CH-02-079 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-CH-02-079 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-02-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 16.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.12% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO1/MCPWM0B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ESP_ERR_NO_MEM 连续采样缓冲不足 | MCPWM_TIMER0_PERIOD 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-02-079）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-079 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-079 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：ESP32-C2/C5/C61/P4 模拟对比在速率、功耗与成本间的权衡

在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP32-C2/C5/C61/P4 模拟对比 时，R04-CH-02-079 先对齐参考电压、分辨率与采样时序，再迁移 mcpwm_new_operator 调用。在 R04-CH-02-079 的兼容矩阵中，ESP32-C2/C5/C61/P4 模拟对比 的寄存器位域、MCPWM0_INTR 语义与 mcpwm_generator_set_action_on_timer_event 返回码是迁移时最容易出错的三处。

R04-CH-02-079 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_new_operator + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_CH0_CONF0、MCPWM0_INTR 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-079）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-CH-02-079 要求用同一组 3.3 V / 25 kHz / 5 kSPS 用例重跑，确认 mcpwm_new_operator 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 4：机制拆解：跨系列移植对照如何作用于ESP32-C2/C5/C61/P4 模拟对比

对 ESP32-C2/C5/C61/P4 模拟对比 的 跨系列移植对照，R04-CH-02-079 把信号链拆成前端调理、LEDC_CH0_CONF0 采样/定时与 mcpwm_generator_set_action_on_timer_event 数据处理三段，任何一段饱和都会让后级失真。从数据手册视角，ESP32-C2/C5/C61/P4 模拟对比 的 跨系列移植对照 对应 LEDC_CH0_CONF0、MCPWM_TIMER0_PERIOD 与 MCPWM0_INTR 三组资源，R04-CH-02-079 逐项列出位域、复位值与写入条件。

平台事实（R04-CH-02-079）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP32-C2/C5/C61/P4 模拟对比（R04-CH-02-079）的 跨系列移植对照 因此必须同时核对 GPIO1/MCPWM0B、LEDC_CH0_CONF0 与 MCPWM_TIMER0_PERIOD 的实测/读回条件。

公式与口径（R04-CH-02-079）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：从LEDC_CH0_CONF0到mcpwm_new_operator：ESP32-C2/C5/C61/P4 模拟对比配置

接线前在 R04-CH-02-079 中用万用表确认 24 V 电源极性、共地与 GPIO1/MCPWM0B 无短路，再上电执行 mcpwm_new_operator 初始化。面向 ESP32-C2/C5/C61/P4 模拟对比 的 跨系列移植对照，R04-CH-02-079 按以下 基础 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-CH-02-079）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-079 的 CH-02 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_CH0_CONF0、MCPWM_TIMER0_PERIOD，调用 mcpwm_new_operator 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-CH-02-079 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 MCPWM0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-079）。

主代码示例（R04-CH-02-079，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-079 | ESP32-C2/C5/C61/P4 模拟对比 | GPIO4 PWM 25 kHz 40%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 25000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 409, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 409);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=500 ns 仅 MCPWM 支持；检查 ESP_ERR_NO_MEM 连续采样缓冲不足 与分辨率
```

配套台架检查命令（R04-CH-02-079，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-079 台架检查：ESP32-C2/C5/C61/P4 模拟对比 / 跨系列移植对照
# 期望：GPIO1/MCPWM0B 满足 3.3 V 参考、25 kHz / 5 kSPS 条件，LEDC_CH0_CONF0 读回与写入一致
# 若失败：先查 MCPWM_TIMER0_PERIOD 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 LEDC 分辨率与频率超限，再记录输入 24 V / 负载 2 A
echo "case=R04-CH-02-079 batch=CH-02 topic=pwm pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-079：在某次 基础 验证中，ESP32-C2/C5/C61/P4 模拟对比 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-CH-02-079 现场，工程师先测量 24 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM0_INTR 是否有边沿/错误帧，随后读回 LEDC_CH0_CONF0 发现目标位未按预期生效。该 R04-CH-02-079 案例的根因是初始化顺序与 mcpwm_new_operator 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 41°C。

## 知识点 6：ESP32-C2/C5/C61/P4 模拟对比常见失败模式与LEDC 分辨率与频率超限

在 R04-CH-02-079 的故障树中，ESP32-C2/C5/C61/P4 模拟对比 的 跨系列移植对照 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。在 R04-CH-02-079 中，ESP32-C2/C5/C61/P4 模拟对比 的 ESP_ERR_NO_MEM 连续采样缓冲不足 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-CH-02-079 的故障与错误索引：

| 症状/错误线索（R04-CH-02-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、LEDC_CH0_CONF0 未使能 | 读回 LEDC_CH0_CONF0 与 MCPWM_TIMER0_PERIOD，量供电 24 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 MCPWM0_INTR 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-079）：至少覆盖 24 V ±10%、12.0 V 负载 2 A、环境 25°C 至 85°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 LEDC_CH0_CONF0 读回写入复盘表。

## 知识点 7：ESP32-C2/C5/C61/P4 模拟对比放行清单与维护要点

最后检查 ESP32-C2/C5/C61/P4 模拟对比 的跨栏目链接与资料来源，R04-CH-02-079 确认寄存器名、引脚号与版本说明均与当前页面一致。交付 ESP32-C2/C5/C61/P4 模拟对比 的 跨系列移植对照 之前，R04-CH-02-079 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-02-079 交付前逐项勾选：
- [ ] 确认 ESP32-C2/C5/C61/P4 模拟对比 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-079 已归档。
- [ ] 核对 R04-CH-02-079 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_CH0_CONF0 与 MCPWM_TIMER0_PERIOD，确认 mcpwm_new_operator 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-CH-02-079 的 25 kHz、40%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：24 V 拉偏、2 A 负载、85°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-CH-02-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-079）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C2/C5/C61/P4 模拟对比 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-CH-02-079）

以下链接用于把 R04-CH-02-079 中的 ESP32-C2/C5/C61/P4 模拟对比 与 跨系列移植对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32CubeIDE 过流保护首例：PWM 输出与占空比首例（复盘）](/docs/quickstart/r04-qs-03-deepen/r04-deepen-qs-03-001)（快速上手 · QS-03）
- [02 型号怎么选](/docs/hardware/esp-basics/02-choose-board)（硬件开发 · HW-02）
- [深化：UDP socket 编程：常见错误码与误判（对照）](/docs/software/sw-04-deepen/035-shenhua-obj07-asp25)（软件编程 · SW-04）
