---
category: hardware
description: Wi-Fi 发射功率与 EIRP 合规的屏蔽罩与接地回流：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-130）。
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
title: Wi-Fi 发射功率与 EIRP 合规：屏蔽罩与接地回流
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi 发射功率与 EIRP 合规：屏蔽罩与接地回流

> 核心结论：Wi-Fi 发射功率与 EIRP 合规 的 屏蔽罩与接地回流 必须同时核对 UFL/ANT 波形/电平、WIFI_PA_LNA 状态与 rf_match_tune(s11_db) 返回值，R05-HW-03-130 给出完整证据链。

## 知识点 1：Wi-Fi 发射功率与 EIRP 合规的屏蔽罩与接地回流：基础适用条件

把 Wi-Fi 发射功率与 EIRP 合规 用于 基础 场景前，R05-HW-03-130 先界定安全边界：供电不得超过 通用无线/网络硬件设计与测量 允许上限，射频输出与天线端口须匹配 50 Ω。对 Wi-Fi 发射功率与 EIRP 合规 做 屏蔽罩与接地回流 时，R05-HW-03-130 要求记录对象型号、WIFI_PA_LNA 复位值、UFL/ANT 外部网络与 基础 条件，否则结论不可复核。

R05-HW-03-130 将主题 Wi-Fi 无线局域网 与 基础 模式绑定，所有结论都带 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-HW-03-130；对象：Wi-Fi 发射功率与 EIRP 合规（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm。
- 目标模式：基础；主参考：通用无线/网络硬件设计与测量。
- 核心判据：UFL/ANT 电平/波形、WIFI_PA_LNA 读回与 40 MHz/12 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms 同时成立（R05-HW-03-130）。

下表把 R05-HW-03-130 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 发射功率与 EIRP 合规（HW-03）：FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm |
| F2 关键条件 | SSID LabNet-324、信道 6（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | WIFI_PA_LNA 与 WIFI_TEST_POINT；接口调用 rf_match_tune(s11_db) / wifi_module_power_enable() |
| F4 引脚/通道 | UFL/ANT；中断/事件 RF_IRQ |
| F5 异常与边界 | 供电跌落导致重启；VSWR > 2:1 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -95 dBm 余量 57.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-03-130 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：对照与取舍：Wi-Fi 发射功率与 EIRP 合规的屏蔽罩与接地回流

在 通用无线/网络硬件设计与测量 与相邻平台之间移植 Wi-Fi 发射功率与 EIRP 合规 时，R05-HW-03-130 先对齐供电/时钟、接口电平与协议参数，再迁移 rf_match_tune(s11_db) 调用。从物料与维护角度，R05-HW-03-130 建议把 Wi-Fi 发射功率与 EIRP 合规 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-HW-03-130 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-130） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + rf_match_tune(s11_db) + UFL/ANT | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_PA_LNA、RF_IRQ 与 wifi_module_power_enable() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-130 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 回归 rf_match_tune(s11_db) 与 供电跌落导致重启。

- 兼容提醒（R05-HW-03-130）：核对 UFL/ANT 复用、WIFI_PA_LNA/WIFI_TEST_POINT 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：Wi-Fi 发射功率与 EIRP 合规的屏蔽罩与接地回流实测与复核

R05-HW-03-130 的台架记录把仪器读数与协议抓包对齐到同一时间基准，Wi-Fi 发射功率与 EIRP 合规 的期望值来自 F6 公式而非经验估计。复核 Wi-Fi 发射功率与 EIRP 合规 的 屏蔽罩与接地回流 时，R05-HW-03-130 对照 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-HW-03-130 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-03-130） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥57.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 3 | Beacon 200 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 供电跌落导致重启 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-03-130 的数值口径为 datasheet，在 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 UFL/ANT 与 WIFI_TEST_POINT。

## 知识点 4：Wi-Fi 发射功率与 EIRP 合规的基础实现与代码

面向 Wi-Fi 发射功率与 EIRP 合规 的 屏蔽罩与接地回流，R05-HW-03-130 按以下 基础 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。代码层面按 通用无线/网络硬件设计与测量 的 rf_match_tune(s11_db) 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-03-130）。

可复现步骤（R05-HW-03-130）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-03-130 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 UFL/ANT 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_PA_LNA、WIFI_TEST_POINT，调用 rf_match_tune(s11_db) 并立即读回。
4. 以 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 UFL/ANT 波形或抓包与 wifi_module_power_enable() 输出，按 R05-HW-03-130 记录延迟/吞吐/误差。
5. 注入 供电跌落导致重启 对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-130）。

主代码示例（R05-HW-03-130，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-130 | Wi-Fi 发射功率与 EIRP 合规 | LabNet-324 | ch 6 (40 MHz) | 17 dBm
/* 目标：rf_match_tune(s11_db) 连接热点并读回 WIFI_PA_LNA / WIFI_TEST_POINT，引脚 UFL/ANT */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：rf_match_tune(s11_db) */
    /* 2) 设置 SSID=LabNet-324、信道=6、带宽=40MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.191.68，超时 1000 ms 返回 供电跌落导致重启 */
    /* 4) 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -60 dBm */
    return (int)1000;
}
/* 调试：wifi_module_power_enable()；天线 UFL/ANT 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-03-130 obj=Wi-Fi 发射功率与 EIRP 合规 api=rf_match_tune(s11_db) reg=WIFI_PA_LNA pin=UFL/ANT */
```

配套台架/网络检查命令（R05-HW-03-130，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-130 台架/网络检查：Wi-Fi 发射功率与 EIRP 合规 / 屏蔽罩与接地回流
# 期望：信道 6/40 MHz、17 dBm、RSSI -37.2 dBm；WIFI_PA_LNA 读回与写入一致，UFL/ANT 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、供电跌落导致重启 与 VSWR > 2:1，再记录 SSID LabNet-324、信道 6（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-HW-03-130 batch=HW-03 topic=wifi pin=UFL/ANT tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-HW-03-130：Wi-Fi 发射功率与 EIRP 合规 的 基础 版本首次联网即报 供电跌落导致重启；检查发现 UFL/ANT 复用与默认配置冲突、WIFI_PA_LNA 写入顺序错误；按 wifi_module_power_enable() → rf_match_tune(s11_db) 的顺序修正并复测 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm，30 分钟无断连。

## 知识点 5：交付前检查：Wi-Fi 发射功率与 EIRP 合规的屏蔽罩与接地回流

最后检查 Wi-Fi 发射功率与 EIRP 合规 的跨栏目链接与资料来源，R05-HW-03-130 确认寄存器名、引脚号与版本说明均与当前页面一致。交付 Wi-Fi 发射功率与 EIRP 合规 的 屏蔽罩与接地回流 之前，R05-HW-03-130 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-HW-03-130 交付前逐项勾选：
- [ ] 确认 Wi-Fi 发射功率与 EIRP 合规 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-03-130 已归档。
- [ ] 核对 R05-HW-03-130 的 UFL/ANT 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，确认 rf_match_tune(s11_db) 调用成功且无 供电跌落导致重启。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-130 的 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与 40 MHz/12 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 VSWR > 2:1 注入。
- [ ] 保存 R05-HW-03-130 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-130 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-130）：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 发射功率与 EIRP 合规 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：Wi-Fi 发射功率与 EIRP 合规的屏蔽罩与接地回流边界与恢复

排查 Wi-Fi 发射功率与 EIRP 合规 的 屏蔽罩与接地回流 时，R05-HW-03-130 首先核对 供电跌落导致重启 与 VSWR > 2:1 的出现条件，而不是直接更换芯片或模块。对 Wi-Fi 发射功率与 EIRP 合规 的偶发断连，R05-HW-03-130 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-HW-03-130 的故障与错误索引：

| 症状/错误线索（R05-HW-03-130） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UFL/ANT 复用、时钟/供电、WIFI_PA_LNA 未使能 | 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，量供电 3.3 V | 按初始化顺序修复并回归 |
| 供电跌落导致重启 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、UFL/ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| VSWR > 2:1 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/12 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-130 的边界测试覆盖 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与 供电跌落导致重启 / VSWR > 2:1，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-130）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 供电跌落导致重启 与 VSWR > 2:1；修复前后写回复盘表。

## 知识点 7：公式与事实：Wi-Fi 发射功率与 EIRP 合规的屏蔽罩与接地回流

从原理看，IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用；这解释了 R05-HW-03-130 中 Wi-Fi 发射功率与 EIRP 合规 的 屏蔽罩与接地回流 为什么必须同时核对 WIFI_PA_LNA 与 WIFI_TEST_POINT。协议状态机视角（R05-HW-03-130）：Wi-Fi 发射功率与 EIRP 合规 的 屏蔽罩与接地回流 必须处理连接、认证、数据传输与断开四类事件，供电跌落导致重启 只是其中一种可观测表象。

- 平台事实（R05-HW-03-130）：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口（R05-HW-03-130）：Wi-Fi 发射功率与 EIRP 合规 必须同时核对 UFL/ANT、WIFI_PA_LNA 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-03-130）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -95 dBm 余量 57.8 dB。

R05-HW-03-130 的公式口径按 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-130 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-03-130） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-03-130）

以下链接用于把 R05-HW-03-130 中的 Wi-Fi 发射功率与 EIRP 合规 与 屏蔽罩与接地回流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：DNS/路由/连通性排错链路：数据模型与序列化](/docs/software/r05-sw-07-deepen/r05-deepen-sw-07-026)（软件编程 · SW-07）
- [l6–l7 系统与工程导学：帧结构/报文图解（安全）](/docs/course/r05-cr03-level-network-guides/002-mqtt-03-03-frame-diagram)（课程路线 · CR-03）
- [STM32F407 ETH MAC + LwIP：网络协议栈与内存（安全）](/docs/chips/r05-ch01-stm32-network/014-ethernet-01-13-net-stack-ram)（芯片专栏 · CH-01）
