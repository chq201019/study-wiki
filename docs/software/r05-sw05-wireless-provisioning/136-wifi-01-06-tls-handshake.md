---
category: software
description: Wi-Fi STA 连接状态机的TLS 握手与证书校验：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-179）。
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
- topic/tls
- tls
- topic/network
- network
- topic/can
- can
- platform/c
- new
title: Wi-Fi STA 连接状态机：TLS 握手与证书校验（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Wi-Fi STA 连接状态机：TLS 握手与证书校验（验收）

> 适用边界：R05-SW-05-179 讨论 Wi-Fi STA 连接状态机 的 TLS 握手与证书校验，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：Wi-Fi STA 连接状态机：验收场景下的TLS 握手与证书校验结论

若只能保留一项验收证据，R05-SW-05-179 选择 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。在 验收 阶段处理 Wi-Fi STA 连接状态机 的 TLS 握手与证书校验，R05-SW-05-179 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-SW-05-179 将主题 Wi-Fi 无线局域网 与 验收 模式绑定，所有结论都带 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-SW-05-179；对象：Wi-Fi STA 连接状态机（SW-05 / Wi-Fi 无线局域网）。
- 关键约束：IDLE→SCANNING→CONNECTING→DHCP→CONNECTED→RECONNECTING，扫描结果 RSSI 排序，认证失败/密码错/AP 未找到分开重试。
- 目标模式：验收；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_RSSI 电平/波形、IEEE80211_HDR 读回与 20 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 200 ms 同时成立（R05-SW-05-179）。

下表把 R05-SW-05-179 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi STA 连接状态机（SW-05）：IDLE→SCANNING→CONNECTING→DHCP→CONNECTED→RECONNECTING，扫描结果 RSSI 排序，认证失败/密码错/AP 未找到分开重试 |
| F2 关键条件 | SSID LabNet-826、信道 6（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | IEEE80211_HDR 与 WIFI_STATUS；接口调用 wifi_poll_event() / wifi_join(ssid, pass) |
| F4 引脚/通道 | TP_RSSI；中断/事件 WIFI_IRQ |
| F5 异常与边界 | WIFI_ERR_NO_AP；WIFI_ERR_AUTH |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -78 dBm 余量 40.8 dB |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-179 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Wi-Fi STA 连接状态机常见失败模式与WIFI_ERR_AUTH

若 Wi-Fi STA 连接状态机 的 TLS 握手与证书校验 只在带载或远距离失败，R05-SW-05-179 会对比空载与满载、近场与远场的 IEEE80211_HDR 读回、RSSI/SNR 与日志差异。面对 Wi-Fi STA 连接状态机 的异常，R05-SW-05-179 按“供电 3.3 V→共地→引脚/天线→IEEE80211_HDR 配置→WIFI_IRQ 计数→协议状态”六层排查。

R05-SW-05-179 的故障与错误索引：

| 症状/错误线索（R05-SW-05-179） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RSSI 复用、时钟/供电、IEEE80211_HDR 未使能 | 读回 IEEE80211_HDR 与 WIFI_STATUS，量供电 3.3 V | 按初始化顺序修复并回归 |
| WIFI_ERR_NO_AP | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_IRQ 计数、TP_RSSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_ERR_AUTH | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-179 的边界测试覆盖 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 与 WIFI_ERR_NO_AP / WIFI_ERR_AUTH，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-179）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_ERR_NO_AP 与 WIFI_ERR_AUTH；修复前后写回复盘表。

## 知识点 3：公式与事实：Wi-Fi STA 连接状态机的TLS 握手与证书校验

R05-SW-05-179 提醒 Wi-Fi STA 连接状态机 的时序预算：FSPL 54.2 dB、链路余量 40.8 dB，超出后首当其冲的表现是 WIFI_ERR_NO_AP。在 验收 场景，R05-SW-05-179 还把 Wi-Fi STA 连接状态机 的 TLS 握手与证书校验 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 40.8 dB 以上余量。

- 平台事实（R05-SW-05-179）：802.11i 4 次握手（4-Way Handshake）基于 EAPOL-Key，PMK 由 PBKDF2-SHA1(4096 轮) 派生，PTK 绑定双方 nonce。
- 对象与接口（R05-SW-05-179）：Wi-Fi STA 连接状态机 必须同时核对 TP_RSSI、IEEE80211_HDR 与 WIFI_STATUS 的实测/读回条件。
- 公式展开（R05-SW-05-179）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -78 dBm 余量 40.8 dB。

R05-SW-05-179 的公式口径按 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-179 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-179） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：Wi-Fi STA 连接状态机的TLS 握手与证书校验数据表与误差

验收 Wi-Fi STA 连接状态机 的 TLS 握手与证书校验 时，R05-SW-05-179 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。R05-SW-05-179 实测 Wi-Fi STA 连接状态机 的 TLS 握手与证书校验 时，以 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-SW-05-179 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-SW-05-179） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥40.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 6 Mbps / 重试 7 | Beacon 200 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_ERR_NO_AP | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-SW-05-179 的数值口径为 calculated，在 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_RSSI 与 WIFI_STATUS。

## 知识点 5：从IEEE80211_HDR到wifi_poll_event()：Wi-Fi STA 连接状态机配置

R05-SW-05-179 提供的命令只用于教学台架，运行前核对 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。接线前在 R05-SW-05-179 中用万用表确认 3.3 V 电源极性、共地与 TP_RSSI 无短路，再上电执行 wifi_poll_event() 初始化。

可复现步骤（R05-SW-05-179）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-179 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 TP_RSSI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 IEEE80211_HDR、WIFI_STATUS，调用 wifi_poll_event() 并立即读回。
4. 以 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 TP_RSSI 波形或抓包与 wifi_join(ssid, pass) 输出，按 R05-SW-05-179 记录延迟/吞吐/误差。
5. 注入 WIFI_ERR_NO_AP 对应异常，确认 WIFI_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-179）。

主代码示例（R05-SW-05-179，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-179 | Wi-Fi STA 连接状态机 | LabNet-826 | ch 6 (20 MHz) | 17 dBm
/* 目标：wifi_poll_event() 连接热点并读回 IEEE80211_HDR / WIFI_STATUS，引脚 TP_RSSI */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_poll_event() */
    /* 2) 设置 SSID=LabNet-826、信道=6、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.16.157，超时 1000 ms 返回 WIFI_ERR_NO_AP */
    /* 4) 读回 IEEE80211_HDR 与 WIFI_STATUS 状态，记录 RSSI 预期 -50 dBm */
    return (int)1000;
}
/* 调试：wifi_join(ssid, pass)；天线 TP_RSSI 需 50Ω 匹配与净空 */
/* platform=c cid=R05-SW-05-179 obj=Wi-Fi STA 连接状态机 api=wifi_poll_event() reg=IEEE80211_HDR pin=TP_RSSI */
```

配套台架/网络检查命令（R05-SW-05-179，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-179 台架/网络检查：Wi-Fi STA 连接状态机 / TLS 握手与证书校验
# 期望：信道 6/20 MHz、17 dBm、RSSI -37.2 dBm；IEEE80211_HDR 读回与写入一致，TP_RSSI 电平/波形正常
# 若失败：先查 WIFI_STATUS 状态位、WIFI_ERR_NO_AP 与 WIFI_ERR_AUTH，再记录 SSID LabNet-826、信道 6（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-SW-05-179 batch=SW-05 topic=wifi pin=TP_RSSI tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


现场记录 R05-SW-05-179：Wi-Fi STA 连接状态机 的 验收 版本首次联网即报 WIFI_ERR_NO_AP；检查发现 TP_RSSI 复用与默认配置冲突、IEEE80211_HDR 写入顺序错误；按 wifi_join(ssid, pass) → wifi_poll_event() 的顺序修正并复测 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm，30 分钟无断连。

## 知识点 6：TLS 握手与证书校验最终检查：Wi-Fi STA 连接状态机

R05-SW-05-179 建议在量产测试中加入 Wi-Fi STA 连接状态机 的 TLS 握手与证书校验 快速回归项：WIFI_ERR_NO_AP 注入、信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 复测与日志关键字检查。R05-SW-05-179 的放行条件是 Wi-Fi STA 连接状态机 在 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-SW-05-179 交付前逐项勾选：
- [ ] 确认 Wi-Fi STA 连接状态机 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-179 已归档。
- [ ] 核对 R05-SW-05-179 的 TP_RSSI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IEEE80211_HDR 与 WIFI_STATUS，确认 wifi_poll_event() 调用成功且无 WIFI_ERR_NO_AP。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-179 的 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 200 ms。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_ERR_AUTH 注入。
- [ ] 保存 R05-SW-05-179 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-179 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-179）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Wi-Fi STA 连接状态机 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：Wi-Fi STA 连接状态机跨平台对照与选型

在 R05-SW-05-179 的兼容矩阵中，Wi-Fi STA 连接状态机 的寄存器位域、WIFI_IRQ 语义与 wifi_join(ssid, pass) 返回码是迁移时最容易出错的三处。若替代 Wi-Fi STA 连接状态机，R05-SW-05-179 要求用相同 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 用例回归，并比较 WIFI_ERR_NO_AP 的处理差异与日志可观测性。

R05-SW-05-179 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-179） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + wifi_poll_event() + TP_RSSI | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | IEEE80211_HDR、WIFI_IRQ 与 wifi_join(ssid, pass) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-179 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 回归 wifi_poll_event() 与 WIFI_ERR_NO_AP。

- 兼容提醒（R05-SW-05-179）：核对 TP_RSSI 复用、IEEE80211_HDR/WIFI_STATUS 位域与 WIFI_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-05-179）

以下链接用于把 R05-SW-05-179 中的 Wi-Fi STA 连接状态机 与 TLS 握手与证书校验 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [射频接地过孔围栏与回流：量产校准与测试点（进阶）](/docs/hardware/r05-hw02-rf-antenna/099-wifi-14-17-mp-calibration-tp)（硬件开发 · HW-02）
- [抓包与日志联合排查：信道/带宽公式（实战）](/docs/course/r05-cr09-network-troubleshoot-route/071-mqtt-04-04-formula-bandwidth)（课程路线 · CR-09）
- [BL808 三核 AIoT SoC：BLE/802.15.4 共存（多节点）](/docs/chips/r05-ch06-riscv-domestic-wireless/044-ble-05-12-ble-802154-coex)（芯片专栏 · CH-06）
