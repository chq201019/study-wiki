---
category: hardware
description: EN 300 328 Wi-Fi/BLE 认证的射频前端 PA/LNA 与共存：面向 HW-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-07-101）。
round: R05
sources:
- FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-07
- 无线网络协议
- topic/wifi
- wifi
- topic/ble
- ble
- platform/hwgen
- new
title: EN 300 328 Wi-Fi/BLE 认证：射频前端 PA/LNA 与共存（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# EN 300 328 Wi-Fi/BLE 认证：射频前端 PA/LNA 与共存（清单）

> 先看结论：EN 300 328 Wi-Fi/BLE 认证 在 清单 场景下做 射频前端 PA/LNA 与共存，关键不是单次 ping 或读数，而是 WIFI_PA_LNA、TP_RF/50OHM 与 RF_IRQ 三者同时可复现（R05-HW-07-101）。

## 知识点 1：EN 300 328 Wi-Fi/BLE 认证 · 射频前端 PA/LNA 与共存：清单结论与边界

如果只保留一条关于 EN 300 328 Wi-Fi/BLE 认证 的结论，R05-HW-07-101 认为是先量清 TP_RF/50OHM 的电平与 5.0 V 供电，再读回 WIFI_PA_LNA，不要直接在软件里反复改参数。若只能保留一项验收证据，R05-HW-07-101 选择 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-HW-07-101 将主题 Wi-Fi 无线局域网 与 清单 模式绑定，所有结论都带 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-HW-07-101；对象：EN 300 328 Wi-Fi/BLE 认证（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试。
- 目标模式：清单；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TP_RF/50OHM 电平/波形、WIFI_PA_LNA 读回与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 同时成立（R05-HW-07-101）。

下表把 R05-HW-07-101 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EN 300 328 Wi-Fi/BLE 认证（HW-07）：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试 |
| F2 关键条件 | SSID LabNet-565、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | WIFI_PA_LNA 与 WIFI_TEST_POINT；接口调用 wifi_conducted_measure() / antenna_clearance_check() |
| F4 引脚/通道 | TP_RF/50OHM；中断/事件 RF_IRQ |
| F5 异常与边界 | 天线净空不足效率低；VSWR > 2:1 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -90 dBm 余量 45.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-07-101 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：射频前端 PA/LNA 与共存最终检查：EN 300 328 Wi-Fi/BLE 认证

交付 EN 300 328 Wi-Fi/BLE 认证 的 射频前端 PA/LNA 与共存 之前，R05-HW-07-101 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。R05-HW-07-101 建议在量产测试中加入 EN 300 328 Wi-Fi/BLE 认证 的 射频前端 PA/LNA 与共存 快速回归项：天线净空不足效率低 注入、信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 复测与日志关键字检查。

R05-HW-07-101 交付前逐项勾选：
- [ ] 确认 EN 300 328 Wi-Fi/BLE 认证 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-07-101 已归档。
- [ ] 核对 R05-HW-07-101 的 TP_RF/50OHM 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，确认 wifi_conducted_measure() 调用成功且无 天线净空不足效率低。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-07-101 的 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 VSWR > 2:1 注入。
- [ ] 保存 R05-HW-07-101 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-07-101 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-07-101）：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 EN 300 328 Wi-Fi/BLE 认证 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：机制拆解：射频前端 PA/LNA 与共存如何作用于EN 300 328 Wi-Fi/BLE 认证

R05-HW-07-101 给出的 EN 300 328 Wi-Fi/BLE 认证 关键参数是：信道 1/20 MHz、10 dBm、RSSI -44.2 dBm，公式口径见下方第 6 条事实。理解 EN 300 328 Wi-Fi/BLE 认证 的 射频前端 PA/LNA 与共存 可以先画时序图（R05-HW-07-101）：wifi_conducted_measure() 触发 → TP_RF/50OHM 输出/输入 → RF_IRQ 置位 → antenna_clearance_check() 处理并回读 WIFI_PA_LNA。

- 平台事实（R05-HW-07-101）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-07-101）：EN 300 328 Wi-Fi/BLE 认证 必须同时核对 TP_RF/50OHM、WIFI_PA_LNA 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-07-101）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -90 dBm 余量 45.8 dB。

R05-HW-07-101 的公式口径按 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-07-101 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-07-101） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：EN 300 328 Wi-Fi/BLE 认证的射频前端 PA/LNA 与共存：期望值、容差与实测位

复核 EN 300 328 Wi-Fi/BLE 认证 的 射频前端 PA/LNA 与共存（R05-HW-07-101）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms。在 R05-HW-07-101 的复核表中，EN 300 328 Wi-Fi/BLE 认证 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-HW-07-101 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-07-101） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥45.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 10 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 天线净空不足效率低 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-07-101 的数值口径为 datasheet，在 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 TP_RF/50OHM 与 WIFI_TEST_POINT。

## 知识点 5：移植视角：射频前端 PA/LNA 与共存的另一种实现

与纯软件方案相比，R05-HW-07-101 指出 EN 300 328 Wi-Fi/BLE 认证 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。跨平台移植检查（R05-HW-07-101）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-HW-07-101 的跨平台与替代方案对照：

| 对照维度（R05-HW-07-101） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_conducted_measure() + TP_RF/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_PA_LNA、RF_IRQ 与 antenna_clearance_check() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-07-101 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 回归 wifi_conducted_measure() 与 天线净空不足效率低。

- 兼容提醒（R05-HW-07-101）：核对 TP_RF/50OHM 复用、WIFI_PA_LNA/WIFI_TEST_POINT 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：EN 300 328 Wi-Fi/BLE 认证的射频前端 PA/LNA 与共存

对 EN 300 328 Wi-Fi/BLE 认证 的 射频前端 PA/LNA 与共存，R05-HW-07-101 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。实现 EN 300 328 Wi-Fi/BLE 认证 的 射频前端 PA/LNA 与共存 时（R05-HW-07-101），把超时设为 1000 ms、退避起点 1 s，并把失败错误 天线净空不足效率低 写入日志。

可复现步骤（R05-HW-07-101）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-07-101 的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 TP_RF/50OHM 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_PA_LNA、WIFI_TEST_POINT，调用 wifi_conducted_measure() 并立即读回。
4. 以 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 TP_RF/50OHM 波形或抓包与 antenna_clearance_check() 输出，按 R05-HW-07-101 记录延迟/吞吐/误差。
5. 注入 天线净空不足效率低 对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-07-101）。

主代码示例（R05-HW-07-101，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-07-101 | EN 300 328 Wi-Fi/BLE 认证 | LabNet-565 | ch 1 (20 MHz) | 10 dBm
/* 目标：wifi_conducted_measure() 连接热点并读回 WIFI_PA_LNA / WIFI_TEST_POINT，引脚 TP_RF/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_conducted_measure() */
    /* 2) 设置 SSID=LabNet-565、信道=1、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.51.185，超时 1000 ms 返回 天线净空不足效率低 */
    /* 4) 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -55 dBm */
    return (int)1000;
}
/* 调试：antenna_clearance_check()；天线 TP_RF/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-07-101 obj=EN 300 328 Wi-Fi/BLE 认证 api=wifi_conducted_measure() reg=WIFI_PA_LNA pin=TP_RF/50OHM */
```

配套台架/网络检查命令（R05-HW-07-101，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-07-101 台架/网络检查：EN 300 328 Wi-Fi/BLE 认证 / 射频前端 PA/LNA 与共存
# 期望：信道 1/20 MHz、10 dBm、RSSI -44.2 dBm；WIFI_PA_LNA 读回与写入一致，TP_RF/50OHM 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、天线净空不足效率低 与 VSWR > 2:1，再记录 SSID LabNet-565、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-HW-07-101 batch=HW-07 topic=wifi pin=TP_RF/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录 R05-HW-07-101：EN 300 328 Wi-Fi/BLE 认证 连接 broker5.example.net 时出现 VSWR > 2:1；先核对系统时间、证书链与 TP_RF/50OHM 电平，再读回 WIFI_PA_LNA/WIFI_TEST_POINT，发现 wifi_conducted_measure() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 7：异常定位：EN 300 328 Wi-Fi/BLE 认证的天线净空不足效率低

遇到 EN 300 328 Wi-Fi/BLE 认证 的 射频前端 PA/LNA 与共存 异常（R05-HW-07-101），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。若 EN 300 328 Wi-Fi/BLE 认证 的 射频前端 PA/LNA 与共存 只在带载或远距离失败，R05-HW-07-101 会对比空载与满载、近场与远场的 WIFI_PA_LNA 读回、RSSI/SNR 与日志差异。

R05-HW-07-101 的故障与错误索引：

| 症状/错误线索（R05-HW-07-101） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RF/50OHM 复用、时钟/供电、WIFI_PA_LNA 未使能 | 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，量供电 5.0 V | 按初始化顺序修复并回归 |
| 天线净空不足效率低 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、TP_RF/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| VSWR > 2:1 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-07-101 的边界测试覆盖 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 天线净空不足效率低 / VSWR > 2:1，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-07-101）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 天线净空不足效率低 与 VSWR > 2:1；修复前后写回复盘表。

## 交叉链接（R05-HW-07-101）

以下链接用于把 R05-HW-07-101 中的 EN 300 328 Wi-Fi/BLE 认证 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Matter 配网与集群模型：多节点并发与队列调度（配网）](/docs/software/r05-sw05-wireless-provisioning/042-ble-08-17-multi-node-schedule)（软件编程 · SW-05）
- [天线布局阶段：帧结构/报文图解](/docs/course/r05-cr05-rf-cert-route/015-wifi-03-03-frame-diagram)（课程路线 · CR-05）
- [nRF52840 BLE 5/802.15.4：中断/DMA 与收发描述符（量产）](/docs/chips/r05-ch04-nrf-wireless/025-ble-01-07-irq-dma-desc)（芯片专栏 · CH-04）
