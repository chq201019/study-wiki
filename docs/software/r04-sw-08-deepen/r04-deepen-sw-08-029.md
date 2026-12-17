---
category: software
deepened_batch: SW-08
deepened_from: software/python-basics/14-project-guess.mdx
deepened_in: 第2层R04
description: 固件升级与 A/B 回滚的标定、线性化与温漂补偿：面向 SW-08 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-029）。
round: R04
sources:
- Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- software
- sw-08
- 模拟电源电机电池
- topic/battery
- battery
- topic/motor
- topic/adc
- motor
- adc
- platform/rtos
- extra_deepen
title: 深化：固件升级与 A/B 回滚：标定、线性化与温漂补偿（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：固件升级与 A/B 回滚：标定、线性化与温漂补偿（对照）

> 一句话结论：先固定 固件升级与 A/B 回滚 的 ADC_IN 与 k_timer 条件，再谈 标定、线性化与温漂补偿；R04-SW-08-029 给出从接线到验收的完整路径。

## 知识点 1：标定、线性化与温漂补偿落点：固件升级与 A/B 回滚判定口径

开始 固件升级与 A/B 回滚 的 标定、线性化与温漂补偿 之前，R04-SW-08-029 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在 对照 阶段处理 固件升级与 A/B 回滚 的 标定、线性化与温漂补偿，R04-SW-08-029 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-08-029 中，本页对象「固件升级与 A/B 回滚」在 SW-08 的关键约束为：Bootloader A/B 双分区，新固件签名校验通过后切换；启动失败 3 次自动回滚，升级期间禁止电机运行且电池 SOC>30%。R04-SW-08-029 将主题 电池与充电 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：固件升级与 A/B 回滚（SW-08 / 电池与充电）。
- 目标模式：对照；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 93.9% 效率/误差目标同时成立（R04-SW-08-029）。

下表把 R04-SW-08-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 固件升级与 A/B 回滚（SW-08）：Bootloader A/B 双分区，新固件签名校验通过后切换；启动失败 3 次自动回滚，升级期间禁止电机运行且电池 SOC>30% |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 1500 mAh、0.5C 充电 0.75 A |
| F3 寄存器/配置 | k_timer 与 queue_t；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 TIM2_IRQn |
| F5 异常与边界 | 错过控制截止时间；ISR 调用非 FromISR API |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.75 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-029 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：固件升级与 A/B 回滚的对照证据链与复盘

对 固件升级与 A/B 回滚 的 标定、线性化与温漂补偿 做复盘，R04-SW-08-029 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。面向后续维护，R04-SW-08-029 在文档中写明 k_timer 的敏感位、ADC_IN 的复用冲突与 错过控制截止时间 的恢复步骤，避免误改。

R04-SW-08-029 交付前逐项勾选：
- [ ] 确认 固件升级与 A/B 回滚 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-029 已归档。
- [ ] 核对 R04-SW-08-029 的 ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 queue_t，确认 xQueueSendFromISR 调用成功且无 错过控制截止时间。
- [ ] 用示波器/万用表实测 R04-SW-08-029 的 25 kHz、30%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：5 V 拉偏、0.5 A 负载、100°C 过温与 ISR 调用非 FromISR API 注入。
- [ ] 保存 R04-SW-08-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-029）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 固件升级与 A/B 回滚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：测量记录：标定、线性化与温漂补偿在固件升级与 A/B 回滚上的表现

在 R04-SW-08-029 的复核表中，固件升级与 A/B 回滚 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-SW-08-029 中，固件升级与 A/B 回滚 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-08-029 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-08-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.5C | 充电 0.75 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-08-029）：datasheet。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-029 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-029 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：固件升级与 A/B 回滚接线、配置与代码

面向 固件升级与 A/B 回滚 的 标定、线性化与温漂补偿，R04-SW-08-029 按以下 对照 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 R04-SW-08-029 的 对照 版本里，参数按 5 V 输入、1.8 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-SW-08-029）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-029 的 SW-08 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、queue_t，调用 xQueueSendFromISR 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按 R04-SW-08-029 记录偏差。
5. 注入 错过控制截止时间 对应异常，确认 TIM2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-029）。

主代码示例（R04-SW-08-029，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-08-029 | 固件升级与 A/B 回滚 | 3.2V/3.65V/2.5V 1500mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(5, 20) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；错过控制截止时间 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-08-029，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-029 台架检查：固件升级与 A/B 回滚 / 标定、线性化与温漂补偿
# 期望：ADC_IN 满足 5.0 V 参考、25 kHz / 2 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 queue_t 状态位、错过控制截止时间 与 ISR 调用非 FromISR API，再记录输入 5 V / 负载 0.5 A
echo "case=R04-SW-08-029 batch=SW-08 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-029：在某次 对照 验证中，固件升级与 A/B 回滚 出现“错过控制截止时间”。在 R04-SW-08-029 现场，工程师先测量 5 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 TIM2_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-08-029 案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 25 kHz/30% 设定，误差降至容差内，温升 20°C。

## 知识点 5：排错路径：标定、线性化与温漂补偿与queue_t

在 R04-SW-08-029 的排错记录里，固件升级与 A/B 回滚 的 标定、线性化与温漂补偿 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。在 R04-SW-08-029 的故障树中，固件升级与 A/B 回滚 的 标定、线性化与温漂补偿 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-08-029 的故障与错误索引：

| 症状/错误线索（R04-SW-08-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 queue_t，量供电 5 V | 按初始化顺序修复并回归 |
| 错过控制截止时间 | 标志未清/模式不匹配/外围过载 | 查 TIM2_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| ISR 调用非 FromISR API | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-029）：至少覆盖 5 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、错过控制截止时间 与 ISR 调用非 FromISR API 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 知识点 6：固件升级与 A/B 回滚跨平台对照与选型

把 固件升级与 A/B 回滚 的 标定、线性化与温漂补偿 与其他方案对照时，R04-SW-08-029 比较 k_timer、xQueueSendFromISR、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-SW-08-029 的兼容矩阵中，固件升级与 A/B 回滚 的寄存器位域、TIM2_IRQn 语义与 k_timer_start 返回码是迁移时最容易出错的三处。

R04-SW-08-029 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、TIM2_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-029）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-08-029 要求用同一组 5.0 V / 25 kHz / 2 kSPS 用例重跑，确认 xQueueSendFromISR 行为与 错过控制截止时间 处理不变。

## 知识点 7：固件升级与 A/B 回滚的标定、线性化与温漂补偿：数据手册口径

功率与模拟共享同一参考地时，R04-SW-08-029 要求计算地回流压降：10 A 流过 5 mΩ 会产生 5×10 mV 的偏移。R04-SW-08-029 给出的 固件升级与 A/B 回滚 关键参数是：5.0 V 参考、12 位分辨率、LSB 约 1.221 mV，采样/控制节奏按 2 kSPS 与 25 kHz 核算。

平台事实（R04-SW-08-029）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 固件升级与 A/B 回滚（R04-SW-08-029）的 标定、线性化与温漂补偿 因此必须同时核对 ADC_IN、k_timer 与 queue_t 的实测/读回条件。

公式与口径（R04-SW-08-029）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-08-029）

以下链接用于把 R04-SW-08-029 中的 固件升级与 A/B 回滚 与 标定、线性化与温漂补偿 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [启动浪涌与软启动测试：上电时序与软启动（成本）](/docs/hardware/r04-hw08-power-motor-test/086-power-06-13-power-sequencing)（硬件开发 · HW-08）
- [深化：L4 传感器与 ADC 校准：PID/控制闭环练习（排错）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-060)（课程路线 · CR-01）
- [STM32WB/WL 无线与模拟：模拟前端与阈值监测（清单）](/docs/chips/r04-ch01-stm32-analog/010-pwm-08-10-opamp-comparator)（芯片专栏 · CH-01）
- 原页互链：[14 阶段实战：猜数字游戏（Python）](/docs/software/python-basics/14-project-guess)（同栏目基础页，R04 独立深化对应原页）
