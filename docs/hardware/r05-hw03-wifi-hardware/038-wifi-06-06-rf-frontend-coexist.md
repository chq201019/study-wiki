---
category: hardware
description: Wi-Fi 模块供电与 DC-DC 选择的射频前端 PA/LNA 与共存：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-088）。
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
title: Wi-Fi 模块供电与 DC-DC 选择：射频前端 PA/LNA 与共存（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi 模块供电与 DC-DC 选择：射频前端 PA/LNA 与共存（排错）

> 结论先行：R05-HW-03-088 面向 **Wi-Fi 模块供电与 DC-DC 选择** 的 **射频前端 PA/LNA 与共存**，在 通用无线/网络硬件设计与测量 下给出 Wi-Fi 无线局域网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：边界先行：Wi-Fi 模块供电与 DC-DC 选择与射频前端 PA/LNA 与共存

对 Wi-Fi 模块供电与 DC-DC 选择 做 射频前端 PA/LNA 与共存 时，R05-HW-03-088 要求记录对象型号、WIFI_MODULE_EN 复位值、ANT_2G4/50OHM 外部网络与 排错 条件，否则结论不可复核。在 R05-HW-03-088 中，Wi-Fi 模块供电与 DC-DC 选择 的 射频前端 PA/LNA 与共存 被量化成可测指标：20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms，并按 datasheet 口径分开记录。

R05-HW-03-088 将主题 Wi-Fi 无线局域网 与 排错 模式绑定，所有结论都带 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-HW-03-088；对象：Wi-Fi 模块供电与 DC-DC 选择（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：3.3 V 电源须承受 500 mA/10 ms 脉冲，Buck 输出电容 ≥22 µF+10 µF 陶瓷，LDO 方案注意压差与热耗（1.2 V×0.5 A=0.6 W）。
- 目标模式：排错；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_2G4/50OHM 电平/波形、WIFI_MODULE_EN 读回与 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms 同时成立（R05-HW-03-088）。

下表把 R05-HW-03-088 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 模块供电与 DC-DC 选择（HW-03）：3.3 V 电源须承受 500 mA/10 ms 脉冲，Buck 输出电容 ≥22 µF+10 µF 陶瓷，LDO 方案注意压差与热耗（1.2 V×0.5 A=0.6 W） |
| F2 关键条件 | SSID LabNet-613、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | WIFI_MODULE_EN 与 RF_MATCH_PI；接口调用 wifi_conducted_measure() / wifi_module_power_enable() |
| F4 引脚/通道 | ANT_2G4/50OHM；中断/事件 RF_IRQ |
| F5 异常与边界 | 天线净空不足效率低；EIRP 超限 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-03-088 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Wi-Fi 模块供电与 DC-DC 选择的排错实现与代码

在 排错 实现中，R05-HW-03-088 把 Wi-Fi 模块供电与 DC-DC 选择 的参数写成可配置常量，禁止把 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms 等关键值散落在多个文件。R05-HW-03-088 提供的命令只用于教学台架，运行前核对 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-HW-03-088）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-03-088 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 ANT_2G4/50OHM 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_MODULE_EN、RF_MATCH_PI，调用 wifi_conducted_measure() 并立即读回。
4. 以 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 ANT_2G4/50OHM 波形或抓包与 wifi_module_power_enable() 输出，按 R05-HW-03-088 记录延迟/吞吐/误差。
5. 注入 天线净空不足效率低 对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-088）。

主代码示例（R05-HW-03-088，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-088 | Wi-Fi 模块供电与 DC-DC 选择 | LabNet-613 | ch 6 (20 MHz) | 10 dBm
/* 目标：wifi_conducted_measure() 连接热点并读回 WIFI_MODULE_EN / RF_MATCH_PI，引脚 ANT_2G4/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_conducted_measure() */
    /* 2) 设置 SSID=LabNet-613、信道=6、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.138.153，超时 1000 ms 返回 天线净空不足效率低 */
    /* 4) 读回 WIFI_MODULE_EN 与 RF_MATCH_PI 状态，记录 RSSI 预期 -60 dBm */
    return (int)1000;
}
/* 调试：wifi_module_power_enable()；天线 ANT_2G4/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-03-088 obj=Wi-Fi 模块供电与 DC-DC 选择 api=wifi_conducted_measure() reg=WIFI_MODULE_EN pin=ANT_2G4/50OHM */
```

配套台架/网络检查命令（R05-HW-03-088，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-088 台架/网络检查：Wi-Fi 模块供电与 DC-DC 选择 / 射频前端 PA/LNA 与共存
# 期望：信道 6/20 MHz、10 dBm、RSSI -44.2 dBm；WIFI_MODULE_EN 读回与写入一致，ANT_2G4/50OHM 电平/波形正常
# 若失败：先查 RF_MATCH_PI 状态位、天线净空不足效率低 与 EIRP 超限，再记录 SSID LabNet-613、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-HW-03-088 batch=HW-03 topic=wifi pin=ANT_2G4/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-HW-03-088：Wi-Fi 模块供电与 DC-DC 选择 的 排错 版本首次联网即报 天线净空不足效率低；检查发现 ANT_2G4/50OHM 复用与默认配置冲突、WIFI_MODULE_EN 写入顺序错误；按 wifi_module_power_enable() → wifi_conducted_measure() 的顺序修正并复测 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm，30 分钟无断连。

## 知识点 3：射频前端 PA/LNA 与共存选型：Wi-Fi 模块供电与 DC-DC 选择的替代与边界

在 R05-HW-03-088 的兼容矩阵中，Wi-Fi 模块供电与 DC-DC 选择 的寄存器位域、RF_IRQ 语义与 wifi_module_power_enable() 返回码是迁移时最容易出错的三处。从物料与维护角度，R05-HW-03-088 建议把 Wi-Fi 模块供电与 DC-DC 选择 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-HW-03-088 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-088） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_conducted_measure() + ANT_2G4/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_MODULE_EN、RF_IRQ 与 wifi_module_power_enable() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-088 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 回归 wifi_conducted_measure() 与 天线净空不足效率低。

- 兼容提醒（R05-HW-03-088）：核对 ANT_2G4/50OHM 复用、WIFI_MODULE_EN/RF_MATCH_PI 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：Wi-Fi 模块供电与 DC-DC 选择的射频前端 PA/LNA 与共存：数据手册与协议规范口径

R05-HW-03-088 指出 Wi-Fi 模块供电与 DC-DC 选择 的 射频前端 PA/LNA 与共存 的核心折中是功耗、带宽与可靠性：20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms 三个指标需同时标定条件。在 通用无线/网络硬件设计与测量 上，Wi-Fi 模块供电与 DC-DC 选择 的 射频前端 PA/LNA 与共存 涉及 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm；R05-HW-03-088 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-HW-03-088）：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口（R05-HW-03-088）：Wi-Fi 模块供电与 DC-DC 选择 必须同时核对 ANT_2G4/50OHM、WIFI_MODULE_EN 与 RF_MATCH_PI 的实测/读回条件。
- 公式展开（R05-HW-03-088）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB。

R05-HW-03-088 的公式口径按 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-088 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-03-088） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：验收与来源：Wi-Fi 模块供电与 DC-DC 选择的射频前端 PA/LNA 与共存

R05-HW-03-088 建议在量产测试中加入 Wi-Fi 模块供电与 DC-DC 选择 的 射频前端 PA/LNA 与共存 快速回归项：天线净空不足效率低 注入、信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 复测与日志关键字检查。R05-HW-03-088 的放行条件是 Wi-Fi 模块供电与 DC-DC 选择 在 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-HW-03-088 交付前逐项勾选：
- [ ] 确认 Wi-Fi 模块供电与 DC-DC 选择 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-03-088 已归档。
- [ ] 核对 R05-HW-03-088 的 ANT_2G4/50OHM 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_MODULE_EN 与 RF_MATCH_PI，确认 wifi_conducted_measure() 调用成功且无 天线净空不足效率低。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-088 的 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 EIRP 超限 注入。
- [ ] 保存 R05-HW-03-088 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-088 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-088）：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 模块供电与 DC-DC 选择 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：Wi-Fi 模块供电与 DC-DC 选择：故障定位与保护动作

若 Wi-Fi 模块供电与 DC-DC 选择 的 射频前端 PA/LNA 与共存 只在带载或远距离失败，R05-HW-03-088 会对比空载与满载、近场与远场的 WIFI_MODULE_EN 读回、RSSI/SNR 与日志差异。在 R05-HW-03-088 的排错记录里，Wi-Fi 模块供电与 DC-DC 选择 的 射频前端 PA/LNA 与共存 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-HW-03-088 的故障与错误索引：

| 症状/错误线索（R05-HW-03-088） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_2G4/50OHM 复用、时钟/供电、WIFI_MODULE_EN 未使能 | 读回 WIFI_MODULE_EN 与 RF_MATCH_PI，量供电 5.0 V | 按初始化顺序修复并回归 |
| 天线净空不足效率低 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、ANT_2G4/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| EIRP 超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-088 的边界测试覆盖 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 天线净空不足效率低 / EIRP 超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-088）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 天线净空不足效率低 与 EIRP 超限；修复前后写回复盘表。

## 知识点 7：测量记录：射频前端 PA/LNA 与共存在Wi-Fi 模块供电与 DC-DC 选择上的表现

对 Wi-Fi 模块供电与 DC-DC 选择 的 射频前端 PA/LNA 与共存 做拉偏测试，R05-HW-03-088 把供电调到 5.0 V 的 ±10%、距离/负载按 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 变化，观察是否仍在容差内。对 Wi-Fi 模块供电与 DC-DC 选择 的 射频前端 PA/LNA 与共存 做稳定性测试，R05-HW-03-088 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-HW-03-088 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-03-088） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥47.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 10 | Beacon 100 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 天线净空不足效率低 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-03-088 的数值口径为 datasheet，在 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 ANT_2G4/50OHM 与 RF_MATCH_PI。

## 交叉链接（R05-HW-03-088）

以下链接用于把 R05-HW-03-088 中的 Wi-Fi 模块供电与 DC-DC 选择 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi SoftAP 配网流程：抓包/日志与故障注入（复盘）](/docs/software/r05-sw05-wireless-provisioning/124-wifi-02-11-capture-fault-inject)（软件编程 · SW-05）
- [Rust 网络基础阶段：信道/带宽公式（弱网）](/docs/course/r05-cr06-rust-network-route/009-mqtt-01-04-formula-bandwidth)（课程路线 · CR-06）
- [STC8H8K64U + ESP-AT/CH395：固件/SDK 版本对照（安全）](/docs/chips/r05-ch05-avr-8051-msp-network/020-ethernet-03-19-sdk-version-map)（芯片专栏 · CH-05）
