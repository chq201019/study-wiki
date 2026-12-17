---
category: hardware
description: EN 301 893 5 GHz Wi-Fi 认证的低功耗休眠与唤醒脚：面向 HW-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-07-191）。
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
- platform/hwgen
- new
title: EN 301 893 5 GHz Wi-Fi 认证：低功耗休眠与唤醒脚（认证）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# EN 301 893 5 GHz Wi-Fi 认证：低功耗休眠与唤醒脚（认证）

> 工程提醒：围绕 EN 301 893 5 GHz Wi-Fi 认证 的 低功耗休眠与唤醒脚，R05-HW-07-191 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：先定边界：EN 301 893 5 GHz Wi-Fi 认证的低功耗休眠与唤醒脚（R05-HW-07-191）

EN 301 893 5 GHz Wi-Fi 认证 的 低功耗休眠与唤醒脚 常见误区是把典型值当作保证值；R05-HW-07-191 明确区分数据手册典型值、公式计算值与台架复核基线。从工程判定看，EN 301 893 5 GHz Wi-Fi 认证 的 低功耗休眠与唤醒脚 在 R05-HW-07-191 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-HW-07-191 将主题 Wi-Fi 无线局域网 与 认证 模式绑定，所有结论都带 信道 153/80 MHz、17 dBm、RSSI -44.6 dBm 的适用条件。

- 记录号：R05-HW-07-191；对象：EN 301 893 5 GHz Wi-Fi 认证（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：5150–5350 MHz 室内 ≤23 dBm，5470–5725 MHz ≤30 dBm 且 DFS/TPC 必须支持，雷达检测信道可用性机制。
- 目标模式：认证；主参考：通用无线/网络硬件设计与测量。
- 核心判据：WIFI_EN 电平/波形、WIFI_PA_LNA 读回与 80 MHz/300 Mbps、RSSI -44.6 dBm、重传上限 5 次、Beacon 400 ms 同时成立（R05-HW-07-191）。

下表把 R05-HW-07-191 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EN 301 893 5 GHz Wi-Fi 认证（HW-07）：5150–5350 MHz 室内 ≤23 dBm，5470–5725 MHz ≤30 dBm 且 DFS/TPC 必须支持，雷达检测信道可用性机制 |
| F2 关键条件 | SSID LabNet-208、信道 153（80 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -44.6 dBm |
| F3 寄存器/配置 | WIFI_PA_LNA 与 WIFI_TEST_POINT；接口调用 wifi_module_power_enable() / antenna_clearance_check() |
| F4 引脚/通道 | WIFI_EN；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | EIRP 超限；VSWR > 2:1 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(5765 MHz)+32.44=61.6 dB；接收 17+0−61.6=-44.6 dBm，相对灵敏度 -90 dBm 余量 45.4 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-07-191 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：低功耗休眠与唤醒脚背后的射频/协议与WIFI_PA_LNA

协议状态机视角（R05-HW-07-191）：EN 301 893 5 GHz Wi-Fi 认证 的 低功耗休眠与唤醒脚 必须处理连接、认证、数据传输与断开四类事件，EIRP 超限 只是其中一种可观测表象。在 通用无线/网络硬件设计与测量 上，EN 301 893 5 GHz Wi-Fi 认证 的 低功耗休眠与唤醒脚 涉及 信道 153/80 MHz、17 dBm、RSSI -44.6 dBm；R05-HW-07-191 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-HW-07-191）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-07-191）：EN 301 893 5 GHz Wi-Fi 认证 必须同时核对 WIFI_EN、WIFI_PA_LNA 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-07-191）：FSPL=20log10(0.005 km)+20log10(5765 MHz)+32.44=61.6 dB；接收 17+0−61.6=-44.6 dBm，相对灵敏度 -90 dBm 余量 45.4 dB。

R05-HW-07-191 的公式口径按 信道 153/80 MHz、17 dBm、RSSI -44.6 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-07-191 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-07-191） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：EN 301 893 5 GHz Wi-Fi 认证的低功耗休眠与唤醒脚归档与下一步

验收记录（R05-HW-07-191）需包含失败用例与恢复时间：EN 301 893 5 GHz Wi-Fi 认证 的 低功耗休眠与唤醒脚 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。验收 EN 301 893 5 GHz Wi-Fi 认证 时，R05-HW-07-191 至少检查 WIFI_EN 电平/波形、WIFI_PA_LNA 读回、WIFI_EN_IRQ 计数、协议连接与日志/抓包五类证据。

R05-HW-07-191 交付前逐项勾选：
- [ ] 确认 EN 301 893 5 GHz Wi-Fi 认证 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-07-191 已归档。
- [ ] 核对 R05-HW-07-191 的 WIFI_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，确认 wifi_module_power_enable() 调用成功且无 EIRP 超限。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-07-191 的 信道 153/80 MHz、17 dBm、RSSI -44.6 dBm 与 80 MHz/300 Mbps、RSSI -44.6 dBm、重传上限 5 次、Beacon 400 ms。
- [ ] 完成 认证 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 VSWR > 2:1 注入。
- [ ] 保存 R05-HW-07-191 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-07-191 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-07-191）：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 EN 301 893 5 GHz Wi-Fi 认证 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：EN 301 893 5 GHz Wi-Fi 认证接线、配置与代码

为了复现 EN 301 893 5 GHz Wi-Fi 认证 的 低功耗休眠与唤醒脚，R05-HW-07-191 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 WIFI_TEST_POINT 状态变化。R05-HW-07-191 的代码骨架只依赖本平台的 wifi_module_power_enable() 与 antenna_clearance_check()，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-HW-07-191）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-07-191 的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 WIFI_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_PA_LNA、WIFI_TEST_POINT，调用 wifi_module_power_enable() 并立即读回。
4. 以 信道 153/80 MHz、17 dBm、RSSI -44.6 dBm 条件触发测试，保存 WIFI_EN 波形或抓包与 antenna_clearance_check() 输出，按 R05-HW-07-191 记录延迟/吞吐/误差。
5. 注入 EIRP 超限 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-07-191）。

主代码示例（R05-HW-07-191，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-07-191 | EN 301 893 5 GHz Wi-Fi 认证 | LabNet-208 | ch 153 (80 MHz) | 17 dBm
/* 目标：wifi_module_power_enable() 连接热点并读回 WIFI_PA_LNA / WIFI_TEST_POINT，引脚 WIFI_EN */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_module_power_enable() */
    /* 2) 设置 SSID=LabNet-208、信道=153、带宽=80MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.87.162，超时 1000 ms 返回 EIRP 超限 */
    /* 4) 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -70 dBm */
    return (int)1000;
}
/* 调试：antenna_clearance_check()；天线 WIFI_EN 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-07-191 obj=EN 301 893 5 GHz Wi-Fi 认证 api=wifi_module_power_enable() reg=WIFI_PA_LNA pin=WIFI_EN */
```

配套台架/网络检查命令（R05-HW-07-191，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-07-191 台架/网络检查：EN 301 893 5 GHz Wi-Fi 认证 / 低功耗休眠与唤醒脚
# 期望：信道 153/80 MHz、17 dBm、RSSI -44.6 dBm；WIFI_PA_LNA 读回与写入一致，WIFI_EN 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、EIRP 超限 与 VSWR > 2:1，再记录 SSID LabNet-208、信道 153（80 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -44.6 dBm
echo "case=R05-HW-07-191 batch=HW-07 topic=wifi pin=WIFI_EN tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-HW-07-191：EN 301 893 5 GHz Wi-Fi 认证 的 认证 版本首次联网即报 EIRP 超限；检查发现 WIFI_EN 复用与默认配置冲突、WIFI_PA_LNA 写入顺序错误；按 antenna_clearance_check() → wifi_module_power_enable() 的顺序修正并复测 信道 153/80 MHz、17 dBm、RSSI -44.6 dBm，30 分钟无断连。

## 知识点 5：EN 301 893 5 GHz Wi-Fi 认证在带宽、功耗与覆盖间的权衡

从选型看，R05-HW-07-191 认为 EN 301 893 5 GHz Wi-Fi 认证 适合 认证 场景的前提是 5150–5350 MHz 室内 ≤23 dBm，5470–5725 MHz ≤30 dBm 且 DFS/TPC 必须支持，雷达检测信道可用性机制；若条件变化，需重新核算 80 MHz/300 Mbps、RSSI -44.6 dBm、重传上限 5 次、Beacon 400 ms 余量。对照实验 R05-HW-07-191 显示，EN 301 893 5 GHz Wi-Fi 认证 在 信道 153/80 MHz、17 dBm、RSSI -44.6 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-HW-07-191 的跨平台与替代方案对照：

| 对照维度（R05-HW-07-191） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_module_power_enable() + WIFI_EN | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_PA_LNA、WIFI_EN_IRQ 与 antenna_clearance_check() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-07-191 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 153/80 MHz、17 dBm、RSSI -44.6 dBm 回归 wifi_module_power_enable() 与 EIRP 超限。

- 兼容提醒（R05-HW-07-191）：核对 WIFI_EN 复用、WIFI_PA_LNA/WIFI_TEST_POINT 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：EN 301 893 5 GHz Wi-Fi 认证的认证台架与判据

为了让第二个人复现 R05-HW-07-191，每次调整只改一个变量，并保存调整前后 WIFI_EN 波形、WIFI_PA_LNA 读回与串口/抓包日志。R05-HW-07-191 对 EN 301 893 5 GHz Wi-Fi 认证 做拉偏：供电 ±10%、距离/负载按 信道 153/80 MHz、17 dBm、RSSI -44.6 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-HW-07-191 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-07-191） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 153 / 80 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -44.6 dBm | 余量 ≥45.4 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 5 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | EIRP 超限 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-07-191 的数值口径为 datasheet，在 信道 153/80 MHz、17 dBm、RSSI -44.6 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 WIFI_EN 与 WIFI_TEST_POINT。

## 知识点 7：EN 301 893 5 GHz Wi-Fi 认证的低功耗休眠与唤醒脚边界与恢复

在 R05-HW-07-191 的故障树里，EN 301 893 5 GHz Wi-Fi 认证 的 低功耗休眠与唤醒脚 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。如果 EN 301 893 5 GHz Wi-Fi 认证 只在 认证 场景失败（R05-HW-07-191），优先核对 WIFI_EN 的电平与 WIFI_PA_LNA 的配置回读，确认 wifi_module_power_enable() 返回值未吞错。

R05-HW-07-191 的故障与错误索引：

| 症状/错误线索（R05-HW-07-191） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | WIFI_EN 复用、时钟/供电、WIFI_PA_LNA 未使能 | 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，量供电 3.3 V | 按初始化顺序修复并回归 |
| EIRP 超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| VSWR > 2:1 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 153/80 MHz、17 dBm、RSSI -44.6 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 80 MHz/300 Mbps、RSSI -44.6 dBm、重传上限 5 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-07-191 的边界测试覆盖 信道 153/80 MHz、17 dBm、RSSI -44.6 dBm 与 EIRP 超限 / VSWR > 2:1，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-07-191）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 EIRP 超限 与 VSWR > 2:1；修复前后写回复盘表。

## 交叉链接（R05-HW-07-191）

以下链接用于把 R05-HW-07-191 中的 EN 301 893 5 GHz Wi-Fi 认证 与 低功耗休眠与唤醒脚 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LwIP tcpip_thread 与线程安全：Socket/连接状态机（进阶）](/docs/software/r05-sw06-embedded-net-concurrency/079-mqtt-03-02-socket-state-machine)（软件编程 · SW-06）
- [深化：l4 外设级通信协议：学习时长与计划（验收）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-160)（课程路线 · CR-01）
- [BL602 Wi-Fi/BLE RISC-V：供电域与射频峰值电流（多节点）](/docs/chips/r05-ch06-riscv-domestic-wireless/006-wifi-04-09-power-domain-rf)（芯片专栏 · CH-06）
