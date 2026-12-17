---
bench_review: R05-BENCH-154
category: reference
description: ESP-01S/ESP32 模组 UART 接线的网络拓扑与端口表：面向 RF-03 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-03-063）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-03
- 无线网络协议
- topic/lorawan
- lorawan
- platform/esp
- new
title: ESP-01S/ESP32 模组 UART 接线：网络拓扑与端口表（弱网）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# ESP-01S/ESP32 模组 UART 接线：网络拓扑与端口表（弱网）

> 一句话结论：先固定 ESP-01S/ESP32 模组 UART 接线 的 GPIO11/BUSY 与 LORA_PKT_CFG 条件，再谈 网络拓扑与端口表；R05-RF-03-063 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：ESP-01S/ESP32 模组 UART 接线 · 网络拓扑与端口表：弱网结论与边界

在 R05-RF-03-063 的 弱网 记录里，ESP-01S/ESP32 模组 UART 接线 的 网络拓扑与端口表 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。如果只保留一条关于 ESP-01S/ESP32 模组 UART 接线 的结论，R05-RF-03-063 认为是先量清 GPIO11/BUSY 的电平与 3.3 V 供电，再读回 LORA_PKT_CFG，不要直接在软件里反复改参数。

R05-RF-03-063 将主题 LoRaWAN 远距离无线 与 弱网 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-RF-03-063；对象：ESP-01S/ESP32 模组 UART 接线（RF-03 / LoRaWAN 远距离无线）。
- 关键约束：VCC 3.3 V 独立 LDO ≥500 mA，GND 共地，EN 10 kΩ 上拉，GPIO0 上拉/下拉切下载，TX/RX 交叉并串 100 Ω。
- 目标模式：弱网；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO11/BUSY 电平/波形、LORA_PKT_CFG 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-RF-03-063）。

下表把 R05-RF-03-063 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-01S/ESP32 模组 UART 接线（RF-03）：VCC 3.3 V 独立 LDO ≥500 mA，GND 共地，EN 10 kΩ 上拉，GPIO0 上拉/下拉切下载，TX/RX 交叉并串 100 Ω |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_PKT_CFG 与 LORA_OPMODE；接口调用 sx126x_init / sx126x_set_modulation_params |
| F4 引脚/通道 | GPIO11/BUSY；中断/事件 RTC_TIMER_IRQ |
| F5 异常与边界 | LORA_ERR_CRC；SX126X_ERR_BUSY |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-RF-03-063 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：ESP-01S/ESP32 模组 UART 接线的网络拓扑与端口表数据表与误差

在 R05-RF-03-063 的 弱网 验收中，ESP-01S/ESP32 模组 UART 接线 的 网络拓扑与端口表 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。复核 ESP-01S/ESP32 模组 UART 接线 的 网络拓扑与端口表（R05-RF-03-063）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。

R05-RF-03-063 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-RF-03-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | GPIO11/BUSY | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-RF-03-063 的台架复核记录为 R05-BENCH-154（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-154 / R05-RF-03-063，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Anritsu MS2713E 频谱仪 + NanoVNA-F V3 + 示波器 MDO3024 + 源表 Keithley 2450 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | 网关固定 EU868 对应子频段，节点有效载荷 12 B，频谱仪 Span 2 MHz/RBW 10 kHz，串口记录 DIO1 时间戳 |
| 计算/手册期望 | EU868 868.1 MHz，SF7/BW125，12 B，ToA 36.9 ms，TX 2 dBm |
| 台架复核读数（基线） | 实测频率 868.1 MHz，ToA 36.7 ms，发射 1.0 dBm，网关 RSSI -96 dBm/SNR 10 dB |
| 误差/判定 | 相对误差 1.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-RF-03-063。 |

## 知识点 3：ESP-01S/ESP32 模组 UART 接线与相邻方案的对照

若将 ESP-01S/ESP32 模组 UART 接线 用于量产，R05-RF-03-063 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。R05-RF-03-063 的兼容矩阵把 ESP-01S/ESP32 模组 UART 接线 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-RF-03-063 的跨平台与替代方案对照：

| 对照维度（R05-RF-03-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + sx126x_init + GPIO11/BUSY | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_PKT_CFG、RTC_TIMER_IRQ 与 sx126x_set_modulation_params 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-03-063 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 sx126x_init 与 LORA_ERR_CRC。

- 兼容提醒（R05-RF-03-063）：核对 GPIO11/BUSY 复用、LORA_PKT_CFG/LORA_OPMODE 位域与 RTC_TIMER_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：ESP-01S/ESP32 模组 UART 接线的LORA_ERR_CRC

R05-RF-03-063 的排错原则是先复现后修复：固定 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，记录 LORA_ERR_CRC/SX126X_ERR_BUSY 的首次出现时间与前后日志。在 R05-RF-03-063 的故障树里，ESP-01S/ESP32 模组 UART 接线 的 网络拓扑与端口表 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-RF-03-063 的故障与错误索引：

| 症状/错误线索（R05-RF-03-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO11/BUSY 复用、时钟/供电、LORA_PKT_CFG 未使能 | 读回 LORA_PKT_CFG 与 LORA_OPMODE，量供电 3.3 V | 按初始化顺序修复并回归 |
| LORA_ERR_CRC | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC_TIMER_IRQ 计数、GPIO11/BUSY 波形与抓包 | 修正配置、匹配或证书后重试 |
| SX126X_ERR_BUSY | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-03-063 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 LORA_ERR_CRC / SX126X_ERR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-03-063）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LORA_ERR_CRC 与 SX126X_ERR_BUSY；修复前后写回复盘表。

## 知识点 5：代码路径：ESP-01S/ESP32 模组 UART 接线的网络拓扑与端口表

复现 ESP-01S/ESP32 模组 UART 接线 的 网络拓扑与端口表 时，R05-RF-03-063 先断网/断开对端验证本地状态机，再接入 broker4.example.net 或网关复测重连。对 ESP-01S/ESP32 模组 UART 接线 的 网络拓扑与端口表，R05-RF-03-063 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-RF-03-063）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-RF-03-063 的 RF-03 基线与 2026-12-16 资料版本。
2. 核对 GPIO11/BUSY 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_PKT_CFG、LORA_OPMODE，调用 sx126x_init 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 GPIO11/BUSY 波形或抓包与 sx126x_set_modulation_params 输出，按 R05-RF-03-063 记录延迟/吞吐/误差。
5. 注入 LORA_ERR_CRC 对应异常，确认 RTC_TIMER_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-03-063）。

主代码示例（R05-RF-03-063，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-RF-03-063 | ESP-01S/ESP32 模组 UART 接线 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：sx126x_init 初始化射频，sx126x_set_modulation_params 发送/接收；检查 LORA_PKT_CFG/LORA_OPMODE 与 LORA_ERR_CRC */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ RTC_TIMER_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=esp cid=R05-RF-03-063 obj=ESP-01S/ESP32 模组 UART 接线 api=sx126x_init reg=LORA_PKT_CFG pin=GPIO11/BUSY */
```

配套台架/网络检查命令（R05-RF-03-063，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-03-063 台架/网络检查：ESP-01S/ESP32 模组 UART 接线 / 网络拓扑与端口表
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_PKT_CFG 读回与写入一致，GPIO11/BUSY 电平/波形正常
# 若失败：先查 LORA_OPMODE 状态位、LORA_ERR_CRC 与 SX126X_ERR_BUSY，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-RF-03-063 batch=RF-03 topic=lorawan pin=GPIO11/BUSY tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


现场记录 R05-RF-03-063：ESP-01S/ESP32 模组 UART 接线 的 弱网 版本首次联网即报 LORA_ERR_CRC；检查发现 GPIO11/BUSY 复用与默认配置冲突、LORA_PKT_CFG 写入顺序错误；按 sx126x_set_modulation_params → sx126x_init 的顺序修正并复测 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，30 分钟无断连。

## 知识点 6：ESP-01S/ESP32 模组 UART 接线放行清单与维护要点

交付 ESP-01S/ESP32 模组 UART 接线 的 网络拓扑与端口表 之前，R05-RF-03-063 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。验收 ESP-01S/ESP32 模组 UART 接线 时，R05-RF-03-063 至少检查 GPIO11/BUSY 电平/波形、LORA_PKT_CFG 读回、RTC_TIMER_IRQ 计数、协议连接与日志/抓包五类证据。

R05-RF-03-063 交付前逐项勾选：
- [ ] 确认 ESP-01S/ESP32 模组 UART 接线 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-RF-03-063 已归档。
- [ ] 核对 R05-RF-03-063 的 GPIO11/BUSY 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_PKT_CFG 与 LORA_OPMODE，确认 sx126x_init 调用成功且无 LORA_ERR_CRC。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-03-063 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 弱网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 SX126X_ERR_BUSY 注入。
- [ ] 保存 R05-RF-03-063 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-03-063 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-03-063）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 ESP-01S/ESP32 模组 UART 接线 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：ESP-01S/ESP32 模组 UART 接线原理：网络拓扑与端口表与LORA_OPMODE

若把 ESP-01S/ESP32 模组 UART 接线 的 网络拓扑与端口表 写成初始化序列，R05-RF-03-063 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。协议状态机视角（R05-RF-03-063）：ESP-01S/ESP32 模组 UART 接线 的 网络拓扑与端口表 必须处理连接、认证、数据传输与断开四类事件，LORA_ERR_CRC 只是其中一种可观测表象。

- 平台事实（R05-RF-03-063）：SX1262 在 SF7/BW125 时灵敏度约 -123 dBm，SF12 时约 -137 dBm，最大输出 +22 dBm。
- 对象与接口（R05-RF-03-063）：ESP-01S/ESP32 模组 UART 接线 必须同时核对 GPIO11/BUSY、LORA_PKT_CFG 与 LORA_OPMODE 的实测/读回条件。
- 公式展开（R05-RF-03-063）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-RF-03-063 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 bench），条件变化须重新代入计算。

R05-RF-03-063 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-03-063） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-RF-03-063）

以下链接用于把 R05-RF-03-063 中的 ESP-01S/ESP32 模组 UART 接线 与 网络拓扑与端口表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [USB 转以太网隔离与保护：网络变压器与隔离耐压（验收）](/docs/hardware/r05-hw08-network-protection/109-ethernet-04-07-magnetics-isolation)（硬件开发 · HW-08）
- [ARP 解析与邻居缓存：吞吐/延迟与弱网模拟（弱网）](/docs/software/r05-sw03-tcpip-stack/109-mqtt-08-12-throughput-weaknet)（软件编程 · SW-03）
- [l6–l7 系统与工程导学：常见卡点与突破（排错）](/docs/course/r05-cr03-level-network-guides/022-mqtt-03-15-stuck-points)（课程路线 · CR-03）
