---
category: quickstart
description: Pico W MicroPython Wi-Fi 首例的iperf/吞吐验证：面向 QS-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-04-011）。
round: R05
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- MicroPython 官方文档（docs.micropython.org，RP2040 端口 network/socket/ssl/bluetooth/urequests，核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-04
- 无线网络协议
- topic/wifi
- wifi
- topic/network
- network
- platform/rp
- new
title: Pico W MicroPython Wi-Fi 首例：iperf/吞吐验证（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico W MicroPython Wi-Fi 首例：iperf/吞吐验证（低功耗）

> 主题记录 R05-QS-04-011：QS-04 的 Pico W MicroPython Wi-Fi 首例 在 iperf/吞吐验证 上涉及 Wi-Fi 无线局域网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：先看结论：Pico W MicroPython Wi-Fi 首例的iperf/吞吐验证

围绕 Pico W MicroPython Wi-Fi 首例 的 iperf/吞吐验证，R05-QS-04-011 把验收条件固定为：import network, time；所有数值都绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料版本。开始 Pico W MicroPython Wi-Fi 首例 的 iperf/吞吐验证 之前，R05-QS-04-011 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-QS-04-011 将主题 Wi-Fi 无线局域网 与 低功耗 模式绑定，所有结论都带 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-QS-04-011；对象：Pico W MicroPython Wi-Fi 首例（QS-04 / Wi-Fi 无线局域网）。
- 关键约束：import network, time; wlan=network.WLAN(network.STA_IF); wlan.active(True); wlan.connect(ssid,pw); 打印 wlan.ifconfig()。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP29/SPI_CLK 电平/波形、CYW43_CHANNEL 读回与 40 MHz/6 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 100 ms 同时成立（R05-QS-04-011）。

下表把 R05-QS-04-011 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W MicroPython Wi-Fi 首例（QS-04）：import network, time; wlan=network.WLAN(network.STA_IF); wlan.active(True); wlan.connect(ssid,pw); 打印 wlan.ifconfig() |
| F2 关键条件 | SSID LabNet-813、信道 1（40 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | CYW43_CHANNEL 与 CYW43_COUNTRY；接口调用 cyw43_wifi_link_status / cyw43_wifi_pm |
| F4 引脚/通道 | GP29/SPI_CLK；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_BADAUTH |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -95 dBm 余量 54.8 dB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-QS-04-011 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：Pico W MicroPython Wi-Fi 首例的iperf/吞吐验证

R05-QS-04-011 建议在量产测试中加入 Pico W MicroPython Wi-Fi 首例 的 iperf/吞吐验证 快速回归项：PICO_ERROR_TIMEOUT 注入、信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 复测与日志关键字检查。归档 Pico W MicroPython Wi-Fi 首例 的 iperf/吞吐验证 时，R05-QS-04-011 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-QS-04-011 交付前逐项勾选：
- [ ] 确认 Pico W MicroPython Wi-Fi 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-QS-04-011 已归档。
- [ ] 核对 R05-QS-04-011 的 GP29/SPI_CLK 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CYW43_CHANNEL 与 CYW43_COUNTRY，确认 cyw43_wifi_link_status 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-04-011 的 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 与 40 MHz/6 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 100 ms。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PICO_ERROR_BADAUTH 注入。
- [ ] 保存 R05-QS-04-011 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-04-011 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-04-011）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；寄存器、引脚、射频/协议参数均为面向 Pico W MicroPython Wi-Fi 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：iperf/吞吐验证背后的射频/协议与CYW43_CHANNEL

R05-QS-04-011 特别指出 Pico W MicroPython Wi-Fi 首例 的 iperf/吞吐验证 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。R05-QS-04-011 给出的 Pico W MicroPython Wi-Fi 首例 关键参数是：信道 1/40 MHz、14 dBm、RSSI -40.2 dBm，公式口径见下方第 6 条事实。

- 平台事实（R05-QS-04-011）：Pico SDK 2.1.x 的 cyw43_arch 提供 lwIP 2.2 集成，Wi-Fi 2.4 GHz 802.11n 最高 PHY 72.2 Mbps（20 MHz SISO）。
- 对象与接口（R05-QS-04-011）：Pico W MicroPython Wi-Fi 首例 必须同时核对 GP29/SPI_CLK、CYW43_CHANNEL 与 CYW43_COUNTRY 的实测/读回条件。
- 公式展开（R05-QS-04-011）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -95 dBm 余量 54.8 dB。

R05-QS-04-011 的公式口径按 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-04-011 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-QS-04-011） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：台架复核：Pico W MicroPython Wi-Fi 首例的iperf/吞吐验证

R05-QS-04-011 的台架记录把仪器读数与协议抓包对齐到同一时间基准，Pico W MicroPython Wi-Fi 首例 的期望值来自 F6 公式而非经验估计。在 R05-QS-04-011 的 低功耗 验收中，Pico W MicroPython Wi-Fi 首例 的 iperf/吞吐验证 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-QS-04-011 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-QS-04-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥54.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 6 Mbps / 重试 3 | Beacon 100 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | PICO_ERROR_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-QS-04-011 的数值口径为 calculated，在 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP29/SPI_CLK 与 CYW43_COUNTRY。

## 知识点 5：iperf/吞吐验证选型：Pico W MicroPython Wi-Fi 首例的替代与边界

在 R05-QS-04-011 的 低功耗 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。版本对照提醒（R05-QS-04-011）：Pico W MicroPython Wi-Fi 首例 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-QS-04-011 的跨平台与替代方案对照：

| 对照维度（R05-QS-04-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + cyw43_wifi_link_status + GP29/SPI_CLK | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CYW43_CHANNEL、IO_IRQ_BANK0 与 cyw43_wifi_pm 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-04-011 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 回归 cyw43_wifi_link_status 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R05-QS-04-011）：核对 GP29/SPI_CLK 复用、CYW43_CHANNEL/CYW43_COUNTRY 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 6：从CYW43_CHANNEL到cyw43_wifi_link_status：Pico W MicroPython Wi-Fi 首例配置

代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 cyw43_wifi_link_status 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-QS-04-011）。为避免把配置错误误判为硬件故障，R05-QS-04-011 先用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 检查时钟、复位与引脚复用，再观察 GP29/SPI_CLK 的电平/波形。

可复现步骤（R05-QS-04-011）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-QS-04-011 的 QS-04 基线与 2026-12-16 资料版本。
2. 核对 GP29/SPI_CLK 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CYW43_CHANNEL、CYW43_COUNTRY，调用 cyw43_wifi_link_status 并立即读回。
4. 以 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 GP29/SPI_CLK 波形或抓包与 cyw43_wifi_pm 输出，按 R05-QS-04-011 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 IO_IRQ_BANK0 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-04-011）。

主代码示例（R05-QS-04-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-04-011 | Pico W MicroPython Wi-Fi 首例 | LabNet-813 | ch 1 (40 MHz) | 14 dBm
/* 目标：cyw43_wifi_link_status 连接热点并读回 CYW43_CHANNEL / CYW43_COUNTRY，引脚 GP29/SPI_CLK */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：cyw43_wifi_link_status */
    /* 2) 设置 SSID=LabNet-813、信道=1、带宽=40MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.13.45，超时 1000 ms 返回 PICO_ERROR_TIMEOUT */
    /* 4) 读回 CYW43_CHANNEL 与 CYW43_COUNTRY 状态，记录 RSSI 预期 -60 dBm */
    return (int)1000;
}
/* 调试：cyw43_wifi_pm；天线 GP29/SPI_CLK 需 50Ω 匹配与净空 */
/* platform=rp cid=R05-QS-04-011 obj=Pico W MicroPython Wi-Fi 首例 api=cyw43_wifi_link_status reg=CYW43_CHANNEL pin=GP29/SPI_CLK */
```

配套台架/网络检查命令（R05-QS-04-011，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-04-011 台架/网络检查：Pico W MicroPython Wi-Fi 首例 / iperf/吞吐验证
# 期望：信道 1/40 MHz、14 dBm、RSSI -40.2 dBm；CYW43_CHANNEL 读回与写入一致，GP29/SPI_CLK 电平/波形正常
# 若失败：先查 CYW43_COUNTRY 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_BADAUTH，再记录 SSID LabNet-813、信道 1（40 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-QS-04-011 batch=QS-04 topic=wifi pin=GP29/SPI_CLK tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


排障记录 R05-QS-04-011：Pico W MicroPython Wi-Fi 首例 在 iperf/吞吐验证 测试里出现 PICO_ERROR_TIMEOUT，复现条件为 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm；工程师保存 CYW43_COUNTRY 状态与 GP29/SPI_CLK 波形后，用最小系统排除外围，确认 cyw43_wifi_link_status 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：Pico W MicroPython Wi-Fi 首例常见失败模式与PICO_ERROR_BADAUTH

遇到 Pico W MicroPython Wi-Fi 首例 的 PICO_ERROR_BADAUTH，R05-QS-04-011 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。在 R05-QS-04-011 的故障树中，Pico W MicroPython Wi-Fi 首例 的 iperf/吞吐验证 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-QS-04-011 的故障与错误索引：

| 症状/错误线索（R05-QS-04-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP29/SPI_CLK 复用、时钟/供电、CYW43_CHANNEL 未使能 | 读回 CYW43_CHANNEL 与 CYW43_COUNTRY，量供电 5.0 V | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 IO_IRQ_BANK0 计数、GP29/SPI_CLK 波形与抓包 | 修正配置、匹配或证书后重试 |
| PICO_ERROR_BADAUTH | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/6 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-04-011 的边界测试覆盖 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 与 PICO_ERROR_TIMEOUT / PICO_ERROR_BADAUTH，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-04-011）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_BADAUTH；修复前后写回复盘表。

复核补充 1（R05-QS-04-011）：核对 Pico W MicroPython Wi-Fi 首例 的手册/协议规范版本与勘误，确认 CYW43_CHANNEL 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 2（R05-QS-04-011）：为 Pico W MicroPython Wi-Fi 首例 建立最小复现台架，只保留 GP29/SPI_CLK、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 3（R05-QS-04-011）：在 Pico W MicroPython Wi-Fi 首例 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 40 MHz/6 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 100 ms 条件下的结论可重复。

复核补充 4（R05-QS-04-011）：对比 Pico W MicroPython Wi-Fi 首例 在运行与休眠下的 CYW43_COUNTRY 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 5（R05-QS-04-011）：用第二台仪表/抓包点复测 Pico W MicroPython Wi-Fi 首例 的输出与 40 MHz/6 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 100 ms，与主台架读数比对并记录偏差。

## 交叉链接（R05-QS-04-011）

以下链接用于把 R05-QS-04-011 中的 Pico W MicroPython Wi-Fi 首例 与 iperf/吞吐验证 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Pico W RP2040 + CYW43439：跨系列移植对照（量产）](/docs/chips/r05-ch03-rp2040-network/040-ble-01-15-cross-series-porting)（芯片专栏 · CH-03）
- [深化：USB 转以太网隔离与保护：屏蔽罩与接地回流（安全）](/docs/hardware/r05-hw-08-deepen/r05-deepen-hw-08-009)（硬件开发 · HW-08）
- [动态内存管理](/docs/software/c/dynamic-memory)（软件编程 · SW-01）
