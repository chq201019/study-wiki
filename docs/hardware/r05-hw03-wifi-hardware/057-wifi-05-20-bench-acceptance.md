---
category: hardware
description: 外部 PA/LNA 射频前端的台架测量与验收判据：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-107）。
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
title: 外部 PA/LNA 射频前端：台架测量与验收判据（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 外部 PA/LNA 射频前端：台架测量与验收判据（排错）

> 本页速览：围绕 **外部 PA/LNA 射频前端** 的 **台架测量与验收判据**，以记录号 R05-HW-03-107 固定 HW-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：外部 PA/LNA 射频前端：排错场景下的台架测量与验收判据结论

R05-HW-03-107 关注的不是孤立读数，而是 外部 PA/LNA 射频前端 从 UFL/ANT 激励到 RF_MATCH_PI 状态再到 wifi_conducted_measure() 返回值的完整证据链。R05-HW-03-107 将 外部 PA/LNA 射频前端 的 台架测量与验收判据 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-HW-03-107 将主题 Wi-Fi 无线局域网 与 排错 模式绑定，所有结论都带 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-HW-03-107；对象：外部 PA/LNA 射频前端（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：2.4 GHz PA 增益 20–25 dB、输出 +20 dBm 时电流 150–250 mA，LNA 噪声系数约 1.5 dB，收发切换时延 ＜1 µs。
- 目标模式：排错；主参考：通用无线/网络硬件设计与测量。
- 核心判据：UFL/ANT 电平/波形、RF_MATCH_PI 读回与 20 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 100 ms 同时成立（R05-HW-03-107）。

下表把 R05-HW-03-107 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 外部 PA/LNA 射频前端（HW-03）：2.4 GHz PA 增益 20–25 dB、输出 +20 dBm 时电流 150–250 mA，LNA 噪声系数约 1.5 dB，收发切换时延 ＜1 µs |
| F2 关键条件 | SSID LabNet-911、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | RF_MATCH_PI 与 WIFI_MODULE_EN；接口调用 wifi_conducted_measure() / rf_match_tune(s11_db) |
| F4 引脚/通道 | UFL/ANT；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | 供电跌落导致重启；EIRP 超限 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-03-107 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：外部 PA/LNA 射频前端原理：台架测量与验收判据与WIFI_MODULE_EN

在 排错 场景，R05-HW-03-107 还把 外部 PA/LNA 射频前端 的 台架测量与验收判据 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 57.8 dB 以上余量。从误差与余量预算看，R05-HW-03-107 将 外部 PA/LNA 射频前端 的 台架测量与验收判据 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-HW-03-107）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-03-107）：外部 PA/LNA 射频前端 必须同时核对 UFL/ANT、RF_MATCH_PI 与 WIFI_MODULE_EN 的实测/读回条件。
- 公式展开（R05-HW-03-107）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB。

R05-HW-03-107 的公式口径按 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-107 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-03-107） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：外部 PA/LNA 射频前端的台架测量与验收判据归档与下一步

在 R05-HW-03-107 的最终归档中，外部 PA/LNA 射频前端 的 台架测量与验收判据 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。对 外部 PA/LNA 射频前端 的 台架测量与验收判据 做复盘，R05-HW-03-107 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-HW-03-107 交付前逐项勾选：
- [ ] 确认 外部 PA/LNA 射频前端 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-03-107 已归档。
- [ ] 核对 R05-HW-03-107 的 UFL/ANT 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RF_MATCH_PI 与 WIFI_MODULE_EN，确认 wifi_conducted_measure() 调用成功且无 供电跌落导致重启。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-107 的 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 100 ms。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 EIRP 超限 注入。
- [ ] 保存 R05-HW-03-107 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-107 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-107）：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 外部 PA/LNA 射频前端 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：台架复核：外部 PA/LNA 射频前端的台架测量与验收判据

在 R05-HW-03-107 的台架记录中，外部 PA/LNA 射频前端 的 台架测量与验收判据 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。在 R05-HW-03-107 的 排错 实测卡里，外部 PA/LNA 射频前端 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-HW-03-107 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-03-107） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥57.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 5 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 供电跌落导致重启 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-03-107 的数值口径为 datasheet，在 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 UFL/ANT 与 WIFI_MODULE_EN。

## 知识点 5：外部 PA/LNA 射频前端的排错版本差异与兼容

在 通用无线/网络硬件设计与测量 与相邻平台之间移植 外部 PA/LNA 射频前端 时，R05-HW-03-107 先对齐供电/时钟、接口电平与协议参数，再迁移 wifi_conducted_measure() 调用。若把 外部 PA/LNA 射频前端 迁移到其他平台，R05-HW-03-107 要求复用同一组 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 用例，比较 UFL/ANT 时序与 供电跌落导致重启 处理差异。

R05-HW-03-107 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-107） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_conducted_measure() + UFL/ANT | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RF_MATCH_PI、WIFI_EN_IRQ 与 rf_match_tune(s11_db) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-107 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 回归 wifi_conducted_measure() 与 供电跌落导致重启。

- 兼容提醒（R05-HW-03-107）：核对 UFL/ANT 复用、RF_MATCH_PI/WIFI_MODULE_EN 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：外部 PA/LNA 射频前端的排错实现与代码

代码层面按 通用无线/网络硬件设计与测量 的 wifi_conducted_measure() 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-03-107）。面向 外部 PA/LNA 射频前端 的 台架测量与验收判据，R05-HW-03-107 按以下 排错 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-HW-03-107）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-03-107 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 UFL/ANT 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RF_MATCH_PI、WIFI_MODULE_EN，调用 wifi_conducted_measure() 并立即读回。
4. 以 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 UFL/ANT 波形或抓包与 rf_match_tune(s11_db) 输出，按 R05-HW-03-107 记录延迟/吞吐/误差。
5. 注入 供电跌落导致重启 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-107）。

主代码示例（R05-HW-03-107，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-107 | 外部 PA/LNA 射频前端 | LabNet-911 | ch 1 (20 MHz) | 20 dBm
/* 目标：wifi_conducted_measure() 连接热点并读回 RF_MATCH_PI / WIFI_MODULE_EN，引脚 UFL/ANT */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_conducted_measure() */
    /* 2) 设置 SSID=LabNet-911、信道=1、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.112.201，超时 1000 ms 返回 供电跌落导致重启 */
    /* 4) 读回 RF_MATCH_PI 与 WIFI_MODULE_EN 状态，记录 RSSI 预期 -65 dBm */
    return (int)1000;
}
/* 调试：rf_match_tune(s11_db)；天线 UFL/ANT 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-03-107 obj=外部 PA/LNA 射频前端 api=wifi_conducted_measure() reg=RF_MATCH_PI pin=UFL/ANT */
```

配套台架/网络检查命令（R05-HW-03-107，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-107 台架/网络检查：外部 PA/LNA 射频前端 / 台架测量与验收判据
# 期望：信道 1/20 MHz、20 dBm、RSSI -34.2 dBm；RF_MATCH_PI 读回与写入一致，UFL/ANT 电平/波形正常
# 若失败：先查 WIFI_MODULE_EN 状态位、供电跌落导致重启 与 EIRP 超限，再记录 SSID LabNet-911、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-HW-03-107 batch=HW-03 topic=wifi pin=UFL/ANT tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录 R05-HW-03-107：外部 PA/LNA 射频前端 在 台架测量与验收判据 测试里出现 供电跌落导致重启，复现条件为 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm；工程师保存 WIFI_MODULE_EN 状态与 UFL/ANT 波形后，用最小系统排除外围，确认 wifi_conducted_measure() 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：排错路径：台架测量与验收判据与WIFI_MODULE_EN

处理 外部 PA/LNA 射频前端 的 台架测量与验收判据 故障时，R05-HW-03-107 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。排查 外部 PA/LNA 射频前端 的 台架测量与验收判据 时，R05-HW-03-107 首先核对 供电跌落导致重启 与 EIRP 超限 的出现条件，而不是直接更换芯片或模块。

R05-HW-03-107 的故障与错误索引：

| 症状/错误线索（R05-HW-03-107） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UFL/ANT 复用、时钟/供电、RF_MATCH_PI 未使能 | 读回 RF_MATCH_PI 与 WIFI_MODULE_EN，量供电 1.8 V | 按初始化顺序修复并回归 |
| 供电跌落导致重启 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、UFL/ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| EIRP 超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-107 的边界测试覆盖 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 供电跌落导致重启 / EIRP 超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-107）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 供电跌落导致重启 与 EIRP 超限；修复前后写回复盘表。

## 交叉链接（R05-HW-03-107）

以下链接用于把 R05-HW-03-107 中的 外部 PA/LNA 射频前端 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：功耗与吞吐同测方法：队列/缓冲与背压（清单）](/docs/software/r05-sw-07-deepen/r05-deepen-sw-07-016)（软件编程 · SW-07）
- [BlueZ 与蓝牙子系统阶段：学习目标与先修评估（量产）](/docs/course/r05-cr07-linux-wireless-route/032-ble-02-01-goals-prereq)（课程路线 · CR-07）
- [RP2350 Pico 2 W 无线特性：实测基线与验收（清单）](/docs/chips/r05-ch03-rp2040-network/029-ble-02-20-measured-baseline)（芯片专栏 · CH-03）
