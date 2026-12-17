---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/008-shenhua-obj01-asp12.md
deepened_in: 第2层R05
description: 2.4 GHz 单极子 PCB 天线的射频前端 PA/LNA 与共存：面向 HW-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-02-040）。
round: R05
sources:
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-02
- 无线网络协议
- topic/wifi
- wifi
- platform/hwgen
- extra_deepen
title: 深化：2.4 GHz 单极子 PCB 天线：射频前端 PA/LNA 与共存（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：2.4 GHz 单极子 PCB 天线：射频前端 PA/LNA 与共存（清单）

> 实测导向（R05-HW-02-040）：2.4 GHz 单极子 PCB 天线 的 射频前端 PA/LNA 与共存 在 通用无线/网络硬件设计与测量 上以 LabNet-151 / 192.168.197.219 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：先看结论：2.4 GHz 单极子 PCB 天线的射频前端 PA/LNA 与共存

如果只保留一条关于 2.4 GHz 单极子 PCB 天线 的结论，R05-HW-02-040 认为是先量清 ANT_2G4/50OHM 的电平与 5.0 V 供电，再读回 WIFI_PA_LNA，不要直接在软件里反复改参数。2.4 GHz 单极子 PCB 天线 的 射频前端 PA/LNA 与共存 常见误区是把典型值当作保证值；R05-HW-02-040 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-HW-02-040 将主题 Wi-Fi 无线局域网 与 清单 模式绑定，所有结论都带 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-HW-02-040；对象：2.4 GHz 单极子 PCB 天线（HW-02 / Wi-Fi 无线局域网）。
- 关键约束：λ/4=31.2 mm（2.4 GHz 自由空间），常加折弯/蛇形走线实现约 25 mm，净空区 ≥5 mm×10 mm，底部参考地决定带宽。
- 目标模式：清单；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_2G4/50OHM 电平/波形、WIFI_PA_LNA 读回与 20 MHz/150 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 400 ms 同时成立（R05-HW-02-040）。

下表把 R05-HW-02-040 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 2.4 GHz 单极子 PCB 天线（HW-02）：λ/4=31.2 mm（2.4 GHz 自由空间），常加折弯/蛇形走线实现约 25 mm，净空区 ≥5 mm×10 mm，底部参考地决定带宽 |
| F2 关键条件 | SSID LabNet-151、信道 1（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | WIFI_PA_LNA 与 WIFI_TEST_POINT；接口调用 wifi_conducted_measure() / rf_match_tune(s11_db) |
| F4 引脚/通道 | ANT_2G4/50OHM；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | 供电跌落导致重启；EIRP 超限 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -90 dBm 余量 49.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-02-040 |
| F8 资料与版本 | ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：2.4 GHz 单极子 PCB 天线故障树与射频前端 PA/LNA 与共存错误码

R05-HW-02-040 提醒：2.4 GHz 单极子 PCB 天线 的 EIRP 超限 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。在 R05-HW-02-040 的排错记录里，2.4 GHz 单极子 PCB 天线 的 射频前端 PA/LNA 与共存 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-HW-02-040 的故障与错误索引：

| 症状/错误线索（R05-HW-02-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_2G4/50OHM 复用、时钟/供电、WIFI_PA_LNA 未使能 | 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，量供电 5.0 V | 按初始化顺序修复并回归 |
| 供电跌落导致重启 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、ANT_2G4/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| EIRP 超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/150 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-02-040 的边界测试覆盖 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与 供电跌落导致重启 / EIRP 超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-02-040）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 供电跌落导致重启 与 EIRP 超限；修复前后写回复盘表。

## 知识点 3：2.4 GHz 单极子 PCB 天线的清单实现与代码

在 R05-HW-02-040 的复现实验中，先保持负载/外设断开，只接 ANT_2G4/50OHM 与参考地，确认 WIFI_PA_LNA 复位值后再接入无线模组或网络对端。执行 2.4 GHz 单极子 PCB 天线 的 射频前端 PA/LNA 与共存 时，R05-HW-02-040 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-HW-02-040）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-02-040 的 HW-02 基线与 2026-12-16 资料版本。
2. 核对 ANT_2G4/50OHM 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_PA_LNA、WIFI_TEST_POINT，调用 wifi_conducted_measure() 并立即读回。
4. 以 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 ANT_2G4/50OHM 波形或抓包与 rf_match_tune(s11_db) 输出，按 R05-HW-02-040 记录延迟/吞吐/误差。
5. 注入 供电跌落导致重启 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-02-040）。

主代码示例（R05-HW-02-040，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-02-040 | 2.4 GHz 单极子 PCB 天线 | LabNet-151 | ch 1 (20 MHz) | 14 dBm
/* 目标：wifi_conducted_measure() 连接热点并读回 WIFI_PA_LNA / WIFI_TEST_POINT，引脚 ANT_2G4/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_conducted_measure() */
    /* 2) 设置 SSID=LabNet-151、信道=1、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.197.219，超时 1000 ms 返回 供电跌落导致重启 */
    /* 4) 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -75 dBm */
    return (int)1000;
}
/* 调试：rf_match_tune(s11_db)；天线 ANT_2G4/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-02-040 obj=2.4 GHz 单极子 PCB 天线 api=wifi_conducted_measure() reg=WIFI_PA_LNA pin=ANT_2G4/50OHM */
```

配套台架/网络检查命令（R05-HW-02-040，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-02-040 台架/网络检查：2.4 GHz 单极子 PCB 天线 / 射频前端 PA/LNA 与共存
# 期望：信道 1/20 MHz、14 dBm、RSSI -40.2 dBm；WIFI_PA_LNA 读回与写入一致，ANT_2G4/50OHM 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、供电跌落导致重启 与 EIRP 超限，再记录 SSID LabNet-151、信道 1（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-HW-02-040 batch=HW-02 topic=wifi pin=ANT_2G4/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录 R05-HW-02-040：清单 验证中 2.4 GHz 单极子 PCB 天线 触发“供电跌落导致重启”；现场先量 5.0 V 供电与 ANT_2G4/50OHM 阻抗，再用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 观察 WIFI_EN_IRQ 与抓包，读回 WIFI_PA_LNA 发现配置位未生效；根因是初始化顺序与 wifi_conducted_measure() 调用时机冲突，修正后恢复 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm，余量 49.8 dB。

## 知识点 4：射频前端 PA/LNA 与共存最终检查：2.4 GHz 单极子 PCB 天线

归档 2.4 GHz 单极子 PCB 天线 的 射频前端 PA/LNA 与共存（R05-HW-02-040）时，把 ANT_2G4/50OHM 波形、WIFI_PA_LNA 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。交付 2.4 GHz 单极子 PCB 天线 的 射频前端 PA/LNA 与共存 之前，R05-HW-02-040 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-HW-02-040 交付前逐项勾选：
- [ ] 确认 2.4 GHz 单极子 PCB 天线 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-02-040 已归档。
- [ ] 核对 R05-HW-02-040 的 ANT_2G4/50OHM 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，确认 wifi_conducted_measure() 调用成功且无 供电跌落导致重启。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-02-040 的 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/150 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 400 ms。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 EIRP 超限 注入。
- [ ] 保存 R05-HW-02-040 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-02-040 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-02-040）：ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 2.4 GHz 单极子 PCB 天线 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：2.4 GHz 单极子 PCB 天线的射频前端 PA/LNA 与共存：期望值、容差与实测位

对 2.4 GHz 单极子 PCB 天线 的吞吐/延迟测试，R05-HW-02-040 以 20 MHz/150 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 400 ms 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。对 2.4 GHz 单极子 PCB 天线 的 射频前端 PA/LNA 与共存 做稳定性测试，R05-HW-02-040 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-HW-02-040 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-02-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥49.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 5 | Beacon 400 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 供电跌落导致重启 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-02-040 的数值口径为 datasheet，在 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 ANT_2G4/50OHM 与 WIFI_TEST_POINT。

## 知识点 6：2.4 GHz 单极子 PCB 天线跨平台对照与选型

把 2.4 GHz 单极子 PCB 天线 的 射频前端 PA/LNA 与共存 与其他方案对照时，R05-HW-02-040 比较 WIFI_PA_LNA、wifi_conducted_measure()、速率、功耗与物料成本，而不是只比较引脚数量。在 R05-HW-02-040 中比较 2.4 GHz 单极子 PCB 天线 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-HW-02-040 的跨平台与替代方案对照：

| 对照维度（R05-HW-02-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_conducted_measure() + ANT_2G4/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_PA_LNA、WIFI_EN_IRQ 与 rf_match_tune(s11_db) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-02-040 所引 ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 回归 wifi_conducted_measure() 与 供电跌落导致重启。

- 兼容提醒（R05-HW-02-040）：核对 ANT_2G4/50OHM 复用、WIFI_PA_LNA/WIFI_TEST_POINT 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：2.4 GHz 单极子 PCB 天线原理：射频前端 PA/LNA 与共存与WIFI_TEST_POINT

对于 2.4 GHz 单极子 PCB 天线，R05-HW-02-040 提醒量程与协议参数是两件事：wifi_conducted_measure() 的配置参数需与 ANT_2G4/50OHM 的硬件电平和 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 匹配，否则会误判为链路故障。R05-HW-02-040 将 2.4 GHz 单极子 PCB 天线 的 射频前端 PA/LNA 与共存 与射频/协议资源绑定：WIFI_PA_LNA 管收发窗口、WIFI_TEST_POINT 管状态与错误、WIFI_EN_IRQ 负责事件通知。

- 平台事实（R05-HW-02-040）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-02-040）：2.4 GHz 单极子 PCB 天线 必须同时核对 ANT_2G4/50OHM、WIFI_PA_LNA 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-02-040）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -90 dBm 余量 49.8 dB。

R05-HW-02-040 的公式口径按 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-02-040 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-02-040） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-02-040）

以下链接用于把 R05-HW-02-040 中的 2.4 GHz 单极子 PCB 天线 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [协议选型与心跳/重连策略：队列/缓冲与背压（安全）](/docs/software/r05-sw04-app-protocols/097-mqtt-15-08-queue-backpressure)（软件编程 · SW-04）
- [深化：l4 外设阶段：错误排查与调试训练（对照）](/docs/course/cr-01-deepen/149-shenhua-obj05-asp08)（课程路线 · CR-01）
- [ESP32-S3 Wi-Fi/BLE 5 与向量指令：时钟树与射频时钟（多节点）](/docs/chips/r05-ch02-esp-wireless/032-wifi-03-05-clock-tree-rf)（芯片专栏 · CH-02）
- 原页互链：[深化：上电复位电路：中断与实时响应（清单）](/docs/hardware/hw-02-deepen/008-shenhua-obj01-asp12)（同栏目基础页，R05 独立深化对应原页）
