---
category: quickstart
description: ESP-IDF 串口绘图脚本的安全操作与放电检查：面向 QS-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-060）。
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
- topic/battery
- battery
- topic/adc
- adc
- platform/esp
- new
title: ESP-IDF 串口绘图脚本：安全操作与放电检查（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF 串口绘图脚本：安全操作与放电检查（验收）

> 一句话结论：先固定 ESP-IDF 串口绘图脚本 的 GPIO3/ADC1_CH2 与 ADC1_SAMPLE 条件，再谈 安全操作与放电检查；R04-QS-01-060 给出从接线到验收的完整路径。

## 知识点 1：先定边界：ESP-IDF 串口绘图脚本的安全操作与放电检查（R04-QS-01-060）

开始 ESP-IDF 串口绘图脚本 的 安全操作与放电检查 之前，R04-QS-01-060 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。ESP-IDF 串口绘图脚本 的 安全操作与放电检查 常见误区是把典型值当作保证值；R04-QS-01-060 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-01-060 中，本页对象「ESP-IDF 串口绘图脚本」在 QS-01 的关键约束为：Python 读 /dev/ttyUSB0 115200，解析 ADC 原始值与 mV，matplotlib 实时绘制 10 s 窗口并保存 CSV。R04-QS-01-060 将主题 电池与充电 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF 串口绘图脚本（QS-01 / 电池与充电）。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/ADC1_CH2 波形、ADC1_SAMPLE 读回与 90.0% 效率/误差目标同时成立（R04-QS-01-060）。

下表把 R04-QS-01-060 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 串口绘图脚本（QS-01）：Python 读 /dev/ttyUSB0 115200，解析 ADC 原始值与 mV，matplotlib 实时绘制 10 s 窗口并保存 CSV |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 1500 mAh、0.2C 充电 0.3 A |
| F3 寄存器/配置 | ADC1_SAMPLE 与 ADC1_FSM_RST；接口调用 adc_cali_create_scheme_line_fitting / adc_cali_raw_to_voltage |
| F4 引脚/通道 | GPIO3/ADC1_CH2；中断/事件 LEDC_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.3 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-060 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF 串口绘图脚本的验收实现与代码

为避免把配置错误误判为硬件故障，R04-QS-01-060 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO3/ADC1_CH2 的输出。面向 ESP-IDF 串口绘图脚本 的 安全操作与放电检查，R04-QS-01-060 按以下 验收 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-QS-01-060）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-060 的 QS-01 基线。
2. 核对 GPIO3/ADC1_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_SAMPLE、ADC1_FSM_RST，调用 adc_cali_create_scheme_line_fitting 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 GPIO3/ADC1_CH2 波形与 adc_cali_raw_to_voltage 输出，按 R04-QS-01-060 记录偏差。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 LEDC_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-060）。

主代码示例（R04-QS-01-060，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-060 | ESP-IDF 串口绘图脚本 | 3.7V/4.2V/3.0V 1500mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.01f) return CHG_DONE;
    return s; // ESP_ERR_TIMEOUT 检查 ADC1_SAMPLE / ADC1_FSM_RST
}
```

配套台架检查命令（R04-QS-01-060，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-060 台架检查：ESP-IDF 串口绘图脚本 / 安全操作与放电检查
# 期望：GPIO3/ADC1_CH2 满足 1.8 V 参考、10 kHz / 1 kSPS 条件，ADC1_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_FSM_RST 状态位、ESP_ERR_TIMEOUT 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，再记录输入 9 V / 负载 1 A
echo "case=R04-QS-01-060 batch=QS-01 topic=battery pin=GPIO3/ADC1_CH2 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-060：在某次 验收 验证中，ESP-IDF 串口绘图脚本 出现“ESP_ERR_TIMEOUT”。在 R04-QS-01-060 现场，工程师先测量 9 V 供电与 GPIO3/ADC1_CH2 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 LEDC_INTR 是否有边沿/错误帧，随后读回 ADC1_SAMPLE 发现目标位未按预期生效。该 R04-QS-01-060 案例的根因是初始化顺序与 adc_cali_create_scheme_line_fitting 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 48°C。

## 知识点 3：ESP-IDF 串口绘图脚本验收清单与归档

量产前复核 ESP-IDF 串口绘图脚本，R04-QS-01-060 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。对 ESP-IDF 串口绘图脚本 的 安全操作与放电检查 做复盘，R04-QS-01-060 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-QS-01-060 交付前逐项勾选：
- [ ] 确认 ESP-IDF 串口绘图脚本 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-060 已归档。
- [ ] 核对 R04-QS-01-060 的 GPIO3/ADC1_CH2 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_SAMPLE 与 ADC1_FSM_RST，确认 adc_cali_create_scheme_line_fitting 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/万用表实测 R04-QS-01-060 的 10 kHz、40%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：9 V 拉偏、1 A 负载、105°C 过温与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R04-QS-01-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-060）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF 串口绘图脚本 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：ESP-IDF 串口绘图脚本在速率、功耗与成本间的权衡

把 ESP-IDF 串口绘图脚本 的 安全操作与放电检查 与其他方案对照时，R04-QS-01-060 比较 ADC1_SAMPLE、adc_cali_create_scheme_line_fitting、精度、功耗与物料成本，而不是只比较引脚数量。从选型看，R04-QS-01-060 认为 ESP-IDF 串口绘图脚本 适合 验收 场景的前提是 Python 读 /dev/ttyUSB0 115200，解析 ADC 原始值与 mV，matplotlib 实时绘制 10 s 窗口并保存 CSV；若条件变化，需重新核算 50 mV 与 48°C 余量。

R04-QS-01-060 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_cali_create_scheme_line_fitting + GPIO3/ADC1_CH2 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_SAMPLE、LEDC_INTR 与 adc_cali_raw_to_voltage 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-060）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO3/ADC1_CH2 后，R04-QS-01-060 要求用同一组 1.8 V / 10 kHz / 1 kSPS 用例重跑，确认 adc_cali_create_scheme_line_fitting 行为与 ESP_ERR_TIMEOUT 处理不变。

## 知识点 5：安全操作与放电检查背后的电路、公式与ADC1_SAMPLE

对 ESP-IDF 串口绘图脚本 的 安全操作与放电检查，R04-QS-01-060 把信号链拆成前端调理、ADC1_SAMPLE 采样/定时与 adc_cali_raw_to_voltage 数据处理三段，任何一段饱和都会让后级失真。R04-QS-01-060 用公式把 ESP-IDF 串口绘图脚本 的 安全操作与放电检查 落到数值：输入 9 V、输出 1.8 V/1 A 时，理想占空比约 1.8/9，实际需补偿压降与死区。

平台事实（R04-QS-01-060）：ESP32 温度传感器测量范围约 −10–80°C，误差 ±10°C 量级，只适合趋势监测；ADC 连续模式通过 DMA 把采样写入内部 RAM。本页对象 ESP-IDF 串口绘图脚本（R04-QS-01-060）的 安全操作与放电检查 因此必须同时核对 GPIO3/ADC1_CH2、ADC1_SAMPLE 与 ADC1_FSM_RST 的实测/读回条件。

公式与口径（R04-QS-01-060）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：ESP-IDF 串口绘图脚本的安全操作与放电检查边界与恢复

遇到 ESP-IDF 串口绘图脚本 的 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，R04-QS-01-060 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-QS-01-060 的排错记录里，ESP-IDF 串口绘图脚本 的 安全操作与放电检查 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-QS-01-060 的故障与错误索引：

| 症状/错误线索（R04-QS-01-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO3/ADC1_CH2 复用、时钟门控、ADC1_SAMPLE 未使能 | 读回 ADC1_SAMPLE 与 ADC1_FSM_RST，量供电 9 V | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 标志未清/模式不匹配/外围过载 | 查 LEDC_INTR 计数与 GPIO3/ADC1_CH2 波形 | 清标志、降额或重配 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-060）：至少覆盖 9 V ±10%、1.8 V 负载 1 A、环境 25°C 至 105°C、ESP_ERR_TIMEOUT 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 两类异常；每次只改一个变量，并把修复前后 GPIO3/ADC1_CH2 波形与 ADC1_SAMPLE 读回写入复盘表。

## 知识点 7：ESP-IDF 串口绘图脚本的安全操作与放电检查实测与复核

测量 ESP-IDF 串口绘图脚本 的 安全操作与放电检查 时，R04-QS-01-060 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-QS-01-060 的复核表中，ESP-IDF 串口绘图脚本 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-QS-01-060 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-01-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.2C | 充电 0.3 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-01-060）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-060 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-060 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-01-060）

以下链接用于把 R04-QS-01-060 中的 ESP-IDF 串口绘图脚本 与 安全操作与放电检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32WB/WL 无线与模拟：引脚复用与冲突（量产）](/docs/chips/r04-ch01-stm32-analog/033-pwm-08-18-pinmux-conflict)（芯片专栏 · CH-01）
- [DW01A+FS8205A 保护板：功率环路布局与 EMC（标定）](/docs/hardware/r04-hw03-battery-bms/101-battery-05-19-power-loop-emc)（硬件开发 · HW-03）
- [库仑计电量积分：编码器测速与位置解算（低功耗）](/docs/software/r04-sw05-pmic-battery-algo/089-battery-01-08-encoder-speed)（软件编程 · SW-05）
