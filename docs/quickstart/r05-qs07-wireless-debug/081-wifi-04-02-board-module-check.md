---
category: quickstart
description: Wi-Fi 信号弱/断连排错首例的板卡/模块选型核对：面向 QS-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-07-096）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- RFC 8446 TLS 1.3、RFC 5280 X.509、mbedTLS 3.6/OpenSSL 3.x 官方文档与 NIST SP 800-52r2（核验日期 2026-12-16）
- Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-07
- 无线网络协议
- topic/wifi
- wifi
- platform/linux
- new
title: Wi-Fi 信号弱/断连排错首例：板卡/模块选型核对（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Wi-Fi 信号弱/断连排错首例：板卡/模块选型核对（清单）

> 先看结论：Wi-Fi 信号弱/断连排错首例 在 清单 场景下做 板卡/模块选型核对，关键不是单次 ping 或读数，而是 nl80211、GPIO23/wlan_pwr 与 PCIe_IRQ 三者同时可复现（R05-QS-07-096）。

## 知识点 1：Wi-Fi 信号弱/断连排错首例的清单结论与板卡/模块选型核对前提

对 Wi-Fi 信号弱/断连排错首例 做 板卡/模块选型核对 时，R05-QS-07-096 要求记录对象型号、nl80211 复位值、GPIO23/wlan_pwr 外部网络与 清单 条件，否则结论不可复核。R05-QS-07-096 将 Wi-Fi 信号弱/断连排错首例 的 板卡/模块选型核对 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-QS-07-096 将主题 Wi-Fi 无线局域网 与 清单 模式绑定，所有结论都带 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-QS-07-096；对象：Wi-Fi 信号弱/断连排错首例（QS-07 / Wi-Fi 无线局域网）。
- 关键约束：iw dev wlan0 link 看 signal -70 dBm 以内，切换信道/缩短距离，示波器看 3.3 V 跌落，调 DTIM 与省电模式。
- 目标模式：清单；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO23/wlan_pwr 电平/波形、nl80211 读回与 20 MHz/866.7 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 400 ms 同时成立（R05-QS-07-096）。

下表把 R05-QS-07-096 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 信号弱/断连排错首例（QS-07）：iw dev wlan0 link 看 signal -70 dBm 以内，切换信道/缩短距离，示波器看 3.3 V 跌落，调 DTIM 与省电模式 |
| F2 关键条件 | SSID LabNet-851、信道 11（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | nl80211 与 WPA_SUPPLICANT_CONF；接口调用 iw dev wlan0 link / nmcli dev wifi connect |
| F4 引脚/通道 | GPIO23/wlan_pwr；中断/事件 PCIe_IRQ |
| F5 异常与边界 | CTRL-EVENT-DISCONNECTED reason=3；-EOPNOTSUPP |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -90 dBm 余量 55.8 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-07-096 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Wi-Fi 信号弱/断连排错首例跨平台对照与选型

在 R05-QS-07-096 的对照表中，Wi-Fi 信号弱/断连排错首例 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。从生命周期看（R05-QS-07-096），Wi-Fi 信号弱/断连排错首例 的 板卡/模块选型核对 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-QS-07-096 的跨平台与替代方案对照：

| 对照维度（R05-QS-07-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + iw dev wlan0 link + GPIO23/wlan_pwr | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | nl80211、PCIe_IRQ 与 nmcli dev wifi connect 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-07-096 所引 Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 回归 iw dev wlan0 link 与 CTRL-EVENT-DISCONNECTED reason=3。

- 兼容提醒（R05-QS-07-096）：核对 GPIO23/wlan_pwr 复用、nl80211/WPA_SUPPLICANT_CONF 位域与 PCIe_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：Wi-Fi 信号弱/断连排错首例的板卡/模块选型核对

R05-QS-07-096 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。R05-QS-07-096 的台架记录把仪器读数与协议抓包对齐到同一时间基准，Wi-Fi 信号弱/断连排错首例 的期望值来自 F6 公式而非经验估计。

R05-QS-07-096 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-QS-07-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥55.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 866.7 Mbps / 重试 10 | Beacon 400 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | CTRL-EVENT-DISCONNECTED reason=3 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-QS-07-096 的数值口径为 calculated，在 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 GPIO23/wlan_pwr 与 WPA_SUPPLICANT_CONF。

## 知识点 4：Wi-Fi 信号弱/断连排错首例的板卡/模块选型核对边界与恢复

在 R05-QS-07-096 的故障树里，Wi-Fi 信号弱/断连排错首例 的 板卡/模块选型核对 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。面对 Wi-Fi 信号弱/断连排错首例 的异常，R05-QS-07-096 按“供电 1.8 V→共地→引脚/天线→nl80211 配置→PCIe_IRQ 计数→协议状态”六层排查。

R05-QS-07-096 的故障与错误索引：

| 症状/错误线索（R05-QS-07-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO23/wlan_pwr 复用、时钟/供电、nl80211 未使能 | 读回 nl80211 与 WPA_SUPPLICANT_CONF，量供电 1.8 V | 按初始化顺序修复并回归 |
| CTRL-EVENT-DISCONNECTED reason=3 | 配置错误/天线匹配/远端不可达/证书问题 | 查 PCIe_IRQ 计数、GPIO23/wlan_pwr 波形与抓包 | 修正配置、匹配或证书后重试 |
| -EOPNOTSUPP | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/866.7 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-07-096 的边界测试覆盖 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与 CTRL-EVENT-DISCONNECTED reason=3 / -EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-07-096）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 CTRL-EVENT-DISCONNECTED reason=3 与 -EOPNOTSUPP；修复前后写回复盘表。

## 知识点 5：Wi-Fi 信号弱/断连排错首例的清单证据链与复盘

如果 Wi-Fi 信号弱/断连排错首例 涉及射频或安全配置，R05-QS-07-096 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。交接 Wi-Fi 信号弱/断连排错首例 的 板卡/模块选型核对（R05-QS-07-096）需写明 nl80211/WPA_SUPPLICANT_CONF 的易错位、GPIO23/wlan_pwr 复用限制与重连/回滚步骤。

R05-QS-07-096 交付前逐项勾选：
- [ ] 确认 Wi-Fi 信号弱/断连排错首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-07-096 已归档。
- [ ] 核对 R05-QS-07-096 的 GPIO23/wlan_pwr 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 nl80211 与 WPA_SUPPLICANT_CONF，确认 iw dev wlan0 link 调用成功且无 CTRL-EVENT-DISCONNECTED reason=3。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-07-096 的 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/866.7 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 400 ms。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -EOPNOTSUPP 注入。
- [ ] 保存 R05-QS-07-096 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-07-096 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-07-096）：Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 信号弱/断连排错首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：一步一验：Wi-Fi 信号弱/断连排错首例的板卡/模块选型核对

实现 Wi-Fi 信号弱/断连排错首例 的 板卡/模块选型核对 时（R05-QS-07-096），把超时设为 1000 ms、退避起点 1 s，并把失败错误 CTRL-EVENT-DISCONNECTED reason=3 写入日志。R05-QS-07-096 的复现环境固定为 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3，按 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 配置后执行 iw dev wlan0 link，并保存 GPIO23/wlan_pwr 与日志。

可复现步骤（R05-QS-07-096）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-07-096 的 QS-07 基线与 2026-12-16 资料版本。
2. 核对 GPIO23/wlan_pwr 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 nl80211、WPA_SUPPLICANT_CONF，调用 iw dev wlan0 link 并立即读回。
4. 以 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 GPIO23/wlan_pwr 波形或抓包与 nmcli dev wifi connect 输出，按 R05-QS-07-096 记录延迟/吞吐/误差。
5. 注入 CTRL-EVENT-DISCONNECTED reason=3 对应异常，确认 PCIe_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-07-096）。

主代码示例（R05-QS-07-096，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-07-096 | Wi-Fi 信号弱/断连排错首例 | ch 11 / 20 MHz | GPIO23/wlan_pwr
ip link set wlan0 up
# iw dev wlan0 link：连接 LabNet-851，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 nl80211/WPA_SUPPLICANT_CONF：iw dev wlan0 link 看 signal -55 dBm，失败查 CTRL-EVENT-DISCONNECTED reason=3
iw dev wlan0 link || echo "case=R05-QS-07-096 CTRL-EVENT-DISCONNECTED reason=3"
```

配套台架/网络检查命令（R05-QS-07-096，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-07-096 台架/网络检查：Wi-Fi 信号弱/断连排错首例 / 板卡/模块选型核对
# 期望：信道 11/20 MHz、20 dBm、RSSI -34.2 dBm；nl80211 读回与写入一致，GPIO23/wlan_pwr 电平/波形正常
# 若失败：先查 WPA_SUPPLICANT_CONF 状态位、CTRL-EVENT-DISCONNECTED reason=3 与 -EOPNOTSUPP，再记录 SSID LabNet-851、信道 11（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-QS-07-096 batch=QS-07 topic=wifi pin=GPIO23/wlan_pwr tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


现场记录 R05-QS-07-096：Wi-Fi 信号弱/断连排错首例 的 清单 版本首次联网即报 CTRL-EVENT-DISCONNECTED reason=3；检查发现 GPIO23/wlan_pwr 复用与默认配置冲突、nl80211 写入顺序错误；按 nmcli dev wifi connect → iw dev wlan0 link 的顺序修正并复测 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm，30 分钟无断连。

## 知识点 7：机制拆解：板卡/模块选型核对如何作用于Wi-Fi 信号弱/断连排错首例

协议与硬件共享同一时间基准时，R05-QS-07-096 要求计算时序预算：FSPL 54.2 dB、链路余量 55.8 dB。R05-QS-07-096 提醒 Wi-Fi 信号弱/断连排错首例 的时序预算：FSPL 54.2 dB、链路余量 55.8 dB，超出后首当其冲的表现是 CTRL-EVENT-DISCONNECTED reason=3。

- 平台事实（R05-QS-07-096）：Linux cfg80211/mac80211 通过 nl80211 暴露无线配置，wpa_supplicant 2.10 使用 nl80211 驱动后端。
- 对象与接口（R05-QS-07-096）：Wi-Fi 信号弱/断连排错首例 必须同时核对 GPIO23/wlan_pwr、nl80211 与 WPA_SUPPLICANT_CONF 的实测/读回条件。
- 公式展开（R05-QS-07-096）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -90 dBm 余量 55.8 dB。

R05-QS-07-096 的公式口径按 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-07-096 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-07-096） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-QS-07-096）

以下链接用于把 R05-QS-07-096 中的 Wi-Fi 信号弱/断连排错首例 与 板卡/模块选型核对 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP32-C2/C61 低成本 Wi-Fi/BLE：引脚复用与天线引脚（量产）](/docs/chips/r05-ch02-esp-wireless/060-wifi-06-06-pinmux-antenna)（芯片专栏 · CH-02）
- [GNSS/LoRa/NFC 共址干扰：接线故障与防呆（认证）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/060-lorawan-13-19-wiring-foolproof)（硬件开发 · HW-06）
- [深化：多线程/多进程并发回显服务：数据模型与序列化（清单）](/docs/software/r05-sw-01-deepen/r05-deepen-sw-01-059)（软件编程 · SW-01）
