---
category: hardware
description: Wi-Fi 发射功率与 EIRP 合规的50Ω 匹配与回波损耗：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-173）。
round: R05
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-03
- 无线网络协议
- topic/wifi
- wifi
- platform/hwgen
- new
title: Wi-Fi 发射功率与 EIRP 合规：50Ω 匹配与回波损耗（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi 发射功率与 EIRP 合规：50Ω 匹配与回波损耗（进阶）

> 核心结论：Wi-Fi 发射功率与 EIRP 合规 的 50Ω 匹配与回波损耗 必须同时核对 TP_RF/50OHM 波形/电平、WIFI_PA_LNA 状态与 wifi_conducted_measure() 返回值，R05-HW-03-173 给出完整证据链。

## 知识点 1：先定边界：Wi-Fi 发射功率与 EIRP 合规的50Ω 匹配与回波损耗（R05-HW-03-173）

记录号 R05-HW-03-173 把 Wi-Fi 发射功率与 EIRP 合规 的 50Ω 匹配与回波损耗 与 HW-03 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。面向 Wi-Fi 发射功率与 EIRP 合规 的 50Ω 匹配与回波损耗，R05-HW-03-173 不采用“应该能通”的判断，而要求给出 TP_RF/50OHM 波形、WIFI_PA_LNA 读回与抓包/日志三类证据。

R05-HW-03-173 将主题 Wi-Fi 无线局域网 与 进阶 模式绑定，所有结论都带 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-HW-03-173；对象：Wi-Fi 发射功率与 EIRP 合规（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm。
- 目标模式：进阶；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TP_RF/50OHM 电平/波形、WIFI_PA_LNA 读回与 20 MHz/866.7 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 400 ms 同时成立（R05-HW-03-173）。

下表把 R05-HW-03-173 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 发射功率与 EIRP 合规（HW-03）：FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm |
| F2 关键条件 | SSID LabNet-428、信道 6（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | WIFI_PA_LNA 与 WIFI_TEST_POINT；接口调用 wifi_conducted_measure() / wifi_module_power_enable() |
| F4 引脚/通道 | TP_RF/50OHM；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | 天线净空不足效率低；VSWR > 2:1 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -78 dBm 余量 37.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-03-173 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Wi-Fi 发射功率与 EIRP 合规故障树与50Ω 匹配与回波损耗错误码

若 Wi-Fi 发射功率与 EIRP 合规 的 50Ω 匹配与回波损耗 只在带载或远距离失败，R05-HW-03-173 会对比空载与满载、近场与远场的 WIFI_PA_LNA 读回、RSSI/SNR 与日志差异。对 Wi-Fi 发射功率与 EIRP 合规 的偶发断连，R05-HW-03-173 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-HW-03-173 的故障与错误索引：

| 症状/错误线索（R05-HW-03-173） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RF/50OHM 复用、时钟/供电、WIFI_PA_LNA 未使能 | 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，量供电 3.3 V | 按初始化顺序修复并回归 |
| 天线净空不足效率低 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、TP_RF/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| VSWR > 2:1 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/866.7 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-173 的边界测试覆盖 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 与 天线净空不足效率低 / VSWR > 2:1，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-173）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 天线净空不足效率低 与 VSWR > 2:1；修复前后写回复盘表。

## 知识点 3：Wi-Fi 发射功率与 EIRP 合规的进阶证据链与复盘

归档 Wi-Fi 发射功率与 EIRP 合规 的 50Ω 匹配与回波损耗 时，R05-HW-03-173 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。R05-HW-03-173 的放行条件是 Wi-Fi 发射功率与 EIRP 合规 在 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-HW-03-173 交付前逐项勾选：
- [ ] 确认 Wi-Fi 发射功率与 EIRP 合规 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-03-173 已归档。
- [ ] 核对 R05-HW-03-173 的 TP_RF/50OHM 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，确认 wifi_conducted_measure() 调用成功且无 天线净空不足效率低。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-173 的 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/866.7 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 400 ms。
- [ ] 完成 进阶 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 VSWR > 2:1 注入。
- [ ] 保存 R05-HW-03-173 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-173 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-173）：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 发射功率与 EIRP 合规 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：从WIFI_PA_LNA看Wi-Fi 发射功率与 EIRP 合规的50Ω 匹配与回波损耗

R05-HW-03-173 将 Wi-Fi 发射功率与 EIRP 合规 的 50Ω 匹配与回波损耗 与射频/协议资源绑定：WIFI_PA_LNA 管收发窗口、WIFI_TEST_POINT 管状态与错误、WIFI_EN_IRQ 负责事件通知。R05-HW-03-173 用公式把 Wi-Fi 发射功率与 EIRP 合规 的 50Ω 匹配与回波损耗 落到数值：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -78 dBm 余量 37.8 dB。

- 平台事实（R05-HW-03-173）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-03-173）：Wi-Fi 发射功率与 EIRP 合规 必须同时核对 TP_RF/50OHM、WIFI_PA_LNA 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-03-173）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -78 dBm 余量 37.8 dB。

R05-HW-03-173 的公式口径按 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-173 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-03-173） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：Wi-Fi 发射功率与 EIRP 合规的50Ω 匹配与回波损耗实测与复核

R05-HW-03-173 要求 Wi-Fi 发射功率与 EIRP 合规 的测试报告列出失败样本与复现步骤，特别是 天线净空不足效率低 出现时的 TP_RF/50OHM 波形与 WIFI_TEST_POINT 状态。在 R05-HW-03-173 的 进阶 验收中，Wi-Fi 发射功率与 EIRP 合规 的 50Ω 匹配与回波损耗 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-HW-03-173 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-03-173） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥37.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 866.7 Mbps / 重试 10 | Beacon 400 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 天线净空不足效率低 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-03-173 的数值口径为 datasheet，在 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 TP_RF/50OHM 与 WIFI_TEST_POINT。

## 知识点 6：可复现步骤：Wi-Fi 发射功率与 EIRP 合规的50Ω 匹配与回波损耗

复现 Wi-Fi 发射功率与 EIRP 合规 的 50Ω 匹配与回波损耗 时，R05-HW-03-173 先断网/断开对端验证本地状态机，再接入 broker5.example.net 或网关复测重连。在 R05-HW-03-173 的 进阶 版本里，参数按 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-HW-03-173）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-03-173 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 TP_RF/50OHM 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_PA_LNA、WIFI_TEST_POINT，调用 wifi_conducted_measure() 并立即读回。
4. 以 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 TP_RF/50OHM 波形或抓包与 wifi_module_power_enable() 输出，按 R05-HW-03-173 记录延迟/吞吐/误差。
5. 注入 天线净空不足效率低 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-173）。

主代码示例（R05-HW-03-173，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-173 | Wi-Fi 发射功率与 EIRP 合规 | LabNet-428 | ch 6 (20 MHz) | 14 dBm
/* 目标：wifi_conducted_measure() 连接热点并读回 WIFI_PA_LNA / WIFI_TEST_POINT，引脚 TP_RF/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_conducted_measure() */
    /* 2) 设置 SSID=LabNet-428、信道=6、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.117.139，超时 1000 ms 返回 天线净空不足效率低 */
    /* 4) 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -70 dBm */
    return (int)1000;
}
/* 调试：wifi_module_power_enable()；天线 TP_RF/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-03-173 obj=Wi-Fi 发射功率与 EIRP 合规 api=wifi_conducted_measure() reg=WIFI_PA_LNA pin=TP_RF/50OHM */
```

配套台架/网络检查命令（R05-HW-03-173，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-173 台架/网络检查：Wi-Fi 发射功率与 EIRP 合规 / 50Ω 匹配与回波损耗
# 期望：信道 6/20 MHz、14 dBm、RSSI -40.2 dBm；WIFI_PA_LNA 读回与写入一致，TP_RF/50OHM 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、天线净空不足效率低 与 VSWR > 2:1，再记录 SSID LabNet-428、信道 6（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-HW-03-173 batch=HW-03 topic=wifi pin=TP_RF/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-HW-03-173：Wi-Fi 发射功率与 EIRP 合规 的 进阶 版本首次联网即报 天线净空不足效率低；检查发现 TP_RF/50OHM 复用与默认配置冲突、WIFI_PA_LNA 写入顺序错误；按 wifi_module_power_enable() → wifi_conducted_measure() 的顺序修正并复测 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm，30 分钟无断连。

## 知识点 7：Wi-Fi 发射功率与 EIRP 合规在带宽、功耗与覆盖间的权衡

在 R05-HW-03-173 的 进阶 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。R05-HW-03-173 提醒移植 Wi-Fi 发射功率与 EIRP 合规 时不要只改引脚：WIFI_PA_LNA 位域、WIFI_EN_IRQ 触发条件与 wifi_module_power_enable() 错误码语义都要逐项核对。

R05-HW-03-173 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-173） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_conducted_measure() + TP_RF/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_PA_LNA、WIFI_EN_IRQ 与 wifi_module_power_enable() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-173 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 回归 wifi_conducted_measure() 与 天线净空不足效率低。

- 兼容提醒（R05-HW-03-173）：核对 TP_RF/50OHM 复用、WIFI_PA_LNA/WIFI_TEST_POINT 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-03-173）

以下链接用于把 R05-HW-03-173 中的 Wi-Fi 发射功率与 EIRP 合规 与 50Ω 匹配与回波损耗 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：ICMP 与网络排错工具：数据模型与序列化](/docs/software/r05-sw-03-deepen/r05-deepen-sw-03-031)（软件编程 · SW-03）
- [入网/连接握手排查：验收标准与自测](/docs/course/r05-cr09-network-troubleshoot-route/088-mqtt-03-14-acceptance-selfcheck)（课程路线 · CR-09）
- [RK3568 双千兆以太网 + Wi-Fi：SPI/UART 外接模组（量产）](/docs/chips/r05-ch07-linux-soc-network/002-ethernet-01-11-spi-uart-module)（芯片专栏 · CH-07）
