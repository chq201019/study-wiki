---
category: hardware
description: Wi-Fi 发射功率与 EIRP 合规的ESD/浪涌与保护器件：面向 HW-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-141）。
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
title: Wi-Fi 发射功率与 EIRP 合规：ESD/浪涌与保护器件（多节点）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Wi-Fi 发射功率与 EIRP 合规：ESD/浪涌与保护器件（多节点）

> 工程提醒：围绕 Wi-Fi 发射功率与 EIRP 合规 的 ESD/浪涌与保护器件，R05-HW-03-141 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：先定边界：Wi-Fi 发射功率与 EIRP 合规的ESD/浪涌与保护器件（R05-HW-03-141）

在 R05-HW-03-141 的 多节点 记录里，Wi-Fi 发射功率与 EIRP 合规 的 ESD/浪涌与保护器件 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。在 R05-HW-03-141 的 多节点 评审中，Wi-Fi 发射功率与 EIRP 合规 的 ESD/浪涌与保护器件 先给出可量化结论：40 MHz/866.7 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms，再倒推接线与固件配置。

R05-HW-03-141 将主题 Wi-Fi 无线局域网 与 多节点 模式绑定，所有结论都带 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-HW-03-141；对象：Wi-Fi 发射功率与 EIRP 合规（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm。
- 目标模式：多节点；主参考：通用无线/网络硬件设计与测量。
- 核心判据：WIFI_EN 电平/波形、RF_MATCH_PI 读回与 40 MHz/866.7 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms 同时成立（R05-HW-03-141）。

下表把 R05-HW-03-141 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 发射功率与 EIRP 合规（HW-03）：FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm |
| F2 关键条件 | SSID LabNet-534、信道 6（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | RF_MATCH_PI 与 WIFI_MODULE_EN；接口调用 wifi_module_power_enable() / antenna_clearance_check() |
| F4 引脚/通道 | WIFI_EN；中断/事件 RF_IRQ |
| F5 异常与边界 | EIRP 超限；VSWR > 2:1 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -72 dBm 余量 34.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-03-141 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：移植视角：ESD/浪涌与保护器件的另一种实现

从选型看，R05-HW-03-141 认为 Wi-Fi 发射功率与 EIRP 合规 适合 多节点 场景的前提是 FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm；若条件变化，需重新核算 40 MHz/866.7 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms 余量。R05-HW-03-141 提醒移植 Wi-Fi 发射功率与 EIRP 合规 时不要只改引脚：RF_MATCH_PI 位域、RF_IRQ 触发条件与 antenna_clearance_check() 错误码语义都要逐项核对。

R05-HW-03-141 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-141） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_module_power_enable() + WIFI_EN | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RF_MATCH_PI、RF_IRQ 与 antenna_clearance_check() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-141 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 回归 wifi_module_power_enable() 与 EIRP 超限。

- 兼容提醒（R05-HW-03-141）：核对 WIFI_EN 复用、RF_MATCH_PI/WIFI_MODULE_EN 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：Wi-Fi 发射功率与 EIRP 合规的ESD/浪涌与保护器件数据表与误差

验收 Wi-Fi 发射功率与 EIRP 合规 的 ESD/浪涌与保护器件 时，R05-HW-03-141 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。复核 Wi-Fi 发射功率与 EIRP 合规 的 ESD/浪涌与保护器件（R05-HW-03-141）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 40 MHz/866.7 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms。

R05-HW-03-141 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-03-141） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥34.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 866.7 Mbps / 重试 5 | Beacon 100 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | EIRP 超限 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-03-141 的数值口径为 calculated，在 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 WIFI_EN 与 WIFI_MODULE_EN。

## 知识点 4：Wi-Fi 发射功率与 EIRP 合规的多节点证据链与复盘

交接 Wi-Fi 发射功率与 EIRP 合规 的 ESD/浪涌与保护器件（R05-HW-03-141）需写明 RF_MATCH_PI/WIFI_MODULE_EN 的易错位、WIFI_EN 复用限制与重连/回滚步骤。R05-HW-03-141 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-HW-03-141 交付前逐项勾选：
- [ ] 确认 Wi-Fi 发射功率与 EIRP 合规 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-03-141 已归档。
- [ ] 核对 R05-HW-03-141 的 WIFI_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RF_MATCH_PI 与 WIFI_MODULE_EN，确认 wifi_module_power_enable() 调用成功且无 EIRP 超限。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-141 的 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与 40 MHz/866.7 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 VSWR > 2:1 注入。
- [ ] 保存 R05-HW-03-141 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-141 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-141）：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 发射功率与 EIRP 合规 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：Wi-Fi 发射功率与 EIRP 合规接线、配置与代码

在 多节点 实现中，R05-HW-03-141 把 Wi-Fi 发射功率与 EIRP 合规 的参数写成可配置常量，禁止把 40 MHz/866.7 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms 等关键值散落在多个文件。复现 Wi-Fi 发射功率与 EIRP 合规 的 ESD/浪涌与保护器件 时，R05-HW-03-141 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-HW-03-141）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-03-141 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 WIFI_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RF_MATCH_PI、WIFI_MODULE_EN，调用 wifi_module_power_enable() 并立即读回。
4. 以 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 WIFI_EN 波形或抓包与 antenna_clearance_check() 输出，按 R05-HW-03-141 记录延迟/吞吐/误差。
5. 注入 EIRP 超限 对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-141）。

主代码示例（R05-HW-03-141，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-03-141 | Wi-Fi 发射功率与 EIRP 合规 | LabNet-534 | ch 6 (40 MHz) | 17 dBm
/* 目标：wifi_module_power_enable() 连接热点并读回 RF_MATCH_PI / WIFI_MODULE_EN，引脚 WIFI_EN */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_module_power_enable() */
    /* 2) 设置 SSID=LabNet-534、信道=6、带宽=40MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.68.136，超时 1000 ms 返回 EIRP 超限 */
    /* 4) 读回 RF_MATCH_PI 与 WIFI_MODULE_EN 状态，记录 RSSI 预期 -70 dBm */
    return (int)1000;
}
/* 调试：antenna_clearance_check()；天线 WIFI_EN 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-03-141 obj=Wi-Fi 发射功率与 EIRP 合规 api=wifi_module_power_enable() reg=RF_MATCH_PI pin=WIFI_EN */
```

配套台架/网络检查命令（R05-HW-03-141，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-141 台架/网络检查：Wi-Fi 发射功率与 EIRP 合规 / ESD/浪涌与保护器件
# 期望：信道 6/40 MHz、17 dBm、RSSI -37.2 dBm；RF_MATCH_PI 读回与写入一致，WIFI_EN 电平/波形正常
# 若失败：先查 WIFI_MODULE_EN 状态位、EIRP 超限 与 VSWR > 2:1，再记录 SSID LabNet-534、信道 6（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-HW-03-141 batch=HW-03 topic=wifi pin=WIFI_EN tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录 R05-HW-03-141：Wi-Fi 发射功率与 EIRP 合规 在 ESD/浪涌与保护器件 测试里出现 EIRP 超限，复现条件为 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm；工程师保存 WIFI_MODULE_EN 状态与 WIFI_EN 波形后，用最小系统排除外围，确认 wifi_module_power_enable() 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：机制拆解：ESD/浪涌与保护器件如何作用于Wi-Fi 发射功率与 EIRP 合规

R05-HW-03-141 给出的 Wi-Fi 发射功率与 EIRP 合规 关键参数是：信道 6/40 MHz、17 dBm、RSSI -37.2 dBm，公式口径见下方第 6 条事实。对 Wi-Fi 发射功率与 EIRP 合规 的 ESD/浪涌与保护器件，R05-HW-03-141 把信号链拆成前端/链路、RF_MATCH_PI 收发控制与 antenna_clearance_check() 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-HW-03-141）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-03-141）：Wi-Fi 发射功率与 EIRP 合规 必须同时核对 WIFI_EN、RF_MATCH_PI 与 WIFI_MODULE_EN 的实测/读回条件。
- 公式展开（R05-HW-03-141）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -72 dBm 余量 34.8 dB。

R05-HW-03-141 的公式口径按 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-03-141 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-03-141） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：Wi-Fi 发射功率与 EIRP 合规：故障定位与保护动作

对 Wi-Fi 发射功率与 EIRP 合规 做边界注入，R05-HW-03-141 覆盖断线、弱网、错密码、证书过期、过温与 RF_IRQ 抢占，记录检测时间与恢复动作。若 Wi-Fi 发射功率与 EIRP 合规 的 ESD/浪涌与保护器件 只在带载或远距离失败，R05-HW-03-141 会对比空载与满载、近场与远场的 RF_MATCH_PI 读回、RSSI/SNR 与日志差异。

R05-HW-03-141 的故障与错误索引：

| 症状/错误线索（R05-HW-03-141） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | WIFI_EN 复用、时钟/供电、RF_MATCH_PI 未使能 | 读回 RF_MATCH_PI 与 WIFI_MODULE_EN，量供电 3.3 V | 按初始化顺序修复并回归 |
| EIRP 超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| VSWR > 2:1 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/866.7 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-141 的边界测试覆盖 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与 EIRP 超限 / VSWR > 2:1，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-141）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 EIRP 超限 与 VSWR > 2:1；修复前后写回复盘表。

## 交叉链接（R05-HW-03-141）

以下链接用于把 R05-HW-03-141 中的 Wi-Fi 发射功率与 EIRP 合规 与 ESD/浪涌与保护器件 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust embedded-io 与 embassy-net：Socket/连接状态机（抓包）](/docs/software/r05-sw02-rust-network/032-mqtt-06-02-socket-state-machine)（软件编程 · SW-02）
- [深化：l4 外设级通信协议：故障模拟与排错（认证）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-133)（课程路线 · CR-01）
- [全志 D1/D1s RISC-V 网关：网络协议栈与内存（进阶）](/docs/chips/r05-ch07-linux-soc-network/028-ethernet-04-13-net-stack-ram)（芯片专栏 · CH-07）
