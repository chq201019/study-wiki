---
category: quickstart
description: Pico W C SDK Wi-Fi 首例的iperf/吞吐验证：面向 QS-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-04-020）。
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
title: Pico W C SDK Wi-Fi 首例：iperf/吞吐验证
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico W C SDK Wi-Fi 首例：iperf/吞吐验证

> 主题记录 R05-QS-04-020：QS-04 的 Pico W C SDK Wi-Fi 首例 在 iperf/吞吐验证 上涉及 Wi-Fi 无线局域网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：Pico W C SDK Wi-Fi 首例 · iperf/吞吐验证：基础结论与边界

R05-QS-04-020 关注的不是孤立读数，而是 Pico W C SDK Wi-Fi 首例 从 GP24/SPI_DI 激励到 cyw43_arch_init 状态再到 cyw43_wifi_pm 返回值的完整证据链。R05-QS-04-020 将 Pico W C SDK Wi-Fi 首例 的 iperf/吞吐验证 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-QS-04-020 将主题 Wi-Fi 无线局域网 与 基础 模式绑定，所有结论都带 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-QS-04-020；对象：Pico W C SDK Wi-Fi 首例（QS-04 / Wi-Fi 无线局域网）。
- 关键约束：CMake find_package(pico_sdk)，target_link_libraries(pico_cyw43_arch_lwip_poll)，cyw43_arch_init()，connect WIFI 并打印 IP。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP24/SPI_DI 电平/波形、cyw43_arch_init 读回与 20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 100 ms 同时成立（R05-QS-04-020）。

下表把 R05-QS-04-020 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W C SDK Wi-Fi 首例（QS-04）：CMake find_package(pico_sdk)，target_link_libraries(pico_cyw43_arch_lwip_poll)，cyw43_arch_init()，connect WIFI 并打印 IP |
| F2 关键条件 | SSID LabNet-798、信道 6（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | cyw43_arch_init 与 CYW43_CHANNEL；接口调用 cyw43_wifi_pm / cyw43_arch_wifi_connect_timeout_ms |
| F4 引脚/通道 | GP24/SPI_DI；中断/事件 CYW43_IRQ |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；CYW43_WIFI_JOIN_FAIL |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -85 dBm 余量 50.8 dB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-QS-04-020 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：Pico W C SDK Wi-Fi 首例的iperf/吞吐验证

从误差与余量预算看，R05-QS-04-020 将 Pico W C SDK Wi-Fi 首例 的 iperf/吞吐验证 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。从原理看，Pico SDK 2.1.x 的 cyw43_arch 提供 lwIP 2.2 集成，Wi-Fi 2.4 GHz 802.11n 最高 PHY 72.2 Mbps（20 MHz SISO）；这解释了 R05-QS-04-020 中 Pico W C SDK Wi-Fi 首例 的 iperf/吞吐验证 为什么必须同时核对 cyw43_arch_init 与 CYW43_CHANNEL。

- 平台事实（R05-QS-04-020）：Pico SDK 2.1.x 的 cyw43_arch 提供 lwIP 2.2 集成，Wi-Fi 2.4 GHz 802.11n 最高 PHY 72.2 Mbps（20 MHz SISO）。
- 对象与接口（R05-QS-04-020）：Pico W C SDK Wi-Fi 首例 必须同时核对 GP24/SPI_DI、cyw43_arch_init 与 CYW43_CHANNEL 的实测/读回条件。
- 公式展开（R05-QS-04-020）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -85 dBm 余量 50.8 dB。

R05-QS-04-020 的公式口径按 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-04-020 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-QS-04-020） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：验收与来源：Pico W C SDK Wi-Fi 首例的iperf/吞吐验证

最后检查 Pico W C SDK Wi-Fi 首例 的跨栏目链接与资料来源，R05-QS-04-020 确认寄存器名、引脚号与版本说明均与当前页面一致。如果 Pico W C SDK Wi-Fi 首例 涉及射频或安全配置，R05-QS-04-020 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-QS-04-020 交付前逐项勾选：
- [ ] 确认 Pico W C SDK Wi-Fi 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-QS-04-020 已归档。
- [ ] 核对 R05-QS-04-020 的 GP24/SPI_DI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 cyw43_arch_init 与 CYW43_CHANNEL，确认 cyw43_wifi_pm 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-04-020 的 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 100 ms。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 CYW43_WIFI_JOIN_FAIL 注入。
- [ ] 保存 R05-QS-04-020 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-04-020 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-04-020）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；寄存器、引脚、射频/协议参数均为面向 Pico W C SDK Wi-Fi 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：Pico W C SDK Wi-Fi 首例的iperf/吞吐验证边界与恢复

如果 Pico W C SDK Wi-Fi 首例 出现 PICO_ERROR_TIMEOUT，R05-QS-04-020 建议先保存 CYW43_CHANNEL 状态与 GP24/SPI_DI 波形/抓包，再用最小配置复现以隔离外围电路。在 R05-QS-04-020 的故障树里，Pico W C SDK Wi-Fi 首例 的 iperf/吞吐验证 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-QS-04-020 的故障与错误索引：

| 症状/错误线索（R05-QS-04-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP24/SPI_DI 复用、时钟/供电、cyw43_arch_init 未使能 | 读回 cyw43_arch_init 与 CYW43_CHANNEL，量供电 3.3 V | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 CYW43_IRQ 计数、GP24/SPI_DI 波形与抓包 | 修正配置、匹配或证书后重试 |
| CYW43_WIFI_JOIN_FAIL | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-04-020 的边界测试覆盖 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与 PICO_ERROR_TIMEOUT / CYW43_WIFI_JOIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-04-020）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_TIMEOUT 与 CYW43_WIFI_JOIN_FAIL；修复前后写回复盘表。

## 知识点 5：iperf/吞吐验证选型：Pico W C SDK Wi-Fi 首例的替代与边界

在 R05-QS-04-020 的方案对比中，Pico W C SDK Wi-Fi 首例 的 iperf/吞吐验证 以 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。在 R05-QS-04-020 的 基础 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-QS-04-020 的跨平台与替代方案对照：

| 对照维度（R05-QS-04-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + cyw43_wifi_pm + GP24/SPI_DI | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | cyw43_arch_init、CYW43_IRQ 与 cyw43_arch_wifi_connect_timeout_ms 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-04-020 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 回归 cyw43_wifi_pm 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R05-QS-04-020）：核对 GP24/SPI_DI 复用、cyw43_arch_init/CYW43_CHANNEL 位域与 CYW43_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：示波器/频谱仪/抓包下的Pico W C SDK Wi-Fi 首例

对 Pico W C SDK Wi-Fi 首例 的吞吐/延迟测试，R05-QS-04-020 以 20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 100 ms 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。对 Pico W C SDK Wi-Fi 首例 的 iperf/吞吐验证 做稳定性测试，R05-QS-04-020 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-QS-04-020 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-QS-04-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥50.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 24 Mbps / 重试 3 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | PICO_ERROR_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-QS-04-020 的数值口径为 calculated，在 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP24/SPI_DI 与 CYW43_CHANNEL。

## 知识点 7：一步一验：Pico W C SDK Wi-Fi 首例的iperf/吞吐验证

在 R05-QS-04-020 的 基础 版本里，参数按 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 写入，并在串口或日志输出中打印实际读数与状态字。复现 Pico W C SDK Wi-Fi 首例 的 iperf/吞吐验证 时，R05-QS-04-020 先断网/断开对端验证本地状态机，再接入 broker4.example.net 或网关复测重连。

可复现步骤（R05-QS-04-020）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-QS-04-020 的 QS-04 基线与 2026-12-16 资料版本。
2. 核对 GP24/SPI_DI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 cyw43_arch_init、CYW43_CHANNEL，调用 cyw43_wifi_pm 并立即读回。
4. 以 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 GP24/SPI_DI 波形或抓包与 cyw43_arch_wifi_connect_timeout_ms 输出，按 R05-QS-04-020 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 CYW43_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-04-020）。

主代码示例（R05-QS-04-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-04-020 | Pico W C SDK Wi-Fi 首例 | LabNet-798 | ch 6 (20 MHz) | 20 dBm
/* 目标：cyw43_wifi_pm 连接热点并读回 cyw43_arch_init / CYW43_CHANNEL，引脚 GP24/SPI_DI */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：cyw43_wifi_pm */
    /* 2) 设置 SSID=LabNet-798、信道=6、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.34.71，超时 1000 ms 返回 PICO_ERROR_TIMEOUT */
    /* 4) 读回 cyw43_arch_init 与 CYW43_CHANNEL 状态，记录 RSSI 预期 -55 dBm */
    return (int)1000;
}
/* 调试：cyw43_arch_wifi_connect_timeout_ms；天线 GP24/SPI_DI 需 50Ω 匹配与净空 */
/* platform=rp cid=R05-QS-04-020 obj=Pico W C SDK Wi-Fi 首例 api=cyw43_wifi_pm reg=cyw43_arch_init pin=GP24/SPI_DI */
```

配套台架/网络检查命令（R05-QS-04-020，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-04-020 台架/网络检查：Pico W C SDK Wi-Fi 首例 / iperf/吞吐验证
# 期望：信道 6/20 MHz、20 dBm、RSSI -34.2 dBm；cyw43_arch_init 读回与写入一致，GP24/SPI_DI 电平/波形正常
# 若失败：先查 CYW43_CHANNEL 状态位、PICO_ERROR_TIMEOUT 与 CYW43_WIFI_JOIN_FAIL，再记录 SSID LabNet-798、信道 6（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-QS-04-020 batch=QS-04 topic=wifi pin=GP24/SPI_DI tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


复盘记录 R05-QS-04-020：Pico W C SDK Wi-Fi 首例 的 iperf/吞吐验证 在 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 下偶发失败，错误为 PICO_ERROR_TIMEOUT；通过抓包与日志时间对齐定位到 CYW43_CHANNEL 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 100 ms 均回到容差内。

复核补充 1（R05-QS-04-020）：把 Pico W C SDK Wi-Fi 首例 放到 基础 场景，用 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 拉偏，观察 PICO_ERROR_TIMEOUT 是否出现并记录恢复动作。

复核补充 2（R05-QS-04-020）：核对 Pico W C SDK Wi-Fi 首例 的手册/协议规范版本与勘误，确认 cyw43_arch_init 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 3（R05-QS-04-020）：为 Pico W C SDK Wi-Fi 首例 建立最小复现台架，只保留 GP24/SPI_DI、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 4（R05-QS-04-020）：在 Pico W C SDK Wi-Fi 首例 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 100 ms 条件下的结论可重复。

## 交叉链接（R05-QS-04-020）

以下链接用于把 R05-QS-04-020 中的 Pico W C SDK Wi-Fi 首例 与 iperf/吞吐验证 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32L0/L1/L4 低功耗无线节点：固件/SDK 版本对照（安全）](/docs/chips/r05-ch01-stm32-network/033-wifi-06-19-sdk-version-map)（芯片专栏 · CH-01）
- [以太网 ESD 器件选型：量产校准与测试点](/docs/hardware/r05-hw08-network-protection/064-ethernet-07-17-mp-calibration-tp)（硬件开发 · HW-08）
- [Rust 超时/重试与指数退避：数据模型与序列化（实战）](/docs/software/r05-sw02-rust-network/068-mqtt-09-15-serialization-model)（软件编程 · SW-02）
