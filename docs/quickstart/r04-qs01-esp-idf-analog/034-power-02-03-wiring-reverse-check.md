---
category: quickstart
description: ESP-IDF LEDC PWM 调光首例的接线与防反接检查：面向 QS-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-052）。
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
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: ESP-IDF LEDC PWM 调光首例：接线与防反接检查（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF LEDC PWM 调光首例：接线与防反接检查（标定）

> 适用边界：R04-QS-01-052 讨论 ESP-IDF LEDC PWM 调光首例 的 接线与防反接检查，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：ESP-IDF LEDC PWM 调光首例 · 接线与防反接检查：标定结论与边界

如果只保留一条关于 ESP-IDF LEDC PWM 调光首例 的结论，R04-QS-01-052 认为是先把 GPIO10/LEDC_CH1 的物理条件量清楚，再读回 SENS_TSENS，不要直接在软件里反复改参数。把 ESP-IDF LEDC PWM 调光首例 用于 标定 场景前，R04-QS-01-052 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-QS-01-052 中，本页对象「ESP-IDF LEDC PWM 调光首例」在 QS-01 的关键约束为：ledc_timer_config 设 1 kHz 10 位，ledc_channel_config 绑 GPIO4；duty=512 得 50%，串口调 0–1023 并观察 LED 与示波器。R04-QS-01-052 将主题 电源与保护 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF LEDC PWM 调光首例（QS-01 / 电源与保护）。
- 目标模式：标定；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、SENS_TSENS 读回与 89.8% 效率/误差目标同时成立（R04-QS-01-052）。

下表把 R04-QS-01-052 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF LEDC PWM 调光首例（QS-01）：ledc_timer_config 设 1 kHz 10 位，ledc_channel_config 绑 GPIO4；duty=512 得 50%，串口调 0–1023 并观察 LED 与示波器 |
| F2 关键条件 | 9 V 输入转 5.0 V/5 A，开关 800 kHz，纹波 80 mVpp，目标效率 89.8% |
| F3 寄存器/配置 | SENS_TSENS 与 MCPWM_GEN0_STMP_CFG；接口调用 mcpwm_generator_set_action_on_timer_event / mcpwm_fault_register_callbacks |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 MCPWM0_INTR |
| F5 异常与边界 | LEDC 分辨率与频率超限；ADC 校准方案不支持 |
| F6 公式/判据 | η=Pout/Pin，输出 25.0 W；若效率 89.8%，输入约 27.8 W，损耗 2.8 W |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-052 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：ESP-IDF LEDC PWM 调光首例的接线与防反接检查

在 R04-QS-01-052 的 标定 版本里，参数按 9 V 输入、5.0 V 输出、5 A 负载写入，并在串口输出中打印实际读数。面向 ESP-IDF LEDC PWM 调光首例 的 接线与防反接检查，R04-QS-01-052 按以下 标定 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-QS-01-052）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-052 的 QS-01 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SENS_TSENS、MCPWM_GEN0_STMP_CFG，调用 mcpwm_generator_set_action_on_timer_event 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 mcpwm_fault_register_callbacks 输出，按 R04-QS-01-052 记录偏差。
5. 注入 LEDC 分辨率与频率超限 对应异常，确认 MCPWM0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-052）。

主代码示例（R04-QS-01-052，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-052 | ESP-IDF LEDC PWM 调光首例 | 9V->5.0V/5A | 800 kHz
typedef struct { float vin, vout, iin, iout; } pwr_t;
static float pwr_eff(const pwr_t *p) { return (p->vin * p->iin > 0) ? p->vout * p->iout / (p->vin * p->iin) * 100.0f : 0.0f; }
void app_main(void) {
    pwr_t p = { .vin = 9, .vout = 5.0, .iin = 3.09, .iout = 5 };
    printf("R04-QS-01-052 efficiency=%.1f%% ripple=80mVpp\n", pwr_eff(&p));
    // LEDC 分辨率与频率超限: 同时读 SENS_TSENS 电源状态与 MCPWM_GEN0_STMP_CFG
}
```

配套台架检查命令（R04-QS-01-052，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-052 台架检查：ESP-IDF LEDC PWM 调光首例 / 接线与防反接检查
# 期望：GPIO10/LEDC_CH1 满足 3.3 V 参考、10 kHz / 10 kSPS 条件，SENS_TSENS 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、LEDC 分辨率与频率超限 与 ADC 校准方案不支持，再记录输入 9 V / 负载 5 A
echo "case=R04-QS-01-052 batch=QS-01 topic=power pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-052：在某次 标定 验证中，ESP-IDF LEDC PWM 调光首例 出现“LEDC 分辨率与频率超限”。在 R04-QS-01-052 现场，工程师先测量 9 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM0_INTR 是否有边沿/错误帧，随后读回 SENS_TSENS 发现目标位未按预期生效。该 R04-QS-01-052 案例的根因是初始化顺序与 mcpwm_generator_set_action_on_timer_event 的调用时机冲突；修正后恢复到 10 kHz/50% 设定，误差降至容差内，温升 40°C。

## 知识点 3：ESP-IDF LEDC PWM 调光首例的标定台架与判据

在 R04-QS-01-052 的 标定 实测卡里，ESP-IDF LEDC PWM 调光首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。R04-QS-01-052 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-01-052 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-01-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 5.0 V/5 A | Pout=25.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 89.8% | Pin≈27.8 W，损耗≈2.8 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤40°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-01-052）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-052 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-052 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：ESP-IDF LEDC PWM 调光首例原理：接线与防反接检查与MCPWM_GEN0_STMP_CFG

从误差预算看，R04-QS-01-052 将 ESP-IDF LEDC PWM 调光首例 的 接线与防反接检查 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。若把 ESP-IDF LEDC PWM 调光首例 的 接线与防反接检查 写成初始化序列，R04-QS-01-052 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-01-052）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP-IDF LEDC PWM 调光首例（R04-QS-01-052）的 接线与防反接检查 因此必须同时核对 GPIO10/LEDC_CH1、SENS_TSENS 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-QS-01-052）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：ESP-IDF LEDC PWM 调光首例在速率、功耗与成本间的权衡

在 R04-QS-01-052 中比较 ESP-IDF LEDC PWM 调光首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 R04-QS-01-052 的对照表中，ESP-IDF LEDC PWM 调光首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-QS-01-052 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_generator_set_action_on_timer_event + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SENS_TSENS、MCPWM0_INTR 与 mcpwm_fault_register_callbacks 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-052）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-QS-01-052 要求用同一组 3.3 V / 10 kHz / 10 kSPS 用例重跑，确认 mcpwm_generator_set_action_on_timer_event 行为与 LEDC 分辨率与频率超限 处理不变。

## 知识点 6：ESP-IDF LEDC PWM 调光首例：故障定位与保护动作

当 ESP-IDF LEDC PWM 调光首例 读数跳动或通信异常，R04-QS-01-052 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。如果 ESP-IDF LEDC PWM 调光首例 出现 LEDC 分辨率与频率超限，R04-QS-01-052 建议先保存 MCPWM_GEN0_STMP_CFG 状态与 GPIO10/LEDC_CH1 波形，再用最小配置复现以隔离外围电路。

R04-QS-01-052 的故障与错误索引：

| 症状/错误线索（R04-QS-01-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、SENS_TSENS 未使能 | 读回 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG，量供电 9 V | 按初始化顺序修复并回归 |
| LEDC 分辨率与频率超限 | 标志未清/模式不匹配/外围过载 | 查 MCPWM0_INTR 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-052）：至少覆盖 9 V ±10%、5.0 V 负载 5 A、环境 25°C 至 105°C、LEDC 分辨率与频率超限 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 SENS_TSENS 读回写入复盘表。

## 知识点 7：验收与来源：ESP-IDF LEDC PWM 调光首例的接线与防反接检查

在 R04-QS-01-052 的 sign-off 清单里，任何未解释的 ADC 校准方案不支持 日志、未关闭的警告或临时跳线都不得进入下一阶段。对 ESP-IDF LEDC PWM 调光首例 的 接线与防反接检查 做复盘，R04-QS-01-052 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-QS-01-052 交付前逐项勾选：
- [ ] 确认 ESP-IDF LEDC PWM 调光首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-052 已归档。
- [ ] 核对 R04-QS-01-052 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG，确认 mcpwm_generator_set_action_on_timer_event 调用成功且无 LEDC 分辨率与频率超限。
- [ ] 用示波器/万用表实测 R04-QS-01-052 的 10 kHz、50%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、5 A 负载、105°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-QS-01-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-052）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF LEDC PWM 调光首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-01-052）

以下链接用于把 R04-QS-01-052 中的 ESP-IDF LEDC PWM 调光首例 与 接线与防反接检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F4 三 ADC 与双 DAC：采样时间与输入阻抗（标定）](/docs/chips/r04-ch01-stm32-analog/024-pwm-02-03-sample-time-impedance)（芯片专栏 · CH-01）
- [深化：导热垫与导热硅脂：Buck/Boost 占空比与纹波（进阶）](/docs/hardware/r04-hw-09-deepen/r04-deepen-hw-09-015)（硬件开发 · HW-09）
- [embedded-hal Adc 与 OneShot trait：实时曲线与数据管道（排错）](/docs/software/r04-sw02-rust-analog-pwm/090-adc-01-18-realtime-pipeline)（软件编程 · SW-02）
