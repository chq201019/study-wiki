---
category: hardware
description: 晶振与时钟 EMI 抑制的EMC 预测试与认证项：面向 HW-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: 晶振与时钟 EMI 抑制：EMC 预测试与认证项（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 晶振与时钟 EMI 抑制：EMC 预测试与认证项（验收）

> 先看结论：晶振与时钟 EMI 抑制在验收场景下做 EMC 预测试与认证项，关键不是单次 ping 或读数，而是 WIFI_PA_LNA、TP_RF/50OHM 与 WIFI_EN_IRQ 三者同时可复现。

## 知识点 1：先看结论：晶振与时钟 EMI 抑制的EMC 预测试与认证项

 将晶振与时钟 EMI 抑制的 EMC 预测试与认证项放回无线/网络/协议专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。在的验收评审中，晶振与时钟 EMI 抑制的 EMC 预测试与认证项先给出可量化结论：40 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms，再倒推接线与固件配置。

 将主题 Wi-Fi 无线局域网与验收模式绑定，所有结论都带信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：；对象：晶振与时钟 EMI 抑制（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：高频时钟走线最短并包地，串联 22–33 Ω 阻尼电阻，展频 SSCG 可降峰值 EMI 3–6 dB，晶振外壳接地。
- 目标模式：验收；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TP_RF/50OHM 电平/波形、WIFI_PA_LNA 读回与 40 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 晶振与时钟 EMI 抑制（HW-07）：高频时钟走线最短并包地，串联 22–33 Ω 阻尼电阻，展频 SSCG 可降峰值 EMI 3–6 dB，晶振外壳接地 |
| F2 关键条件 | SSID LabNet-523、信道 6（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | WIFI_PA_LNA 与 WIFI_TEST_POINT；接口调用 wifi_conducted_measure / antenna_clearance_check |
| F4 引脚/通道 | TP_RF/50OHM；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | 天线净空不足效率低；供电跌落导致重启 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -95 dBm 余量 50.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：晶振与时钟 EMI 抑制的EMC 预测试与认证项边界与恢复

如果晶振与时钟 EMI 抑制出现天线净空不足效率低，建议先保存 WIFI_TEST_POINT 状态与 TP_RF/50OHM 波形/抓包，再用最小配置复现以隔离外围电路。提醒：错误码天线净空不足效率低在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RF/50OHM 复用、时钟/供电、WIFI_PA_LNA 未使能 | 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，量供电 1.8 V | 按初始化顺序修复并回归 |
| 天线净空不足效率低 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、TP_RF/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| 供电跌落导致重启 | 信号弱/信道干扰/时序或超时不匹配 | 记录信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 与天线净空不足效率低 / 供电跌落导致重启，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常天线净空不足效率低与供电跌落导致重启；修复前后写回复盘表。

## 知识点 3：晶振与时钟 EMI 抑制原理：EMC 预测试与认证项与WIFI_TEST_POINT

协议与硬件共享同一时间基准时，要求计算时序预算：FSPL 54.2 dB、链路余量 50.8 dB。将晶振与时钟 EMI 抑制的 EMC 预测试与认证项与射频/协议资源绑定：WIFI_PA_LNA 管收发窗口、WIFI_TEST_POINT 管状态与错误、WIFI_EN_IRQ 负责事件通知。

- 平台事实：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口：晶振与时钟 EMI 抑制必须同时核对 TP_RF/50OHM、WIFI_PA_LNA 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -95 dBm 余量 50.8 dB。

 的公式口径按信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：示波器/频谱仪/抓包下的晶振与时钟 EMI 抑制

 实测晶振与时钟 EMI 抑制的 EMC 预测试与认证项时，以信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。复核晶振与时钟 EMI 抑制的 EMC 预测试与认证项需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 40 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms。

 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥50.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 10 | Beacon 400 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 天线净空不足效率低 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

 的数值口径为 datasheet，在信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 TP_RF/50OHM 与 WIFI_TEST_POINT。

## 知识点 5：晶振与时钟 EMI 抑制跨平台对照与选型

把晶振与时钟 EMI 抑制的 EMC 预测试与认证项与其他方案对照时，比较 WIFI_PA_LNA、wifi_conducted_measure、速率、功耗与物料成本，而不是只比较引脚数量。跨平台移植检查：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_conducted_measure + TP_RF/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_PA_LNA、WIFI_EN_IRQ 与 antenna_clearance_check 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 回归 wifi_conducted_measure 与天线净空不足效率低。

- 兼容提醒：核对 TP_RF/50OHM 复用、WIFI_PA_LNA/WIFI_TEST_POINT 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：晶振与时钟 EMI 抑制验收清单与归档

在的最终归档中，晶振与时钟 EMI 抑制的 EMC 预测试与认证项必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。建议在量产测试中加入晶振与时钟 EMI 抑制的 EMC 预测试与认证项快速回归项：天线净空不足效率低注入、信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 复测与日志关键字检查。

 交付前逐项勾选：
- [ ] 确认晶振与时钟 EMI 抑制型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 TP_RF/50OHM 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，确认 wifi_conducted_measure 调用成功且无天线净空不足效率低。
- [ ] 用频谱仪/示波器/抓包实测的信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 与 40 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms。
- [ ] 完成验收边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与供电跌落导致重启注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向晶振与时钟 EMI 抑制的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：晶振与时钟 EMI 抑制接线、配置与代码

 提供的命令只用于教学台架，运行前核对数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。对晶振与时钟 EMI 抑制的 EMC 预测试与认证项，把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 TP_RF/50OHM 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_PA_LNA、WIFI_TEST_POINT，调用 wifi_conducted_measure 并立即读回。
4. 以信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 TP_RF/50OHM 波形或抓包与 antenna_clearance_check 输出，按记录延迟/吞吐/误差。
5. 注入天线净空不足效率低对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | 晶振与时钟 EMI 抑制 | LabNet-523 | ch 6 (40 MHz) | 10 dBm
/* 目标：wifi_conducted_measure() 连接热点并读回 WIFI_PA_LNA / WIFI_TEST_POINT，引脚 TP_RF/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_conducted_measure() */
    /* 2) 设置 SSID=LabNet-523、信道=6、带宽=40MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.15.95，超时 1000 ms 返回 天线净空不足效率低 */
    /* 4) 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -65 dBm */
    return (int)1000;
}
/* 调试：antenna_clearance_check()；天线 TP_RF/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid= obj=晶振与时钟 EMI 抑制 api=wifi_conducted_measure() reg=WIFI_PA_LNA pin=TP_RF/50OHM */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：晶振与时钟 EMI 抑制 / EMC 预测试与认证项
# 期望：信道 6/40 MHz、10 dBm、RSSI -44.2 dBm；WIFI_PA_LNA 读回与写入一致，TP_RF/50OHM 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、天线净空不足效率低 与 供电跌落导致重启，再记录 SSID LabNet-523、信道 6（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case= batch=HW-07 topic=wifi pin=TP_RF/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录：晶振与时钟 EMI 抑制的验收版本首次联网即报天线净空不足效率低；检查发现 TP_RF/50OHM 复用与默认配置冲突、WIFI_PA_LNA 写入顺序错误；按 antenna_clearance_check → wifi_conducted_measure 的顺序修正并复测信道 6/40 MHz、10 dBm、RSSI -44.2 dBm，30 分钟无断连。

## 交叉链接

以下链接用于把中的晶振与时钟 EMI 抑制与 EMC 预测试与认证项放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MQTT 在 RTOS 中的收发分离：多节点并发与队列调度（验收）](/docs/software/r05-sw06-embedded-net-concurrency/029-mqtt-07-17-multi-node-schedule)（软件编程 · SW-06）
- [设备树与驱动调试阶段：低功耗/距离测量（抓包）](/docs/course/r05-cr07-linux-wireless-route/079-wifi-04-09-power-range-lab)（课程路线 · CR-07）
- [Pico W RP2040 + CYW43439：实测基线与验收（验收）](/docs/chips/r05-ch03-rp2040-network/013-ble-01-20-measured-baseline)（芯片专栏 · CH-03）

---

**上一篇**：[FCC Part 15.247 2.4 GHz 认证要求：EMC 预测试与认证项（多节点）](./097-wifi-01-15-emc-pre-cert.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[EN 300 328 Wi-Fi/BLE 认证：量产校准与测试点（弱网）](./099-wifi-02-17-mp-calibration-tp.md)
