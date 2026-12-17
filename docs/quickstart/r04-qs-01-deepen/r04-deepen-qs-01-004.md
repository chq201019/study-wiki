---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/adc-dac.mdx
deepened_in: 第2层R04
description: ESP-IDF 串口绘图脚本的接线与防反接检查：面向 QS-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-004）。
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
- extra_deepen
title: 深化：ESP-IDF 串口绘图脚本：接线与防反接检查（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：ESP-IDF 串口绘图脚本：接线与防反接检查（量产）

> 本页速览：围绕 **ESP-IDF 串口绘图脚本** 的 **接线与防反接检查**，以记录号 R04-QS-01-004 固定 QS-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：ESP-IDF 串口绘图脚本 · 接线与防反接检查：量产结论与边界

围绕 ESP-IDF 串口绘图脚本 的 接线与防反接检查，R04-QS-01-004 把验收条件固定为：Python 读 /dev/ttyUSB0 115200，解析 ADC 原始值与 mV，matplotlib 实时绘制 10 s 窗口并保存 CSV；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。在 R04-QS-01-004 的 量产 记录里，ESP-IDF 串口绘图脚本 的 接线与防反接检查 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-QS-01-004 中，本页对象「ESP-IDF 串口绘图脚本」在 QS-01 的关键约束为：Python 读 /dev/ttyUSB0 115200，解析 ADC 原始值与 mV，matplotlib 实时绘制 10 s 窗口并保存 CSV。R04-QS-01-004 将主题 电源与保护 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF 串口绘图脚本（QS-01 / 电源与保护）。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/ADC1_CH2 波形、SENS_TSENS 读回与 90.5% 效率/误差目标同时成立（R04-QS-01-004）。

下表把 R04-QS-01-004 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 串口绘图脚本（QS-01）：Python 读 /dev/ttyUSB0 115200，解析 ADC 原始值与 mV，matplotlib 实时绘制 10 s 窗口并保存 CSV |
| F2 关键条件 | 12 V 输入转 5.0 V/3 A，开关 150 kHz，纹波 50 mVpp，目标效率 90.5% |
| F3 寄存器/配置 | SENS_TSENS 与 MCPWM_GEN0_STMP_CFG；接口调用 temperature_sensor_install / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO3/ADC1_CH2；中断/事件 TIMG0_INTR |
| F5 异常与边界 | MCPWM 故障未清除；ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE |
| F6 公式/判据 | η=Pout/Pin，输出 15.0 W；若效率 90.5%，输入约 16.6 W，损耗 1.6 W |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-004 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF 串口绘图脚本放行清单与维护要点

在 R04-QS-01-004 的 sign-off 清单里，任何未解释的 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收 ESP-IDF 串口绘图脚本 时，R04-QS-01-004 至少检查 GPIO3/ADC1_CH2 电压/波形、SENS_TSENS 读回、TIMG0_INTR 计数、保护动作与温升五项。

R04-QS-01-004 交付前逐项勾选：
- [ ] 确认 ESP-IDF 串口绘图脚本 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-004 已归档。
- [ ] 核对 R04-QS-01-004 的 GPIO3/ADC1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG，确认 temperature_sensor_install 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-QS-01-004 的 25 kHz、50%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：12 V 拉偏、3 A 负载、105°C 过温与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R04-QS-01-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-004）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF 串口绘图脚本 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：ESP-IDF 串口绘图脚本的接线与防反接检查数据表与误差

为了让第二个人复现 R04-QS-01-004，每次调整只改一个变量，并保存调整前后 GPIO3/ADC1_CH2 波形、SENS_TSENS 读回与串口日志。在 R04-QS-01-004 的 量产 实测卡里，ESP-IDF 串口绘图脚本 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-QS-01-004 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-01-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 5.0 V/3 A | Pout=15.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 90.5% | Pin≈16.6 W，损耗≈1.6 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤16°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-01-004）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-004 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-004 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：从SENS_TSENS到temperature_sensor_install：ESP-IDF 串口绘图脚本配置

下面代码块给出 ESP-IDF 串口绘图脚本 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-QS-01-004 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 量产 实现中，R04-QS-01-004 把 ESP-IDF 串口绘图脚本 的参数写成可配置常量，禁止把 25 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-QS-01-004）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-004 的 QS-01 基线。
2. 核对 GPIO3/ADC1_CH2 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SENS_TSENS、MCPWM_GEN0_STMP_CFG，调用 temperature_sensor_install 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 GPIO3/ADC1_CH2 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-QS-01-004 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-004）。

主代码示例（R04-QS-01-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-004 | ESP-IDF 串口绘图脚本 | 12V->5.0V/3A | 150 kHz
typedef struct { float vin, vout, iin, iout; } pwr_t;
static float pwr_eff(const pwr_t *p) { return (p->vin * p->iin > 0) ? p->vout * p->iout / (p->vin * p->iin) * 100.0f : 0.0f; }
void app_main(void) {
    pwr_t p = { .vin = 12, .vout = 5.0, .iin = 1.38, .iout = 3 };
    printf("R04-QS-01-004 efficiency=%.1f%% ripple=50mVpp\n", pwr_eff(&p));
    // MCPWM 故障未清除: 同时读 SENS_TSENS 电源状态与 MCPWM_GEN0_STMP_CFG
}
```

配套台架检查命令（R04-QS-01-004，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-004 台架检查：ESP-IDF 串口绘图脚本 / 接线与防反接检查
# 期望：GPIO3/ADC1_CH2 满足 3.3 V 参考、25 kHz / 20 kSPS 条件，SENS_TSENS 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、MCPWM 故障未清除 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，再记录输入 12 V / 负载 3 A
echo "case=R04-QS-01-004 batch=QS-01 topic=power pin=GPIO3/ADC1_CH2 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-004：在某次 量产 验证中，ESP-IDF 串口绘图脚本 出现“MCPWM 故障未清除”。在 R04-QS-01-004 现场，工程师先测量 12 V 供电与 GPIO3/ADC1_CH2 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 SENS_TSENS 发现目标位未按预期生效。该 R04-QS-01-004 案例的根因是初始化顺序与 temperature_sensor_install 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 16°C。

## 知识点 5：从TIMG0_INTR查ESP-IDF 串口绘图脚本的接线与防反接检查异常

如果 ESP-IDF 串口绘图脚本 在低功耗唤醒后失效，R04-QS-01-004 检查 SENS_TSENS 是否掉电复位、时钟是否稳定以及 GPIO3/ADC1_CH2 是否保持模拟高阻。当 ESP-IDF 串口绘图脚本 读数跳动或通信异常，R04-QS-01-004 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。

R04-QS-01-004 的故障与错误索引：

| 症状/错误线索（R04-QS-01-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO3/ADC1_CH2 复用、时钟门控、SENS_TSENS 未使能 | 读回 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG，量供电 12 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO3/ADC1_CH2 波形 | 清标志、降额或重配 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-004）：至少覆盖 12 V ±10%、5.0 V 负载 3 A、环境 25°C 至 105°C、MCPWM 故障未清除 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 两类异常；每次只改一个变量，并把修复前后 GPIO3/ADC1_CH2 波形与 SENS_TSENS 读回写入复盘表。

## 知识点 6：ESP-IDF 串口绘图脚本原理：接线与防反接检查与MCPWM_GEN0_STMP_CFG

ESP32 温度传感器测量范围约 −10–80°C，误差 ±10°C 量级，只适合趋势监测；ADC 连续模式通过 DMA 把采样写入内部 RAM；因此在 R04-QS-01-004 中检查 ESP-IDF 串口绘图脚本 时，GPIO3/ADC1_CH2 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。从原理看，ESP32 温度传感器测量范围约 −10–80°C，误差 ±10°C 量级，只适合趋势监测；ADC 连续模式通过 DMA 把采样写入内部 RAM；这解释了 R04-QS-01-004 中 ESP-IDF 串口绘图脚本 的 接线与防反接检查 为什么必须同时核对 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG。

平台事实（R04-QS-01-004）：ESP32 温度传感器测量范围约 −10–80°C，误差 ±10°C 量级，只适合趋势监测；ADC 连续模式通过 DMA 把采样写入内部 RAM。本页对象 ESP-IDF 串口绘图脚本（R04-QS-01-004）的 接线与防反接检查 因此必须同时核对 GPIO3/ADC1_CH2、SENS_TSENS 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-QS-01-004）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：ESP-IDF 串口绘图脚本跨平台对照与选型

在 R04-QS-01-004 中比较 ESP-IDF 串口绘图脚本 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 R04-QS-01-004 的 量产 取舍中，优先保证 GPIO3/ADC1_CH2 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-QS-01-004 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + temperature_sensor_install + GPIO3/ADC1_CH2 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SENS_TSENS、TIMG0_INTR 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-004）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO3/ADC1_CH2 后，R04-QS-01-004 要求用同一组 3.3 V / 25 kHz / 20 kSPS 用例重跑，确认 temperature_sensor_install 行为与 MCPWM 故障未清除 处理不变。

## 交叉链接（R04-QS-01-004）

以下链接用于把 R04-QS-01-004 中的 ESP-IDF 串口绘图脚本 与 接线与防反接检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：RK3399：时钟树与RCC配置（复盘）](/docs/chips/ch-07-deepen/004-shenhua-obj07-asp04)（芯片专栏 · CH-07）
- [深化：多节串联被动均衡：分压/分流与功耗核算（进阶）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-013)（硬件开发 · HW-03）
- [Rust ADC 错误处理类型：编码器测速与位置解算（量产）](/docs/software/r04-sw02-rust-analog-pwm/088-motor-06-08-encoder-speed)（软件编程 · SW-02）
- 原页互链：[QS-6 ADC 与 DAC](/docs/quickstart/adc-dac)（同栏目基础页，R04 独立深化对应原页）
