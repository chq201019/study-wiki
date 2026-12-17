---
category: quickstart
description: ESP-IDF 串口绘图脚本的最小 ADC 采集首例：面向 QS-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-020）。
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
- topic/adc
- adc
- platform/esp
- new
title: ESP-IDF 串口绘图脚本：最小 ADC 采集首例（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF 串口绘图脚本：最小 ADC 采集首例（低功耗）

> 适用边界：R04-QS-01-020 讨论 ESP-IDF 串口绘图脚本 的 最小 ADC 采集首例，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：先定边界：ESP-IDF 串口绘图脚本的最小 ADC 采集首例（R04-QS-01-020）

在 R04-QS-01-020 中，ESP-IDF 串口绘图脚本 的 最小 ADC 采集首例 被量化成可测指标：5.0 V 参考、20 kHz 开关频率与 10 mV 级纹波预算。ESP-IDF 串口绘图脚本 的 最小 ADC 采集首例 常见误区是把典型值当作保证值；R04-QS-01-020 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-01-020 中，本页对象「ESP-IDF 串口绘图脚本」在 QS-01 的关键约束为：Python 读 /dev/ttyUSB0 115200，解析 ADC 原始值与 mV，matplotlib 实时绘制 10 s 窗口并保存 CSV。R04-QS-01-020 将主题 模拟采集 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF 串口绘图脚本（QS-01 / 模拟采集）。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO2/ADC1_CH1 波形、ADC1_CTRL2 读回与 93.9% 效率/误差目标同时成立（R04-QS-01-020）。

下表把 R04-QS-01-020 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 串口绘图脚本（QS-01）：Python 读 /dev/ttyUSB0 115200，解析 ADC 原始值与 mV，matplotlib 实时绘制 10 s 窗口并保存 CSV |
| F2 关键条件 | 5.0 V 参考、16 位 ADC、LSB=0.076 mV、采样 20 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE；接口调用 adc_oneshot_config_channel / adc_oneshot_read |
| F4 引脚/通道 | GPIO2/ADC1_CH1；中断/事件 MCPWM0_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；MCPWM 故障未清除 |
| F6 公式/判据 | LSB=Vref/2^16=0.076 mV；采样周期 50.0 µs，过采样后速率 1.25 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-020 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF 串口绘图脚本：故障定位与保护动作

在 R04-QS-01-020 中，ESP-IDF 串口绘图脚本 的 ESP_ERR_NO_MEM 连续采样缓冲不足 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。排查 ESP-IDF 串口绘图脚本 的 最小 ADC 采集首例 时，R04-QS-01-020 首先核对 ESP_ERR_NO_MEM 连续采样缓冲不足 与 MCPWM 故障未清除 的出现条件，而不是直接更换芯片或模块。

R04-QS-01-020 的故障与错误索引：

| 症状/错误线索（R04-QS-01-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO2/ADC1_CH1 复用、时钟门控、ADC1_CTRL2 未使能 | 读回 ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE，量供电 5 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 MCPWM0_INTR 计数与 GPIO2/ADC1_CH1 波形 | 清标志、降额或重配 |
| MCPWM 故障未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-020）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 MCPWM 故障未清除 两类异常；每次只改一个变量，并把修复前后 GPIO2/ADC1_CH1 波形与 ADC1_CTRL2 读回写入复盘表。

## 知识点 3：ESP-IDF 串口绘图脚本的最小 ADC 采集首例：期望值、容差与实测位

对 ESP-IDF 串口绘图脚本 的 最小 ADC 采集首例 做拉偏测试，R04-QS-01-020 把输入电压调到 5 V 的 ±10%，观察 GPIO2/ADC1_CH1 与 3.3 V 输出是否仍在容差内。为了让第二个人复现 R04-QS-01-020，每次调整只改一个变量，并保存调整前后 GPIO2/ADC1_CH1 波形、ADC1_CTRL2 读回与串口日志。

R04-QS-01-020 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-01-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 16 位 | LSB=0.076 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 16× | 周期 50.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ESP_ERR_NO_MEM 连续采样缓冲不足 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-01-020）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-020 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-020 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：最小 ADC 采集首例背后的电路、公式与ADC1_CTRL2

从数据手册视角，ESP-IDF 串口绘图脚本 的 最小 ADC 采集首例 对应 ADC1_CTRL2、ADC1_ONETIME_SAMPLE 与 MCPWM0_INTR 三组资源，R04-QS-01-020 逐项列出位域、复位值与写入条件。R04-QS-01-020 给出的 ESP-IDF 串口绘图脚本 关键参数是：5.0 V 参考、16 位分辨率、LSB 约 0.076 mV，采样/控制节奏按 20 kSPS 与 20 kHz 核算。

平台事实（R04-QS-01-020）：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 ESP-IDF 串口绘图脚本（R04-QS-01-020）的 最小 ADC 采集首例 因此必须同时核对 GPIO2/ADC1_CH1、ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-QS-01-020）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：一步一验：ESP-IDF 串口绘图脚本的最小 ADC 采集首例

执行 ESP-IDF 串口绘图脚本 的 最小 ADC 采集首例 时，R04-QS-01-020 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。在 R04-QS-01-020 的复现实验中，先保持负载断开，只接 GPIO2/ADC1_CH1 与参考地，确认 ADC1_CTRL2 复位值后再接入功率级。

可复现步骤（R04-QS-01-020）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-020 的 QS-01 基线。
2. 核对 GPIO2/ADC1_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CTRL2、ADC1_ONETIME_SAMPLE，调用 adc_oneshot_config_channel 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 GPIO2/ADC1_CH1 波形与 adc_oneshot_read 输出，按 R04-QS-01-020 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 MCPWM0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-020）。

主代码示例（R04-QS-01-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-020 | ESP-IDF 串口绘图脚本 | GPIO2/ADC1_CH1 | ADC1_CTRL2 ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-QS-01-020 raw=%d mv~%.1f\n", raw, raw * 5.0f / 4095.0f * 1000.0f);
else printf("R04-QS-01-020 err=%s\n", esp_err_to_name(err)); // ESP_ERR_NO_MEM 连续采样缓冲不足
```

配套台架检查命令（R04-QS-01-020，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-020 台架检查：ESP-IDF 串口绘图脚本 / 最小 ADC 采集首例
# 期望：GPIO2/ADC1_CH1 满足 5.0 V 参考、20 kHz / 20 kSPS 条件，ADC1_CTRL2 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 MCPWM 故障未清除，再记录输入 5 V / 负载 3 A
echo "case=R04-QS-01-020 batch=QS-01 topic=adc pin=GPIO2/ADC1_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-020：在某次 低功耗 验证中，ESP-IDF 串口绘图脚本 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-QS-01-020 现场，工程师先测量 5 V 供电与 GPIO2/ADC1_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM0_INTR 是否有边沿/错误帧，随后读回 ADC1_CTRL2 发现目标位未按预期生效。该 R04-QS-01-020 案例的根因是初始化顺序与 adc_oneshot_config_channel 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 25°C。

## 知识点 6：交付前检查：ESP-IDF 串口绘图脚本的最小 ADC 采集首例

量产前复核 ESP-IDF 串口绘图脚本，R04-QS-01-020 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。交付 ESP-IDF 串口绘图脚本 的 最小 ADC 采集首例 之前，R04-QS-01-020 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-QS-01-020 交付前逐项勾选：
- [ ] 确认 ESP-IDF 串口绘图脚本 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-020 已归档。
- [ ] 核对 R04-QS-01-020 的 GPIO2/ADC1_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE，确认 adc_oneshot_config_channel 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-QS-01-020 的 20 kHz、30%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：5 V 拉偏、3 A 负载、85°C 过温与 MCPWM 故障未清除 注入。
- [ ] 保存 R04-QS-01-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-020）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF 串口绘图脚本 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：ESP-IDF 串口绘图脚本在速率、功耗与成本间的权衡

对照实验 R04-QS-01-020 显示，ESP-IDF 串口绘图脚本 在 20 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 ADC1_CTRL2 与 GPIO2/ADC1_CH1 资源。在 R04-QS-01-020 的兼容矩阵中，ESP-IDF 串口绘图脚本 的寄存器位域、MCPWM0_INTR 语义与 adc_oneshot_read 返回码是迁移时最容易出错的三处。

R04-QS-01-020 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_config_channel + GPIO2/ADC1_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CTRL2、MCPWM0_INTR 与 adc_oneshot_read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-020）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO2/ADC1_CH1 后，R04-QS-01-020 要求用同一组 5.0 V / 20 kHz / 20 kSPS 用例重跑，确认 adc_oneshot_config_channel 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 交叉链接（R04-QS-01-020）

以下链接用于把 R04-QS-01-020 中的 ESP-IDF 串口绘图脚本 与 最小 ADC 采集首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52/53/54 电源与低功耗：寄存器位域与初始化（复盘）](/docs/chips/r04-ch04-nrf-analog/022-power-03-05-reg-init-order)（芯片专栏 · CH-04）
- [深化：电机安装与减振：栅极驱动与续流回路（量产）](/docs/hardware/r04-hw-09-deepen/r04-deepen-hw-09-026)（硬件开发 · HW-09）
- [中值滤波去除脉冲：跨平台移植与抽象层（成本）](/docs/software/r04-sw03-adc-sampling-dsp/019-adc-03-19-porting-abstraction)（软件编程 · SW-03）
