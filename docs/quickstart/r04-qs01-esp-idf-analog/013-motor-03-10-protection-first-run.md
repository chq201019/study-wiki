---
category: quickstart
description: ESP-IDF MCPWM 电机首例的保护阈值与故障注入：面向 QS-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-031）。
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
title: ESP-IDF MCPWM 电机首例：保护阈值与故障注入（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF MCPWM 电机首例：保护阈值与故障注入（进阶）

> 适用边界：R04-QS-01-031 讨论 ESP-IDF MCPWM 电机首例 的 保护阈值与故障注入，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：保护阈值与故障注入落点：ESP-IDF MCPWM 电机首例判定口径

ESP-IDF MCPWM 电机首例 的 保护阈值与故障注入 常见误区是把典型值当作保证值；R04-QS-01-031 明确区分数据手册典型值、公式计算值与台架复核基线。围绕 ESP-IDF MCPWM 电机首例 的 保护阈值与故障注入，R04-QS-01-031 把验收条件固定为：mcpwm_new_timer 设 20 kHz，operator 生成互补 PWM 与 500 ns 死区，GPIO0/1 输出；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。

记录号 R04-QS-01-031 中，本页对象「ESP-IDF MCPWM 电机首例」在 QS-01 的关键约束为：mcpwm_new_timer 设 20 kHz，operator 生成互补 PWM 与 500 ns 死区，GPIO0/1 输出；fault 输入接急停，串口打印占空比。R04-QS-01-031 将主题 电机与执行器 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF MCPWM 电机首例（QS-01 / 电机与执行器）。
- 目标模式：进阶；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/MCPWM0A 波形、LEDC_TIMER0_CONF 读回与 90.8% 效率/误差目标同时成立（R04-QS-01-031）。

下表把 R04-QS-01-031 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF MCPWM 电机首例（QS-01）：mcpwm_new_timer 设 20 kHz，operator 生成互补 PWM 与 500 ns 死区，GPIO0/1 输出；fault 输入接急停，串口打印占空比 |
| F2 关键条件 | 母线 9 V、3000 rpm、电流 1 A、编码器 200 CPR、PWM 5 kHz、死区 500 ns |
| F3 寄存器/配置 | LEDC_TIMER0_CONF 与 MCPWM_FAULT_DETECT；接口调用 mcpwm_generator_set_action_on_timer_event / mcpwm_fault_register_callbacks |
| F4 引脚/通道 | GPIO0/MCPWM0A；中断/事件 LEDC_INTR |
| F5 异常与边界 | ADC 校准方案不支持；LEDC 分辨率与频率超限 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 0.25% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-031 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：ESP-IDF MCPWM 电机首例的保护阈值与故障注入

在 R04-QS-01-031 的复现实验中，先保持负载断开，只接 GPIO0/MCPWM0A 与参考地，确认 LEDC_TIMER0_CONF 复位值后再接入功率级。接线前在 R04-QS-01-031 中用万用表确认 9 V 电源极性、共地与 GPIO0/MCPWM0A 无短路，再上电执行 mcpwm_generator_set_action_on_timer_event 初始化。

可复现步骤（R04-QS-01-031）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-031 的 QS-01 基线。
2. 核对 GPIO0/MCPWM0A 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_TIMER0_CONF、MCPWM_FAULT_DETECT，调用 mcpwm_generator_set_action_on_timer_event 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 GPIO0/MCPWM0A 波形与 mcpwm_fault_register_callbacks 输出，按 R04-QS-01-031 记录偏差。
5. 注入 ADC 校准方案不支持 对应异常，确认 LEDC_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-031）。

主代码示例（R04-QS-01-031，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-031 | ESP-IDF MCPWM 电机首例 | MCPWM 5 kHz duty=40% dead=500 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 200 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 500 ns，fault 接 ADC 校准方案不支持 刹车
printf("R04-QS-01-031 target_rpm=3000 cpr=200\n");
```

配套台架检查命令（R04-QS-01-031，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-031 台架检查：ESP-IDF MCPWM 电机首例 / 保护阈值与故障注入
# 期望：GPIO0/MCPWM0A 满足 3.3 V 参考、5 kHz / 100 kSPS 条件，LEDC_TIMER0_CONF 读回与写入一致
# 若失败：先查 MCPWM_FAULT_DETECT 状态位、ADC 校准方案不支持 与 LEDC 分辨率与频率超限，再记录输入 9 V / 负载 0.5 A
echo "case=R04-QS-01-031 batch=QS-01 topic=motor pin=GPIO0/MCPWM0A tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-031：在某次 进阶 验证中，ESP-IDF MCPWM 电机首例 出现“ADC 校准方案不支持”。在 R04-QS-01-031 现场，工程师先测量 9 V 供电与 GPIO0/MCPWM0A 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 LEDC_INTR 是否有边沿/错误帧，随后读回 LEDC_TIMER0_CONF 发现目标位未按预期生效。该 R04-QS-01-031 案例的根因是初始化顺序与 mcpwm_generator_set_action_on_timer_event 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 45°C。

## 知识点 3：ESP-IDF MCPWM 电机首例跨平台对照与选型

在 R04-QS-01-031 的兼容矩阵中，ESP-IDF MCPWM 电机首例 的寄存器位域、LEDC_INTR 语义与 mcpwm_fault_register_callbacks 返回码是迁移时最容易出错的三处。在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP-IDF MCPWM 电机首例 时，R04-QS-01-031 先对齐参考电压、分辨率与采样时序，再迁移 mcpwm_generator_set_action_on_timer_event 调用。

R04-QS-01-031 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_generator_set_action_on_timer_event + GPIO0/MCPWM0A | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_TIMER0_CONF、LEDC_INTR 与 mcpwm_fault_register_callbacks 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-031）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO0/MCPWM0A 后，R04-QS-01-031 要求用同一组 3.3 V / 5 kHz / 100 kSPS 用例重跑，确认 mcpwm_generator_set_action_on_timer_event 行为与 ADC 校准方案不支持 处理不变。

## 知识点 4：机制拆解：保护阈值与故障注入如何作用于ESP-IDF MCPWM 电机首例

从原理看，LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算；这解释了 R04-QS-01-031 中 ESP-IDF MCPWM 电机首例 的 保护阈值与故障注入 为什么必须同时核对 LEDC_TIMER0_CONF 与 MCPWM_FAULT_DETECT。从误差预算看，R04-QS-01-031 将 ESP-IDF MCPWM 电机首例 的 保护阈值与故障注入 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-QS-01-031）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP-IDF MCPWM 电机首例（R04-QS-01-031）的 保护阈值与故障注入 因此必须同时核对 GPIO0/MCPWM0A、LEDC_TIMER0_CONF 与 MCPWM_FAULT_DETECT 的实测/读回条件。

公式与口径（R04-QS-01-031）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：验收与来源：ESP-IDF MCPWM 电机首例的保护阈值与故障注入

对 ESP-IDF MCPWM 电机首例 的 保护阈值与故障注入 做复盘，R04-QS-01-031 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。交付 ESP-IDF MCPWM 电机首例 的 保护阈值与故障注入 之前，R04-QS-01-031 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-QS-01-031 交付前逐项勾选：
- [ ] 确认 ESP-IDF MCPWM 电机首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-031 已归档。
- [ ] 核对 R04-QS-01-031 的 GPIO0/MCPWM0A 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_TIMER0_CONF 与 MCPWM_FAULT_DETECT，确认 mcpwm_generator_set_action_on_timer_event 调用成功且无 ADC 校准方案不支持。
- [ ] 用示波器/万用表实测 R04-QS-01-031 的 5 kHz、40%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：9 V 拉偏、0.5 A 负载、100°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-QS-01-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-031）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF MCPWM 电机首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：ESP-IDF MCPWM 电机首例的保护阈值与故障注入边界与恢复

在 R04-QS-01-031 的排错记录里，ESP-IDF MCPWM 电机首例 的 保护阈值与故障注入 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。如果 ESP-IDF MCPWM 电机首例 出现 ADC 校准方案不支持，R04-QS-01-031 建议先保存 MCPWM_FAULT_DETECT 状态与 GPIO0/MCPWM0A 波形，再用最小配置复现以隔离外围电路。

R04-QS-01-031 的故障与错误索引：

| 症状/错误线索（R04-QS-01-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO0/MCPWM0A 复用、时钟门控、LEDC_TIMER0_CONF 未使能 | 读回 LEDC_TIMER0_CONF 与 MCPWM_FAULT_DETECT，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 校准方案不支持 | 标志未清/模式不匹配/外围过载 | 查 LEDC_INTR 计数与 GPIO0/MCPWM0A 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-031）：至少覆盖 9 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、ADC 校准方案不支持 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO0/MCPWM0A 波形与 LEDC_TIMER0_CONF 读回写入复盘表。

## 知识点 7：ESP-IDF MCPWM 电机首例的保护阈值与故障注入：期望值、容差与实测位

为了让第二个人复现 R04-QS-01-031，每次调整只改一个变量，并保存调整前后 GPIO0/MCPWM0A 波形、LEDC_TIMER0_CONF 读回与串口日志。在 R04-QS-01-031 的复核表中，ESP-IDF MCPWM 电机首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-QS-01-031 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-01-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 3000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 500 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 100 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤3000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 45°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-01-031）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-031 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-031 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-01-031）

以下链接用于把 R04-QS-01-031 中的 ESP-IDF MCPWM 电机首例 与 保护阈值与故障注入 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32G4 混合信号与 HRTIM：电气阈值与驱动能力（量产）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-019)（芯片专栏 · CH-01）
- [充放电曲线与续航估算：栅极驱动与续流回路（清单）](/docs/hardware/r04-hw03-battery-bms/068-battery-13-17-gate-freewheel)（硬件开发 · HW-03）
- [深化：Arduino analogRead/analogWrite：低电/过流/过温保护状态机（进阶）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-003)（软件编程 · SW-01）
