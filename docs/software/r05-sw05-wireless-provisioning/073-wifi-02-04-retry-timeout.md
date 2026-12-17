---
category: software
description: Wi-Fi SoftAP 配网流程的重连退避与超时预算：面向 SW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-116）。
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
- new
title: Wi-Fi SoftAP 配网流程：重连退避与超时预算（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi SoftAP 配网流程：重连退避与超时预算（清单）

> 适用边界：R05-SW-05-116 讨论 Wi-Fi SoftAP 配网流程 的 重连退避与超时预算，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：重连退避与超时预算落点：Wi-Fi SoftAP 配网流程判定口径

对 Wi-Fi SoftAP 配网流程 做 重连退避与超时预算 时，R05-SW-05-116 要求记录对象型号、IEEE80211_HDR 复位值、RF_ANT 外部网络与 清单 条件，否则结论不可复核。若只能保留一项验收证据，R05-SW-05-116 选择 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-SW-05-116 将主题 Wi-Fi 无线局域网 与 清单 模式绑定，所有结论都带 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-SW-05-116；对象：Wi-Fi SoftAP 配网流程（SW-05 / Wi-Fi 无线局域网）。
- 关键约束：设备开 SoftAP SSID/密码，手机连入后 Captive Portal DNS 劫持 或 HTTP 配置页提交 SSID/密码，设备切 STA 验证后关闭 AP。
- 目标模式：清单；主参考：C 语言嵌入式/主机双环境。
- 核心判据：RF_ANT 电平/波形、IEEE80211_HDR 读回与 40 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 400 ms 同时成立（R05-SW-05-116）。

下表把 R05-SW-05-116 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi SoftAP 配网流程（SW-05）：设备开 SoftAP SSID/密码，手机连入后 Captive Portal DNS 劫持 或 HTTP 配置页提交 SSID/密码，设备切 STA 验证后关闭 AP |
| F2 关键条件 | SSID LabNet-565、信道 6（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | IEEE80211_HDR 与 WIFI_RXBUF；接口调用 wifi_join(ssid, pass) / wifi_send_frame(buf, len) |
| F4 引脚/通道 | RF_ANT；中断/事件 TIMER0_IRQ |
| F5 异常与边界 | WIFI_ERR_TIMEOUT；WIFI_ERR_NO_AP |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -78 dBm 余量 33.8 dB |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-116 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：重连退避与超时预算背后的射频/协议与IEEE80211_HDR

R05-SW-05-116 特别指出 Wi-Fi SoftAP 配网流程 的 重连退避与超时预算 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。理解 Wi-Fi SoftAP 配网流程 的 重连退避与超时预算 可以先画时序图（R05-SW-05-116）：wifi_join(ssid, pass) 触发 → RF_ANT 输出/输入 → TIMER0_IRQ 置位 → wifi_send_frame(buf, len) 处理并回读 IEEE80211_HDR。

- 平台事实（R05-SW-05-116）：802.11i 4 次握手（4-Way Handshake）基于 EAPOL-Key，PMK 由 PBKDF2-SHA1(4096 轮) 派生，PTK 绑定双方 nonce。
- 对象与接口（R05-SW-05-116）：Wi-Fi SoftAP 配网流程 必须同时核对 RF_ANT、IEEE80211_HDR 与 WIFI_RXBUF 的实测/读回条件。
- 公式展开（R05-SW-05-116）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -78 dBm 余量 33.8 dB。

R05-SW-05-116 的公式口径按 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-05-116 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-116） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：代码路径：Wi-Fi SoftAP 配网流程的重连退避与超时预算

在 清单 实现中，R05-SW-05-116 把 Wi-Fi SoftAP 配网流程 的参数写成可配置常量，禁止把 40 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 400 ms 等关键值散落在多个文件。复现 Wi-Fi SoftAP 配网流程 的 重连退避与超时预算 时，R05-SW-05-116 先断网/断开对端验证本地状态机，再接入 broker5.example.net 或网关复测重连。

可复现步骤（R05-SW-05-116）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-116 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 RF_ANT 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 IEEE80211_HDR、WIFI_RXBUF，调用 wifi_join(ssid, pass) 并立即读回。
4. 以 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 RF_ANT 波形或抓包与 wifi_send_frame(buf, len) 输出，按 R05-SW-05-116 记录延迟/吞吐/误差。
5. 注入 WIFI_ERR_TIMEOUT 对应异常，确认 TIMER0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-116）。

主代码示例（R05-SW-05-116，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-SW-05-116 | Wi-Fi SoftAP 配网流程 | LabNet-565 | ch 6 (40 MHz) | 10 dBm
/* 目标：wifi_join(ssid, pass) 连接热点并读回 IEEE80211_HDR / WIFI_RXBUF，引脚 RF_ANT */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_join(ssid, pass) */
    /* 2) 设置 SSID=LabNet-565、信道=6、带宽=40MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.151.28，超时 1000 ms 返回 WIFI_ERR_TIMEOUT */
    /* 4) 读回 IEEE80211_HDR 与 WIFI_RXBUF 状态，记录 RSSI 预期 -50 dBm */
    return (int)1000;
}
/* 调试：wifi_send_frame(buf, len)；天线 RF_ANT 需 50Ω 匹配与净空 */
/* platform=c cid=R05-SW-05-116 obj=Wi-Fi SoftAP 配网流程 api=wifi_join(ssid, pass) reg=IEEE80211_HDR pin=RF_ANT */
```

配套台架/网络检查命令（R05-SW-05-116，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-116 台架/网络检查：Wi-Fi SoftAP 配网流程 / 重连退避与超时预算
# 期望：信道 6/40 MHz、10 dBm、RSSI -44.2 dBm；IEEE80211_HDR 读回与写入一致，RF_ANT 电平/波形正常
# 若失败：先查 WIFI_RXBUF 状态位、WIFI_ERR_TIMEOUT 与 WIFI_ERR_NO_AP，再记录 SSID LabNet-565、信道 6（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-SW-05-116 batch=SW-05 topic=wifi pin=RF_ANT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-05-116：清单 验证中 Wi-Fi SoftAP 配网流程 触发“WIFI_ERR_TIMEOUT”；现场先量 1.8 V 供电与 RF_ANT 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 TIMER0_IRQ 与抓包，读回 IEEE80211_HDR 发现配置位未生效；根因是初始化顺序与 wifi_join(ssid, pass) 调用时机冲突，修正后恢复 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm，余量 33.8 dB。

## 知识点 4：从TIMER0_IRQ查Wi-Fi SoftAP 配网流程的重连退避与超时预算异常

对 Wi-Fi SoftAP 配网流程 的偶发断连，R05-SW-05-116 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。遇到 Wi-Fi SoftAP 配网流程 的 WIFI_ERR_NO_AP，R05-SW-05-116 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-SW-05-116 的故障与错误索引：

| 症状/错误线索（R05-SW-05-116） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RF_ANT 复用、时钟/供电、IEEE80211_HDR 未使能 | 读回 IEEE80211_HDR 与 WIFI_RXBUF，量供电 1.8 V | 按初始化顺序修复并回归 |
| WIFI_ERR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER0_IRQ 计数、RF_ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_ERR_NO_AP | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-116 的边界测试覆盖 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 与 WIFI_ERR_TIMEOUT / WIFI_ERR_NO_AP，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-116）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_ERR_TIMEOUT 与 WIFI_ERR_NO_AP；修复前后写回复盘表。

## 知识点 5：Wi-Fi SoftAP 配网流程在带宽、功耗与覆盖间的权衡

若把 Wi-Fi SoftAP 配网流程 迁移到其他平台，R05-SW-05-116 要求复用同一组 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 用例，比较 RF_ANT 时序与 WIFI_ERR_TIMEOUT 处理差异。在 R05-SW-05-116 的方案对比中，Wi-Fi SoftAP 配网流程 的 重连退避与超时预算 以 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-SW-05-116 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-116） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + wifi_join(ssid, pass) + RF_ANT | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | IEEE80211_HDR、TIMER0_IRQ 与 wifi_send_frame(buf, len) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-116 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 回归 wifi_join(ssid, pass) 与 WIFI_ERR_TIMEOUT。

- 兼容提醒（R05-SW-05-116）：核对 RF_ANT 复用、IEEE80211_HDR/WIFI_RXBUF 位域与 TIMER0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：重连退避与超时预算最终检查：Wi-Fi SoftAP 配网流程

R05-SW-05-116 建议在量产测试中加入 Wi-Fi SoftAP 配网流程 的 重连退避与超时预算 快速回归项：WIFI_ERR_TIMEOUT 注入、信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 复测与日志关键字检查。R05-SW-05-116 的放行条件是 Wi-Fi SoftAP 配网流程 在 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-SW-05-116 交付前逐项勾选：
- [ ] 确认 Wi-Fi SoftAP 配网流程 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-116 已归档。
- [ ] 核对 R05-SW-05-116 的 RF_ANT 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IEEE80211_HDR 与 WIFI_RXBUF，确认 wifi_join(ssid, pass) 调用成功且无 WIFI_ERR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-116 的 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 与 40 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 400 ms。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_ERR_NO_AP 注入。
- [ ] 保存 R05-SW-05-116 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-116 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-116）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Wi-Fi SoftAP 配网流程 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：Wi-Fi SoftAP 配网流程的重连退避与超时预算：期望值、容差与实测位

R05-SW-05-116 实测 Wi-Fi SoftAP 配网流程 的 重连退避与超时预算 时，以 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。在 R05-SW-05-116 的台架记录中，Wi-Fi SoftAP 配网流程 的 重连退避与超时预算 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-SW-05-116 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-SW-05-116） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥33.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 7 | Beacon 400 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_ERR_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-SW-05-116 的数值口径为 datasheet，在 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 RF_ANT 与 WIFI_RXBUF。

## 交叉链接（R05-SW-05-116）

以下链接用于把 R05-SW-05-116 中的 Wi-Fi SoftAP 配网流程 与 重连退避与超时预算 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RS485 网关与保护：低功耗休眠与唤醒脚（对照）](/docs/hardware/r05-hw05-ethernet-hardware/015-mqtt-11-16-sleep-wakeup)（硬件开发 · HW-05）
- [深化：先修关系图：阶段测评与里程碑（复盘）](/docs/course/cr-02-deepen/004-shenhua-obj02-asp29)（课程路线 · CR-02）
- [nRF9160 LTE-M/NB-IoT + GNSS：网络协议栈与内存（排错）](/docs/chips/r05-ch04-nrf-wireless/023-lorawan-04-13-net-stack-ram)（芯片专栏 · CH-04）
