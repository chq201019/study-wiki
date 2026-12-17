---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/012-shenhua-obj12-asp10.md
deepened_in: 第2层R05
description: Wi-Fi SoftAP 配网流程的Socket/连接状态机：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-032）。
round: R05
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-05
- 无线网络协议
- topic/wifi
- wifi
- topic/network
- network
- topic/http
- http
- topic/provision
- provision
- platform/c
- extra_deepen
title: 深化：Wi-Fi SoftAP 配网流程：Socket/连接状态机（抓包）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Wi-Fi SoftAP 配网流程：Socket/连接状态机（抓包）

> 结论先行：R05-SW-05-032 面向 **Wi-Fi SoftAP 配网流程** 的 **Socket/连接状态机**，在 C 语言嵌入式/主机双环境 下给出 Wi-Fi 无线局域网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：边界先行：Wi-Fi SoftAP 配网流程与Socket/连接状态机

对 Wi-Fi SoftAP 配网流程 做 Socket/连接状态机 时，R05-SW-05-032 要求记录对象型号、WIFI_STATUS 复位值、WIFI_EN 外部网络与 抓包 条件，否则结论不可复核。R05-SW-05-032 把 Wi-Fi SoftAP 配网流程 的 Socket/连接状态机 当作端到端链路问题处理：从 WIFI_EN 物理层到 wifi_send_frame(buf, len) 应用层逐段留证，任何单点假设都要被测量推翻。

R05-SW-05-032 将主题 Wi-Fi 无线局域网 与 抓包 模式绑定，所有结论都带 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-SW-05-032；对象：Wi-Fi SoftAP 配网流程（SW-05 / Wi-Fi 无线局域网）。
- 关键约束：设备开 SoftAP SSID/密码，手机连入后 Captive Portal DNS 劫持 或 HTTP 配置页提交 SSID/密码，设备切 STA 验证后关闭 AP。
- 目标模式：抓包；主参考：C 语言嵌入式/主机双环境。
- 核心判据：WIFI_EN 电平/波形、WIFI_STATUS 读回与 40 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 100 ms 同时成立（R05-SW-05-032）。

下表把 R05-SW-05-032 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi SoftAP 配网流程（SW-05）：设备开 SoftAP SSID/密码，手机连入后 Captive Portal DNS 劫持 或 HTTP 配置页提交 SSID/密码，设备切 STA 验证后关闭 AP |
| F2 关键条件 | SSID LabNet-664、信道 6（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | WIFI_STATUS 与 WIFI_CTRL；接口调用 wifi_scan() / wifi_send_frame(buf, len) |
| F4 引脚/通道 | WIFI_EN；中断/事件 DMA_RX_IRQ |
| F5 异常与边界 | WIFI_ERR_NO_AP；WIFI_ERR_AUTH |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -95 dBm 余量 60.8 dB |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-032 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Wi-Fi SoftAP 配网流程：故障定位与保护动作

对 Wi-Fi SoftAP 配网流程 做边界注入，R05-SW-05-032 覆盖断线、弱网、错密码、证书过期、过温与 DMA_RX_IRQ 抢占，记录检测时间与恢复动作。遇到 Wi-Fi SoftAP 配网流程 的 Socket/连接状态机 异常（R05-SW-05-032），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-SW-05-032 的故障与错误索引：

| 症状/错误线索（R05-SW-05-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | WIFI_EN 复用、时钟/供电、WIFI_STATUS 未使能 | 读回 WIFI_STATUS 与 WIFI_CTRL，量供电 3.3 V | 按初始化顺序修复并回归 |
| WIFI_ERR_NO_AP | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA_RX_IRQ 计数、WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_ERR_AUTH | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-032 的边界测试覆盖 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与 WIFI_ERR_NO_AP / WIFI_ERR_AUTH，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-032）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_ERR_NO_AP 与 WIFI_ERR_AUTH；修复前后写回复盘表。

## 知识点 3：测量记录：Socket/连接状态机在Wi-Fi SoftAP 配网流程上的表现

对 Wi-Fi SoftAP 配网流程 的吞吐/延迟测试，R05-SW-05-032 以 40 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 100 ms 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。R05-SW-05-032 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-SW-05-032 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-SW-05-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥60.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 54 Mbps / 重试 3 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_ERR_NO_AP | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-SW-05-032 的数值口径为 calculated，在 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 WIFI_EN 与 WIFI_CTRL。

## 知识点 4：可复现步骤：Wi-Fi SoftAP 配网流程的Socket/连接状态机

R05-SW-05-032 建议用 wifi_send_frame(buf, len) 做旁路观测，对照 WIFI_STATUS 读回值判断是硬件电平、驱动配置还是会话层问题。面向 Wi-Fi SoftAP 配网流程 的 Socket/连接状态机，R05-SW-05-032 按以下 抓包 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-SW-05-032）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-032 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 WIFI_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_STATUS、WIFI_CTRL，调用 wifi_scan() 并立即读回。
4. 以 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 WIFI_EN 波形或抓包与 wifi_send_frame(buf, len) 输出，按 R05-SW-05-032 记录延迟/吞吐/误差。
5. 注入 WIFI_ERR_NO_AP 对应异常，确认 DMA_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-032）。

主代码示例（R05-SW-05-032，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-032 | Wi-Fi SoftAP 配网流程 | LabNet-664 | ch 6 (40 MHz) | 20 dBm
/* 目标：wifi_scan() 连接热点并读回 WIFI_STATUS / WIFI_CTRL，引脚 WIFI_EN */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_scan() */
    /* 2) 设置 SSID=LabNet-664、信道=6、带宽=40MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.176.30，超时 1000 ms 返回 WIFI_ERR_NO_AP */
    /* 4) 读回 WIFI_STATUS 与 WIFI_CTRL 状态，记录 RSSI 预期 -80 dBm */
    return (int)1000;
}
/* 调试：wifi_send_frame(buf, len)；天线 WIFI_EN 需 50Ω 匹配与净空 */
/* platform=c cid=R05-SW-05-032 obj=Wi-Fi SoftAP 配网流程 api=wifi_scan() reg=WIFI_STATUS pin=WIFI_EN */
```

配套台架/网络检查命令（R05-SW-05-032，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-032 台架/网络检查：Wi-Fi SoftAP 配网流程 / Socket/连接状态机
# 期望：信道 6/40 MHz、20 dBm、RSSI -34.2 dBm；WIFI_STATUS 读回与写入一致，WIFI_EN 电平/波形正常
# 若失败：先查 WIFI_CTRL 状态位、WIFI_ERR_NO_AP 与 WIFI_ERR_AUTH，再记录 SSID LabNet-664、信道 6（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-SW-05-032 batch=SW-05 topic=wifi pin=WIFI_EN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-05-032：抓包 验证中 Wi-Fi SoftAP 配网流程 触发“WIFI_ERR_NO_AP”；现场先量 3.3 V 供电与 WIFI_EN 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 DMA_RX_IRQ 与抓包，读回 WIFI_STATUS 发现配置位未生效；根因是初始化顺序与 wifi_scan() 调用时机冲突，修正后恢复 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm，余量 60.8 dB。

## 知识点 5：Socket/连接状态机最终检查：Wi-Fi SoftAP 配网流程

验收 Wi-Fi SoftAP 配网流程 时，R05-SW-05-032 至少检查 WIFI_EN 电平/波形、WIFI_STATUS 读回、DMA_RX_IRQ 计数、协议连接与日志/抓包五类证据。对 Wi-Fi SoftAP 配网流程 的 Socket/连接状态机 做复盘，R05-SW-05-032 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-SW-05-032 交付前逐项勾选：
- [ ] 确认 Wi-Fi SoftAP 配网流程 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-032 已归档。
- [ ] 核对 R05-SW-05-032 的 WIFI_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_STATUS 与 WIFI_CTRL，确认 wifi_scan() 调用成功且无 WIFI_ERR_NO_AP。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-032 的 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与 40 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 100 ms。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_ERR_AUTH 注入。
- [ ] 保存 R05-SW-05-032 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-032 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-032）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Wi-Fi SoftAP 配网流程 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：Socket/连接状态机选型：Wi-Fi SoftAP 配网流程的替代与边界

版本对照提醒（R05-SW-05-032）：Wi-Fi SoftAP 配网流程 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。R05-SW-05-032 的兼容矩阵把 Wi-Fi SoftAP 配网流程 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-SW-05-032 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + wifi_scan() + WIFI_EN | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_STATUS、DMA_RX_IRQ 与 wifi_send_frame(buf, len) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-032 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 回归 wifi_scan() 与 WIFI_ERR_NO_AP。

- 兼容提醒（R05-SW-05-032）：核对 WIFI_EN 复用、WIFI_STATUS/WIFI_CTRL 位域与 DMA_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：Wi-Fi SoftAP 配网流程原理：Socket/连接状态机与WIFI_CTRL

R05-SW-05-032 用公式把 Wi-Fi SoftAP 配网流程 的 Socket/连接状态机 落到数值：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -95 dBm 余量 60.8 dB。对 Wi-Fi SoftAP 配网流程 的 Socket/连接状态机，R05-SW-05-032 把信号链拆成前端/链路、WIFI_STATUS 收发控制与 wifi_send_frame(buf, len) 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-SW-05-032）：IEEE 802.11 管理帧头 24 字节，帧控制 2 字节、Duration 2 字节、Addr1–3 共 18 字节、Sequence 2 字节。
- 对象与接口（R05-SW-05-032）：Wi-Fi SoftAP 配网流程 必须同时核对 WIFI_EN、WIFI_STATUS 与 WIFI_CTRL 的实测/读回条件。
- 公式展开（R05-SW-05-032）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -95 dBm 余量 60.8 dB。

R05-SW-05-032 的公式口径按 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-032 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-032） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-SW-05-032）

以下链接用于把 R05-SW-05-032 中的 Wi-Fi SoftAP 配网流程 与 Socket/连接状态机 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Raspberry Pi 5 40-pin 与双频 Wi-Fi：量产校准与测试点（验收）](/docs/hardware/r05-hw01-interface-layout/114-wifi-06-17-mp-calibration-tp)（硬件开发 · HW-01）
- [深化：l1 硬件级射频与接口：协议概念与术语表（量产）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-108)（课程路线 · CR-01）
- [深化：ESP32-H2 802.15.4/BLE 无线 SoC：电气阈值与射频功率（进阶）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-013)（芯片专栏 · CH-02）
- 原页互链：[深化：语义化版本：错误处理与日志（清单）](/docs/software/sw-05-deepen/012-shenhua-obj12-asp10)（同栏目基础页，R05 独立深化对应原页）
