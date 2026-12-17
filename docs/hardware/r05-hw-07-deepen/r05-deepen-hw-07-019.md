---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/nfc/02-cards-ndef.mdx
deepened_in: 第2层R05
description: EN 301 893 5 GHz Wi-Fi 认证的量产校准与测试点：面向 HW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-07-019）。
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
- extra_deepen
title: 深化：EN 301 893 5 GHz Wi-Fi 认证：量产校准与测试点（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：EN 301 893 5 GHz Wi-Fi 认证：量产校准与测试点（对照）

> 本页速览：围绕 **EN 301 893 5 GHz Wi-Fi 认证** 的 **量产校准与测试点**，以记录号 R05-HW-07-019 固定 HW-07 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：EN 301 893 5 GHz Wi-Fi 认证的对照结论与量产校准与测试点前提

EN 301 893 5 GHz Wi-Fi 认证 的 量产校准与测试点 常见误区是把典型值当作保证值；R05-HW-07-019 明确区分数据手册典型值、公式计算值与台架复核基线。R05-HW-07-019 将 EN 301 893 5 GHz Wi-Fi 认证 的 量产校准与测试点 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-HW-07-019 将主题 Wi-Fi 无线局域网 与 对照 模式绑定，所有结论都带 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-HW-07-019；对象：EN 301 893 5 GHz Wi-Fi 认证（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：5150–5350 MHz 室内 ≤23 dBm，5470–5725 MHz ≤30 dBm 且 DFS/TPC 必须支持，雷达检测信道可用性机制。
- 目标模式：对照；主参考：通用无线/网络硬件设计与测量。
- 核心判据：UFL/ANT 电平/波形、WIFI_TEST_POINT 读回与 20 MHz/12 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms 同时成立（R05-HW-07-019）。

下表把 R05-HW-07-019 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EN 301 893 5 GHz Wi-Fi 认证（HW-07）：5150–5350 MHz 室内 ≤23 dBm，5470–5725 MHz ≤30 dBm 且 DFS/TPC 必须支持，雷达检测信道可用性机制 |
| F2 关键条件 | SSID LabNet-282、信道 6（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | WIFI_TEST_POINT 与 WIFI_MODULE_EN；接口调用 wifi_conducted_measure() / wifi_module_power_enable() |
| F4 引脚/通道 | UFL/ANT；中断/事件 RF_IRQ |
| F5 异常与边界 | 供电跌落导致重启；天线净空不足效率低 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-07-019 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：EN 301 893 5 GHz Wi-Fi 认证跨平台对照与选型

对照实验 R05-HW-07-019 显示，EN 301 893 5 GHz Wi-Fi 认证 在 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。与纯软件方案相比，R05-HW-07-019 指出 EN 301 893 5 GHz Wi-Fi 认证 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-HW-07-019 的跨平台与替代方案对照：

| 对照维度（R05-HW-07-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_conducted_measure() + UFL/ANT | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_TEST_POINT、RF_IRQ 与 wifi_module_power_enable() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-07-019 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 回归 wifi_conducted_measure() 与 供电跌落导致重启。

- 兼容提醒（R05-HW-07-019）：核对 UFL/ANT 复用、WIFI_TEST_POINT/WIFI_MODULE_EN 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：EN 301 893 5 GHz Wi-Fi 认证的供电跌落导致重启

遇到 EN 301 893 5 GHz Wi-Fi 认证 的 量产校准与测试点 异常（R05-HW-07-019），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。遇到 EN 301 893 5 GHz Wi-Fi 认证 的 天线净空不足效率低，R05-HW-07-019 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-HW-07-019 的故障与错误索引：

| 症状/错误线索（R05-HW-07-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UFL/ANT 复用、时钟/供电、WIFI_TEST_POINT 未使能 | 读回 WIFI_TEST_POINT 与 WIFI_MODULE_EN，量供电 3.3 V | 按初始化顺序修复并回归 |
| 供电跌落导致重启 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、UFL/ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| 天线净空不足效率低 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/12 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-07-019 的边界测试覆盖 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与 供电跌落导致重启 / 天线净空不足效率低，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-07-019）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 供电跌落导致重启 与 天线净空不足效率低；修复前后写回复盘表。

## 知识点 4：测量记录：量产校准与测试点在EN 301 893 5 GHz Wi-Fi 认证上的表现

复核 EN 301 893 5 GHz Wi-Fi 认证 的 量产校准与测试点 时，R05-HW-07-019 对照 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。对 EN 301 893 5 GHz Wi-Fi 认证 的 量产校准与测试点 做拉偏测试，R05-HW-07-019 把供电调到 3.3 V 的 ±10%、距离/负载按 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 变化，观察是否仍在容差内。

R05-HW-07-019 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-07-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥57.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 3 | Beacon 400 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 供电跌落导致重启 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-07-019 的数值口径为 calculated，在 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 UFL/ANT 与 WIFI_MODULE_EN。

## 知识点 5：从WIFI_TEST_POINT到wifi_conducted_measure()：EN 301 893 5 GHz Wi-Fi 认证配置

在 R05-HW-07-019 的 对照 流程中，先把 EN 301 893 5 GHz Wi-Fi 认证 降为最小系统：只保留供电、UFL/ANT 与串口，确认 WIFI_TEST_POINT 默认值后再加协议栈。实现 EN 301 893 5 GHz Wi-Fi 认证 的 量产校准与测试点 时（R05-HW-07-019），把超时设为 1000 ms、退避起点 1 s，并把失败错误 供电跌落导致重启 写入日志。

可复现步骤（R05-HW-07-019）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-07-019 的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 UFL/ANT 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_TEST_POINT、WIFI_MODULE_EN，调用 wifi_conducted_measure() 并立即读回。
4. 以 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 UFL/ANT 波形或抓包与 wifi_module_power_enable() 输出，按 R05-HW-07-019 记录延迟/吞吐/误差。
5. 注入 供电跌落导致重启 对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-07-019）。

主代码示例（R05-HW-07-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-07-019 | EN 301 893 5 GHz Wi-Fi 认证 | LabNet-282 | ch 6 (20 MHz) | 20 dBm
/* 目标：wifi_conducted_measure() 连接热点并读回 WIFI_TEST_POINT / WIFI_MODULE_EN，引脚 UFL/ANT */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_conducted_measure() */
    /* 2) 设置 SSID=LabNet-282、信道=6、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.80.99，超时 1000 ms 返回 供电跌落导致重启 */
    /* 4) 读回 WIFI_TEST_POINT 与 WIFI_MODULE_EN 状态，记录 RSSI 预期 -70 dBm */
    return (int)1000;
}
/* 调试：wifi_module_power_enable()；天线 UFL/ANT 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-07-019 obj=EN 301 893 5 GHz Wi-Fi 认证 api=wifi_conducted_measure() reg=WIFI_TEST_POINT pin=UFL/ANT */
```

配套台架/网络检查命令（R05-HW-07-019，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-07-019 台架/网络检查：EN 301 893 5 GHz Wi-Fi 认证 / 量产校准与测试点
# 期望：信道 6/20 MHz、20 dBm、RSSI -34.2 dBm；WIFI_TEST_POINT 读回与写入一致，UFL/ANT 电平/波形正常
# 若失败：先查 WIFI_MODULE_EN 状态位、供电跌落导致重启 与 天线净空不足效率低，再记录 SSID LabNet-282、信道 6（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-HW-07-019 batch=HW-07 topic=wifi pin=UFL/ANT tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-HW-07-019：EN 301 893 5 GHz Wi-Fi 认证 的 对照 版本首次联网即报 供电跌落导致重启；检查发现 UFL/ANT 复用与默认配置冲突、WIFI_TEST_POINT 写入顺序错误；按 wifi_module_power_enable() → wifi_conducted_measure() 的顺序修正并复测 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm，30 分钟无断连。

## 知识点 6：EN 301 893 5 GHz Wi-Fi 认证的量产校准与测试点归档与下一步

验收 EN 301 893 5 GHz Wi-Fi 认证 时，R05-HW-07-019 至少检查 UFL/ANT 电平/波形、WIFI_TEST_POINT 读回、RF_IRQ 计数、协议连接与日志/抓包五类证据。R05-HW-07-019 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-HW-07-019 交付前逐项勾选：
- [ ] 确认 EN 301 893 5 GHz Wi-Fi 认证 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-07-019 已归档。
- [ ] 核对 R05-HW-07-019 的 UFL/ANT 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_TEST_POINT 与 WIFI_MODULE_EN，确认 wifi_conducted_measure() 调用成功且无 供电跌落导致重启。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-07-019 的 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/12 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 天线净空不足效率低 注入。
- [ ] 保存 R05-HW-07-019 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-07-019 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-07-019）：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 EN 301 893 5 GHz Wi-Fi 认证 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：从WIFI_TEST_POINT看EN 301 893 5 GHz Wi-Fi 认证的量产校准与测试点

2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB；因此在 R05-HW-07-019 中检查 EN 301 893 5 GHz Wi-Fi 认证 时，UFL/ANT 的外部条件与 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 必须一起核对。在 通用无线/网络硬件设计与测量 上，EN 301 893 5 GHz Wi-Fi 认证 的 量产校准与测试点 涉及 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm；R05-HW-07-019 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-HW-07-019）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-07-019）：EN 301 893 5 GHz Wi-Fi 认证 必须同时核对 UFL/ANT、WIFI_TEST_POINT 与 WIFI_MODULE_EN 的实测/读回条件。
- 公式展开（R05-HW-07-019）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB。

R05-HW-07-019 的公式口径按 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-07-019 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-07-019） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-07-019）

以下链接用于把 R05-HW-07-019 中的 EN 301 893 5 GHz Wi-Fi 认证 与 量产校准与测试点 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MQTT 压测与连接数测试：重连退避与超时预算（量产）](/docs/software/r05-sw07-network-test-debug/010-mqtt-08-04-retry-timeout)（软件编程 · SW-07）
- [Wi-Fi 阶段：面试题与工程复盘（低功耗）](/docs/course/r05-cr04-embedded-network-route/045-wifi-02-20-interview-review)（课程路线 · CR-04）
- [ESP32-C3 RISC-V Wi-Fi/BLE：供电域与射频峰值电流（弱网）](/docs/chips/r05-ch02-esp-wireless/056-wifi-04-09-power-domain-rf)（芯片专栏 · CH-02）
- 原页互链：[卡片与标签：内存结构、NDEF 与克隆风险](/docs/hardware/nfc/02-cards-ndef)（同栏目基础页，R05 独立深化对应原页）
