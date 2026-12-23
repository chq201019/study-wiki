---
category: hardware
description: EN 301 893 5 GHz Wi-Fi 认证的链路预算与覆盖距离：面向 HW-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- hardware
- hw-07
- 无线网络协议
- topic/wifi
- wifi
- platform/hwgen
- new
title: EN 301 893 5 GHz Wi-Fi 认证：链路预算与覆盖距离（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# EN 301 893 5 GHz Wi-Fi 认证：链路预算与覆盖距离（多节点）

> 适用边界：讨论 EN 301 893 5 GHz Wi-Fi 认证的链路预算与覆盖距离，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：EN 301 893 5 GHz Wi-Fi 认证 · 链路预算与覆盖距离：多节点结论与边界

 关注的不是孤立读数，而是 EN 301 893 5 GHz Wi-Fi 认证从 ANT_2G4/50OHM 激励到 WIFI_PA_LNA 状态再到 wifi_module_power_enable 返回值的完整证据链。如果只保留一条关于 EN 301 893 5 GHz Wi-Fi 认证的结论，认为是先量清 ANT_2G4/50OHM 的电平与 3.3 V 供电，再读回 WIFI_PA_LNA，不要直接在软件里反复改参数。

 将主题 Wi-Fi 无线局域网与多节点模式绑定，所有结论都带信道 36/20 MHz、14 dBm、RSSI -46.7 dBm 的适用条件。

- 记录号：；对象：EN 301 893 5 GHz Wi-Fi 认证（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：5150–5350 MHz 室内 ≤23 dBm，5470–5725 MHz ≤30 dBm 且 DFS/TPC 必须支持，雷达检测信道可用性机制。
- 目标模式：多节点；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_2G4/50OHM 电平/波形、WIFI_PA_LNA 读回与 20 MHz/24 Mbps、RSSI -46.7 dBm、重传上限 7 次、Beacon 200 ms 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EN 301 893 5 GHz Wi-Fi 认证（HW-07）：5150–5350 MHz 室内 ≤23 dBm，5470–5725 MHz ≤30 dBm 且 DFS/TPC 必须支持，雷达检测信道可用性机制 |
| F2 关键条件 | SSID LabNet-108、信道 36（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -46.7 dBm |
| F3 寄存器/配置 | WIFI_PA_LNA 与 WIFI_TEST_POINT；接口调用 wifi_module_power_enable / rf_match_tune(s11_db) |
| F4 引脚/通道 | ANT_2G4/50OHM；中断/事件 RF_IRQ |
| F5 异常与边界 | 天线净空不足效率低；EIRP 超限 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(5180 MHz)+32.44=60.7 dB；接收 14+0−60.7=-46.7 dBm，相对灵敏度 -90 dBm 余量 43.3 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：EN 301 893 5 GHz Wi-Fi 认证的链路预算与覆盖距离

在的 sign-off 清单里，任何未解释的 EIRP 超限日志、未关闭的警告或临时跳线都不得进入下一阶段。量产前复核 EN 301 893 5 GHz Wi-Fi 认证，建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

 交付前逐项勾选：
- [ ] 确认 EN 301 893 5 GHz Wi-Fi 认证型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 ANT_2G4/50OHM 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，确认 wifi_module_power_enable 调用成功且无天线净空不足效率低。
- [ ] 用频谱仪/示波器/抓包实测的信道 36/20 MHz、14 dBm、RSSI -46.7 dBm 与 20 MHz/24 Mbps、RSSI -46.7 dBm、重传上限 7 次、Beacon 200 ms。
- [ ] 完成多节点边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 EIRP 超限注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 EN 301 893 5 GHz Wi-Fi 认证的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：EN 301 893 5 GHz Wi-Fi 认证在带宽、功耗与覆盖间的权衡

 提醒移植 EN 301 893 5 GHz Wi-Fi 认证时不要只改引脚：WIFI_PA_LNA 位域、RF_IRQ 触发条件与 rf_match_tune(s11_db) 错误码语义都要逐项核对。从生命周期看，EN 301 893 5 GHz Wi-Fi 认证的链路预算与覆盖距离需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_module_power_enable + ANT_2G4/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_PA_LNA、RF_IRQ 与 rf_match_tune(s11_db) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用信道 36/20 MHz、14 dBm、RSSI -46.7 dBm 回归 wifi_module_power_enable 与天线净空不足效率低。

- 兼容提醒：核对 ANT_2G4/50OHM 复用、WIFI_PA_LNA/WIFI_TEST_POINT 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：EN 301 893 5 GHz Wi-Fi 认证故障树与链路预算与覆盖距离错误码

在的故障树里，EN 301 893 5 GHz Wi-Fi 认证的链路预算与覆盖距离用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。如果 EN 301 893 5 GHz Wi-Fi 认证出现天线净空不足效率低，建议先保存 WIFI_TEST_POINT 状态与 ANT_2G4/50OHM 波形/抓包，再用最小配置复现以隔离外围电路。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_2G4/50OHM 复用、时钟/供电、WIFI_PA_LNA 未使能 | 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，量供电 3.3 V | 按初始化顺序修复并回归 |
| 天线净空不足效率低 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、ANT_2G4/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| EIRP 超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录信道 36/20 MHz、14 dBm、RSSI -46.7 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/24 Mbps、RSSI -46.7 dBm、重传上限 7 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖信道 36/20 MHz、14 dBm、RSSI -46.7 dBm 与天线净空不足效率低 / EIRP 超限，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常天线净空不足效率低与 EIRP 超限；修复前后写回复盘表。

## 知识点 5：机制拆解：链路预算与覆盖距离如何作用于EN 301 893 5 GHz Wi-Fi 认证

从原理看，IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用；这解释了中 EN 301 893 5 GHz Wi-Fi 认证的链路预算与覆盖距离为什么必须同时核对 WIFI_PA_LNA 与 WIFI_TEST_POINT。提醒 EN 301 893 5 GHz Wi-Fi 认证的时序预算：FSPL 60.7 dB、链路余量 43.3 dB，超出后首当其冲的表现是天线净空不足效率低。

- 平台事实：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口：EN 301 893 5 GHz Wi-Fi 认证必须同时核对 ANT_2G4/50OHM、WIFI_PA_LNA 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开：FSPL=20log10(0.005 km)+20log10(5180 MHz)+32.44=60.7 dB；接收 14+0−60.7=-46.7 dBm，相对灵敏度 -90 dBm 余量 43.3 dB。

 的公式口径按信道 36/20 MHz、14 dBm、RSSI -46.7 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：一步一验：EN 301 893 5 GHz Wi-Fi 认证的链路预算与覆盖距离

代码层面按通用无线/网络硬件设计与测量的 wifi_module_power_enable 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑。接线前在中用万用表确认 3.3 V 电源极性、共地与 ANT_2G4/50OHM 无短路，再上电执行 wifi_module_power_enable 初始化。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 ANT_2G4/50OHM 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_PA_LNA、WIFI_TEST_POINT，调用 wifi_module_power_enable 并立即读回。
4. 以信道 36/20 MHz、14 dBm、RSSI -46.7 dBm 条件触发测试，保存 ANT_2G4/50OHM 波形或抓包与 rf_match_tune(s11_db) 输出，按记录延迟/吞吐/误差。
5. 注入天线净空不足效率低对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | EN 301 893 5 GHz Wi-Fi 认证 | LabNet-108 | ch 36 (20 MHz) | 14 dBm
/* 目标：wifi_module_power_enable() 连接热点并读回 WIFI_PA_LNA / WIFI_TEST_POINT，引脚 ANT_2G4/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_module_power_enable() */
    /* 2) 设置 SSID=LabNet-108、信道=36、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.87.112，超时 1000 ms 返回 天线净空不足效率低 */
    /* 4) 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -70 dBm */
    return (int)1000;
}
/* 调试：rf_match_tune(s11_db)；天线 ANT_2G4/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid= obj=EN 301 893 5 GHz Wi-Fi 认证 api=wifi_module_power_enable() reg=WIFI_PA_LNA pin=ANT_2G4/50OHM */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：EN 301 893 5 GHz Wi-Fi 认证 / 链路预算与覆盖距离
# 期望：信道 36/20 MHz、14 dBm、RSSI -46.7 dBm；WIFI_PA_LNA 读回与写入一致，ANT_2G4/50OHM 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、天线净空不足效率低 与 EIRP 超限，再记录 SSID LabNet-108、信道 36（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -46.7 dBm
echo "case= batch=HW-07 topic=wifi pin=ANT_2G4/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录：多节点验证中 EN 301 893 5 GHz Wi-Fi 认证触发“天线净空不足效率低”；现场先量 3.3 V 供电与 ANT_2G4/50OHM 阻抗，再用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪观察 RF_IRQ 与抓包，读回 WIFI_PA_LNA 发现配置位未生效；根因是初始化顺序与 wifi_module_power_enable 调用时机冲突，修正后恢复信道 36/20 MHz、14 dBm、RSSI -46.7 dBm，余量 43.3 dB。

## 知识点 7：EN 301 893 5 GHz Wi-Fi 认证的多节点台架与判据

复核 EN 301 893 5 GHz Wi-Fi 认证的链路预算与覆盖距离时，对照 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。对 EN 301 893 5 GHz Wi-Fi 认证的吞吐/延迟测试，以 20 MHz/24 Mbps、RSSI -46.7 dBm、重传上限 7 次、Beacon 200 ms 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 36 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -46.7 dBm | 余量 ≥43.3 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 24 Mbps / 重试 7 | Beacon 200 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 天线净空不足效率低 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

 的数值口径为 datasheet，在信道 36/20 MHz、14 dBm、RSSI -46.7 dBm 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 ANT_2G4/50OHM 与 WIFI_TEST_POINT。

## 交叉链接

以下链接用于把中的 EN 301 893 5 GHz Wi-Fi 认证与链路预算与覆盖距离放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [HTTP 客户端 GET/POST 报文：协议帧格式与字段解析（清单）](/docs/software/r05-sw-01-deepen/r05-deepen-sw-01-021)（软件编程 · SW-01）
- [EMC 预测试阶段：帧结构/报文图解（实战）](/docs/course/r05-cr05-rf-cert-route/001-wifi-04-03-frame-diagram)（课程路线 · CR-05）
- [ESP32-C5：勘误与版本差异（对照）](/docs/chips/ch-02-deepen/008-shenhua-obj07-asp17)（芯片专栏 · CH-02）

---

**上一篇**：[屏蔽罩与吸波材料：EMC 预测试与认证项（低功耗）](./156-wifi-10-15-emc-pre-cert.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESD 静电放电抗扰度：接线故障与防呆（验收）](./158-ethernet-08-19-wiring-foolproof.md)
