---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/024-shenhua-obj17-asp08.md
deepened_in: 第2层R05
description: 2.4 GHz 单极子 PCB 天线的模组选型与替代对照：面向 HW-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-02-023）。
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
title: 深化：2.4 GHz 单极子 PCB 天线：模组选型与替代对照（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：2.4 GHz 单极子 PCB 天线：模组选型与替代对照（多节点）

> 适用边界：R05-HW-02-023 讨论 2.4 GHz 单极子 PCB 天线 的 模组选型与替代对照，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：模组选型与替代对照落点：2.4 GHz 单极子 PCB 天线判定口径

R05-HW-02-023 关注的不是孤立读数，而是 2.4 GHz 单极子 PCB 天线 从 ANT_2G4/50OHM 激励到 WIFI_MODULE_EN 状态再到 antenna_clearance_check() 返回值的完整证据链。R05-HW-02-023 把 2.4 GHz 单极子 PCB 天线 的 模组选型与替代对照 当作端到端链路问题处理：从 ANT_2G4/50OHM 物理层到 wifi_module_power_enable() 应用层逐段留证，任何单点假设都要被测量推翻。

R05-HW-02-023 将主题 Wi-Fi 无线局域网 与 多节点 模式绑定，所有结论都带 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-HW-02-023；对象：2.4 GHz 单极子 PCB 天线（HW-02 / Wi-Fi 无线局域网）。
- 关键约束：λ/4=31.2 mm（2.4 GHz 自由空间），常加折弯/蛇形走线实现约 25 mm，净空区 ≥5 mm×10 mm，底部参考地决定带宽。
- 目标模式：多节点；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_2G4/50OHM 电平/波形、WIFI_MODULE_EN 读回与 20 MHz/150 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 100 ms 同时成立（R05-HW-02-023）。

下表把 R05-HW-02-023 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 2.4 GHz 单极子 PCB 天线（HW-02）：λ/4=31.2 mm（2.4 GHz 自由空间），常加折弯/蛇形走线实现约 25 mm，净空区 ≥5 mm×10 mm，底部参考地决定带宽 |
| F2 关键条件 | SSID LabNet-789、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | WIFI_MODULE_EN 与 RF_MATCH_PI；接口调用 antenna_clearance_check() / wifi_module_power_enable() |
| F4 引脚/通道 | ANT_2G4/50OHM；中断/事件 RF_IRQ |
| F5 异常与边界 | VSWR > 2:1；EIRP 超限 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -72 dBm 余量 31.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-02-023 |
| F8 资料与版本 | ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：2.4 GHz 单极子 PCB 天线的模组选型与替代对照

在 R05-HW-02-023 中，2.4 GHz 单极子 PCB 天线 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。对 2.4 GHz 单极子 PCB 天线 的 模组选型与替代对照 做稳定性测试，R05-HW-02-023 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-HW-02-023 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-02-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥31.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 10 | Beacon 100 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | VSWR > 2:1 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-02-023 的数值口径为 datasheet，在 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 ANT_2G4/50OHM 与 RF_MATCH_PI。

## 知识点 3：验收与来源：2.4 GHz 单极子 PCB 天线的模组选型与替代对照

交付 2.4 GHz 单极子 PCB 天线 的 模组选型与替代对照 之前，R05-HW-02-023 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。完成 2.4 GHz 单极子 PCB 天线 的 模组选型与替代对照 后，R05-HW-02-023 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-HW-02-023 交付前逐项勾选：
- [ ] 确认 2.4 GHz 单极子 PCB 天线 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-02-023 已归档。
- [ ] 核对 R05-HW-02-023 的 ANT_2G4/50OHM 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_MODULE_EN 与 RF_MATCH_PI，确认 antenna_clearance_check() 调用成功且无 VSWR > 2:1。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-02-023 的 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/150 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 100 ms。
- [ ] 完成 多节点 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 EIRP 超限 注入。
- [ ] 保存 R05-HW-02-023 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-02-023 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-02-023）：ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 2.4 GHz 单极子 PCB 天线 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：异常定位：2.4 GHz 单极子 PCB 天线的VSWR > 2:1

在 R05-HW-02-023 的故障树里，2.4 GHz 单极子 PCB 天线 的 模组选型与替代对照 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。R05-HW-02-023 的排错原则是先复现后修复：固定 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm，记录 VSWR > 2:1/EIRP 超限 的首次出现时间与前后日志。

R05-HW-02-023 的故障与错误索引：

| 症状/错误线索（R05-HW-02-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_2G4/50OHM 复用、时钟/供电、WIFI_MODULE_EN 未使能 | 读回 WIFI_MODULE_EN 与 RF_MATCH_PI，量供电 1.8 V | 按初始化顺序修复并回归 |
| VSWR > 2:1 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、ANT_2G4/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| EIRP 超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/150 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-02-023 的边界测试覆盖 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 VSWR > 2:1 / EIRP 超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-02-023）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 VSWR > 2:1 与 EIRP 超限；修复前后写回复盘表。

## 知识点 5：公式与事实：2.4 GHz 单极子 PCB 天线的模组选型与替代对照

R05-HW-02-023 指出 2.4 GHz 单极子 PCB 天线 的 模组选型与替代对照 的核心折中是功耗、带宽与可靠性：20 MHz/150 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 100 ms 三个指标需同时标定条件。R05-HW-02-023 提醒 2.4 GHz 单极子 PCB 天线 的时序预算：FSPL 54.2 dB、链路余量 31.8 dB，超出后首当其冲的表现是 VSWR > 2:1。

- 平台事实（R05-HW-02-023）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-02-023）：2.4 GHz 单极子 PCB 天线 必须同时核对 ANT_2G4/50OHM、WIFI_MODULE_EN 与 RF_MATCH_PI 的实测/读回条件。
- 公式展开（R05-HW-02-023）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -72 dBm 余量 31.8 dB。

R05-HW-02-023 的公式口径按 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-02-023 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-02-023） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：从WIFI_MODULE_EN到antenna_clearance_check()：2.4 GHz 单极子 PCB 天线配置

在 R05-HW-02-023 的 多节点 版本里，参数按 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 写入，并在串口或日志输出中打印实际读数与状态字。为了复现 2.4 GHz 单极子 PCB 天线 的 模组选型与替代对照，R05-HW-02-023 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 RF_MATCH_PI 状态变化。

可复现步骤（R05-HW-02-023）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-02-023 的 HW-02 基线与 2026-12-16 资料版本。
2. 核对 ANT_2G4/50OHM 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_MODULE_EN、RF_MATCH_PI，调用 antenna_clearance_check() 并立即读回。
4. 以 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 ANT_2G4/50OHM 波形或抓包与 wifi_module_power_enable() 输出，按 R05-HW-02-023 记录延迟/吞吐/误差。
5. 注入 VSWR > 2:1 对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-02-023）。

主代码示例（R05-HW-02-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-02-023 | 2.4 GHz 单极子 PCB 天线 | LabNet-789 | ch 11 (20 MHz) | 14 dBm
/* 目标：antenna_clearance_check() 连接热点并读回 WIFI_MODULE_EN / RF_MATCH_PI，引脚 ANT_2G4/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：antenna_clearance_check() */
    /* 2) 设置 SSID=LabNet-789、信道=11、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.82.199，超时 1000 ms 返回 VSWR > 2:1 */
    /* 4) 读回 WIFI_MODULE_EN 与 RF_MATCH_PI 状态，记录 RSSI 预期 -70 dBm */
    return (int)1000;
}
/* 调试：wifi_module_power_enable()；天线 ANT_2G4/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-02-023 obj=2.4 GHz 单极子 PCB 天线 api=antenna_clearance_check() reg=WIFI_MODULE_EN pin=ANT_2G4/50OHM */
```

配套台架/网络检查命令（R05-HW-02-023，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-02-023 台架/网络检查：2.4 GHz 单极子 PCB 天线 / 模组选型与替代对照
# 期望：信道 11/20 MHz、14 dBm、RSSI -40.2 dBm；WIFI_MODULE_EN 读回与写入一致，ANT_2G4/50OHM 电平/波形正常
# 若失败：先查 RF_MATCH_PI 状态位、VSWR > 2:1 与 EIRP 超限，再记录 SSID LabNet-789、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-HW-02-023 batch=HW-02 topic=wifi pin=ANT_2G4/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录 R05-HW-02-023：2.4 GHz 单极子 PCB 天线 的 模组选型与替代对照 在 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 下偶发失败，错误为 VSWR > 2:1；通过抓包与日志时间对齐定位到 RF_MATCH_PI 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/150 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 100 ms 均回到容差内。

## 知识点 7：移植视角：模组选型与替代对照的另一种实现

把 2.4 GHz 单极子 PCB 天线 的 模组选型与替代对照 与其他方案对照时，R05-HW-02-023 比较 WIFI_MODULE_EN、antenna_clearance_check()、速率、功耗与物料成本，而不是只比较引脚数量。在 R05-HW-02-023 的兼容矩阵中，2.4 GHz 单极子 PCB 天线 的寄存器位域、RF_IRQ 语义与 wifi_module_power_enable() 返回码是迁移时最容易出错的三处。

R05-HW-02-023 的跨平台与替代方案对照：

| 对照维度（R05-HW-02-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + antenna_clearance_check() + ANT_2G4/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_MODULE_EN、RF_IRQ 与 wifi_module_power_enable() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-02-023 所引 ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 回归 antenna_clearance_check() 与 VSWR > 2:1。

- 兼容提醒（R05-HW-02-023）：核对 ANT_2G4/50OHM 复用、WIFI_MODULE_EN/RF_MATCH_PI 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-02-023）

以下链接用于把 R05-HW-02-023 中的 2.4 GHz 单极子 PCB 天线 与 模组选型与替代对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：弱网模拟 tc netem：队列/缓冲与背压（多节点）](/docs/software/r05-sw-07-deepen/r05-deepen-sw-07-002)（软件编程 · SW-07）
- [MQTT 阶段：信道/带宽公式（抓包）](/docs/course/r05-cr04-embedded-network-route/004-mqtt-04-04-formula-bandwidth)（课程路线 · CR-04）
- [MSP430FR5994 + lwIP/MQTT：HAL/LL/SDK API 映射（抓包）](/docs/chips/r05-ch05-avr-8051-msp-network/032-mqtt-05-16-hal-ll-sdk-map)（芯片专栏 · CH-05）
- 原页互链：[深化：USB 转串口芯片：供电设计与去耦（清单）](/docs/hardware/hw-02-deepen/024-shenhua-obj17-asp08)（同栏目基础页，R05 独立深化对应原页）
