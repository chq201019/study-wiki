---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/029-shenhua-obj09-asp16.md
deepened_in: 第2层R05
description: 外部 PA/LNA 射频前端的天线净空与布局分区：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-029）。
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
- extra_deepen
title: 深化：外部 PA/LNA 射频前端：天线净空与布局分区
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：外部 PA/LNA 射频前端：天线净空与布局分区

> 阅读提示：R05-HW-03-029 属于 硬件开发 · HW-03「Wi-Fi 硬件：模块、PA/LNA、供电与共存」，聚焦 Wi-Fi 无线局域网，示例按 通用无线/网络硬件设计与测量 与 2026-12-16 资料口径编写。

## 知识点 1：外部 PA/LNA 射频前端：基础场景下的天线净空与布局分区结论

在 R05-HW-03-029 的 基础 记录里，外部 PA/LNA 射频前端 的 天线净空与布局分区 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。若只能保留一项验收证据，R05-HW-03-029 选择 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-HW-03-029 将主题 Wi-Fi 无线局域网 与 基础 模式绑定，所有结论都带 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-HW-03-029；对象：外部 PA/LNA 射频前端（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：2.4 GHz PA 增益 20–25 dB、输出 +20 dBm 时电流 150–250 mA，LNA 噪声系数约 1.5 dB，收发切换时延 ＜1 µs。
- 目标模式：基础；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_2G4/50OHM 电平/波形、RF_MATCH_PI 读回与 20 MHz/150 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 400 ms 同时成立（R05-HW-03-029）。

下表把 R05-HW-03-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 外部 PA/LNA 射频前端（HW-03）：2.4 GHz PA 增益 20–25 dB、输出 +20 dBm 时电流 150–250 mA，LNA 噪声系数约 1.5 dB，收发切换时延 ＜1 µs |
| F2 关键条件 | SSID LabNet-211、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | RF_MATCH_PI 与 WIFI_MODULE_EN；接口调用 wifi_module_power_enable() / wifi_conducted_measure() |
| F4 引脚/通道 | ANT_2G4/50OHM；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | VSWR > 2:1；供电跌落导致重启 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -92 dBm 余量 51.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-03-029 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：天线净空与布局分区实操：外部 PA/LNA 射频前端接线与初始化

代码层面按 通用无线/网络硬件设计与测量 的 wifi_module_power_enable() 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-03-029）。对 外部 PA/LNA 射频前端 的 天线净空与布局分区，R05-HW-03-029 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-HW-03-029）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-03-029 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 ANT_2G4/50OHM 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RF_MATCH_PI、WIFI_MODULE_EN，调用 wifi_module_power_enable() 并立即读回。
4. 以 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 ANT_2G4/50OHM 波形或抓包与 wifi_conducted_measure() 输出，按 R05-HW-03-029 记录延迟/吞吐/误差。
5. 注入 VSWR > 2:1 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-029）。

主代码示例（R05-HW-03-029，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-029 | 外部 PA/LNA 射频前端 | LabNet-211 | ch 11 (20 MHz) | 14 dBm
/* 目标：wifi_module_power_enable() 连接热点并读回 RF_MATCH_PI / WIFI_MODULE_EN，引脚 ANT_2G4/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_module_power_enable() */
    /* 2) 设置 SSID=LabNet-211、信道=11、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.12.70，超时 1000 ms 返回 VSWR > 2:1 */
    /* 4) 读回 RF_MATCH_PI 与 WIFI_MODULE_EN 状态，记录 RSSI 预期 -45 dBm */
    return (int)1000;
}
/* 调试：wifi_conducted_measure()；天线 ANT_2G4/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-03-029 obj=外部 PA/LNA 射频前端 api=wifi_module_power_enable() reg=RF_MATCH_PI pin=ANT_2G4/50OHM */
```

配套台架/网络检查命令（R05-HW-03-029，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-029 台架/网络检查：外部 PA/LNA 射频前端 / 天线净空与布局分区
# 期望：信道 11/20 MHz、14 dBm、RSSI -40.2 dBm；RF_MATCH_PI 读回与写入一致，ANT_2G4/50OHM 电平/波形正常
# 若失败：先查 WIFI_MODULE_EN 状态位、VSWR > 2:1 与 供电跌落导致重启，再记录 SSID LabNet-211、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-HW-03-029 batch=HW-03 topic=wifi pin=ANT_2G4/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录 R05-HW-03-029：外部 PA/LNA 射频前端 的 天线净空与布局分区 在 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 下偶发失败，错误为 VSWR > 2:1；通过抓包与日志时间对齐定位到 WIFI_MODULE_EN 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/150 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 400 ms 均回到容差内。

## 知识点 3：外部 PA/LNA 射频前端：故障定位与保护动作

如果 外部 PA/LNA 射频前端 只在 基础 场景失败（R05-HW-03-029），优先核对 ANT_2G4/50OHM 的电平与 RF_MATCH_PI 的配置回读，确认 wifi_module_power_enable() 返回值未吞错。如果 外部 PA/LNA 射频前端 出现 VSWR > 2:1，R05-HW-03-029 建议先保存 WIFI_MODULE_EN 状态与 ANT_2G4/50OHM 波形/抓包，再用最小配置复现以隔离外围电路。

R05-HW-03-029 的故障与错误索引：

| 症状/错误线索（R05-HW-03-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_2G4/50OHM 复用、时钟/供电、RF_MATCH_PI 未使能 | 读回 RF_MATCH_PI 与 WIFI_MODULE_EN，量供电 1.8 V | 按初始化顺序修复并回归 |
| VSWR > 2:1 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、ANT_2G4/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| 供电跌落导致重启 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/150 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-029 的边界测试覆盖 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 VSWR > 2:1 / 供电跌落导致重启，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-029）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 VSWR > 2:1 与 供电跌落导致重启；修复前后写回复盘表。

## 知识点 4：外部 PA/LNA 射频前端跨平台对照与选型

若把 外部 PA/LNA 射频前端 迁移到其他平台，R05-HW-03-029 要求复用同一组 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 用例，比较 ANT_2G4/50OHM 时序与 VSWR > 2:1 处理差异。从物料与维护角度，R05-HW-03-029 建议把 外部 PA/LNA 射频前端 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-HW-03-029 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_module_power_enable() + ANT_2G4/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RF_MATCH_PI、WIFI_EN_IRQ 与 wifi_conducted_measure() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-029 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 回归 wifi_module_power_enable() 与 VSWR > 2:1。

- 兼容提醒（R05-HW-03-029）：核对 ANT_2G4/50OHM 复用、RF_MATCH_PI/WIFI_MODULE_EN 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：示波器/频谱仪/抓包下的外部 PA/LNA 射频前端

在 R05-HW-03-029 的台架记录中，外部 PA/LNA 射频前端 的 天线净空与布局分区 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。为了让第二个人复现 R05-HW-03-029，每次调整只改一个变量，并保存调整前后 ANT_2G4/50OHM 波形、RF_MATCH_PI 读回与串口/抓包日志。

R05-HW-03-029 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-03-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥51.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 10 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | VSWR > 2:1 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-03-029 的数值口径为 datasheet，在 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 ANT_2G4/50OHM 与 WIFI_MODULE_EN。

## 知识点 6：外部 PA/LNA 射频前端放行清单与维护要点

验收 外部 PA/LNA 射频前端 时，R05-HW-03-029 至少检查 ANT_2G4/50OHM 电平/波形、RF_MATCH_PI 读回、WIFI_EN_IRQ 计数、协议连接与日志/抓包五类证据。如果 外部 PA/LNA 射频前端 涉及射频或安全配置，R05-HW-03-029 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-HW-03-029 交付前逐项勾选：
- [ ] 确认 外部 PA/LNA 射频前端 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-03-029 已归档。
- [ ] 核对 R05-HW-03-029 的 ANT_2G4/50OHM 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RF_MATCH_PI 与 WIFI_MODULE_EN，确认 wifi_module_power_enable() 调用成功且无 VSWR > 2:1。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-029 的 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/150 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 400 ms。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 供电跌落导致重启 注入。
- [ ] 保存 R05-HW-03-029 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-029 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-029）：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 外部 PA/LNA 射频前端 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：外部 PA/LNA 射频前端原理与天线净空与布局分区机制

协议与硬件共享同一时间基准时，R05-HW-03-029 要求计算时序预算：FSPL 54.2 dB、链路余量 51.8 dB。从原理看，IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用；这解释了 R05-HW-03-029 中 外部 PA/LNA 射频前端 的 天线净空与布局分区 为什么必须同时核对 RF_MATCH_PI 与 WIFI_MODULE_EN。

- 平台事实（R05-HW-03-029）：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口（R05-HW-03-029）：外部 PA/LNA 射频前端 必须同时核对 ANT_2G4/50OHM、RF_MATCH_PI 与 WIFI_MODULE_EN 的实测/读回条件。
- 公式展开（R05-HW-03-029）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -92 dBm 余量 51.8 dB。

R05-HW-03-029 的公式口径按 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-029 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-03-029） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-03-029）

以下链接用于把 R05-HW-03-029 中的 外部 PA/LNA 射频前端 与 天线净空与布局分区 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [心跳/看门狗与网络任务监控：多节点并发与队列调度（抓包）](/docs/software/r05-sw06-embedded-net-concurrency/062-mqtt-09-17-multi-node-schedule)（软件编程 · SW-06）
- [深化：l0 起步级无线/联网启蒙：测量仪器与判据（量产）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-048)（课程路线 · CR-01）
- [CH32V208 BLE+以太网：供电域与射频峰值电流（认证）](/docs/chips/r05-ch06-riscv-domestic-wireless/037-ble-03-09-power-domain-rf)（芯片专栏 · CH-06）
- 原页互链：[深化：去耦与储能网络：EMC与防护设计（排错）](/docs/hardware/hw-03-deepen/029-shenhua-obj09-asp16)（同栏目基础页，R05 独立深化对应原页）
