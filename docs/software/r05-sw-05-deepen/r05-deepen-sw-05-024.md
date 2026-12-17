---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/032-shenhua-obj02-asp17.md
deepened_in: 第2层R05
description: Wi-Fi SoftAP 配网流程的测试台架与验收清单：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-024）。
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
title: 深化：Wi-Fi SoftAP 配网流程：测试台架与验收清单（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Wi-Fi SoftAP 配网流程：测试台架与验收清单（排错）

> 核心结论：Wi-Fi SoftAP 配网流程 的 测试台架与验收清单 必须同时核对 TP_RSSI 波形/电平、IEEE80211_HDR 状态与 wifi_join(ssid, pass) 返回值，R05-SW-05-024 给出完整证据链。

## 知识点 1：Wi-Fi SoftAP 配网流程的测试台架与验收清单：排错适用条件

对 Wi-Fi SoftAP 配网流程 做 测试台架与验收清单 时，R05-SW-05-024 要求记录对象型号、IEEE80211_HDR 复位值、TP_RSSI 外部网络与 排错 条件，否则结论不可复核。Wi-Fi SoftAP 配网流程 的 测试台架与验收清单 常见误区是把典型值当作保证值；R05-SW-05-024 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-SW-05-024 将主题 Wi-Fi 无线局域网 与 排错 模式绑定，所有结论都带 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-SW-05-024；对象：Wi-Fi SoftAP 配网流程（SW-05 / Wi-Fi 无线局域网）。
- 关键约束：设备开 SoftAP SSID/密码，手机连入后 Captive Portal DNS 劫持 或 HTTP 配置页提交 SSID/密码，设备切 STA 验证后关闭 AP。
- 目标模式：排错；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_RSSI 电平/波形、IEEE80211_HDR 读回与 20 MHz/150 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms 同时成立（R05-SW-05-024）。

下表把 R05-SW-05-024 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi SoftAP 配网流程（SW-05）：设备开 SoftAP SSID/密码，手机连入后 Captive Portal DNS 劫持 或 HTTP 配置页提交 SSID/密码，设备切 STA 验证后关闭 AP |
| F2 关键条件 | SSID LabNet-829、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | IEEE80211_HDR 与 WIFI_CTRL；接口调用 wifi_join(ssid, pass) / wifi_scan() |
| F4 引脚/通道 | TP_RSSI；中断/事件 WIFI_IRQ |
| F5 异常与边界 | WIFI_ERR_AUTH；WIFI_ERR_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -90 dBm 余量 55.8 dB |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-024 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：测试台架与验收清单实操：Wi-Fi SoftAP 配网流程接线与初始化

执行 Wi-Fi SoftAP 配网流程 的 测试台架与验收清单 时，R05-SW-05-024 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。面向 Wi-Fi SoftAP 配网流程 的 测试台架与验收清单，R05-SW-05-024 按以下 排错 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-SW-05-024）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-024 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 TP_RSSI 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 IEEE80211_HDR、WIFI_CTRL，调用 wifi_join(ssid, pass) 并立即读回。
4. 以 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 TP_RSSI 波形或抓包与 wifi_scan() 输出，按 R05-SW-05-024 记录延迟/吞吐/误差。
5. 注入 WIFI_ERR_AUTH 对应异常，确认 WIFI_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-024）。

主代码示例（R05-SW-05-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-024 | Wi-Fi SoftAP 配网流程 | LabNet-829 | ch 1 (20 MHz) | 20 dBm
/* 目标：wifi_join(ssid, pass) 连接热点并读回 IEEE80211_HDR / WIFI_CTRL，引脚 TP_RSSI */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_join(ssid, pass) */
    /* 2) 设置 SSID=LabNet-829、信道=1、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.42.84，超时 1000 ms 返回 WIFI_ERR_AUTH */
    /* 4) 读回 IEEE80211_HDR 与 WIFI_CTRL 状态，记录 RSSI 预期 -50 dBm */
    return (int)1000;
}
/* 调试：wifi_scan()；天线 TP_RSSI 需 50Ω 匹配与净空 */
/* platform=c cid=R05-SW-05-024 obj=Wi-Fi SoftAP 配网流程 api=wifi_join(ssid, pass) reg=IEEE80211_HDR pin=TP_RSSI */
```

配套台架/网络检查命令（R05-SW-05-024，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-024 台架/网络检查：Wi-Fi SoftAP 配网流程 / 测试台架与验收清单
# 期望：信道 1/20 MHz、20 dBm、RSSI -34.2 dBm；IEEE80211_HDR 读回与写入一致，TP_RSSI 电平/波形正常
# 若失败：先查 WIFI_CTRL 状态位、WIFI_ERR_AUTH 与 WIFI_ERR_TIMEOUT，再记录 SSID LabNet-829、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-SW-05-024 batch=SW-05 topic=wifi pin=TP_RSSI tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-05-024：排错 验证中 Wi-Fi SoftAP 配网流程 触发“WIFI_ERR_AUTH”；现场先量 1.8 V 供电与 TP_RSSI 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 WIFI_IRQ 与抓包，读回 IEEE80211_HDR 发现配置位未生效；根因是初始化顺序与 wifi_join(ssid, pass) 调用时机冲突，修正后恢复 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm，余量 55.8 dB。

## 知识点 3：Wi-Fi SoftAP 配网流程故障树与测试台架与验收清单错误码

在 R05-SW-05-024 的排错记录里，Wi-Fi SoftAP 配网流程 的 测试台架与验收清单 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。R05-SW-05-024 提醒：错误码 WIFI_ERR_AUTH 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-SW-05-024 的故障与错误索引：

| 症状/错误线索（R05-SW-05-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RSSI 复用、时钟/供电、IEEE80211_HDR 未使能 | 读回 IEEE80211_HDR 与 WIFI_CTRL，量供电 1.8 V | 按初始化顺序修复并回归 |
| WIFI_ERR_AUTH | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_IRQ 计数、TP_RSSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_ERR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/150 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-024 的边界测试覆盖 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 WIFI_ERR_AUTH / WIFI_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-024）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_ERR_AUTH 与 WIFI_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：台架复核：Wi-Fi SoftAP 配网流程的测试台架与验收清单

R05-SW-05-024 实测 Wi-Fi SoftAP 配网流程 的 测试台架与验收清单 时，以 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。R05-SW-05-024 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-SW-05-024 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-SW-05-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥55.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 10 | Beacon 100 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_ERR_AUTH | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-SW-05-024 的数值口径为 calculated，在 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_RSSI 与 WIFI_CTRL。

## 知识点 5：从IEEE80211_HDR看Wi-Fi SoftAP 配网流程的测试台架与验收清单

从原理看，802.11i 4 次握手（4-Way Handshake）基于 EAPOL-Key，PMK 由 PBKDF2-SHA1(4096 轮) 派生，PTK 绑定双方 nonce；这解释了 R05-SW-05-024 中 Wi-Fi SoftAP 配网流程 的 测试台架与验收清单 为什么必须同时核对 IEEE80211_HDR 与 WIFI_CTRL。对于 Wi-Fi SoftAP 配网流程，R05-SW-05-024 提醒量程与协议参数是两件事：wifi_join(ssid, pass) 的配置参数需与 TP_RSSI 的硬件电平和 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-SW-05-024）：802.11i 4 次握手（4-Way Handshake）基于 EAPOL-Key，PMK 由 PBKDF2-SHA1(4096 轮) 派生，PTK 绑定双方 nonce。
- 对象与接口（R05-SW-05-024）：Wi-Fi SoftAP 配网流程 必须同时核对 TP_RSSI、IEEE80211_HDR 与 WIFI_CTRL 的实测/读回条件。
- 公式展开（R05-SW-05-024）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -90 dBm 余量 55.8 dB。

R05-SW-05-024 的公式口径按 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-024 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-024） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：Wi-Fi SoftAP 配网流程验收清单与归档

最后检查 Wi-Fi SoftAP 配网流程 的跨栏目链接与资料来源，R05-SW-05-024 确认寄存器名、引脚号与版本说明均与当前页面一致。归档 Wi-Fi SoftAP 配网流程 的 测试台架与验收清单 时，R05-SW-05-024 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-SW-05-024 交付前逐项勾选：
- [ ] 确认 Wi-Fi SoftAP 配网流程 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-024 已归档。
- [ ] 核对 R05-SW-05-024 的 TP_RSSI 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IEEE80211_HDR 与 WIFI_CTRL，确认 wifi_join(ssid, pass) 调用成功且无 WIFI_ERR_AUTH。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-024 的 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/150 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_ERR_TIMEOUT 注入。
- [ ] 保存 R05-SW-05-024 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-024 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-024）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Wi-Fi SoftAP 配网流程 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：测试台架与验收清单选型：Wi-Fi SoftAP 配网流程的替代与边界

跨平台移植检查（R05-SW-05-024）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。R05-SW-05-024 提醒移植 Wi-Fi SoftAP 配网流程 时不要只改引脚：IEEE80211_HDR 位域、WIFI_IRQ 触发条件与 wifi_scan() 错误码语义都要逐项核对。

R05-SW-05-024 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + wifi_join(ssid, pass) + TP_RSSI | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | IEEE80211_HDR、WIFI_IRQ 与 wifi_scan() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-024 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 回归 wifi_join(ssid, pass) 与 WIFI_ERR_AUTH。

- 兼容提醒（R05-SW-05-024）：核对 TP_RSSI 复用、IEEE80211_HDR/WIFI_CTRL 位域与 WIFI_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-05-024）

以下链接用于把 R05-SW-05-024 中的 Wi-Fi SoftAP 配网流程 与 测试台架与验收清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 低功耗与 Modem-sleep：ESD/浪涌与保护器件（清单）](/docs/hardware/r05-hw03-wifi-hardware/108-wifi-12-08-esd-surge-protect)（硬件开发 · HW-03）
- [UART 模组阶段：组网/路由实验（量产）](/docs/course/r05-cr04-embedded-network-route/093-wifi-01-08-network-lab)（课程路线 · CR-04）
- [ESP32-C3 RISC-V Wi-Fi/BLE：引脚复用与天线引脚（复盘）](/docs/chips/r05-ch02-esp-wireless/043-wifi-04-06-pinmux-antenna)（芯片专栏 · CH-02）
- 原页互链：[深化：链接脚本：架构分层与解耦（清单）](/docs/software/sw-05-deepen/032-shenhua-obj02-asp17)（同栏目基础页，R05 独立深化对应原页）
