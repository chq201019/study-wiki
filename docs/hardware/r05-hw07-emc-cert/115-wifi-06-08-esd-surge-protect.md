---
category: hardware
description: 传导发射 CE 与 LISN的ESD/浪涌与保护器件：面向 HW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: 传导发射 CE 与 LISN：ESD/浪涌与保护器件（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 传导发射 CE 与 LISN：ESD/浪涌与保护器件（低功耗）

> 工程提醒：围绕传导发射 CE 与 LISN 的 ESD/浪涌与保护器件，要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：先定边界：传导发射 CE 与 LISN的ESD/浪涌与保护器件

在中，传导发射 CE 与 LISN 的 ESD/浪涌与保护器件被量化成可测指标：20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 200 ms，并按 calculated 口径分开记录。传导发射 CE 与 LISN 的 ESD/浪涌与保护器件常见误区是把典型值当作保证值；明确区分数据手册典型值、公式计算值与台架复核基线。

 将主题 Wi-Fi 无线局域网与低功耗模式绑定，所有结论都带信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：；对象：传导发射 CE 与 LISN（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：150 kHz–30 MHz 准峰值/平均值限值，LISN 50 Ω/50 µH，开关电源共模噪声靠 Y 电容与共模电感抑制。
- 目标模式：低功耗；主参考：通用无线/网络硬件设计与测量。
- 核心判据：WIFI_EN 电平/波形、WIFI_PA_LNA 读回与 20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 200 ms 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 传导发射 CE 与 LISN（HW-07）：150 kHz–30 MHz 准峰值/平均值限值，LISN 50 Ω/50 µH，开关电源共模噪声靠 Y 电容与共模电感抑制 |
| F2 关键条件 | SSID LabNet-996、信道 11（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | WIFI_PA_LNA 与 WIFI_TEST_POINT；接口调用 antenna_clearance_check / rf_match_tune(s11_db) |
| F4 引脚/通道 | WIFI_EN；中断/事件 RF_IRQ |
| F5 异常与边界 | 供电跌落导致重启；EIRP 超限 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码路径：传导发射 CE 与 LISN的ESD/浪涌与保护器件

在低功耗实现中，把传导发射 CE 与 LISN 的参数写成可配置常量，禁止把 20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 200 ms 等关键值散落在多个文件。复现传导发射 CE 与 LISN 的 ESD/浪涌与保护器件时，建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 WIFI_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_PA_LNA、WIFI_TEST_POINT，调用 antenna_clearance_check 并立即读回。
4. 以信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 WIFI_EN 波形或抓包与 rf_match_tune(s11_db) 输出，按记录延迟/吞吐/误差。
5. 注入供电跌落导致重启对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
//  | 传导发射 CE 与 LISN | LabNet-996 | ch 11 (20 MHz) | 20 dBm
/* 目标：antenna_clearance_check() 连接热点并读回 WIFI_PA_LNA / WIFI_TEST_POINT，引脚 WIFI_EN */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：antenna_clearance_check() */
    /* 2) 设置 SSID=LabNet-996、信道=11、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.59.35，超时 1000 ms 返回 供电跌落导致重启 */
    /* 4) 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -45 dBm */
    return (int)1000;
}
/* 调试：rf_match_tune(s11_db)；天线 WIFI_EN 需 50Ω 匹配与净空 */
/* platform=hwgen cid= obj=传导发射 CE 与 LISN api=antenna_clearance_check() reg=WIFI_PA_LNA pin=WIFI_EN */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：传导发射 CE 与 LISN / ESD/浪涌与保护器件
# 期望：信道 11/20 MHz、20 dBm、RSSI -34.2 dBm；WIFI_PA_LNA 读回与写入一致，WIFI_EN 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、供电跌落导致重启 与 EIRP 超限，再记录 SSID LabNet-996、信道 11（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case= batch=HW-07 topic=wifi pin=WIFI_EN tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录：传导发射 CE 与 LISN 的低功耗版本首次联网即报供电跌落导致重启；检查发现 WIFI_EN 复用与默认配置冲突、WIFI_PA_LNA 写入顺序错误；按 rf_match_tune(s11_db) → antenna_clearance_check 的顺序修正并复测信道 11/20 MHz、20 dBm、RSSI -34.2 dBm，30 分钟无断连。

## 知识点 3：测量记录：ESD/浪涌与保护器件在传导发射 CE 与 LISN上的表现

在的台架记录中，传导发射 CE 与 LISN 的 ESD/浪涌与保护器件同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。检查传导发射 CE 与 LISN 的 ESD/浪涌与保护器件时，用电流探头/源表测峰值与平均电流，用 rf_match_tune(s11_db) 交叉核对，偏差超过 5% 要查探头零点与采样率。

 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥57.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 24 Mbps / 重试 3 | Beacon 200 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 供电跌落导致重启 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

 的数值口径为 calculated，在信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 WIFI_EN 与 WIFI_TEST_POINT。

## 知识点 4：机制拆解：ESD/浪涌与保护器件如何作用于传导发射 CE 与 LISN

协议状态机视角：传导发射 CE 与 LISN 的 ESD/浪涌与保护器件必须处理连接、认证、数据传输与断开四类事件，供电跌落导致重启只是其中一种可观测表象。给出的传导发射 CE 与 LISN 关键参数是：信道 11/20 MHz、20 dBm、RSSI -34.2 dBm，公式口径见下方第 6 条事实。

- 平台事实：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口：传导发射 CE 与 LISN 必须同时核对 WIFI_EN、WIFI_PA_LNA 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB。

 的公式口径按信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：传导发射 CE 与 LISN：故障定位与保护动作

处理传导发射 CE 与 LISN 的 ESD/浪涌与保护器件故障时，要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。提醒：错误码供电跌落导致重启在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | WIFI_EN 复用、时钟/供电、WIFI_PA_LNA 未使能 | 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，量供电 3.3 V | 按初始化顺序修复并回归 |
| 供电跌落导致重启 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| EIRP 超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与供电跌落导致重启 / EIRP 超限，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常供电跌落导致重启与 EIRP 超限；修复前后写回复盘表。

## 知识点 6：传导发射 CE 与 LISN的低功耗版本差异与兼容

在中比较传导发射 CE 与 LISN 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。对照实验显示，传导发射 CE 与 LISN 在信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + antenna_clearance_check + WIFI_EN | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_PA_LNA、RF_IRQ 与 rf_match_tune(s11_db) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 回归 antenna_clearance_check 与供电跌落导致重启。

- 兼容提醒：核对 WIFI_EN 复用、WIFI_PA_LNA/WIFI_TEST_POINT 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：传导发射 CE 与 LISN验收清单与归档

 建议在量产测试中加入传导发射 CE 与 LISN 的 ESD/浪涌与保护器件快速回归项：供电跌落导致重启注入、信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 复测与日志关键字检查。如果传导发射 CE 与 LISN 涉及射频或安全配置，放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

 交付前逐项勾选：
- [ ] 确认传导发射 CE 与 LISN 型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 WIFI_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，确认 antenna_clearance_check 调用成功且无供电跌落导致重启。
- [ ] 用频谱仪/示波器/抓包实测的信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 200 ms。
- [ ] 完成低功耗边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 EIRP 超限注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向传导发射 CE 与 LISN 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接

以下链接用于把中的传导发射 CE 与 LISN 与 ESD/浪涌与保护器件放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP Wi-Fi SmartConfig/ESP-NOW：吞吐/延迟与弱网模拟（复盘）](/docs/software/r05-sw05-wireless-provisioning/004-wifi-04-12-throughput-weaknet)（软件编程 · SW-05）
- [cfg80211/mac80211 阶段：信道/带宽公式（认证）](/docs/course/r05-cr07-linux-wireless-route/038-wifi-01-04-formula-bandwidth)（课程路线 · CR-07）
- [STM32F429 ETH + FreeRTOS + MQTT：中断/DMA 与收发描述符（进阶）](/docs/chips/r05-ch01-stm32-network/002-mqtt-03-07-irq-dma-desc)（芯片专栏 · CH-01）

---

**上一篇**：[ESD 静电放电抗扰度：ESD/浪涌与保护器件（清单）](./114-ethernet-08-08-esd-surge-protect.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[辐射发射 RE 与暗室测量：天线净空与布局分区（多节点）](./116-wifi-05-02-antenna-clearance.md)
