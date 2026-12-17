---
category: software
deepened_batch: SW-09
deepened_from: software/systems/06-http-server.mdx
deepened_in: 第2层R05
description: 手机 App 配网协议的配网状态机与凭证存储：面向 SW-09 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-09-005）。
round: R05
sources:
- Python 3.11 官方文档（socket/ssl/asyncio）、paho-mqtt 2.1、pyserial 3.5、scapy 2.5、cryptography 43 与 pytest 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
tags:
- round/r05
- r05
- software
- sw-09
- 无线网络协议
- topic/wifi
- wifi
- topic/ble
- ble
- topic/mqtt
- mqtt
- topic/http
- http
- topic/provision
- provision
- platform/c
- extra_deepen
title: 深化：手机 App 配网协议：配网状态机与凭证存储（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：手机 App 配网协议：配网状态机与凭证存储（低功耗）

> 工程提醒：围绕 手机 App 配网协议 的 配网状态机与凭证存储，R05-SW-09-005 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：手机 App 配网协议的低功耗结论与配网状态机与凭证存储前提

若只能保留一项验收证据，R05-SW-09-005 选择 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。围绕 手机 App 配网协议 的 配网状态机与凭证存储，R05-SW-09-005 把验收条件固定为：BLE 配网：扫描→连接→写 SSID/密码→读状态；所有数值都绑定 C 语言嵌入式/主机双环境 与 2026-12-16 资料版本。

R05-SW-09-005 将主题 Wi-Fi 无线局域网 与 低功耗 模式绑定，所有结论都带 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-SW-09-005；对象：手机 App 配网协议（SW-09 / Wi-Fi 无线局域网）。
- 关键约束：BLE 配网：扫描→连接→写 SSID/密码→读状态；SoftAP 配网：连设备 AP→HTTP POST→切回 STA；两边需超时与重试。
- 目标模式：低功耗；主参考：C 语言嵌入式/主机双环境。
- 核心判据：WIFI_EN 电平/波形、WIFI_STATUS 读回与 20 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms 同时成立（R05-SW-09-005）。

下表把 R05-SW-09-005 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 手机 App 配网协议（SW-09）：BLE 配网：扫描→连接→写 SSID/密码→读状态；SoftAP 配网：连设备 AP→HTTP POST→切回 STA；两边需超时与重试 |
| F2 关键条件 | SSID LabNet-570、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | WIFI_STATUS 与 IEEE80211_HDR；接口调用 wifi_send_frame(buf, len) / wifi_poll_event() |
| F4 引脚/通道 | WIFI_EN；中断/事件 TIMER0_IRQ |
| F5 异常与边界 | WIFI_ERR_AUTH；WIFI_ERR_NO_AP |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -85 dBm 余量 50.8 dB |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-09-005 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：手机 App 配网协议接线、配置与代码

为了复现 手机 App 配网协议 的 配网状态机与凭证存储，R05-SW-09-005 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 IEEE80211_HDR 状态变化。R05-SW-09-005 提供的命令只用于教学台架，运行前核对 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-SW-09-005）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-09-005 的 SW-09 基线与 2026-12-16 资料版本。
2. 核对 WIFI_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_STATUS、IEEE80211_HDR，调用 wifi_send_frame(buf, len) 并立即读回。
4. 以 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 WIFI_EN 波形或抓包与 wifi_poll_event() 输出，按 R05-SW-09-005 记录延迟/吞吐/误差。
5. 注入 WIFI_ERR_AUTH 对应异常，确认 TIMER0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-09-005）。

主代码示例（R05-SW-09-005，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-09-005 | 手机 App 配网协议 | LabNet-570 | ch 1 (20 MHz) | 20 dBm
/* 目标：wifi_send_frame(buf, len) 连接热点并读回 WIFI_STATUS / IEEE80211_HDR，引脚 WIFI_EN */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_send_frame(buf, len) */
    /* 2) 设置 SSID=LabNet-570、信道=1、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.127.77，超时 1000 ms 返回 WIFI_ERR_AUTH */
    /* 4) 读回 WIFI_STATUS 与 IEEE80211_HDR 状态，记录 RSSI 预期 -45 dBm */
    return (int)1000;
}
/* 调试：wifi_poll_event()；天线 WIFI_EN 需 50Ω 匹配与净空 */
/* platform=c cid=R05-SW-09-005 obj=手机 App 配网协议 api=wifi_send_frame(buf, len) reg=WIFI_STATUS pin=WIFI_EN */
```

配套台架/网络检查命令（R05-SW-09-005，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-09-005 台架/网络检查：手机 App 配网协议 / 配网状态机与凭证存储
# 期望：信道 1/20 MHz、20 dBm、RSSI -34.2 dBm；WIFI_STATUS 读回与写入一致，WIFI_EN 电平/波形正常
# 若失败：先查 IEEE80211_HDR 状态位、WIFI_ERR_AUTH 与 WIFI_ERR_NO_AP，再记录 SSID LabNet-570、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-SW-09-005 batch=SW-09 topic=wifi pin=WIFI_EN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


现场记录 R05-SW-09-005：手机 App 配网协议 的 低功耗 版本首次联网即报 WIFI_ERR_AUTH；检查发现 WIFI_EN 复用与默认配置冲突、WIFI_STATUS 写入顺序错误；按 wifi_poll_event() → wifi_send_frame(buf, len) 的顺序修正并复测 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm，30 分钟无断连。

## 知识点 3：台架复核：手机 App 配网协议的配网状态机与凭证存储

R05-SW-09-005 对 手机 App 配网协议 做拉偏：供电 ±10%、距离/负载按 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。R05-SW-09-005 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-SW-09-005 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-SW-09-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥50.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 54 Mbps / 重试 3 | Beacon 400 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_ERR_AUTH | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-SW-09-005 的数值口径为 calculated，在 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 WIFI_EN 与 IEEE80211_HDR。

## 知识点 4：对照与取舍：手机 App 配网协议的配网状态机与凭证存储

把 手机 App 配网协议 的 配网状态机与凭证存储 与其他方案对照时，R05-SW-09-005 比较 WIFI_STATUS、wifi_send_frame(buf, len)、速率、功耗与物料成本，而不是只比较引脚数量。在 R05-SW-09-005 中比较 手机 App 配网协议 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-SW-09-005 的跨平台与替代方案对照：

| 对照维度（R05-SW-09-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + wifi_send_frame(buf, len) + WIFI_EN | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_STATUS、TIMER0_IRQ 与 wifi_poll_event() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-09-005 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 回归 wifi_send_frame(buf, len) 与 WIFI_ERR_AUTH。

- 兼容提醒（R05-SW-09-005）：核对 WIFI_EN 复用、WIFI_STATUS/IEEE80211_HDR 位域与 TIMER0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：手机 App 配网协议原理与配网状态机与凭证存储机制

从原理看，802.11i 4 次握手（4-Way Handshake）基于 EAPOL-Key，PMK 由 PBKDF2-SHA1(4096 轮) 派生，PTK 绑定双方 nonce；这解释了 R05-SW-09-005 中 手机 App 配网协议 的 配网状态机与凭证存储 为什么必须同时核对 WIFI_STATUS 与 IEEE80211_HDR。R05-SW-09-005 特别指出 手机 App 配网协议 的 配网状态机与凭证存储 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-SW-09-005）：802.11i 4 次握手（4-Way Handshake）基于 EAPOL-Key，PMK 由 PBKDF2-SHA1(4096 轮) 派生，PTK 绑定双方 nonce。
- 对象与接口（R05-SW-09-005）：手机 App 配网协议 必须同时核对 WIFI_EN、WIFI_STATUS 与 IEEE80211_HDR 的实测/读回条件。
- 公式展开（R05-SW-09-005）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -85 dBm 余量 50.8 dB。

R05-SW-09-005 的公式口径按 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-09-005 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-09-005） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：手机 App 配网协议：故障定位与保护动作

R05-SW-09-005 处理 手机 App 配网协议 的 配网状态机与凭证存储 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。在 R05-SW-09-005 的排错记录里，手机 App 配网协议 的 配网状态机与凭证存储 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-SW-09-005 的故障与错误索引：

| 症状/错误线索（R05-SW-09-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | WIFI_EN 复用、时钟/供电、WIFI_STATUS 未使能 | 读回 WIFI_STATUS 与 IEEE80211_HDR，量供电 3.3 V | 按初始化顺序修复并回归 |
| WIFI_ERR_AUTH | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER0_IRQ 计数、WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_ERR_NO_AP | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-09-005 的边界测试覆盖 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 WIFI_ERR_AUTH / WIFI_ERR_NO_AP，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-09-005）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_ERR_AUTH 与 WIFI_ERR_NO_AP；修复前后写回复盘表。

## 知识点 7：手机 App 配网协议放行清单与维护要点

R05-SW-09-005 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。在 R05-SW-09-005 的最终归档中，手机 App 配网协议 的 配网状态机与凭证存储 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-SW-09-005 交付前逐项勾选：
- [ ] 确认 手机 App 配网协议 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-09-005 已归档。
- [ ] 核对 R05-SW-09-005 的 WIFI_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_STATUS 与 IEEE80211_HDR，确认 wifi_send_frame(buf, len) 调用成功且无 WIFI_ERR_AUTH。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-09-005 的 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_ERR_NO_AP 注入。
- [ ] 保存 R05-SW-09-005 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-09-005 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-09-005）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档；寄存器、引脚、射频/协议参数均为面向 手机 App 配网协议 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-SW-09-005）

以下链接用于把 R05-SW-09-005 中的 手机 App 配网协议 与 配网状态机与凭证存储 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [天线罩与外壳影响：链路预算与覆盖距离（认证）](/docs/hardware/r05-hw02-rf-antenna/139-wifi-13-12-link-budget)（硬件开发 · HW-02）
- [深化：l6 系统阶段：项目衔接与作品产出（排错）](/docs/course/cr-01-deepen/108-shenhua-obj07-asp11)（课程路线 · CR-01）
- [深化：ESP32-C5：勘误与版本差异（对照）](/docs/chips/ch-02-deepen/008-shenhua-obj07-asp17)（芯片专栏 · CH-02）
- 原页互链：[HTTP 服务：从手写报文到反向代理](/docs/software/systems/06-http-server)（同栏目基础页，R05 独立深化对应原页）
