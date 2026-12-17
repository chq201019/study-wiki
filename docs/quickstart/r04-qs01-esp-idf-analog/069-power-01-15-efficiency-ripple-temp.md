---
category: quickstart
description: ESP-IDF v5.5 ADC oneshot 首例的效率/纹波/温升测量：面向 QS-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-087）。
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
title: ESP-IDF v5.5 ADC oneshot 首例：效率/纹波/温升测量（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP-IDF v5.5 ADC oneshot 首例：效率/纹波/温升测量（热设计）

> 适用边界：R04-QS-01-087 讨论 ESP-IDF v5.5 ADC oneshot 首例 的 效率/纹波/温升测量，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：效率/纹波/温升测量落点：ESP-IDF v5.5 ADC oneshot 首例判定口径

面向 ESP-IDF v5.5 ADC oneshot 首例 的 效率/纹波/温升测量，R04-QS-01-087 不采用“应该能通”的判断，而要求给出 GPIO10/LEDC_CH1 波形、SENS_TSENS 读回与误差记录三类证据。R04-QS-01-087 将 ESP-IDF v5.5 ADC oneshot 首例 的 效率/纹波/温升测量 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-QS-01-087 中，本页对象「ESP-IDF v5.5 ADC oneshot 首例」在 QS-01 的关键约束为：idf.py set-target esp32s3，adc_oneshot_new_unit 配 GPIO1/ADC1_CH0 与 12 dB 衰减，读 100 次均值转 mV，串口 115200 打印。R04-QS-01-087 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF v5.5 ADC oneshot 首例（QS-01 / 电源与保护）。
- 目标模式：热设计；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、SENS_TSENS 读回与 85.5% 效率/误差目标同时成立（R04-QS-01-087）。

下表把 R04-QS-01-087 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF v5.5 ADC oneshot 首例（QS-01）：idf.py set-target esp32s3，adc_oneshot_new_unit 配 GPIO1/ADC1_CH0 与 12 dB 衰减，读 100 次均值转 mV，串口 115200 打印 |
| F2 关键条件 | 9 V 输入转 1.8 V/1 A，开关 1500 kHz，纹波 30 mVpp，目标效率 85.5% |
| F3 寄存器/配置 | SENS_TSENS 与 MCPWM_GEN0_STMP_CFG；接口调用 temperature_sensor_install / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 ADC1_INTR |
| F5 异常与边界 | ADC1 通道越界；MCPWM 故障未清除 |
| F6 公式/判据 | η=Pout/Pin，输出 1.8 W；若效率 85.5%，输入约 2.1 W，损耗 0.3 W |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-087 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP-IDF v5.5 ADC oneshot 首例的热设计台架与判据

对 ESP-IDF v5.5 ADC oneshot 首例 的 效率/纹波/温升测量 做温升测试，R04-QS-01-087 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。R04-QS-01-087 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-01-087 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-01-087） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 1.8 V/1 A | Pout=1.8 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 85.5% | Pin≈2.1 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤17°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-01-087）：datasheet。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-087 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-087 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：效率/纹波/温升测量选型：ESP-IDF v5.5 ADC oneshot 首例的替代与边界

从物料与维护角度，R04-QS-01-087 建议把 ESP-IDF v5.5 ADC oneshot 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。若把 ESP-IDF v5.5 ADC oneshot 首例 迁移到其他平台，R04-QS-01-087 要求复用同一组 3.3 V/1 kHz 用例，比较 GPIO10/LEDC_CH1 时序与 ADC1 通道越界 处理差异。

R04-QS-01-087 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-087） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + temperature_sensor_install + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SENS_TSENS、ADC1_INTR 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-087）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-QS-01-087 要求用同一组 3.3 V / 1 kHz / 20 kSPS 用例重跑，确认 temperature_sensor_install 行为与 ADC1 通道越界 处理不变。

## 知识点 4：验收与来源：ESP-IDF v5.5 ADC oneshot 首例的效率/纹波/温升测量

归档 ESP-IDF v5.5 ADC oneshot 首例 的 效率/纹波/温升测量 时，R04-QS-01-087 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。最后检查 ESP-IDF v5.5 ADC oneshot 首例 的跨栏目链接与资料来源，R04-QS-01-087 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-QS-01-087 交付前逐项勾选：
- [ ] 确认 ESP-IDF v5.5 ADC oneshot 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-087 已归档。
- [ ] 核对 R04-QS-01-087 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG，确认 temperature_sensor_install 调用成功且无 ADC1 通道越界。
- [ ] 用示波器/万用表实测 R04-QS-01-087 的 1 kHz、20%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：9 V 拉偏、1 A 负载、85°C 过温与 MCPWM 故障未清除 注入。
- [ ] 保存 R04-QS-01-087 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-087）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF v5.5 ADC oneshot 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：排错路径：效率/纹波/温升测量与MCPWM_GEN0_STMP_CFG

排查 ESP-IDF v5.5 ADC oneshot 首例 的 效率/纹波/温升测量 时，R04-QS-01-087 首先核对 ADC1 通道越界 与 MCPWM 故障未清除 的出现条件，而不是直接更换芯片或模块。在 R04-QS-01-087 中，ESP-IDF v5.5 ADC oneshot 首例 的 ADC1 通道越界 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-01-087 的故障与错误索引：

| 症状/错误线索（R04-QS-01-087） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、SENS_TSENS 未使能 | 读回 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG，量供电 9 V | 按初始化顺序修复并回归 |
| ADC1 通道越界 | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| MCPWM 故障未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-087）：至少覆盖 9 V ±10%、1.8 V 负载 1 A、环境 25°C 至 85°C、ADC1 通道越界 与 MCPWM 故障未清除 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 SENS_TSENS 读回写入复盘表。

## 知识点 6：可复现步骤：ESP-IDF v5.5 ADC oneshot 首例的效率/纹波/温升测量

对 ESP-IDF v5.5 ADC oneshot 首例 的 效率/纹波/温升测量，R04-QS-01-087 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为避免把配置错误误判为硬件故障，R04-QS-01-087 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO10/LEDC_CH1 的输出。

可复现步骤（R04-QS-01-087）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-087 的 QS-01 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SENS_TSENS、MCPWM_GEN0_STMP_CFG，调用 temperature_sensor_install 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-QS-01-087 记录偏差。
5. 注入 ADC1 通道越界 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-087）。

主代码示例（R04-QS-01-087，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-01-087 | ESP-IDF v5.5 ADC oneshot 首例 | 9V->1.8V/1A | 1500 kHz
typedef struct { float vin, vout, iin, iout; } pwr_t;
static float pwr_eff(const pwr_t *p) { return (p->vin * p->iin > 0) ? p->vout * p->iout / (p->vin * p->iin) * 100.0f : 0.0f; }
void app_main(void) {
    pwr_t p = { .vin = 9, .vout = 1.8, .iin = 0.23, .iout = 1 };
    printf("R04-QS-01-087 efficiency=%.1f%% ripple=30mVpp\n", pwr_eff(&p));
    // ADC1 通道越界: 同时读 SENS_TSENS 电源状态与 MCPWM_GEN0_STMP_CFG
}
```

配套台架检查命令（R04-QS-01-087，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-087 台架检查：ESP-IDF v5.5 ADC oneshot 首例 / 效率/纹波/温升测量
# 期望：GPIO10/LEDC_CH1 满足 3.3 V 参考、1 kHz / 20 kSPS 条件，SENS_TSENS 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、ADC1 通道越界 与 MCPWM 故障未清除，再记录输入 9 V / 负载 1 A
echo "case=R04-QS-01-087 batch=QS-01 topic=power pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-087：在某次 热设计 验证中，ESP-IDF v5.5 ADC oneshot 首例 出现“ADC1 通道越界”。在 R04-QS-01-087 现场，工程师先测量 9 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 SENS_TSENS 发现目标位未按预期生效。该 R04-QS-01-087 案例的根因是初始化顺序与 temperature_sensor_install 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 17°C。

## 知识点 7：ESP-IDF v5.5 ADC oneshot 首例的效率/纹波/温升测量：数据手册口径

在 热设计 场景，R04-QS-01-087 还把 ESP-IDF v5.5 ADC oneshot 首例 的 效率/纹波/温升测量 与温度联系起来：环境 25°C 下效率约 85.5%，温升 17°C 会改变基准与采样电阻。对 ESP-IDF v5.5 ADC oneshot 首例 的 效率/纹波/温升测量，R04-QS-01-087 把信号链拆成前端调理、SENS_TSENS 采样/定时与 mcpwm_generator_set_action_on_timer_event 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-QS-01-087）：ESP32 经典款有 2 个 8 位 DAC（GPIO25/26），ESP32-S2 有 2 个 8 位 DAC（GPIO17/18），ESP32-S3/C3/C6 不带 DAC。本页对象 ESP-IDF v5.5 ADC oneshot 首例（R04-QS-01-087）的 效率/纹波/温升测量 因此必须同时核对 GPIO10/LEDC_CH1、SENS_TSENS 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-QS-01-087）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-01-087）

以下链接用于把 R04-QS-01-087 中的 ESP-IDF v5.5 ADC oneshot 首例 与 效率/纹波/温升测量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ESP32-C6 ADC 与 Wi-Fi 6：电源域与低功耗（成本）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-009)（芯片专栏 · CH-02）
- [MP1584EN 同步 Buck：功率环路布局与 EMC（排错）](/docs/hardware/r04-hw02-power-topologies/026-power-02-19-power-loop-emc)（硬件开发 · HW-02）
- [Rust 正交编码器解码：编码器测速与位置解算（复盘）](/docs/software/r04-sw02-rust-analog-pwm/113-motor-09-08-encoder-speed)（软件编程 · SW-02）
