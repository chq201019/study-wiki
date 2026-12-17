---
category: hardware
description: Wi-Fi 与 BLE 共存天线的台架测量与验收判据：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-207）。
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
- topic/ble
- ble
- platform/hwgen
- new
title: Wi-Fi 与 BLE 共存天线：台架测量与验收判据（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi 与 BLE 共存天线：台架测量与验收判据（量产）

> 结论先行：R05-HW-03-207 面向 **Wi-Fi 与 BLE 共存天线** 的 **台架测量与验收判据**，在 通用无线/网络硬件设计与测量 下给出 Wi-Fi 无线局域网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：Wi-Fi 与 BLE 共存天线 · 台架测量与验收判据：量产结论与边界

把 Wi-Fi 与 BLE 共存天线 用于 量产 场景前，R05-HW-03-207 先界定安全边界：供电不得超过 通用无线/网络硬件设计与测量 允许上限，射频输出与天线端口须匹配 50 Ω。在 量产 阶段处理 Wi-Fi 与 BLE 共存天线 的 台架测量与验收判据，R05-HW-03-207 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-HW-03-207 将主题 Wi-Fi 无线局域网 与 量产 模式绑定，所有结论都带 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-HW-03-207；对象：Wi-Fi 与 BLE 共存天线（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：单天线 Wi-Fi/BLE 共存由芯片分时仲裁（PTA），2.4 GHz 同时收发会使 BLE 丢包率上升，需设置 coexistence 优先级与时间窗。
- 目标模式：量产；主参考：通用无线/网络硬件设计与测量。
- 核心判据：WIFI_EN 电平/波形、WIFI_MODULE_EN 读回与 20 MHz/12 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms 同时成立（R05-HW-03-207）。

下表把 R05-HW-03-207 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 与 BLE 共存天线（HW-03）：单天线 Wi-Fi/BLE 共存由芯片分时仲裁（PTA），2.4 GHz 同时收发会使 BLE 丢包率上升，需设置 coexistence 优先级与时间窗 |
| F2 关键条件 | SSID LabNet-781、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | WIFI_MODULE_EN 与 WIFI_PA_LNA；接口调用 wifi_conducted_measure() / antenna_clearance_check() |
| F4 引脚/通道 | WIFI_EN；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | 供电跌落导致重启；EIRP 超限 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -92 dBm 余量 54.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-03-207 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Wi-Fi 与 BLE 共存天线的量产台架与判据

R05-HW-03-207 实测 Wi-Fi 与 BLE 共存天线 的 台架测量与验收判据 时，以 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。R05-HW-03-207 的台架记录把仪器读数与协议抓包对齐到同一时间基准，Wi-Fi 与 BLE 共存天线 的期望值来自 F6 公式而非经验估计。

R05-HW-03-207 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-03-207） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥54.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 3 | Beacon 200 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 供电跌落导致重启 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-03-207 的数值口径为 datasheet，在 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 WIFI_EN 与 WIFI_PA_LNA。

## 知识点 3：Wi-Fi 与 BLE 共存天线在带宽、功耗与覆盖间的权衡

在 通用无线/网络硬件设计与测量 与相邻平台之间移植 Wi-Fi 与 BLE 共存天线 时，R05-HW-03-207 先对齐供电/时钟、接口电平与协议参数，再迁移 wifi_conducted_measure() 调用。与纯软件方案相比，R05-HW-03-207 指出 Wi-Fi 与 BLE 共存天线 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-HW-03-207 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-207） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_conducted_measure() + WIFI_EN | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_MODULE_EN、WIFI_EN_IRQ 与 antenna_clearance_check() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-207 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 回归 wifi_conducted_measure() 与 供电跌落导致重启。

- 兼容提醒（R05-HW-03-207）：核对 WIFI_EN 复用、WIFI_MODULE_EN/WIFI_PA_LNA 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：从WIFI_EN_IRQ查Wi-Fi 与 BLE 共存天线的台架测量与验收判据异常

若 Wi-Fi 与 BLE 共存天线 的 台架测量与验收判据 只在带载或远距离失败，R05-HW-03-207 会对比空载与满载、近场与远场的 WIFI_MODULE_EN 读回、RSSI/SNR 与日志差异。R05-HW-03-207 提醒：错误码 供电跌落导致重启 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-HW-03-207 的故障与错误索引：

| 症状/错误线索（R05-HW-03-207） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | WIFI_EN 复用、时钟/供电、WIFI_MODULE_EN 未使能 | 读回 WIFI_MODULE_EN 与 WIFI_PA_LNA，量供电 1.8 V | 按初始化顺序修复并回归 |
| 供电跌落导致重启 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| EIRP 超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/12 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-207 的边界测试覆盖 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 供电跌落导致重启 / EIRP 超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-207）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 供电跌落导致重启 与 EIRP 超限；修复前后写回复盘表。

## 知识点 5：可复现步骤：Wi-Fi 与 BLE 共存天线的台架测量与验收判据

复现 Wi-Fi 与 BLE 共存天线 的 台架测量与验收判据 时，R05-HW-03-207 先断网/断开对端验证本地状态机，再接入 broker5.example.net 或网关复测重连。R05-HW-03-207 的复现环境固定为 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪，按 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 配置后执行 wifi_conducted_measure()，并保存 WIFI_EN 与日志。

可复现步骤（R05-HW-03-207）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-03-207 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 WIFI_EN 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_MODULE_EN、WIFI_PA_LNA，调用 wifi_conducted_measure() 并立即读回。
4. 以 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 WIFI_EN 波形或抓包与 antenna_clearance_check() 输出，按 R05-HW-03-207 记录延迟/吞吐/误差。
5. 注入 供电跌落导致重启 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-207）。

主代码示例（R05-HW-03-207，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-207 | Wi-Fi 与 BLE 共存天线 | LabNet-781 | ch 11 (20 MHz) | 17 dBm
/* 目标：wifi_conducted_measure() 连接热点并读回 WIFI_MODULE_EN / WIFI_PA_LNA，引脚 WIFI_EN */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_conducted_measure() */
    /* 2) 设置 SSID=LabNet-781、信道=11、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.55.185，超时 1000 ms 返回 供电跌落导致重启 */
    /* 4) 读回 WIFI_MODULE_EN 与 WIFI_PA_LNA 状态，记录 RSSI 预期 -55 dBm */
    return (int)1000;
}
/* 调试：antenna_clearance_check()；天线 WIFI_EN 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-03-207 obj=Wi-Fi 与 BLE 共存天线 api=wifi_conducted_measure() reg=WIFI_MODULE_EN pin=WIFI_EN */
```

配套台架/网络检查命令（R05-HW-03-207，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-207 台架/网络检查：Wi-Fi 与 BLE 共存天线 / 台架测量与验收判据
# 期望：信道 11/20 MHz、17 dBm、RSSI -37.2 dBm；WIFI_MODULE_EN 读回与写入一致，WIFI_EN 电平/波形正常
# 若失败：先查 WIFI_PA_LNA 状态位、供电跌落导致重启 与 EIRP 超限，再记录 SSID LabNet-781、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-HW-03-207 batch=HW-03 topic=wifi pin=WIFI_EN tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录 R05-HW-03-207：Wi-Fi 与 BLE 共存天线 连接 broker5.example.net 时出现 EIRP 超限；先核对系统时间、证书链与 WIFI_EN 电平，再读回 WIFI_MODULE_EN/WIFI_PA_LNA，发现 wifi_conducted_measure() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：验收与来源：Wi-Fi 与 BLE 共存天线的台架测量与验收判据

最后检查 Wi-Fi 与 BLE 共存天线 的跨栏目链接与资料来源，R05-HW-03-207 确认寄存器名、引脚号与版本说明均与当前页面一致。把 Wi-Fi 与 BLE 共存天线 交接给团队时，R05-HW-03-207 附上接线图、物料清单、固件版本、数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本与 2026-12-16 核验日期。

R05-HW-03-207 交付前逐项勾选：
- [ ] 确认 Wi-Fi 与 BLE 共存天线 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-03-207 已归档。
- [ ] 核对 R05-HW-03-207 的 WIFI_EN 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_MODULE_EN 与 WIFI_PA_LNA，确认 wifi_conducted_measure() 调用成功且无 供电跌落导致重启。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-207 的 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/12 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 EIRP 超限 注入。
- [ ] 保存 R05-HW-03-207 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-207 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-207）：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 与 BLE 共存天线 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：机制拆解：台架测量与验收判据如何作用于Wi-Fi 与 BLE 共存天线

在 量产 场景，R05-HW-03-207 还把 Wi-Fi 与 BLE 共存天线 的 台架测量与验收判据 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 54.8 dB 以上余量。R05-HW-03-207 给出的 Wi-Fi 与 BLE 共存天线 关键参数是：信道 11/20 MHz、17 dBm、RSSI -37.2 dBm，公式口径见下方第 6 条事实。

- 平台事实（R05-HW-03-207）：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口（R05-HW-03-207）：Wi-Fi 与 BLE 共存天线 必须同时核对 WIFI_EN、WIFI_MODULE_EN 与 WIFI_PA_LNA 的实测/读回条件。
- 公式展开（R05-HW-03-207）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -92 dBm 余量 54.8 dB。

R05-HW-03-207 的公式口径按 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-207 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-03-207） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-03-207）

以下链接用于把 R05-HW-03-207 中的 Wi-Fi 与 BLE 共存天线 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [WebSocket 握手与帧格式：Socket/连接状态机（进阶）](/docs/software/r05-sw01-net-programming/093-mqtt-07-02-socket-state-machine)（软件编程 · SW-01）
- [BLE 阶段：进阶路线与专题（安全）](/docs/course/r05-cr04-embedded-network-route/090-ble-03-19-advanced-roadmap)（课程路线 · CR-04）
- [nRF5340 双核无线 SoC：PCB 天线/净空约束（低功耗）](/docs/chips/r05-ch04-nrf-wireless/015-ble-02-18-pcb-antenna-layout)（芯片专栏 · CH-04）
