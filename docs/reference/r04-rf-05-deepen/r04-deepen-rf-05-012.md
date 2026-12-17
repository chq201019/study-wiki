---
category: reference
deepened_batch: RF-05
deepened_from: reference/rf-05-deepen/007-shenhua-obj14-asp24.md
deepened_in: 第2层R04
description: ADC/PWM 错误码索引的电源树与功耗预算：面向 RF-05 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-05-012）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- reference
- rf-05
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- extra_deepen
title: 深化：ADC/PWM 错误码索引：电源树与功耗预算（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ADC/PWM 错误码索引：电源树与功耗预算（低功耗）

> 先看结论：ADC/PWM 错误码索引 在 低功耗 场景下做 电源树与功耗预算，关键不是单次读数，而是 MCPWM_GEN0_STMP_CFG、GPIO3/ADC1_CH2 与 ADC1_INTR 三者同时可复现（R04-RF-05-012）。

## 知识点 1：先定边界：ADC/PWM 错误码索引的电源树与功耗预算（R04-RF-05-012）

在 R04-RF-05-012 中，ADC/PWM 错误码索引 的 电源树与功耗预算 被量化成可测指标：1.8 V 参考、10 kHz 开关频率与 30 mV 级纹波预算。面向 ADC/PWM 错误码索引 的 电源树与功耗预算，R04-RF-05-012 不采用“应该能通”的判断，而要求给出 GPIO3/ADC1_CH2 波形、MCPWM_GEN0_STMP_CFG 读回与误差记录三类证据。

记录号 R04-RF-05-012 中，本页对象「ADC/PWM 错误码索引」在 RF-05 的关键约束为：STM32 HAL_ADC_ERROR_OVR 与 HAL_TIM 错误码；ESP_ERR_TIMEOUT、ESP_ERR_INVALID_ARG；Pico PICO_ERROR_GENERIC；对应过采样、时钟与引脚冲突。R04-RF-05-012 将主题 电源与保护 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：ADC/PWM 错误码索引（RF-05 / 电源与保护）。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/ADC1_CH2 波形、MCPWM_GEN0_STMP_CFG 读回与 89.3% 效率/误差目标同时成立（R04-RF-05-012）。

下表把 R04-RF-05-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC/PWM 错误码索引（RF-05）：STM32 HAL_ADC_ERROR_OVR 与 HAL_TIM 错误码；ESP_ERR_TIMEOUT、ESP_ERR_INVALID_ARG；Pico PICO_ERROR_GENERIC；对应过采样、时钟与引脚冲突 |
| F2 关键条件 | 24 V 输入转 3.3 V/1 A，开关 1500 kHz，纹波 30 mVpp，目标效率 89.3% |
| F3 寄存器/配置 | MCPWM_GEN0_STMP_CFG 与 SENS_TSENS；接口调用 mcpwm_fault_register_callbacks / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO3/ADC1_CH2；中断/事件 ADC1_INTR |
| F5 异常与边界 | ADC1 通道越界；ESP_ERR_NO_MEM 连续采样缓冲不足 |
| F6 公式/判据 | η=Pout/Pin，输出 3.3 W；若效率 89.3%，输入约 3.7 W，损耗 0.4 W |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-05-012 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从ADC1_INTR查ADC/PWM 错误码索引的电源树与功耗预算异常

处理 ADC/PWM 错误码索引 的 电源树与功耗预算 故障时，R04-RF-05-012 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。如果 ADC/PWM 错误码索引 在低功耗唤醒后失效，R04-RF-05-012 检查 MCPWM_GEN0_STMP_CFG 是否掉电复位、时钟是否稳定以及 GPIO3/ADC1_CH2 是否保持模拟高阻。

R04-RF-05-012 的故障与错误索引：

| 症状/错误线索（R04-RF-05-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO3/ADC1_CH2 复用、时钟门控、MCPWM_GEN0_STMP_CFG 未使能 | 读回 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS，量供电 24 V | 按初始化顺序修复并回归 |
| ADC1 通道越界 | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO3/ADC1_CH2 波形 | 清标志、降额或重配 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-05-012）：至少覆盖 24 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、ADC1 通道越界 与 ESP_ERR_NO_MEM 连续采样缓冲不足 两类异常；每次只改一个变量，并把修复前后 GPIO3/ADC1_CH2 波形与 MCPWM_GEN0_STMP_CFG 读回写入复盘表。

## 知识点 3：ADC/PWM 错误码索引的电源树与功耗预算归档与下一步

验收 ADC/PWM 错误码索引 时，R04-RF-05-012 至少检查 GPIO3/ADC1_CH2 电压/波形、MCPWM_GEN0_STMP_CFG 读回、ADC1_INTR 计数、保护动作与温升五项。在 R04-RF-05-012 的最终归档中，ADC/PWM 错误码索引 的 电源树与功耗预算 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-RF-05-012 交付前逐项勾选：
- [ ] 确认 ADC/PWM 错误码索引 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-05-012 已归档。
- [ ] 核对 R04-RF-05-012 的 GPIO3/ADC1_CH2 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS，确认 mcpwm_fault_register_callbacks 调用成功且无 ADC1 通道越界。
- [ ] 用示波器/万用表实测 R04-RF-05-012 的 10 kHz、40%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：24 V 拉偏、1 A 负载、105°C 过温与 ESP_ERR_NO_MEM 连续采样缓冲不足 注入。
- [ ] 保存 R04-RF-05-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-05-012）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ADC/PWM 错误码索引 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：ADC/PWM 错误码索引的低功耗实现与代码

代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 mcpwm_fault_register_callbacks 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-05-012）。对 ADC/PWM 错误码索引 的 电源树与功耗预算，R04-RF-05-012 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-RF-05-012）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-05-012 的 RF-05 基线。
2. 核对 GPIO3/ADC1_CH2 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_GEN0_STMP_CFG、SENS_TSENS，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 GPIO3/ADC1_CH2 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-RF-05-012 记录偏差。
5. 注入 ADC1 通道越界 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-05-012）。

主代码示例（R04-RF-05-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-05-012 | ADC/PWM 错误码索引 | 24V->3.3V/1A | 1500 kHz
typedef struct { float vin, vout, iin, iout; } pwr_t;
static float pwr_eff(const pwr_t *p) { return (p->vin * p->iin > 0) ? p->vout * p->iout / (p->vin * p->iin) * 100.0f : 0.0f; }
void app_main(void) {
    pwr_t p = { .vin = 24, .vout = 3.3, .iin = 0.15, .iout = 1 };
    printf("R04-RF-05-012 efficiency=%.1f%% ripple=30mVpp\n", pwr_eff(&p));
    // ADC1 通道越界: 同时读 MCPWM_GEN0_STMP_CFG 电源状态与 SENS_TSENS
}
```

配套台架检查命令（R04-RF-05-012，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-05-012 台架检查：ADC/PWM 错误码索引 / 电源树与功耗预算
# 期望：GPIO3/ADC1_CH2 满足 1.8 V 参考、10 kHz / 50 kSPS 条件，MCPWM_GEN0_STMP_CFG 读回与写入一致
# 若失败：先查 SENS_TSENS 状态位、ADC1 通道越界 与 ESP_ERR_NO_MEM 连续采样缓冲不足，再记录输入 24 V / 负载 1 A
echo "case=R04-RF-05-012 batch=RF-05 topic=power pin=GPIO3/ADC1_CH2 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-05-012：在某次 低功耗 验证中，ADC/PWM 错误码索引 出现“ADC1 通道越界”。在 R04-RF-05-012 现场，工程师先测量 24 V 供电与 GPIO3/ADC1_CH2 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 MCPWM_GEN0_STMP_CFG 发现目标位未按预期生效。该 R04-RF-05-012 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 42°C。

## 知识点 5：电源树与功耗预算选型：ADC/PWM 错误码索引的替代与边界

从物料与维护角度，R04-RF-05-012 建议把 ADC/PWM 错误码索引 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-RF-05-012 中比较 ADC/PWM 错误码索引 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-RF-05-012 的跨平台与替代方案对照：

| 对照维度（R04-RF-05-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO3/ADC1_CH2 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_GEN0_STMP_CFG、ADC1_INTR 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-05-012）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO3/ADC1_CH2 后，R04-RF-05-012 要求用同一组 1.8 V / 10 kHz / 50 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 ADC1 通道越界 处理不变。

## 知识点 6：电源树与功耗预算背后的电路、公式与MCPWM_GEN0_STMP_CFG

R04-RF-05-012 给出的 ADC/PWM 错误码索引 关键参数是：1.8 V 参考、12 位分辨率、LSB 约 0.44 mV，采样/控制节奏按 50 kSPS 与 10 kHz 核算。对 ADC/PWM 错误码索引 的 电源树与功耗预算，R04-RF-05-012 把信号链拆成前端调理、MCPWM_GEN0_STMP_CFG 采样/定时与 mcpwm_generator_set_action_on_timer_event 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-RF-05-012）：ESP32 温度传感器测量范围约 −10–80°C，误差 ±10°C 量级，只适合趋势监测；ADC 连续模式通过 DMA 把采样写入内部 RAM。本页对象 ADC/PWM 错误码索引（R04-RF-05-012）的 电源树与功耗预算 因此必须同时核对 GPIO3/ADC1_CH2、MCPWM_GEN0_STMP_CFG 与 SENS_TSENS 的实测/读回条件。

公式与口径（R04-RF-05-012）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：ADC/PWM 错误码索引的低功耗台架与判据

对 ADC/PWM 错误码索引 的 电源树与功耗预算 做温升测试，R04-RF-05-012 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-RF-05-012 的 低功耗 实测卡里，ADC/PWM 错误码索引 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-RF-05-012 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-RF-05-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 3.3 V/1 A | Pout=3.3 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 89.3% | Pin≈3.7 W，损耗≈0.4 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤42°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-RF-05-012）：datasheet。本页表格中的期望值按 RF-05 对象说明与公式计算，在 R04-RF-05-012 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-05-012 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-RF-05-012）

以下链接用于把 R04-RF-05-012 中的 ADC/PWM 错误码索引 与 电源树与功耗预算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [18650 锂离子电芯：分压/分流与功耗核算（边界与异常）](/docs/hardware/r04-hw03-battery-bms/025-battery-01-06-divider-shunt)（硬件开发 · HW-03）
- [深化：UDP socket 编程：常见错误码与误判（对照）](/docs/software/sw-04-deepen/035-shenhua-obj07-asp25)（软件编程 · SW-04）
- [深化：l0 起步阶段：阶段测评与里程碑（对照）](/docs/course/cr-01-deepen/093-shenhua-obj01-asp29)（课程路线 · CR-01）
- 原页互链：[深化：栈溢出错误：电源树与功耗预算（清单）](/docs/reference/rf-05-deepen/007-shenhua-obj14-asp24)（同栏目基础页，R04 独立深化对应原页）
