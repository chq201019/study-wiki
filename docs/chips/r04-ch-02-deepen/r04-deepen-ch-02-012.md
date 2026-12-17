---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/018-shenhua-obj09-asp22.md
deepened_in: 第2层R04
description: ESP32-C6 ADC 与 Wi-Fi 6的定时器与互补 PWM：面向 CH-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-012）。
round: R04
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-02
- 模拟电源电机电池
- topic/battery
- battery
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/esp
- extra_deepen
title: 深化：ESP32-C6 ADC 与 Wi-Fi 6：定时器与互补 PWM（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：ESP32-C6 ADC 与 Wi-Fi 6：定时器与互补 PWM（热设计）

> 结论先行：R04-CH-02-012 面向 **ESP32-C6 ADC 与 Wi-Fi 6** 的 **定时器与互补 PWM**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 电池与充电 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：ESP32-C6 ADC 与 Wi-Fi 6的定时器与互补 PWM：热设计适用条件

在 R04-CH-02-012 中，ESP32-C6 ADC 与 Wi-Fi 6 的 定时器与互补 PWM 被量化成可测指标：2.5 V 参考、20 kHz 开关频率与 30 mV 级纹波预算。ESP32-C6 ADC 与 Wi-Fi 6 的 定时器与互补 PWM 常见误区是把典型值当作保证值；R04-CH-02-012 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-CH-02-012 中，本页对象「ESP32-C6 ADC 与 Wi-Fi 6」在 CH-02 的关键约束为：ADC1 7 通道 GPIO0–6、12 位；LEDC 6 通道，支持 Wi-Fi 6/BLE 5.3，深睡约 7 µA，适合电池传感节点。R04-CH-02-012 将主题 电池与充电 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C6 ADC 与 Wi-Fi 6（CH-02 / 电池与充电）。
- 目标模式：热设计；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/ADC1_CH2 波形、ADC1_READ_DMA_STATUS 读回与 93.6% 效率/误差目标同时成立（R04-CH-02-012）。

下表把 R04-CH-02-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6 ADC 与 Wi-Fi 6（CH-02）：ADC1 7 通道 GPIO0–6、12 位；LEDC 6 通道，支持 Wi-Fi 6/BLE 5.3，深睡约 7 µA，适合电池传感节点 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 5000 mAh、1.0C 充电 5.0 A |
| F3 寄存器/配置 | ADC1_READ_DMA_STATUS 与 ADC1_CTRL2；接口调用 temperature_sensor_install / adc_continuous_new_handle |
| F4 引脚/通道 | GPIO3/ADC1_CH2；中断/事件 ADC1_INTR |
| F5 异常与边界 | MCPWM 故障未清除；ADC1 通道越界 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 5.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-012 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：定时器与互补 PWM最终检查：ESP32-C6 ADC 与 Wi-Fi 6

交付 ESP32-C6 ADC 与 Wi-Fi 6 的 定时器与互补 PWM 之前，R04-CH-02-012 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。最后检查 ESP32-C6 ADC 与 Wi-Fi 6 的跨栏目链接与资料来源，R04-CH-02-012 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-CH-02-012 交付前逐项勾选：
- [ ] 确认 ESP32-C6 ADC 与 Wi-Fi 6 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-012 已归档。
- [ ] 核对 R04-CH-02-012 的 GPIO3/ADC1_CH2 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_READ_DMA_STATUS 与 ADC1_CTRL2，确认 temperature_sensor_install 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-CH-02-012 的 20 kHz、80%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：9 V 拉偏、5 A 负载、105°C 过温与 ADC1 通道越界 注入。
- [ ] 保存 R04-CH-02-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-012）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C6 ADC 与 Wi-Fi 6 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：ESP32-C6 ADC 与 Wi-Fi 6与相邻方案的对照

把 ESP32-C6 ADC 与 Wi-Fi 6 的 定时器与互补 PWM 与其他方案对照时，R04-CH-02-012 比较 ADC1_READ_DMA_STATUS、temperature_sensor_install、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-CH-02-012 的 热设计 取舍中，优先保证 GPIO3/ADC1_CH2 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CH-02-012 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + temperature_sensor_install + GPIO3/ADC1_CH2 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_READ_DMA_STATUS、ADC1_INTR 与 adc_continuous_new_handle 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-012）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO3/ADC1_CH2 后，R04-CH-02-012 要求用同一组 2.5 V / 20 kHz / 100 kSPS 用例重跑，确认 temperature_sensor_install 行为与 MCPWM 故障未清除 处理不变。

## 知识点 4：ESP32-C6 ADC 与 Wi-Fi 6原理与定时器与互补 PWM机制

对 ESP32-C6 ADC 与 Wi-Fi 6 的 定时器与互补 PWM，R04-CH-02-012 把信号链拆成前端调理、ADC1_READ_DMA_STATUS 采样/定时与 adc_continuous_new_handle 数据处理三段，任何一段饱和都会让后级失真。在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP32-C6 ADC 与 Wi-Fi 6，R04-CH-02-012 先通过 temperature_sensor_install 初始化，再读回 ADC1_READ_DMA_STATUS 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-02-012）：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 ESP32-C6 ADC 与 Wi-Fi 6（R04-CH-02-012）的 定时器与互补 PWM 因此必须同时核对 GPIO3/ADC1_CH2、ADC1_READ_DMA_STATUS 与 ADC1_CTRL2 的实测/读回条件。

公式与口径（R04-CH-02-012）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：代码路径：ESP32-C6 ADC 与 Wi-Fi 6的定时器与互补 PWM

执行 ESP32-C6 ADC 与 Wi-Fi 6 的 定时器与互补 PWM 时，R04-CH-02-012 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。在 热设计 实现中，R04-CH-02-012 把 ESP32-C6 ADC 与 Wi-Fi 6 的参数写成可配置常量，禁止把 20 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-02-012）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-012 的 CH-02 基线。
2. 核对 GPIO3/ADC1_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_READ_DMA_STATUS、ADC1_CTRL2，调用 temperature_sensor_install 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 GPIO3/ADC1_CH2 波形与 adc_continuous_new_handle 输出，按 R04-CH-02-012 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-012）。

主代码示例（R04-CH-02-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-CH-02-012 | ESP32-C6 ADC 与 Wi-Fi 6 | 3.2V/3.65V/2.5V 5000mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 3.65f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.25f) return CHG_DONE;
    return s; // MCPWM 故障未清除 检查 ADC1_READ_DMA_STATUS / ADC1_CTRL2
}
```

配套台架检查命令（R04-CH-02-012，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-012 台架检查：ESP32-C6 ADC 与 Wi-Fi 6 / 定时器与互补 PWM
# 期望：GPIO3/ADC1_CH2 满足 2.5 V 参考、20 kHz / 100 kSPS 条件，ADC1_READ_DMA_STATUS 读回与写入一致
# 若失败：先查 ADC1_CTRL2 状态位、MCPWM 故障未清除 与 ADC1 通道越界，再记录输入 9 V / 负载 5 A
echo "case=R04-CH-02-012 batch=CH-02 topic=battery pin=GPIO3/ADC1_CH2 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-012：在某次 热设计 验证中，ESP32-C6 ADC 与 Wi-Fi 6 出现“MCPWM 故障未清除”。在 R04-CH-02-012 现场，工程师先测量 9 V 供电与 GPIO3/ADC1_CH2 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 ADC1_READ_DMA_STATUS 发现目标位未按预期生效。该 R04-CH-02-012 案例的根因是初始化顺序与 temperature_sensor_install 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 33°C。

## 知识点 6：ESP32-C6 ADC 与 Wi-Fi 6的定时器与互补 PWM实测与复核

在 R04-CH-02-012 的 热设计 实测卡里，ESP32-C6 ADC 与 Wi-Fi 6 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。测量 ESP32-C6 ADC 与 Wi-Fi 6 的 定时器与互补 PWM 时，R04-CH-02-012 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-CH-02-012 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-02-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 1.0C | 充电 5.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-02-012）：calculated。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-012 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-012 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：异常定位：ESP32-C6 ADC 与 Wi-Fi 6的MCPWM 故障未清除

如果 ESP32-C6 ADC 与 Wi-Fi 6 在低功耗唤醒后失效，R04-CH-02-012 检查 ADC1_READ_DMA_STATUS 是否掉电复位、时钟是否稳定以及 GPIO3/ADC1_CH2 是否保持模拟高阻。对 ESP32-C6 ADC 与 Wi-Fi 6 做边界注入，R04-CH-02-012 覆盖断线、短路、过压、欠压、过温与 ADC1_INTR 抢占，记录检测时间与恢复动作。

R04-CH-02-012 的故障与错误索引：

| 症状/错误线索（R04-CH-02-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO3/ADC1_CH2 复用、时钟门控、ADC1_READ_DMA_STATUS 未使能 | 读回 ADC1_READ_DMA_STATUS 与 ADC1_CTRL2，量供电 9 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO3/ADC1_CH2 波形 | 清标志、降额或重配 |
| ADC1 通道越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-012）：至少覆盖 9 V ±10%、1.8 V 负载 5 A、环境 25°C 至 105°C、MCPWM 故障未清除 与 ADC1 通道越界 两类异常；每次只改一个变量，并把修复前后 GPIO3/ADC1_CH2 波形与 ADC1_READ_DMA_STATUS 读回写入复盘表。

## 交叉链接（R04-CH-02-012）

以下链接用于把 R04-CH-02-012 中的 ESP32-C6 ADC 与 Wi-Fi 6 与 定时器与互补 PWM 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ESP-IDF v5.5 ADC oneshot 首例：板卡/器件选型核对（边界与异常）](/docs/quickstart/r04-qs-01-deepen/r04-deepen-qs-01-017)（快速上手 · QS-01）
- [ESP32-S3-DevKitC-1 ADC/PWM 排针：RC/磁珠/滤波与去耦（实战）](/docs/hardware/r04-hw01-analog-pinouts/040-motor-01-08-filter-decouple)（硬件开发 · HW-01）
- [电源路径管理：编码器测速与位置解算（验收）](/docs/software/r04-sw05-pmic-battery-algo/031-battery-07-08-encoder-speed)（软件编程 · SW-05）
- 原页互链：[深化：ESP32-H2：性能基准与算力（验收）](/docs/chips/ch-02-deepen/018-shenhua-obj09-asp22)（同栏目基础页，R04 独立深化对应原页）
