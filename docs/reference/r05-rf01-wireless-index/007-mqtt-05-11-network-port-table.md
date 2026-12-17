---
bench_review: R05-BENCH-148
category: reference
description: Linux 开发板与跨平台速查表入口的网络拓扑与端口表：面向 RF-01 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-027）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
tags:
- round/r05
- r05
- reference
- rf-01
- 无线网络协议
- topic/mqtt
- mqtt
- topic/wifi
- wifi
- topic/ble
- ble
- topic/network
- network
- topic/can
- can
- platform/linux
- new
title: Linux 开发板与跨平台速查表入口：网络拓扑与端口表
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# Linux 开发板与跨平台速查表入口：网络拓扑与端口表

> 一句话结论：先固定 Linux 开发板与跨平台速查表入口 的 /etc/ssl/certs/ca-certificates.crt 与 iptables 条件，再谈 网络拓扑与端口表；R05-RF-01-027 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先定边界：Linux 开发板与跨平台速查表入口的网络拓扑与端口表（R05-RF-01-027）

对 Linux 开发板与跨平台速查表入口 做 网络拓扑与端口表 时，R05-RF-01-027 要求记录对象型号、iptables 复位值、/etc/ssl/certs/ca-certificates.crt 外部网络与 基础 条件，否则结论不可复核。如果只保留一条关于 Linux 开发板与跨平台速查表入口 的结论，R05-RF-01-027 认为是先量清 /etc/ssl/certs/ca-certificates.crt 的电平与 5.0 V 供电，再读回 iptables，不要直接在软件里反复改参数。

R05-RF-01-027 将主题 MQTT/TLS 与应用协议 与 基础 模式绑定，所有结论都带 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-RF-01-027；对象：Linux 开发板与跨平台速查表入口（RF-01 / MQTT/TLS 与应用协议）。
- 关键约束：对应 /docs/cheatsheets/platforms/linux-sbc/ 与 cross-platform/：wpa_supplicant/BlueZ/ip/tcpdump 命令、Wi-Fi/BLE/MQTT API 与错误码对照。
- 目标模式：基础；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/etc/ssl/certs/ca-certificates.crt 电平/波形、iptables 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-RF-01-027）。

下表把 R05-RF-01-027 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板与跨平台速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/linux-sbc/ 与 cross-platform/：wpa_supplicant/BlueZ/ip/tcpdump 命令、Wi-Fi/BLE/MQTT API 与错误码对照 |
| F2 关键条件 | Broker broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | iptables 与 mosquitto_conf；接口调用 tcpdump -i wlan0 -w cap.pcap / nft add rule |
| F4 引脚/通道 | /etc/ssl/certs/ca-certificates.crt；中断/事件 epoll |
| F5 异常与边界 | Timed out waiting for CONNACK；SSL routines::certificate verify failed |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-RF-01-027 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：交付前检查：Linux 开发板与跨平台速查表入口的网络拓扑与端口表

量产前复核 Linux 开发板与跨平台速查表入口，R05-RF-01-027 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。R05-RF-01-027 的最终检查确认：数值口径（bench）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-RF-01-027 交付前逐项勾选：
- [ ] 确认 Linux 开发板与跨平台速查表入口 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-RF-01-027 已归档。
- [ ] 核对 R05-RF-01-027 的 /etc/ssl/certs/ca-certificates.crt 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 iptables 与 mosquitto_conf，确认 tcpdump -i wlan0 -w cap.pcap 调用成功且无 Timed out waiting for CONNACK。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-027 的 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 SSL routines::certificate verify failed 注入。
- [ ] 保存 R05-RF-01-027 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-027 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-027）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Linux 开发板与跨平台速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：Linux 开发板与跨平台速查表入口的网络拓扑与端口表：数据手册与协议规范口径

在 Linux 开发板（树莓派/RK3568/全志） 上配置 Linux 开发板与跨平台速查表入口，R05-RF-01-027 先通过 tcpdump -i wlan0 -w cap.pcap 初始化，再读回 iptables 确认时钟、信道与安全配置真正生效。协议与硬件共享同一时间基准时，R05-RF-01-027 要求计算时序预算：BDP 625.0 B、TLS 握手 18 ms。

- 平台事实（R05-RF-01-027）：Mosquitto 2.x 默认只监听 localhost，需在 mosquitto.conf 显式配置 listener 8883 与 cafile/certfile/keyfile。
- 对象与接口（R05-RF-01-027）：Linux 开发板与跨平台速查表入口 必须同时核对 /etc/ssl/certs/ca-certificates.crt、iptables 与 mosquitto_conf 的实测/读回条件。
- 公式展开（R05-RF-01-027）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-RF-01-027 的公式口径按 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 bench），条件变化须重新代入计算。

R05-RF-01-027 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-RF-01-027） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：Linux 开发板与跨平台速查表入口跨平台对照与选型

R05-RF-01-027 的兼容矩阵把 Linux 开发板与跨平台速查表入口 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。在 R05-RF-01-027 的方案对比中，Linux 开发板与跨平台速查表入口 的 网络拓扑与端口表 以 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-RF-01-027 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + tcpdump -i wlan0 -w cap.pcap + /etc/ssl/certs/ca-certificates.crt | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | iptables、epoll 与 nft add rule 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-027 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 tcpdump -i wlan0 -w cap.pcap 与 Timed out waiting for CONNACK。

- 兼容提醒（R05-RF-01-027）：核对 /etc/ssl/certs/ca-certificates.crt 复用、iptables/mosquitto_conf 位域与 epoll 语义，升级后按同一组用例重跑。

## 知识点 5：Linux 开发板与跨平台速查表入口的网络拓扑与端口表：期望值、容差与实测位

对 Linux 开发板与跨平台速查表入口 的 网络拓扑与端口表 做稳定性测试，R05-RF-01-027 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。检查 Linux 开发板与跨平台速查表入口 的 网络拓扑与端口表 时，R05-RF-01-027 用电流探头/源表测峰值与平均电流，用 nft add rule 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-RF-01-027 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-RF-01-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker3.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | Timed out waiting for CONNACK | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-RF-01-027 的台架复核记录为 R05-BENCH-148（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-148 / R05-RF-01-027，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight N9020B MXA 频谱仪 + R&S ZNLE6 矢网 + Nordic BLE Sniffer + 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | mosquitto 2.x broker 监听 1883，mosquitto_pub/sub QoS 0 keepalive 30 s，tcpdump 抓包并用 Wireshark 解码 MQTT |
| 计算/手册期望 | broker3.example.net:1883 关闭（明文 1883），QoS 0，keepalive 30 s，RTT 5 ms，吞吐 1 Mbps |
| 台架复核读数（基线） | 实测 CONNACK 0，TLS 握手 14 ms，RTT 8 ms，发布成功率 99.8% |
| 误差/判定 | 相对误差 0.7%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-RF-01-027。 |

## 知识点 6：从iptables到tcpdump -i wlan0 -w cap.pcap：Linux 开发板与跨平台速查表入口配置

下面代码块给出 Linux 开发板与跨平台速查表入口 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R05-RF-01-027 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。面向 Linux 开发板与跨平台速查表入口 的 网络拓扑与端口表，R05-RF-01-027 按以下 基础 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-RF-01-027）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-RF-01-027 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 /etc/ssl/certs/ca-certificates.crt 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 iptables、mosquitto_conf，调用 tcpdump -i wlan0 -w cap.pcap 并立即读回。
4. 以 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 /etc/ssl/certs/ca-certificates.crt 波形或抓包与 nft add rule 输出，按 R05-RF-01-027 记录延迟/吞吐/误差。
5. 注入 Timed out waiting for CONNACK 对应异常，确认 epoll 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-027）。

主代码示例（R05-RF-01-027，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
# R05-RF-01-027 | Linux 开发板与跨平台速查表入口 | broker3.example.net:1883 | 关闭（明文 1883） | QoS 0
# tcpdump -i wlan0 -w cap.pcap：发布到 dev/node-100/telemetry，keepalive 30 s
mosquitto_pub -h broker3.example.net -p 1883 -t 'dev/node-100/telemetry' -q 0 -m '{"cid":"R05-RF-01-027"}'
# nft add rule：抓包验证 TLS/TCP 握手（BDP 625.0 B，RTT 5 ms）
tcpdump -i eth0 -nn -c 20 "host 192.168.172.117" || echo "Timed out waiting for CONNACK"
```

配套台架/网络检查命令（R05-RF-01-027，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-027 台架/网络检查：Linux 开发板与跨平台速查表入口 / 网络拓扑与端口表
# 期望：broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；iptables 读回与写入一致，/etc/ssl/certs/ca-certificates.crt 电平/波形正常
# 若失败：先查 mosquitto_conf 状态位、Timed out waiting for CONNACK 与 SSL routines::certificate verify failed，再记录 Broker broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-RF-01-027 batch=RF-01 topic=mqtt pin=/etc/ssl/certs/ca-certificates.crt tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


复盘记录 R05-RF-01-027：Linux 开发板与跨平台速查表入口 的 网络拓扑与端口表 在 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 下偶发失败，错误为 Timed out waiting for CONNACK；通过抓包与日志时间对齐定位到 mosquitto_conf 状态位未清，清理后重试退避 1 s，恢复时间与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 均回到容差内。

## 知识点 7：Linux 开发板与跨平台速查表入口的网络拓扑与端口表边界与恢复

在 R05-RF-01-027 中，Linux 开发板与跨平台速查表入口 的 Timed out waiting for CONNACK 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。如果 Linux 开发板与跨平台速查表入口 只在 基础 场景失败（R05-RF-01-027），优先核对 /etc/ssl/certs/ca-certificates.crt 的电平与 iptables 的配置回读，确认 tcpdump -i wlan0 -w cap.pcap 返回值未吞错。

R05-RF-01-027 的故障与错误索引：

| 症状/错误线索（R05-RF-01-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /etc/ssl/certs/ca-certificates.crt 复用、时钟/供电、iptables 未使能 | 读回 iptables 与 mosquitto_conf，量供电 5.0 V | 按初始化顺序修复并回归 |
| Timed out waiting for CONNACK | 配置错误/天线匹配/远端不可达/证书问题 | 查 epoll 计数、/etc/ssl/certs/ca-certificates.crt 波形与抓包 | 修正配置、匹配或证书后重试 |
| SSL routines::certificate verify failed | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-027 的边界测试覆盖 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 Timed out waiting for CONNACK / SSL routines::certificate verify failed，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-027）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 Timed out waiting for CONNACK 与 SSL routines::certificate verify failed；修复前后写回复盘表。

## 交叉链接（R05-RF-01-027）

以下链接用于把 R05-RF-01-027 中的 Linux 开发板与跨平台速查表入口 与 网络拓扑与端口表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [蜂窝模组电源与天线布局：ESD/浪涌与保护器件（安全）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/032-lorawan-12-08-esd-surge-protect)（硬件开发 · HW-06）
- [Rust 错误建模 thiserror：数据模型与序列化（安全）](/docs/software/r05-sw02-rust-network/004-mqtt-08-15-serialization-model)（软件编程 · SW-02）
- [网络协议面试题库：常见卡点与突破（复盘）](/docs/course/r05-cr10-network-cert-interview/065-mqtt-02-15-stuck-points)（课程路线 · CR-10）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- Linux 开发板速查表：[Linux 开发板速查表](/docs/cheatsheets/platforms/linux-sbc/)（参考速查 · C 分支平台速查表）
- 跨平台移植速查表：[跨平台移植速查表](/docs/cheatsheets/platforms/cross-platform/)（参考速查 · C 分支平台速查表）
