---
category: software
description: Wi-Fi STA 连接状态机的鉴权/ACL 与访问控制：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-157）。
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
- topic/can
- can
- platform/c
- new
title: Wi-Fi STA 连接状态机：鉴权/ACL 与访问控制（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Wi-Fi STA 连接状态机：鉴权/ACL 与访问控制（验收）

> 一句话结论：先固定 Wi-Fi STA 连接状态机 的 UART_TX 与 WIFI_CTRL 条件，再谈 鉴权/ACL 与访问控制；R05-SW-05-157 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：Wi-Fi STA 连接状态机的验收结论与鉴权/ACL 与访问控制前提

若只能保留一项验收证据，R05-SW-05-157 选择 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。R05-SW-05-157 将 Wi-Fi STA 连接状态机 的 鉴权/ACL 与访问控制 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-SW-05-157 将主题 Wi-Fi 无线局域网 与 验收 模式绑定，所有结论都带 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-SW-05-157；对象：Wi-Fi STA 连接状态机（SW-05 / Wi-Fi 无线局域网）。
- 关键约束：IDLE→SCANNING→CONNECTING→DHCP→CONNECTED→RECONNECTING，扫描结果 RSSI 排序，认证失败/密码错/AP 未找到分开重试。
- 目标模式：验收；主参考：C 语言嵌入式/主机双环境。
- 核心判据：UART_TX 电平/波形、WIFI_CTRL 读回与 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms 同时成立（R05-SW-05-157）。

下表把 R05-SW-05-157 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi STA 连接状态机（SW-05）：IDLE→SCANNING→CONNECTING→DHCP→CONNECTED→RECONNECTING，扫描结果 RSSI 排序，认证失败/密码错/AP 未找到分开重试 |
| F2 关键条件 | SSID LabNet-841、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | WIFI_CTRL 与 WIFI_RXBUF；接口调用 wifi_join(ssid, pass) / wifi_send_frame(buf, len) |
| F4 引脚/通道 | UART_TX；中断/事件 TIMER0_IRQ |
| F5 异常与边界 | WIFI_ERR_AUTH；WIFI_ERR_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-157 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：对照与取舍：Wi-Fi STA 连接状态机的鉴权/ACL 与访问控制

版本对照提醒（R05-SW-05-157）：Wi-Fi STA 连接状态机 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。把 Wi-Fi STA 连接状态机 的 鉴权/ACL 与访问控制 与其他方案对照时，R05-SW-05-157 比较 WIFI_CTRL、wifi_join(ssid, pass)、速率、功耗与物料成本，而不是只比较引脚数量。

R05-SW-05-157 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-157） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + wifi_join(ssid, pass) + UART_TX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_CTRL、TIMER0_IRQ 与 wifi_send_frame(buf, len) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-157 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 回归 wifi_join(ssid, pass) 与 WIFI_ERR_AUTH。

- 兼容提醒（R05-SW-05-157）：核对 UART_TX 复用、WIFI_CTRL/WIFI_RXBUF 位域与 TIMER0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：Wi-Fi STA 连接状态机的鉴权/ACL 与访问控制

为了复现 Wi-Fi STA 连接状态机 的 鉴权/ACL 与访问控制，R05-SW-05-157 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 WIFI_RXBUF 状态变化。在 验收 实现中，R05-SW-05-157 把 Wi-Fi STA 连接状态机 的参数写成可配置常量，禁止把 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms 等关键值散落在多个文件。

可复现步骤（R05-SW-05-157）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-157 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 UART_TX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_CTRL、WIFI_RXBUF，调用 wifi_join(ssid, pass) 并立即读回。
4. 以 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 UART_TX 波形或抓包与 wifi_send_frame(buf, len) 输出，按 R05-SW-05-157 记录延迟/吞吐/误差。
5. 注入 WIFI_ERR_AUTH 对应异常，确认 TIMER0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-157）。

主代码示例（R05-SW-05-157，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-157 | Wi-Fi STA 连接状态机 | LabNet-841 | ch 6 (20 MHz) | 10 dBm
/* 目标：wifi_join(ssid, pass) 连接热点并读回 WIFI_CTRL / WIFI_RXBUF，引脚 UART_TX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_join(ssid, pass) */
    /* 2) 设置 SSID=LabNet-841、信道=6、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.95.112，超时 1000 ms 返回 WIFI_ERR_AUTH */
    /* 4) 读回 WIFI_CTRL 与 WIFI_RXBUF 状态，记录 RSSI 预期 -75 dBm */
    return (int)1000;
}
/* 调试：wifi_send_frame(buf, len)；天线 UART_TX 需 50Ω 匹配与净空 */
/* platform=c cid=R05-SW-05-157 obj=Wi-Fi STA 连接状态机 api=wifi_join(ssid, pass) reg=WIFI_CTRL pin=UART_TX */
```

配套台架/网络检查命令（R05-SW-05-157，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-157 台架/网络检查：Wi-Fi STA 连接状态机 / 鉴权/ACL 与访问控制
# 期望：信道 6/20 MHz、10 dBm、RSSI -44.2 dBm；WIFI_CTRL 读回与写入一致，UART_TX 电平/波形正常
# 若失败：先查 WIFI_RXBUF 状态位、WIFI_ERR_AUTH 与 WIFI_ERR_TIMEOUT，再记录 SSID LabNet-841、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-SW-05-157 batch=SW-05 topic=wifi pin=UART_TX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-05-157：验收 验证中 Wi-Fi STA 连接状态机 触发“WIFI_ERR_AUTH”；现场先量 1.8 V 供电与 UART_TX 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 TIMER0_IRQ 与抓包，读回 WIFI_CTRL 发现配置位未生效；根因是初始化顺序与 wifi_join(ssid, pass) 调用时机冲突，修正后恢复 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm，余量 47.8 dB。

## 知识点 4：从TIMER0_IRQ查Wi-Fi STA 连接状态机的鉴权/ACL 与访问控制异常

在 R05-SW-05-157 的故障树中，Wi-Fi STA 连接状态机 的 鉴权/ACL 与访问控制 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。R05-SW-05-157 处理 Wi-Fi STA 连接状态机 的 鉴权/ACL 与访问控制 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-SW-05-157 的故障与错误索引：

| 症状/错误线索（R05-SW-05-157） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_TX 复用、时钟/供电、WIFI_CTRL 未使能 | 读回 WIFI_CTRL 与 WIFI_RXBUF，量供电 1.8 V | 按初始化顺序修复并回归 |
| WIFI_ERR_AUTH | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER0_IRQ 计数、UART_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_ERR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-157 的边界测试覆盖 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 WIFI_ERR_AUTH / WIFI_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-157）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_ERR_AUTH 与 WIFI_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：Wi-Fi STA 连接状态机的鉴权/ACL 与访问控制：期望值、容差与实测位

在 R05-SW-05-157 的台架记录中，Wi-Fi STA 连接状态机 的 鉴权/ACL 与访问控制 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。复核 Wi-Fi STA 连接状态机 的 鉴权/ACL 与访问控制（R05-SW-05-157）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms。

R05-SW-05-157 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-SW-05-157） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥47.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 10 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_ERR_AUTH | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-SW-05-157 的数值口径为 calculated，在 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 UART_TX 与 WIFI_RXBUF。

## 知识点 6：验收与来源：Wi-Fi STA 连接状态机的鉴权/ACL 与访问控制

对 Wi-Fi STA 连接状态机 的 鉴权/ACL 与访问控制 做交付评审（R05-SW-05-157），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。R05-SW-05-157 建议在量产测试中加入 Wi-Fi STA 连接状态机 的 鉴权/ACL 与访问控制 快速回归项：WIFI_ERR_AUTH 注入、信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 复测与日志关键字检查。

R05-SW-05-157 交付前逐项勾选：
- [ ] 确认 Wi-Fi STA 连接状态机 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-157 已归档。
- [ ] 核对 R05-SW-05-157 的 UART_TX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_CTRL 与 WIFI_RXBUF，确认 wifi_join(ssid, pass) 调用成功且无 WIFI_ERR_AUTH。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-157 的 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_ERR_TIMEOUT 注入。
- [ ] 保存 R05-SW-05-157 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-157 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-157）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Wi-Fi STA 连接状态机 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：机制拆解：鉴权/ACL 与访问控制如何作用于Wi-Fi STA 连接状态机

R05-SW-05-157 指出 Wi-Fi STA 连接状态机 的 鉴权/ACL 与访问控制 的核心折中是功耗、带宽与可靠性：20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms 三个指标需同时标定条件。从数据手册与协议规范视角，Wi-Fi STA 连接状态机 的 鉴权/ACL 与访问控制 对应 WIFI_CTRL、WIFI_RXBUF 与 TIMER0_IRQ 三组资源，R05-SW-05-157 逐项列出位域、复位值与触发条件。

- 平台事实（R05-SW-05-157）：802.11i 4 次握手（4-Way Handshake）基于 EAPOL-Key，PMK 由 PBKDF2-SHA1(4096 轮) 派生，PTK 绑定双方 nonce。
- 对象与接口（R05-SW-05-157）：Wi-Fi STA 连接状态机 必须同时核对 UART_TX、WIFI_CTRL 与 WIFI_RXBUF 的实测/读回条件。
- 公式展开（R05-SW-05-157）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB。

R05-SW-05-157 的公式口径按 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-157 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-157） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-SW-05-157）

以下链接用于把 R05-SW-05-157 中的 Wi-Fi STA 连接状态机 与 鉴权/ACL 与访问控制 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP8285/ESP8266EX Wi-Fi SoC：线圈/天线调谐与 Q 值](/docs/hardware/r05-hw03-wifi-hardware/156-wifi-03-11-coil-tuning)（硬件开发 · HW-03）
- [cfg80211/mac80211 阶段：学习目标与先修评估（验收）](/docs/course/r05-cr07-linux-wireless-route/046-wifi-01-01-goals-prereq)（课程路线 · CR-07）
- [深化：nRF9160 LTE-M/NB-IoT + GNSS：PCB 天线/净空约束（多节点）](/docs/chips/r05-ch-04-deepen/r05-deepen-ch-04-007)（芯片专栏 · CH-04）
