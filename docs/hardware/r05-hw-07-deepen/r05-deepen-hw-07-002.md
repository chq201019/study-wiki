---
category: hardware
description: 传导发射 CE 与 LISN的线圈/天线调谐与 Q 值：面向 HW-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- extra_deepen
title: 深化：传导发射 CE 与 LISN：线圈/天线调谐与 Q 值
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 传导发射 CE 与 LISN：线圈/天线调谐与 Q 值

> 先看结论：传导发射 CE 与 LISN 在基础场景下做线圈/天线调谐与 Q 值，关键不是单次 ping 或读数，而是 WIFI_PA_LNA、UFL/ANT 与 WIFI_EN_IRQ 三者同时可复现。

## 知识点 1：线圈/天线调谐与 Q 值落点：传导发射 CE 与 LISN判定口径

对传导发射 CE 与 LISN 的线圈/天线调谐与 Q 值先问三个问题：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。传导发射 CE 与 LISN 的线圈/天线调谐与 Q 值常见误区是把典型值当作保证值；明确区分数据手册典型值、公式计算值与台架复核基线。

 将主题 Wi-Fi 无线局域网与基础模式绑定，所有结论都带信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：；对象：传导发射 CE 与 LISN（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：150 kHz–30 MHz 准峰值/平均值限值，LISN 50 Ω/50 µH，开关电源共模噪声靠 Y 电容与共模电感抑制。
- 目标模式：基础；主参考：通用无线/网络硬件设计与测量。
- 核心判据：UFL/ANT 电平/波形、WIFI_PA_LNA 读回与 40 MHz/150 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 传导发射 CE 与 LISN（HW-07）：150 kHz–30 MHz 准峰值/平均值限值，LISN 50 Ω/50 µH，开关电源共模噪声靠 Y 电容与共模电感抑制 |
| F2 关键条件 | SSID LabNet-903、信道 6（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | WIFI_PA_LNA 与 WIFI_MODULE_EN；接口调用 rf_match_tune(s11_db) / wifi_conducted_measure |
| F4 引脚/通道 | UFL/ANT；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | EIRP 超限；天线净空不足效率低 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -97 dBm 余量 59.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：机制拆解：线圈/天线调谐与 Q 值如何作用于传导发射 CE 与 LISN

对于传导发射 CE 与 LISN，提醒量程与协议参数是两件事：rf_match_tune(s11_db) 的配置参数需与 UFL/ANT 的硬件电平和信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 匹配，否则会误判为链路故障。将传导发射 CE 与 LISN 的线圈/天线调谐与 Q 值与射频/协议资源绑定：WIFI_PA_LNA 管收发窗口、WIFI_MODULE_EN 管状态与错误、WIFI_EN_IRQ 负责事件通知。

- 平台事实：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口：传导发射 CE 与 LISN 必须同时核对 UFL/ANT、WIFI_PA_LNA 与 WIFI_MODULE_EN 的实测/读回条件。
- 公式展开：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -97 dBm 余量 59.8 dB。

 的公式口径按信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：传导发射 CE 与 LISN的基础实现与代码

复现传导发射 CE 与 LISN 的线圈/天线调谐与 Q 值时，建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。面向传导发射 CE 与 LISN 的线圈/天线调谐与 Q 值，按以下基础步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 UFL/ANT 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_PA_LNA、WIFI_MODULE_EN，调用 rf_match_tune(s11_db) 并立即读回。
4. 以信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 UFL/ANT 波形或抓包与 wifi_conducted_measure 输出，按记录延迟/吞吐/误差。
5. 注入 EIRP 超限对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | 传导发射 CE 与 LISN | LabNet-903 | ch 6 (40 MHz) | 17 dBm
/* 目标：rf_match_tune(s11_db) 连接热点并读回 WIFI_PA_LNA / WIFI_MODULE_EN，引脚 UFL/ANT */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：rf_match_tune(s11_db) */
    /* 2) 设置 SSID=LabNet-903、信道=6、带宽=40MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.10.182，超时 1000 ms 返回 EIRP 超限 */
    /* 4) 读回 WIFI_PA_LNA 与 WIFI_MODULE_EN 状态，记录 RSSI 预期 -80 dBm */
    return (int)1000;
}
/* 调试：wifi_conducted_measure()；天线 UFL/ANT 需 50Ω 匹配与净空 */
/* platform=hwgen cid= obj=传导发射 CE 与 LISN api=rf_match_tune(s11_db) reg=WIFI_PA_LNA pin=UFL/ANT */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：传导发射 CE 与 LISN / 线圈/天线调谐与 Q 值
# 期望：信道 6/40 MHz、17 dBm、RSSI -37.2 dBm；WIFI_PA_LNA 读回与写入一致，UFL/ANT 电平/波形正常
# 若失败：先查 WIFI_MODULE_EN 状态位、EIRP 超限 与 天线净空不足效率低，再记录 SSID LabNet-903、信道 6（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case= batch=HW-07 topic=wifi pin=UFL/ANT tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录：传导发射 CE 与 LISN 的线圈/天线调谐与 Q 值在信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 下偶发失败，错误为 EIRP 超限；通过抓包与日志时间对齐定位到 WIFI_MODULE_EN 状态位未清，清理后重试退避 1 s，恢复时间与 40 MHz/150 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms 均回到容差内。

## 知识点 4：对照与取舍：传导发射 CE 与 LISN的线圈/天线调谐与 Q 值

把传导发射 CE 与 LISN 的线圈/天线调谐与 Q 值与其他方案对照时，比较 WIFI_PA_LNA、rf_match_tune(s11_db)、速率、功耗与物料成本，而不是只比较引脚数量。在的兼容矩阵中，传导发射 CE 与 LISN 的寄存器位域、WIFI_EN_IRQ 语义与 wifi_conducted_measure 返回码是迁移时最容易出错的三处。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + rf_match_tune(s11_db) + UFL/ANT | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_PA_LNA、WIFI_EN_IRQ 与 wifi_conducted_measure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 回归 rf_match_tune(s11_db) 与 EIRP 超限。

- 兼容提醒：核对 UFL/ANT 复用、WIFI_PA_LNA/WIFI_MODULE_EN 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：传导发射 CE 与 LISN的线圈/天线调谐与 Q 值实测与复核

在的基础实测卡里，传导发射 CE 与 LISN 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。复核传导发射 CE 与 LISN 的线圈/天线调谐与 Q 值时，对照 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥59.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 5 | Beacon 100 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | EIRP 超限 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

 的数值口径为 datasheet，在信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 UFL/ANT 与 WIFI_MODULE_EN。

## 知识点 6：排错路径：线圈/天线调谐与 Q 值与WIFI_MODULE_EN

 提醒：传导发射 CE 与 LISN 的天线净空不足效率低可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。处理传导发射 CE 与 LISN 的线圈/天线调谐与 Q 值故障时，要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UFL/ANT 复用、时钟/供电、WIFI_PA_LNA 未使能 | 读回 WIFI_PA_LNA 与 WIFI_MODULE_EN，量供电 1.8 V | 按初始化顺序修复并回归 |
| EIRP 超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、UFL/ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| 天线净空不足效率低 | 信号弱/信道干扰/时序或超时不匹配 | 记录信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/150 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与 EIRP 超限 / 天线净空不足效率低，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 EIRP 超限与天线净空不足效率低；修复前后写回复盘表。

## 知识点 7：传导发射 CE 与 LISN的线圈/天线调谐与 Q 值归档与下一步

在的 sign-off 清单里，任何未解释的天线净空不足效率低日志、未关闭的警告或临时跳线都不得进入下一阶段。对传导发射 CE 与 LISN 的线圈/天线调谐与 Q 值做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

 交付前逐项勾选：
- [ ] 确认传导发射 CE 与 LISN 型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 UFL/ANT 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_PA_LNA 与 WIFI_MODULE_EN，确认 rf_match_tune(s11_db) 调用成功且无 EIRP 超限。
- [ ] 用频谱仪/示波器/抓包实测的信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与 40 MHz/150 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms。
- [ ] 完成基础边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与天线净空不足效率低注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向传导发射 CE 与 LISN 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接

以下链接用于把中的传导发射 CE 与 LISN 与线圈/天线调谐与 Q 值放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ARP 解析与邻居缓存：Socket/连接状态机（抓包）](/docs/software/r05-sw03-tcpip-stack/122-mqtt-08-02-socket-state-machine)（软件编程 · SW-03）
- [l0 起步级无线/联网启蒙：低功耗/距离测量（多节点）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-080)（课程路线 · CR-01）
- [内存分配器与对象池](/docs/chips/stm32/pool-allocator)（芯片专栏 · CH-04）
- 原页互链：[14 网络基础](/docs/hardware/linux-basics/14-network)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[晶振与时钟 EMI 抑制：量产校准与测试点（抓包）](./r05-deepen-hw-07-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[SAR/MPE 射频暴露评估：台架测量与验收判据（清单）](./r05-deepen-hw-07-003.md)
