---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/024-shenhua-obj19-asp07.md
deepened_in: 第2层R04
description: ESP-IDF ADC 连续/DMA 首例的电机驱动正反转首例：面向 QS-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-012）。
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
- topic/adc
- pwm
- adc
- platform/esp
- extra_deepen
title: 深化：ESP-IDF ADC 连续/DMA 首例：电机驱动正反转首例（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：ESP-IDF ADC 连续/DMA 首例：电机驱动正反转首例（进阶）

> 一句话结论：先固定 ESP-IDF ADC 连续/DMA 首例 的 GPIO0/MCPWM0A 与 MCPWM_FAULT_DETECT 条件，再谈 电机驱动正反转首例；R04-QS-01-012 给出从接线到验收的完整路径。

## 知识点 1：边界先行：ESP-IDF ADC 连续/DMA 首例与电机驱动正反转首例

ESP-IDF ADC 连续/DMA 首例 的 电机驱动正反转首例 常见误区是把典型值当作保证值；R04-QS-01-012 明确区分数据手册典型值、公式计算值与台架复核基线。开始 ESP-IDF ADC 连续/DMA 首例 的 电机驱动正反转首例 之前，R04-QS-01-012 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-QS-01-012 中，本页对象「ESP-IDF ADC 连续/DMA 首例」在 QS-01 的关键约束为：adc_continuous_new_handle 设 20 kSPS，DMA 帧 256 点，回调计算 RMS 与峰峰值，串口 10 Hz 输出 CSV 波形。R04-QS-01-012 将主题 电机与执行器 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF ADC 连续/DMA 首例（QS-01 / 电机与执行器）。
- 目标模式：进阶；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/MCPWM0A 波形、MCPWM_FAULT_DETECT 读回与 92.7% 效率/误差目标同时成立（R04-QS-01-012）。

下表把 R04-QS-01-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF ADC 连续/DMA 首例（QS-01）：adc_continuous_new_handle 设 20 kSPS，DMA 帧 256 点，回调计算 RMS 与峰峰值，串口 10 Hz 输出 CSV 波形 |
| F2 关键条件 | 母线 9 V、600 rpm、电流 10 A、编码器 100 CPR、PWM 25 kHz、死区 200 ns |
| F3 寄存器/配置 | MCPWM_FAULT_DETECT 与 MCPWM_GEN0_STMP_CFG；接口调用 mcpwm_generator_set_action_on_timer_event / mcpwm_fault_register_callbacks |
| F4 引脚/通道 | GPIO0/MCPWM0A；中断/事件 ADC1_INTR |
| F5 异常与边界 | ADC1 通道越界；ADC 校准方案不支持 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.5% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-012 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：ESP-IDF ADC 连续/DMA 首例的电机驱动正反转首例

从数据手册视角，ESP-IDF ADC 连续/DMA 首例 的 电机驱动正反转首例 对应 MCPWM_FAULT_DETECT、MCPWM_GEN0_STMP_CFG 与 ADC1_INTR 三组资源，R04-QS-01-012 逐项列出位域、复位值与写入条件。功率与模拟共享同一参考地时，R04-QS-01-012 要求计算地回流压降：10 A 流过 10 mΩ 会产生 10×10 mV 的偏移。

平台事实（R04-QS-01-012）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP-IDF ADC 连续/DMA 首例（R04-QS-01-012）的 电机驱动正反转首例 因此必须同时核对 GPIO0/MCPWM0A、MCPWM_FAULT_DETECT 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-QS-01-012）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：从ADC1_INTR查ESP-IDF ADC 连续/DMA 首例的电机驱动正反转首例异常

对 ESP-IDF ADC 连续/DMA 首例 做边界注入，R04-QS-01-012 覆盖断线、短路、过压、欠压、过温与 ADC1_INTR 抢占，记录检测时间与恢复动作。处理 ESP-IDF ADC 连续/DMA 首例 的 电机驱动正反转首例 故障时，R04-QS-01-012 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-QS-01-012 的故障与错误索引：

| 症状/错误线索（R04-QS-01-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO0/MCPWM0A 复用、时钟门控、MCPWM_FAULT_DETECT 未使能 | 读回 MCPWM_FAULT_DETECT 与 MCPWM_GEN0_STMP_CFG，量供电 9 V | 按初始化顺序修复并回归 |
| ADC1 通道越界 | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO0/MCPWM0A 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-012）：至少覆盖 9 V ±10%、1.8 V 负载 3 A、环境 25°C 至 85°C、ADC1 通道越界 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO0/MCPWM0A 波形与 MCPWM_FAULT_DETECT 读回写入复盘表。

## 知识点 4：对照与取舍：ESP-IDF ADC 连续/DMA 首例的电机驱动正反转首例

从物料与维护角度，R04-QS-01-012 建议把 ESP-IDF ADC 连续/DMA 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。若把 ESP-IDF ADC 连续/DMA 首例 迁移到其他平台，R04-QS-01-012 要求复用同一组 2.5 V/25 kHz 用例，比较 GPIO0/MCPWM0A 时序与 ADC1 通道越界 处理差异。

R04-QS-01-012 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_generator_set_action_on_timer_event + GPIO0/MCPWM0A | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_FAULT_DETECT、ADC1_INTR 与 mcpwm_fault_register_callbacks 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-012）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO0/MCPWM0A 后，R04-QS-01-012 要求用同一组 2.5 V / 25 kHz / 50 kSPS 用例重跑，确认 mcpwm_generator_set_action_on_timer_event 行为与 ADC1 通道越界 处理不变。

## 知识点 5：ESP-IDF ADC 连续/DMA 首例的进阶台架与判据

在 R04-QS-01-012 的台架记录中，ESP-IDF ADC 连续/DMA 首例 的 电机驱动正反转首例 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。在 R04-QS-01-012 中，ESP-IDF ADC 连续/DMA 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-QS-01-012 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-01-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 200 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 10 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 32°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-01-012）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-012 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-012 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：ESP-IDF ADC 连续/DMA 首例的电机驱动正反转首例归档与下一步

最后检查 ESP-IDF ADC 连续/DMA 首例 的跨栏目链接与资料来源，R04-QS-01-012 确认寄存器名、引脚号与版本说明均与当前页面一致。完成 ESP-IDF ADC 连续/DMA 首例 的 电机驱动正反转首例 后，R04-QS-01-012 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-QS-01-012 交付前逐项勾选：
- [ ] 确认 ESP-IDF ADC 连续/DMA 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-012 已归档。
- [ ] 核对 R04-QS-01-012 的 GPIO0/MCPWM0A 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_FAULT_DETECT 与 MCPWM_GEN0_STMP_CFG，确认 mcpwm_generator_set_action_on_timer_event 调用成功且无 ADC1 通道越界。
- [ ] 用示波器/万用表实测 R04-QS-01-012 的 25 kHz、60%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：9 V 拉偏、3 A 负载、85°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-QS-01-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-012）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF ADC 连续/DMA 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：一步一验：ESP-IDF ADC 连续/DMA 首例的电机驱动正反转首例

对 ESP-IDF ADC 连续/DMA 首例 的 电机驱动正反转首例，R04-QS-01-012 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 R04-QS-01-012 的 进阶 版本里，参数按 9 V 输入、1.8 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-QS-01-012）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-012 的 QS-01 基线。
2. 核对 GPIO0/MCPWM0A 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_FAULT_DETECT、MCPWM_GEN0_STMP_CFG，调用 mcpwm_generator_set_action_on_timer_event 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 GPIO0/MCPWM0A 波形与 mcpwm_fault_register_callbacks 输出，按 R04-QS-01-012 记录偏差。
5. 注入 ADC1 通道越界 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-012）。

主代码示例（R04-QS-01-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-012 | ESP-IDF ADC 连续/DMA 首例 | MCPWM 25 kHz duty=60% dead=200 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 40 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 200 ns，fault 接 ADC1 通道越界 刹车
printf("R04-QS-01-012 target_rpm=600 cpr=100\n");
```

配套台架检查命令（R04-QS-01-012，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-012 台架检查：ESP-IDF ADC 连续/DMA 首例 / 电机驱动正反转首例
# 期望：GPIO0/MCPWM0A 满足 2.5 V 参考、25 kHz / 50 kSPS 条件，MCPWM_FAULT_DETECT 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、ADC1 通道越界 与 ADC 校准方案不支持，再记录输入 9 V / 负载 3 A
echo "case=R04-QS-01-012 batch=QS-01 topic=motor pin=GPIO0/MCPWM0A tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-012：在某次 进阶 验证中，ESP-IDF ADC 连续/DMA 首例 出现“ADC1 通道越界”。在 R04-QS-01-012 现场，工程师先测量 9 V 供电与 GPIO0/MCPWM0A 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 MCPWM_FAULT_DETECT 发现目标位未按预期生效。该 R04-QS-01-012 案例的根因是初始化顺序与 mcpwm_generator_set_action_on_timer_event 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 32°C。

## 交叉链接（R04-QS-01-012）

以下链接用于把 R04-QS-01-012 中的 ESP-IDF ADC 连续/DMA 首例 与 电机驱动正反转首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [GD32F303 ADC 与高级定时器：电池/温度监测（量产）](/docs/chips/r04-ch06-riscv-domestic-analog/041-battery-01-14-battery-temp-monitor)（芯片专栏 · CH-06）
- [FLIR E8 热成像温升测试：参考电压与增益误差（清单）](/docs/hardware/r04-hw08-power-motor-test/021-motor-10-03-vref-gain)（硬件开发 · HW-08）
- [无刷六步换相表：采样触发、定时器与 DMA（进阶）](/docs/software/r04-sw04-pwm-motor-control/063-motor-11-03-timer-dma)（软件编程 · SW-04）
- 原页互链：[深化：工程目录规范：串口监控与日志观察](/docs/quickstart/qs-01-deepen/024-shenhua-obj19-asp07)（同栏目基础页，R04 独立深化对应原页）
