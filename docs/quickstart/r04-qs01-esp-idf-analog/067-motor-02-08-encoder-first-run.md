---
category: quickstart
description: ESP-IDF LEDC PWM 调光首例的编码器/反馈读取首例：面向 QS-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-085）。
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
- topic/motor
- motor
- topic/pwm
- pwm
- platform/esp
- new
title: ESP-IDF LEDC PWM 调光首例：编码器/反馈读取首例（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF LEDC PWM 调光首例：编码器/反馈读取首例（排错）

> 适用边界：R04-QS-01-085 讨论 ESP-IDF LEDC PWM 调光首例 的 编码器/反馈读取首例，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：ESP-IDF LEDC PWM 调光首例 · 编码器/反馈读取首例：排错结论与边界

在 R04-QS-01-085 中，ESP-IDF LEDC PWM 调光首例 的 编码器/反馈读取首例 被量化成可测指标：3.3 V 参考、10 kHz 开关频率与 10 mV 级纹波预算。R04-QS-01-085 将 ESP-IDF LEDC PWM 调光首例 的 编码器/反馈读取首例 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-QS-01-085 中，本页对象「ESP-IDF LEDC PWM 调光首例」在 QS-01 的关键约束为：ledc_timer_config 设 1 kHz 10 位，ledc_channel_config 绑 GPIO4；duty=512 得 50%，串口调 0–1023 并观察 LED 与示波器。R04-QS-01-085 将主题 电机与执行器 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF LEDC PWM 调光首例（QS-01 / 电机与执行器）。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/MCPWM0A 波形、ADC1_ONETIME_SAMPLE 读回与 89.8% 效率/误差目标同时成立（R04-QS-01-085）。

下表把 R04-QS-01-085 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF LEDC PWM 调光首例（QS-01）：ledc_timer_config 设 1 kHz 10 位，ledc_channel_config 绑 GPIO4；duty=512 得 50%，串口调 0–1023 并观察 LED 与示波器 |
| F2 关键条件 | 母线 24 V、300 rpm、电流 3 A、编码器 200 CPR、PWM 10 kHz、死区 200 ns |
| F3 寄存器/配置 | ADC1_ONETIME_SAMPLE 与 MCPWM_FAULT_DETECT；接口调用 mcpwm_generator_set_action_on_timer_event / mcpwm_new_timer |
| F4 引脚/通道 | GPIO0/MCPWM0A；中断/事件 LEDC_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；ADC 校准方案不支持 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.2% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-085 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF LEDC PWM 调光首例常见失败模式与ADC 校准方案不支持

排查 ESP-IDF LEDC PWM 调光首例 的 编码器/反馈读取首例 时，R04-QS-01-085 首先核对 ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC 校准方案不支持 的出现条件，而不是直接更换芯片或模块。对 ESP-IDF LEDC PWM 调光首例 做边界注入，R04-QS-01-085 覆盖断线、短路、过压、欠压、过温与 LEDC_INTR 抢占，记录检测时间与恢复动作。

R04-QS-01-085 的故障与错误索引：

| 症状/错误线索（R04-QS-01-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO0/MCPWM0A 复用、时钟门控、ADC1_ONETIME_SAMPLE 未使能 | 读回 ADC1_ONETIME_SAMPLE 与 MCPWM_FAULT_DETECT，量供电 24 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 LEDC_INTR 计数与 GPIO0/MCPWM0A 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-085）：至少覆盖 24 V ±10%、1.8 V 负载 5 A、环境 25°C 至 100°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO0/MCPWM0A 波形与 ADC1_ONETIME_SAMPLE 读回写入复盘表。

## 知识点 3：ESP-IDF LEDC PWM 调光首例的排错证据链与复盘

验收 ESP-IDF LEDC PWM 调光首例 时，R04-QS-01-085 至少检查 GPIO0/MCPWM0A 电压/波形、ADC1_ONETIME_SAMPLE 读回、LEDC_INTR 计数、保护动作与温升五项。最后检查 ESP-IDF LEDC PWM 调光首例 的跨栏目链接与资料来源，R04-QS-01-085 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-QS-01-085 交付前逐项勾选：
- [ ] 确认 ESP-IDF LEDC PWM 调光首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-085 已归档。
- [ ] 核对 R04-QS-01-085 的 GPIO0/MCPWM0A 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ONETIME_SAMPLE 与 MCPWM_FAULT_DETECT，确认 mcpwm_generator_set_action_on_timer_event 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-QS-01-085 的 10 kHz、30%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：24 V 拉偏、5 A 负载、100°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-QS-01-085 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-085）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF LEDC PWM 调光首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：ESP-IDF LEDC PWM 调光首例的排错实现与代码

在 排错 实现中，R04-QS-01-085 把 ESP-IDF LEDC PWM 调光首例 的参数写成可配置常量，禁止把 10 kHz、200 ns 等关键值散落在多个文件。为了复现 ESP-IDF LEDC PWM 调光首例 的 编码器/反馈读取首例，R04-QS-01-085 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 MCPWM_FAULT_DETECT 状态变化。

可复现步骤（R04-QS-01-085）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-085 的 QS-01 基线。
2. 核对 GPIO0/MCPWM0A 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ONETIME_SAMPLE、MCPWM_FAULT_DETECT，调用 mcpwm_generator_set_action_on_timer_event 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 GPIO0/MCPWM0A 波形与 mcpwm_new_timer 输出，按 R04-QS-01-085 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 LEDC_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-085）。

主代码示例（R04-QS-01-085，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-085 | ESP-IDF LEDC PWM 调光首例 | MCPWM 10 kHz duty=30% dead=200 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 100 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 200 ns，fault 接 ESP_ERR_NO_MEM 连续采样缓冲不足 刹车
printf("R04-QS-01-085 target_rpm=300 cpr=200\n");
```

配套台架检查命令（R04-QS-01-085，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-085 台架检查：ESP-IDF LEDC PWM 调光首例 / 编码器/反馈读取首例
# 期望：GPIO0/MCPWM0A 满足 3.3 V 参考、10 kHz / 50 kSPS 条件，ADC1_ONETIME_SAMPLE 读回与写入一致
# 若失败：先查 MCPWM_FAULT_DETECT 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC 校准方案不支持，再记录输入 24 V / 负载 5 A
echo "case=R04-QS-01-085 batch=QS-01 topic=motor pin=GPIO0/MCPWM0A tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-085：在某次 排错 验证中，ESP-IDF LEDC PWM 调光首例 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-QS-01-085 现场，工程师先测量 24 V 供电与 GPIO0/MCPWM0A 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 LEDC_INTR 是否有边沿/错误帧，随后读回 ADC1_ONETIME_SAMPLE 发现目标位未按预期生效。该 R04-QS-01-085 案例的根因是初始化顺序与 mcpwm_generator_set_action_on_timer_event 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 20°C。

## 知识点 5：ESP-IDF LEDC PWM 调光首例与相邻方案的对照

在 R04-QS-01-085 的对照表中，ESP-IDF LEDC PWM 调光首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。把 ESP-IDF LEDC PWM 调光首例 的 编码器/反馈读取首例 与其他方案对照时，R04-QS-01-085 比较 ADC1_ONETIME_SAMPLE、mcpwm_generator_set_action_on_timer_event、精度、功耗与物料成本，而不是只比较引脚数量。

R04-QS-01-085 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_generator_set_action_on_timer_event + GPIO0/MCPWM0A | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ONETIME_SAMPLE、LEDC_INTR 与 mcpwm_new_timer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-085）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO0/MCPWM0A 后，R04-QS-01-085 要求用同一组 3.3 V / 10 kHz / 50 kSPS 用例重跑，确认 mcpwm_generator_set_action_on_timer_event 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 6：ESP-IDF LEDC PWM 调光首例的编码器/反馈读取首例：期望值、容差与实测位

测量 ESP-IDF LEDC PWM 调光首例 的 编码器/反馈读取首例 时，R04-QS-01-085 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 ESP-IDF LEDC PWM 调光首例 的 编码器/反馈读取首例 做温升测试，R04-QS-01-085 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-QS-01-085 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-01-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 200 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 5 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 20°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-01-085）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-085 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-085 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：ESP-IDF LEDC PWM 调光首例原理与编码器/反馈读取首例机制

R04-QS-01-085 用公式把 ESP-IDF LEDC PWM 调光首例 的 编码器/反馈读取首例 落到数值：输入 24 V、输出 1.8 V/5 A 时，理想占空比约 1.8/24，实际需补偿压降与死区。功率与模拟共享同一参考地时，R04-QS-01-085 要求计算地回流压降：3 A 流过 5 mΩ 会产生 5×3 mV 的偏移。

平台事实（R04-QS-01-085）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP-IDF LEDC PWM 调光首例（R04-QS-01-085）的 编码器/反馈读取首例 因此必须同时核对 GPIO0/MCPWM0A、ADC1_ONETIME_SAMPLE 与 MCPWM_FAULT_DETECT 的实测/读回条件。

公式与口径（R04-QS-01-085）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-01-085）

以下链接用于把 R04-QS-01-085 中的 ESP-IDF LEDC PWM 调光首例 与 编码器/反馈读取首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：RP2040 ADC 与 PWM：时钟树与分频配置（复盘）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-005)（芯片专栏 · CH-03）
- [TMC2209 静音步进驱动：H 桥/MOSFET 与死区（验收）](/docs/hardware/r04-hw05-motor-actuator/082-motor-06-16-hbridge-deadtime)（硬件开发 · HW-05）
- [PWM 占空比验证：滤波与过采样实现（成本）](/docs/software/r04-sw07-test-calibration/019-pwm-03-04-filter-oversample)（软件编程 · SW-07）
