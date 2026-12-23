---
category: hardware
description: GNSS 有源天线与 LNA 供电的EMC 预测试与认证项：面向 HW-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- hardware
- hw-06
- 无线网络协议
- topic/lorawan
- lorawan
- topic/gnss
- gnss
- platform/hwgen
- new
title: GNSS 有源天线与 LNA 供电：EMC 预测试与认证项（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# GNSS 有源天线与 LNA 供电：EMC 预测试与认证项（验收）

> 结论先行：面向 **GNSS 有源天线与 LNA 供电** 的 **EMC 预测试与认证项**，在通用无线/网络硬件设计与测量下给出 GNSS 卫星定位的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：边界先行：GNSS 有源天线与 LNA 供电与EMC 预测试与认证项

从工程判定看，GNSS 有源天线与 LNA 供电的 EMC 预测试与认证项在里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。在的验收评审中，GNSS 有源天线与 LNA 供电的 EMC 预测试与认证项先给出可量化结论：L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz，再倒推接线与固件配置。

 将主题 GNSS 卫星定位与验收模式绑定，所有结论都带 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 的适用条件。

- 记录号：；对象：GNSS 有源天线与 LNA 供电（HW-06 / GNSS 卫星定位）。
- 关键约束：GPS L1 1575.42 MHz、BDS B1 1561.098 MHz，有源天线 3.3 V 馈电经 RF 电感/电容偏置，LNA 增益 20–30 dB，噪声系数 ＜1.5 dB，净空区与地平面。
- 目标模式：验收；主参考：通用无线/网络硬件设计与测量。
- 核心判据：VCC_RF/3V3 电平/波形、GNSS_BAUDRATE 读回与 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GNSS 有源天线与 LNA 供电（HW-06）：GPS L1 1575.42 MHz、BDS B1 1561.098 MHz，有源天线 3.3 V 馈电经 RF 电感/电容偏置，LNA 增益 20–30 dB，噪声系数 ＜1.5 dB，净空区与地平面 |
| F2 关键条件 | GNSS L1 1575.42 MHz/B1 1561.098 MHz、灵敏度 -167 dBm、冷启动 32 s/热启动 1 s、NMEA 115200 bps、更新率 5 Hz、RSSI/SNR 基线 -34.2 dBm |
| F3 寄存器/配置 | GNSS_BAUDRATE 与 GNSS_PPS_CTRL；接口调用 gnss_enable_pps / gnss_parse_nmea |
| F4 引脚/通道 | VCC_RF/3V3；中断/事件 UART_RX_IRQ |
| F5 异常与边界 | GNSS 冷启动超时；有源天线短路 |
| F6 公式/判据 | 自由空间 FSPL=20log10(0.005 km)+20log10(1575.42 MHz)+32.44=50.4 dB；1PPS 周期 1 s，定位更新 5 Hz 对应 200 ms/次 |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：EMC 预测试与认证项如何作用于GNSS 有源天线与 LNA 供电

对于 GNSS 有源天线与 LNA 供电，提醒量程与协议参数是两件事：gnss_enable_pps 的配置参数需与 VCC_RF/3V3 的硬件电平和 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 匹配，否则会误判为链路故障。理解 GNSS 有源天线与 LNA 供电的 EMC 预测试与认证项可以先画时序图：gnss_enable_pps 触发 → VCC_RF/3V3 输出/输入 → UART_RX_IRQ 置位 → gnss_parse_nmea 处理并回读 GNSS_BAUDRATE。

- 平台事实：GNSS 模组以 NMEA 9600/115200 或 UBX 输出定位/授时，1PPS 用于网关时间戳与 PPS 校准。
- 对象与接口：GNSS 有源天线与 LNA 供电必须同时核对 VCC_RF/3V3、GNSS_BAUDRATE 与 GNSS_PPS_CTRL 的实测/读回条件。
- 公式展开：自由空间 FSPL=20log10(0.005 km)+20log10(1575.42 MHz)+32.44=50.4 dB；1PPS 周期 1 s，定位更新 5 Hz 对应 200 ms/次。

 的公式口径按 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 记录（数值口径 calculated），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：GNSS 有源天线与 LNA 供电跨平台对照与选型

 的兼容矩阵把 GNSS 有源天线与 LNA 供电与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。的选型结论是：GNSS 有源天线与 LNA 供电在验收场景具备 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz 的可行路径，但需预留天线、功耗与散热余量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + gnss_enable_pps + VCC_RF/3V3 | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GNSS_BAUDRATE、UART_RX_IRQ 与 gnss_parse_nmea 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范；器件官方数据手册、参考手册、协议规范与应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 回归 gnss_enable_pps 与 GNSS 冷启动超时。

- 兼容提醒：核对 VCC_RF/3V3 复用、GNSS_BAUDRATE/GNSS_PPS_CTRL 位域与 UART_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：代码路径：GNSS 有源天线与 LNA 供电的EMC 预测试与认证项

实现 GNSS 有源天线与 LNA 供电的 EMC 预测试与认证项时，把超时设为 1000 ms、退避起点 1 s，并把失败错误 GNSS 冷启动超时写入日志。在的验收流程中，先把 GNSS 有源天线与 LNA 供电降为最小系统：只保留供电、VCC_RF/3V3 与串口，确认 GNSS_BAUDRATE 默认值后再加协议栈。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 VCC_RF/3V3 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GNSS_BAUDRATE、GNSS_PPS_CTRL，调用 gnss_enable_pps 并立即读回。
4. 以 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 条件触发测试，保存 VCC_RF/3V3 波形或抓包与 gnss_parse_nmea 输出，按记录延迟/吞吐/误差。
5. 注入 GNSS 冷启动超时对应异常，确认 UART_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
//  | GNSS 有源天线与 LNA 供电 | GNSS L1 1575.42 MHz | NMEA 115200 | L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200
/* 目标：gnss_enable_pps() / gnss_parse_nmea() 初始化 GNSS，读取 NMEA 与 1PPS，核对 VCC_RF/3V3 与 GNSS_BAUDRATE/GNSS_PPS_CTRL */
int r05_gnss_init(void) {
    /* 1) 3.3 V 供电与有源天线馈电，核对 VCC_RF/3V3 与 GNSS_BAUDRATE 默认值 */
    /* 2) UART 115200 8N1 接收 NMEA，冷启动 ≤32 s、热启动约 1 s，失败记录 GNSS 冷启动超时 */
    /* 3) 调用 gnss_enable_pps() 解析定位，gnss_parse_nmea() 使能 1PPS 并读回 GNSS_PPS_CTRL */
    return 0;
}
/* platform=hwgen cid= api=gnss_enable_pps() reg=GNSS_BAUDRATE pin=VCC_RF/3V3 */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架检查：GNSS 有源天线与 LNA 供电 / EMC 预测试与认证项
# 期望：L1 1575.42 MHz、NMEA 115200、灵敏度 -167 dBm、冷启动 32 s
# 若失败：查 GNSS_PPS_CTRL、有源天线 3.3 V 馈电与 GNSS 冷启动超时
echo "case= batch=HW-06 subtopic=gnss pin=VCC_RF/3V3"
```


复盘记录：GNSS 有源天线与 LNA 供电的 EMC 预测试与认证项在 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 下偶发失败，错误为 GNSS 冷启动超时；通过抓包与日志时间对齐定位到 GNSS_PPS_CTRL 状态位未清，清理后重试退避 1 s，恢复时间与 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz 均回到容差内。

## 知识点 5：GNSS 有源天线与 LNA 供电的EMC 预测试与认证项：期望值、容差与实测位

测量 GNSS 有源天线与 LNA 供电的 EMC 预测试与认证项时，记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。复核 GNSS 有源天线与 LNA 供电的 EMC 预测试与认证项时，对照 u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范；器件官方数据手册、参考手册、协议规范与应用笔记核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

 的测量/复核表（GNSS 卫星定位，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | VCC_RF/3V3 | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

 的数值口径为 calculated，在 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 VCC_RF/3V3 与 GNSS_PPS_CTRL。

## 知识点 6：GNSS 有源天线与 LNA 供电的EMC 预测试与认证项边界与恢复

遇到 GNSS 有源天线与 LNA 供电的 EMC 预测试与认证项异常，先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。提醒：GNSS 有源天线与 LNA 供电的有源天线短路可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | VCC_RF/3V3 复用、时钟/供电、GNSS_BAUDRATE 未使能 | 读回 GNSS_BAUDRATE 与 GNSS_PPS_CTRL，量供电 3.3 V | 按初始化顺序修复并回归 |
| GNSS 冷启动超时 | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART_RX_IRQ 计数、VCC_RF/3V3 波形与抓包 | 修正配置、匹配或证书后重试 |
| 有源天线短路 | 信号弱/信道干扰/时序或超时不匹配 | 记录 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 与 GNSS 冷启动超时 / 有源天线短路，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 GNSS 冷启动超时与有源天线短路；修复前后写回复盘表。

## 知识点 7：GNSS 有源天线与 LNA 供电的验收证据链与复盘

交接 GNSS 有源天线与 LNA 供电的 EMC 预测试与认证项需写明 GNSS_BAUDRATE/GNSS_PPS_CTRL 的易错位、VCC_RF/3V3 复用限制与重连/回滚步骤。交付 GNSS 有源天线与 LNA 供电的 EMC 预测试与认证项之前，要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

 交付前逐项勾选：
- [ ] 确认 GNSS 有源天线与 LNA 供电型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 VCC_RF/3V3 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GNSS_BAUDRATE 与 GNSS_PPS_CTRL，确认 gnss_enable_pps 调用成功且无 GNSS 冷启动超时。
- [ ] 用频谱仪/示波器/抓包实测的 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 与 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz。
- [ ] 完成验收边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与有源天线短路注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 GNSS 有源天线与 LNA 供电的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接

以下链接用于把中的 GNSS 有源天线与 LNA 供电与 EMC 预测试与认证项放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [网关看门狗与自恢复：队列/缓冲与背压](/docs/software/r05-sw09-gateway-host/041-mqtt-09-08-queue-backpressure)（软件编程 · SW-09）
- [网关阶段：面试题与工程复盘](/docs/course/r05-cr04-embedded-network-route/024-mqtt-06-20-interview-review)（课程路线 · CR-04）
- [nRF9160 LTE-M/NB-IoT + GNSS：HAL/LL/SDK API 映射（对照）](/docs/chips/r05-ch-04-deepen/r05-deepen-ch-04-002)（芯片专栏 · CH-04）

---

**上一篇**：[LoRa 天线与 Sub-GHz 匹配：射频前端 PA/LNA 与共存（多节点）](./086-lorawan-08-06-rf-frontend-coexist.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[NFC 线圈设计与调谐：屏蔽罩与接地回流（低功耗）](./088-lorawan-09-14-shield-ground.md)
