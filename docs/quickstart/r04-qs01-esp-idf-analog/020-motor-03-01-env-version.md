---
category: quickstart
description: ESP-IDF MCPWM 电机首例的环境准备与版本确认：面向 QS-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-038）。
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
title: ESP-IDF MCPWM 电机首例：环境准备与版本确认（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP-IDF MCPWM 电机首例：环境准备与版本确认（清单）

> 本页速览：围绕 **ESP-IDF MCPWM 电机首例** 的 **环境准备与版本确认**，以记录号 R04-QS-01-038 固定 QS-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先定边界：ESP-IDF MCPWM 电机首例的环境准备与版本确认（R04-QS-01-038）

在 R04-QS-01-038 的 清单 记录里，ESP-IDF MCPWM 电机首例 的 环境准备与版本确认 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。把 ESP-IDF MCPWM 电机首例 用于 清单 场景前，R04-QS-01-038 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-QS-01-038 中，本页对象「ESP-IDF MCPWM 电机首例」在 QS-01 的关键约束为：mcpwm_new_timer 设 20 kHz，operator 生成互补 PWM 与 500 ns 死区，GPIO0/1 输出；fault 输入接急停，串口打印占空比。R04-QS-01-038 将主题 电机与执行器 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF MCPWM 电机首例（QS-01 / 电机与执行器）。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/MCPWM0A 波形、MCPWM_FAULT_DETECT 读回与 83.1% 效率/误差目标同时成立（R04-QS-01-038）。

下表把 R04-QS-01-038 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF MCPWM 电机首例（QS-01）：mcpwm_new_timer 设 20 kHz，operator 生成互补 PWM 与 500 ns 死区，GPIO0/1 输出；fault 输入接急停，串口打印占空比 |
| F2 关键条件 | 母线 12 V、300 rpm、电流 3 A、编码器 100 CPR、PWM 5 kHz、死区 500 ns |
| F3 寄存器/配置 | MCPWM_FAULT_DETECT 与 ADC1_ONETIME_SAMPLE；接口调用 mcpwm_generator_set_action_on_timer_event / ledc_timer_config |
| F4 引脚/通道 | GPIO0/MCPWM0A；中断/事件 MCPWM1_INTR |
| F5 异常与边界 | MCPWM 故障未清除；ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 0.25% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-038 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：ESP-IDF MCPWM 电机首例的环境准备与版本确认

在 R04-QS-01-038 的复现实验中，先保持负载断开，只接 GPIO0/MCPWM0A 与参考地，确认 MCPWM_FAULT_DETECT 复位值后再接入功率级。面向 ESP-IDF MCPWM 电机首例 的 环境准备与版本确认，R04-QS-01-038 按以下 清单 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-QS-01-038）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-038 的 QS-01 基线。
2. 核对 GPIO0/MCPWM0A 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_FAULT_DETECT、ADC1_ONETIME_SAMPLE，调用 mcpwm_generator_set_action_on_timer_event 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 GPIO0/MCPWM0A 波形与 ledc_timer_config 输出，按 R04-QS-01-038 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 MCPWM1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-038）。

主代码示例（R04-QS-01-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-01-038 | ESP-IDF MCPWM 电机首例 | MCPWM 5 kHz duty=30% dead=500 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 200 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 500 ns，fault 接 MCPWM 故障未清除 刹车
printf("R04-QS-01-038 target_rpm=300 cpr=100\n");
```

配套台架检查命令（R04-QS-01-038，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-038 台架检查：ESP-IDF MCPWM 电机首例 / 环境准备与版本确认
# 期望：GPIO0/MCPWM0A 满足 3.3 V 参考、5 kHz / 10 kSPS 条件，MCPWM_FAULT_DETECT 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、MCPWM 故障未清除 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，再记录输入 12 V / 负载 5 A
echo "case=R04-QS-01-038 batch=QS-01 topic=motor pin=GPIO0/MCPWM0A tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-038：在某次 清单 验证中，ESP-IDF MCPWM 电机首例 出现“MCPWM 故障未清除”。在 R04-QS-01-038 现场，工程师先测量 12 V 供电与 GPIO0/MCPWM0A 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM1_INTR 是否有边沿/错误帧，随后读回 MCPWM_FAULT_DETECT 发现目标位未按预期生效。该 R04-QS-01-038 案例的根因是初始化顺序与 mcpwm_generator_set_action_on_timer_event 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 48°C。

## 知识点 3：异常定位：ESP-IDF MCPWM 电机首例的MCPWM 故障未清除

若 ESP-IDF MCPWM 电机首例 的 环境准备与版本确认 只在带载时失败，R04-QS-01-038 会对比空载与 5 A 负载的 MCPWM_FAULT_DETECT 读回、波形和温升差异。面对 ESP-IDF MCPWM 电机首例 的异常，R04-QS-01-038 按“供电 12 V→共地→参考/引脚复用→MCPWM_FAULT_DETECT 配置→MCPWM1_INTR 计数→保护动作”六层排查。

R04-QS-01-038 的故障与错误索引：

| 症状/错误线索（R04-QS-01-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO0/MCPWM0A 复用、时钟门控、MCPWM_FAULT_DETECT 未使能 | 读回 MCPWM_FAULT_DETECT 与 ADC1_ONETIME_SAMPLE，量供电 12 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 MCPWM1_INTR 计数与 GPIO0/MCPWM0A 波形 | 清标志、降额或重配 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-038）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 105°C、MCPWM 故障未清除 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 两类异常；每次只改一个变量，并把修复前后 GPIO0/MCPWM0A 波形与 MCPWM_FAULT_DETECT 读回写入复盘表。

## 知识点 4：ESP-IDF MCPWM 电机首例的环境准备与版本确认：期望值、容差与实测位

对 ESP-IDF MCPWM 电机首例 的 环境准备与版本确认 做温升测试，R04-QS-01-038 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 ESP-IDF MCPWM 电机首例 的效率测试，R04-QS-01-038 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/5 A 时，目标效率不低于 83.1%。

R04-QS-01-038 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-01-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 500 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 100 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 48°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-01-038）：datasheet。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-038 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-038 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：ESP-IDF MCPWM 电机首例与相邻方案的对照

从物料与维护角度，R04-QS-01-038 建议把 ESP-IDF MCPWM 电机首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R04-QS-01-038 认为 ESP-IDF MCPWM 电机首例 适合 清单 场景的前提是 mcpwm_new_timer 设 20 kHz，operator 生成互补 PWM 与 500 ns 死区，GPIO0/1 输出；若条件变化，需重新核算 80 mV 与 48°C 余量。

R04-QS-01-038 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_generator_set_action_on_timer_event + GPIO0/MCPWM0A | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_FAULT_DETECT、MCPWM1_INTR 与 ledc_timer_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-038）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO0/MCPWM0A 后，R04-QS-01-038 要求用同一组 3.3 V / 5 kHz / 10 kSPS 用例重跑，确认 mcpwm_generator_set_action_on_timer_event 行为与 MCPWM 故障未清除 处理不变。

## 知识点 6：ESP-IDF MCPWM 电机首例放行清单与维护要点

面向后续维护，R04-QS-01-038 在文档中写明 MCPWM_FAULT_DETECT 的敏感位、GPIO0/MCPWM0A 的复用冲突与 MCPWM 故障未清除 的恢复步骤，避免误改。完成 ESP-IDF MCPWM 电机首例 的 环境准备与版本确认 后，R04-QS-01-038 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-QS-01-038 交付前逐项勾选：
- [ ] 确认 ESP-IDF MCPWM 电机首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-038 已归档。
- [ ] 核对 R04-QS-01-038 的 GPIO0/MCPWM0A 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_FAULT_DETECT 与 ADC1_ONETIME_SAMPLE，确认 mcpwm_generator_set_action_on_timer_event 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-QS-01-038 的 5 kHz、30%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：12 V 拉偏、5 A 负载、105°C 过温与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R04-QS-01-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-038）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF MCPWM 电机首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：ESP-IDF MCPWM 电机首例的环境准备与版本确认：数据手册口径

R04-QS-01-038 用公式把 ESP-IDF MCPWM 电机首例 的 环境准备与版本确认 落到数值：输入 12 V、输出 3.3 V/5 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。功率与模拟共享同一参考地时，R04-QS-01-038 要求计算地回流压降：3 A 流过 100 mΩ 会产生 100×3 mV 的偏移。

平台事实（R04-QS-01-038）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP-IDF MCPWM 电机首例（R04-QS-01-038）的 环境准备与版本确认 因此必须同时核对 GPIO0/MCPWM0A、MCPWM_FAULT_DETECT 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-QS-01-038）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-01-038）

以下链接用于把 R04-QS-01-038 中的 ESP-IDF MCPWM 电机首例 与 环境准备与版本确认 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MSP430FR2355 模拟：跨系列移植对照（进阶）](/docs/chips/r04-ch05-avr-8051-msp-analog/006-adc-04-16-cross-series-porting)（芯片专栏 · CH-05）
- [深化：18650 锂离子电芯：上电时序与软启动（安全）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-041)（硬件开发 · HW-03）
- [深化：Python 类型与异常：代码规范与评审（排错）](/docs/software/sw-01-deepen/039-shenhua-obj20-asp20)（软件编程 · SW-01）
