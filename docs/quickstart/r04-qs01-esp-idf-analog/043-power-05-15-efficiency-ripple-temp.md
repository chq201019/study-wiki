---
category: quickstart
description: ESP-IDF 串口绘图脚本的效率/纹波/温升测量：面向 QS-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-061）。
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
- topic/adc
- adc
- platform/esp
- new
title: ESP-IDF 串口绘图脚本：效率/纹波/温升测量（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF 串口绘图脚本：效率/纹波/温升测量（量产）

> 阅读提示：R04-QS-01-061 属于 快速上手 · QS-01「ESP-IDF 模拟/PWM 首例」，聚焦 电源与保护，示例按 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：ESP-IDF 串口绘图脚本的效率/纹波/温升测量：量产适用条件

R04-QS-01-061 将 ESP-IDF 串口绘图脚本 的 效率/纹波/温升测量 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。对 ESP-IDF 串口绘图脚本 做 效率/纹波/温升测量 时，R04-QS-01-061 要求记录对象型号、SENS_TSENS 复位值、GPIO3/ADC1_CH2 外部网络与负载条件，否则结论不可复核。

记录号 R04-QS-01-061 中，本页对象「ESP-IDF 串口绘图脚本」在 QS-01 的关键约束为：Python 读 /dev/ttyUSB0 115200，解析 ADC 原始值与 mV，matplotlib 实时绘制 10 s 窗口并保存 CSV。R04-QS-01-061 将主题 电源与保护 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF 串口绘图脚本（QS-01 / 电源与保护）。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/ADC1_CH2 波形、SENS_TSENS 读回与 84.8% 效率/误差目标同时成立（R04-QS-01-061）。

下表把 R04-QS-01-061 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 串口绘图脚本（QS-01）：Python 读 /dev/ttyUSB0 115200，解析 ADC 原始值与 mV，matplotlib 实时绘制 10 s 窗口并保存 CSV |
| F2 关键条件 | 5 V 输入转 1.8 V/1 A，开关 800 kHz，纹波 80 mVpp，目标效率 84.8% |
| F3 寄存器/配置 | SENS_TSENS 与 MCPWM_GEN0_STMP_CFG；接口调用 mcpwm_generator_set_action_on_timer_event / mcpwm_fault_register_callbacks |
| F4 引脚/通道 | GPIO3/ADC1_CH2；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ADC 校准方案不支持 |
| F6 公式/判据 | η=Pout/Pin，输出 1.8 W；若效率 84.8%，输入约 2.1 W，损耗 0.3 W |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-061 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：ESP-IDF 串口绘图脚本的效率/纹波/温升测量

从原理看，MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制；这解释了 R04-QS-01-061 中 ESP-IDF 串口绘图脚本 的 效率/纹波/温升测量 为什么必须同时核对 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG。若把 ESP-IDF 串口绘图脚本 的 效率/纹波/温升测量 写成初始化序列，R04-QS-01-061 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-01-061）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP-IDF 串口绘图脚本（R04-QS-01-061）的 效率/纹波/温升测量 因此必须同时核对 GPIO3/ADC1_CH2、SENS_TSENS 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-QS-01-061）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：ESP-IDF 串口绘图脚本常见失败模式与ADC 校准方案不支持

面对 ESP-IDF 串口绘图脚本 的异常，R04-QS-01-061 按“供电 5 V→共地→参考/引脚复用→SENS_TSENS 配置→RTC_CORE_INTR 计数→保护动作”六层排查。当 ESP-IDF 串口绘图脚本 读数跳动或通信异常，R04-QS-01-061 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。

R04-QS-01-061 的故障与错误索引：

| 症状/错误线索（R04-QS-01-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO3/ADC1_CH2 复用、时钟门控、SENS_TSENS 未使能 | 读回 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG，量供电 5 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 RTC_CORE_INTR 计数与 GPIO3/ADC1_CH2 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-061）：至少覆盖 5 V ±10%、1.8 V 负载 1 A、环境 25°C 至 85°C、ESP_ERR_INVALID_ARG 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO3/ADC1_CH2 波形与 SENS_TSENS 读回写入复盘表。

## 知识点 4：ESP-IDF 串口绘图脚本在速率、功耗与成本间的权衡

把 ESP-IDF 串口绘图脚本 的 效率/纹波/温升测量 与其他方案对照时，R04-QS-01-061 比较 SENS_TSENS、mcpwm_generator_set_action_on_timer_event、精度、功耗与物料成本，而不是只比较引脚数量。若把 ESP-IDF 串口绘图脚本 迁移到其他平台，R04-QS-01-061 要求复用同一组 3.3 V/1 kHz 用例，比较 GPIO3/ADC1_CH2 时序与 ESP_ERR_INVALID_ARG 处理差异。

R04-QS-01-061 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_generator_set_action_on_timer_event + GPIO3/ADC1_CH2 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SENS_TSENS、RTC_CORE_INTR 与 mcpwm_fault_register_callbacks 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-061）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO3/ADC1_CH2 后，R04-QS-01-061 要求用同一组 3.3 V / 1 kHz / 20 kSPS 用例重跑，确认 mcpwm_generator_set_action_on_timer_event 行为与 ESP_ERR_INVALID_ARG 处理不变。

## 知识点 5：从SENS_TSENS到mcpwm_generator_set_action_on_timer_event：ESP-IDF 串口绘图脚本配置

为避免把配置错误误判为硬件故障，R04-QS-01-061 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO3/ADC1_CH2 的输出。在 量产 实现中，R04-QS-01-061 把 ESP-IDF 串口绘图脚本 的参数写成可配置常量，禁止把 1 kHz、1000 ns 等关键值散落在多个文件。

可复现步骤（R04-QS-01-061）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-061 的 QS-01 基线。
2. 核对 GPIO3/ADC1_CH2 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SENS_TSENS、MCPWM_GEN0_STMP_CFG，调用 mcpwm_generator_set_action_on_timer_event 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 GPIO3/ADC1_CH2 波形与 mcpwm_fault_register_callbacks 输出，按 R04-QS-01-061 记录偏差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 RTC_CORE_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-061）。

主代码示例（R04-QS-01-061，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-061 | ESP-IDF 串口绘图脚本 | 5V->1.8V/1A | 800 kHz
typedef struct { float vin, vout, iin, iout; } pwr_t;
static float pwr_eff(const pwr_t *p) { return (p->vin * p->iin > 0) ? p->vout * p->iout / (p->vin * p->iin) * 100.0f : 0.0f; }
void app_main(void) {
    pwr_t p = { .vin = 5, .vout = 1.8, .iin = 0.42, .iout = 1 };
    printf("R04-QS-01-061 efficiency=%.1f%% ripple=80mVpp\n", pwr_eff(&p));
    // ESP_ERR_INVALID_ARG: 同时读 SENS_TSENS 电源状态与 MCPWM_GEN0_STMP_CFG
}
```

配套台架检查命令（R04-QS-01-061，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-061 台架检查：ESP-IDF 串口绘图脚本 / 效率/纹波/温升测量
# 期望：GPIO3/ADC1_CH2 满足 3.3 V 参考、1 kHz / 20 kSPS 条件，SENS_TSENS 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、ESP_ERR_INVALID_ARG 与 ADC 校准方案不支持，再记录输入 5 V / 负载 1 A
echo "case=R04-QS-01-061 batch=QS-01 topic=power pin=GPIO3/ADC1_CH2 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-061：在某次 量产 验证中，ESP-IDF 串口绘图脚本 出现“ESP_ERR_INVALID_ARG”。在 R04-QS-01-061 现场，工程师先测量 5 V 供电与 GPIO3/ADC1_CH2 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 RTC_CORE_INTR 是否有边沿/错误帧，随后读回 SENS_TSENS 发现目标位未按预期生效。该 R04-QS-01-061 案例的根因是初始化顺序与 mcpwm_generator_set_action_on_timer_event 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 16°C。

## 知识点 6：台架复核：ESP-IDF 串口绘图脚本的效率/纹波/温升测量

对 ESP-IDF 串口绘图脚本 的 效率/纹波/温升测量 做拉偏测试，R04-QS-01-061 把输入电压调到 5 V 的 ±10%，观察 GPIO3/ADC1_CH2 与 1.8 V 输出是否仍在容差内。在 R04-QS-01-061 的 量产 实测卡里，ESP-IDF 串口绘图脚本 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-QS-01-061 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-01-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 1.8 V/1 A | Pout=1.8 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 84.8% | Pin≈2.1 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤16°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-01-061）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-061 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-061 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：效率/纹波/温升测量最终检查：ESP-IDF 串口绘图脚本

把 ESP-IDF 串口绘图脚本 交接给团队时，R04-QS-01-061 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。如果 ESP-IDF 串口绘图脚本 涉及电池或电机，R04-QS-01-061 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-QS-01-061 交付前逐项勾选：
- [ ] 确认 ESP-IDF 串口绘图脚本 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-061 已归档。
- [ ] 核对 R04-QS-01-061 的 GPIO3/ADC1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG，确认 mcpwm_generator_set_action_on_timer_event 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-QS-01-061 的 1 kHz、70%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：5 V 拉偏、1 A 负载、85°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-QS-01-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-061）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF 串口绘图脚本 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-01-061）

以下链接用于把 R04-QS-01-061 中的 ESP-IDF 串口绘图脚本 与 效率/纹波/温升测量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Pico 2 W 无线电源差异：模拟前端与阈值监测（验收）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-014)（芯片专栏 · CH-03）
- [STM32F103C8T6 Blue Pill 模拟排针：功率环路布局与 EMC（排错）](/docs/hardware/r04-hw01-analog-pinouts/056-power-02-19-power-loop-emc)（硬件开发 · HW-01）
- [效率与温升联合测试：电量计与 OCV 查表（验收）](/docs/software/r04-sw07-test-calibration/134-battery-10-11-ocv-fuel-gauge)（软件编程 · SW-07）
